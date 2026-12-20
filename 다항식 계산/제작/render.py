from movie import *
from concurrent.futures import ProcessPoolExecutor
import av,time,os,subprocess,imageio_ffmpeg
av.logging.set_level(av.logging.ERROR)
clips=[i for i in scenes.values() if i<len(starts)]+[len(starts)]
bounds=[0]+[math.ceil(at(i,-.13)*30) for i in clips[1:-1]]+[N]
def produce(j):
 start,end=bounds[j:j+2];k=clips[j]
 begin=time.time()
 p=Movie()
 f=av.open(f'qa/section{k:03}.mp4',mode='w')
 v=f.add_stream('libx264',rate=30)
 v.width=1920;v.height=1080;v.pix_fmt='yuv420p';v.thread_count=2
 v.options={'preset':'veryfast','crf':'17','x264-params':'keyint=90:scenecut=0'}
 for i in range(start,end):
  px=p.render(i/30)
  yuv=cv2.cvtColor(px,cv2.COLOR_BGRA2YUV_I420)
  fr=av.VideoFrame.from_ndarray(yuv,format='yuv420p');fr.pts=i-start
  for pkt in v.encode(fr):f.mux(pkt)
  if (i-start)%150==50:print(k,i-start,'of',end-start,round((i-start+1)/(time.time()-begin),2),'fps',flush=True)
 for pkt in v.encode():f.mux(pkt)
 f.close()
 print('complete',k,end-start,round(time.time()-begin,2),'sec',flush=True)
 return k
def assemble():
 files=[]
 for j,k in enumerate(clips[:-1]):
  name=f'section{k:03}.mp4'
  with av.open(f'qa/{name}') as f:
   assert f.streams.video[0].frames==bounds[j+1]-bounds[j],(k,f.streams.video[0].frames,bounds[j+1]-bounds[j])
  files.append("file '"+name+"'")
  files.append(f"duration {(bounds[j+1]-bounds[j])/30:.6f}")
 Path('qa/list.txt').write_text('\n'.join(files),encoding='utf8')
 subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-v','error','-y','-f','concat','-safe','0','-i','qa/list.txt','-i','voice/voice.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart','-metadata','title=다항식 계산, 뭐부터 할까?','-metadata','artist=작은 수학 이야기','../다항식 계산.mp4'],check=True)
if __name__=='__main__':
 if sys.argv[1:]==['join']:assemble()
 else:
  ids=[clips.index(int(i)) for i in sys.argv[1:]] or list(range(len(clips)-1))
  with ProcessPoolExecutor(max_workers=4) as pool:
   for i in pool.map(produce,ids):print('done',i,flush=True)
