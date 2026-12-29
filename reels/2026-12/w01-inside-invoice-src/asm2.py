import cv2,numpy as np,os,subprocess,sys,math
F='fin'; W,H=1080,1920; TOT=406+210; NA=210; rng=np.random.default_rng(2)
def rd(i): return cv2.imread(f'{F}/{i:04d}.jpg')
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy,xx=np.mgrid[0:1280,0:720].astype(np.float32)
def mid(i):
    a,b=rd(i-1),rd(i+1); ga,gb=[cv2.cvtColor(q,6) for q in (a,b)]; f=dis.calc(ga,gb,None); g=dis.calc(gb,ga,None)
    A=cv2.remap(a,xx-f[...,0]*.5,yy-f[...,1]*.5,1,borderMode=1); B=cv2.remap(b,xx-g[...,0]*.5,yy-g[...,1]*.5,1,borderMode=1); return cv2.addWeighted(A,.5,B,.5,0)
def src(i): return rd(i) if os.path.exists(f'{F}/{i:04d}.jpg') else mid(i)
def rgba(p): m=cv2.imread(p,-1); return m
def over(im,l,x,y,al=1.,sc=1.):
    if al<=.003: return
    if sc!=1:
        h,w=l.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),0,sc); l=cv2.warpAffine(l,M,(w,h),flags=1)
    a=cv2.boundingRect(l[...,3]); X,Y,w,h=a
    if w==0: return
    l=l[Y:Y+h,X:X+w]; x0,y0=int(round(x))+X,int(round(y))+Y; cy=max(0,-y0); l=l[cy:]; y0+=cy; h=min(l.shape[0],H-y0)
    if h<=0: return
    l=l[:h]; k=l[...,3:].astype(np.float32)/255*al; r=im[y0:y0+h,x0:x0+w]; r[:]=(r*(1-k)+l[...,:3]*k).astype(np.uint8)
title=rgba('title.png'); hd=title.copy(); hd[:1700]=0; title[1700:]=0
CAP=[(rgba(f'cap/{i}a.png'),rgba(f'cap/{i}b.png')) for i in range(5)]; CT=[(2.72,3.98),(4.22,5.48),(5.72,6.98),(7.22,8.48),(8.72,10.45)]
SY=1700; SC=cv2.merge([np.repeat((255*(1-.80*np.clip((np.arange(H-SY)/90.),0,1)**1.5)).astype(np.uint8)[:,None],W,1)]*3)
sat=1.05
grain=[cv2.resize(np.clip(rng.normal(128,3.6,(H//2,W//2)),0,255).astype(np.uint8),(W,H),interpolation=1) for _ in range(6)]; grain=[cv2.merge([g]*3) for g in grain]
LT=np.clip((np.arange(256)-70)*3.2,0,255).astype(np.uint8)
cl=lambda x:max(0.,min(1.,x)); eo=lambda x:1-(1-cl(x))**3; bk=lambda x:1+2.4*(cl(x)-1)**3+1.4*(cl(x)-1)**2
CAP2=[(rgba(f'cap2/{i}a.png'),rgba(f'cap2/{i}b.png')) for i in range(27)]; TLAND=[1.75,2.15,2.5,2.8,3.08,3.33,3.56,3.78]
def frame(V):
    act=332<=V<332+NA; a_=(V-331)/30; v=V if V<332 else 331 if act else V-NA
    i=v if v<=344 else 60-(v-345); t=v/30; im=cv2.resize(cv2.imread(f'act/{V-332:04d}.jpg') if act else src(i),(W,H),interpolation=cv2.INTER_LANCZOS4)
    oy=46*math.sin(math.pi*cl((i-31)/24))**1.2
    if oy>.5: im=cv2.warpAffine(im,np.float32([[1,0,0],[0,1,oy]]),(W,H),flags=1,borderMode=4)
    sm=cv2.resize(im,(W//4,H//4),interpolation=3); hsv=cv2.cvtColor(sm,40); mk=cv2.LUT(hsv[...,1],LT); br=cv2.multiply(cv2.subtract(sm,(80,80,80,0)),cv2.merge([mk]*3),scale=1/255); bl=cv2.addWeighted(cv2.GaussianBlur(br,(0,0),5),.32,cv2.GaussianBlur(br,(0,0),20),.38,0); im=cv2.add(im,cv2.resize(bl,(W,H),interpolation=1))
    g=cv2.cvtColor(cv2.cvtColor(im,6),8); im=cv2.addWeighted(im,sat,g,1-sat,0)
    so=cv2.GaussianBlur(im,(0,0),1.3); im=cv2.addWeighted(im,1.35,so,-.35,0)
    im=cv2.add(cv2.subtract(im,cv2.subtract((128,)*3+(0,) if False else np.full_like(im,128),grain[V%6])),cv2.subtract(grain[V%6],np.full_like(im,128)))
    im[SY:]=cv2.multiply(im[SY:],SC,scale=1/255)
    if t<2.6: q=cl((t-2.3)/.25); over(im,title,0,-60*q*q,1-q)
    if t>11.1: q=bk((t-11.1)/.35); over(im,title,0,-50*(1-q),cl((t-11.1)/.2))
    over(im,hd,0,0)
    for (a,b),(t0,t1) in zip(CAP,CT):
        if t0<=t<t1:
            q=1-cl((t-(t1-.16))/.16); over(im,a,0,62-30*(1-eo((t-t0)/.25))-40*(1-q),eo((t-t0)/.2)*q); u=(t-t0-.10)/.32
            if u>0: over(im,b,0,142-40*(1-q),cl(u*2.2)*q,.72+.28*bk(u))
    if act:
        for (l1,l2),t0,t1 in ((CAP2[0],.12,1.42),(CAP2[1],4.35,6.12)):
            if t0<=a_<t1:
                q=1-cl((a_-(t1-.16))/.16); over(im,l1,0,62-30*(1-eo((a_-t0)/.25))-40*(1-q),eo((a_-t0)/.2)*q); u=(a_-t0-.10)/.32
                if u>0: over(im,l2,0,142-40*(1-q),cl(u*2.2)*q,.72+.28*bk(u))
        if 1.5<=a_<4.28:
            q=1-cl((a_-4.12)/.16); j=int(round(24*cl((a_-1.55)/2.35))); l1,l2=CAP2[2+j]; e=1+.13*max([math.exp(-(a_-k)*10) for k in TLAND if a_>=k] or [0]); over(im,l1,0,62-40*(1-q),eo((a_-1.5)/.2)*q); over(im,l2,0,150-40*(1-q),cl((a_-1.5)/.12)*q,e)
    return im
if __name__=='__main__':
    if sys.argv[1]=='s':
        for v in map(int,sys.argv[2].split(',')): cv2.imwrite(f'o_{v:04d}.jpg',frame(v),[1,93])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','snd.wav','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','19','-maxrate','16M','-bufsize','24M','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
        for v in range(TOT): p.stdin.write(cv2.cvtColor(frame(v),4).tobytes())
        p.stdin.close(); p.wait(); print('ok',p.returncode)
