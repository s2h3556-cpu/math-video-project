from baker import *
class Movie(Bakery):
 def intro(self):
  u=self.u
  if self.t<at(1,-.1):return
  self.note('다항식 계산, 뭐부터 할까?',1,y=74)
  self.eq('(2x)^2!-2(x+1)',800,200,81,C,u(1,0,.67),write=True)
  self.eq('x=3',1190,200,53,G,u(1,.84))
  z=u(1,.32,1.16)
  targets=[(940,466),(1130,466)]
  for j,(a,b) in enumerate(targets):
   self.packet(a,b,u(2,.24+j*.62))
   self.eq('3+1',a,470,43,A,u(2,.39+j*.62)*(1-u(5,.0)))
  self.collect(568,458,54,targets,z,u(5,.21,2.15))
  self.eq('6',568,268,42,C,u(1,.83))
  self.eq('6',357,457,42,C,u(1,1.15))
  self.label('두 봉지',1036,298,49,A,u(2,1.4))
  self.eq('6^2!-2(3+1)',800,710,69,C,u(2,1.14)*(1-u(4)))
  self.eq('6^2=#36',800,710,68,C,u(4)*(1-u(5)))
  self.seq([('36!-2×4',5),('%=36!-8',5,2.2),('%=&28',6,1.39)],710,68,800,1020)
  self.under(1036,555,300,R,u(5,2.17))
  self.label('8개',1036,595,54,A,u(5,2.2))
  if u(6,1.58):self.sparkle(1284,677,20*u(6,1.59))
 def letter(self):
  u=self.u
  self.note('한 봉지에 몇 개씩 담을까?',7)
  m=u(8,.55,.67);shift=u(12,0,.8)
  x=800+246*shift
  self.label('기본',x-55,234,51,C,u(7,.5))
  self.label('덤',x+170,234,51,A,u(7,.7))
  for k in range(4):self.cookie(x-161+70*k+35*(1-m),321,31*u(7,.26+k*.12)*(m if k==3 else 1),False,k*20)
  self.eq('+',x+109,316,56,INK,u(7,1))
  self.cookie(x+170,321,32*u(7,1.2),True)
  self.under(x-55,371,201+m*61,C,u(9))
  self.eq('x',x-55,429,67,C,u(9,1))
  self.eq('+@1',x+119,429,62,A,u(11))
  self.label('x는 1 이상의 자연수',x,530,42,G,u(10))
  self.pan(538,388,8,8,36,shift)
  self.grid(538,388,8,8,36,u(12,.33,1.64))
  self.eq('2x',538,193,49,C,u(13))
  self.eq('2x',336,383,49,C,u(13,1.07))
  self.seq([('(2x)^2',14),('!-2(x+1)',15)],670,86)
 def power(self):
  u=self.u
  self.note('어디까지 제곱할까?',16)
  self.eq('(2x)^2',800,229,80,C)
  self.eq('2x^2 ?',1110,229,56,R,u(17)*(1-u(20)))
  self.under(783,286,151,A,u(16,1.6))
  cut=u(18,.45,.9)
  for k in range(4):
   x=558+(2*(k%2)-1)*(81+11*cut);y=475+(2*(k//2)-1)*(81+11*cut)
   self.box(x,y,162,162,'ffe3a0',C,5,1,2.7)
   self.grid(x,y,3,3,49,1-u(19,.31*k))
   self.eq('x^2',x,y,64,C,u(19,.31*k))
  self.eq('x',466,255,51,C,u(18,.5));self.eq('x',335,382,51,C,u(18,1))
  self.label('같은 크기의 정사각형',1030,350,45,G,u(18))
  self.write(20,'2^2×x^2',455,76,0,1030)
  self.write(21,'= &4x^2',574,83,.24,1030)
  self.under(1065,633,199,A,u(21,.9))
  self.label('두 칸만 세면 절반!',800,720,46,R,u(21,1.67))
 def order(self):
  u=self.u;self.note('괄호 전체가 밑이라면?',22)
  self.eq('(3+1)^2',540,251,74,C,u(23))
  self.under(524,302,193,A,u(23,.6))
  self.eq('=4^2=&16',540,675,76,C,u(25,.6))
  self.pan(540,462,4,4,65,u(24))
  self.grid(540,462,4,4,65,u(24,.5,1.27))
  self.eq('3+1^2',1060,251,74,C,u(26))
  self.under(1095,302,39,A,u(26,.7))
  self.grid(1060,455,4,1,70,u(26,.36,.9),1)
  self.eq('=3+1=&4',1060,675,76,C,u(26,1.9))
  self.line([(800,218),(800,707)],DIM,2,.58,.6,u(26))
  self.label('괄호 안부터',1060,545,42,G,0)
 def sign(self):
  u=self.u
  self.note('두 봉지를 통째로 빼면?',28)
  for j in range(2):
   p=u(28,.1+j*.95)
   x=585+j*430
   self.packet(x,328,p,1.13)
   for k in range(4):
    self.cookie(x+(k%2-.5)*54,328+(k//2-.5)*48,21*p,k==3)
   self.eq('x+@1',x,459,63,C,p)
  self.eq('+',800,327,68,INK,u(29))
  self.write(29,'(x+@1#)+(x+@1#)=2x+@2',566,65,.18)
  self.seq([('4x^2!-(2x+2)',30),('%=#4x^2!-2x',31),('!-2',31,1.48)],701,72)
  self.under(1155,753,90,R,u(32))
  self.label('덤도 빠져요!',1219,311,45,R,u(31))
  self.arrow(1147,356,1079,356,R,u(31,.27))


 def like(self):
  u=self.u
  self.note('덧셈과 뺄셈, 부호가 달라요',35)
  self.write(35,'(3x+@4y#)+(5x@-2y#)',217,65)
  self.seq([('3x+5x@+4y-2y',36),('%=#8x@+2y',37)],317,65)
  self.line([(384,390),(1216,390)],DIM,2,.7,.7,u(38))
  self.write(38,'(3x+@4y#) !- #(5x@-2y#)',469,65)
  self.seq([('3x',39),('!-#5x',39,.58),('@+4y',39,1.62),('!+@2y',39,2.37),('%=#-2x@+6y',40)],567,65)
  self.label('동류항은 문자와 각 문자의 차수가 같아요',800,708,49,G,u(41))
 def quad(self):
  u=self.u
  self.note('문자가 같으면 동류항일까?',42)
  self.write(42,'4x^2@-2x!-2',222,80)
  shift=u(46)
  self.box(542,413,167,167,'dfe8eb',C,8,u(43))
  self.grid(542,413,3,3,50,u(43,.2))
  self.box(1034,415,168,57,'ffe7c6',A,8,u(43,1.35))
  self.grid(1034,415,3,1,50,u(43,1.56))
  self.eq('x^2',540,563,58,C,u(43));self.eq('x',1034,563,58,A,u(43,1.46))
  self.label('차수가 달라요',800,405,47,R,u(44))
  self.label('최고차항의 차수가 2인 다항식',800,671,51,INK,u(45)*(1-shift))
  self.label('이차식',800,735,50,G,u(45,.77)*(1-shift))
  self.seq([('4x^2@-2x!-2%+(@x!+1%)',46),('%=#4x^2@-x!-1',47,.59)],687,68)
  self.under(1114,735,299,G,u(48))
 def nest(self):
  u=self.u
  self.note('소괄호, 중괄호, 대괄호 순서로',49)
  self.write(49,'5x-[y-2{4x!-(3x-y)#}]',215,63)
  self.write(51,'=5x-[y-2{4x!-3x+y#}]',316,60)
  self.write(52,'=5x-[y@-2{x+y}#]',412,61,1)
  self.write(53,'=5x-[y@-2x-2y#]',506,61,.41)
  self.write(54,'=5x!-(-2x-y)',601,61,.54)
  self.seq([('=5x!+2x+y',55),('%=&7x+y',55,2.36)],706,68)
  for k in range(6):
   p=u([49,51,52,53,54,55][k],.32)
   if k<5:p*=1-u([51,52,53,54,55][k])
   self.arrow(349,[215,316,412,506,601,706][k],400,[215,316,412,506,601,706][k],A,p)
 def fracsum(self):
  u=self.u
  self.note('분수는 조각 크기부터 맞춰요',56)
  self.write(56,'/{a+b}{2}+/{a-b}{3}',262,72)
  for j in range(2):
   X=420+760*j
   for k in range(6):
    x=X+(k-2.5)*40
    self.box(x,260,40,71,('a4bdd2' if not j else 'f1c090') if k<3-j else 'fff4dc',None,0,u(57,.25+j*.47))
    if k:self.line([(x-20,225),(x-20,295)],INK,2.5,u(57,.34+j*.47) if k%(3-j)==0 else u(58,.3),.2)
   self.box(X,260,240,71,None,INK,0,u(57,.25+j*.47))

   self.label('6칸 중 3칸' if not j else '6칸 중 2칸',X,343,41,G,u(58,.73))
  self.write(59,'=/{@3#(a+b)+@2#(a-b)}{6}',413,68)
  self.write(60,'=/{3a@+3b#+2a@-2b}{6}',561,66)
  self.write(61,'=/{5a@+b}{6}',705,65)
  self.under(840,764,65,G,u(62))
 def undo(self):
  u=self.u
  self.note('더한 걸 빼면 바로 정답일까?',63)
  self.label('두 봉지를 잘못 더한 장부',800,211,46,R,u(63,.53))
  self.eq('36!+8%=44',800,299,72,C,u(64))
  for j,(s,cap,col) in enumerate([('44','잘못 쓴 수',R),('36','팔기 전',C),('28','팔고 난 뒤',G)]):
   x=458+342*j;i=[64,66,67][j]
   if j:
    v=u(i-1 if j==1 else i,.43,.8)
    self.arrow(x-247,471,x-95,471,INK,v)
    self.eq('-8',x-171,422,53,A,v)
   self.chip(x,471,s,col,1.42,u(i,.27))
   self.label(cap,x,589,46,col,u(i,.33))
  self.write(68,'(A+B)!-B-B%=#A-B',707,73)
  self.eq('A=36',427,294,46,C,u(68));self.eq('B=8',1175,294,46,A,u(68))
 def mult(self):
  u=self.u
  self.note('한 줄에 놓인 쿠키를 두 부분으로',69)
  self.label('기본',710,200,44,C,u(71))
  self.label('추가',1098,200,44,A,u(71,1.7))
  gap=42*u(72,.34,.9)
  for j in range(2):
   x=(1098+gap) if j else (710-gap)
   n=2 if j else 9
   self.box(x,402,n*70,330,'ffe5be' if j else 'e2eaed',A if j else C,6,u(69),3)
   for a in range(6):
    for b in range(n):
     self.cookie(x+(b-(n-1)/2)*70,402+(a-2.5)*53,22*sat(u(69,.26,1.34)*7-a-b/n),j==1,b*7)
   self.eq('2' if j else '3x',x,616,59,A if j else C,u(71,.32+j*1.18))
  self.eq('2x',322-gap,405,51,C,u(70))
  self.seq([('2x(3x@+2#)',71,1),('%=#2x×3x%+#2x×@2',73,.53),('%=#6x^2@+4x',74,.5)],710,57,800,1050)
 def divide(self):
  u=self.u;self.note('전체를 줄 수로 나누면?',76)
  self.eq('x≠0',1270,97,50,R,u(78))
  self.grid(800,207,11,1,57,u(76,.54,.83),2)
  self.write(76,'(6x^2@+4x#)÷2x',302,72,1.23)
  self.seq([('=(6x^2@+4x#)×&/1{2x}',79),('%=#6x^2×&/1{2x}@+4x×&/1{2x}',80)],430,57,800,1020)
  self.write(81,'=/{6x^2@+4x}{2x}=/{6x^2}{2x}@+/{4x}{2x}',588,66)
  self.write(82,'=3x@+2',721,78,.49)
  self.under(829,765,215,G,u(82,1.64))
 def mixed(self):
  u=self.u
  self.note('한 식 안에서 계산 순서 찾기',83)
  self.eq('x≠0',1392,92,46,R,u(83))
  self.seq([('(2x)^2',83),('!-2(x+1)',83,1.6),('&+(6x^2+4x)÷2x',83,2.87)],214,62,800,1040)
  for j,(i,name,row) in enumerate([(85,'거듭제곱','4x^2!-2(x+1)&+(6x^2+4x)÷2x'),(86,'괄호 풀기','4x^2!-2x-2&+(6x^2+4x)÷2x'),(87,'곱셈·나눗셈','4x^2!-2x-2&+3x+2'),(89,'덧셈·뺄셈','4x^2!-2x&+3x!-2&+2')]):
   y=330+j*101
   self.label(name,419,y,46,A,u(i))
   self.eq('='+row,573,y,57,C,u(i,.6,.76),738,-1,True)
  self.label('왼쪽부터',1211,531,43,R,u(88)*(1-u(89)))
  self.seq([('!-2&+2%=0',90),('    !-2x&+3x%=#x',91)],733,52,642,671)
  self.eq('4x^2&+x',1142,731,70,C,u(92));self.under(1142,774,212,G,u(92,.72))
 def sub(self):
  u=self.u;self.note('문자 자리에 식을 넣을 때',93)
  self.packet(502,320,u(93),1.21)
  for j in range(4):self.cookie(502+((j%2)-.5)*55,320+(j//2-.5)*47,22*u(93,.2+j*.15),j==3)
  self.eq('y',500,465,69,A,u(93,1.38))
  self.eq('4x^2-2@y',990,291,82,C,u(94))
  self.seq([('@y',94),('%=@x+1',95,.34)],457,66,992)
  self.arrow(988,505,988,568,G,u(96))
  self.seq([('4x^2-2@(x+1)',96,.5),('%=#4x^2!-2x-2',97,.42)],655,75)
  self.under(654,721,178,A,u(96,1.3))
 def check(self):
  u=self.u;self.note('한 줄 더 가져오면 몇 개일까?',98)
  self.eq('x=3',1290,97,51,G,u(98))
  for j,cx in enumerate((885,1072)):self.packet(cx,337,u(98,.37+j*.28))
  self.collect(531,378,51,[(885,337),(1072,337)],u(98,.18,.8),u(99,.58,1.88))
  self.grid(981,488,11,1,47,u(100,.28,1.32),2)
  self.under(981,533,501,G,u(100,1.23))
  self.seq([('36!-8',99,.5),('&+11',100,.5),('%=#28&+11%=&39',100,2.26)],614,66)
  self.seq([('4x^2&+x',101),('%=#4×3^2&+3',101,1),('%=#36&+3',101,2.6),('%=&39',102)],730,60)
 def wrap(self):
  u=self.u;self.note('다항식 계산 순서',103)
  for k,(name,sub,col,i,d) in enumerate([('거듭제곱','밑 확인',C,104,0),('괄호','안쪽부터',A,104,1.63),('곱셈·나눗셈','왼쪽부터',G,105,0),('덧셈·뺄셈','동류항끼리',V,105,1.87)]):
   x=390+270*k
   self.label(name,x,248,55,col,u(i,d))
   self.label(sub,x,326,42,INK,u(i,d+.42))
   if k:self.arrow(x-161,248,x-118,248,DIM,u(i,d))
  self.eq('-(a-b)=!-a+b',569,447,59,C,u(106))
  self.eq('2x≠0',1090,447,59,R,u(106,2.22))
  self.label('두 봉지를 팔면',561,549,46,A,u(107))
  self.label('한 줄을 더하면',1061,549,46,G,u(107,1.47))
  self.eq('36-8=@28',561,636,67,C,u(107,.7))
  self.eq('28+11=&39',1061,636,67,C,u(107,2.1))
  self.label('쿠키 상자의 높이는 어떻게 구할까?',800,742,52,G,u(108,.62))
