from make import *
st,caps=json.loads(Path('qa/timing.json').read_text('utf8'))
def sec(i):return st[i]/30
def short(idx,lo,hi,headline,nextq):
 slug='가감법_세점_확인용'
 start=sec(lo);end=sec(hi)
 sub=[(a-start,b-start,c) for a,b,c in caps if start-.001<=a<end-.001]

 vid=cv2.VideoCapture('qa/full.mp4');vid.set(1,st[lo])
 base=Book(1080,1920);base.start();base.c.resetMatrix()
 base.label('중2 수학    /    연립방정식',163,40,G,540,850,bold)
 base.label(headline,312,106,C,540,936,hand)
 base.under(540,403,755)
 paper=base.finish().copy()
 proc=pipe(1080,1920,'qa/'+slug+'.mp4')
 for j in range(st[hi]-st[lo]):
  ok,a=vid.read();assert ok
  np.copyto(base.pixels,paper)
  def cut(x,y,W,H,left,top,w,h):
   piece=cv2.resize(a[y:y+H,x:x+W],(w,h),interpolation=cv2.INTER_AREA)
   base.pixels[top:top+h,left:left+w,:3]=piece
  cut(410,219,1100,699,41,467,998,634)
  left=st[hi]-st[lo]-j
  shift=round(100*min(1,max(0,(122-left)/12)))
  cut(0,349,405,530,164-shift,1116,226,295)
  cut(1505,349,415,530,679+shift,1116,231,295)
  t=j/30;cap=next((c for a,b,c in sub if a<=t<b),'')
  if len(cap)>16:
   space=min([k for k,v in enumerate(cap) if v==' '],key=lambda k:abs(len(cap)/2-k))
   for m,part in enumerate([cap[:space],cap[space+1:]]):base.label(part,1480+m*79,55,INK,514,880,bold)
  else:base.label(cap,1520,56,INK,514,880,bold)
  if left<=110:
   base.label(nextq,1195,52,C,533,480,bold)
   base.label('본편에서 더 알아보기' if idx==1 else '본편에서 같이 풀어요',1295,69,O,533,475,hand)
   base.under(533,1355,430)
  elif sub[1][1]<=t<sub[2][0]:
   progress=(t-sub[1][1])/(sub[2][0]-sub[1][1])
   for m in range(3):
    k=max(0,min(1,1+m-3*progress))
    base.oval(533+(m-1)*68,1260,11,11,GOLD if k>.1 else None,O,3,.35+.65*k)
  elif left>122 and t>=sub[2][0]:base.label('풀이 확인',1260,43,G,533,298,hand)
  send(proc,base.pixels)
 proc.stdin.close();assert proc.wait()==0;vid.release()
 run('-i','qa/'+slug+'.mp4','-i','../쇼츠2_수정본.mp4','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart','../'+slug+'.mp4')
short(2,31,36,'더할까, 뺄까?','두 연립방정식의 해가 같다면?')
