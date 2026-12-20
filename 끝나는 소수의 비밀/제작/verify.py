from publish import *
import re
path=ROOT.parent/'끝나는 소수의 비밀.mp4'
def parse_stamp(s):
 h,m,s,ms=map(int,re.split('[:,]',s))
 return ((h*3600+m*60+s)*1000+ms)/1000
srt=path.with_suffix('.srt').read_text(encoding='utf8').strip().split('\n\n')
assert len(srt)==len(L)==len(cues)
for i,sub in enumerate(srt):
 n,tc,phrase=sub.splitlines()
 assert int(n)==i+1 and phrase==L[i][1]==cues[i]['text']
 a,b=map(parse_stamp,tc.split(' --> '))
 assert a==starts[i] and b==ends[i] and a<b and (not i or a>=ends[i-1])
 assert 0 not in ft(body,38).textToGlyphs(phrase)
 assert ft(body,38).measureText(phrase)<1440
print('subtitles',len(L),'OK',flush=True)
with av.open(str(path)) as f:
 v=f.streams.video[0];a=f.streams.audio[0]
 print(v.width,v.height,v.average_rate,v.frames,v.duration*float(v.time_base),a.duration*float(a.time_base),v.codec_context.name,a.codec_context.name,flush=True)
 assert v.frames==N and v.width==1920 and v.height==1080
 assert abs(float(v.duration*v.time_base-a.duration*a.time_base))<.05
 v.thread_type='AUTO'
 selected={round((ends[i]-.2)*30):i for i in [0,2,6,9,11,15,21,28,33,37,40,46,51,56,59,64,71,78,85,91,95,99,106,110,114,117,120,121]}
 samples=[]
 changes=[];gaps=[];on=False
 for j,fr in enumerate(f.decode(video=0)):
  if abs(fr.time-j/30)>.018:gaps.append((j,fr.time))
  src=np.frombuffer(fr.planes[0],np.uint8).reshape(-1,fr.planes[0].line_size)
  area=src[954:1014,70:1850]
  lit=cv2.countNonZero(cv2.compare(area,136,cv2.CMP_LT))>100
  if lit!=on:
   changes.append(j);on=lit
  if j in selected:
   rgb=fr.reformat(width=480,height=270,format='bgr24').to_ndarray()
   samples.append(rgb)
  if j in [51,round(at(33,2.7)*30),round(at(114,2)*30)]:
   cv2.imwrite('qa/real'+str(j)+'.jpg',fr.to_ndarray(format='bgr24'),[1,95])
 assert j+1==N
 for z in range(2):
  seq=samples[z*14:z*14+14];seq.append(seq[-1])
  cv2.imwrite(f'qa/final{z}.jpg',np.vstack([np.hstack(seq[k:k+3])for k in range(0,len(seq),3)]),[1,95])
 exp=[math.ceil(t*30-1e-5) for a,b in zip(starts,ends) for t in (a,b)]
 print('decoded',j+1,'timestamp issues',len(gaps),gaps[:6],'caption boundaries',len(changes),len(exp),flush=True)
 print('boundary errors',[(x,y) for x,y in zip(changes,exp) if x!=y][:20],flush=True)
 assert len(changes)==len(exp) and all(abs(x-y)<=1 for x,y in zip(changes,exp))
 assert not gaps
print('chapter times',len(chapters),'max rounding error',max(abs(at(i,-.13)-stamp(i)) for i,_ in chapters))
