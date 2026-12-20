from stage import *
class First(Stage):
 def fair(self):
  t=self.t;u=self.u
  for j in range(13):
   x=140+j*110; y=49+36*sin(j*pi/12)
   if j<12:self.line([(x,y),(x+110,49+36*sin((j+1)*pi/12))],DIM,2,.85,.76)
   self.push(x,y,1,6*sin(j+t*1.88))
   self.shape([(-27,0),(27,0),(0,55)],['dbac5a','7b99bb','e18a69','78a493'][j%4],INK,1.85)
   self.end()
  q=u(4,-.12,.49)
  if q<1:
   self.label('학교 축제  ·  주스 가게',800,198,68,C,1-q)
   self.under(800,248,410,A,min(1-q,u(0,.22,.8)))
  else:
   self.label('한 잔에 몇 L?',800,202,67,C,1-u(6,0,.4))
   self.label('정확히 입력할 수 있는 쪽은?',800,202,61,C,u(6,0,.4))
  for j,(x,col,lit,qty) in enumerate([(593,A,21,60),(1007,V,6,28)]):
   r=u(j+1,.05,.86);a=u(j+1,1.22,.51)
   self.tap(x,518,.93,col,.29+.71*r)
   self.cup(x,675,.88,col,0,False)
   self.label(f'{lit} L',x,284,59,col,r)
   self.label(f'{qty}잔',x,732,57,col,a)
   if 0<r<1:self.strokes(x+84,323,.66*sin(pi*r),37,col)
   if u(6,.5,.34)>0:self.label('?',x+(67 if j==0 else 79),593+sin(t*4)*4,78,col,u(6,.5,.34),8)
  self.counter(800,675,752)
  if q>0:
   self.machine(800,421,.65*q,'0. ___ L',G)
   self.label('자릿수 제한 없음',800,526,37,G,u(5,0))
   self.label('유한한 자리만',800,581,39,R,u(5,1.68))
   self.under(800,615,168,R,u(5,2.34))
  if at(3)<t<at(4):
   p=sat((t-at(3))/.94)
   self.push(800,480+p*p*99,.94)
   self.shape('M0 -27 C-1 -14 29 3 11 19 Q0 28 -11 19 C-29 3 -1 -14 0 -27Z','82bccc',C,2.7);self.end()
 def ratio(self):
  t=self.t;u=self.u
  self.title('한 잔의 양',1)
  self.label('전체 양 (L)',595,233,50,C,u(8,-.2))
  self.num('÷',800,231,65,INK,u(8,.42))
  self.label('잔 수',973,233,50,C,u(8,.7))
  for j,(n,b,col) in enumerate([(21,60,A),(6,28,V)]):
   y=380+210*j;p=u(9,-.08+1.64*j,.56)
   self.cup(430,y+59,.85,col)
   self.num(n,593+120*p,y-40*p,65,col)
   self.num('÷',801,y,62,INK,1-p)
   self.num(b,970-257*p,y+36*p,65,col)
   self.line([(666,y),(760,y)],col,3.5,p,.27)
   self.num('L',813,y,66,col,p)
   self.label(f'{b}잔',1045,y,49,col,p)
   self.line([(975,y+42),(1112,y+42)],col,2.7,.9,.8,p)
 def rational(self):
  u=self.u
  self.title('유리수')
  self.frac(589,304,'a','b',84,C,1,A)
  self.label('a, b는 정수',875,264,61,INK,u(10,.32))
  self.num('b ≠ 0',874,362,68,A,u(11))
  self.mark(873,362,113,56,u(11,.48,.69))
  if self.t<at(12,-.1):
   for j,(a,b,c) in enumerate([(21,60,A),(6,28,V)]):
    self.frac(654+j*288,592,a,b,65,c)
    self.arrow(760+j*60,437,654+j*288,493,DIM,u(10,1.1+j*.18))
   return
  self.num('−2',635,572,81,C,u(12,-.1))
  self.num('=',744,572,73,INK,u(13,.18))
  self.frac(858,572,'−2',1,72,C,u(13,1))
  self.label('도 유리수!',1050,570,47,G,u(13,1.9))
 def family(self):
  u=self.u;self.title('유리수')
  self.line('M800 174 L800 212 L551 212 L551 265',C,3,.91,.51,u(14,-.17,.39))
  self.label('정수',550,307,64,C)
  for j,(s,n) in enumerate([('양의 정수','1, 2, 3, …'),('0',''),('음의 정수','−1, −2, …')]):
   y=421+101*j;p=u(14,[-.12,.59,1.02][j])
   self.label(s,450,y,47,INK,p)
   self.num(n,668,y,48,C,p)
  p=u(15,-.2)
  self.line('M800 212 L1034 212 L1034 265',A,3,.94,.45,p)
  self.label('정수가 아닌 유리수',1034,307,49,A,p)
  self.num('0.2,  −3.7',1034,444,56,A,u(15,.45))
  self.frac(954,594,1,2,53,A,u(15,.88))
  self.num(',',1021,595,49,A,u(15,1.1))
  self.frac(1102,594,'−3',4,53,A,u(15,1.21))
 def decimals(self):
  u=self.u
  self.title('끝이 있을까?')
  for j,(b,text) in enumerate([(4,'0.25'),(3,'0.333333…')]):
   y=297+j*281;col=C if not j else A
   p=u(16,-.2+1.19*j)
   self.frac(402,y,1,b,68,col,p)
   first=17+j*3
   self.num('=',512,y,68,INK,u(first,.36))
   self.dots(610,y,text,69,[],col,u(first,.74,1.72),cent=False)
   if not j:self.dots(610+4*69*.56,y,'000',69,[],DIM,u(18,.3,1.1),cent=False)
   a=u(19+2*j,1.85)
   self.label(('유한소수','무한소수')[j],1131,y,51,col,a)
   self.under(1131,y+43,158,col,a)
   if not j:
    self.label('0이 아닌 숫자 2개',788,404,44,C,u(19,.14))
    self.under(707,y+43,75,C,u(19,.61))
   else:
    self.label('0이 아닌 숫자가 끝없이',790,680,44,A,u(21,.35))
    self.arrow(674,y+48,925,y+48,A,u(21,.68,1.03))
 def patterns(self):
  u=self.u;t=self.t
  self.title('무한소수')
  self.dots(800,266,'0.101001000100001…',64,[],C,1,cent=True,high=[2,4,7,11,16] if t>at(23) else [])
  for j,k in enumerate([3,5,8,12]):
   x=800+(k+j*.5-8.5)*.56*64
   self.under(x,311,27+36*j,C,u(23,.32+j*.44))
  self.label('순환하지 않는 무한소수',800,378,51,C,u(24,.46))
  self.dots(800,524,'0.16666666…',71,[],INK,1,cent=True)
  self.mark(681,524,24,48,u(25,1.25),G)
  for j in range(7):
   x=800+(j-2)*.56*71;p=u(26,j*.196,.31)
   self.num('6',x,524,71,A,p)
   self.under(x,569,27,A,p)
  self.label('순환소수',635,673,58,A,u(28,-.08))
  p=u(28,1.49)
  self.label('순환마디',902,673,54,INK,p)
  self.num('6',1052,671,68,A,p)
  self.line('M726 601 Q811 633 1045 606 L1049 623',A,2.5,1,.5,p)
 def notation(self):
  t=self.t;u=self.u
  if t<at(34,-.13):
   self.title('순환마디에 점을 찍는 법')
   for j,(n,k) in enumerate([('333333',1),('212121',2),('246246',3)]):
    y=266+j*177;ti=[29,31,32][j];p=u(ti,-.13,.57)
    s='0.'+n+'…';x=572;sz=65
    self.dots(x,y,s,sz,[],C,p)
    a=u(ti,.66 if j else 1.14,.72)
    X=x-2*.56*sz
    self.under(X+(k-1)*sz*.28,y+44,sz*.56*k-6,A,a)
    for h in range(k):self.num(n[h],X+sz*.56*h,y,sz,A,a)
    h=[30,31,33][j];d=[.52,1.42,.41][j];q=u(h,d,.5)
    self.num('=',835,y,62,INK,q)
    self.dots(1045,y,'0.'+n[:k],78,[2] if k==1 else [2,k+1],C,q,u(h,d+.56,.78),True,list(range(2,2+k)))
    if j==2:self.label('?',1045,y,77,A,u(32,1.1)*(1-q))
   self.label('첫 묶음의 양 끝에만!',799,733,46,A,u(33,1))
   return
  self.title('순환마디를 찾아볼까?')
  self.dots(800,299,'5.235235235…',92,[],C)
  self.mark(800-5.5*.56*92,298,39,64,u(35,.3),G)
  self.label('정수 부분',474,440,44,G,u(35,.53))
  self.line('M505 404 L518 373',G,3,1,.6,u(35,.79))
  for j in range(3):
   x=800+(-2.5+3*j)*.56*92;p=u(36,.10+.39*j)
   self.under(x,364,142,A,p)
   if j==0:
    for k,n in enumerate('235'):self.num(n,x+(-1+k)*.56*92,299,92,A,p)
  self.label('순환마디   235',864,441,52,A,u(36,.94))
  self.dots(800,604,'5.235',104,[2,4],C,u(37,-.11),u(37,.93,1.43),True,[2,3,4])
 def move(self):
  t=self.t;u=self.u
  self.title('나누지 않고도 알 수 있을까?')
  for j,(a,b) in enumerate([(21,60),(6,28)]):
   x=589+j*422;col=(A,V)[j]
   self.frac(x,389,a,b,93,col)
   self.mark(x,441,78,55,u(39,j*.41),col)
  self.label('분모',800,635,76,C,u(39))
  for d in (-1,1):self.arrow(800+62*d,591,800+190*d,517,C,u(39,.55))
