from cast import *
C='213e69';O='b44d1a';G='24736a';R='c54838'
class Book(Cast):
 def chick(self,x,y,z,t,talk=0,wave=False):
  self.shadow(x,y,z*.74)
  self.push(x,y,z)
  for d in (-1,1):
   self.oval(34*d,-13,25,13,'f09533',K,4)
  self.push(0,-4*abs(sin(3*t)))
  self.shape('M-45 -140 Q-115 5 0 -20 Q115 5 45 -140Z',GOLD,K,4)
  self.shape('M-58 -125 L55 -125 L71 -58 Q0 -37 -71 -58Z','499d99',K,4)
  self.star(0,-84,20,WHITE,5,K,2)
  for d in [-1,1]:
   self.push(d*53,-114,d,(145+15*sin(9*t) if wave and d==1 else (113 if d==-1 and talk else 32)),1)
   self.shape('M-8 4 Q-21 72 4 62 Q28 53 11 1',GOLD,K,4);self.end()
  self.push(0,-208,1,3*sin(3*t))
  self.oval(0,0,97,86,'ffda70',K,4)
  for d in [-1,1]:
   self.oval(62*d,27,16,9,'fa9560')
   xx=36*d-(0 if wave else 6)
   if t%3.5<.12:self.line([(xx-8,5),(xx,1),(xx+8,5)],K,4)
   else:
    self.oval(xx,6,10,14,K);self.oval(xx-3,1,4,5,WHITE)
   self.line([(xx-7,-17),(xx+6,-19)],K,3)
  self.oval(-4,29,19,7+13*talk,'912f20',K,3)
  self.oval(-4,23,21,9,'fa8a22',K,3)
  self.shape('M-103 -21 C-101 -142 95 -152 104 -22 Q8 -40 -103 -21Z','4fa9a4',K,4)
  self.shape('M-27 -32 Q-25 -100 -5 -108 Q24 -108 31 -33Z',WHITE,K,3)
  for d in [-1,1]:self.oval(d*54,-62,8,20,C,r=25*d)
  self.shape('M-109 -26 Q-5 -49 109 -26 L104 -12 Q0 -30 -106 -12Z','337173',K,4)
  self.end();self.end();self.end()
 def bike(self,x,y,z,third=0):
  self.push(x,y,z)
  co=O if third>.5 else G
  self.oval(0,36,94,6,'b29276',a=.26)
  for u,v in [(-54,0),(54,0)]+([(-31,-14)] if third else []):
   self.push(u,v,third if v else 1)
   self.oval(0,0,34,34,'fff6d8' if v else WHITE,INK,6)
   for j in range(10):self.line([(0,0),(31*cos(j*pi/5),31*sin(j*pi/5))],TAUPE,1.6)
   self.oval(0,0,6,6,co,K,2);self.end()
  for pts in [[(-54,0),(-22,-49),(0,0),(-54,0)], [(-26,-40),(36,-40),(0,0)],[(54,0),(30,-67),(49,-71)],[(-22,-48),(-28,-63)]]:
   self.line(pts,INK,8);self.line(pts,co,5,.99,.6)
  self.line([(-44,-64),(-14,-64)],INK,10);self.oval(0,0,9,9,GOLD,K,3)
  self.line([(0,0),(7,12),(15,12)],INK,3);self.end()
 def label(self,s,y,size=72,col=C,x=800,limit=910,font=None,a=1):
  font=font or (bold if re.search('[가-힣]',s) else M)
  size=min(size,size*limit/max(1,ft(font,size).measureText(s)))
  self.txt(s,x,y,size,col,font,alpha=a)
 def under(self,x,y,w,p=1):
  for k in range(4):self.line(f'M{x-w/2} {y+k*2} Q{x} {y-10+k} {x+w/2} {y+k}', 'e49b30',10,.79,2.5,p)
 def cover(self):
  self.start()
  self.person(1350,825,1.86,2,'smile',('cross','cross'))
  self.chick(1000,818,1.25,1,0,True)
  self.bike(700,707,1.35,1)
  for i,(s,y,col) in enumerate([('연립방정식,',254,'102653'),('세발자전거 몇 대?',460,'af390c')]):
   for dx,dy in [(0,0),(3,1),(-2,2),(0,-3)]:self.label(s,y+dy,210,col,439+dx,802 if i else 785,hand)
  self.under(435,559,790);self.label('5대   ·   바퀴 12개',707,95,C,310,495,hand)
  for x,y in [(1070,203),(1018,259),(947,331)]:self.sparkle(x,y,25)
  return self.finish()
if __name__=='__main__':
 p=Book();a=p.cover();Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGRA2RGB)).save('qa/초안.jpg',quality=94);cv2.imwrite('small.jpg',cv2.resize(a,(480,270),interpolation=3))
