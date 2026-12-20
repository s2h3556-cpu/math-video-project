from tryvoice import *
from lines import L
import wave,json,tempfile,shutil
from scipy import signal
ff=imageio_ffmpeg.get_ffmpeg_exe()
def synth(ids):
 t=engine()
 sr=t.sample_rate
 voices={v:t.get_voice_style(voice_name=v) for v in ['M3','F4']}
 for i in ids:
  who,text,say,speed,pause=L[i]
  np.random.seed(1664+i)
  w,_=t.synthesize(say,voice_style=voices[who],lang='ko',total_steps=18,speed=speed)
  y=signal.sosfilt(signal.butter(2,70,fs=sr,btype='highpass',output='sos'),w.ravel())
  nz=np.flatnonzero(abs(y)>.006*np.max(abs(y)))
  y=y[max(0,nz[0]-int(sr*(.32 if i==0 else .074))):nz[-1]+int(sr*.138)]
  y*=.126/max(np.sqrt(np.mean(y*y)),.001)
  y=.905*np.tanh(y/.905)
  y[:360]*=np.linspace(0,1,360)
  y[-640:]*=np.linspace(1,0,640)
  with wave.open(f'voice/{i:02}.wav','wb') as out:
   out.setparams((1,2,sr,0,'NONE','not compressed'))
   out.writeframes((y*32767).astype('<i2').tobytes())
  print(i,round(len(y)/sr,2),text,flush=True)
def mix():
 root=Path('voice')
 files=[{'who':r[0],'text':r[1],'say':r[2],'wav':f'{i:02}.wav','gap_ms':round(r[4]*1000)} for i,r in enumerate(L)]
 (root/'lines.json').write_text(json.dumps(files,ensure_ascii=False,indent=2),encoding='utf8')
 with tempfile.TemporaryDirectory() as tmp:
  out=Path(tmp)/'mix'
  subprocess.run([sys.executable,str(Path(__file__).resolve().parents[2]/'.agents/skills/korean-lecture-sync/scripts/sync.py'),str(root/'lines.json'),str(out)],check=True)
  for p in out.iterdir():shutil.copyfile(p,root/p.name)
  shutil.copyfile(root/'captions.srt','../끝나는 소수의 비밀.srt')
 cues=json.loads((root/'cues.json').read_text(encoding="utf8"))['cues']
 for i,j in [(0,16),(16,29),(29,38),(38,52),(52,60),(60,72),(72,85),(85,100),(100,107),(107,122)]:
  subprocess.run([ff,'-y','-loglevel','error','-ss',str(cues[i]['start']),'-to',str(cues[j-1]['end']),'-i','voice/voice.wav','-ar','24000','-b:a','56k',f'qa/p{i}.mp3'],check=True)
if __name__=='__main__':
 if sys.argv[1:]!=['mix']:synth(list(map(int,sys.argv[1:])) or range(len(L)))
 mix()
