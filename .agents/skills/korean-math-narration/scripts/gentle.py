"""Korean lecture presets for the two selected Edge voices. Input: one logical spoken line."""
import numpy as np
from scipy import signal

profiles={
    'Hyunsu':{'greeting':(-7,-4),'ask':(-5,-2),'tell':(-5,-4),'math':(-9,-4)},
    'SunHi':{'greeting':(-8,-9),'ask':(-6,-7),'tell':(-6,-9),'math':(-10,-9)}
}
def choose(voice,text,style='auto'):
    if style=='auto':
        if voice not in profiles:return 'classic'
        if text.lstrip().startswith('안녕하세요'):return 'greeting'
        if text.rstrip().endswith(('?', '？')):return 'ask'
        return 'tell'
    if style!='classic' and voice not in profiles:
        raise ValueError('Gentle styles are available only for Hyunsu and SunHi.')
    return style

def settings(voice,style):
    speed,hz=profiles[voice][style]
    return f'{speed:+d}%',f'{hz:+d}Hz'

def bell(x,sr,freq,q,db):
    a=10**(db/40)
    rad=2*np.pi*freq/sr
    alpha=np.sin(rad)/(2*q)
    c=-2*np.cos(rad)
    return signal.lfilter([1+alpha*a,c,1-alpha*a],[1+alpha/a,c,1-alpha/a],x)

def shape(w,sr,voice,style):
    if style=='classic':return w
    male=voice=='Hyunsu'
    # Shorten gaps within a line. Thinking time is managed between dialogue turns.
    hop=sr//100
    active=np.flatnonzero(np.max(np.abs(w[:len(w)//hop*hop].reshape(-1,hop)),axis=1)>.006*np.max(np.abs(w)))
    if not len(active):raise ValueError('No active speech.')
    limit={'greeting':30,'math':40,'ask':33,'tell':34}[style]
    for a,b in reversed(list(zip(active,active[1:]))):
        if b-a-1<=limit:continue
        i=(a+1+limit//2)*hop
        j=i+(b-a-1-limit)*hop
        ramp=np.linspace(0,1,hop)
        w=np.concatenate((w[:i],w[i:i+hop]*(1-ramp)+w[j:j+hop]*ramp,w[j+hop:]))
    # Preserve distinct consonants while rounding bright notes.
    w=bell(w,sr,235 if male else 310,.83,1.25 if male else 1.05)
    w=bell(w,sr,3350 if male else 3900,.85,-1.55 if male else -1.85)
    w=bell(w,sr,7250,.95,-1.15)
    # A gentle release across the last syllable. Keep the natural rise on questions.
    onset,end=np.flatnonzero(np.abs(w)>.006*np.max(np.abs(w)))[[0,-1]]
    start=max(onset,end-round(.34*sr))
    if style!='ask' and end-start>.2*sr:
        tail=w[start:]
        t=np.arange(len(tail))
        depth=.035 if style=='greeting' else .026
        u=np.clip(t/(end-start),0,1)
        # Increase the last syllable's length smoothly without a pitch discontinuity.
        pos=t+depth*((end-start)*(u**3-.5*u**4)+np.maximum(t-(end-start),0))
        x=np.arange(int(pos[-1])+1)
        extended=signal.resample_poly(tail,3,1)
        piece=np.interp(np.interp(x,pos,t)*3,np.arange(len(extended)),extended)
        n=min(330,len(tail))
        blend=np.linspace(0,1,n)
        piece[:n]=piece[:n]*blend+tail[:n]*(1-blend)
        w=np.r_[w[:start],piece]
        end=start+round(pos[end-start])
    u=np.clip((np.arange(len(w))-start)/max(1,end-start),0,1)
    depth={'ask':.085,'tell':.17,'math':.13,'greeting':.205}[style]
    w*=1.-depth*u*u*(3.-2.*u)
    a=np.clip((np.arange(len(w))-onset)/(.128*sr),0,1)
    w*=.922+.078*a*a*(3.-2.*a)
    return w
