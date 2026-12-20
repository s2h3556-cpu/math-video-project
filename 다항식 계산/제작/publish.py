from render import *
import re
video=Path('../다항식 계산.mp4')
chap=['쿠키 두 봉지를 팔면 몇 개가 남을까?','한 봉지의 개수를 x로 나타내기','(2x)²에서 2도 제곱하는 이유','(3 + 1)²과 3 + 1² 비교','다항식의 뺄셈과 괄호 앞의 부호','동류항끼리 더하고 빼기','이차항과 일차항 구별하기','여러 겹의 괄호 풀기','분수 계수와 통분','잘못 더한 식 바로잡기','쿠키 판으로 보는 분배법칙','다항식을 단항식으로 나누기','혼합 계산 네 단계','문자 자리에 식 대입하기','한 줄을 더 가져오면 몇 개일까?','계산 순서와 검산 결과']
def stamp(n):return f'{n//60}:{n%60:02}'
actual=[]
with av.open(str(video)) as f:
 v=f.streams.video[0]
 assert v.frames==N and v.average_rate==30
 for pkt in f.demux(v):
  if pkt.pts is not None and pkt.is_keyframe:actual.append(round(pkt.pts*v.time_base*30))
assert len(chap)==len(scenes) and set(bounds[:-1])<=set(actual)
srt=Path('../다항식 계산.srt').read_text(encoding='utf8').strip().split('\n\n')
assert len(srt)==len(L)==len(cues)
def timecode(s):
 h,m,t,ms=map(int,re.findall('[0-9]+',s));return h*3600+m*60+t+ms/1000
for i,block in enumerate(srt):
 index,timing,sub=block.splitlines()
 a,b=map(timecode,timing.split(' --> '))
 assert sub==L[i][1] and abs(starts[i]-a)<.001 and abs(ends[i]-b)<.001 and a<b and (not i or ends[i-1]<a)
print('verified',len(srt),'cues and',len(chap),'chapters')
chapters='\n'.join(stamp(round(b/30))+' '+name for b,name in zip(bounds,chap))
desc="""중2 수학 다항식의 계산에서 (2x)² − 2(x + 1)은 어디부터 계산할까요?

쿠키를 한 줄에 2x개씩 2x줄 구웠어요. 기본 x개에 덤 하나를 넣은 봉지를 두 개 팔았습니다. 오늘은 x가 3이라면 쿠키가 몇 개 남을까요? 옆 판에서 한 줄을 더 가져오는 문제까지 그림으로 풀어 봅니다.

거듭제곱의 밑을 확인하고, 괄호는 안쪽부터 풉니다. 곱셈과 나눗셈을 한 뒤 동류항끼리 더하고 빼세요. 괄호 전체를 뺄 때는 안의 모든 항의 부호가 바뀝니다. 나누는 식의 값은 0이 될 수 없어요.

학습 범위는 체크체크 수학 2-1 메인북 36~41쪽입니다. 쿠키 문제에서 x는 1 이상의 자연수입니다.

챕터
"""+chapters
print(chapters)
Path('../유튜브 설명란.txt').write_text(desc+'\n',encoding='utf8')
blog="""중2 다항식의 계산, (2x)²에서 2도 제곱할까?

쿠키를 가로로 2x개씩, 세로로 2x줄 구웠습니다. 한 봉지에는 기본 x개와 덤 한 개가 들어갑니다. 두 봉지를 팔면 몇 개가 남을까요? x는 1 이상의 자연수입니다.

먼저 오늘의 주문을 생각해 볼까요? x가 3이면 한 줄에 6개씩 6줄입니다. 36개에서 두 봉지에 담은 8개를 빼면 28개가 남아요. 내일 주문이 달라져도 쓸 수 있게 식으로 정리해 봅시다.

■ 제곱은 어디까지 걸릴까요?

(2x)²은 2x를 두 번 곱한다는 뜻이에요. 한 변이 2x인 정사각형을 가로세로 반씩 나누면 한 변이 x인 정사각형이 네 개 생깁니다.

(2x)² = (2x) × (2x) = 4x²

괄호가 없는 2x²은 x²이 두 개예요. 괄호에 합이 들어간 경우에도 밑을 먼저 확인하세요. (3 + 1)²은 4²이라서 16이고, 3 + 1²은 4입니다.

■ 덤도 두 번 빠질까요?

한 봉지가 x + 1개니까 두 봉지는 2(x + 1)개입니다. 두 봉지를 팔면 기본 개수와 덤이 모두 줄어요.

(2x)² − 2(x + 1)
= 4x² − (2x + 2)
= 4x² − 2x − 2

마지막 항을 +2로 쓰면 덤을 팔고도 쿠키가 두 개 늘어나는 셈입니다. 또 x²과 x는 차수가 달라서 더 합칠 수 없어요. 동류항은 문자와 각 문자의 차수가 모두 같은 항입니다.

■ 처음 센 개수와 맞춰 보기

x에 3을 대입하면 4 × 3² − 2 × 3 − 2 = 36 − 6 − 2 = 28입니다. 그림에서 센 것과 똑같이 28개가 남아요.

■ 한 줄을 더 가져온다면?

옆 판에는 6x² + 4x개의 쿠키가 2x줄에 똑같이 놓여 있습니다. 이 판에서 한 줄을 가져오면 몇 개가 될까요? 거듭제곱의 밑을 확인하고 괄호를 안쪽부터 푼 다음, 곱셈과 나눗셈을 하고 동류항끼리 더하고 빼 보세요. 나누는 식의 값은 0이 아니어야 합니다.

"""+'그림으로 이어 풀기 · '+stamp(round(bounds[12]/30))
if len(sys.argv)>1:
 assert re.fullmatch('[a-zA-Z0-9_-]{11}',sys.argv[1])
 blog+='\nhttps://www.youtube.com/watch?v='+sys.argv[1]+'&t='+str(round(bounds[12]/30))+'s'
Path('../네이버 블로그 원고.txt').write_text(blog+'\n',encoding='utf8')
p=Movie()
out=[]
with av.open(str(video)) as f:
 v=f.streams.video[0]
 for j,k in enumerate(clips[:-1]):
  slot=clips[j+1]-1
  t=ends[slot]-.42;frame=round(t*30)
  f.seek(int(t/v.time_base),stream=v)
  pic=next(x for x in f.decode(video=0) if round(x.pts*v.time_base*30)==frame)
  actual=cv2.resize(pic.to_ndarray(format='bgr24'),(404,228),interpolation=cv2.INTER_AREA)
  expected=cv2.resize(p.render(frame/30)[:,:,:3],(404,228),interpolation=cv2.INTER_AREA)
  assert np.mean(cv2.absdiff(actual,expected))<6
  out.append(actual)
cv2.imwrite('qa/main.jpg',np.vstack([np.hstack(out[i:i+4]) for i in range(0,len(out),4)]))
