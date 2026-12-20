from design import *
class Laws(Design):
 def album(self):
  u=self.u;t=self.t
  self.note('사진 두 장이면 충분할까?',0,-.1)
  q=u(2,-.1,.9);move=u(4,-.12,.7)
  x=800-270*move;y=401+66*q-44*move
  size=302-102*q+200*u(2,1.35,1.05)-200*u(3,.84,.65)-100*u(3,2.35,.66)
  self.photo(x,y,size,-4*(1-q))
  self.label('사진전 엽서',800,624,54,A,1-u(1),-3)
  self.eq('4 cm',800,615,59,C,u(1)*(1-q))
  for j,(a,b) in enumerate([(2,1.11),(3,.57),(3,2.15)]):
   p=u(a,b);self.eq('×2' if j==0 else '÷2',590+210*j,235,54,A if not j else C,p)
   if j:self.arrow(654+(j-1)*210,236,724+(j-1)*210,236,DIM,p)
  if move:
   self.photo(x+122,y,size*move)
   self.eq('?',794,y,93,R,move)
   self.photo(1022,y,200*move)
   self.label('두 장',590,581,56,G,move);self.label('원본 한 장',1022,581,53,C,move)
   self.label('길이는 절반, 넓이도 절반일까?',800,692,52,A,u(5))
 def product(self):
  u=self.u
  self.note('같은 밑끼리 곱할 때',7)
  q=u(10,0,.7);x=800-147*q
  self.eq('a×a',x,413,89,C,u(7,.46,.95),write=True)
  self.eq('a^{@2}',x,252,112,C,u(8,.53))
  self.label('밑',x-170,295,53,C,u(9,.25)*(1-q))
  self.arrow(x-133,284,x-58,260,C,u(9,.51)*(1-q))
  self.label('지수',x+155,190,50,A,u(9,1.55)*(1-q))
  self.arrow(x+106,192,x+60,197,A,u(9,1.63)*(1-q))
  self.eq('×',800,252,89,INK,q);self.eq('a^{@3}',955,252,112,C,q)
  self.eq('×',800,413,81,INK,u(11,.28))
  self.eq('a×a×a',1010,413,81,C,u(11,.38,.8),write=True)
  for xx,l,n,d in [(653,196,2,1.47),(1010,315,3,2.65)]:
   j=u(11,d);self.under(xx,467,l,A,j)
   self.label(str(n)+'개',xx,513,48,A,j)
  self.seq([('a^{@2+3}',12,.1),('=a^{@5}',12,1.48)],599,81)
  self.eq('a^m×a^n=a^{@m+n}',800,706,61,C,u(13,.65))
  self.label('m, n은 자연수',1297,99,40,DIM,u(13))
 def power(self):
  u=self.u
  self.note('거듭제곱을 또 거듭제곱하면?',14)
  self.eq('(a^{@2})^{@3}',800,248,96,C,u(14))
  for j in range(3):
   x=515+j*285;p=u(15,.58+j*.64)
   self.eq('(a×a)',x,402,64,C,p)
   if j:self.eq('×',x-143,402,58,INK,p)
   self.under(x,451,192,A,u(16,.15+j*.39))
   self.label('2개',x,489,44,A,u(16,.15+j*.39))
  self.seq([('a^{@2×3}',17,.4),('=a^{@6}',17,1.6)],590,90)
  self.eq('(a^m)^n=a^{@mn}',800,705,64,C,u(18,.5))
  self.label('m, n은 자연수',1327,99,40,DIM,u(18))
 def cancel(self,m,n,show,cross,finish,yy=394):
  u=self.u
  # Keep paired factors aligned, then collect the surviving factors.
  p=u(show);f=u(finish);count=max(m,n)
  x0=800-(count-1)*62
  bar=count*124-22
  self.line([(800-bar/2,yy),(800+bar/2,yy)],C,4,p*(1-f),.38)
  for r,num in [(-1,m),(1,n)]:
   y=yy+r*58
   for k in range(num):
    x=x0+124*k
    q=u(show,.1+k*.118+(.93 if r==1 else 0))
    z=u(cross,(.28+.85*k) if m!=n else 0 if k==0 else 3.78+k*.52)
    if k:self.eq('×',x-62,y,54,DIM,q*(1-f))
    self.eq('a',x,y,76,C,q*(1-f)*(1-.61*z if k<3 else 1))
    if k<3:
     self.line([(x-24,y+31),(x+24,y-32)],R,4,1-f,.42,z)
     self.eq('1',x+27,y-28,31,R,sat(2*z-1)*(1-f))
    elif m!=n:
     self.under(x,y+36,48,A,u(cross,2.11+.32*(k-3))*(1-f))
  if m!=n:
   self.eq('/{a×a}{1}' if m>n else '/{1}{a×a}',800,yy,78,C,f)
   self.label('분자에 2개' if m>n else '분모에 2개',1114,yy+(-47 if m>n else 47),50,A,f)
  else:self.eq('1×1×1=1',800,yy,76,G,f)
 def divide(self):
  self.note('같은 밑끼리 나눌 때',19)
  self.cond('a≠0')
  self.seq([('a^5÷a^3',20),('=/{a^5}{a^3}',21)],244,72)
  self.cancel(5,3,21,22,23,453)
  self.seq([('a^{@5-3}',23,.65),('=a^2',23,2.09)],655,86)
 def equal(self):
  u=self.u;self.note('지수가 같으면?',24);self.cond('a≠0')
  self.eq('a^3÷a^3=/{a^3}{a^3}',800,245,73)
  self.cancel(3,3,24,26,28,453)
  self.eq('/aa=1',800,657,65,G,u(27))
  self.label('한 쌍마다 1',531,657,50,A,u(27,.55))
 def negative(self):
  u=self.u;self.note('지수를 뺐더니 마이너스?',29);self.cond('a≠0')
  self.seq([('a^3÷a^5',29),('=a^{!3-5}',30,.07),('=a^{!-2}',30,1.37)],236,85)
  q=1-u(32,1.35)
  self.label('답 앞에 붙일까?',800,448,62,R,u(31)*q)
  self.eq('3-5=!-2',800,416,74,A,u(30)*(1-u(31)))
  self.eq('/{a^3}{a^5}',800,448,89,C,u(32,1.42)*(1-u(33)))
  self.cancel(3,5,33,34,35,450)
  self.seq([('a^{!-2}',36),('=/{1}{a^{@5-3}}',36,1.3),('=/{1}{a^{@2}}',36,2.69)],664,74)
 def why(self):
  u=self.u;self.note('지수의 부호를 다시 보자',37)
  self.eq('a=2',800,211,68,G,u(37))
  self.seq([('2^3÷2^5',37,.55),('=/{8}{32}',37,2.37),('=/{1}{4}',38,.3)],368,84)
  self.seq([('2^{!-2}',39),('=/{1}{2^2}',39,1.16),('=/{1}{4}',39,2.46)],577,81)
  self.label('음의 지수는 분수로!',800,717,60,R,u(40))
 def cases(self):
  u=self.u;self.note('어디에 남을까?',41)
  self.cond('a≠0');self.label('m, n은 자연수',280,94,41,DIM)
  for j,(i,d,rel,ans,desc) in enumerate([(41,0,'m > n','a^{@m-n}','분자에'),(42,.03,'m=n','1','같으면 1'),(42,1.47,'m < n','/1{a^{@n-m}}','분모에')]):
   y=221+131*j;p=u(i,d)
   self.eq(rel,461,y,54,INK,p)
   self.eq('a^m÷a^n = '+ans,808,y,61,C,p)
   self.label(desc,1173,y,45,A,p)
  self.under(1173,524,130,A,u(43,.25))
  self.seq([('a^2÷a^6',44),('=/{1}{a^{@6-2}}',45),('=/{1}{a^{@4}}',45,1.57)],671,70)
 def distribute(self):
  u=self.u;self.note('괄호 안의 각 인수에 지수 분배',46)
  self.seq([('(#a&b#)^{@3}',46),('=a&b#×a&b#×a&b',47),('=a^{@3}&b^{@3}',47,2.38)],229,68)
  self.eq('(ab)^m=a^mb^m',800,314,51,DIM,u(47,3.32))
  self.seq([('(@2#x)^4',48),('=@2^4#x^4',49,.32),('=@16#x^4',49,2.4)],421,74)
  self.seq([('[/x3]^2',50),('=/{x^2}{@3^2}',50,1.62),('=/{x^2}{@9}',51,.54)],600,71,665)
  self.eq('[/ab]^m=/{a^m}{b^m}',1089,601,46,DIM,u(51,1.2))
  self.label('m은 자연수',1362,93,40,DIM,u(47));self.eq('b≠0',1089,686,39,DIM,u(51,1.2))
