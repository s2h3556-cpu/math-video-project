from mono import *
class Movie(Mono):
 def returning(self):
  u=self.u
  self.note('두 장의 넓이를 식으로 쓰면?',87)
  self.cond('a=2')
  # A scale of 2 is used for every drawn copy.
  x0=415
  for j,(x,w,lab,i) in enumerate([(415,132,'4',87),(709,264,'4a',89),(997,132,'4',91),(1184,66,'/4a',92)]):
   p=u(i,0,.65)
   self.photo(x,320,w*p)
   self.eq(lab,x,515,53,C,p)
   if j:
    left=[0,493,851,1072][j];right=x-w/2-8
    self.arrow(left,320,right,320,INK,p)
    self.eq('×a' if j==1 else '÷a',(left+right)/2,272,40,A,p)
  self.label('한 변 (cm)',414,175,41,DIM,u(88))
  self.label('두 장',1184,417,40,A,u(93))
  self.photo(1184+68*u(93),320,66*u(93))
  self.seq([('(4a)^2',90),('÷a^2',91,.95),('÷a^2',92,.43),('×@2',93,.5)],658,76)
  self.label('넓이',406,658,50,G,u(90))
 def solve(self):
  u=self.u
  self.eq('(4a)^2÷a^2÷a^2×@2',800,102,65)
  self.cond('a=2')
  self.seq([('/{16a^2}{(a^2)^2}×2',94),('=/{16a^2}{a^4}×2',94,2.13)],275,66)
  for j,(x,i,name,col,what) in enumerate([(452,95,'부호',R,'+'),(750,95,'숫자',A,'16×2=32'),(1092,96,'문자',C,'a^{!2-4}=a^{!-2}')]):
   p=u(i,1.12 if j==1 else .1)
   self.label(name,x,415,46,col,p);self.under(x,448,88,col,p)
   self.eq(what,x,508,58,col,u(i,1.6 if j==1 else .61))
  self.seq([('/{32}{a^2}',97,.42),('=/{32}{2^2}',98,.22),('=/{32}{4}',98,1.27),('=&8',99,.3)],663,67,759)
  self.eq('cm^2',1041,666,55,G,u(99,.41))
 def check(self):
  u=self.u
  self.note('원본 한 장을 덮으려면?',100)
  self.seq([('4',100,.44),('→8',100,2.12),('→4',100,3.23),('→2  cm',100,4.38)],221,67)
  self.label('한 변',490,218,46,A,u(100))
  m=u(101,0,.71)
  side=156*(1+u(100,2.12,.57)-u(100,3.23,.57)-.5*u(100,4.38,.6))
  w=side*(1+m)
  if m:
   self.dash(641,320,318,318,m)
   self.line([(800,320),(800,638)],DIM,2,m);self.line([(641,479),(959,479)],DIM,2,m)
  self.photo(800-80*m,479-80*m,w)
  for j,(i,d) in enumerate([(102,0),(104,0),(104,.31)]):
   p=u(i,d,.64)
   x,y=[(880,399),(720,559),(880,559)][j]
   self.photo(x+200*(1-p),y+40*(1-p),156*p,-13*(1-p))
  self.label('원본',445,358,47,C,m)
  self.eq('4^2=16',445,431,55,C,m)
  self.eq('cm^2',445,498,41,DIM,m)
  self.label('한 장',1140,358,47,G,m)
  self.eq('2^2=4',1140,431,55,G,m)
  self.eq('cm^2',1140,498,41,DIM,m)
  self.label('두 장은 원본의 절반',800,703,53,A,u(102)*(1-u(104)))
  self.label('네 장이면 딱 맞아요!',800,703,55,G,u(104,.42))
 def final(self):
  u=self.u
  self.note('오늘의 두 가지 약속',105);self.cond('a≠0')
  self.seq([('a^3÷a^5',105),('=a^{!-2}',106),('=/{1}{a^{@2}}',106,1.14)],253,77)
  self.label('거듭제곱 먼저',555,411,55,INK,u(107))
  self.arrow(736,412,809,412,A,u(107,.94))
  self.label('나눗셈은 역수의 곱셈으로',1044,411,47,G,u(107,1.2))
  for j,(s,col) in enumerate([('부호끼리',R),('숫자끼리',A),('문자끼리',C)]):
   x=531+j*269;p=u(108,.14+j*.92)
   self.label(s,x,529,63,col,p)
   if j:self.arrow(x-169,531,x-108,531,DIM,p)
  self.photo(470,677,106*u(109))
  for j in range(4):self.photo(615+j%2*54,650+j//2*54,52*u(109,.27*j+(.0 if j<2 else 1.6)))
  self.label('두 장은 절반, 네 장은 원본과 같은 넓이',984,674,42,C,u(109,.45))
