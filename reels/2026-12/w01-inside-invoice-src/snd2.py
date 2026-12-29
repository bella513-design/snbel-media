import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
D=616/30; A0=11.05; r=np.random.default_rng(12); N=int((D+1.5)*SR); dr=np.zeros(N); mu=np.zeros(N); fx=np.zeros(N); b=.5
ch=[[57,60,64],[53,57,60],[55,59,62],[52,55,59]]
def mallet(m,d=.5,v=.2): n=int(d*SR); t=t_(n); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*22)+.12*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*50))
# intro 0-1: soft pulse; drop at 1.0; full groove 1.0-10.5; break 10.5-11; groove; reverse out
for i in range(41):
    t=i*b; sec='in' if t<1 else 'br' if (10<=t<10.95 or 17.4<=t<17.95) else 'out' if t>=18.5 else 'full'; bar=int((t-1)//2)%4 if t>=1 else 0; c=ch[bar]
    if sec!='br': add(dr,kick(135,48,.30,.8 if sec=='full' else .5,.12),t)
    if sec in('full','out'): add(dr,hat(.09,.06,r,open_=True)*.5,t+b/2)
    if sec=='full' and i%2==1: add(dr,clap(.26,r),t)
    for s in range(4): add(dr,shaker((.05+.035*(s==2))*(1 if sec!='in' else .6),r),t+s*b/4)
    if sec in('full','out'):
        for s,f in ([(3,330)] if i%4==0 else [(2,240),(3,240)] if i%4==1 else [(3,330)] if i%4==2 else [(2,280)]): add(dr,conga(f,.24),t+s*b/4)
        for s,m in ([(0,c[0]-12),(3,c[0]-12)] if i%2==0 else [(0,c[1]-12),(3,c[0]-5)]): add(mu,logdrum(m,.45,.36),t+s*b/4)
        for s in (2,): [add(mu,pluck(m+12,.35,.07,seed=i),t+s*b/4) for m in c]
mel=[76,None,79,76,None,74,72,None, 72,None,76,72,None,69,67,None, 74,None,79,74,None,71,67,None, 71,None,76,71,None,74,76,79]
for k in range(int((18.0-1)/.25)):
    m=mel[k%32]
    if m and not(9.0<=k*.25<10) and not(16.4<=k*.25<17): add(mu,mallet(m,.5,.13 if k*.25<8 else .16),1+k*.25); add(mu,mallet(m-12,.4,.05),1+k*.25)
for k,t in enumerate((0,.5)): [add(mu,mallet(m+12,.8,.08),t) for m in ch[0]]
for c_,t in ((ch[0],1.0),(ch[2],8.5),(ch[0],11.0),(ch[2],13.0),(ch[3],15.0),(ch[0],18.0)): add(mu,pad([m+12 for m in c_],2.2,.10,2600),t)
# fx
def sweep(d,f0,f1,v,rev=False):
    n=int(d*SR); x=r.standard_normal(n); out=np.zeros(n); B_=16; L=n//B_
    for q in range(B_):
        fc=f0*(f1/f0)**(q/(B_-1)); seg=bp(x,fc*.7,min(fc*1.4,20000)); w=np.clip(1-np.abs(np.arange(n)-(q+.5)*L)/L,0,1); out+=seg*w
    e=np.linspace(0,1,n)**2 if rev else np.sin(np.linspace(0,np.pi,n))**1.5; return v*out*e/np.abs(out).max()
def impact(v=.8,f=55): n=int(1.1*SR); t=t_(n); return v*(np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*22))/22*2))*np.exp(-t*5)+.25*lowp(r.standard_normal(n),2500)*np.exp(-t*16))
def tick(f=2200,v=.12): n=int(.03*SR); t=t_(n); return v*np.sin(2*np.pi*f*t)*np.exp(-t*180)
def pop(f=700,v=.2): n=int(.12*SR); t=t_(n); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*30)
def glassy(ms,v=.1): x=np.zeros(int(1.6*SR)); [add(x,v*np.sin(2*np.pi*note(m)*t_(int(1.2*SR)))*np.exp(-t_(int(1.2*SR))*4.5),k*.05) for k,m in enumerate(ms)]; return x
def paper(v=.25): n=int(.28*SR); return v*bp(r.standard_normal(n),1800,9000)*np.abs(np.sin(np.linspace(0,9,n)))**2*np.linspace(1,0,n)
add(fx,sweep(.95,300,5000,.45,True),.05); add(fx,impact(.75),.98); add(fx,paper(.3),1.0)
for i,t in enumerate((1.04,1.08,1.12,1.16,1.22)): add(fx,pop(420+90*i,.10),t+.12)
for t in (2.45,3.95,5.45,6.95,8.45,10.42): add(fx,sweep(.6,700,3800,.30),t)
add(fx,paper(.22),3.0)
for t0 in (4.35,5.95,7.4):
    for k in range(20): add(fx,tick(1500+60*k,.055*(1-k/40)),t0+.75*(1-(1-k/20)**.5))
add(fx,glassy((76,79,84),.055),5.05); 
for k in range(7): add(fx,pop(380+75*k,.17),5.74+.07*k)
add(fx,glassy((79,84,88),.05),6.68); add(fx,glassy((81,84,88),.05),8.1); add(fx,impact(.45,65),9.02); add(fx,glassy((72,76,79,84,88),.075),9.05)
add(fx,sweep(.55,300,6000,.4,True),10.45); add(fx,impact(.55),11.0); add(fx,sweep(1.4,4200,350,.28),18.55); add(fx,impact(.35,60),19.62); add(fx,tick(900,.25),19.66); add(fx,paper(.2),19.5)
for k,q in enumerate((1.75,2.15,2.5,2.8,3.08,3.33,3.56,3.78)): add(fx,sweep(.4,900,4200,.12),A0+q-.36); add(fx,paper(.34),A0+q-.02); add(fx,impact(.26+.02*k,70+4*k),A0+q); [add(fx,pop(420+45*k+110*j,.10),A0+q+.06*j) for j in range(1,4)]
for k in range(46): add(fx,tick(1400+28*k,.045),A0+1.55+2.35*(k/46)**.8)
add(fx,glassy((76,79,84,88),.075),A0+4.0); add(fx,glassy((79,84,88,91),.055),A0+4.55)
for k in range(8): add(fx,paper(.16),A0+5.95+.05*k)
add(fx,sweep(.75,400,6000,.42,True),A0+6.0); add(fx,impact(.6),A0+6.95)
kd=np.ones(N)
for i in range(41):
    a=int(i*b*SR); n=int(.22*SR); kd[a:a+n]=np.minimum(kd[a:a+n],np.linspace(.55,1,n)[:len(kd[a:a+n])])
x=dr*.8+reverb(mu,1.4,.22,5)*1.0*kd+reverb(fx,1.2,.16,9)*.95
n=int(D*SR); tail=x[n:n+int(.6*SR)].copy(); x=x[:n]; x[:len(tail)]+=tail*np.linspace(1,0,len(tail))
x=np.tanh(x/np.percentile(np.abs(x),99.7)*.85)*.92; wavfile.write('snd.wav',SR,(np.stack([x,.92*x+.08*np.roll(x,260)],1)*32767).astype(np.int16)); print(len(x)/SR)
