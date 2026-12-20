from voice_cast import *
from tryvoice import engine
from retone import rows,cues,stats
from functools import lru_cache
from scipy.ndimage import gaussian_filter1d
warm=Path('voice_warm')
warm.mkdir(exist_ok=True)
picks=[0,4,12,38,102]
female=[i for i,row in enumerate(rows) if row['who']=='F4']
reads={
 0:'선생님, 주스 기계에 뭘 입력해야 하죠?',
 4:'네, 근데 한 잔의 양을 리터 단위로 입력해야 해요.',
 5:'소수점 아래로 아무리 길게 써도, 끝은 있어야 한대요.',
 12:'그럼 음의 정수도 유리수예요?',
 38:'그런데, 매번 끝까지 나눠 봐야 알 수 있어요?',
 73:'첫 번째 오는, 한 번만 나오잖아요.',
 102:'아, 약분부터 해야죠.',
}
@lru_cache
def model():return engine()
@lru_cache
def voice(code):
 t=model()
 v=t.get_voice_style(voice_name=code)
 base=t.get_voice_style(voice_name='F4')
 return type(v)(v.ttl,base.dp)
def raw(i,code='F3',seed=5301,k=1,suffix=''):
 file=warm/f'{code}_{i:02}{suffix}.wav'
 if file.exists():return load(file)
 text=reads.get(i,rows[i]['say'])
 np.random.seed(seed+i)
 w=model().synthesize(text,voice_style=voice(code),lang="ko",total_steps=18,speed=L[i][3]*k)[0].ravel()
 y=signal.sosfilt(signal.butter(2,90,fs=sr,btype='highpass',output='sos'),w)
 nz=np.flatnonzero(abs(y)>.006*np.max(abs(y)))
 y=y[max(0,nz[0]-int(sr*.041)):nz[-1]+int(sr*.076)]
 y*=.122/np.sqrt((y*y).mean())
 sf.write(file,y,sr,subtype='FLOAT')
 return y
def align(i,w,goal=229,form=1.08,range_factor=.94):
 og=load(f'voice_young/{i:02}.wav')
 left=round((.274 if i==0 else .034)*sr);right=round(.048*sr)
 want=len(og)-left-right
 r=len(w)/want
 s=pm.Sound(w,sampling_frequency=sr)
 f0=stats(w,True)
 target=goal*(f0/188)**.45
 y=call(s,'Change gender',117,485,form,target,range_factor,1/r).values[0]
 y=np.pad(y,(0,max(0,want-len(y))))[:want]
 y=signal.sosfilt(signal.butter(2,108,fs=sr,btype='highpass',output='sos'),y)
 y=y-.138*signal.sosfilt(signal.butter(1,[2400,6300],fs=sr,btype='bandpass',output='sos'),y)
 y*=.119/(np.sqrt(np.mean(y*y))+.00001)
 y=.97*np.tanh(y/.97)
 y[:385]*=np.linspace(0,1,385); y[-860:]*=np.linspace(1,0,860)
 y=np.pad(y,(left,right))
 print(i,len(og),round(r,3),round(f0,1),round(stats(y,True),1),flush=True)
 return y
if __name__=='__main__':
 for code in sys.argv[1:]:
  result=[]
  for i in picks:
   w=raw(i,code)
   result.append(align(i,w))
  play(str(warm/f'{code}_preview.mp3'),result)
