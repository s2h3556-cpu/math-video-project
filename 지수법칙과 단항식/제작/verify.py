from publish import *
from scipy import signal
import av,subprocess,imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
fpath='../지수법칙과 단항식.mp4'
def checkSRT():
 data=Path('../지수법칙과 단항식.srt').read_text(encoding='utf8').strip()
 assert data==Path('qa/check.srt').read_text(encoding='utf8').strip()
 assert len(data.split('\n\n'))==len(L)
 last=0
 for i,part in enumerate(data.split('\n\n')):
  k,ts,t=part.splitlines()
  assert int(k)==i+1 and t==L[i][1]
  assert ft(body,39).measureText(t)<1440
  assert 0 not in ft(body,39).textToGlyphs(t)
  def conv(x):
   h,m,s=x.split(':');return 3600*int(h)+60*int(m)+float(s.replace(',','.'))
  a,b=map(conv,ts.split(' --> '))
  assert last<=a<b and abs(a-starts[i])<.001 and abs(b-ends[i])<.001
  last=b
 print('SRT verified',len(L))
def video():
 checkSRT()
 v=av.open(fpath);vs=v.streams.video[0];ads=v.streams.audio[0]
 print('streams',vs.frames,vs.average_rate,float(vs.duration*vs.time_base),float(ads.duration*ads.time_base),len(track)/hz)
 assert vs.frames==N and abs(float(vs.duration*vs.time_base)-N/30)<.03
 assert abs(float(ads.duration*ads.time_base)-len(track)/hz)<.03
 with open(fpath,'rb') as inp:
  hdr=inp.read(2000000);assert 0<hdr.index(b'moov')<hdr.index(b'mdat')
 p=Movie()
 def one(index):
  v.seek(int(index/30/vs.time_base),stream=vs,backward=True)
  for fr in v.decode(vs):
   if fr.time+.01666>=index/30:
    return fr
 def compare(idx):
  fr=one(idx)
  ax=fr.to_ndarray(format='bgr24')
  ref=p.render(idx/30)[:,:,:3]
  dist=np.abs(cv2.absdiff(ax,ref)).mean()
  assert abs(fr.time-idx/30)<.01667 and dist<5,(idx,fr.time,dist)
  return cv2.resize(ax,(400,225),interpolation=cv2.INTER_AREA),dist
 arr=[];scores=[]
 for i in chapters:
  idx=math.ceil(max(0,starts[i]-.08)*30)
  a,e=compare(idx+30)
  scores.append(e)
  assert 0<=idx/30-int(max(0,starts[i]-.08))<1.04
  print(timecode(i),round(idx/30,3),chapters[i],round(e,3),flush=True)
  j=list(scenes.values())
  end=(j+[len(L)])[j.index(i)+1]-1
  b,e=compare(int((ends[end]-.37)*30));arr.append(b)
  scores.append(e)
 for i in [0,N-1]:compare(i)
 cv2.imwrite('qa/complete.jpg',np.vstack([np.hstack(arr[i:i+4]) for i in range(0,len(arr),4)]))
 print('20 scenes, maximum mean frame diff',max(scores))
 v.close()
def audio():
 r=subprocess.run([ff,'-v','error','-i',fpath,'-vn','-ac','1','-ar',str(hz),'-f','f32le','-'],check=True,capture_output=True)
 x=np.frombuffer(r.stdout,dtype='<f4')
 corrs=[];lags=[]
 for c in cues:
  a=int((c['start']+.05)*hz);b=int((c['end']-.05)*hz)
  u=track[a:b];v=x[a:b]
  corrs.append(np.corrcoef(u,v)[0,1])
  lags.append(signal.correlate(u,v,method='fft').argmax()-len(v)+1)
 print(len(corrs),'lines, min correlation',min(corrs),'max shift samples',max(map(abs,lags)),'peak',np.max(abs(x)))
 assert max(map(abs,lags))<=3 and min(corrs)>.98 and np.max(abs(x))<1.
def scan():
 r=subprocess.run([ff,'-hide_banner','-nostats','-threads','4','-i',fpath,'-vf','scale=480:270:flags=fast_bilinear,blackdetect=d=0.45:pix_th=0.10,freezedetect=n=-60dB:d=2','-af','ebur128=peak=true:framelog=verbose,silencedetect=noise=-40dB:d=1.5','-f','null','-'],capture_output=True,check=True)
 txt=r.stderr.decode('utf8',errors='replace')
 Path('qa/scan.txt').write_text(txt,encoding='utf8')
 print(txt[txt.index('Stream mapping:'):])
 assert 'black_start' not in txt and 'freeze_start' not in txt
 assert float(re.search(r'Peak:\s+(-?\d+\.\d+)',txt).group(1))<=-1.
if __name__=='__main__':
 for fn in sys.argv[1:]:globals()[fn]()
