from warm_cast import *
import retone as prev
base=Path('voice_young')
old=base/'voice.wav'
draft=warm/'수정본.mp4'
older=base/'끝나는 소수의 비밀 - 이전 오렌지.mp4'
alt={0:'선생님... 주스 기계에 뭘 입력해야 하죠?',4:'네! 근데, 한 잔의 양을 리터 단위로 입력해야 해요.',12:'그럼, 음의 정수도 유리수예요?',38:'그런데 매번 끝까지 나눠 봐야 알 수 있어요?',102:'아, 약분부터 해야죠!'}
def sample(i):
 if i in alt:
  reads[i]=alt[i]
  w=raw(i,'F3',7091,k=1.04 if i in [0,12] else 1,suffix='b')
  if i==0:w=np.r_[w[:int(.77*sr)],w[int(.93*sr):]]
  if i==4:w=np.r_[w[:int(.47*sr)],w[int(.58*sr):]]
 else:
  w=raw(i,'F3')
 return w
def soften(i):
 w=sample(i)
 y=align(i,w,228,1.07,.968)
 # Keep the final vowel audible as it tapers away.
 z=np.flatnonzero(abs(y)>.028)
 assert len(z)>0
 a=z[-1]
 mask=np.arange(len(y))
 f=np.clip((mask-a+sr*.155)/(sr*.175),0,1)
 y*=1.-(.12 if rows[i]['text'].endswith('?') else .095)*f*f*(3-2*f)
 save(warm/rows[i]['wav'],y)
def assemble():
 voice=load(old)
 start=0
 parts=[]
 for i,row in enumerate(rows):
  a=load(base/row['wav']);n=len(a)
  assert np.array_equal(voice[start:start+n],a)
  if i in female:
   y=load(warm/row['wav'])
   assert len(y)==n
   voice[start:start+n]=y
   parts.append(y)
  assert abs(start/sr-cues[i]['start'])<.00051
  assert abs((start+n)/sr-cues[i]['end'])<.00051
  start+=n+round(sr*row['gap_ms']/1000)
 assert start==len(voice)
 print(len(voice),len(parts))
 save(warm/'voice.wav',voice)
 for n in range(0,len(parts),12):play(str(warm/f'check{n}.mp3'),parts[n:n+12])
def build():
 prev.out=warm;prev.backup=older;prev.dst=draft
 prev.mux()
 prev.check()
def verify():
 a=load(old);b=load('voice/voice.wav')
 assert len(a)==len(b)
 count=0
 for i,row in enumerate(rows):
  x=round(cues[i]['start']*sr);y=round(cues[i]['end']*sr)
  equal=np.array_equal(a[x:y],b[x:y])
  assert equal==(i not in female),(i,equal)
  if equal:count+=1
 print('identical male cues:',count,'replaced female cues:',len(rows)-count)
 assert prev.video_hash(older)==prev.video_hash(prev.src)
 print('identical video')
if __name__=='__main__':
 for arg in sys.argv[1:]:
  if arg=='process':
   for i in female:soften(i)
  else:globals()[arg]()
