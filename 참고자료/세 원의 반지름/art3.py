import sys,subprocess,json,os
sys.path.insert(0,'../연립일차방정식')
from cast import *
import imageio_ffmpeg as ff,soundfile as sf
F=ff.get_ffmpeg_exe()
C='bd471b'; T='227669'; Y='d99523'; N='19395b';V='785485';B='2669a1'
rows=[l.split(' ',1) for l in Path('script.txt').read_text('utf8').splitlines()]
def caption(s):
 for a,b in [('천이백구십육','1296'),('오백칠십육','576'),('백사십사','144'),('삼십육','36'),('사십오','45'),('이십칠','27'),('칠십이','72'),('십팔','18'),('이십사','24'),('십이','12'),(' 센티미터','cm'),('구cm','9cm'),('팔cm','8cm'),('사cm','4cm'),('구만큼','9만큼'),('구를','9를'),('팔은','8은'),('팔!','8!'),('이 대 일','2 대 1'),('에이','a'),('비라고','b라고'),('비가 사라','b가 사라'),('비의 두','b의 두'),(' 디',' d'),('디는','d는'),(' cm','cm')]:s=s.replace(a,b)
 return s.replace('몇cm','몇 cm')
def xy(x,y):return np.array([x,y],float)
class Sheet(Cast):
 def text(self,s,x,y,sz,col=N,width=930,font=hand,thick=0):
  sz=min(sz,sz*width/max(1,ft(font,sz).measureText(s)))
  if thick:
   for k in range(12):self.txt(s,x+thick*cos(k*pi/6),y+thick*sin(k*pi/6),sz,col,font)
  self.txt(s,x,y,sz,col,font)
 def buddy(self,x,y,z,t,m,talk,greet=False,thumb=False):
  self.shadow(x,y,z*.8);self.push(x,y,z)
  for d in [-1,1]:
   self.line([(42*d,-76),(48*d,-13)],K,19)
   self.shoe(d*46,0,d,'ad542c')
   self.push(21*d,-20);self.arms(d,'open' if greet or d==-1 else 'down',t,15*sin(t*6) if greet else 0,True);self.end()
  self.push(0,-144+sin(3*t)*4,1,14 if thumb else 3*sin(t*2))
  self.oval(0,0,119,119,'f6af46',K,5)
  self.oval(-4,-6,111,109,'ffd97a')
  self.oval(-49,-74,32,11,'fff4b8',r=-31)
  self.shape('M-47 100 Q-11 85 34 100 L60 132 L10 121 Q-36 129 -47 100',T,K,3)
  self.oval(1,103,16,16,'ffdd79',K,3)
  self.line([(-80,-85),(-64,-116),(-15,-122),(31,-111),(53,-94)],K,13)
  self.oval(-40,-120,55,26,T,K,4,r=-15);self.oval(-59,-134,14,7,WHITE,r=-18)
  self.features(t,(-2,-3) if thumb else (0,0) if greet else (-1,-.6),talk,m,True)
  self.end();self.end()
 def actors(self,i,t,talk,u):
  a=ramp(u,.82,1) if i==0 else 1
  q=rows[i][0]=='B';m='joy' if i in [17,25,35,44,46,50,53] else 'ask' if '?' in rows[i][1] else 'smile'
  self.person(590-425*a,735,1.38-.41*a,t,m if not q else 'smile',('v' if not i else 'down','open' if i%3 or not i else 'point'),(a,-.65*a),talk*(not q))
  self.buddy(1030+403*a,733,1.55-.57*a,t,m if q else 'smile',talk*q,i==0)
 def thumb(self):
  self.start()
  self.line([(40,828),(1098,828)],N,9,1,1)
  for r,c,fill,col in [(36,470,'d4e4eb',N),(9,866,'c4dfd4',T),(4,734,'ffc665',C)]:
   y=828-11*r
   self.oval(c,y,11*r,11*r,fill,col,8)
   if r>4:
    self.line([(c,y),(c,y+11*r)],col,8,1,1)
    self.oval(c,y,12,12,col)
    self.text(str(r),c-107 if r==36 else c+44,y+97 if r==36 else y+38,149 if r==36 else 75,col,184,bold)
   else:self.text('?',c,y,65,C,66,bold)
  self.text('작은 원의',1190,191,149,N,652,hand,5)
  self.text('반지름은?',1190,363,160,C,662,hand,6)
  self.line([(897,475),(1246,459),(1506,462)],Y,15,1,2)
  self.line('M1128 510 Q974 461 742 721',C,9,1,1)
  self.line([(749,675),(739,724),(785,704)],C,9)
  self.text('cm',361,650,64,N,130,bold);self.text('cm',1020,741,49,T,99,bold)
  self.person(1459,838,.61,1.2,'ask',('point','down'),(-2.1,-3.4),0,16,0,-32)
  self.buddy(1260,838,.48,2,'smile',0,False,True)
  return self.finish()
def save(name,p):
 Image.fromarray(p[:,:,:3][:,:,::-1]).save(name,quality=95)
