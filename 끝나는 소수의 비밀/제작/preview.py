from movie import *
def sheet(name,ts,s):
 out=[]
 for j,t in enumerate(ts):
  a=cv2.resize(s.render(t),(512,288),interpolation=cv2.INTER_AREA)[:,:,:3].copy()
  cv2.putText(a,str(active(t)),(3,16),0,.53,(58,65,92),1,cv2.LINE_AA)
  out.append(a)
 while len(out)%3:out.append(out[-1])
 img=np.vstack([np.hstack(out[k:k+3]) for k in range(0,len(out),3)])
 cv2.imwrite('qa/'+name+'.jpg',img,[1,94])
if __name__=='__main__':
 s=Movie(1152,648)
 for name,idx in [('intro',[0,2,4,5,6,7,8,9,10,11,13,15]),('mid',[16,18,19,20,21,24,26,28,31,33,37,39]),('math',[40,41,42,43,45,46,47,48,49,50,51,53]),('why',[54,55,56,57,58,59,60,61,62,63,64,66]),('minus',[61,62,64,65,67,68,70,71,73,74,76,78]),('rule',[80,81,82,84,85,86,88,89,91,94,95,99]),('solve',[101,102,103,104,105,106,107,108,109,110,112,114]),('closed',[115,116,117,118,119,120,121])]:
  if len(sys.argv)<2 or name in sys.argv[1:]:sheet(name,[ends[i]-.17 for i in idx],s)
