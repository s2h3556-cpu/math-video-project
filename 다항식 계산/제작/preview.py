from movie import *
import sys
p=Movie(800,450)
ids=tuple(map(int,sys.argv[1:])) or (0,2,5,6,15,21,27,34)
for n in range(0,len(ids),6):
 a=[p.render(ends[i]-.23).copy() for i in ids[n:n+6]]
 if len(a)%2:a.append(a[-1])
 out=np.vstack([np.hstack(a[j:j+2]) for j in range(0,len(a),2)])
 cv2.imwrite('qa/p'+str(n//6)+'.jpg',out)
