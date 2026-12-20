from art import *

# Coordinates relative to the centre of the skull, in model units.
# Fixed constants for every shot; wrist targets also drive prop contacts.
IDENTITY=('mori-01',FUR,NAVY,RED,'e96336','376b79',GOLD,44,37,-42,100)
class Mori(Page):
 def face(self,t,mood,look,open_amt,turn=0,tilt=0):
  self.push(0,0,1,tilt)
  # Back ear, with a folded tip and visible inner fur.
  self.push(42,-64,1,6+4*sin(3*t+.55)+tilt*.24)
  self.shape('M-32 10 C-38 -44 -40 -161 7 -163 C47 -165 78 -116 73 -76 C66 -40 39 -64 31 -86 Q33 -30 22 9 Z',FUR,INK,4)
  self.shape('M-18 -9 C-23 -72 -20 -126 3 -128 Q26 -129 20 -84 C19 -40 17 -16 9 -7 Z','efa88f',None)
  self.shape('M-2 -124 Q11 -146 30 -124 Q36 -113 31 -85 L20 -52 Q21 -113 -2 -124','c68371',None)
  self.shape('M-13 -139 Q20 -179 50 -137 Q79 -100 71 -73 Q51 -38 29 -98 Q19 -138 -13 -139','fff4dc',None)
  self.line('M-8 -139 Q20 -142 30 -91 Q43 -60 60 -62',INK,3.4)
  self.line('M55 -104 Q58 -94 54 -84',SHADE,4);self.end()
  # Longer ear never switches sides.
  self.push(-46,-67,1,-11+3*sin(3*t)+tilt*.28+(-7 if mood=='sad' else 0))
  self.shape('M-27 15 C-47 -45 -53 -200 -6 -211 C43 -220 39 -58 25 9 Z',FUR,INK,4.2)
  self.shape('M-15 -6 C-31 -64 -31 -183 -6 -185 C21 -179 21 -64 10 -5 Z','f2ad96',None)
  self.line('M-23 -95 Q-23 -163 -7 -175','cc7a65',2.4,.76)
  for j in range(10):
   y=-146+10*j;self.line([(-13,y+8),(-3,y-1)],'f9c9ab',2.1,.85)
  self.end()
  self.shape('M-86 -65 C-50 -99 51 -104 91 -59 Q112 -40 116 -6 C118 10 133 36 111 60 C91 84 55 93 1 93 C-60 93 -99 80 -114 59 C-131 37 -118 15 -117 -4 Q-116 -38 -86 -65 Z',FUR,INK,4.25)
  self.shape('M-117 38 Q-90 88 18 81 Q90 81 117 45 C108 100 -104 115 -117 38',SHADE,None,a=.65)
  # Crown tuft and two small fur tufts.
  self.shape("M-25 -86 Q-36 -104 -20 -105 Q-10 -105 -3 -95 Q1 -121 12 -114 Q21 -108 13 -95 Q32 -109 31 -97 Q30 -87 24 -84",FUR,None)
  self.line("M-22 -85 Q-36 -106 -20 -105 Q-11 -105 -3 -95 Q0 -121 12 -114 Q21 -108 13 -95 Q34 -110 31 -97 Q30 -87 24 -84",INK,3.45)
  self.line("M-101 0 L-108 5 M-99 9 L-104 13 M98 3 L104 7 M98 12 L101 15",TAUPE,2.2,.6)
  self.push(16*turn,0,1-abs(turn)*.064,0,1)
  # Two rosy cheeks with short pencil hatches.
  for side in [-1,1]:
   self.oval(78*side,39,22,12,'f39a83',a=.66,r=side*-5)
   for j in [-1,0,1]:
    self.line([(78*side+j*8-2,43),(78*side+j*8+2,35)],'cf6e5e',1.75,.81)
  blink=0
  for tm in (1.46,3.77,6.15,9.49,12.61,15.16,19.75,22.1,25.37,28.59,32.76,35.65,39.07,41.2,44.7,47.83,50.55,53.1,55.77,58.56,61.91,64.13):
   if abs(t-tm)<.115:blink=max(blink,1-smooth(abs(t-tm)/.115))
  for side in [-1,1]:
   x=side*44
   # Expression-specific eyebrow angle, gaze and lid motion.
   a={'wow':-58,'happy':-52,'sad':-44,'think':(-57 if side<0 else -41),'ask':(-42 if side<0 else -58),'proud':-45,'yum':-50}.get(mood,-48)
   k={'sad':9,'think':5,'proud':-8,'ask':4}.get(mood,0)
   self.push(x,a,side,0,1)
   self.line(f'M-12 {-k/2} Q0 {-8 if not k else -2} 14 {k/2}',INK,3.9);self.end()
   self.oval(x,0,37,36,'fffef6',a=.34)
   ex=x+look[0]*9+turn*3;ey=1+look[1]*8
   if mood in ('happy','yum') or (mood=='wink' and side<0):
    self.push(x,0);self.line('M-14 4 Q-1 -15 14 4',DARK,5);self.end()
   elif blink>.88:self.line([(x-13,1),(x+12,1)],DARK,4)
   else:
    h=(19 if mood=='wow' else 16 if mood not in ('sad','proud') else 12)*(1-.98*blink)
    self.oval(ex,ey,10 if mood!='wow' else 12,h,DARK)
    if h>7:
     self.oval(ex-3,ey-h*.38,3.4,3.6,'ffffff')
     self.oval(ex+4,ey+4,1.7,1.7,'e9d1a6')
   # Spectacle rims and arms.
   self.line([(side*80,-8),(side*108,-18)],NAVY,5)
   self.oval(x,0,37,36,None,NAVY,5.7)
   self.oval(x,0,34.1,33.1,None,'90aaab',1.25,.9)
   self.push(x,0);self.line("M-26 -14 Q-22 -22 -14 -26",'ffffff',3,.92);self.end()
  self.line('M-7 -3 Q0 -10 7 -3',NAVY,4.8)
  self.shape('M-7 24 Q-9 19 0 20 Q9 19 7 24 Q1 33 -1 30 Z','b06350',INK,1.7)
  self.line([(0,29),(0,34)],INK,2.45)
  m=sat(open_amt)
  if mood=='yum':
   self.oval(-10,40,10,6,INK);self.oval(10,40,10,6,INK)
   self.oval(-10,38,10,5,FUR);self.oval(10,38,10,5,FUR)
  elif m>.13:
   wid=(9 if mood in ('ask','wow','sad') else 13)+4*m
   self.push(0,37,wid/16,0,(.36+.76*m))
   self.shape('M-16 0 Q0 5 16 0 Q14 22 0 22 Q-15 22 -16 0 Z','633b35',INK,2.7)
   self.shape('M-10 15 Q-2 8 10 14 Q6 21 0 20 Q-7 20 -10 15','ef9076',None)
   self.end()
  elif mood in ('wow','ask'):self.oval(0,43,6,8,'623f36',INK,2)
  elif mood in ('sad','think'):self.line('M-11 46 Q1 37 12 46',INK,3.3)
  else:
   self.line('M-19 36 Q-11 49 0 35 Q11 49 19 36',INK,3)
  self.end();self.end()
 def rabbit(self,t,x,floor,z=1,mood='smile',gesture='present',look=(0,0),speech=0,turn=0,tilt=0,bounce=0,prop='',swing=0,bite=0,chew=-1):
  self.shadow(x,floor,z*(1-bounce/340))
  self.push(x,floor-z*(243+bounce),z)
  breath=3.0*sin(t*3.2)+speech*2
  self.oval(-85,167,32,29,FUR,INK,3.8)
  for side in [-1,1]:
   self.push(42*side,212,side,-side*(min(1,bounce/48)*18),1)
   self.shape('M-25 -24 L18 -28 L25 -3 C59 2 63 29 39 30 L-14 30 Q-37 23 -25 -24 Z',FUR,INK,3.9)
   self.line('M35 28 Q39 21 35 17 M24 28 Q29 23 25 17',TAUPE,2.1)
   self.end()
  self.push(0,-breath*.5)
  self.shape('M-47 67 C-91 105 -107 208 -53 216 Q0 224 53 216 C109 204 85 92 47 67 Z',FUR,INK,4)
  self.shape('M-72 126 L-64 87 L-44 87 L-41 133 Q0 139 40 133 L44 87 L64 87 L72 126 L87 156 Q89 196 71 211 Q51 222 12 221 Q0 219 -10 221 Q-78 225 -85 184 L-84 151 Z','376b79',INK,4)
  self.line('M-76 201 Q-47 212 -7 210 M8 210 Q51 211 75 201','9dbac0',2,.9,.6)
  self.shape('M-27 157 Q4 161 27 157 L25 183 Q0 205 -24 183 Z','588692',INK,2.6)
  self.line('M-17 165 L17 165','c7d6bd',1.6)
  for side in [-1,1]:
   self.oval(side*54,138,7,7,GOLD,INK,2)
   self.oval(side*54-1,136,2,2,WHITE)
  self.push(-53,98,1,9*sin(4*t)+bounce*.25)
  self.shape('M-5 -11 Q-37 5 -85 6 L-72 19 L-86 37 Q-42 41 9 9 Z','df5830',INK,3.2)
  self.line('M-61 6 L-51 30 M-55 6 L-45 29','ffbf6b',3)
  self.end()
  self.shape('M-73 68 Q-95 90 -69 105 Q5 138 77 102 Q93 83 69 68 Z','e96336',INK,3.7)
  self.line('M-19 105 Q20 117 67 95','b74424',2.3,.85)
  self.star(-42,100,16,GOLD,5,INK,2,.08)
  self.oval(-43,97,3,2,WHITE)
  self.end()
  self.push(0,-breath)
  self.face(t,mood,look,speech,turn,tilt+sin(t*2.55)*1.25)
  self.end()
  arms={
   'present':((-78,169),(157,84)), 'wave':((-157,47+16*sin(t*10)),(88,162)),
   'hug':((-32,149),(32,149)), 'think':((-45,162),(42,72)), 'down':((-88,178),(88,178)),
   'surprise':((-103,59),(104,59)), 'cheer':((-145,34),(144,34)),
   'shrug':((-160,96),(161,96)), 'point':((-84,159),(177,111)),
   'rope':((-119,145),(120,145)), 'ask':((-52,158),(147,90)), 'carrot':((-63,165),(122,152)),
   'none':((-91,175),(88,173)), 'proud':((-41,141),(42,156)), 'eat':((-35,117),(35,113))}
  def wrists(g):return np.array(arms[g],float) if isinstance(g,str) else np.array(g,float)
  if isinstance(gesture,tuple) and len(gesture)==3:
   j,k,p=gesture;pts=wrists(j)*(1-p)+wrists(k)*p
  else:pts=wrists(gesture)
  pts[1,1]+=swing+sin(4*t)*3;pts[0,1]+=3*sin(4*t+.6)
  for side,(xx,yy) in zip((-1,1),pts):
   ax=side*73;ay=123-breath*.5
   bend=math.copysign(20,side) if xx*side<104 else 0
   mid=((ax+xx)*.5+bend,(ay+yy)*.5+19)
   arm=sk.Path();arm.moveTo(ax,ay);arm.quadTo(*mid,xx,yy)
   self.line(arm,INK,47);self.line(arm,FUR,39)
  if prop=='rope':
   self.line([tuple(pts[0]),(-40,163),(18,164),tuple(pts[1])],'77512e',12)
   self.line([tuple(pts[0]),(-40,163),(18,164),tuple(pts[1])],'dfab59',7)
   for i in range(4):
    self.oval(pts[0,0]-18-i*5,pts[0,1]+18+i*3,35,42,None,'81562f',10,r=-12)
    self.oval(pts[0,0]-18-i*5,pts[0,1]+18+i*3,35,42,None,'e4af59',5,r=-12)
  if prop in ('carrot','snack') and bite==0:self.carrot(pts[1,0]+13,pts[1,1]-27,1.26,22+sin(t*4)*6)
  elif bite>0:
   posx=lerp(135,0,bite)
   posy=lerp(122,112,bite)+ramp(chew,0,.2)*18
   self.push(posx,posy,1.26,lerp(22+sin(t*4)*6,178+5*sin(3*t),bite))
   if chew>0:
    self.c.clipPath(path([(-50,-99),(50,-99),(50,37),(11,37),(6,32),(-1,36),(-5,32),(-14,37),(-50,37)],True),doAntiAlias=True)
   self.carrot()
   self.end()
  if prop=='stick':
   self.push(*pts[1],1,18+sin(t*4)*4)
   self.line([(-14,9),(114,-103)],INK,9);self.line([(-14,9),(114,-103)],'ab7651',4.4)
   self.oval(115,-104,10,10,RED,INK,2.4);self.end()
  for side,(xx,yy) in zip((-1,1),pts):
   self.push(xx,yy,side,0,1)
   self.oval(0,0,23,21,FUR,INK,3.6)
   self.oval(-11,3,12,13,FUR)
   self.line('M19 -5 L13 -5 M20 3 L14 3',TAUPE,2.05)
   self.end()
  self.end()
