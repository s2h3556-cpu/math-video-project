from cast import *
from lines import L
import bisect,json,wave
from functools import lru_cache
C='354f80'; A='b96821'; G='3a7367'; V='694d87'; W='fff9ed'; DIM='85755e'; R='b84b37'
cues=json.loads((ROOT/'voice/cues.json').read_text(encoding='utf8'))['cues']
starts=[c['start'] for c in cues]; ends=[c['end'] for c in cues]
N=json.loads((ROOT/'voice/frames.json').read_text())['durationFrames']
with wave.open(str(ROOT/'voice/voice.wav'),'rb') as w:
 hz=w.getframerate()
 track=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype('float32')/32768
def at(n,d=0):return starts[n]+d
def speaking(t):
 i=round((t+.02)*hz);q=track[max(0,i-int(.031*hz)):i+int(.028*hz)]
 if len(q)==0:return 0
 return min(1,(float(np.sqrt((q*q).mean()))/.175)**.72)*(.78+.22*sin(t*39))
def active(t):return max(0,bisect.bisect_right(starts,t)-1)
class Stage(Cast):
 def u(self,i,d=0,dur=.43):return ramp(self.t,starts[i]+d,starts[i]+d+dur)
 def v(self,i,d=0,dur=.43):return max(0,pop(self.t,starts[i]+d,dur))
 def label(self,s,x,y,size=56,color=INK,a=1,ang=0):
  if a>0:self.txt(s,x,y+7*(1-a),size,color,hand,alpha=a,angle=ang)
 def num(self,s,x,y,size=68,col=C,a=1,font=M):
  if a>0:self.txt(str(s),x,y,size,col,font,alpha=a)
 def frac(self,x,y,n,b,h=60,col=C,alpha=1,den=None):
  if alpha<=0:return
  f=IT if n in ('a','x','b') else M
  w=max(ft(f,h).measureText(str(n)),ft(f,h).measureText(str(b)))+h*.35
  self.num(n,x,y-h*.575,h,col,alpha,f)
  self.line([(x-w/2,y),(x+w/2,y)],col,h*.048,alpha,.25)
  self.num(b,x,y+h*.542,h,den or col,alpha,f)
 def under(self,x,y,w,color=A,p=1):
  if p<=0:return
  self.push(x,y)
  self.line(f'M{-w/2} 1 Q{-w*.07} -5 {w/2} 0',color,4,.94,.8,p)
  self.line(f'M{-w*.36} 7 L{w*.28} 5',color,2,.58,.77,p)
  self.end()
 def mark(self,x,y,rx,ry,p=1,col=A):
  if p<=0:return
  self.push(x,y,rx/100,-4,ry/55)
  self.line('M-98 8 C-119 -74 93 -75 101 -9 C116 64 -101 78 -99 -5 Q-98 -19 -84 -27',col,4,.93,.68,p)
  self.end()
 def title(self,s,p=1,col=C):
  self.label(s,800,106,72,col,p)
  self.under(800,158,min(510,ft(hand,72).measureText(s)*.84),A,p)
 def arrow(self,x,y,X,Y,col=DIM,p=1,w=3):
  if p<=0:return
  d=hypot(X-x,Y-y)
  self.push(x,y,1,math.degrees(atan2(Y-y,X-x)))
  self.line([(0,0),(d*p,0)],col,w,.91,.6)
  if p>.28:self.line([(d*p-13,-8),(d*p,0),(d*p-13,8)],col,w,.91,.55)
  self.end()
 def dots(self,x,y,s,size,indices,col=C,p=1,ap=1,cent=True,high=(),ink=A):
  step=size*.56
  xx=x-(len(s)-1)*step/2 if cent else x
  for j,ch in enumerate(s):
   a=sat(p*len(s)-j)
   if a<=0:continue
   X=xx+j*step
   self.num(ch,X,y,size,ink if j in high else col,a)
   if j in indices and ap>0:
    b=sat(ap*len(indices)-indices.index(j))
    self.oval(X,y-size*(.48+.17*(1-b)),size*.066*b,size*.066*b,ink)
 def dash(self,x,y,w,h,p=1):
  for a,b,c,d in [(x,y,w,0),(x,y+h,w,0),(x,y,0,h),(x+w,y,0,h)]:
   count=round(hypot(c,d)/14)
   for j in range(count):
    self.line([(a+c*j/count,b+d*j/count),(a+c*(j+.56)/count,b+d*(j+.56)/count)],DIM,2.2,p,.34)
 def chip(self,x,y,n,col=C,s=1,a=1):
  if a<=0:return
  self.push(x,y,s)
  self.oval(0,0,46,46,col,col,2.1,a=.92*a)
  for k in range(-55,60,6):
   u=math.sqrt(40**2-k**2/4)/1.414
   self.line([(k*.35-u,k*.35+u),(k*.35+u,k*.35-u)],'fff6dd',1.8,.18*a,.84)
  self.num(n,0,-1,62,W,a);self.end()
