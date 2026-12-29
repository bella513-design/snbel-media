import sys; sys.path.insert(0,'/home/claude/worlds'); from post import *
F='fin'; TOT=975; C=caps(); G=grains(2.6)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy,xx=np.mgrid[0:1280,0:720].astype(np.float32)
ex=lambda i:os.path.exists(f'{F}/{i:04d}.jpg')
def src(i):
    if ex(i): return cv2.imread(f'{F}/{i:04d}.jpg')
    a=i-1
    while a>0 and not ex(a): a-=1
    b=i+1
    while b<TOT and not ex(b): b+=1
    if b>=TOT: return cv2.imread(f'{F}/{a:04d}.jpg')
    u=(i-a)/(b-a); A,B=cv2.imread(f'{F}/{a:04d}.jpg'),cv2.imread(f'{F}/{b:04d}.jpg'); ga,gb=[cv2.cvtColor(q,6) for q in (A,B)]; f=dis.calc(ga,gb,None); g=dis.calc(gb,ga,None)
    P=cv2.remap(A,xx-f[...,0]*u,yy-f[...,1]*u,1,borderMode=1); Q=cv2.remap(B,xx-g[...,0]*(1-u),yy-g[...,1]*(1-u),1,borderMode=1); return cv2.addWeighted(P,1-u,Q,u,0)
CT=[(1,2.72,4.62),(2,4.98,8.60),(3,8.98,12.70),(4,13.20,16.72),(5,17.0,19.95),(6,20.10,24.05),(7,24.40,28.45),(8,28.65,31.05)]
TAB=fogtab(560,360.,1.15,.94); FC=(30,20,4)
def fogk(t):
    on=sm((t-4.75)/.5)*(1-sm((t-14.3)/.8)); hero=sm((t-14.0)/.8)*(1-sm((t-18.0)/.6))*.30; bk_=sm((t-18.0)/.8)*(1-sm((t-25.2)/.7)); h2=sm((t-25.2)/.7)*(1-sm((t-29.3)/.6))*.30
    return max(on,hero,bk_,h2)
def frame(v):
    t=v/30; im=base(src(v)); im=bloom(im,112,.40,.45); im=fin(im,G[v%6],.32); k=fogk(t)
    if k>.01: fog(im,TAB,FC,k)
    if t<2.35: q=1-sm((t-2.05)/.28); over(im,C['0a'],0,86-40*(1-q),q); over(im,C['0b'],0,176-40*(1-q),q)
    if t>31.25: u=(t-31.25)/.45; over(im,C['0a'],0,86-24*(1-eo(u)),cl(u*1.6)); u=(t-31.40)/.45; over(im,C['0b'],0,176,cl(u*2),.8+.2*bk(u)) if u>0 else None
    for i,a,b in CT:
        if a<=t<b:
            q=1-cl((t-(b-.16))/.16); u=(t-a)/.28; over(im,C[f'{i}a'],0,70-26*(1-eo(u))-34*(1-q),cl(u*1.5)*q); u=(t-a-.12)/.34
            if u>0: over(im,C[f'{i}b'],0,158-34*(1-q),cl(u*2.2)*q,.76+.24*bk(u))
    over(im,C['hd'],0,1752); return im
if __name__=='__main__': main(sys.argv,frame,TOT)
