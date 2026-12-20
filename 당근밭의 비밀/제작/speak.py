import sys,os,json,subprocess,wave
from pathlib import Path
import numpy as np
from scipy import signal
from lines import LINES
from audition import engine
from functools import lru_cache
from imageio_ffmpeg import get_ffmpeg_exe
def save(path,sr,x):
 with wave.open(str(path),'wb') as w:
  w.setparams((1,2,sr,0,'NONE','not compressed'))
  w.writeframes((np.clip(x,-.998,.998)*32767).astype('<i2').tobytes())
def synth(indices):
 t=engine()
 v=t.get_voice_style(voice_name='F4')
 sr=t.sample_rate
 for i in indices:
  text,say,speed,gap=LINES[i]
  np.random.seed(938+i)
  w,_=t.synthesize(say,voice_style=v,lang='ko',total_steps=18,speed=speed*.892)
  y=w.ravel()
  y=signal.sosfilt(signal.butter(2,72,fs=sr,btype='highpass',output='sos'),y)
  gate=np.flatnonzero(abs(y)>.006*np.max(abs(y)))
  y=y[max(0,gate[0]-2700):gate[-1]+4700]
  y*=.132/max(np.sqrt(np.mean(y*y)),.001)
  y=.87*np.tanh(y/.87)
  y[:360]*=np.linspace(0,1,360)
  y[-620:]*=np.linspace(1,0,620)
  save(f'voice/{i:02}.wav',sr,y)
  print(i,round(len(y)/sr,2),flush=True)
def assemble():
 root=Path('voice')
 files=[{'text':r[0],'say':r[1],'wav':f'{i:02}.wav','gap_ms':int(r[3]*1000)} for i,r in enumerate(LINES)]
 (root/'lines.json').write_text(json.dumps(files,ensure_ascii=False,indent=2),encoding='utf8')
 import tempfile,shutil
 with tempfile.TemporaryDirectory() as tmp:
  out=Path(tmp)/'mix'
  subprocess.run([sys.executable,str(Path(__file__).resolve().parents[2]/'.agents/skills/korean-lecture-sync/scripts/sync.py'),str(root/'lines.json'),str(out)],check=True)
  for p in out.iterdir(): shutil.copyfile(p,root/p.name)
 subprocess.run([get_ffmpeg_exe(),'-y','-loglevel','error','-i','voice/voice.wav','-ar','24000','-b:a','80k','qa/preview.mp3'],check=True)
if __name__=='__main__':
 args=sys.argv[1:]
 if args!=['mix']:synth(list(map(int,args)) if args else range(len(LINES)))
 assemble()
