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
 def fruit(self,x,y,z,c):
  self.push(x,y,z)
  if c==A:
   self.oval(0,0,31,31,'ffa834',K,2.6)
   self.oval(0,0,25,25,'ffca63','fff5d7',3)
   for j in range(7):
    a=j*2*pi/7
    self.line([(0,0),(24*cos(a),24*sin(a))],'fff3ce',2)
   self.oval(0,0,4,4,'fff2d8')
  else:
   for i in range(3):
    for j in range(i+1):
     xx=23*(j-i/2); yy=23-i*20
     self.oval(xx,yy,13,13,'8160a5',K,2.2)
     self.oval(xx-4,yy-4,3,4,'d3b7d9')
  self.shape('M-3 -27 Q-31 -28 -30 -51 Q-7 -49 -3 -27Z','89a75e',K,2.1)
  self.end()
 def cup(self,x,y,z,col=A,fill=.8,straw=True):
  self.push(x,y,z)
  self.oval(0,4,53,7,'745539',a=.12)
  self.shape('M-52 -120 L52 -120 L39 -6 Q35 6 -39 -4Z','fffdf3',INK,3.4)
  if fill>.01:
   g=-11-102*fill; w=33+fill*12
   self.shape([(-w,g),(w,g),(33,-10),(-33,-10)],'ffb632' if col==A else '9271b7',None)
   self.oval(0,g,w,6,'ffd879' if col==A else 'b299d1')
  if straw:
   self.line([(14,-83),(24,-153),(48,-165)],K,10)
   self.line([(14,-83),(24,-153),(48,-165)],'dd856a' if col==A else G,6)
  self.line('M-34 -92 L-29 -38',W,5,.85)
  self.shape([(-57,-123),(-54,-113),(54,-113),(57,-123)],W,K,2.6)
  if fill>.1:self.fruit(0,-54,.64,col)
  self.end()
 def tap(self,x,y,z,col=A,p=1):
  self.push(x,y,z)
  tint='ffc04b' if col==A else '9a7ab8'
  self.shape('M-85 -182 Q-93 -180 -89 -145 L-79 -28 Q-78 -12 -40 -12 L40 -12 Q78 -12 79 -28 L89 -145 Q93 -180 85 -182Z','fffff5',K,3.2)
  h=-24-120*p;w=66+p*12
  self.shape([(-w,h),(w,h),(67,-25),(-67,-25)],tint,None)
  self.oval(0,h,w,7,'ffda85' if col==A else 'c8acd9')
  for j in range(5):
   self.line([(-75,-41-j*22),(-56-j%2*9,-41-j*22)],W,2.4)
  self.line('M69 -156 L63 -83',W,6)
  self.shape('M-91 -177 L-91 -188 Q-90 -202 -73 -202 L73 -202 Q91 -201 91 -183 L91 -177Z',col,K,3)
  self.oval(0,-206,16,9,col,K,2.8)
  self.fruit(0,-93,1.04,col)
  self.shape([(-73,-25),(73,-25),(73,0),(-73,0)],'88a2a4',K,3.2)
  self.shape([(-17,0),(17,0),(13,22),(-13,22)],'bed0c8',K,3.2)
  self.line([(13,7),(31,-8)],K,6)
  self.oval(32,-8,10,9,col,K,2.1)
  self.end()
 def counter(self,x,y,w):
  self.shape([(x-w/2,y),(x+w/2,y),(x+w/2-5,y+17),(x-w/2+4,y+17)],'e2bd87',INK,2.8)
  for j in range(6):
   X=x-w*.47+j*w/6
   self.line([(X,y+9+j%2*3),(X+54+j*3,y+7)],TAUPE,1.65,.63,.5)
 def machine(self,x,y,scale,word,col=C):
  self.push(x,y,scale)
  self.shape('M-166 -49 Q-166 -62 -149 -62 L150 -62 Q166 -62 166 -48 L166 51 Q166 65 149 65 L-151 65 Q-166 65 -166 49Z','84a39b',K,3)
  self.shape([(-146,-43),(145,-43),(145,43),(-146,43)],'fcf6d8',K,2.5)
  self.num(word,0,-2,60,col)
  self.end()
 def players(self):
  t=self.t;i=active(t);go=L[i][0]=='M3'
  tc=t-at(i);end=ends[i]-t
  emph=i in (3,6,12,16,22,25,32,34,38,39,47,52,60,61,68,79,83,92,98,101,107,111,115)
  peak=i in (17,26,36,45,55,59,64,67,69,71,76,78,86,91,95,102,105,106,109,114,117,121)
  first=self.u(0,2.18,.76)
  cut=self.u(6,3.75,.69)
  big=1-cut
  close=self.u(121,0,.54)
  turn=self.u(7,-.2,.4)
  for teacher in (True,False):
   d=1 if teacher else -1
   speak=go==teacher
   mood='smile';gesture='down'
   if speak:
    mood='ask' if emph else ('joy' if peak and tc<.65 else 'smile')
    gesture='think' if emph else ('open' if i%3==0 else 'point')
    if peak:gesture='raise' if tc<1.4 else 'open'
    if tc>1.48 and (i%3==1 or emph):gesture='open'
    if end<-.08:gesture='think' if emph else 'down'
   elif emph:mood='think';gesture='think'
   elif peak and tc>.47 and tc<1.21:mood='joy'
   if i in [30,31,33,37,44,49,50,54,63,65,66,70,74,75,77,80,81,82,84,85,90,94,96,97,104,110,113,119,120] and speak:gesture='point'
   if teacher and i in [9,12,23,32,38,52,60,69,76,79,86,95,98,101,108,115,117]:gesture='cross'
   if not teacher and i in [0,2,5,20,26,35,64,76,79,101,117]:mood='wow' if tc<.62 else 'ask'
   if not teacher and i==0:gesture='raise'
   if i==121:
    mood='joy' if (tc<.9 or 3.3<tc<4.1) else 'smile'
    gesture='cross' if teacher else 'raise'
   pair=(('down',gesture) if teacher else (gesture,'down'))
   if gesture=='cross':pair=('cross','cross')
   if teacher and t<2.7:pair=('v','down')
   if i==121 and not teacher:pair=('raise','raise')
   x=162+big*102+close*158 if teacher else 1438-big*104-close*160
   z=(.80+.52*big+.33*close) if teacher else (.845+.53*big+.37*close)
   if not teacher and i==0:z+=.07*(1-first)
   y=706+big*24+close*20
   shift=-.68 if i in (1,4,10,14,17,19,23,30,35,40,43,44,48,52,54,60,62,63,68,72,75,79,87,92,96,100,101,108,119) else (.18 if i in (15,20,21,26,28,32,33,37,42,51,56,59,67,71,78,85,91,95,99,106,114,117,120,121) else -.28)
   gaze=(.95*d,shift)
   if (i in (0,6,12,16,22,29,34,38,39,47,52,59,60,68,79,92,96,102,107,118,119,120,121) and speak and (tc<1.25 or end<.65)) or (teacher and (t<1.65 or i==121)):gaze=(0,0)
   tilt=(5.8 if emph else 2.7)*sin(1.87*t+d)+d*(-3 if speak else 1.6)
   q=sat(tc/.53);hop=4*q*(1-q)*(21 if peak and speak else 0)
   f=self.person if teacher else self.citrus
   f(x,y,z,t,mood,pair,gaze,speaking(t) if speak else 0,tilt,hop,lift=shift*40+sin(t*4)*5)
   if peak and speak and 0<tc<1.06:
    self.sparkle(x-d*z*114,y-z*(383 if teacher else 280),sin(tc/1.06*pi)*16)
   if emph and speak and .1<tc<1.75 and i!=3:
    self.label('?',x-d*91*z,y-z*(444 if teacher else 364)+4*sin(5*t),71*z,A,ramp(tc,.1,.3)*(1-ramp(tc,1.32,1.75)),ang=-d*9)
 def init(self,t):
  self.t=t;self.start()
 def out(self):
  t=self.t
  i=active(t)
  if t<ends[i]:self.txt(L[i][1],800,820,38,DARK,body)
  return self.finish()
