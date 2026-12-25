import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
B=.6; BAR=2.4; OFF=1.55; D=31.8; N=int((D+2)*SR); r=np.random.default_rng(12); dr=np.zeros(N); mu=np.zeros(N); fx=np.zeros(N); tt=lambda d:t_(int(d*SR))
A=[2.3,6.35,8.75,11.15,13.6,15.95]; P0,P1,P2=21.2,22.4,25
def sq(m,d,v,c=2400): return lowp(saw(m,d,v),c)*env(int(d*SR),.004,d,3)
def lead(m,d,v): t=tt(d); f=note(m)*(1+.006*np.sin(2*np.pi*5.2*t)*np.clip(t/.3,0,1)); ph=2*np.pi*np.cumsum(f)/SR; return v*(np.sin(ph)+.42*np.sin(2*ph)+.22*np.sin(3*ph)+.3*np.sin(ph*1.004))*np.clip(t/.015,0,1)*np.exp(-t*(1.0/d))*np.clip((d-t)/.05,0,1)
prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
# bars start at OFF ; layer count grows with every department
LV={0:1,1:2,2:3,3:4,4:5,5:6,6:7,7:1.5,8:4,9:5,10:4,11:7,12:0}
add(mu,pad([57,60,64,69],1.7,.13,1700),0); [add(mu,sq(m+12,.3,.06,3000),.1+k*.3) for k,m in enumerate((57,60,64,69,72))]
for b in range(13):
    t0=OFF+b*BAR+(.6 if b>7 else 0); ch=prog[b%4] if b<11 else [[53,57,60],[57,60,64]][b-11]; L=LV[b]
    if L==0: continue
    add(mu,pad([m+12 for m in ch],BAR+(.65 if b==7 else .05),.05+.012*L,1200+260*L),t0)
    if L!=1.5:
        for q in range(4): add(dr,kick(132,45,.28,.80,.16),t0+q*B)
    else: add(dr,kick(120,42,.4,.6,.1),t0)
    if L>=2:
        for e in range(8): add(mu,sq(ch[0]-12+(12 if e%2 else 0),B/2*.9,.19,800),t0+e*B/2)
    if L>=3:
        a=ch+[ch[0]+12]
        for s in range(16): add(mu,sq(a[s%4]+12,B/4*.85,.070,3800),t0+s*B/4)
    if L>=4:
        for q in (1,3): add(dr,reverb(snare(.36,.30,190,r),1.1,.45,q),t0+q*B)
        for e in range(8): add(dr,hat(.05,.028,r),t0+e*B/2+B/4)
    if L>=5:
        for e in range(4): add(mu,sq(ch[e%3]+24,B*.8,.045,5200),t0+e*B+B/2)
mel={5:[(0,76,1),(1,74,.5),(1.5,72,1.5),(3,71,1)],6:[(0,76,1.5),(1.5,79,.5),(2,81,1),(3,79,1)],9:[(0,72,1.5),(1.5,74,.5),(2,76,2)],11:[(0,81,1),(1,79,.5),(1.5,76,1),(2.5,72,.5),(3,76,1)],12:[(0,81,1.3)]}
for b,L in mel.items():
    for q,m,d in L: add(mu,lead(m,d*B*1.05,.12),OFF+b*BAR+(.6 if b>7 else 0)+q*B)
# ---- effects
def sweep(d,f0,f1,v,up=None):
    n=int(d*SR); w=r.standard_normal(n); o=np.zeros(n); L=n/12
    for q in range(12): fc=f0*(f1/f0)**(q/11); o+=bp(w,fc*.7,min(fc*1.5,20000))*np.clip(1-np.abs(np.arange(n)-(q+.5)*L)/L,0,1)
    e=np.sin(np.linspace(0,np.pi,n))**1.4 if up is None else np.linspace(0,1,n)**2 if up else np.linspace(1,0,n)**2; return v*o*e/np.abs(o).max()
def thunk(v,f=120): t=tt(.22); return v*(np.sin(2*np.pi*(f*t+f*.5*(1-np.exp(-t*40))/40))*np.exp(-t*20)+.4*bp(r.standard_normal(len(t)),900,4000)*np.exp(-t*120))
def ding(m,v): t=tt(1.1); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.4*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*8))
def pop(f,v): t=tt(.11); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*30)
def tick(f,v): t=tt(.03); return v*np.sin(2*np.pi*f*t)*np.exp(-t*190)
def tube(d,v): # pneumatic capsule : air + pitch glide
    t=tt(d); u=t/d; f=300+520*np.sin(np.pi*u)**1.2; return v*(bp(r.standard_normal(len(t)),500,3800)*.55+.35*np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*np.clip(u,0,1))**.7
for k in range(3): add(fx,thunk(.22,150-14*k),.60+.12*k)                                     # walls slide away
add(fx,sweep(1.3,250,3200,.26),.75); [add(fx,thunk(.20,100+16*k),1.15+.25*k) for k in range(3)]
for k in range(4): add(fx,tick(900-60*(k%2),.16),1.62+.3*k)                                     # steps
add(fx,pop(560,.20),2.95); [add(fx,bp(r.standard_normal(int(.05*SR)),1500,7000)*.10*np.hanning(int(.05*SR)),3.75+.09*k) for k in range(6)]; add(fx,sweep(.35,900,5200,.16),4.28); add(fx,ding(76,.09),4.45)
for a,b in ((5.2,A[1]),(7.55,A[2]),(9.95,A[3]),(12.35,A[4]),(14.75,A[5]),(P0,P1),(23.4,P2)): add(fx,pop(300,.22),a-.02); add(fx,tube(b-a,.20),a); add(fx,thunk(.24,170),b)
for k in range(12): add(fx,tick(1500+45*k,.10),A[1]+.18+.06*k)
add(fx,ding(79,.08),A[1]+.95)
add(fx,thunk(.22,220),A[2]+.40); add(fx,ding(74,.09),A[2]+.40); add(fx,thunk(.22,220),A[2]+.90); add(fx,ding(78,.09),A[2]+.90); add(fx,ding(81,.09),A[2]+1.37); add(fx,ding(86,.05),A[2]+1.43)
add(fx,sweep(.25,1200,5000,.13),A[3]+.1); [add(fx,tick(2100-300*(k%2),.15),A[3]+.40+.15*k) for k in range(5)]; add(fx,ding(76,.10),A[3]+1.0)
for k in range(3): add(fx,sweep(.30,1500,5200,.10),A[4]+.22+.3*k); add(fx,pop(560*1.12**k,.20),A[4]+.58+.3*k); add(fx,ding((72,76,79)[k],.07),A[4]+.60+.3*k)
for k in range(6): add(fx,pop(420+75*k,.15),A[5]+.22+.11*k)
add(fx,sweep(.7,500,6000,.15,True),A[5]+.45); [add(fx,ding(m,.075),A[5]+1.12+.03*k) for k,m in enumerate((76,79,84,88))]
add(fx,sweep(2.2,2600,300,.18),17.65); add(fx,ding(69,.07),18.75); add(fx,ding(76,.07),19.38)
add(fx,pop(560,.18),19.96); add(fx,sweep(.25,1400,5200,.13),20.05); add(fx,sweep(.45,700,3600,.12),20.72)
for k in range(12): add(fx,tick(2100-55*k,.10),P1+.15+.055*k)
add(fx,ding(79,.09),P1+.86); add(fx,ding(84,.08),P1+.92)
for k in range(8): add(fx,ding(88+(k*3)%7,.035),P2+.45+.09*k); add(fx,tick(3200,.08),P2+.45+.09*k)
add(fx,ding(81,.09),P2+1.02); add(fx,sweep(1.4,300,2600,.18),26.1)
for i in range(6): add(fx,pop(480*1.1**i,.17),26.92+.17*i)
add(fx,sweep(1.3,3200,350,.20),28)
for k in range(3): add(fx,thunk(.36,95-10*k),28.8+.24*k)
for i in range(6): add(fx,ding((72,74,76,79,81,84)[i],.06),29.22+.16*i); add(fx,bp(r.standard_normal(int(.22*SR)),1500,6000)*.06*np.hanning(int(.22*SR)),29.18+.16*i)
for k in range(3): add(fx,thunk(.16,190+20*k),29.55+.10*k)
add(fx,sweep(.5,1800,400,.14,True),30.95); add(fx,thunk(.75,62),31.45); add(fx,bp(r.standard_normal(int(.5*SR)),120,900)*.16*np.exp(-tt(.5)*9)[:int(.5*SR)],31.45)
kd=np.ones(N)
for b,L in LV.items():
    if L in(0,1.5): continue
    for q in range(4): a=int((OFF+b*BAR+(.6 if b>7 else 0)+q*B)*SR); n=int(.26*SR); kd[a:a+n]=np.linspace(.5,1,n)
x=dr*.80+reverb(mu,1.5,.20,5)*kd*1.0+reverb(fx,1.2,.18,9)*1.05; n=int(D*SR); x=x[:n]; f=int(.05*SR); x[-f:]*=np.linspace(1,0,f)
x=np.tanh(x/np.percentile(np.abs(x),99.6)*.88)*.93; wavfile.write('snd.wav',SR,(np.stack([x,.9*x+.1*np.roll(x,280)],1)*32767).astype(np.int16)); print(len(x)/SR)
