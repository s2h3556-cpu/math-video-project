"""Acting, gaze, timing and scene choreography."""
import json,wave,bisect
from garden import *
cues=json.loads((ROOT/'voice/cues.json').read_text(encoding="utf8"))["cues"]
starts=[k["start"] for k in cues]
ends=[k["end"] for k in cues]
def at(i,dt=0):return starts[i]+dt
FPS=30
N=json.loads((ROOT/'voice/frames.json').read_text())['durationFrames']
with wave.open(str(ROOT/'voice/voice.wav'),'rb') as track:
 sr=track.getframerate()
 VO=np.frombuffer(track.readframes(track.getnframes()),dtype='<i2').astype('float32')/32768
def talk(t):
 a=round((t+.013)*sr);d=round(.022*sr)
 w=VO[max(a-d,0):a+d]
 if not len(w):return 0
 rms=float(np.sqrt(np.mean(w*w)))
 return min(1,(rms/.185)**.67)*(.84+.16*sin(41*t))
# cue + delay, emotion, hands, gaze, head angle, object
ACT=[
 (0,0,'smile','wave',(0,0),-4,''),
 (0,1.14,'ask','present',(0,0),6,''),
 (1,-.15,'smile','rope',(.35,.86),0,'rope'),
 (1,.8,'smile','rope',(0,0),-3,'rope'),
 (2,-.12,'think','think',(.95,-.68),7,''),
 (2,1.46,'ask','shrug',(0,0),-6,''),
 (3,-.11,'smile','present',(.95,-.66),-5,''),
 (3,.81,'proud','point',(.95,-.62),-4,'stick'),
 (4,-.07,'smile','point',(.98,.2),6,'stick'),
 (5,-.15,'happy','carrot',(0,0),-5,'carrot'),
 (5,.68,'smile','present',(.96,.24),4,''),
 (6,-.13,'smile','point',(.99,.28),3,'stick'),
 (6,1.43,'ask','point',(.93,0),-4,'stick'),
 (7,-.07,'smile','present',(.96,-.45),-5,''),
 (7,1.55,'smile','shrug',(.97,.35),4,''),
 (8,-.06,'smile','present',(.95,.55),6,''),
 (8,.84,'wink','present',(0,0),-4,''),
 (9,-.12,'wow','surprise',(.96,.18),-8,''),
 (9,1.03,'sad','think',(.7,.68),8,''),
 (10,-.11,'wow','present',(0,-.34),-3,''),
 (10,.46,'smile','point',(.97,-.4),-6,'stick'),
 (11,-.11,'ask','point',(.94,.46),6,'stick'),
 (12,-.1,'smile','present',(.97,.28),4,''),
 (12,1.45,'happy','cheer',(0,0),-7,''),
 (13,-.11,'wow','rope',(.17,.98),3,'rope'),
 (13,1.13,'happy','rope',(0,0),-4,'rope'),
 (14,-.1,'smile','point',(1,-.48),-5,'stick'),
 (14,1.54,'smile','point',(.97,.28),6,'stick'),
 (15,-.11,'ask','think',(0,0),-9,''),
 (15,1.2,'think','think',(.9,-.51),4,''),
 (15,2.04,'ask','think',(0,0),-7,''),
 (16,-.07,'happy','cheer',(0,0),-5,''),
 (16,.61,'smile','present',(.93,.24),4,''),
 (16,1.55,'happy','cheer',(0,0),-7,''),
 (17,-.18,'smile','present',(.95,-.5),-4,''),
 (18,-.12,'smile','point',(.98,-.65),-5,'stick'),
 (19,-.1,'ask','shrug',(0,0),7,''),
 (19,.8,'smile','present',(.97,.12),3,''),
 (20,-.05,'smile','present',(.96,-.6),-6,''),
 (20,1.12,'wink','proud',(0,0),-5,''),
 (21,-.16,'happy','cheer',(0,0),-3,''),
 (21,.64,'smile','present',(.94,0),6,''),
 (22,-.14,'smile','carrot',(.5,1),4,'carrot'),
 (22,.9,'ask','carrot',(0,0),-6,'carrot'),
 (23,-.06,'wink','carrot',(0,0),-8,'carrot'),
 (23,1.07,'yum','eat',(0,0),2,'snack')]
moments=[at(*v[:2]) for v in ACT]
def act(t):
 i=max(0,bisect.bisect_right(moments,t)-1)
 _,_,m,g,l,a,o=ACT[i]
 if not i:return m,g,l,a,o
 p=ramp(t,moments[i],moments[i]+.295)
 _,_,pm,pg,pl,pa,po=ACT[i-1]
 g=(pg,g,p) if p<1 else g
 return m if p>.35 else pm,g,tuple(lerp(*z,p) for z in zip(pl,l)),lerp(pa,a,p),po if p<.5 else o
def jump(t,tm,h,d=.63):
 u=(t-tm)/d
 if u<0:return -6*sin(pi*sat((u+.2)*5))
 if u>1:return -5*sin(pi*sat((u-1)*6))
 return 4*h*u*(1-u)
def change(t,keys0):return keys(t,[(at(i,delta),n)for i,delta,n in keys0])
class Movie(Garden):
 def actor(self,t,x=300,floor=717,z=.95):
  mood,gesture,look,angle,prop=act(t)
  b=sum(jump(t,at(i,d),h,dur) for i,d,h,dur in [(0,.05,12,.53),(9,.08,30,.49),(10,.05,13,.46),(12,1.49,36,.56),(16,0,43,.55),(16,1.63,32,.58),(21,.03,39,.59),(23,.04,15,.44)])
  turn=look[0]*.75
  dynamic=sin(6*t)*6+cos(3*t)*5
  if prop=='stick':dynamic+=look[1]*42
  if t>at(23,1.02):dynamic=sin(17*t)*3
  if t>at(23,1.16):angle+=3.3*sin(16*(t-at(23,1.16)))
  self.rabbit(t,x,floor,z,mood,gesture,look,talk(t),turn,angle,b,prop,dynamic,ramp(t,at(23,1.05),at(23,1.45)),t-at(23,1.45))
 def opening(self,t):
  self.country(t)
  self.actor(t,425+20*cos(.75*t),721,1.17+.016*sin(.8*t))
  if t<1.32:self.strokes(230,397,1+.11*sin(10*t),-42,'d08f3c')
  u=ramp(t,at(2,-.25),at(2,.18))
  if u<1:
   self.fade(1-u)
   self.push(1062,364-39*u,1+.01*sin(1.1*t),-3)
   self.txt('모리의',-68,-104,109,INK)
   self.txt('당근밭',-11,37,184,'366952')
   self.carrot(141,-109,1.07,24+4*sin(2.8*t))
   self.line('M-224 154 Q-75 132 193 149',ORANGE,6,.91,1.15,ramp(t,.15,1.24))
   self.line('M-113 165 Q43 154 166 161',ORANGE,2.7,.92,.75,ramp(t,.94,1.43))
   self.end()
   for i,(x,y) in enumerate([(795,246),(1354,386),(1313,210)]):self.sparkle(x,y,16+7*sin(4*t+i*2))
   self.end()
  if u>0:
   self.oval(642,374,12*u,11*u,WHITE,TAUPE,2.5)
   self.oval(698,332,22*u,20*u,WHITE,TAUPE,2.5)
   self.push(1069,339,pop(t,at(2,-.25),.48))
   self.shape('M-259 74 Q-380 7 -291 -78 Q-297 -173 -159 -168 Q-67 -235 25 -182 Q175 -227 200 -143 Q353 -145 314 -23 Q396 70 256 115 Q221 202 91 162 Q12 228 -83 178 Q-228 219 -259 74 Z','fffdf3','998569',3)
   for j in range(3):
    self.carrot(-169+j*92,3+8*sin(4*t+j),1.03,(-1+j)*12)
   self.txt('…',94,8,58)
   self.txt('?',183,-6,163,RED,angle=6*sin(4*t))
   self.end()
 def unit(self,t):
  self.fieldbase(t)
  self.actor(t,282,719,.96)
  a=t-at(3)
  self.rope([(576,209),(1440,209)],ramp(a,-.13,.87),13)
  for j in range(13):
   if ramp(a,-.13,.87)>=j/12:
    self.line([(576+j*72,188),(576+j*72,227)],'795136',2.7)
    if j==0 or j==12:self.peg(576+j*72,209)
  self.txt('12 m',1008,127,77,BLUE,alpha=ramp(a,.38,.77))
  scale=ramp(t,at(4,-.23),at(4,.19))
  if scale>.02:
   self.line([(936,209),(1008,209)],RED,10,.92,.22,scale)
   for x1,x2 in [(936,883),(1008,1133)]:
    for k in range(12):
     if (k+1)/12<=scale:self.line([(lerp(x1,x2,r/12),lerp(226,360,r/12)) for r in (k,k+.52)],TAUPE,2.1,.75)
  u=pop(t,at(4,-.26),.47)
  if u>.01:
   self.push(1008,494,u)
   self.plot(0,0,1,1,251,ramp(t,at(4,-.18),at(4,.66)))
   self.numbers(0,0,1,1,251,ramp(t,at(4),at(4,.26)),ramp(t,at(4,.42),at(4,.66)))
   self.fruit(0,0,251,0,pop(t,at(5,.42),.54),t)
   if t>at(5,.8):self.strokes(144,-90,.73,54,GOLD)
   self.end()
 def bed(self,t):
  self.fieldbase(t)
  x=1005;y=375;cell=145
  react=ramp(t,at(9,-.15),at(9,.19))-ramp(t,at(10,-.42),at(10,.08))
  wait=ramp(t,at(15,-.17),at(15,.44))-ramp(t,at(16,-.6),at(16,-.06))
  self.actor(t,284+50*react+88*wait,717,.96+.23*react+.22*wait)
  y-=12*ramp(t,at(14,.13),at(14,1.44))
  a=ramp(t,at(11,-.06),at(11,1.02));b=ramp(t,at(14,.16),at(14,1.49))
  cols=5-a-b;rows=1+a+b
  # Pair the shortening and lengthening sides so the perimeter stays exactly 12 m.
  assert abs(2*(cols+rows)-12)<1e-6
  g=ramp(t,at(6,-.12),at(6,.45))
  if 0<a<1 or 0<b<1:
   old=(5,1) if not b else (4,2)
   self.dash(x-old[0]*cell/2,y-old[1]*cell/2,old[0]*cell,old[1]*cell)
  self.push(x,y,.32+.68*g)
  self.plot(0,0,cols,rows,cell,ramp(t,at(6,.03),at(6,1.24)))
  if a==0:
   self.numbers(0,0,5,1,cell,ramp(t,at(7,-.24),at(7,.21)),ramp(t,at(7,1.05),at(7,1.42)),True)
   for i in range(5):
    u=pop(t,at(6,.68+i*.255),.37)
    if i==4:u*=1-ramp(t,at(10,1.34),at(10,1.85))
    self.fruit((i-2)*cell,0,cell,i,u,t)
  elif 0<a<1:
   for i in range(4):self.fruit((i-.5*(cols-1))*cell,-.5*a*cell,cell,i,1,t)
  elif b==0:
   self.numbers(0,0,4,2,cell,ramp(a,.25,.92),ramp(a,.2,1),True)
   for i in range(8):
    p=(1 if i<4 else pop(t,at(12,.45+.125*(i-4)),.32))*(1-ramp(t,at(14,-.13),at(14,.2)))
    self.fruit((i%4-1.5)*cell,(i//4-.5)*cell,cell,i,p,t)
  elif b==1:
   self.numbers(0,0,3,3,cell,1,ramp(t,at(14,1.48),at(14,1.82)))
   for i in range(9):
    self.fruit((i%3-1)*cell,(i//3-1)*cell,cell,i,pop(t,at(16,.34+i*.124),.33),t)
  self.end()
  if t<at(9):
   self.txt('직사각형 당근밭',x,115,59,GREEN,alpha=ramp(t,at(6),at(6,.3)))
   self.line('M820 165 Q1005 157 1195 162','90a065',3,.77,.48,ramp(t,at(6,.11),at(6,.73)))
   self.txt('5 + 5 + 1 + 1',x-109,621,66,INK,alpha=ramp(t,at(7,.4),at(7,.8)))
   self.txt('= 12 m',x+191,621,66,BLUE,alpha=ramp(t,at(8),at(8,.35)))
   if t>at(8,.29):self.line([(x+142,668),(x+285,664)],BLUE,3.4,.91,.84,ramp(t,at(8,.29),at(8,.78)))
  elif t<at(10,-.08):
   self.txt('5 × 1 = 5',x,602,78,RED,alpha=ramp(t,at(9),at(9,.34)))
   self.strokes(474,277,.65,37,RED)
   self.txt('?',535,198+7*sin(t*6),98,RED,angle=11)
  if at(10,-.12)<t<at(11,1.15):
   self.arrow(x+362,y-183,-146,0,RED,ramp(t,at(10,.25),at(10,1.17)))
   if t>at(10,.86):self.txt('한 칸 줄이고',x+280,y-246,49,RED)
   if t<at(11):
    self.line([(x+247,y-43),(x+329,y+43)],RED,6,progress=ramp(t,at(10,1.43),at(10,1.69)))
    self.line([(x+329,y-43),(x+247,y+43)],RED,6,progress=ramp(t,at(10,1.65),at(10,1.93)))
   else:
    self.arrow(x-399,y-33,0,141,GREEN,a)
    self.txt('한 칸 늘리면?',x-201,637,50,GREEN,alpha=a)
  if at(12,-.33)<=t<at(14,-.06):
   self.txt('4 × 2',x-55,638,70,INK,alpha=ramp(t,at(12,-.15),at(12,.25)))
   self.txt('= 8',x+94,638,70,GREEN,alpha=ramp(t,at(12,1.22),at(12,1.58)))
   if t>=at(13,-.05):
    self.txt('4 + 4 + 2 + 2 = 12 m',x,91,54,BLUE,alpha=ramp(t,at(13,-.05),at(13,.24)))
    if t>=at(13,1.08):
     self.push(1320,626,pop(t,at(13,1.08),.39),-8)
     self.txt('+3',0,0,78,RED);self.strokes(40,-28,.58,45,RED);self.end()
  if t>=at(14,1.43):
   self.txt('3 × 3 =',x-53,677,73,INK,alpha=ramp(t,at(14,1.5),at(14,1.82)))
   if t<at(16,1.45):self.txt('?',x+106,671,82,RED,alpha=ramp(t,at(15,-.22),at(15,.1)),angle=5*sin(6*t))
   else:
    self.push(x+107,674,pop(t,at(16,1.45),.32));self.txt('9',0,0,88,GREEN);self.end()
    self.line([(x+72,712),(x+151,708)],GREEN,4,rough=.6,progress=ramp(t,at(16,1.76),at(16,2.16)))
   if at(15,.1)<t<at(16):
    for j in range(3):
     q=pop(t,at(15,.42+j*.54),.28)
     if q>0:self.oval(542+j*38,210+4*sin(t*5+j),8*q,8*q,TAUPE)
 def compare(self,t):
  self.fieldbase(t)
  self.actor(t,183,718,.68)
  u=ramp(t,at(17,-.21),at(17,.48))
  self.txt('둘레는 모두 12 m',970,135,72,BLUE,alpha=ramp(t,at(18,-.26),at(18,.12)))
  self.line('M700 196 Q916 184 1231 189',BLUE,3.3,.85,.58,ramp(t,at(18,.05),at(18,.65)))
  for n,(width,height,xx) in enumerate([(5,1,536),(4,2,1000),(3,3,1390)]):
   k=pop(t,at(17,-.16+.31*n),.48)
   if k<.001:continue
   self.push(xx,423,k)
   self.plot(0,0,width,height,75)
   for j in range(width*height):
    self.fruit((j%width-(width-1)*.5)*75,(j//width-(height-1)*.5)*75,75,j,1,t)
   self.txt(f'{width} × {height}',0,-height*37.5-45,45,INK)
   reveal=at(19,(.78,1.22,1.62)[n])
   if t>reveal:
    self.push(0,196,pop(t,reveal,.35))
    self.txt(str(width*height)+' m',-10,0,63,GREEN if n==2 else NAVY)
    self.txt('2',50,-16,34,GREEN if n==2 else NAVY)
    self.end()
   if t>=at(20,.77) and n==2:
    self.line('M-81 211 C-110 155 25 124 80 165 C142 239 -74 269 -81 200',RED,4,.9,.9,ramp(t,at(20,.77),at(20,1.56)))
   self.end()
 def finale(self,t):
  close=ramp(t,at(22,-.29),at(22,.22))
  self.country(t-42)
  self.gardenview(t-at(21,-.21),1085+915*close,535,.95)
  self.actor(t,397+383*close,717+36*close,1.1+.225*close)
  if t<at(22,-.25):
   self.txt("3 × 3 = 9",1090,195,95,GREEN,alpha=ramp(t,at(21,.1),at(21,.49)),angle=-3)
   for i in (0,1,2):
    self.sparkle(823+i*244,204+48*sin(i*2.2),15+6*sin(4*t+i))
  if t>at(23):
   for k in range(5):
    self.sparkle([405,504,1035,1176,482][k],[317,577,262,491,166][k],pop(t,at(23,k*.054),.34)*(14+5*sin(5*t+k)))
  if t>at(23,1.45):
   self.txt('아삭!',1097,405,73,RED,angle=-9)
   self.strokes(1011,456,.7,59,RED)
   p=sat((t-at(23,1.45))/.56)
   for j in range(5):
    self.oval(800+p*(74+j*20),489-110*p+158*p*p+22*sin(j*3.5)*p,7*(1-p),4*(1-p),ORANGE,r=340*p+j*40)
 def render(self,t):
  self.start()
  if t<at(3,-.145):self.opening(t)
  elif t<at(6,-.15):self.unit(t)
  elif t<at(17,-.15):self.bed(t)
  elif t<at(21,-.18):self.compare(t)
  else:self.finale(t)
  i=bisect.bisect_right(starts,t)-1
  if i>=0 and t<ends[i]:
   self.txt(cues[i]['text'],800,822,38,DARK,body)
  return self.finish()
