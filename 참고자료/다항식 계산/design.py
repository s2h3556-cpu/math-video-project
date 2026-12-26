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
  if ch in '〈〉': # tall parens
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
   elif ch in '〈〉':
    self.push(a+(sz*.87 if ch=='〈' else sz*.13),b,(1 if ch=='〈' else -1)*f/100,0,f/100)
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
