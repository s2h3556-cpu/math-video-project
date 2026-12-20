"""Local Korean narration. Model interface: wavekat/Qwen3-TTS-1.7B-VoiceDesign-ONNX, Apache 2.0."""
from get_design import root
import os, sys, json, time
os.environ['OPENBLAS_NUM_THREADS']='3'
import numpy as np, onnxruntime as ort
from scipy.special import expit
from scipy.io import wavfile
from tokenizers import Tokenizer

presets={
'F': ('A mature Korean female documentary narrator in her forties, speaking in a calm soft contralto, lower pitch, steady pace. The close microphone picks up a natural intimate, warm greeting in Seoul Korean, with clean pronunciation.',452),
'M': ('A native Korean man in his late thirties speaking standard Seoul Korean. Warm, intimate, softly resonant baritone with an easy smile. A relaxed documentary narrator guiding one listener through an idea. Unhurried, clear and conversational with a curious question, a pause and a reassuring answer. Clean studio voice.', 378),
}
def run_session(name):
    opt=ort.SessionOptions()
    opt.intra_op_num_threads=5
    opt.inter_op_num_threads=1
    opt.add_session_config_entry("session.intra_op.allow_spinning","0")
    opt.log_severity_level=3
    return ort.InferenceSession(str(root/'int4'/(name+'.onnx')),opt,providers=['CPUExecutionProvider'])

class Voice:
    def __init__(self):
        self.conf=json.loads((root/'config.json').read_text('utf8'))
        self.tok=Tokenizer.from_file(str(root/'tokenizer/tokenizer.json'))
        def table(name):return np.load(root/'embeddings'/(name+'.npy'),mmap_mode='r',allow_pickle=False)
        self.codec=table('talker_codec_embedding')
        self.words=table('text_embedding')
        self.layers=[(table('text_projection_fc%d_weight'%i).T,table('text_projection_fc%d_bias'%i)) for i in (1,2)]
        self.pitch=[table('cp_codec_embedding_%d'%i) for i in range(15)]
        self.pre,self.step,self.detail,self.synth=map(run_session,['talker_prefill','talker_decode','code_predictor','vocoder'])
        print('Model ready',flush=True)
    def project(self,ids):
        (a,b),(c,d)=self.layers
        v=self.words[ids]@a+b
        return (v*expit(v))@c+d
    @staticmethod
    def feed(v,pos):
        end=pos+len(v)
        return dict(inputs_embeds=v[None].astype('f'),attention_mask=np.ones((1,end),dtype='int64'),
                    position_ids=np.tile(np.arange(pos,end,dtype='int64'),(3,1,1)))
    def generate(self,script,prompt,seed,temperature=.72,limit=320):
        t0=time.time()
        rng=np.random.default_rng(seed)
        cfg=self.conf
        def pick(out,temp):
            idx=np.argpartition(out,-45)[-45:]
            p=np.exp((out[idx].astype('float64')-out[idx].max())/temp)
            return int(rng.choice(idx,p=p/p.sum()))
        def encode(s):return self.tok.encode(s,add_special_tokens=False).ids
        prefix=encode('<|im_start|>user\n'+prompt+'<|im_end|>\n<|im_start|>assistant\n')
        pause,start,finish=self.project([cfg['tts_'+s+'_token_id'] for s in ('pad','bos','eos')])
        header=[cfg['codec_think_id'],cfg['codec_think_bos_id'],cfg['codec_language_id']['korean'],cfg['codec_think_eos_id']]
        sentences=np.vstack((start,self.project(encode(script)),finish))+self.codec[cfg['codec_pad_id']]
        ctx=np.vstack((self.project(prefix),self.codec[header]+pause,sentences,self.codec[cfg['codec_bos_id']]+pause))
        out=self.pre.run(None,self.feed(ctx,0))
        main,hidden=out[:2]
        kv=[np.stack(out[s::2]) for s in (2,3)]
        del out
        frames=[]; seen=set()
        eos=cfg["codec_eos_token_id"]
        for i in range(limit):
            x=main[0,-1].copy()
            score=x[eos]
            x[2048:]=-np.inf
            if i>2:x[eos]=score
            if seen:
                ix=list(seen)
                x[ix]=np.where(x[ix]>0,x[ix]/1.05,x[ix]*1.05)
            k=pick(x,temperature)
            if k==eos:break
            seen.add(k)
            codes=[k]
            vec=self.codec[k].copy()
            part=np.vstack((hidden[0,-1],vec))[None]
            keys=vals=np.zeros((cfg['cp_num_layers'],1,cfg['cp_num_kv_heads'],0,cfg['cp_head_dim']),dtype='f')
            for j,bank in enumerate(self.pitch):
                logits,keys,vals=self.detail.run(None,dict(inputs_embeds=part,generation_steps=np.array([j],dtype='int64'),past_keys=keys,past_values=vals))
                choice=pick(logits[0,-1],.8)
                codes.append(choice)
                vec+=bank[choice]
                part=bank[choice][None,None,:]
            frames.append(codes)
            main,hidden,*kv=self.step.run(None,dict(self.feed((vec+pause)[None],len(ctx)+i),past_keys=kv[0],past_values=kv[1]))
            if i%50==0:print(i+1,round(time.time()-t0,1),flush=True)
        if not frames:raise ValueError("empty speech")
        arr=np.array(frames,dtype='int64').T
        voice=self.synth.run(None,{'codes':arr[None]})[0].reshape(-1)
        print(len(frames),round(len(voice)/24000,2),'seconds in',round(time.time()-t0,1),flush=True)
        return voice
