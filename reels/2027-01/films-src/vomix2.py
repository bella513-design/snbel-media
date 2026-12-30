# usage: vomix2.py film.mp4 out.mp4 plan.json   plan: [[id,start,a,b,pause_max],...]  — cuts at quiet points only, never stretches or compresses the voice
import sys,json,subprocess,numpy as np
SR=48000; VO='/home/claude/worlds/vo/'
def dec(p,ch=1,af=None): x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],stdout=subprocess.PIPE,check=True).stdout,np.float32).copy(); return x if ch==1 else x.reshape(-1,2)
H=240; import os; MF=f'/tmp/m{os.getpid()}.f32'
def env(x): n=len(x)//H; return np.sqrt((x[:n*H].reshape(n,H)**2).mean(1))
def snap(e,t,w=.07):
    k=int(t*SR/H); r=int(w*SR/H); a=max(0,k-r); b=min(len(e),k+r+1); return a+int(np.argmin(e[a:b]))
def clip(i,a,b,pm,w=.07):
    x=dec(f'{VO}v{i}.mp3',1,'highpass=f=70'); ref=np.sqrt((x[np.abs(x)>.02]**2).mean()); e=env(x); ka=0 if a<=0 else snap(e,a,w); kb=len(e) if b>=len(e)*H/SR else snap(e,b,w); th=e.max()*.018; on=np.where(e[ka:kb]>th)[0]; ka,kb=max(ka,ka+on[0]-6),min(kb,ka+on[-1]+14); keep=[]; run=0
    for k in range(ka,kb): run=run+1 if e[k]<th else 0; keep.append(k) if run*H/SR<=pm else None
    y=np.concatenate([x[k*H:(k+1)*H] for k in keep]); f=int(.012*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); return y/ref*.13
def main(film,out,plan):
    st=dec(film,2); N=len(st); v=np.zeros(N+SR*3,np.float32); end=0
    for i,t,a,b,pm,*w in plan:
        y=clip(i,a,b,pm,*w); k=int(t*SR); v[k:k+len(y)]+=y; print(f'v{i} {t:.2f}->{t+len(y)/SR:.2f}'+('  OVERLAP' if t<end-.02 else '')+('  PAST END' if t+len(y)/SR>N/SR else '')); end=t+len(y)/SR
    v=v[:N]; e=env(v); g=np.ones(len(e)); s=1.; la=int(.06*SR/H)
    for k in range(len(e)): tg=.30 if e[k:k+la+1].max()>.01 else 1.; s+=(tg-s)*(.10 if tg<s else .010); g[k]=s
    g=np.interp(np.arange(N),np.arange(len(g))*H,g).astype(np.float32); mix=np.clip(st*g[:,None]*.8+v[:,None]*1.55,-1.4,1.4).astype(np.float32); mix.tofile(MF)
    subprocess.run(['ffmpeg','-y','-v','error','-i',film,'-f','f32le','-ar',str(SR),'-ac','2','-i',MF,'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar',str(SR),'-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True); print('ok',round(N/SR,2))
if __name__=='__main__': main(sys.argv[1],sys.argv[2],json.load(open(sys.argv[3])))
