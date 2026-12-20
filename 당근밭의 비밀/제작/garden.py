from mori import *
import random

class Garden(Mori):
 def cloud(self,x,y,z):
  self.push(x,y,z)
  self.shape('M-89 13 Q-93 -11 -58 -15 C-59 -42 -9 -47 1 -23 Q24 -72 53 -21 Q88 -19 88 6 Q79 18 -89 13 Z','fffcf1','b2aba0',2,.81)
  self.line('M-64 28 L-11 27 M-5 27 L8 27','aaa591',1.65,.63)
  self.end()
 def bush(self,x,y,z):
  self.push(x,y,z)
  self.shape("M-99 0 Q-120 -62 -65 -61 Q-50 -118 0 -88 C20 -138 83 -116 75 -57 Q127 -56 104 0",'c5cf98','81885d',2)
  for k in range(15):
   a=.5+k*1.7
   xx=sin(a*3)*74;yy= -24+34*cos(a)-abs(xx*.1)
   if yy<-5:self.line([(xx,yy),(xx+8,yy-10)],'96a465',2.4,rough=.55)
  self.end()
 def country(self,t,y=716):
  self.push(0,y)
  self.shape("M-18 -262 Q123 -277 318 -145 Q519 -27 729 -109 Q962 -176 1148 -107 Q1450 -250 1632 -243 L1620 -1 L-18 -1 Z",'e1e3c3','acaf8b',2,.8)
  self.shape("M-10 -146 Q322 -285 723 -87 Q872 -42 1201 -85 Q1476 -193 1620 -128 L1620 0 L-12 0 Z",'d3daaa','a9ae80',2,.86)
  self.bush(2,-21,1.42);self.bush(1554,-25,1.49);self.bush(1380,-4,.84)
  for left,n in [(-39,4),(1352,5)]:
   self.push(left,0,1,(1 if left<0 else -1))
   for v in [-115,-60]:
    self.shape([(0,v),(n*74,v-2),(n*74,v+23),(0,v+22)],'d3ad7d','937555',2.5)
   for k in range(n):
    self.push(34+k*74,0,1,2.2*sin(k*5.5))
    self.shape("M-20 0 L-23 -149 L0 -172 L21 -151 L22 0 Z",'e4c594','896446',2.5)
    self.line('M-12 -130 Q-10 -106 -12 -76 M6 -92 Q11 -45 8 -20','b58e65',2)
    for i in (-104,-49):self.oval(0,i,3,3,'856449')
    self.end()
   self.end()
  self.shape("M-10 -17 Q257 -32 417 -21 Q711 -3 1152 -23 Q1442 -33 1610 -19 L1608 50 Q1269 61 928 51 Q250 72 -10 51 Z",'ccd397',None,a=.97)
  rng=random.Random(41)
  for _ in range(94):
   x=rng.uniform(-10,1600);v=rng.uniform(-7,45)
   self.line([(x,v),(x+rng.uniform(4,18),v-2)],'88985f',2.1,.5,.5)
  for j,x in enumerate([30,92,171,213,680,756,1310,1376,1465,1557,1603]):
   self.grass(x,24+sin(j)*7,1.2+.5*sin(j*7),7*sin(t*2+j),j%3==2)
  self.end()
  self.cloud(117+6*t%180,139,.73)
  self.cloud(1455+18*cos(t*.32),88,.84)
 def fieldbase(self,t):
  self.ground(718)
  for i,(x,z) in enumerate([(42,1.11),(124,.72),(542,.62),(1462,.8),(1540,1.2)]):
   self.grass(x,720,z,5*sin(2.6*t+2*i),i in (0,4))
 def arrow(self,x,y,dx,dy,color=RED,frac=1):
  if frac<=0:return
  ang=math.degrees(atan2(dy,dx))
  le=hypot(dx,dy)*frac
  self.push(x,y,1,ang)
  self.line([(0,0),(le,0)],color,4.2,1,.45)
  if le>16:self.line([(le-15,-10),(le,0),(le-16,10)],color,4.2)
  self.end()
 def dash(self,x,y,w,h,clr='a08862'):
  p=path([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],True)
  q=sk.Paint(paint(clr,3))
  q.setPathEffect(sk.DashPathEffect.Make([9,10],0))
  self.c.drawPath(p,q)
 def rope(self,points,progress=1,wide=10):
  p=path(points)
  if progress<=0:return
  self.line(p,'765139',wide+4,rough=.44,progress=progress)
  self.line(p,'e6a74f',wide,progress=progress)
  self.line(p,'ffcb76',wide*.3,progress=progress)
  # Diagonal plies spaced by distance along the cord.
  rem=sum(hypot(x-u,y-v) for ((x,y),(u,v)) in zip(points,points[1:]))*progress
  for (x,y),(u,v) in zip(points,points[1:]):
   if rem<=0:break
   self.push(x,y,1,math.degrees(atan2(v-y,u-x)))
   le=hypot(u-x,v-y)
   for k in range(8,int(min(rem,le)),int(2*wide)):
    self.line([(k-wide*.27,-wide*.42),(k+wide*.27,wide*.42)],'976233',1.9)
   self.end()
   rem-=le
 def peg(self,x,y,z=1):
  self.oval(x,y+3*z,12*z,11*z,'b17b45',INK,2)
  self.oval(x,y,12*z,11*z,'f3c78a',INK,2.5)
  self.oval(x+1,y,6*z,5*z,None,'b8834f',1.5)
 def plot(self,x,y,cols,rows,cell,outline=1,seed=0,showgrid=True):
  w=cols*cell;h=rows*cell
  l=x-w*.5;r=x+w*.5;top=y-h*.5;bot=y+h*.5
  self.oval(x,y+h*.53,w*.53,13,'a97642',a=.14)
  self.shape([(l,top),(r,top),(r,bot),(l,bot)],'edcd9e',None)
  self.shape([(l,bot),(r,bot),(r,bot+9),(l,bot+9)],'cd9a69',None)
  # A clipped layer of graphite marks and small soil crumbs.
  self.c.save();self.c.clipRect(sk.Rect.MakeLTRB(l,top,r,bot))
  rnd=random.Random(354+seed)
  for i in range(5):
   for j in range(3):
    for k in range(7):
     xx=l+(i+rnd.random())*cell;yy=top+(j+rnd.random())*cell
     self.oval(xx,yy,cell*.018,cell*.009,'a76a3b',a=.32,r=rnd.randrange(-35,20))
    for k in range(4):
     xx=l+cell*(i+.08+.04*k);yy=top+cell*(j+.95)
     self.line([(xx,yy),(xx+.095*cell,yy-.11*cell)],'bd824c',2,.39,.7)
  if showgrid:
   for i in range(1,math.ceil(cols)):self.line([(l+i*cell,top),(l+i*cell,bot)],'b18257',2.8,.92,.7)
   for j in range(1,math.ceil(rows)):self.line([(l,top+j*cell),(r,top+j*cell)],'b18257',2.8,.92,.7)
  self.c.restore()
  wd=min(11,max(6,cell*.077))
  self.rope([(l,top),(r,top),(r,bot),(l,bot),(l,top)],outline,wd)
  for u,v,at in [(l,top,0),(r,top,w),(r,bot,w+h),(l,bot,2*w+h)]:
   if outline*(2*w+2*h)>=at:self.peg(u,v,wd/10)
 def fruit(self,x,y,cell,index,p=1,t=0):
  if p<.01:return
  z=cell*.00565*p
  self.oval(x,y+cell*.32,cell*.138*min(p,1),cell*.029,'925d3b',a=.26)
  self.carrot(x,y+cell*.05-(1-p)*26,z,sin(1.34+index*8)*11+1.7*sin(t*2.25+index))
 def numbers(self,x,y,c,r,cell,hor=1,ver=1,both=False):
  top=y-r*cell*.5;bot=y+r*cell*.5;l=x-c*cell*.5;right=x+c*cell*.5
  if hor>.002:
   self.txt(f'{c} m',x,top-47,53,BLUE,alpha=hor)
   if both:self.txt(f'{c} m',x,bot+47,53,BLUE,alpha=hor)
  if ver>.002:
   self.txt(f'{r} m',l-62,y,51,GREEN,alpha=ver)
   if both:self.txt(f'{r} m',right+62,y,51,GREEN,alpha=ver)
 def gardenview(self,t,x,y,z):
  self.push(x,y,z)
  # Three rows in a foreshortened bed. Each sprout grows on its own beat.
  self.shape('M-365 160 L365 160 L365 190 L-365 190 Z','b57946','745237',3)
  self.shape([(-284,-139),(284,-139),(365,160),(-365,160)],'e5b47f','725337',4)
  for row in range(3):
   b=-139+row*100;w=284+row*27
   self.line([(-w,b),(w,b)],'af7645',3,rough=.7)
  for k in [-1,1]:
   self.line([(k*94,-139),(k*122,160)],'b07746',3,rough=.6)
  self.rope([(-284,-139),(284,-139),(365,160),(-365,160),(-284,-139)],1,12)
  for xx,yy in [(-284,-139),(284,-139),(365,160),(-365,160)]:self.peg(xx,yy,1.35)
  for i in range(9):
   xx=(i%3-1)*(188+22*(i//3)); yy=-116+101*(i//3)
   self.oval(xx,yy+15,64,16,'b97d50',a=.68)
   p=pop(t,i*.06,.37)
   if p>0:
    self.c.save();self.c.clipRect(sk.Rect.MakeLTRB(xx-110,yy-190,xx+110,yy+16))
    self.carrot(xx,yy+31+98*(1-p),1.62,7*sin(i*7+1.72*t))
    self.c.restore()
    self.oval(xx-30,yy+15,17,8,'bf8149');self.oval(xx+25,yy+17,25,8,'b97d50')
  self.end()
