from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'영상도구'))
from lecture_runtime import voice_model
import os, numpy as np,subprocess,imageio_ffmpeg
def engine():
 return voice_model()
if __name__=="__main__":
 t=engine()
 print(t.sample_rate,flush=True)
 for voice in ['F1','F2','F3','F4','F5','M3']:
  np.random.seed(500)
  w,_=t.synthesize('잠깐만, 울타리 길이는 똑같은데, 당근이 세 개나 더 들어가네?',voice_style=t.get_voice_style(voice_name=voice),lang='ko',total_steps=10,speed=1.07)
  subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y','-ar',str(t.sample_rate),'-f','f32le','-i','-','qa/'+voice+'.mp3'],input=w.astype(np.float32).tobytes(),check=True)
