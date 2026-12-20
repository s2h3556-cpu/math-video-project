from director import *
from PIL import Image
times=[1,3.3,5.8,8.5,10.6,12.5,14.8,17.95,19.85,21.76,24.92,26.47,29.46,31.57,34.9,37.99,39.5,40.67,44.4,47.83,49.67,52.56,54.6,56.96]
s=Movie(960,540)
for k in range(2):
 sheet=Image.new('RGB',(1650,1240))
 for j,t in enumerate(times[k*12:k*12+12]):
  a=s.render(t)
  sheet.paste(Image.fromarray(a[:,:,[2,1,0]]).resize((548,308),Image.Resampling.LANCZOS),(j%3*550,j//3*310))
 sheet.save(f'qa/sc{k}.jpg',quality=94)
