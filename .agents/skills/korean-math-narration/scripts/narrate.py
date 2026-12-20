"""Convert Korean narration into a mono lecture WAV. Edge is opt-in via a specific voice."""
from pathlib import Path
import os, sys, tempfile, argparse, asyncio, subprocess, json, math
import numpy as np
from scipy.io import wavfile
from scipy import signal
import imageio_ffmpeg
from gentle import choose,settings,shape
SR=44100
edge={'Hyunsu':('ko-KR-HyunsuMultilingualNeural','-8%','-1Hz'),
      'SunHi':('ko-KR-SunHiNeural','-9%','-5Hz'),
      'InJoon':('ko-KR-InJoonNeural','-8%','-2Hz')}
ff=imageio_ffmpeg.get_ffmpeg_exe()
def decode(path):
    data=subprocess.run([ff,'-loglevel','error','-i','pipe:0','-ar',str(SR),'-ac','1','-f','f32le','pipe:1'],input=path.read_bytes(),capture_output=True,check=True)
    return np.frombuffer(data.stdout,'<f4').astype('float64')
def encode(w,params):
    return subprocess.run([ff,'-hide_banner','-nostats','-f','f32le','-ar',str(SR),'-ac','1','-i','pipe:0',*params,'pipe:1'],input=w.astype('<f4').tobytes(),capture_output=True,check=True)
def loudness(w):
    st=encode(w,['-af','loudnorm=I=-18:TP=-2:LRA=8:print_format=json','-f','null']).stderr.decode()
    q=json.loads(st[st.rfind('{'):st.rfind('}')+1])
    return float(q['input_i']),float(q['input_tp'])
def finish(w,match=True):
    if len(w)<SR*.2 or np.max(abs(w))<.001 or not np.all(np.isfinite(w)):raise ValueError('No usable speech')
    w=signal.sosfilt(signal.butter(2,60,fs=SR,btype='highpass',output='sos'),w)
    w=signal.sosfilt(signal.butter(1,14500,fs=SR,btype='lowpass',output='sos'),w)
    # Reduce prolonged dead air without stretching vowels or changing pitch.
    nz=np.flatnonzero(abs(w)>np.max(abs(w))*.005)
    w=w[max(0,nz[0]-int(.105*SR)):nz[-1]+int(.19*SR)]
    if match:
        bins=np.flatnonzero(np.max(abs(w[:len(w)//441*441].reshape(-1,441)),axis=1)>.009*np.max(abs(w)))
        for a,b in reversed(list(zip(bins,bins[1:]))):
            if b-a<70:continue
            # Keep a short thinking pause after the question in the comparison passage.
            keep=87 if 5.7<a/100<8.8 else 54
            if b-a>keep:
                m=((b+a)//2)*441
                d=(b-a-keep)*441
                i=m-d//2
                j=i+d
                f=np.linspace(0,1,220)
                w=np.r_[w[:i],w[i:i+220]*(1-f)+w[j:j+220]*f,w[j+220:]]
    w[:441]*=np.linspace(0,1,441)
    w[-1323:]*=np.linspace(1,0,1323)
    db,pk=loudness(w)
    if math.isfinite(db):w*=10**((-18-db)/20)
    w=np.sign(w)*(np.minimum(abs(w),.62)+.17*np.tanh(np.maximum(0,abs(w)-.62)/.17))
    return w
def make(text,voice,seed=None,prompt=None,style='auto'):
    style=choose(voice,text,style)
    if voice in edge:
        sp,rate,pitch=edge[voice]
        if style!='classic':rate,pitch=settings(voice,style)
        # Use the newer tested client when available without changing system packages.
        for d in [Path(os.environ.get('TEMP','.'))/'codex-lecture-voice',Path(__file__).resolve().parent/'vendor']:
            if (d/'edge_tts').exists():sys.path.insert(0,str(d))
        import edge_tts
        async def run(p):
            await asyncio.wait_for(edge_tts.Communicate(text,voice=sp,rate=rate,pitch=pitch,receive_timeout=30).save(str(p)),timeout=60)
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'speech.mp3'
            asyncio.run(run(p))
            return shape(decode(p),SR,voice,style)
    from design import Voice,presets
    inst,sd=presets[voice[1:]]
    return signal.resample_poly(Voice().generate(text,prompt or inst,sd if seed is None else seed,limit=max(320,len(text)*6)),147,80)
def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('--voice',required=True,choices=[*edge,'QM','QF'])
    cli.add_argument('--text',required=True)
    cli.add_argument('--style',choices=['auto','greeting','ask','tell','math','classic'],default='auto')
    cli.add_argument('--out',type=Path,required=True)
    cli.add_argument('--seed',type=int)
    cli.add_argument('--prompt')
    opts=cli.parse_args()
    if opts.out.suffix.lower()!='.wav' or opts.out.exists():cli.error('Choose a new .wav file.')
    if not opts.text.strip():cli.error('Text is empty.')
    if opts.voice in edge and (opts.seed is not None or opts.prompt):cli.error('Only QM and QF support seed and prompt.')
    w=finish(make(opts.text,opts.voice,opts.seed,opts.prompt,opts.style),False)
    opts.out.parent.mkdir(exist_ok=True,parents=True)
    wavfile.write(opts.out,SR,np.int16(w*32767))
    print(opts.voice,opts.out,round(len(w)/SR,2),'s')
if __name__=='__main__':main()
