import cv2,numpy as np,sys
p=sys.argv[1]; c=cv2.VideoCapture(p); N=int(c.get(7)); I=[]; n=18
for k in range(n):
    q=int(8+k*(N-16)/(n-1)); c.set(1,q); ok,f=c.read(); f=cv2.resize(f,(213,379),interpolation=3); cv2.putText(f,f'{q/30:.1f}',(4,372),0,.5,(255,255,255),1); I.append(f)
I+=[np.zeros_like(I[0])]*((-len(I))%9); cv2.imwrite((sys.argv[2] if len(sys.argv)>2 else '/home/claude/worlds/chk.png'),np.vstack([np.hstack(I[k:k+9]) for k in range(0,len(I),9)]))
