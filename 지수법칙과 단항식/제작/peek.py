from laws import *
try:from movie import Movie
except ImportError:Movie=Laws
p=Movie(960,540)
def peek(ids,name='qa/show.jpg',w=500):
 arr=[]
 for i in ids:
  t=ends[int(i)]-.18 if int(i)==i else starts[int(i)]+(ends[int(i)]-starts[int(i)])*(i%1)
  frame=cv2.resize(p.render(t)[:,:,:3],(w,round(w*9/16)),interpolation=cv2.INTER_AREA)
  cv2.putText(frame,str(i),(10,25),0,.48,(50,50,80))
  arr.append(frame)
 if len(arr)%2:arr.append(arr[-1])
 cv2.imwrite(name,np.vstack([np.hstack(arr[j:j+2]) for j in range(0,len(arr),2)]))
if __name__=='__main__':peek([float(k) for k in sys.argv[1:]])
