"""새 음색을 원본과 같은 길이로 생성하고 오디오 트랙만 교체한다."""
import hashlib,wave
from voice_cast import *
import av
src=Path('../끝나는 소수의 비밀.mp4')
backup=Path('voice/끝나는 소수의 비밀 - 이전 음성.mp4')
dst=out/'수정본.mp4'
settings={'F4':(1.238,1.116,1.026),'M3':(1.245,1.078,1.022)}
rows=json.loads(Path('voice/lines.json').read_text(encoding='utf8'))
cues=json.loads(Path('voice/cues.json').read_text(encoding='utf8'))['cues']
def stats(w,female):
 f=pm.Sound(w,sampling_frequency=sr).to_pitch(pitch_floor=115 if female else 67,pitch_ceiling=530 if female else 340).selected_array['frequency']
 return float(np.median(f[f>0]))
def change(n):
 row=rows[n];female=row['who']=='F4'
 w=load(Path('voice')/row['wav'])
 y=transform(w,female,*settings[row['who']])
 assert len(w)==len(y)
 pk=np.max(abs(y))
 if pk>.925:y*=.925/pk
 save(out/row['wav'],y)
 a=stats(w,female);b=stats(y,female)
 def env(x):
  return np.linalg.norm(x[:(len(x)//882)*882].reshape(-1,882),axis=1)
 return (n,row['who'],a,b,b/a,float(np.corrcoef(env(w),env(y))[0,1]),float(pk))
def work():
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(3) as p:
  vals=list(p.map(change,range(len(rows))))
 (out/'settings.json').write_text(json.dumps({'settings':settings,'report':vals},indent=1))
 for who in settings:
  s=np.array([r[2:] for r in vals if r[1]==who]);print(who,len(s),'median',np.round(np.median(s,0),3),'worst',np.round(np.min(s,0),3),'max',np.round(np.max(s,0),3))
 print('outliers',[r for r in vals if r[5]<.93 or abs(r[4]-settings[r[1]][0])>.08])
def mix():
 pos=0
 with wave.open(str(out/'voice.wav'),'wb') as f:
  f.setparams((1,2,sr,0,'NONE','not compressed'))
  for i,(row,cue) in enumerate(zip(rows,cues)):
   with wave.open(str(out/row['wav']),'rb') as fp:
    assert round(1000*pos/sr)==round(cue['start']*1000)
    f.writeframesraw(fp.readframes(fp.getnframes()))
    pos+=fp.getnframes()
    assert round(1000*pos/sr)==round(cue['end']*1000)
    g=round(sr*row['gap_ms']/1000)
    f.writeframesraw(bytes(g*2))
    pos+=g
 with wave.open('voice/voice.wav','rb') as f:assert f.getnframes()==pos
 print('in sync',len(rows),pos,pos/sr)
 for j,indices in enumerate([[0,1,2,3,4,5,6],[9,10,11,12,13,16,17,21,26,29,33,38,45],[51,54,55,60,62,67,72,78,82,90,91,95],[100,101,102,103,105,109,110,114,115,116,117,118,121]]):
  play(str(out/f'testmix{j}.mp3'),[load(out/rows[i]['wav']) for i in indices])
def mux():
 original=backup if backup.exists() else src
 subprocess.run([ff,'-v','error','-y','-i',str(original),'-i',str(out/'voice.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-ar','48000','-c:a','aac','-b:a','160k','-map_metadata','0','-movflags','+faststart',str(dst)],check=True)
 subprocess.run([ff,'-v','error','-y','-i',str(dst),'-vn','-t','21.93','-b:a','144k','-ar','44100',str(out/'목소리 미리듣기.mp3')],check=True)
def video_hash(p):
 h=hashlib.sha256()
 with av.open(str(p)) as f:
  v=f.streams.video[0];a=f.streams.audio[0]
  pts=[]
  for pkt in f.demux(v):
   if pkt.size:
    h.update(bytes(pkt))
    pts.append((pkt.pts,pkt.dts,pkt.duration))
  return (h.hexdigest(),str(v.time_base),len(pts),a.duration,float(a.time_base),pts)
def check():
 old=backup if backup.exists() else src
 actual=dst if dst.exists() else src
 a=video_hash(old);b=video_hash(actual)
 print('original',a[:5],'result',b[:5],flush=True)
 assert a==b
 r=subprocess.run([ff,'-v','error','-i',str(actual),'-vn','-ac','1','-ar',str(sr),'-f','f32le','-'],check=True,capture_output=True)
 decoded=np.frombuffer(r.stdout,dtype='<f4')
 original=load(out/'voice.wav')
 corr=[];lag=[]
 for c in cues:
  a=int((c['start']+.05)*sr);b=int((c['end']-.05)*sr)
  x=original[a:b];y=decoded[a:b]
  corr.append(np.corrcoef(x,y)[0,1])
  lag.append(signal.correlate(x,y,method='fft').argmax()-len(y)+1)
 print(len(corr),'lines',min(corr),'min corr, lag samples',max(map(abs,lag)),'peak',np.max(abs(decoded)),flush=True)
 assert max(map(abs,lag))<=2 and min(corr)>.98 and np.max(abs(decoded))<1.
if __name__=='__main__':
 for arg in sys.argv[1:]:globals()[arg]()
