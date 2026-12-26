from movie import *
import soundfile as sf,subprocess,imageio_ffmpeg,av
ids=[16,17,18,19,20,21,30]
audio=[];ends2=[];begins=[]
for i in ids:
 w,sr=sf.read(f'voice/{i:03}.wav')
 start=sum(map(len,audio))
 audio.append(w)
 begins.append(start/sr)
 ends2.append((start+len(w))/sr)
 audio.append(np.zeros(round(sr*({16:1.89,21:.65,30:.78}.get(i,.16)))))
length=sum(map(len,audio))/sr
class Quiz(Bakery):
 def draw(self,t):
  self.start()
  self.c.resetMatrix();self.c.scale(self.w/900,self.h/1600)
  j=bisect.bisect_right(begins,t)-1;i=ids[j]
  dt=t-begins[j];tm=starts[i]+dt;self.t=tm
  u=lambda k,d=0,w=.47:ramp(t,begins[k]+d,begins[k]+d+w)
  if i!=30:
   self.label('어디까지 제곱할까?',435,180,82,C)
   self.under(430,249,548,A,1)
   self.eq('(2x)^2',431,364,138,C)
   self.under(408,453,226,R,u(0,2.5))
   split=u(2,.13,.91)
   for k in range(4):
    x=432+(2*(k%2)-1)*(101+12*split);y=703+(2*(k//2)-1)*(101+12*split)
    self.box(x,y,202,202,'ffe3a0',C,7,1,3)
    self.grid(x,y,3,3,60,1-u(3,.37*k))
    self.eq('x^2',x,y,84,C,u(3,.37*k))
   self.eq('x',165,590,71,C,split)
   self.eq('x',315,462,63,C,0)
   self.eq('x',165,817,71,C,split)
   self.eq('2x^2',249,1038,91,R,1-u(3))
   self.label('또는',425,1036,56,DIM,1-u(3))
   self.eq('4x^2',611,1038,91,G,1-u(3))
   self.eq('?',139,1031,73,R,u(1,.75)*(1-u(3)))
   self.label('정사각형이 네 칸!',432,1034,67,G,u(3)*(1-u(4)))
   self.eq('2^2×x^2',325,1030,88,C,u(4))
   self.eq('=&4x^2',606,1030,89,C,u(5))
   self.under(643,1094,158,A,u(5,.6))
  else:
   self.label('본편에서 이어 풀기',430,192,69,G)
   self.under(430,251,448,A,1)
   self.label('두 봉지를 빼면?',430,390,89,C)
   for k in range(2):
    self.packet(265+327*k,725,1,1.78)
    for n in range(4):
     self.cookie(265+327*k+(n%2-.5)*79,725+(n//2-.5)*67,31,n==3)
   self.eq('(2x)^2!-2(x+1)',430,992,88,C,1,732)
  self.person(113,1370,.49,tm,'ask' if i==16 else 'smile',('down','point'),(1,-1),speaking(tm) if L[i][0]=='M4' and t<=ends2[j] else 0)
  self.baker(738,1370,.55,tm,'ask' if i==17 else 'smile',('think' if i==17 else 'down','down'),(-1,-1),speaking(tm) if L[i][0]=='F1' and t<=ends2[j] else 0,2,0,0)
  pairs=[('첫 단계는 거듭제곱이에요.','제곱이 어디까지 걸릴까요?'),('x만 제곱하면','2x² 아닌가요?'),('한 변이 x인 정사각형으로','나눠 볼게요.'),('위에 두 칸, 아래에 두 칸.','네 칸이네요!'),('맞아요. 괄호로 묶인','2와 x가 모두 제곱돼요.'),('그래서 4x²이에요.','2x²이면 딱 절반이죠.'),('두 봉지를 통째로 빼면','덤은 어떻게 될까요?')]
  if t<ends2[j]:
   for k,z in enumerate(pairs[j]):
    self.txt(z,430,1201+59*k,min(43,452/ft(body,44).measureText(z)*44),DARK,body)
  elif j==0:self.label('예상해 보세요',432,1250,56,A)
  return self.finish()
if __name__=='__main__':
 q=Quiz(1080,1920)
 if sys.argv[1:]:
  a=[cv2.resize(q.draw(begins[j]+1.93),(288,512),interpolation=cv2.INTER_AREA) for j in [0,1,3,5,6]]
  cv2.imwrite('qa/short.jpg',np.hstack(a));quit()
 sf.write('qa/quiz.wav',np.concatenate(audio),sr)
 f=av.open('qa/quiz.mp4','w');v=f.add_stream('libx264',rate=30)
 v.width=1080;v.height=1920;v.pix_fmt='yuv420p';v.thread_count=2
 v.options={'preset':'veryfast','crf':'17','x264-params':'keyint=90:scenecut=0'}
 for i in range(math.ceil(length*30)):
  fr=av.VideoFrame.from_ndarray(cv2.cvtColor(q.draw(i/30),cv2.COLOR_BGRA2YUV_I420),format='yuv420p');fr.pts=i
  for pkt in v.encode(fr):f.mux(pkt)
 for pkt in v.encode():f.mux(pkt)
 f.close()
 subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-i','qa/quiz.mp4','-i','qa/quiz.wav','-c:v','copy','-c:a','aac','-ar','48000','-b:a','160k','-movflags','+faststart','../쇼츠_어디까지 제곱할까.mp4'],check=True)
