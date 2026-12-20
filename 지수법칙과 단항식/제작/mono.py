from laws import *
class Mono(Laws):
 def area(self):
  u=self.u
  self.note('단항식의 곱셈',52);self.cond('a > 0, b > 0')
  self.label('한 개의 항으로 된 식',800,213,54,G,1-u(53))
  self.line([(514,265),(1086,265),(1086,547),(514,547),(514,265)],INK,4,1,.53,u(53,0,1.37))
  self.eq('3a',800,207,60,C,u(53,.48));self.eq('2b',439,404,60,G,u(53,1.55))
  for j in (1,2):self.line([(514+572*j/3,265),(514+572*j/3,547)],C,3,1,.38,u(54,.45*j))
  self.line([(514,406),(1086,406)],G,3,1,.38,u(54,1.96))
  for j in range(6):
   x=514+572/3*(.5+j%3);y=335.5+141*(j//3)
   p=u(55,.22*j,.38)
   self.shape([(x-91,y-65),(x+91,y-65),(x+91,y+65),(x-91,y+65)],'e1b55b',None,a=p*.19)
   for k in range(23):
    v=-150+k*13.5
    self.line([(x+max(-86,v-62),y+min(62,v+86)),(x+min(86,v+62),y+max(-62,v-86))],A,1.5,p*.24,.79)
   self.eq('a&b',x,y,56,C,p)
  self.seq([('3a×&2b',53,2.46),('=(3×2)×a&b',56,.18),('=&6#a&b',56,2.63)],662,62)
 def groups(self,steps,expressions,results,yy=355):
  for j,(i,s,r,col,name) in enumerate(zip(steps,expressions,results,[R,A,C],['부호','숫자','문자'])):
   x=[480,781,1110][j];p=self.u(i)
   self.label(name,x,yy-18,53,col,p)
   self.under(x,yy+22,97,col,self.u(i,.22))
   self.eq(s,x,yy+101,58,col,self.u(i,.41),limit=292)
   self.eq(r,x,yy+212,73,col,self.u(i,max(.75,(ends[i]-starts[i])*.55)),limit=281)
 def mul(self):
  u=self.u
  self.note('부호부터 따로 보자',57)
  self.eq('!-@4#a^2% × @3#ab',800,228,93,C,u(57))
  self.groups([58,59,60],['(-)×(+)','4×3','a^2×a×b'],['-','12','a^3b'])
  self.eq('!-@12#a^3b',800,690,91,C,u(61))
  self.under(800,748,234,A,u(61,1.25))
 def recip(self):
  u=self.u
  self.note('단항식의 나눗셈',62);self.cond('a≠0')
  self.eq('6a^2b÷(@3a#)',800,219,78,C,u(62))
  self.label('분수로',437,401,55,G,u(62,.85))
  self.seq([('/{6a^2b}{@3a}',62,1.49),('=2×/{a×a×b}{a}',63,.31),('=2ab',64)],404,67,894,721)
  self.label('역수로',437,625,55,G,u(65))
  self.seq([('6a^2b',65,.57),('×@/1{3a}',65,1.45),('=2ab',66,1.8)],631,73,894,721)
 def fraction(self):
  u=self.u
  self.note('나누는 식이 분수라면?',67);self.cond('a≠0')
  self.eq('12ab÷[!-/ {@3a}{@2}#]'.replace('/ ','/'),800,245,78,C,u(67))
  self.eq('12ab×[!-/{@2}{@3a}#]',800,452,78,C,u(68))
  self.label('역수',1146,445,48,A,u(68,.62))
  self.arrow(1095,447,1032,447,A,u(68,1))
  self.seq([('!-@12×/23',69),('×#/{ab}{a}',70),('=!-@8#b',70,1.38)],659,71)
 def order(self):
  u=self.u
  self.note('거듭제곱부터!',72)
  self.label('무엇부터 계산할까?',800,95,64,C,1-u(72))
  self.cond('a≠0, b≠0')
  self.eq('(-3a)^{!3}# × 2b ÷ (3ab)',800,243,82,C,u(71))
  self.under(561,306,247,R,u(72,.57))
  self.seq([('(!-@3#)^{!3}# × a^{!3}',73),('=!-@27#a^3',74,.46)],392,76)
  self.eq('(-3)×(-3)×(-3)=!-27',800,520,54,C,u(74)*(1-u(75)))
  self.eq('(-3)^2=&+9',800,520,59,C,u(75)*(1-u(76)))
  self.label('홀수 번',410,520,44,R,u(74)*(1-u(75)))
  self.label('짝수 번',543,520,46,G,u(75)*(1-u(76)))
  self.eq('(!-@27#a^3) × @2#b × /1{@3#ab}',800,652,76,C,u(76,.4))
  self.label('나누는 식의 역수',1119,520,46,G,u(76,.9))
  self.arrow(1109,551,1096,587,G,u(76,1.48))
 def mix(self):
  u=self.u
  self.eq('(!-@27#a^3) × @2#b × /1{@3#ab}',800,159,81)
  for j,(s,cc) in enumerate(zip(['부호','숫자','문자'],[R,A,C])):
   x=[480,781,1110][j];p=u(77,.37+j*.8)
   self.label(s,x,306,55,cc,p)
   if j:self.arrow(x-208,310,x-100,310,DIM,p)
   self.under(x,347,96,cc,u(78+j))
  for x,expr,res,i,col in [(480,'(-)×(+)×(+)','-',78,R),(781,'27×2×/13','18',79,A),(1110,'/{a^3b}{ab}','a^2',80,C)]:
   self.eq(expr,x,431,57,col,u(i,.35),limit=282)
   self.eq(res,x,553,73,col,u(i,(ends[i]-starts[i])*.57))
  self.eq('!-@18#a^2',800,680,102,C,u(81))
  self.under(800,742,250,A,u(81,.82))
 def trap(self):
  u=self.u;self.note('어디까지 뒤집을까?',82);self.cond('a≠0, b≠0')
  self.eq('9a÷(@6ab#)×2b^2',800,228,76,C,u(82))
  self.label('왼쪽부터',459,325,43,G,u(84))
  self.arrow(575,326,1054,326,G,u(84,.21,1.15))
  self.eq('9a×@/1{6ab}#×2b^2',800,445,74,C,u(83,.29))
  self.seq([('&+@(9×/16×2)',85,.21),('# × /{ab^2}{ab}',86,.09),('= @3#b',86,2.41)],659,66)
