from pathlib import Path
import numpy as np, json,subprocess,os,sys
from scipy import signal
import soundfile as sf
import parselmouth as pm
import imageio_ffmpeg
from lines import L
from parselmouth.praat import call
ff=imageio_ffmpeg.get_ffmpeg_exe()
out=Path('voice_young');out.mkdir(exist_ok=True)
sr=44100
def save(fn,w):sf.write(str(fn),w,sr,subtype='PCM_16')
def load(fn):
 y,hz=sf.read(str(fn))
 assert hz==sr
 return y
def play(fn,ws):
 y=np.hstack([np.r_[w,np.zeros(7000)] for w in ws])
 subprocess.run([ff,'-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-ar','24000','-b:a','88k',fn],input=y.astype('float32').tobytes(),check=True)
def transform(w,female,pitch,formant,range_factor=1.015):
 s=pm.Sound(w,sampling_frequency=sr)
 low,high=(125,480) if female else (66,315)
 p=s.to_pitch(pitch_floor=low,pitch_ceiling=high)
 freq=p.selected_array['frequency'];med=np.median(freq[freq>0])
 y=call(s,'Change gender',low,high,formant,med*pitch,range_factor,1.).values[0]
 y=signal.resample_poly(y,1,1)
 y=np.pad(y,(0,max(0,len(w)-len(y))))[:len(w)]
 y=signal.sosfilt(signal.butter(2,137 if female else 87,fs=sr,btype='highpass',output='sos'),y)
 y=y*(.124/(1e-6+np.sqrt((y*y).mean())))
 y[:550]*=np.linspace(0,1,550)
 y[-970:]*=np.linspace(1,0,970)
 return np.clip(y,-.97,.97)
if __name__=='__main__':
 picks=[0,3,6,17,39,59,87]
 if sys.argv[1]=='old':
  for n,settings in enumerate([[(1.24,1.085),(1.22,1.105)],[(1.33,1.12),(1.29,1.145)]]):
   ws=[]
   for i in picks:
    female=L[i][0]=='F4';w=load(f'voice/{i:02}.wav')
    ws.append(transform(w,female,*settings[int(female)]))
   play(f'qa/opt{n}.mp3',ws)
 else:
  from tryvoice import engine
  t=engine()
  ws=[]
  for i in picks:
   who,_,say,spd,_=L[i];female=who=='F4'
   code='F3' if female else 'M4'
   style=t.get_voice_style(voice_name=code)
   orig=t.get_voice_style(voice_name=who)
   v=type(style)(style.ttl,orig.dp)
   np.random.seed(1664+i)
   w=t.synthesize(say,voice_style=v,lang="ko",total_steps=18,speed=spd)[0].ravel()
   y=signal.sosfilt(signal.butter(2,70,fs=sr,btype='highpass',output='sos'),w)
   nz=np.flatnonzero(abs(y)>.006*np.max(abs(y)))
   y=y[max(0,nz[0]-int(sr*(.32 if i==0 else .074))):nz[-1]+int(sr*.138)]
   y=.905*np.tanh(y*.126/np.sqrt(np.mean(y*y))/.905)
   save(out/f'test{i}.wav',y)
   f=pm.Sound(y,sampling_frequency=sr).to_pitch(pitch_floor=105 if female else 62,pitch_ceiling=510 if female else 310).selected_array['frequency']
   print(i,len(y)/len(load(f'voice/{i:02}.wav')),np.median(f[f>0]),flush=True)
   ws.append(y)
  play('qa/opt2.mp3',ws)
