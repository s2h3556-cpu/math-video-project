from third import *
class Last(Third):
 def setdrink(self,c,n,b):
  self.fruit(523,118,1.04,c)
  self.label(('오렌지 주스' if c==A else '포도 주스')+f'   {n} L ÷ {b}잔',859,119,63,c)
  self.under(807,177,582,c)
  self.label('한 잔의 양 (L)',800,239,44,DIM)
 def orange(self):
  u=self.u;t=self.t
  self.setdrink(A,21,60)
  q=u(103,.06,.85);g=u(104,.42,.92);x=800-356*q
  self.frac(x,382,21,60,70,A)
  self.mark(x,424,61,48,u(101,.59)*(1-u(102,.27)),V)
  if t<at(103):
   p=u(101,.97)*(1-u(102,0))
   self.num('60 = 2² × 3 × 5',800,563,66,INK,p)
   self.mark(883,567,32,48,u(101,1.8)*(1-u(102,0)),R)
   self.label('순환소수?',800,686,62,V,u(101,2.84)*(1-u(102,-.17)))
   self.label('먼저 약분!',800,614,73,G,u(102))
   return
  self.num('=',542,382,54,INK,u(103,.93))
  self.frac(657,382,7,20,70,A,u(103,1.22))
  for h in (-1,1):self.num('÷3',511,382+h*62,35,G,u(103,.37)*(1-u(104,.14)))
  self.num('20 = 2² × 5',813,572,64,C,u(103,2.22)*(1-u(105,.08)))
  self.num('=',751,382,54,INK,u(104,.68))
  self.frac(893,382,'7 × 5','20 × 5',58,A,u(104,.86))
  self.num('=',1024,382,54,INK,u(104,2.36))
  self.frac(1137,382,35,100,67,A,u(104,2.63))
  if t>=at(105):
   a=u(105,.38)
   if a>0:
    self.machine(755,569,.97*a,'0.35 L',A)
    self.cup(1026,624,.86,A,u(105,.48,1.18)*.86)
   self.num('0.35 × 60 = 21 L',787,714,63,A,u(106,.08))
   self.line('M1078 700 L1096 720 L1132 673',G,6,1,.67,u(106,1.36))
 def grape(self):
  t=self.t;u=self.u
  self.setdrink(V,6,28)
  p=u(108,.14,.89)
  self.frac(801-341*p,373,6,28,68,V)
  if t<at(108):
   self.label('기약분수로 만들면?',800,591,62,C,u(107,.82))
   for j in range(3):self.oval(755+j*45,702,8,8,A,a=u(107,2.23+.39*j))
   return
  self.num('=',553,373,63,INK,u(108,.62))
  self.frac(668,373,'6 ÷ 2','28 ÷ 2',54,V,u(108,.91))
  self.num('=',799,373,59,INK,u(108,1.8))
  self.frac(887,373,3,14,65,V,u(108,2.06))
  self.num('=',988,373,63,INK,u(109))
  self.frac(1118,373,3,'2 × 7',62,V,u(109,.33))
  self.mark(1173,404,32,45,u(109,1.13),A)
  self.label('7이 남는다',806,562,58,V,u(109,1.53)*(1-u(110,.05)))
  self.label('순환소수',804,681,59,A,u(109,2.12))
  s='0.2142857142857…';z=71
  self.dots(800,552,s,z,[],V,u(110,.16,2.52),1,True,range(3,9))
  self.under(800-2*.56*z,610,226,A,u(110,1.14,.89))
  self.under(800+4*.56*z,610,226,V,u(110,2.03,.88))
 def reverse(self):
  t=self.t;u=self.u
  self.title('분수로 되돌려 검산')
  self.dots(800,263,'0.2142857',84,[3,8],V,1,1,True,range(3,9))
  self.under(800+.56*84*1.5,320,.56*84*5.85,A,u(112,.05))
  self.under(800-.56*84*2,320,37,G,u(112,.84))
  self.line([(346,471),(764,471)],V,3.1,1,.47,u(112,-.05))
  self.num('999999',546,520,59,A,u(112,.12))
  self.num('0',661,520,59,G,u(112,.86))
  self.num('2142857',510,414,58,V,u(113,.28))
  self.num('− 2',696,414,58,G,u(113,1.63))
  self.num('=',811,471,51,INK,u(113,2.35))
  self.frac(956,471,2142855,9999990,51,V,u(113,2.54))
  self.num('=',1103,471,52,INK,u(114,.14))
  self.frac(1198,471,3,14,64,V,u(114,.59))
  self.mark(1198,473,61,85,u(114,1.25),G)
  self.label('분자와 분모를 각각 714285로 나누기',798,675,47,G,u(114,-.1))
 def remains(self):
  u=self.u;t=self.t
  self.title('셋째 자리까지만 입력하면?')
  self.machine(779,278,1.02,'0.214 L',V)
  self.label('한 잔',508,276,51,V)
  self.num('0.214 × 28 = 5.992 L',804,423,67,V,u(116,.28))
  for j in range(28):
   x=364+j*32
   self.cup(x,558,.233,V,.85*u(116,.23+j*.05,.32),False)
  self.counter(795,559,925)
  self.num('6 − 5.992 = 0.008 L',705,680,58,V,u(117,-.23))
  self.num('= 8 mL',1078,680,65,A,u(117,.29))
  self.mark(1109,681,87,61,u(117,1.17),A)
  if t>at(117,.3):
   self.push(1265,665+8*sin(3*t),self.v(117,.33))
   self.shape('M0 -36 Q-38 4 -17 22 Q1 35 17 22 Q38 4 0 -36Z','8b70ab',V,2)
   self.line('M-9 -2 Q-18 10 -7 14','eddff0',3.4);self.end()
 def endnote(self):
  t=self.t;u=self.u
  if t<at(121,-.12):
   self.title('정수가 아닌 유리수')
   self.label('먼저 기약분수로!',800,245,62,C,u(118,.55))
   self.label('분모의 소인수',800,325,53,INK,u(118,1.54))
   for j,(x,col,s,f,n,d) in enumerate([(567,A,'2 또는 5뿐','유한소수',7,20),(1033,V,'그 밖의 소인수도 있음','순환소수',3,14)]):
    p=u(119+j,-.14)
    self.line([(800,373),(x,373),(x,421)],col,3,.94,.5,p)
    self.label(s,x,470,46,col,u(119+j,.19))
    self.frac(x,583,n,d,55,col,u(119+j,.63))
    self.label(f,x,712,64,col,u(119+j,1.07))
    if p>0:self.fruit(x-118,590,p,col)
   return
  self.label('딱 맞는 건 오렌지 주스!',800,116,72,A,u(121,-.16))
  self.under(800,165,411,A,u(121,.38))
  self.tap(800,395,.87,A,1-u(121,1.28,1.73)*.53)
  p=u(121,1.26,.23)*(1-u(121,2.83,.35))
  self.line([(800,416),(800,549)],'f7b432',10,p,.8)
  self.cup(800,567,1.04,A,.86*u(121,1.44,1.76),False)
  self.line([(800,451),(800,554-90*u(121,1.44,1.76))],'ffc43e',8,p,.55)
  self.counter(800,571,506)
  self.num('0.35 L',800,675,101,A,u(121,2.38))
  for j,(x,y) in enumerate([(620,352),(937,431),(958,281),(675,485),(987,649),(615,657)]):
   self.sparkle(x,y,19*(1+.22*sin(3*t+j))*self.v(121,.38+j*.34))
