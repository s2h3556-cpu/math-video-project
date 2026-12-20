from render import *
from scipy import signal
mp4=ROOT.parent/'끝나는 소수의 비밀.mp4'
r=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',str(mp4),'-vn','-ac','1','-ar',str(hz),'-f','f32le','-'],capture_output=True,check=True)
decoded=np.frombuffer(r.stdout,dtype='<f4')
corr=[];shift=[]
for a,b in zip(starts,ends):
 lo=round((a+.08)*hz);hi=round((b-.08)*hz)
 orig=track[lo:hi];snd=decoded[lo:hi]
 corr.append(np.corrcoef(orig,snd)[0,1])
 shift.append(signal.correlate(snd,orig,method='fft').argmax()-len(orig)+1)
print('Audio',hz,round(len(decoded)/hz,4),'s, peak',round(float(np.max(abs(decoded))),3), 'mean rms dB',round(20*np.log10(np.mean(decoded**2)**.5),2))
print('max lag',max(map(abs,shift)),'samples',min(corr),'min correlation across',len(corr),'phrases')
assert max(map(abs,shift))<.02*hz and min(corr)>.91
