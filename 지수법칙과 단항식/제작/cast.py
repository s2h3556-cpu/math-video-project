from art import *
K='422e28'; HAIR='312825'; SKIN='ffdbb8'; JACKET='a85832'; TIE='c22e66'; SHIRT='c0dcee'; PANTS='303e54'; BERRY='66528b'; JUICE='ee9233'; LEAF='638157'
class Cast(Page):
 def features(self,t,look,talk,mood,fruit=False):
  lx,ly=look
  self.push(lx*7,ly*3)
  for d in [-1,1]:
   x=40*d; y=0
   if fruit:
    self.oval(d*66,18,17,8,'ec7551',a=.83)
    for k in [-1,0,1]:self.line([(66*d+k*6-2,21),(66*d+k*6+2,15)],'ffc68a',2,.88)
   else:
    self.oval(d*61,16,15,7,'f5a68b',a=.64)
    for k in [-1,0,1]:self.line([(61*d+k*6-2,19),(61*d+k*6+2,13)],'e48667',1.55,.7)
   self.push(x,y,d,0,1)
   if mood=='joy' or (mood=='wink' and d==-1) or (t+(1.3 if fruit else .34))%3.65<.121:
    self.line('M-10 2 Q0 -10 10 2' if mood in ('joy','wink') else 'M-9 1 Q0 5 9 1',K,3.7)
   else:
    self.oval(d*lx*3.6,ly*3,9.6 if fruit else 10.3,15 if mood=='wow' else 13,K)
    self.oval(d*(lx*3.6-3),ly*3-5,3.45,4,'fffaf1')
    self.oval(d*(lx*3.6+2.9),ly*3+7,2,1.65,'b9764c')
    if not fruit:self.line('M-11 -9 Q-1 -18 13 -9',K,3)
   h=-26-(6 if mood=='wow' or (mood=='ask' and d==1) else 0)
   if mood=='think':self.line([(-9,h-4),(3,h),(10,h+1)],K,3.7)
   else:self.line(f'M-10 {h} Q2 {h-7} 11 {h}',K,3.8)
   self.end()
  if not fruit:self.line('M-1 9 L-3 12 L0 13','c78462',1.9)
  self.push(0,24 if not fruit else 18)
  if talk>.1 or mood=='wow':
   self.push(0,4,1 if mood!='wow' else .67,0,.42+max(.45 if mood in ('wow','joy') else 0,talk)*.78)
   self.shape('M-14 -5 Q-1 -2 14 -5 C13 14 -11 16 -14 -5Z','742e28',K,2.8)
   self.shape('M-9 5 Q-2 -1 9 4 Q1 13 -9 5','f58a84',None);self.end()
  elif mood=='think':self.line('M-7 3 Q0 -2 7 2',K,2.8)
  elif mood=='ask':self.oval(0,3,5,5,K)
  else:self.line('M-12 0 Q-2 12 12 0',K,3.0)
  self.end();self.end()
 def face(self,t,look,talk,mood):
  self.shape('M-95 -22 Q-86 -95 0 -94 C82 -91 105 -68 95 16 L81 46 L-84 45 Z',HAIR,K,4)
  for d in [-1,1]:
   self.oval(d*88,25,18,21,SKIN,K,3.8)
   self.line([(90*d,22),(95*d,19),(92*d,28)],'d7926b',3.4)
  self.shape('M-89 -13 Q-82 -81 3 -80 Q89 -76 90 0 L88 32 C86 65 57 96 0 97 C-55 96 -85 69 -88 34 Z',SKIN,K,4)
  self.shape('M-87 5 Q-77 -6 -54 -7 Q-9 -47 6 -41 Q52 -43 76 -4 L84 9 L85 -62 L29 -81 L-69 -71Z','f1b58d',None)
  self.push(0,24); self.features(t,look,talk,mood);self.end()
  # Silhouette from the channel portrait. The side part and fringe follow the head turn.
  self.shape('M-85 20 Q-87 1 -99 -5 Q-111 -17 -105 -35 Q-116 -25 -113 -16 C-126 -37 -97 -48 -96 -57 Q-104 -51 -115 -60 C-91 -55 -96 -78 -64 -80 Q-80 -86 -96 -69 C-89 -90 -63 -88 -54 -94 Q-69 -96 -73 -106 C-53 -92 -29 -110 -10 -108 Q-33 -113 -45 -102 C-24 -122 27 -118 47 -82 Q81 -84 91 -49 C99 -28 91 -5 84 16 Q78 -14 60 -29 L46 -39 Q11 -56 -6 -42 C-28 -27 -32 3 -66 3 Q-48 0 -44 -14 Q-56 -8 -71 -9 Q-83 -2 -85 20Z',HAIR,K,3.4)
  self.shape('M46 -40 Q61 -28 75 -10 Q84 -9 84 12 Q98 -30 87 -51 Q78 -76 49 -78 Q54 -61 46 -40Z','3c302c',None)
  self.shape('M-101 -12 Q-99 -30 -73 -34 Q-33 -43 -24 -60 C-47 -31 -29 -26 -74 -18 Q-89 -16 -101 -12 M-97 -49 C-71 -49 -54 -86 -28 -83 C-51 -79 -59 -51 -97 -49 M-95 -62 C-71 -59 -68 -81 -50 -78 Q-78 -75 -77 -66Z','634b3f',None)
  self.shape('M-92 -33 C-57 -20 -20 -101 25 -80 C42 -70 41 -52 41 -49 C35 -78 8 -88 -25 -59 Q-69 -20 -92 -33 M-66 -87 C-40 -84 -2 -114 21 -90 C-11 -103 -43 -74 -66 -87 M-49 -18 Q-30 -27 -23 -46 C-22 -37 -30 -25 -49 -18 M54 -54 Q73 -69 84 -50 Q70 -62 54 -54','715749',None)
  for line in ['M46 -40 Q49 -67 56 -76','M50 -44 Q76 -47 85 -19','M52 -50 Q77 -53 91 -26','M53 -59 Q71 -69 84 -53','M54 -65 Q69 -77 77 -65','M56 -39 Q78 -30 83 -7','M44 -53 C30 -118 -29 -82 -52 -58 Q-70 -42 -91 -43','M-91 -21 C-24 -21 -20 -97 34 -58','M-97 -29 Q-73 -24 -55 -41','M-86 -6 Q-80 -13 -65 -13','M-70 -70 C-44 -62 3 -136 41 -72','M-57 -91 C-14 -87 -14 -123 26 -89','M-80 -56 Q-71 -55 -53 -70']:
   self.line(line,'856a57',1.24,.65,.36)
  for line in ['M47 -81 Q6 -130 -51 -102','M-64 -85 Q-88 -91 -103 -69','M-91 -44 Q-122 -26 -112 -7','M-41 -22 Q-53 -2 -72 -6','M-8 -42 C-29 -28 -31 11 -72 2','M-13 -39 Q-49 -4 -86 -11','M50 -79 Q82 -86 95 -42']:
   self.line(line,HAIR,1.7,.92,.28)
  self.line('M46 -40 Q46 -51 53 -62','ce946e',1.5)
  self.line('M47 -41 Q6 -61 -9 -39 Q-33 -1 -65 2',HAIR,2.0)

 def shoe(self,x,y,d,color):
  self.push(x,y,d,0,1)
  self.shape('M-17 -24 L15 -24 Q33 -22 34 -8 Q35 1 24 1 L-18 1 Q-23 -5 -17 -24Z',color,K,3.6)
  self.line('M-17 -5 Q10 -3 31 -6','c89067',2.2)
  self.line('M3 -16 L13 -18','ebcba0',2.5)
  self.end()
 def palm(self,mode,fill,fruit):
  if mode=='v':
   self.shape('M-13 14 Q-19 4 -14 -10 L-21 -32 Q-23 -40 -17 -42 Q-12 -44 -8 -34 L-1 -16 L7 -37 Q10 -45 16 -42 Q22 -40 18 -30 L11 -10 Q22 -7 17 8 Q15 18 5 19 L-9 18Z',fill,K,3)
   self.line('M-14 -6 Q-9 -14 -5 -8 L1 -1 M14 -7 C11 -12 -3 -5 0 0 L6 3 M-11 0 Q-9 -4 -5 0 L-2 4',K,2.15)
  elif mode=='point':
   self.shape('M-12 15 C-21 6 -19 -10 -8 -13 L-6 -33 Q-5 -40 0 -40 Q7 -40 7 -31 L7 -9 Q19 -8 17 1 Q17 14 8 16 L-7 17 Z',fill,K,3.1)
   self.line('M-14 0 Q-6 -5 -1 2 M8 -8 L8 -3',K,2.2)
  elif mode=='open':
   self.shape('M-12 14 Q-23 10 -26 -5 Q-25 -15 -16 -8 L-13 -6 L-14 -20 Q-11 -29 -5 -23 Q1 -33 7 -23 Q16 -26 16 -13 Q22 13 10 16 L-8 16 Z',fill,K,3)
   self.line('M-5 -22 L-5 -15 M6 -22 L6 -15',K,2)
  else:self.oval(0,0,16,17,fill,K,3.1)
 def arms(self,d,mode,t,dy,fruit=False):
  self.push(0,0,d,0,1)
  ax,ay=(51,-108) if fruit else (47,-169)
  ex,ey,angle={'down':(77,81,168),'v':(115,-24,-15),'open':(123,0,55),'point':(124,-8,75),'think':(28,-39,-20),'raise':(93,-47,12)}[mode]
  if fruit and mode!='down':ex+=6
  if mode=='think' and fruit:ey+=6
  x=ex;y=ay+ey+(4 if mode!='down' else 1.7)*sin(t*4.1+d)+dy
  z='Q'+str(70 if mode=='think' else (ax+ex)/2+5)+' '+str(ay+37 if mode!='down' else ay+25)
  arm=f'M{ax} {ay} {z} {x} {y}'
  self.line(arm,K,29 if fruit else 41)
  self.line(arm,JUICE if fruit else JACKET,22 if fruit else 34)
  self.line(arm,'ffd274' if fruit else 'bc7049',6,.66,1)
  if not fruit:
   self.push(x,y,1,angle)
   self.shape([(-17,4),(17,4),(16,18),(-16,18)],SHIRT,K,2.5)
   self.end()
  self.push(x,y,1,angle)
  self.palm('open' if mode=='raise' else mode,'ffe7ac' if fruit else SKIN,fruit)
  self.end();self.end()
 def person(self,x,floor,s,t,mood='smile',hands=('down','open'),look=(0,0),talk=0,tilt=0,hop=0,lift=0):
  self.shadow(x,floor,s*.83)
  self.push(x,floor-hop,s)
  for d in [-1,1]:
   self.push(0,0,d,0,1)
   self.shape([(-1,-96),(51,-96),(48,-21),(7,-19),(0,-60)],PANTS,K,3)
   self.line([(39,-58),(42,-32)],'5c6a81',3)
   self.end()
   self.shoe(27*d,0,d,'623c2d')
  self.push(0,2*sin(3*t))
  for d,mode in zip([-1,1],hands):
   if mode not in ['think','cross']:self.arms(d,mode,t,lift if mode=='point' else 0)
  self.shape('M-22 -211 Q-61 -196 -61 -168 L-65 -78 Q-42 -70 0 -83 Q42 -70 64 -79 L60 -168 Q54 -198 20 -211Z',JACKET,K,3.6)
  self.shape('M-30 -199 L-20 -90 Q0 -87 22 -90 L31 -201Z',SHIRT,K,2.9)
  self.shape('M-9 -174 L-15 -111 L-3 -98 L12 -110 L6 -173Z',TIE,K,2.7)
  for i in range(3):self.line([(-9-i,-140+16*i),(7,-152+16*i)],'f695b3',1.5)
  self.shape([(-14,-187),(12,-187),(7,-169),(-9,-169)],TIE,K,2)
  for d in [-1,1]:
   self.push(0,0,d,0,1)
   self.shape('M0 -192 L23 -210 L31 -182 L19 -168Z','d9ecf4',K,2.3)
   self.shape('M27 -205 L53 -173 L39 -174 L46 -161 L20 -109Z','b66a44',K,2.55)
   self.line('M32 -105 L54 -111','74391f',2.4)
   self.line('M28 -88 L54 -88','cf8a61',1.9)
   self.end()
  self.shape('M-17 -220 L-18 -203 L0 -190 L16 -204 L14 -221',SKIN,K,2.5)
  self.push(0,-302,1,tilt+sin(t*2.15)*1.1)
  self.face(t,look,talk,mood);self.end()
  for d,mode in zip([-1,1],hands):
   if mode=='think':self.arms(d,mode,t,0)
  if hands[0]=='cross':
   for d in [-1,1]:
    self.push(0,0,d,0,1)
    self.shape('M45 -188 Q70 -184 73 -145 Q85 -111 60 -106 L45 -118 L42 -162',JACKET,K,3.6)
    self.end()
   for d in [-1,1]:
    self.push(0,0,d,0,1)
    self.oval(-44,-146,21,12,SKIN,K,3.2,r=17)
    self.shape([(-35,-156),(-41,-132),(-23,-126),(-20,-148)],SHIRT,K,2.5)
    self.shape('M71 -139 Q82 -115 60 -107 Q37 -99 -33 -128 L-26 -156 Q17 -149 52 -140',JACKET,K,3.65)
    self.line('M-15 -149 L-23 -126','793d26',2.4)
    self.line('M58 -128 Q54 -122 45 -121','d18758',2.5)
    self.oval(-12,-141,2.8,2.8,K)
    self.end()
  self.end();self.end()
 def idea(self,x,y,scale):
  self.push(x,y,scale)
  for a,b,op,c in [(-32,-32,'+','375684'),(32,-32,'-','d9892e'),(-32,32,'x','d9892e'),(32,32,'/','375684')]:
   self.push(a,b,1,45 if op=='x' else 0)
   self.line([(-18,0),(18,0)],c,9,rough=.38)
   if op in ('+','x'):self.line([(0,-18),(0,18)],c,9,rough=.38)
   if op=='/':
    for d in [-1,1]:self.oval(0,16*d,5.5,5.5,c)
   self.end()
  self.end()
 def sprout(self,x,y,s,t):
  self.push(x,y,s,4*sin(3*t))
  self.shape('M-4 1 L-7 -25 L3 -26 L4 2Z','896342',K,3)
  self.shape('M0 -12 Q6 -56 70 -46 Q57 -1 0 -12Z','80a957',K,3.5)
  self.line('M0 -12 Q26 -30 51 -37','3a613f',2.5)
  self.end()
 def citrus(self,x,floor,s,t,mood='smile',hands=('down','open'),look=(0,0),talk=0,tilt=0,hop=0,lift=0):
  self.shadow(x,floor,s*.78);self.push(x,floor-hop,s)
  for d in [-1,1]:
   self.line([(30*d,-57),(30*d,-17)],K,24)
   self.line([(30*d,-57),(30*d,-17)],JUICE,17)
   self.shoe(30*d,0,d,BERRY)
  self.push(0,2.2*sin(t*3.7))
  for d,mode in zip([-1,1],hands):
   if mode!='think':self.arms(d,mode,t,lift if mode=='point' else 0,True)
  self.oval(0,-88,65,58,'fff3d3',K,3.5)
  self.shape('M-38 -143 L-34 -105 Q-38 -84 -61 -82 L-68 -44 Q0 -32 68 -44 L61 -82 Q37 -86 33 -105 L38 -143Z','56847b',K,3)
  self.line('M-56 -54 Q0 -44 56 -54','b3d3be',2)
  self.oval(0,-75,20,19,'ffedce',K,2.3)
  for x1,y1 in [(0,-69),(-6,-78),(6,-78)]:self.oval(x1,y1,6,6,BERRY,K,1)
  self.push(0,-211,1,tilt+2*sin(2.42*t))
  self.shape('M-2 -85 C-58 -93 -109 -57 -109 -2 C-111 58 -75 90 1 90 C78 90 112 48 109 -4 Q105 -89 -2 -85Z','ffb139',K,4.1)
  self.shape('M-103 11 C-89 65 71 94 106 -7 Q109 86 0 87 Q-93 87 -103 11Z',JUICE,None)
  self.line('M-85 -25 Q-75 -56 -46 -59','ffdc84',8,.9,.43)
  for a,b in [(-73,-4),(-64,-9),(-71,5),(76,-8),(67,-13),(80,3),(-37,-66),(-28,-57),(45,-57)]:self.oval(a,b,2.2,3,'cc782a')
  self.sprout(0,-82,1.13,t)
  self.push(0,4)
  self.features(t,look,talk,mood,True)
  self.end();self.end()
  for d,mode in zip([-1,1],hands):
   if mode=='think':self.arms(d,mode,t,0,True)
  self.end();self.end()
if __name__=='__main__':
 p=Cast();p.start()
 p.person(386,770,1.55,0,hands=('v','down'),talk=.62,tilt=-3)
 p.citrus(1048,777,1.54,0,hands=('open','down'),look=(-1,-.3),talk=.47,tilt=5)
 p.finish()
 cv2.imencode('.png',p.pixels[:,:,:3])[1].tofile('qa/duo.png')
 cv2.imwrite('qa/duo.jpg',cv2.resize(p.pixels,(960,540),interpolation=cv2.INTER_AREA))
 p=Cast(1100,1100);p.start();p.c.scale(1,900/1600);p.person(800,1498,3.43,0,hands=('v','down'),talk=.6,tilt=-2);p.finish()
 cv2.imwrite('qa/host.png',p.pixels[:,:,:3])
