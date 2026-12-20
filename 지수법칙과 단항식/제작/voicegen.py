from lines import *
import sys,os,json,subprocess,shutil,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'영상도구'))
from lecture_runtime import voice_model
import numpy as np,soundfile as sf,imageio_ffmpeg
from scipy import signal
ff=imageio_ffmpeg.get_ffmpeg_exe()
root=Path('voice')
def synth(ids):
 t=voice_model()
 sr=t.sample_rate
 voices={k:t.get_voice_style(voice_name=k) for k in ['M4','F1']}
 for i in ids:
  key,sub,say,speed,gap=L[i]
  np.random.seed(int(os.getenv('SEED',4421))+i)
  y,_=t.synthesize(say,voice_style=voices[key],lang='ko',total_steps=20,speed=speed)
  w=signal.sosfilt(signal.butter(2,65,fs=sr,btype='highpass',output='sos'),y.ravel())
  nz=np.flatnonzero(abs(w)>.006*np.max(abs(w)))
  w=w[max(0,nz[0]-int((.36 if i==0 else .094)*sr)):nz[-1]+int(.165*sr)]
  w[:441]*=np.linspace(0,1,441);w[-1200:]*=np.linspace(1,0,1200)
  w=signal.resample_poly(w,101 if key=='M4' else 103,100)
  u=np.clip((np.arange(len(w))-(len(w)-.35*sr))/(.19*sr),0,1)
  w*=1.-.08*u*u*(3-2*u)
  q=subprocess.run([ff,'-hide_banner','-nostats','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','loudnorm=I=-16:TP=-2:LRA=8:print_format=json','-f','null','-'],input=w.astype('<f4').tobytes(),capture_output=True,check=True).stderr.decode('utf8')
  db=float(json.loads(q[q.rindex('{'):q.rindex('}')+1])['input_i'])
  w*=10**((-15.3-db)/20)
  w=np.sign(w)*(np.minimum(abs(w),.64)+.18*np.tanh(np.maximum(abs(w)-.64,0)/.18))
  sf.write(root/f'{i:03}.wav',w,sr,subtype='PCM_16')
  print(i,round(len(w)/sr,2),sub,flush=True)
def mix():
 files=[{'who':r[0],'text':r[1],'say':r[2],'wav':f'{i:03}.wav','gap_ms':round(r[4]*1000)} for i,r in enumerate(L)]
 (root/'lines.json').write_text(json.dumps(files,ensure_ascii=False,indent=2),encoding='utf8')
 with tempfile.TemporaryDirectory() as tmp:
  out=Path(tmp)/'mix'
  subprocess.run([sys.executable,str(Path(__file__).resolve().parents[2]/'.agents/skills/korean-lecture-sync/scripts/sync.py'),str(root/'lines.json'),str(out)],check=True)
  for p in out.iterdir():shutil.copyfile(p,root/p.name)
  shutil.copyfile(root/'captions.srt','../지수법칙과 단항식.srt')
 subtitles=json.loads((root/'cues.json').read_text(encoding="utf8"))
 req=dict(workspace=str(Path.cwd()),operation='generate',subtitle=subtitles,format='srt',output_path='qa/check.srt')
 Path('request.json').write_text(json.dumps(req),encoding='utf8')
 src=Path(__file__).resolve().parents[2]/'.agents/skills/subtitle-skill/src'
 subprocess.run([sys.executable,'-m','subtitle_skill','run','request.json','--json'],env={**os.environ,'PYTHONPATH':str(src)},check=True)
if __name__=='__main__':
 if sys.argv[1:]!=['mix']:synth(list(map(int,sys.argv[1:])) or range(len(L)))
 mix()
