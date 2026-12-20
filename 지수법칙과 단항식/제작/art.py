"""Deterministic, articulated picture-book illustrator. Logical coordinates 1600 x 900."""
import os,sys,re,math
from pathlib import Path
from functools import lru_cache
import numpy as np
import skia as sk
from math import sin,cos,pi,hypot,atan2
from PIL import Image
import cv2
cv2.setNumThreads(1)
INK='443931'; DARK='302e31'; NAVY='2c4751'; BLUE='355e8b'; SKY='9fbbc2'
GOLD='f7b943'; RED='cf4930'; ORANGE='ee7a34'; GREEN='497959'; OLIVE='8a9b55'
WHITE='fff9e9'; FUR='fff9e9'; SHADE='e8d8bd'; PINK='ec9e84'; TAUPE='957553'
ROOT=Path(__file__).parent
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'영상도구'))
from lecture_runtime import fonts
hand,body,bold,M,IT,NUM,ARROW=fonts()
def sat(x):return min(1,max(0,x))
def smooth(x):
 x=sat(x);return x*x*(3-2*x)
def ramp(t,a,b):return smooth((t-a)/(b-a))
def pop(t,a,d=.4):
 x=sat((t-a)/d)
 return 1+2.35*(x-1)**3+1.35*(x-1)**2
def lerp(a,b,f):return a+(b-a)*f
def keys(t,points):
 if t<points[0][0]:return points[0][1]
 for (a,y),(b,z) in zip(points,points[1:]):
  if t<b:return lerp(y,z,ramp(t,a,b))
 return points[-1][1]
@lru_cache(768)
def paint(color,w=0,r=0,a=1):
 p=sk.Paint(Color=(round(min(a,1)*255)<<24)|int(color,16),AntiAlias=True)
 if w:
  p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w)
  p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
 if r:p.setPathEffect(sk.DiscretePathEffect.Make(5,r,178))
 return p
@lru_cache(8)
def face(font):return sk.Typeface.MakeFromFile(font)
@lru_cache(300)
def ft(font,size):
 z=sk.Font(face(font),size);z.setSubpixel(True); z.setEdging(sk.Font.Edging.kAntiAlias);z.setHinting(sk.FontHinting.kNone)
 return z
@lru_cache(400)
def bez(d):
 pts=iter(re.findall('[MLQCZ]|-?[0-9]+(?:[.][0-9]+)?',d))
 q=sk.Path()
 for k in pts:
  if k=='Z':q.close();continue
  args=[float(next(pts)) for _ in range({'M':2,'L':2,'Q':4,'C':6}[k])]
  {'M':q.moveTo,'L':q.lineTo,'Q':q.quadTo,'C':q.cubicTo}[k](*args)
 return q
def path(points,closed=False):
 if isinstance(points,str):return bez(points)
 if isinstance(points,sk.Path):return points
 p=sk.Path(); p.moveTo(*points[0])
 for pt in points[1:]:p.lineTo(*pt)
 if closed:p.close()
 return p
@lru_cache(2)
def texture(w,h):
 rng=np.random.default_rng(503)
 def field(size,weight):
  return cv2.resize(rng.normal(0,weight,(h//size+1,w//size+1)).astype('float32'),(w,h),interpolation=cv2.INTER_CUBIC)
 fiber=field(1,2.95)+field(3,1.74)+field(10,1.4)+field(92,1.52)
 bg=np.zeros((h,w,4),np.uint8);bg[:,:,3]=255
 for i,k in enumerate([230,242,247]):bg[:,:,i]=np.clip(fiber+k,0,255)
 # Faint grooves follow the direction of the colored pencils.
 grain=np.empty_like(bg)
 dark=field(1,.89)+field(2,.42)
 press=field(1,1.0)
 for j in range(1,14):press+=np.roll(dark,(j,-j),(0,1))
 tone=np.clip(128+dark*43+press*7,0,255).astype(np.uint8)
 grain[:,:,:3]=tone[:,:,None]
 grain[:,:,3]=130
 return bg,grain
class Page:
 def __init__(self,w=1920,h=1080):
  self.w=w;self.h=h; self.pixels=np.zeros((h,w,4),np.uint8)
  self.s=sk.Surface.MakeRasterDirect(sk.ImageInfo.MakeN32Premul(w,h),self.pixels)
  self.c=self.s.getCanvas();self.base,self.tooth=texture(w,h)
 def start(self):
  self.c.resetMatrix();np.copyto(self.pixels,self.base);self.c.scale(self.w/1600,self.h/900)
 def finish(self):
  self.c.resetMatrix();self.s.flushAndSubmit()
  cv2.addWeighted(self.pixels,.967,self.tooth,.112,-6.42,dst=self.pixels)
  return self.pixels
 def push(self,x=0,y=0,z=1,r=0,zy=None):
  self.c.save();self.c.translate(x,y)
  if r:self.c.rotate(r)
  self.c.scale(z,z if zy is None else zy)
 def end(self):self.c.restore()
 def fade(self,a):self.c.saveLayerAlpha(None,int(sat(a)*255))
 def line(self,pts,color=INK,w=3,a=1,rough=0,progress=1):
  if progress<=0:return
  p=path(pts)
  if progress<1:
   measure=sk.PathMeasure(p,False)
   q=sk.Path()
   if not measure.getSegment(0,measure.getLength()*progress,q,True):return
   p=q
  self.c.drawPath(p,paint(color,w,rough,a))
 def shape(self,d,fill=None,edge=INK,w=3,a=1,rough=.52):
  p=path(d,True)
  if fill:self.c.drawPath(p,paint(fill,0,0,a))
  if edge:
   self.c.drawPath(p,paint(edge,w,0,a*.89))
   if rough:self.c.drawPath(p,paint(edge,w*.61,rough,a*.7))
 def oval(self,x,y,rx,ry,fill,edge=None,w=3,a=1,r=0):
  if r:self.push(x,y,1,r);x=y=0
  rect=sk.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry)
  if fill:self.c.drawOval(rect,paint(fill,0,0,a))
  if edge:
   self.c.drawOval(rect,paint(edge,w,0,a))
   if rx>18:self.c.drawOval(rect,paint(edge,w*.6,.72,a*.52))
  if r:self.end()
 def txt(self,text,x,y,size,color=INK,font=hand,align=0,alpha=1,angle=0):
  f=ft(font,size);m=f.getMetrics()
  self.push(x,y,1,angle)
  self.c.drawString(text,-(align+1)*.5*f.measureText(text),-(m.fAscent+m.fDescent)*.5,f,paint(color,0,0,alpha));self.end()
 def star(self,x,y,rad,color=GOLD,n=5,edge=INK,w=2,angle=0):
  def xy(i):
   a=i*pi/n-pi/2+angle;rr=rad*(.56 if i%2 else 1)
   return x+rr*cos(a),y+rr*sin(a)
  self.shape([xy(i) for i in range(2*n)],color,edge,w)
 def sparkle(self,x,y,size,color=GOLD):
  self.push(x,y,size/20);self.shape('M0 -22 Q3 -3 16 0 Q3 3 0 22 Q-3 3 -16 0 Q-3 -3 0 -22 Z',color,None);self.end()
 def shadow(self,x,y,z=1):
  self.oval(x,y,125*z,16*z,'867349',a=.12)
  self.oval(x,y+1,95*z,9*z,'6c503a',a=.1)
 def strokes(self,x,y,z=1,r=0,color=RED):
  self.push(x,y,z,r)
  for i in [-1,0,1]:
   self.push(0,0,1,31*i)
   self.line([(0,-18),(1,-45 if i else -58)],color,5,rough=.6);self.end()
  self.end()
