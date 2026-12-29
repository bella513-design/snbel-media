import cv2,numpy as np,os,subprocess,math
W,H=1080,1920
cl=lambda x:max(0.,min(1.,x)); eo=lambda x:1-(1-cl(x))**3; bk=lambda x:1+2.4*(cl(x)-1)**3+1.4*(cl(x)-1)**2; sm=lambda x:cl(x)**2*(3-2*cl(x))
def rd(F,i):
    while i>0 and not os.path.exists(f'{F}/{i:04d}.jpg'): i-=1
    return cv2.imread(f'{F}/{i:04d}.jpg')
def caps(d='cap'): return {k[:-4]:cv2.imread(f'{d}/'+k,-1) for k in os.listdir(d) if k.endswith('.png')}
def over(im,l,x,y,al=1.,sc=1.,cx=.5,cy=.45,rot=0):
    if al<=.004: return
    if sc!=1 or rot: h,w=l.shape[:2]; l=cv2.warpAffine(l,cv2.getRotationMatrix2D((w*cx,h*cy),rot,sc),(w,h),flags=1)
    X,Y,w,h=cv2.boundingRect(l[...,3])
    if w==0: return
    l=l[Y:Y+h,X:X+w]; x0,y0=int(round(x))+X,int(round(y))+Y; q=max(0,-y0); l=l[q:]; y0+=q; h=min(l.shape[0],H-y0); q=max(0,-x0); l=l[:,q:]; x0+=q; w=min(l.shape[1],W-x0)
    if h<=0 or w<=0: return
    l=l[:h,:w]; k=l[...,3:].astype(np.float32)/255*al; r=im[y0:y0+h,x0:x0+w]; r[:]=(r*(1-k)+l[...,:3]*k).astype(np.uint8)
rng=np.random.default_rng(2); HF=np.full((H,W,3),128,np.uint8); LT=np.clip((np.arange(256)-60)*3.,0,255).astype(np.uint8)
def grains(s): return [cv2.merge([cv2.resize(np.clip(rng.normal(128,s,(H//2,W//2)),0,255).astype(np.uint8),(W,H),interpolation=1)]*3) for _ in range(6)]
def base(img): return cv2.resize(img,(W,H),interpolation=cv2.INTER_LANCZOS4)
def bloom(im,thr=120,a=.45,b=.55,satmask=True):
    q=cv2.resize(im,(W//4,H//4),interpolation=3); br=cv2.subtract(q,(thr,)*3+(0,))
    if satmask: br=cv2.multiply(br,cv2.merge([cv2.LUT(cv2.cvtColor(q,40)[...,1],LT)]*3),scale=1/255)
    return cv2.add(im,cv2.resize(cv2.addWeighted(cv2.GaussianBlur(br,(0,0),4),a,cv2.GaussianBlur(br,(0,0),18),b,0),(W,H),interpolation=1))
def fin(im,g,sharp=.3): im=cv2.addWeighted(im,1+sharp,cv2.GaussianBlur(im,(0,0),1.3),-sharp,0); return cv2.subtract(cv2.add(im,cv2.subtract(g,HF)),cv2.subtract(HF,g))
def fogtab(h,ramp,p,mx): return (np.clip((h-np.arange(h))/ramp,0,1)**p*mx).astype(np.float32)[:,None,None]
def fog(im,tab,col,a=1.): h=len(tab); im[:h]=(im[:h]*(1-tab*a)+np.array(col,np.float32)*tab*a).astype(np.uint8)
def main(argv,frame,TOT,rate=30):
    if argv[1]=='s':
        for v in map(int,argv[2].split(',')): cv2.imwrite(f'o_{v:04d}.jpg',frame(v),[1,93])
        return
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(rate),'-i','-','-i','snd.wav','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','19','-maxrate','16M','-bufsize','24M','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',argv[1]],stdin=subprocess.PIPE)
    for v in range(TOT): p.stdin.write(cv2.cvtColor(frame(v),4).tobytes())
    p.stdin.close(); p.wait(); print('ok',p.returncode)
