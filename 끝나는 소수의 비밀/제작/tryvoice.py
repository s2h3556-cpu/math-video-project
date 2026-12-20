import os,sys,subprocess,numpy as np,imageio_ffmpeg
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'영상도구'))
from lecture_runtime import voice_model
def engine():
 return voice_model()
if __name__=='__main__':
 t=engine()
 clips=[]
 for i,v in enumerate(['M1','M2','M3','M4','M5','F3','F4','F5']):
  np.random.seed(160+i)
  w,_=t.synthesize('그런데, 왜 하필 이와 오일까?' if i<5 else '어? 그럼 주스가 조금 남겠는데요?',voice_style=t.get_voice_style(voice_name=v),lang='ko',total_steps=14,speed=.94)
  clips.extend([w.ravel(),np.zeros(round(t.sample_rate*.47))])
 subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-ar',str(t.sample_rate),'-f','f32le','-i','-','-ar','24000','-b:a','64k','qa/test.mp3'],input=np.concatenate(clips).astype(np.float32).tobytes(),check=True)
