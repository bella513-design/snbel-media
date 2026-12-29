# make(spec,D,FX,out) : bed in one of five approved styles + synced effects. spec: style,bpm,root,mode,prog,seed,sec=[(t0,t1,kind)]  kind: intro soft full break drop end
import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
MODES=dict(maj=[0,2,4,5,7,9,11],min=[0,2,3,5,7,8,10],dor=[0,2,3,5,7,9,10],bay=[0,1.5,3,5,7,8,10],hij=[0,1,4,5,7,8,10],mix=[0,2,4,5,7,9,10],phr=[0,1,3,5,7,8,10])
def make(S,D,FX,out='snd.wav'):
    r=np.random.default_rng(S.get('seed',1)); b=60/S['bpm']; N=int((D+3)*SR); dr=np.zeros(N); mu=np.zeros(N); fx=np.zeros(N); tt=lambda d:t_(max(8,int(d*SR))); st=S['style']; root=S['root']
    def deg(k,mode=None,o=0): m=MODES[mode or S['mode']]; return root+m[k%7]+12*(k//7)+12*o
    def chord(k,mode=None,n=3): return [deg(k+2*i,mode) for i in range(n)]
    P=S.get('prog',[0,3,4,0])
    def put(B,x,t):
        if 0<=t<D+2: add(B,x,t)
    # ---- instruments
    def nz(d,lo,hi,sh): n=max(16,int(d*SR)); return bp(r.standard_normal(n),lo,hi)*sh(np.linspace(0,1,n))
    def dum(v,f=84): t=tt(.42); return v*(np.sin(2*np.pi*(f*t+48*(1-np.exp(-t*30))/30))*np.exp(-t*8.5)+.25*lowp(r.standard_normal(len(t)),700)*np.exp(-t*40))
    def tk(v,f=1550): t=tt(.12); return v*(bp(r.standard_normal(len(t)),f,9500)*np.exp(-t*62)+.6*np.sin(2*np.pi*f*.62*t)*np.exp(-t*75))
    def rq(v): t=tt(.16); return v*bp(r.standard_normal(len(t)),5800,14500)*np.exp(-t*27)*(1+.5*np.sin(2*np.pi*31*t))
    def oud(m,d,v): s=int(r.integers(1e6)); return pluck(m,d,v,seed=s)+pluck(m+.06,d,v*.7,seed=s+77)
    def wind(m,d,v,air=.2,vib=.007): t=tt(d); f=note(m)*(1+vib*np.sin(2*np.pi*5.1*t)*np.clip((t-.18)/.3,0,1)); ph=2*np.pi*np.cumsum(f)/SR; e=np.clip(t/.07,0,1)*np.clip((d-t)/.12,0,1); return v*e*(np.sin(ph)+.25*np.sin(2*ph)+.08*np.sin(3*ph)+air*bp(r.standard_normal(len(t)),note(m)*.85,note(m)*2.6))
    def mal(m,d,v): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*20)+.10*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*48))
    def gls(m,v,d=.9): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*8)+.5*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*14)+.25*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*26))
    def sq(m,d,v,c): x=lowp(saw(m,d,v),c); t=np.arange(len(x))/SR; return x*np.clip(t/.004,0,1)*np.exp(-t*3/d)
    def ld(m,d,v): t=tt(d); f=note(m)*(1+.006*np.sin(2*np.pi*5.6*t)*np.clip(t/.25,0,1)); ph=2*np.pi*np.cumsum(f)/SR; return v*(np.sin(ph)+.45*np.sin(2*ph)+.25*np.sin(3*ph)+.3*np.sin(ph*1.004))*np.clip(t/.012,0,1)*np.exp(-t*(1.1/d))*np.clip((d-t)/.03,0,1)
    def tom(v,f=70): t=tt(.9); return v*(np.sin(2*np.pi*(f*t+60*(1-np.exp(-t*18))/18))*np.exp(-t*4.2)+.35*lowp(r.standard_normal(len(t)),900)*np.exp(-t*22))
    def brs(ms,d,v,c=1400): t=tt(d); x=sum(saw(m,d,.5,.10,3)[:len(t)] for m in ms)/len(ms); e=np.clip(t/.06,0,1)*np.clip((d-t)/.2,0,1); return v*lowp(x,c)*e
    # ---- one motif, reused and answered (so every film has its own tune)
    RH=[[0,.5,1,2,2.5,3],[0,.75,1.5,2,3],[0,.5,1,1.5,2,3],[0,1,1.5,2,2.5,3,3.5],[0,.5,1.5,2,2.5,3.5]]; R1=RH[int(r.integers(5))]; R2=RH[int(r.integers(5))]
    def cont(n,s): 
        k=s; o=[]
        for i in range(n): o.append(k); k+=int(r.choice([-2,-1,-1,1,1,2])); k=max(1,min(10,k))
        return o
    M1=cont(len(R1),int(r.choice([4,7]))); M2=cont(len(R2),int(r.choice([5,7]))); M2[-1]=0 if st=='maqsum' else 2
    lastd=lambda R,i:(R[i+1]-R[i] if i+1<len(R) else 4-R[i])
    def lead(t0,beats,f,mode=None,every=2,o=1):
        for bar in range(int(np.ceil(beats/4))):
            if every==2 and bar%4==3: continue
            R,M=(R1,M1) if bar%2==0 else (R2,M2); sh=P[bar%len(P)] if st in('future','synthwave') else 0
            for i,q in enumerate(R):
                if bar*4+q<beats-.2: f(deg(M[i]+(sh if abs(sh)<3 else 0),mode,o),min(1.6,lastd(R,i))*b,t0+(bar*4+q)*b)
    # ---- styles : drums(t,beats,e) harm(t,beats,e)
    def drums(t0,beats,e,cl=True):
        for q in range(int(beats)):
            t=t0+q*b; k=q%4
            if st=='maqsum':
                if k==0: put(dr,dum(.82*e),t); put(dr,tk(.28*e),t+b/2)
                if k==1: put(dr,tk(.28*e),t+b/2); put(dr,tk(.11*e,2100),t+b*.75)
                if k==2: put(dr,dum(.72*e),t)
                if k==3: put(dr,tk(.32*e),t); put(dr,tk(.12*e,2300),t+b*.5); put(dr,tk(.13*e,2300),t+b*.75)
                for s in range(4): put(dr,rq((.07 if s%2 else .042)*e),t+s*b/4)
                if cl: put(dr,.5*kick(120,46,.28,.55*e,.08),t); (put(dr,clap(.13*e,r),t) if k in(1,3) else None)
            elif st=='afro':
                if cl: put(dr,kick(130,47,.30,.80*e,.12),t)
                put(dr,hat(.075*e,.06,r,open_=True)*.5,t+b/2); (put(dr,clap(.22*e,r),t) if q%2 else None)
                for s in range(4): put(dr,shaker((.05+.035*(s==2))*e,r),t+s*b/4)
                for s,f in ([(3,330)] if k==0 else [(2,240),(3,250)] if k==1 else [(1,330),(3,300)] if k==2 else [(2,280)]): put(dr,conga(f,.22*e),t+s*b/4)
            elif st=='synthwave':
                put(dr,kick(140,46,.26,.85*e,.2),t)
                for s in range(2): put(dr,hat(.05*e,.03,r),t+b/4+s*b/2)
                if q%2 and cl: put(dr,reverb(snare(.40*e,.30,195,r),1.0,.5,q),t)
            elif st=='future':
                if k==0: put(dr,kick(125,45,.38,.9*e,.12),t)
                if k==1 and cl: put(dr,kick(125,45,.30,.55*e,.08),t+b*.75)
                if k==2: put(dr,snare(.34*e,.24,185,r),t); put(dr,clap(.18*e,r),t)
                for s in range(4): put(dr,hat(.05*e*(1.4 if s==2 else 1),.03,r),t+s*b/4)
                if k==3 and cl: [put(dr,hat(.045*e,.02,r),t+b*.5+j*b/12) for j in range(6)]
            else:
                if k==0: put(dr,tom(.95*e,62),t)
                if k==2: put(dr,tom(.65*e,78),t)
                if k==3 and cl: put(dr,tom(.5*e,92),t+b/2)
                for s in range(4): put(dr,tk((.10 if s else .16)*e,1200),t+s*b/4)
                if q%8==7 and cl: [put(dr,tom((.3+.1*j)*e,80+8*j),t+j*b/4) for j in range(4)]
    def harm(t0,beats,e,mode=None,cut=1.):
        for i in range(int(np.ceil(beats/2))):
            t=t0+i*2*b; k=P[(i//(2 if st in('maqsum','trailer','synthwave') else 1))%len(P)]; c=chord(k,mode); lo=c[0]-12
            while lo>50: lo-=12
            if st=='maqsum':
                if i%2==0: put(mu,pad(c,4*b*.98,.062*e,1500*cut),t)
                put(mu,pluck(lo,1.0,.36*e,seed=int(r.integers(1e6))),t); put(mu,pluck(lo+7,.8,.22*e,seed=int(r.integers(1e6))),t+1.5*b)
            elif st=='afro':
                put(mu,pad([x+12 for x in c],2*b*1.12,.050*e,2200*cut),t)
                for s in (0,1.5,2.5,3.5): put(mu,logdrum(lo+12 if lo<40 else lo,.42,.32*e),t+s*b/2)
                for s in (1,3): [put(mu,pluck(x+12,.35,.055*e,seed=int(r.integers(1e6))),t+s*b/2) for x in c]
            elif st=='synthwave':
                for q in range(4): put(mu,sq(lo+(12 if q%2 else 0),b/2*.92,.21*e,850*cut),t+q*b/2)
                a=c+[c[0]+12]; [put(mu,sq(a[s%4]+12,b/4*.85,.080*e,4200*cut),t+s*b/4) for s in range(8)]
                if i%2==0: put(mu,pad([x+12 for x in c],4*b,.10*e,2600*cut),t)
            elif st=='future':
                m=[x+12 for x in chord(k,mode,4)]
                for q,d in ((0,.70),(.75,.42),(1.25,.62)): put(mu,brs(m,d*b*1.05,.21*e,2800*cut),t+q*b)
                put(mu,bass(lo,2*b*.95,.30*e,'sine'),t)
            else:
                if i%2==0: put(mu,brs([lo,lo+12]+c,4*b*.96,.20*e,1100*cut),t)
                for q in range(8): put(mu,pluck(c[[0,2,1,2][q%4]]+12,.30,.13*e,seed=int(r.integers(1e6))),t+q*b/4)
    vox={'maqsum':lambda m,d,t:put(mu,oud(m-12 if m>76 else m,max(.8,d),.27),t),'afro':lambda m,d,t:(put(mu,wind(m,d,.045,.05,.008),t),put(mu,mal(m-12,.6,.13),t)),'synthwave':lambda m,d,t:put(mu,ld(m,d,.12),t),'future':lambda m,d,t:(put(mu,wind(m,d,.105,.22,.004),t),put(mu,gls(m+12,.032),t)),'trailer':lambda m,d,t:(put(mu,brs([m-12,m],max(.3,d),.13,1900),t),put(mu,mal(m,.8,.05),t))}[st]
    alt='hij' if S['mode'] in('bay','min','dor','phr') else 'min'
    for t0,t1,kind in S['sec']:
        n=int(round((t1-t0)/b))
        if kind=='intro': put(mu,pad(chord(0),t1-t0+.3,.085,1300),t0); lead(t0,max(4,n),lambda m,d,t:vox(m,d,t),None,1); put(dr,dum(.35),t0); [put(dr,rq(.05),t0+q*b/2) for q in range(2*n)]
        elif kind=='soft': drums(t0,n,.62,False); harm(t0,n,.75,None,.7); lead(t0,n,vox)
        elif kind=='full': drums(t0,n,1.); harm(t0,n,1.); lead(t0,n,vox)
        elif kind=='drop': put(dr,kick(120,42,.6,1.,.2),t0); drums(t0,n,1.08); harm(t0,n,1.08); lead(t0,n,vox,None,1); [put(mu,.55*wind(deg(M1[i%len(M1)],None,1),b*1.8,.06),t0+i*2*b) for i in range(n//2)]
        elif kind=='break':
            put(mu,pad([deg(0)-12,deg(4)-12,deg(0)],t1-t0+.3,.15,620),t0); put(mu,pad(chord(0,alt),t1-t0,.05,1300),t0+.3)
            for q in range(n): put(dr,dum(.32+.05*min(q,6)),t0+q*b); put(dr,dum(.15),t0+q*b+.2)
            for i in range(8): put(dr,tk(.05+.022*i,2300),t1-.60+.075*i)
            for i in range(max(1,n//3)): put(mu,wind(deg([0,1,0,4][i%4],alt),b*2.2,.055),t0+i*3*b)
        elif kind=='dark':
            for q in range(n):
                t=t0+q*b
                if q%4==0: put(dr,dum(.95),t)
                if q%4==2: put(dr,tk(.30),t); put(dr,clap(.16,r),t)
                for s in range(4): put(dr,rq(.05 if s%2 else .03),t+s*b/4)
            put(mu,pad(chord(0,alt),t1-t0+.2,.085,1200),t0); lead(t0,n,lambda m,d,t:(put(mu,wind(m,d,.085),t),put(mu,.5*oud(m-12,1.1,.24),t)),alt,1)
            for i in range(n//2): put(mu,pluck(deg(0,alt)-24 if deg(0)-24>33 else deg(0)-12,1.1,.40,seed=int(r.integers(1e6))),t0+i*2*b)
        elif kind=='end': put(mu,pad(chord(0),t1-t0+.6,.09,1600),t0); lead(t0,min(4,n),vox,None,1); put(dr,dum(.7),t0); put(mu,pluck(deg(0)-24 if deg(0)-24>33 else deg(0)-12,1.6,.36,seed=9),t0)
    # ---- effects
    hump=lambda x:np.sin(np.pi*x)**1.4; fall=lambda x:np.clip(x*30,0,1)*(1-x)**2; rise=lambda x:x**2.2*np.clip((1-x)*25,0,1)
    def ding(m,v,d=1.1): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.4*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*8))
    def pop(f,v): t=tt(.11); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*30)
    def tick(f,v): t=tt(.03); return v*np.sin(2*np.pi*f*t)*np.exp(-t*180)
    def coin(v,f=3100): t=tt(.5); return v*sum(a*np.sin(2*np.pi*f*q*t)*np.exp(-t*k) for q,a,k in ((1,1,11),(1.51,.6,14),(2.27,.4,20),(3.1,.25,28)))
    def thud(v,f=130): t=tt(.2); return v*(np.sin(2*np.pi*(f*t+40*(1-np.exp(-t*50))/50))*np.exp(-t*24)+.5*bp(r.standard_normal(len(t)),700,4200)*np.exp(-t*70))
    def slide(v,d=.42): return v*nz(d,1500,8500,lambda x:np.clip(x*12,0,1)*(1-x)**1.3*(.65+.35*np.abs(np.sin(x*46))))
    def boom(v): t=tt(1.2); return v*(np.sin(2*np.pi*(46*t+20*(1-np.exp(-t*20))/20))*np.exp(-t*4)+.22*lowp(r.standard_normal(len(t)),2200)*np.exp(-t*15))
    top=deg(0)
    while top<74: top+=12
    for e in FX:
        t,k=e[0],e[1]; a=e[2] if len(e)>2 else 1.; d=e[3] if len(e)>3 else None
        if k=='pop': put(fx,pop(520*2**((int(t*10)%7)/12),.18*a),t)
        elif k=='slide': put(fx,slide(.38*a,d or .42),t); put(fx,thud(.18*a),t+.30)
        elif k=='whoosh': put(fx,.27*a*nz(d or .7,500,5400,hump),t)
        elif k=='rise': put(fx,.20*a*nz(d or .8,900,9000,rise),t)
        elif k=='thud': put(fx,thud(.34*a),t)
        elif k=='boom': put(fx,boom(.52*a),t)
        elif k=='count': n=int((d or .7)*32); [put(fx,tick(1300+55*i,.055*a*(1-.4*i/n)),t+(d or .7)*(1-(1-i/n)**.42)) for i in range(n)]; put(fx,ding(top+7,.05*a),t+(d or .7)*.96)
        elif k=='ding': [put(fx,ding(top+x,.052*a),t+.05*i) for i,x in enumerate((0,4,7))]
        elif k=='coins': [put(fx,coin(.055*a,2700+130*i),t+.12*i) for i in range(int(d or 5))]
        elif k=='notes': [(put(fx,thud(.22*a),t+.14*i),put(fx,slide(.10*a,.16),t-.08+.14*i)) for i in range(int(d or 4))]
        elif k=='click': put(fx,tick(900,.25*a),t); put(fx,tick(2400,.12*a),t+.015); put(fx,thud(.12*a,220),t)
        elif k=='bell': [put(fx,ding(m,v*a,.9),t+.14*j) for j in (0,1) for m,v in ((91,.06),(96,.04),(103,.02))]
        elif k=='shine': [put(fx,ding(top+x,.030*a,1.6),t+.10*i) for i,x in enumerate((0,2,4,7,12))]
        elif k=='stamp': put(fx,thud(.55*a,90),t); put(fx,.3*a*nz(.12,400,3000,fall),t)
        elif k=='tick': [put(fx,tick(1500 if i%2 else 1200,.06*a),t+i*(d or .25)) for i in range(int(e[4]) if len(e)>4 else 8)]
        elif k=='motor': x=tt(d or 1.); put(fx,.06*a*lowp(np.sign(np.sin(2*np.pi*np.cumsum(70+30*np.sin(np.pi*x/x[-1]))/SR)),700)*np.sin(np.pi*x/x[-1])**.5,t)
    kd=np.ones(N)
    if st in('afro','future','synthwave'):
        for t0,t1,kind in S['sec']:
            if kind in('full','drop'):
                for q in range(int((t1-t0)/b)):
                    if st!='future' or q%2==0: a=int((t0+q*b)*SR); n_=min(int(.21*SR),N-a); kd[a:a+n_]=np.minimum(kd[a:a+n_],np.linspace(.58,1,int(.21*SR))[:n_])
    x=reverb(dr,.8,.10,3)*.88+reverb(mu,1.5,.23,5)*1.05*kd+reverb(fx,1.2,.18,9)
    n=int(D*SR); tail=x[n:n+int(.5*SR)].copy(); x=x[:n]; x[:len(tail)]+=tail*np.linspace(.8,0,len(tail)); x=np.tanh(x/np.percentile(np.abs(x),99.6)*.88)*.93
    wavfile.write(out,SR,(np.stack([x,.9*x+.1*np.roll(x,290)],1)*32767).astype(np.int16)); print('snd',len(x)/SR)
if __name__=='__main__':
    for i,(st,mode,root,bpm) in enumerate((('maqsum','bay',62,104),('afro','mix',60,110),('synthwave','min',57,100),('future','maj',53,98),('trailer','phr',62,96))): make(dict(style=st,mode=mode,root=root,bpm=bpm,seed=5+i,prog=[0,5,3,4],sec=[(0,2.4,'intro'),(2.4,8,'full'),(8,10,'break'),(10,14,'drop'),(14,16,'end')]),16,[(2,'pop'),(2.4,'slide'),(3,'count'),(10,'boom')],f'/tmp/mu_{st}.wav')
