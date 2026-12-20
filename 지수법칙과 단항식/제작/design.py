from stage import *
from lines import scenes
# Type for formulas. Each piece is measured once, including exponents and stacked fractions.
cols={'#':C,'!':R,'@':A,'&':G,'%':INK,'~':V}
@lru_cache(2000)
def layout(s,h,c):
 items=[]; x=0; k=0
 def getblock():
  nonlocal k
  if s[k]!='{':k+=1;return s[k-1]
  k+=1;start=k;depth=1
  while depth:
   depth+=(s[k]=='{')-(s[k]=='}');k+=1
  return s[start:k-1]
 def add(w,v,X,Y):
  items.extend([(a+X,b+Y,*z) for a,b,*z in v])
 while k<len(s):
  ch=s[k];k+=1
  if ch in cols:c=cols[ch];continue
  if ch==' ':x+=h*.16;continue
  if ch=='^':
   u,v=layout(getblock(),round(h*.63,1),c)
   add(u,v,x+h*.014,-h*.42);x+=u+h*.05;continue
  if ch=='/':
   a,b=getblock(),getblock()
   u,v=layout(a,round(h*.83,1),c);q,r=layout(b,round(h*.83,1),c)
   w=max(u,q)+.29*h
   add(u,v,x+(w-u)/2,-.55*h);add(q,r,x+(w-q)/2,.59*h)
   items.append((x+.028*h,0,None,w-.056*h,c,h*.043))
   x+=w;continue
  if ch in '[]': # tall parens
   items.append((x,0,ch,.38*h,c,h));x+=.38*h;continue
  if ch=='-':ch='−'
  f=IT if ch in 'abxymnp' else M
  sp=.11*h if ch in '×÷=≠+−→' and x else 0
  if ch=='=':sp=.19*h
  if ch=='→':f=ARROW
  w=ft(f,h).measureText(ch)
  items.append((x+sp+w/2,0,ch,h,c,f));x+=w+2*sp
 return x,items
class Design(Stage):
 def eq(self,s,x,y,h=72,c=C,p=1,limit=990,align=0,write=False):
  w,v=layout(s,h,c)
  scale=min(1,limit/max(w,1));w2=w*scale
  if p<=0:return w2
  self.push(x-w2*(1+align)/2,y,scale)
  if write and p<1:self.c.clipRect(sk.Rect.MakeLTRB(-5,-h*2,w*p,h*2))
  op=1 if write else p
  for a,b,ch,sz,ink,f in v:
   if ch is None:self.line([(a,b),(a+sz,b)],ink,f,op,.18)
   elif ch in '[]':
    self.push(a+(sz*.87 if ch=='[' else sz*.13),b,(1 if ch=='[' else -1)*f/100,0,f/100)
    self.line('M-2 -94 Q-48 -4 -2 94',ink,5.3,op)
    self.end()
   else:
    font=ft(f,sz); self.c.drawString(ch,a-font.measureText(ch)/2,b+sz*.288,font,paint(ink,0,0,op))
  self.end();return w2
 def seq(self,items,y,h=72,x=800,cap=980):
  widths=[layout(s,h,C)[0] for s,*_ in items]
  factor=min(1,cap/sum(widths));xx=x-sum(widths)*factor/2
  for (s,i,*rest),w in zip(items,widths):
   progress=self.u(i,*rest)
   self.eq(s,xx,y,h,C,progress,w*factor,-1,True)
   xx+=w*factor
 def note(self,s,i,d=0,y=94,co=C):
  p=self.u(i,d)
  self.label(s,800,y,66,co,p)
  self.under(800,y+46,ft(hand,66).measureText(s)*.8,A,self.u(i,d+.24,.65))
 def cond(self,s):
  self.eq(s,1314,95,41,DIM,limit=440)
 def cat(self,x,y,z,t,mood,hands,gaze,talk,tilt,hop,lift):
  self.shadow(x,y,z*.8)
  self.push(x,y-hop,z)
  self.push(48,-62,1,8*sin(t*2.5))
  for col,sz in [(K,31),('d98c46',24)]:
   self.line('M0 0 Q89 21 87 -57 Q88 -77 103 -72',col,sz)
  self.line('M88 -57 Q88 -77 103 -72','fff1d2',23);self.end()
  for d in [-1,1]:
   self.line([(d*31,-65),(d*31,-16)],K,31)
   self.line([(d*31,-65),(d*31,-16)],'c5843a',23)
   self.shoe(29*d,0,d,'355566')
  self.push(0,2*sin(3*t))
  for d,mode in zip([-1,1],hands):
   if mode!='think':self.arms(d,mode,t,lift if mode=='point' else 0,True)
  self.shape('M-30 -148 Q-70 -120 -62 -45 Q0 -31 62 -45 Q69 -115 30 -148Z','367f7d',K,4)
  self.line('M-54 -53 Q0 -40 55 -53','91c9aa',3)
  self.shape('M-47 -147 L-29 -91 L0 -115 L29 -91 L47 -147Z','faf0d6',K,2.7)
  self.line([(-43,-143),(-25,-83),(26,-83),(43,-143)],K,5)
  self.push(0,-77,1,3*sin(t*2))
  self.shape('M-40 -19 L-16 -19 L-12 -26 L12 -26 L18 -19 L40 -19 L40 22 L-40 22Z','52463f',K,3)
  self.shape([(-38,-15),(38,-15),(38,-4),(-38,-4)],'dcc6a6',None)
  self.oval(0,2,20,20,'eee4cc',K,2.8)
  self.oval(0,2,15,15,'233959',K,1.5)
  self.oval(-4,-4,5,5,'aad5da');self.oval(5,6,3,3,'80aaaf')
  self.oval(-30,-10,3,3,'cf4c32');self.end()
  self.push(0,-222,1,tilt+1.25*sin(t*2.3))
  self.shape('M-99 -33 Q-102 -77 -84 -114 Q-78 -124 -42 -85 Q4 -97 51 -79 Q84 -107 94 -100 Q104 -80 99 -28 C144 42 89 92 0 92 C-90 94 -143 39 -99 -33Z','efab50',K,4)
  self.shape('M-90 -54 Q-92 -79 -83 -97 L-56 -77Z M60 -69 L86 -88 L89 -46Z','ed8571',K,2.4)
  self.shape('M-111 19 Q-65 34 -23 4 Q-4 -15 13 0 Q53 31 111 18 C105 103 -91 119 -111 19Z','fff2cf',None)
  for d in [-1,1]:
   self.push(0,0,d,0,1)
   self.shape('M104 -13 L84 -6 L107 -1Z M108 4 L86 10 L108 14Z','ac5c37',None)
   self.line([(83,31),(132,22)],K,2.7);self.line([(87,41),(128,48)],K,2.5)
   self.end()
  self.push(0,11)
  self.features(t,gaze,talk,mood,True)
  self.shape([(-6,8),(6,8),(0,13)],K,K,1.5);self.end()
  self.push(-9,-75,1,-9)
  self.shape('M-72 14 Q-100 0 -75 -24 C-58 -42 -33 -57 13 -44 Q86 -28 69 2 L54 17Z','35516a',K,3.6)
  self.shape('M-70 5 Q-12 -7 57 8 L54 21 Q-15 10 -72 18Z','244053',K,3.3)
  self.line('M-60 -17 Q-42 -35 -13 -35','638aa1',5)
  self.line([(0,-44),(4,-54)],K,8);self.star(-48,-4,13,GOLD,5,K,1.6);self.end();self.end()
  for d,mode in zip([-1,1],hands):
   if mode=='think':self.arms(d,mode,t,0,True)
  self.end();self.end()
 def players(self):
  t=self.t;i=active(t);dt=t-starts[i];m=speaking(t)
  big=1-self.u(2,-.1,.85)
  ask=L[i][1].endswith('?') or i in (0,29,30,31,96)
  joy=i in (12,17,28,35,38,45,51,61,64,70,81,86,99,104,108,109)
  for male in [True,False]:
   d=1 if male else -1;sp=(L[i][0]=='M4')==male
   x=800-d*(626-big*118);y=713+big*13
   z=.816+.52*big if male else .93+.53*big
   if sp:gest='think' if ask and dt<1.62 else 'point' if i%3!=0 or dt>1.7 else 'open'
   else:gest='think' if ask and dt>.66 else 'down'
   if sp and joy:gest='raise' if dt<1.1 else 'open'
   if t>ends[i]+.14:gest='think' if ask else 'down'
   hands=('down',gest) if male else (gest,'down')
   if male and t<2:hands=('v','down')
   if male and i in (6,18,31,40,45,56,72,81,99,104,109):hands=('cross','cross')
   if not male and i==104:hands=('raise','raise')
   mood='ask' if ask and sp else 'think' if ask else 'joy' if joy and dt<1.12 else 'smile'
   if not male and i in (0,31,96):mood='wow'
   gaze=(0,0) if i>=108 or (sp and ask and dt>1.35) or (male and t<2) else (d*.97,-.71 if dt<1.8 else -.2)
   rot=sin(t*1.98+d)*(4.9 if ask else 2.2)+d*(-3 if sp else 2)
   hop=16*sin(pi*sat(dt/.48)) if joy and sp else 0
   fn=self.person if male else self.cat
   fn(x,y,z,t,mood,hands,gaze,m if sp else 0,rot,hop,-31 if dt<1.8 else -4)
   if sp and ask and .1<dt<2:
    self.label('?',x-94*d*z,y-z*(440 if male else 390),76*z,R,ramp(dt,.1,.36)*(1-ramp(dt,1.5,2)),-d*10)
   if joy and sp and .05<dt<1.15:self.sparkle(x-d*110*z,y-z*(388 if male else 340),18*sin((dt-.05)/1.1*pi))
 def photo(self,x,y,w,angle=0):
  if w<.1:return
  self.push(x,y,w/200,angle)
  self.c.clipRect(sk.Rect.MakeLTRB(-100,-100,100,100))
  self.shape([(-100,-100),(100,-100),(100,100),(-100,100)],'acd4da',None)
  self.oval(52,-51,26,26,'ffcf65')
  for a,b in [(-102,-68),(20,-17),(-84,-46)]:
   self.push(a,b); self.shape('M0 0 Q8 -10 15 -7 Q21 -23 35 -11 Q49 -11 59 0Z','fff7d9',None);self.end()
  self.shape('M-100 13 Q-33 6 102 17 L102 101 L-102 101Z','487e9b',None)
  self.shape('M-100 22 Q-57 12 -39 24 Q41 32 102 26 L99 52 Q37 44 -101 50Z','70acb8',None)
  self.shape('M-110 34 Q-48 -3 -9 28 Q10 38 25 41 L39 63 L-103 77Z','536958',K,2.3)
  self.shape('M-105 32 L-55 19 L-9 25 L-37 44 L-105 56Z','92a757',None)
  self.shape('M-46 23 L-37 -48 L-14 -48 L-5 26Z','fff7dc',K,2.8)
  self.shape('M-43 2 L-41 -16 L-11 -16 L-9 3Z','cf4b34',None)
  self.shape([(-37,-46),(-37,-62),(-14,-62),(-14,-46)],'ffb838',K,3)
  self.shape([(-46,-62),(-25,-78),(-5,-62)],R,K,2.6)
  self.line([(-45,-45),(-6,-45)],K,4)
  self.line([(-26,-31),(-26,-26)],K,5);self.line([(-26,13),(-26,22)],K,7)
  for a,b in [(7,-69),(24,-83),(62,-9)]:
   self.push(a,b);self.line('M-8 -3 Q-2 -4 0 2 Q4 -4 9 -4',NAVY,2.3);self.end()
  for j in range(20):
   a=(j*59)%188-93;b=75+(j*37)%24 if a<40 else 28+(j*23)%70
   self.line([(a,b),(a+9+(j%3)*8,b-1)],'f9efc3',2.1,.8,.42)
  self.line([(-100,-100),(100,-100),(100,100),(-100,100),(-100,-100)],K,4)
  self.end()
 def render(self,t):
  self.t=t;self.start()
  i=active(t)
  which='album'
  for s,k in scenes.items():
   if t>=at(k,-.08):which=s
  getattr(self,which)()
  self.players()
  if t<ends[i]:self.txt(L[i][1],800,820,39,DARK,body)
  return self.finish()
