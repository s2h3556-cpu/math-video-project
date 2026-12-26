from art3 import *
titles=[(0,'서로 맞닿은 세 원'),(1,'작은 원의 반지름은?'),(5,'바닥의 두 점에 주목하세요'),(9,'두 점 사이가 45 cm일까?'),(13,'기울어진 선을 빗변으로'),(16,'두 중심의 높이 차이는?'),(18,'가로 길이 구하기'),(21,'큰 수를 제곱하지 않는 방법'),(25,'첫 번째 단서'),(26,'두 구간을 어떻게 나눌까?'),(29,'72와 18은 어디서 나왔을까?'),(31,'다른 두 원에서도 될까?'),(34,'두 반지름에서 두 지름으로'),(36,'바닥에 닿는 두 점 사이의 거리'),(37,'작은 원의 지름을 d로 놓으면'),(40,'두 길이는 몇 배 차이일까?'),(42,'제곱이 4배라면?'),(45,'36 cm를 2 : 1로 나누기'),(47,'오른쪽 한 칸만 보면'),(49,'처음에 물어본 것은?'),(51,'왼쪽 길이로 검산하기'),(53,'세 원을 두 개씩 보기')]
class Film(Sheet):
 def scene(self,i,u,t,center=621,base=625,k=6.8):
  onlytwo=i==60
  if onlytwo:i=6
  self.push(center,base,k)
  A=xy(0,-36);H=xy(36,-9);P=xy(24,-4)
  O=xy(0,0);Z=xy(36,0);G=xy(24,0);L=xy(0,-9)
  def line(a,b,c=N,w=.64,f=1):self.line([a,b],c,w,1,.09,f)
  def dot(p,c=N,r=.88):self.oval(*p,r,r,c)
  def txt(s,x,y,size=5,c=N,font=bold):
   self.push(x,y,.1);self.text(s,0,0,10*size,c,230,font);self.end()
  def memo(s,x,y,c=N,width=5):
   self.oval(x,y,width,3.05,WHITE);txt(s,x,y,4.5,c)
  def band(x1,x2,y,s,c):
   line((x1,y),(x2,y),c,.48)
   for x in (x1,x2):line((x,y-1),(x,y+1),c,.5)
   txt(s,(x1+x2)/2,y+3.8,4.7,c)
  line((-40,0),(50,0),INK,.75)
  small=i in (3,4,5,6,7,8) or 26<=i<=28 or i>=37
  if onlytwo:small=False
  general=32<=i<=36
  tri=14<=i<=25 or general
  for j,(p,r,c,fill) in enumerate([(A,36,N,'d6e5eb'),(H,9,T,'cbe3d4'),(P,4,C,'ffc064')]):
   if j==2 and not small:continue
   scale=ramp(u,.08,.67) if j==2 and i in (3,26) else ramp(u,.02+j*.28,.58+j*.28) if i==1 else 1
   if scale<=0:continue
   self.oval(p[0],-r*scale,r*scale,r*scale,fill,c,.59)
  if i==1:self.end();return
  if small and i<37 or i==49:txt('?',24,-4,5.6,C)
  if i==4:
   for j,v in enumerate([A+(H-A)*.8,A+(P-A)*.9,H+(P-H)*9/13,O,G,Z]):
    if u>j*.12:self.oval(*v,1.5,1.5,WHITE,C,.6)
  if i<=28 or tri or i>=49:
   for j,(p,z,label,c) in enumerate([(A,O,'a' if general else '36',N),(H,Z,'b' if general else '9',T)]):
    line(p,z,c,.63,ramp(u,j*.4,j*.4+.48) if i==2 else 1);dot(p,c)
    if i!=2 or u>j*.36:txt(label,p[0]+(4.3 if j else -11 if i>=17 else -6),-4.9 if j else -19,4.6 if j else 5.6,c)
  if tri:
   self.shape([A,L,H],'f5c365',None,a=.68*(ramp(u,.25,.85) if i==14 else 1))
   if i>=14:line(L,H,T,.63,ramp(u,.25,.85) if i==14 else 1);self.line([(0,-12),(3,-12),(3,-9)],N,.4)
   if i>=17:line(A,L,B,.75);memo('a − b' if general else '27',1,-21,B,6.5)
   if i>=18:memo('x' if general else '36' if i==25 else '?',16,-9,T)
  if 10<=i<=25 or general:
   line(A,H,C,.81,ramp(u,.06,.8) if i==10 else 1)
   if i==11:dot(A+.8*(H-A),C,1.3)
   if i!=10 or u>.48:memo('a + b' if general else '45',18,-22.5,C,7.4)
  if 5<=i<=25 or general:
   for j,z in enumerate([O,Z]):
    if i!=5 or u>.18+.4*j:dot(z,C,1.15)
   if i>=6:band(0,36,3,'x' if general else '36' if i==25 else '?',T)
  if 29<=i<=31 or 37<=i<=48:
   for j,(x,r,c) in enumerate([(0,36,N),(36,9,T),(24,4,C)]):
    if j==2 and i<37:continue
    line((x,0),(x,-2*r),c,.65);dot((x,-r),c,.64)
    if j==2:memo('d',15,-4.3,C,3.2)
    else:txt(str(2*r),x+5 if j else -6,-10 if j else -37,4.5 if j else 6,c)
  if i in (50,54):
   line(G,P,C,.7);dot(P,C,.6);memo('4',16,-4,C,3)
  if 26<=i<=28 or i>=37:
   if i>=37 and i<=39 or i in (47,51,53):
    left=i in (37,38,51) or (i==53 and u<.5)
    a,b=(A,P) if left else (P,H)
    line(a,b,B if left else C,.73)
   for z in [O,G,Z]:dot(z,N,.96)
   if i!=26 or u>.4:
    line(O,G,B,1.16,ramp(u,0,.43) if i==27 else 1);line(G,Z,C,1.16,ramp(u,.51,.94) if i==27 else 1)
    if i>=44:
     for x in [0,12,24,36]:line((x,1.5),(x,4),INK,.5)
     for x in [6,18,30]:txt('12' if i>=46 else '1칸',x,7,4.5,B if x<24 else C)
    else:band(0,36,3,'36',N)
  self.end()
 def notes(self,i,u,t):
  def eq(s,y=408,c=N,sz=57):self.text(s,1084,y,sz,c,463,M)
  def h(s,y=408,c=N,sz=56):self.text(s,1084,y,sz,c,465,hand)
  if 2<=i<=4:
   h('반지름',252);eq('36 cm',340,N,67);eq('9 cm',437,T,67)
   if i>=3:h('작은 원은  ? cm',536,C)
  elif 5<=i<=8:
   h('첫 번째 도전',308,T);h('두 점 사이의 거리는?',427)
   if i==8:h('잠시 멈추고 풀어 보세요',545,C,41)
  elif 9<=i<=12:
   eq('36 + 9 = 45',348,C)
   h('바닥의 거리?' if i==9 else '두 중심 사이의 거리',462)
  elif 13<=i<=17:
   h('빗변',223,C);eq('36 + 9 = 45',306)
   if i>=15:h('높이 차이',445,B);eq('36 − 9 = '+('27' if i==17 else '?'),534)
  elif 18<=i<=25:
   if i<22:
    h('피타고라스 정리',278,T);eq('27² + ?² = 45²',400)
    if i>=20:eq('?² = 45² − 27²',521,C)
   else:
    eq('45² − 27²',207)
    eq('= (45 + 27)(45 − 27)',307,T,50)
    if i>=23:eq('= 72 × 18',412)
    if i>=24:eq('= 1296 = 36²',506)
    if i==25:h('가로  36 cm',608,C,63)
  elif i<=28:
   h('두 길이의 합',256);h('파랑',370,B);eq('+',424);h('주황',483,C);eq('= 36 cm',590)
  elif i<=31:
   eq('45 + 27 = 72',245,N)
   eq('45 − 27 = 18',351,T)
   if i>=30:h('반지름의 두 배',488,C);h('바로 지름!',572,C,67)
  elif i<=36:
   eq('a ≥ b > 0',175,T,41)
   if i>=33:eq('x² = (a + b)² − (a − b)²',251,N,44)
   if i>=34:eq('(a + b) + (a − b) = 2a',354,C,44)
   if i>=35:eq('(a + b) − (a − b) = 2b',446,B,44)
   if i==36:eq('x² = 2a × 2b',562,T);h('두 지름의 곱',646,T,46)
  elif i<=42:
   h('작은 원의 지름  d',203,C,48)
   if i>=38:eq('x² = 72 × d',312,B);h('파란 길이  x',252,B,35)
   if i>=39:eq('y² = 18 × d',455,C);h('주황 길이  y',394,C,35)
   if i>=40:eq('x² = '+('4' if i>=41 else '?')+' × y²',580)
  elif i<=44:
   h('넓이의 비  4 : 1',213)
   for x,y,z,c in [(917,306,94,B),(1164,400,94,C)]:
    n=2 if c==B else 1
    for j in range(n):
     for k in range(n):
      if j+k==0 or i==44 or u>.16*(j+k):self.shape([(x+j*z,y+k*z),(x+(j+1)*z,y+k*z),(x+(j+1)*z,y+(k+1)*z),(x+j*z,y+(k+1)*z)],c,WHITE,4)
   if i==44:h('길이의 비  2 : 1',601,T)
  elif i<=46:
   eq('2 + 1 = 3',298)
   eq('36 ÷ 3 = '+('12' if i==46 else '?'),408,C)
   if i==46:h('한 칸은 12 cm',538)
  elif i<=48:
   eq('12² = 18 × d',277,C)
   eq('144 = 18 × d',396)
   if i==48:eq('d = 8',534,C,78)
  elif i<=50:
   h('지름  8 cm',257)
   self.oval(1084,421,101,101,'ffda89',C,5)
   self.line([(983,421),(1185 if i==49 else 1084,421)],C,7)
   self.oval(1084,421,8,8,N)
   h('반지름은?' if i==49 else '반지름  4 cm',598,C,60)
  elif i<=52:
   eq('72 × 8 = 576',299,B)
   if i==52:eq('576 = 24²',404,B);eq('24 + 12 = 36',531,T)
  else:
   h('거리의 제곱',233);h('= 두 지름의 곱',326,T)
   h('반지름  4 cm',502,C,69)
 def frame(self,i,t,u,talk,cap,dots=-1):
  self.start();self.actors(i,t,talk,u)
  if i in (55,56):i=3;u=1
  title=next(s for k,s in reversed(titles) if i>=k)
  self.text(title,800,82,68,N,1120)
  if i:
   self.scene(i,u,t,568+223*(1-ramp(u,.49,1)) if i==1 else 568,645,6.86)
   if i>=2:self.notes(i,u,t)
   self.text('단위  cm',443,704,26,INK,170,body)
  if dots>=0:
   for j in range(3):self.oval(745+j*55,804,12,12,Y,a=1-.86*ramp(dots,j/3,(j+1)/3))
  elif cap:self.text(cap,800,817,43,DARK,1460,body)
  return self.finish()
if __name__=='__main__':
 a=Film(480,270)
 save('check.jpg',np.vstack([np.hstack([a.frame(i,1,.78,.5,caption(rows[i][1])).copy() for i in group]) for group in [(0,3,7),(14,19,25),(30,36,39),(44,48,50)]]))
