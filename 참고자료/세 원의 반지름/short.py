import render as r
from render import *
class Short(Film):
 def frame(self,i,t,u,talk,cap,dots):
  self.start();self.c.resetMatrix()
  self.text('도전!  수학의 세계로',540,135,52,T)
  self.text('두 점 사이가 45 cm일까?',540,267,87,N,945)
  self.line([(116,362),(515,351),(939,359)],Y,11,1,2)
  last=i==26
  self.scene(26 if last else 60 if i in (2,5,9) else i,u,t,492,1030,8.45)
  if i==2:self.text('반지름  36 cm와 9 cm',540,1190,48,T,500)
  if i==5:self.text('바닥에 닿는 두 점',540,1190,48,T,500)
  a=ramp(t,end-4.1,end-3.7)
  self.person(162-44*a,1440,.76,t,'smile',('down','open'),(1,-.3),talk*(rows[i][0]=='01'))
  self.buddy(918+46*a,1440,.84,t,'smile',talk*(rows[i][0]=='B'))
  if dots>=0:
   for j in range(3):self.oval(476+64*j,1284,16,16,Y,a=1-.86*ramp(dots,j/3,(j+1)/3))
  elif last:
   self.text('작은 원의 반지름은?',540,1219,58,N,563)
   self.text('본편에서 같이 풀어요',540,1330,68,C,550)
   self.line([(258,1390),(564,1380),(810,1386)],Y,8,1,2)
  elif i==9:self.text('36 + 9 = 45',540,1264,60,N,409,M)
  elif i not in (2,5):
   self.text('풀이 확인',540,1192,48,T)
   s={12:'빗변은 45 cm',17:'36 − 9 = 27',18:'45² − 27²',20:'45² − 27² = 1296',25:'가로는 36 cm'}[i]
   self.text(s,540,1300,62,C,412,hand if i in (12,25) else M)
  if len(cap)>16:
   k=min([k for k,c in enumerate(cap) if c==' '],key=lambda k:abs(k-len(cap)/2))
   self.text(cap[:k],530,1534,55,INK,906,bold);self.text(cap[k+1:],530,1610,55,INK,906,bold)
  elif cap:self.text(cap,530,1565,55,INK,905,bold)
  return self.finish()
cs=json.loads(Path('cues.json').read_text('utf8'))
pcm=sf.read('mix.wav',dtype='float32')[0]
r.order=[2,5,9,12,17,18,20,25,26];r.pause={9};r.cues=[];samps=[];end=0
for i in r.order:
 s,e,b,c=cs[order.index(i)];dur=e-s
 if i==26:dur=0;c=''
 frames=round((dur+(2.1 if i==9 else 3.73 if i==26 else .27))*15)
 audio=pcm[round(s*48000):round(e*48000)] if dur else np.zeros(0)
 samps.extend([audio,np.zeros(frames*3200-len(audio))]);r.cues.append((end,end+max(dur,.01),end+frames/15,c));end+=frames/15
r.pcm=np.concatenate(samps);sf.write('short.wav',r.pcm,48000)
Path('../쇼츠.srt').write_text('\n'.join(f'{j+1}\n{stamp(s)} --> {stamp(e)}\n{c}\n' for j,(s,e,b,c) in enumerate(r.cues) if c),'utf8')
print(end,flush=True)
import inspect
exec(inspect.getsource(r.encode).replace('mix.wav','short.wav'),r.__dict__)
r.encode('../쇼츠_두 점 사이가 45cm일까.mp4',1080,1920,0,end,Short(1080,1920).frame)
