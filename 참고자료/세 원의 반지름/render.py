from film import *
import time
order=[0,1,2,3,4,55,56,5,6,7]+list(range(9,55))
pause={6,13,16,19,28,31,37,40,41,43,45,49}
def stamp(t):
 m=round(t*1000);return f'00:{m//60000:02}:{m//1000%60:02},{m%1000:03}'
def prepare():
 sounds=[]
 for i in order:
  a,r=sf.read(f'voice/{i:02}.wav',dtype='float32');assert r==48000
  b=np.flatnonzero(abs(a)>.008)
  a=a[max(0,b[0]-4000):b[-1]+6200]
  a*=min(.88/np.max(abs(a)),.105/np.sqrt(np.mean(a*a)))
  sounds.append(a)
 total=sum(map(len,sounds))/48000
 rate=max(.92,min(1.32,total/211))
 print('raw',total,'rate',rate,flush=True)
 cues=[];audio=[];pos=0
 for i,a in zip(order,sounds):
  if abs(rate-1)>.01:a=np.frombuffer(subprocess.check_output([F,'-loglevel','error','-f','f32le','-ar','48000','-i','pipe:0','-af',f'atempo={rate}','-f','f32le','pipe:1'],input=a.tobytes()),'f')
  gap=3.0 if i==56 else 2.25 if i in pause else 1.1 if i==54 else .57 if i else .4
  n=int(np.ceil((len(a)+gap*48000)/3200))
  cues.append((pos,pos+len(a)/48000,pos+n/15,caption(rows[i][1])))
  audio.extend([a,np.zeros(n*3200-len(a),'f')]);pos+=n/15
 assert 240<=pos<300,pos
 sf.write('mix.wav',np.concatenate(audio),48000)
 Path('cues.json').write_text(json.dumps(cues,ensure_ascii=False),'utf8')
 Path('../한국어.srt').write_text('\n'.join(f'{i+1}\n{stamp(s)} --> {stamp(e)}\n{cap}\n' for i,(s,e,_,cap) in enumerate(cues)),'utf8')
 desc='세 원이 서로 맞닿고 같은 직선에 접합니다. 두 반지름이 36cm와 9cm일 때, 작은 원의 반지름은 얼마일까요? 피타고라스 정리와 곱셈 공식을 이용해 풀어 보세요.\n\n챕터\n'
 for i,s in [(0,'작은 원의 반지름은?'),(5,'바닥의 두 점 사이 거리'),(13,'직각삼각형 만들기'),(21,'제곱의 차 계산하기'),(26,'두 구간으로 나누기'),(32,'두 원의 지름에 숨은 규칙'),(37,'두 길이의 비'),(47,'마지막 함정과 검산')]:
  t=int(cues[order.index(i)][0]);desc+=f'{t//60}:{t%60:02} {s}\n'
 Path('../소개글.txt').write_text(desc,'utf8')
 print('seconds',pos,desc,flush=True)
def encode(path,w,h,start,end,draw):
 count=round((end-start)*15)
 cmd=[F,'-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{w}x{h}','-r','15','-i','pipe:0','-ss',str(start),'-t',str(end-start),'-i','mix.wav','-c:v','libx264','-preset','veryfast','-crf','18','-threads','6','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-movflags','+faststart',path]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for j in range(count):
  t=start+j/15;i=next(k for k,(_,_,b,_) in enumerate(cues) if b>t+.0001)
  s,e,b,c=cues[i];u=min(1,(t-s)/(e-s))
  i=order[i]
  talk=min(1,np.sqrt(np.mean(pcm[3200*round(t*15):3200*(round(t*15)+1)]**2))*10)
  dots=(t-e)/(b-e) if i in pause and t>=e else -1
  if i==56 and t>=e:
   t=e;talk=0;c=''
  p.stdin.write(draw(i,t,u,talk,c if t<e else '',dots))
  if j%450==0:print(path,j,count,time.strftime('%X'),flush=True)
 p.stdin.close();assert p.wait()==0
if __name__=='__main__':
 if 'wait' in sys.argv:
  while not Path('voice/54.wav').exists():time.sleep(8)
  time.sleep(2)
 if 'reuse' not in sys.argv:prepare()
 cues=json.loads(Path('cues.json').read_text('utf8'))
 pcm=sf.read('mix.wav',dtype='float32')[0]
 if 'short' not in sys.argv:encode('../작은 원의 반지름은.mp4',1920,1080,0,cues[-1][2],Film().frame)
