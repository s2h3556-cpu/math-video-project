from first import *
class Second(First):
 def power(self):
  t=self.t;u=self.u
  self.title('유한소수의 분모')
  if t<at(43,-.13):
   for j in range(10):
    y=224+j*35
    self.line([(356,y),(706,y)],DIM,1.7,.65,.47,u(40,-.1+j*.024))
    self.line([(356+j*35,224),(356+j*35,574)],DIM,1.7,.68,.37,u(40,j*.027))
   self.line('M706 224 L706 574 L356 574',DIM,1.8,.7,.45)
   q=u(40,.34,2.1)*23
   for n in range(23):
    x=356+n%10*35;y=224+n//10*35;f=sat(q-n)
    if f:
     self.shape([(x+2,y+2),(x+33,y+2),(x+33,y+33),(x+2,y+33)],C,None,a=f*.71)
     for a in range(3,31,6):self.line([(x+3,y+a),(x+a,y+3)],C,2.8,f*.6,.64)
   self.label('100칸 중 23칸',531,651,52,C,u(40,1.82))
   self.num('0.23',885,305,75,C)
   self.num('=',1008,305,62,INK,u(40,.87))
   self.frac(1139,305,23,100,66,C,u(40,1.15),A)
   self.mark(1139,344,73,48,u(41,1.19))
   self.num('0.123',877,521,72,C,u(42))
   self.num('=',1008,521,62,INK,u(42,.23))
   self.frac(1139,521,123,1000,66,C,u(42,.45),A)
   return
  for j,(s,n,b,exp,prod) in enumerate([('0.3',3,10,'10','2 × 5'),('0.23',23,100,'10²','2² × 5²'),('0.123',123,1000,'10³','2³ × 5³')]):
   y=240+170*j
   self.num(s,440,y,59,C)
   self.num('=',565,y,56,INK)
   self.frac(670,y,n,b,51,C,1,A)
   p=u(43,.27+j*.57)
   self.num('=',785,y,56,INK,p)
   self.frac(881,y,n,exp,51,C,p,A)
   p=u(44,.2) if j==0 else u(45,.13+(j-1)*.72)
   self.num('=',984,y,56,INK,p)
   self.frac(1137,y,n,prod,51,C,p,A)
  self.label('약분해도 분모의 소인수는 2 또는 5',800,728,47,A,u(46))
 def pairs(self):
  t=self.t;u=self.u
  self.title('분모가 20이라면?')
  g=u(49,.48,.82)
  self.num('20',451-80*g,289,75,INK)
  self.num('× 5',475,289,65,A,g)
  self.num('=',571-10*g,289,63,INK,u(48,.84)*(1-4*g*(1-g)))
  for j,(n,x,col) in enumerate([(2,697,C),(2,884,C),(5,1071,A)]):
   self.chip(lerp(x,[643,997,810][j],g),289+([0,1,-1][j]*91*sin(g*pi)),n,col,1,u(48,.08+.32*j))
  for j,x in enumerate([790,978]):
   self.num('×',x,289,49,INK,u(48,.19+.33*j)*(1-g))
  self.label('5가 하나 더 필요해!',834,478,56,A,u(48,1.58)*(1-g))
  if g>0:
   self.chip(1164,444-155*g,5,A,1,g)
   for x in [726,904,1081]:self.num('×',x,289,47,INK,g)
   self.under(475,342,95,A,g*(1-u(50,1.1)))
   if t<at(50,-.07):self.label('분자와 분모에 각각 × 5',800,581,53,G,u(49,.78))
  if t>=at(50,-.07):
   for j,x in enumerate([726,1081]):
    p=u(50,.04+j*.31)
    self.line([(x-138,353),(x-138,374),(x+138,374),(x+138,353)],G,3.2,.93,.45,p)
    self.num('10',x,430,68,G,p)
   self.num('×',904,430,57,INK,u(50,.69))
   self.num('20 × 5 = 100',800,574,78,C,u(50,1.32))
   self.label('분자에도 같은 수를 곱한다',800,707,49,G,u(51))
 def divide(self):
  t=self.t;u=self.u
  if t<at(54,-.13):
   self.title('다른 소인수가 남으면?')
   for j,n in enumerate([3,7]):
    x=587+426*j;p=u(52,.28+j*.61)
    self.chip(x,315,n,V,1.19,p)
    self.line([(x,409),(x,464)],V,3,p,.5)
   self.label('기약분수의 분모',800,230,47,INK)
   self.label('10의 거듭제곱이 될 수 없다',800,515,60,V,u(53,.14))
   self.label('나눗셈은 끝나지 않는다',800,662,56,C,u(53,2.4))
   self.arrow(800,565,800,604,C,u(53,2.25))
   return
  if t<at(57,-.13):
   self.frac(598,129,1,6,67)
   self.num('=',701,129,70,INK,u(54,2.36))
   count=int(t>at(55,1))+int(t>at(56,.45))+int(t>at(56,1.14))
   self.dots(798,129,'0.1'+'6'*count+'…',73,[],C,1,cent=False,high=range(3,3+count)) if t>at(54,2.36) else None
   for j,title in enumerate(('나눗셈','몫','나머지')):
    self.label(title,[548,849,1114][j],269,54,[INK,C,A][j],u(54,.55))
   for j,(val,digit,idx) in enumerate([(10,1,54),(40,6,55),(40,6,56)]):
    y=377+j*132
    a,b,c=([1.46,2.66,3.91],[.1,1.1,2.64],[.11,.59,1.15])[j]
    self.num(f'{val} ÷ 6',548,y,59,INK,u(idx,a))
    self.arrow(681,y,765,y,DIM,u(idx,a+.21))
    self.num(digit,849,y,69,C,u(idx,b))
    self.chip(1114,y,4,A,.81,u(idx,c))
    if j:
     self.line(f'M1095 {y-88} C1001 {y-45} 711 {y-92} 494 {y-49}',A,2.6,.83,.6,u(idx,-.13,.44))
     self.line([(515,y-45),(494,y-49),(507,y-62)],A,2.8,u(idx,.21))
   self.label('같은 나머지 → 같은 몫',800,736,46,G,u(56,2.15))
   return
  self.title('나머지는 몇 종류일까?')
  self.label('6으로 나눌 때',798,235,55,INK)
  for j in range(6):
   x=425+j*150
   self.chip(x,353,j,G if j==0 else (A if j==4 else C),.96,u(57,.12+j*.3))
  p=u(58,-.09,.51)
  self.arrow(425,423,425,527,G,p)
  self.label('끝난다',425,588,57,G,p)
  self.line('M522 426 L522 449 L1224 449 L1224 426',C,3,.94,.42,p)
  self.label('0이 아닌 나머지는 5종류',884,514,48,C,u(58,.33))
  self.label('같은 나머지가 다시 나온다',884,590,50,C,u(58,1.62))
  self.label('유한소수',425,705,57,G,u(59,1.1))
  self.label('순환소수',884,705,57,A,u(59,2.1))
