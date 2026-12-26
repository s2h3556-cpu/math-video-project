from scene import *
import wave,subprocess as sp,json,time
from imageio_ffmpeg import get_ffmpeg_exe
FF=get_ffmpeg_exe()
def run(*args):sp.run([FF,'-loglevel','error','-y',*map(str,args)],check=True)
def pipe(w,h,dest,rate=30):
 return sp.Popen([FF,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{w}x{h}','-r',str(rate),'-i','-','-threads','3','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(dest)],stdin=sp.PIPE)
def send(proc,frame):proc.stdin.write(memoryview(cv2.cvtColor(frame,cv2.COLOR_BGRA2YUV_I420)).cast('B'))
def sound(out,data):
 with wave.open(str(out),'wb') as h:
  h.setparams((1,2,48000,0,'NONE',''));h.writeframes(data.astype('<i2').tobytes())
def clock(t):
 v=round(1000*t);return f'00:{v//60000:02}:{v//1000%60:02},{v%1000:03}'
def srt(name,caps):
 Path('../'+name+'.srt').write_text('\n'.join(f'{j+1}\n{clock(a)} --> {clock(b)}\n{cap}\n' for j,(a,b,cap) in enumerate(caps)),'utf8')
def mux(video,aud,name):
 run('-i',video,'-i',aud,'-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','../'+name+'.mp4')
name='연립일차방정식'
def load(f):return Path(f+'.txt').read_text('utf8').splitlines()
def gen(reuse=False,early=False):
 lines=load('script');subs=load('cues')
 assert len(lines)==len(subs)==43
 p=Film();starts=[0];caps=[];audio=[];clips=[]
 for i,(line,sub) in enumerate(zip(lines,subs)):
  if early and i>20:return
  wav=Path(f'voice/{i:02}.wav');qa=Path(f'qa/{i:02}.json')
  while not qa.exists() or not wav.exists() or qa.stat().st_mtime<wav.stat().st_mtime:time.sleep(3)
  words=json.loads(qa.read_text('utf8'))
  x=np.frombuffer(sp.check_output([FF,'-v','error','-i',str(wav),'-ar','48000','-ac','1','-f','f32le','-']),dtype='<f4')
  rms=np.sqrt(np.mean(x[:len(x)//480*480].reshape(-1,480)**2,axis=1));ind=np.flatnonzero(rms>.006)
  l=max(0,ind[0]-8)*480;r=min(len(x),(ind[-1]+11)*480)
  y=x[l:r];y=y*min(.88/abs(y).max(),.103/np.sqrt(np.mean(y*y)))
  y[:300]*=np.linspace(0,1,300);y[-300:]*=np.linspace(1,0,300)
  d=len(y)/48000;gap={0:.78,1:2,5:.7,11:2,14:2,17:1.3,20:1,24:2,28:.8,31:2,36:2,42:1.9}.get(i,.39)
  n=math.ceil((d+gap)*30)
  y=np.pad(y,(0,n*1600-len(y)));audio.append(y*32767)
  parts=sub.split('|');cuts=[0];T=starts[-1]/30
  if len(parts)==2:
   guess=d*len(parts[0])/(len(sub)-1)
   choices=[(v[0]-l/48000, v[0]-u[1],u[2]) for u,v in zip(words,words[1:]) if .8<v[0]-l/48000<d-.8]
   cuts.append(min(choices,key=lambda z:abs(guess-z[0])-.8*min(z[1],.55)-.66*(z[2][-1] in '.?!'))[0] if choices else guess)
  cuts.append(d+.08)
  caps.extend((T+a,T+b,s) for a,b,s in zip(cuts,cuts[1:],parts))
  dest=Path(f'qa/c{i:02}.mp4');clips.append("file '"+dest.name+"'")
  starts.append(starts[-1]+n)
  print(i,round(T,2),round(d,2),cuts,flush=True)
  if reuse and dest.exists() and dest.stat().st_mtime>wav.stat().st_mtime:continue
  if dest.exists() and dest.stat().st_mtime>max(wav.stat().st_mtime,Path('scene.py').stat().st_mtime,Path('cues.txt').stat().st_mtime,Path('make.py').stat().st_mtime):continue
  tmp=dest.with_suffix('.tmp.mp4');proc=pipe(p.w,p.h,tmp)
  for j in range(n):
   t=j/30;cap=next((s for a,b,s in zip(cuts,cuts[1:],parts) if a<=t<b),'')
   strength=np.sqrt(np.mean(y[j*1600:(j+1)*1600]**2))
   frame=p.frame(i,min(t/d,1),t if i==0 else T+t,cap,sat(strength*12)*(.64+.34*sin(29*t)),line.startswith('B'),n/30)
   send(proc,frame)
  proc.stdin.close();assert proc.wait()==0;tmp.replace(dest)
 Path('qa/list.txt').write_text('\n'.join(clips),'ascii')
 Path('qa/timing.json').write_text(json.dumps([starts,caps],ensure_ascii=False),'utf8')
 sound('voice/all.wav',np.concatenate(audio));srt(name,caps)
 run('-f','concat','-safe',0,'-i','qa/list.txt','-c','copy','qa/full.mp4')
 mux('qa/full.mp4','voice/all.wav',name)
if __name__=='__main__':gen()
