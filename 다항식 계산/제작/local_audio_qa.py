from pathlib import Path
import subprocess,numpy as np, imageio_ffmpeg as ff,soundfile as sf,json
from faster_whisper import WhisperModel
root=Path(__file__).resolve().parent
wav=root/'voice'/'voice.wav'
cues=json.loads((root/'voice/cues.json').read_text(encoding='utf8'))['cues']
a,sr=sf.read(wav,dtype='float32')
video=root.parent/'다항식 계산.mp4'
proc=subprocess.run([ff.get_ffmpeg_exe(),'-v','error','-xerror','-i',str(video),'-map','0:a','-ar',str(sr),'-ac','1','-f','f32le','-'],stdout=subprocess.PIPE,check=True)
b=np.frombuffer(proc.stdout,dtype='<f4')
assert abs(len(a)-len(b))/sr<.04
scores=[]
for i,c in enumerate(cues):
 w,rate=sf.read(root/'voice'/f'{i:03}.wav',dtype='float32')
 start=round(sr*c['start'])
 assert sr==rate and abs(len(w)/sr-c['end']+c['start'])<.002 and np.isfinite(w).all() and np.abs(w).max()<1
 seg=slice(start,round(sr*c['end']))
 scores.append(float(np.corrcoef(a[seg],b[seg])[0,1]))
assert min(scores)>.97,min(scores)
print('WAV vs decoded MP4 per line',len(scores),min(scores),max(scores),flush=True)
model=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=5,local_files_only=True)
for item in [root/'qa/test_a.wav',root/'qa/test_b.wav',video]:
 if not item.exists():continue
 pcm=np.frombuffer(subprocess.run([ff.get_ffmpeg_exe(),'-v','error','-xerror','-i',str(item),'-map','0:a','-ar','16000','-ac','1','-f','f32le','-'],stdout=subprocess.PIPE,check=True).stdout,dtype='<f4').copy()
 segments,info=model.transcribe(pcm,language='ko',beam_size=2,condition_on_previous_text=False,initial_prompt='다항식의 계산, 괄호, 덧셈과 뺄셈, 동류항, 거듭제곱, 분배법칙, 쿠키.')
 print(item.name,flush=True)
 for z in segments:print(round(z.start,1),z.text,flush=True)
