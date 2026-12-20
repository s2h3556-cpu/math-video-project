from design import *
class Bakery(Design):
 def cookie(self,x,y,r,bonus=False,rot=0):
  if r<.4:return
  self.push(x,y,r/20,rot)
  if not hasattr(self,'bakes'):self.bakes={}
  if bonus not in self.bakes:
   rec=sk.PictureRecorder();old=self.c
   self.c=rec.beginRecording(sk.Rect.MakeLTRB(-24,-24,24,24))
   self.oval(0,2,18.3,18,'aa5931',K,1.85)
   self.oval(0,-1,18.5,17.5,'f3bc65' if not bonus else 'ffdc9b','784120',1.5)
   self.line('M-14 -6 Q-10 -16 2 -15','ffda93',2.1,.9,.5)
   for dx,dy in [(-7,-6),(7,-9),(9,4),(-3,8),(0,-.5),(-12,3)]:
    self.oval(dx,dy,2.8,2.55,'70351f' if not bonus else 'bd4239',r=dx*9)
    self.oval(dx-.6,dy-1,.9,.67,'ebaa71')
   if bonus:self.star(0,0,10,'f9d457',5,'a95126',1.4)
   self.bakes[bonus]=rec.finishRecordingAsPicture();self.c=old
  self.c.drawPicture(self.bakes[bonus]);self.end()
 def baker(self,x,floor,s,t,mood,hands,look,talk,tilt,hop,lift):
  self.shadow(x,floor,s*.76);self.push(x,floor-hop,s)
  for d in (-1,1):
   self.oval(d*29,-30,23,30,JUICE,K,3.8);self.oval(d*34,-12,24,13,'e8a14d',K,3)
   for k in [27,35]:self.line([(d*k,-9),(d*(k+1),-3)],'9e582c',1.7)
  self.push(0,2*sin(t*3))
  self.oval(56,-60,18,17,JUICE,K,3.5)
  for d,mode in zip([-1,1],hands):
   if mode!='think':self.arms(d,mode,t,lift if mode=='point' else 0,True)
  self.oval(0,-90,61,68,JUICE,K,3)
  self.shape('M-40 -150 L-30 -113 L29 -113 L39 -150 L52 -142 L44 -105 Q59 -93 62 -42 Q1 -31 -62 -42 Q-60 -91 -44 -105 L-53 -143Z','338379',K,3.5)
  for d in [-1,1]:self.oval(d*35,-106,6,6,GOLD,K,1.8)
  self.line('M-53 -49 Q0 -40 53 -49','8ec2a9',2)
  self.cookie(0,-78,24)
  self.push(0,-216,1,tilt+1.7*sin(t*2.2))
  for d in [-1,1]:
   self.oval(69*d,-54,30,32,JUICE,K,4)
   self.oval(69*d,-54,17,18,'f8a380','ac602d',2)
  self.shape('M-103 9 Q-100 -79 0 -80 Q96 -78 103 10 Q109 86 0 90 Q-109 88 -103 9Z','e8a14e',K,4)
  self.line('M-84 -21 Q-76 -40 -58 -49','ffd48b',5,.82,.5)
  self.oval(look[0]*6,39,52,43,'ffebbc')
  self.push(0,9);self.features(t,look,talk,mood,True)
  self.oval(look[0]*7,6+look[1]*3,7,4.6,K);self.end()
  self.push(3,-62,1,4)
  self.shape('M-47 0 L-51 -26 C-99 -42 -67 -94 -37 -80 Q-3 -117 33 -81 C67 -92 91 -42 49 -28 L44 1 Q0 -12 -47 0Z','fffaf0',K,4)
  self.line('M-48 -21 Q-1 -34 48 -20 M-33 -40 Q-28 -27 -19 -26 M23 -26 Q33 -32 33 -42','ccbaa0',3.4)
  self.line('M-43 -7 Q3 -17 41 -6','e6d6c1',4.5)
  self.end();self.end()
  for d,mode in zip([-1,1],hands):
   if mode=='think':self.arms(d,mode,t,0,True)
  self.end();self.end()
 def players(self):
  t=self.t;i=active(t);dt=t-starts[i];m=speaking(t)
  big=1-self.u(1,-.61,.68)
  ask=L[i][1].endswith('?') and i!=108
  joy=i in (6,11,15,19,21,25,29,31,37,40,48,52,55,61,66,67,74,82,91,97,102,107)
  for male in [True,False]:
   d=1 if male else -1;sp=(L[i][0]=='M4')==male
   x=800-d*(642-big*398);y=702+big*40
   z=.83+.69*big if male else .84+.60*big
   if sp:gest='think' if ask and dt<1.48 else 'point' if i%3 or dt>1.7 else 'open'
   else:gest='think' if ask and dt>.66 else 'down'
   if sp and joy:gest='raise' if dt<1.1 else 'open'
   if t>ends[i]+.14:gest='think' if ask else 'down'
   hands=('down',gest) if male else (gest,'down')
   if i==0:hands=('v','down') if male else ('down','raise')
   if male and i in (7,17,22,29,41,48,52,63,77,93,102,108):hands=('cross','cross')
   if not male and i==102:hands=('raise','raise')
   mood='ask' if ask and sp else 'think' if ask else 'joy' if joy and dt<1.16 else 'smile'
   gaze=(0,0) if i>=103 or (sp and ask and dt>1.49) or i==0 else (d*.99,-.77 if dt<1.8 else -.2)
   rot=sin(t*1.98+d)*(4.9 if ask else 2.2)+d*(-3 if sp else 2)
   hop=16*sin(pi*sat(dt/.48)) if joy and sp else (6*sin(6*t) if i==0 and not male else 0)
   fn=self.person if male else self.baker
   fn(x,y,z,t,mood,hands,gaze,m if sp else 0,rot,hop,-31 if dt<1.8 else -4)
   if sp and ask and .1<dt<2:
    self.label('?',x-94*d*z,y-z*(440 if male else 390),76*z,R,ramp(dt,.1,.36)*(1-ramp(dt,1.5,2)),-d*10)
   if joy and sp and .05<dt<1.15:self.sparkle(x-d*110*z,y-z*(388 if male else 340),18*sin((dt-.05)/1.1*pi))
 def box(self,x,y,w,h,fill,edge=K,r=16,p=1,thick=3):
  if p<=0:return
  b=sk.Rect.MakeXYWH(x-w/2,y-h/2,w,h)
  if fill:self.c.drawRoundRect(b,r,r,paint(fill,0,0,p))
  if edge:self.c.drawRoundRect(b,r,r,paint(edge,thick,.43,p))
 def pan(self,x,y,n,m,sz,p=1):
  w=n*sz+22;h=m*sz+22
  self.box(x,y+6,w,h,'aa9180',K,18,p)
  self.box(x,y,w,h,'e7dcc5',K,18,p)
  self.box(x,y,w-15,h-15,'fff1cf','a28b72',12,p,2)
 def grid(self,x,y,n,m,sz,p=1,bonus=0):
  for j in range(m):
   for k in range(n):
    z=sat(p*(m+1)-j-k/n)
    self.cookie(x+sz*(k-(n-1)/2),y+sz*(j-(m-1)/2),sz*.435*z,k>=n-bonus,19*k+7*j)
 def packet(self,x,y,p=1,z=1):
  if p<=0:return
  self.push(x,y,z*p)
  self.shape('M-64 -54 L-49 -82 L-65 -118 L-32 -111 L-7 -120 L19 -109 L52 -118 L37 -81 L66 -52 L70 54 Q0 65 -70 54Z','f4d4a1','935d39',3)
  self.box(0,0,114,90,'fff6dd','b47849',14)
  self.line([(-49,-80),(40,-80)],G,8)
  self.shape('M-3 -81 Q-40 -113 -31 -82 Q-30 -69 -3 -81 Q35 -109 25 -82 Q21 -71 -3 -81Z','74aea3',G,3)
  self.line('M-16 -61 L-4 -81 L13 -59',G,5)
  self.end()
 def collect(self,x,y,sz,targets,p=1,take=0):
  self.pan(x,y,6,6,sz,p)
  for j in range(36):
   k=j%6;l=j//6
   a=x+sz*(k-2.5);b=y+sz*(l-2.5)
   z=sat(p*7-l-k/6)
   if k>=4 and l>=2:
    u=(l-2)*2+k-4;v=u%4;cx,cy=targets[u//4]
    q=smooth((take*1.76-u*.106))
    if q>0:self.oval(a,b,sz*.37,sz*.37,None,'cbb493',1.5,q)
    a=lerp(a,cx+((v%2)-.5)*47,q);b=lerp(b,cy+(v//2-.5)*42,q)-85*sin(pi*q)
    r=lerp(sz*.425,19,q)
   else:r=sz*.425
   self.cookie(a,b,r*z,False,j*13)
 def write(self,i,s,y,h=68,delay=0,x=800,c=C,limit=1000):
  self.eq(s,x,y,h,c,self.u(i,delay,.66),limit,write=True)
 def render(self,t):
  self.t=t;self.start()
  i=active(t)
  which='intro'
  for s,k in scenes.items():
   if k<len(starts) and t>=at(k,-.11):which=s
  getattr(self,which)()
  self.players()
  if t<ends[i]:
   sub=L[i][1];fs=min(40,1480/ft(body,40).measureText(sub)*40)
   self.txt(sub,800,820,fs,DARK,body)
  return self.finish()
