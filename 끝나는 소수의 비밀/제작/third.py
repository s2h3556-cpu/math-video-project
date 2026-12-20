from second import *
class Third(Second):
 def back(self):
  u=self.u
  self.title('반대로도 될까?')
  self.label('분수',527,323,66,C)
  self.label('순환소수',1061,323,66,A)
  self.arrow(661,310,907,310,C,1)
  self.arrow(907,359,661,359,A,u(60,.71,.78))
  self.num('?',530,548,101,C,u(60,.96))
  self.dots(1037,555,'0.444…',76,[],C,high=[2,3,4])
  self.arrow(884,555,678,555,A,u(61,.43,.72))
  self.under(1059,608,124,A,u(61,1.31))
  self.label('반복되는 부분은 어떻게 없앨까?',800,719,48,A,u(61,1.73))
 def minus(self):
  u=self.u;t=self.t
  j=int(t>=at(68,-.13))+int(t>=at(72,-.13))
  i=[62,68,72][j];q=[63,69,75][j];r=[65,70,76][j];ans=[67,71,78][j]
  block=['4','43','2'][j];text=['0.4444…','0.4343…','0.5222…'][j]
  self.label('x =',484,111,73,C)
  self.dots(733,111,text,73,[],C,high=[3,4,5] if j==2 else [2,3,4,5])
  self.num('=',933,111,58,INK)
  self.dots(1072,111,['0.4','0.43','0.52'][j],73,[[2],[2,3],[3]][j],C,high=[[2],[2,3],[3]][j])
  if j==2:
   self.under(692,165,36,G,u(73,.12))
   self.label('× 10',1135,387,46,G,u(74))
  tail=['4444…','4343…','2222…'][j]
  top=['10','100','100'][j];bot=['','','10'][j];rn=['4','43','52'][j];rb=['0','0','5'][j]
  x0=797;fs=62
  pp=u(q,.65,.68);pre=u(74,.9,.65) if j==2 else u(i,.34,.6)
  cut=u(65,1.62,1.06) if j==0 else u(r,.39,.96)
  for z,(y,mult,n,p) in enumerate([(281,top,rn,pp),(388,bot,rb,pre)]):
   if p<=0:continue
   self.num(mult+'x',537,y,fs,C,p)
   self.num('=',660,y,fs,INK,p)
   self.num(n,x0-16-ft(M,fs).measureText(n)*.5,y,fs,C,p)
   for h,a in enumerate('.'+tail):
    self.num(a,x0+fs*.56*h,y,fs,A,p*(1-.79*cut))
  self.label('× '+top,1141,281,48,G,u(q,.28))
  if j==1 and t<at(69,.28):self.label('몇 배?',1111,281,59,G,u(68,1.03))
  self.line([(421,453),(1019,453)],INK,3.5,.94,.4,u(r,.12))
  self.num('−',394,388,68,INK,u(r,.08))
  self.line('M776 232 L1006 232 L1006 435 L776 435 L776 232',A,2.8,.88*(1-cut),.5,u([64,69,75][j],[.08,1.02,1.34][j],.66))
  for h,y in enumerate([281,388]):self.line([(786,y+20),(1000,y-20)],R,3.6,.9,.66,cut)
  a=u([66,70,77][j],[0,1.52,.05][j])
  b=u([66,70,77][j],[1.12,2.18,.77][j])
  num=['4','43','47'][j];den=['9','99','90'][j]
  self.num(den+'x',537,520,fs,C,a)
  self.num('=',660,520,fs,INK,a)
  self.num(num,748 if j<2 else 944,520,fs,C,b if j<2 else u(77,1.65))
  if j==2:self.num('52 − 5 =',788,520,fs,INK,b)
  f=u(ans,.22)
  self.num('x =',734,671,67,C,f,IT)
  self.frac(871,670,num,den,61,C,f)
  self.mark(805,669,169,83,u(ans,1,.59),G)
 def rule(self):
  u=self.u;t=self.t
  self.title('9와 0은 어디서 올까?')
  self.dots(498,346,'0.52',93,[3],C,high=[3])
  complete=(1-u(80,2.72,.33)) + u(82,.96)*(1-u(83,1)) + u(85,.68)
  self.num('=',678,345,63,INK,min(1,complete))
  self.line([(751,345),(1138,345)],C,3)
  self.num('52 − 5',936,281,70,C,1-u(83,1.32))
  if t<at(81,-.13):
   self.num('90',941,411,72,A)
   self.num('100 − 10 = 90',800,594,79,C,u(80,.21))
   self.under(1001,652,91,A,u(80,1.59))
   return
  self.num('9',918,410,76,A,u(81,.21))
  self.dash(942,380,37,56,1-u(82,.63)) if t<at(82,1.1) else None
  self.num('0',961,410,76,G,u(82,.63))
  self.under(576,409,47,A,u(81,.19))
  self.under(524,409,42,G,u(82,.26))
  if t<at(83,1.38):
   self.label('순환마디 한 자리 → 9 한 개',800,550,55,A,u(81,.06))
   self.label('소수점 아래에서 반복 전 한 자리 → 0 한 개',800,664,49,G,u(82,.63))
  else:
   self.num('52',843,282,70,C,u(84,.2))
   self.num('− 5',973,282,70,G,u(85,.35))
   self.label('첫 순환마디까지 읽으면 52',798,550,53,C,u(84,.14))
   self.label('반복이 시작되기 전까지만 읽으면 5',805,662,50,G,u(85,.17))
   self.under(498,438,188,C,u(84,.55))
   self.under(471,462,140,G,u(85,.56))
 def direct(self):
  t=self.t;u=self.u
  self.title('공식으로 빠르게')
  self.dots(546,260,'0.23',67,[2,3],C,high=[2,3])
  self.num('=',707,261,58,INK,u(86,.81))
  self.frac(844,260,'23 − 0',99,52,C,u(86,1.07),A)
  self.num('=',978,260,56,INK,u(86,1.88))
  self.frac(1081,260,'23',99,52,C,u(86,2.14),A)
  p=u(87,-.17,.45)
  self.dots(540,491,'1.235',76,[3,4],C,p,1,True,[3,4])
  self.num('=',701,492,56,INK,u(90,1.49))
  self.line([(749,490),(1030,490)],C,3,u(88))
  self.num('99',870,540,61,A,u(88,.59))
  self.num('0',921,540,61,G,u(89,.9))
  self.under(604,548,75,A,u(88))
  self.under(540,548,32,G,u(89,.26))
  self.num('1235',819,433,56,C,u(90,.04))
  self.num('− 12',960,433,56,G,u(90,1.2))
  self.num('=',1080,490,56,INK,u(91,.18))
  self.frac(1193,490,1223,990,54,C,u(91,.61))
  if t<at(90,-.05):
   self.label('순환마디 두 자리',799,663,53,A,u(88))
   self.label('반복 전 한 자리',795,724,47,G,u(89))
  else:
   self.label('정수 부분까지 포함해서 1235 − 12',779,676,53,G,u(90,.48))
   self.mark(1193,487,87,82,u(91,2.13),G)
 def plus(self):
  t=self.t;u=self.u
  self.title('순환소수의 덧셈')
  for j,ch in enumerate(['2','3']):
   x=517+340*j
   self.dots(x,270,'0.'+ch,86,[2],C,1,1,True,[2])
   p=u(94,.28+j*1.47)
   self.arrow(x,347,x,418,DIM,p)
   self.frac(x,526,ch,9,71,C,p,A)
  self.num('+',687,271,75,INK)
  self.num('+',687,527,75,INK,u(94,1.42))
  self.num('=',999,527,65,INK,u(95,.3))
  self.frac(1121,527,5,9,71,C,u(95,.84),A)
  self.mark(1121,527,71,92,u(95,1.66))
  self.dots(1122,270,'0.5',86,[2],C,u(95,2.17),1,True,[2])
  self.num('=',999,271,65,INK,u(95,2.03))
  self.label('분수로 바꾼 뒤에 계산',800,704,55,G,u(94,.18))
 def relate(self):
  u=self.u
  self.title('소수와 유리수')
  self.label('소수',382,406,55,INK)
  self.line('M452 410 L486 410 L486 261 L540 261 M486 410 L486 531 L537 531',DIM,2.9,.93,.53)
  self.label('유한소수',657,260,56,G)
  self.label('무한소수',655,527,56,C,u(96,.7))
  self.line('M766 535 L799 535 L799 409 L841 409 M799 535 L799 657 L845 657',DIM,2.9,u(96,1.19),.53)
  self.label('순환소수',955,410,54,G,u(96,1.28))
  self.label('순환하지 않는',976,635,46,V,u(98))
  self.label('무한소수',976,689,46,V,u(98))
  self.line('M769 260 L1110 260 L1110 417 L1071 417 M1110 333 L1146 333',G,3,u(97,.43),.5)
  self.label('유리수',1232,331,52,G,u(97,1.42))
  self.label('유리수가',1209,634,45,V,u(98,1.11))
  self.label('아니다',1209,690,45,V,u(98,1.47))
  self.arrow(1102,663,1133,663,V,u(98,1))
  self.num('0.25',642,340,47,G,u(97,.21))
  self.dots(954,489,'0.3',53,[2],G,u(97,.75))
  self.num('0.1010010001…',574,678,49,V,u(99,.33))
