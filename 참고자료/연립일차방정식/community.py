from draw import *
out=ROOT.parent/'커뮤니티'
out.mkdir(exist_ok=True)
p=Book(1440,1440)
for add in [False,True]:
 p.start()
 p.c.scale(1,900/1600)
 def title(s,x,y,z,color,limit):
  for dx,dy in [(0,0),(2,1),(-1,-1)]:
   p.label(s,y+dy,z,color,x+dx,limit,hand)
 title('연립방정식  ·  가감법',800,108,73,G,850)
 title('두 계수의 합이 0이면' if add else '두 계수가 같으면',800,268,160,C,1400)
 title('두 식을 더해요' if add else '두 식을 빼요',800,445,164,O,1200)
 p.under(800,541,920)
 rows=[['x','+','2y','=','10'],['3x','−','2y','=','6']] if add else [['2x','+','3y','=','12'],['2x','+','2y','=','10']]
 for j,row in enumerate(rows):
  y=710+j*198
  x=810 if add else 476
  p.oval(x,y+9,206 if add else 133,92,'ffe297',a=.78,r=-3)
  for i,(s,u) in enumerate(zip(row,[476,714,920,1120,1320])):
   p.txt(s,u,y,152,O if (i in [1,2] if add else i==0) else C,M)
 p.txt('(+)' if add else '(−)',192,908,124,G,M)
 p.line([(120,1034),(1465,1034)],C,6,1,1)
 p.txt('4x' if add else 'y',476 if add else 920,1155,156,C,M)
 p.txt('=',1120,1155,152,C,M)
 p.txt('16' if add else '2',1320,1155,156,C,M)
 p.person(200,1525,.91,2,'wink' if add else 'smile',('down','open'),(.7,-.3))
 p.chick(1408,1520,.88,1,0,True)
 p.txt('2y + (−2y) = 0' if add else '2x − 2x = 0',800,1360,109,O,M)
 title('y가 사라져요!' if add else 'x가 사라져요!',800,1490,96,C,780)
 im=Image.fromarray(cv2.cvtColor(p.finish(),cv2.COLOR_BGRA2RGB))
 im.save(out/('02_더하기.jpg' if add else '01_빼기.jpg'),quality=96,subsampling=0)
 im.resize((390,390)).save(ROOT/'qa'/f'post{int(add)}.png')
(out/'게시글.txt').write_text('가감법은 두 식을 더하거나 빼서 한 미지수를 없애는 방법이에요.\n없애려는 미지수의 두 계수가 같으면 두 식을 빼고, 절댓값이 같고 부호가 다르면 두 식을 더해요.\n\n\n더 자세한 내용은 해당 영상에서 확인하세요!\nhttps://youtu.be/R1zJknMea3I\n\n#중2수학 #연립일차방정식 #가감법 #작은수학이야기',encoding='utf-8')
