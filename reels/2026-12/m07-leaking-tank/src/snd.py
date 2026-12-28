import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
D=31.8; b=.5; N=int((D+3)*SR); r=np.random.default_rng(52); dr=np.zeros(N); mu=np.zeros(N); fx=np.zeros(N); tt=lambda d:t_(int(d*SR))
F=[53,57,60]; G=[55,59,62]; C=[60,64,67]; A=[57,60,64]
def mar(m,v,d=.55): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*22)+.12*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*50))
def nz(d,lo,hi,sh): n=int(d*SR); return bp(r.standard_normal(n),lo,hi)*sh(np.linspace(0,1,n))
def pop(f,v): t=tt(.12); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*30)
def plip(f,v): t=tt(.22); return v*np.sin(2*np.pi*np.cumsum(f*(.72+.9*np.clip(t/.10,0,1)**1.4))/SR)*np.exp(-t*19)*np.clip(t/.003,0,1)
def ding(m,v,d=1.1): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.4*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*8))
def thud(v,f=95): t=tt(.28); return v*(np.sin(2*np.pi*(f*t+f*.4*(1-np.exp(-t*35))/35))*np.exp(-t*15)+.28*lowp(r.standard_normal(len(t)),900)*np.exp(-t*45))
def water(d,v): 
    n=int(d*SR); x=np.zeros(n); u=np.linspace(0,1,n); x+=bp(r.standard_normal(n),500,2600)*.35*np.clip(u/.08,0,1)*np.clip((1-u)/.12,0,1)
    for k in range(int(d*34)): add(x,plip(320+520*k/(d*34)+160*r.random(),.16+.14*r.random()),r.random()*(d-.2))
    return v*x
def groove(t0,beats,prog,lay=5,lv=1.):
    for i in range(beats):
        t=t0+i*b; c=prog[(i//4)%len(prog)]
        if t>D-.4: break
        add(dr,kick(135,48,.30,.70*lv,.12),t)
        for s in range(4): add(dr,shaker((.045+.03*(s==2))*lv,r),t+s*b/4)
        if lay>1: 
            for s,f in ([(3,330)] if i%4==0 else [(2,240),(3,240)] if i%4==1 else [(3,330)] if i%4==2 else [(2,280)]): add(dr,conga(f,.21*lv),t+s*b/4)
        if lay>2: [add(mu,logdrum(m-12 if m>55 else m,.45,.32*lv),t+s*b/4) for s,m in ([(0,c[0]-12),(3,c[0]-12)] if i%2==0 else [(0,c[1]-12),(3,c[0]-5)])]
        if lay>3 and i%2: add(dr,clap(.22*lv,r),t)
        if lay>4: add(dr,hat(.05*lv,.05,r,open_=True)*.6,t+b/2); [add(mu,pluck(m+12,.35,.06*lv,seed=i),t+b/2) for m in c]
def tune(t0,ms,step=.25,v=.13): [add(mu,mar(m,v),t0+k*step) for k,m in enumerate(ms) if m]
_=None
# ---- opening : drops are the melody
for k,(q,m) in enumerate(((0,84),(.5,79),(1,81),(1.75,76),(2.25,79),(3,84))): add(fx,plip(note(m),.30),q); add(mu,mar(m-12,.10),q)
for i in range(7): [add(dr,shaker(.035+.02*(s==2),r),i*b+s*b/4) for s in range(4)]
add(mu,pad([m+12 for m in A],3.4,.09,2200),0); add(dr,kick(135,48,.3,.5,.1),0); add(dr,kick(135,48,.3,.5,.1),1.5); add(fx,nz(.8,300,2600,lambda x:np.sin(np.pi*x))*.09,3.2)
# ---- each tap adds a layer
groove(3.5,4,[A],1,.85); groove(5.5,5,[F],3,.9); groove(8.0,4,[G],4,.95)
tune(3.5,[76,_,79,76,_,74,72,_]); tune(5.5,[72,_,76,72,_,69,67,_,72,74]); tune(8.0,[74,_,79,74,_,71,74,79])
for (a,z),m in zip(((3.75,4.75),(5.9,7.05),(8.25,9.35)),(76,79,83)): add(fx,water(z-a+.1,.42),a-.05); add(fx,pop(520,.24),a+.15); add(fx,ding(m,.06),z); add(fx,ding(m+5,.045),z+.07)
# ---- days run away
groove(10.0,5,[A,F],2,.85)
for k in range(16): add(fx,plip(note((84,81,79,76)[k%4]),.17),10.05+.155*k); 
for k in range(17): add(fx,nz(.06,1500,8000,lambda x:(1-x)**2)*.20,10.1+k/8.2)
add(fx,nz(.7,400,4000,lambda x:x**2)*.15,12.25); add(fx,thud(.75,70),12.95); add(fx,pop(260,.30),12.97); add(mu,bass(33,1.4,.34),12.95); add(fx,nz(.5,900,5000,lambda x:(1-x)**2)*.10,12.95)
for k in range(5): add(fx,nz(.05,900,5000,lambda x:np.sin(np.pi*x))*.22,13.0+.075*k+.01*r.random())
# ---- the question : only a pulse
for i in range(11):
    t=14.0+i*b; add(dr,kick(135,48,.3,.45,.1),t) if i%2==0 else add(dr,clap(.13,r),t); [add(dr,shaker(.03+.02*(s==2),r),t+s*b/4) for s in range(4)]
add(mu,pad([57,60,64],2.0,.10,1300),13.9); add(mu,pad([53,57,60],2.2,.10,1500),15.75); add(mu,pad([55,59,62],1.8,.10,1700),17.8)
add(fx,nz(.22,2000,8000,lambda x:(1-x)**2)*.16,14.45); add(fx,pop(470,.24),14.7); add(fx,pop(240,.30),15.84); add(fx,pop(200,.30),15.98); add(fx,nz(.22,2000,8000,lambda x:(1-x)**2)*.16,16.25); add(fx,pop(640,.26),16.5); add(fx,ding(79,.07),16.55); add(fx,ding(84,.07),16.63); [add(fx,ding(m,.04),17.05+.05*k) for k,m in enumerate((84,88,91))]
tune(16.5,[72,_,76,_,79,_,76,_,74,_,79,_],.25,.09)
# ---- new month
add(fx,water(1.0,.34),19.7); add(fx,nz(1.1,300,6000,lambda x:x**2)*.16,19.75); add(fx,nz(.12,1500,8000,lambda x:(1-x)**2)*.22,19.9); add(fx,pop(330,.22),20.45); add(fx,thud(.30,120),20.95)
groove(21.0,10,[F,G,C],5,1.0); tune(21.0,[81,_,84,81,_,79,77,_,79,_,83,79,_,77,74,76,79,_,84,79],.25,.14)
for k in range(15): add(fx,thud(.07,170+40*(k%2)),21.05+.128*k)
add(fx,nz(.8,400,3200,lambda x:np.sin(np.pi*x))*.14,23.45); add(fx,pop(380,.26),24.02); add(fx,thud(.30,140),24.05)
for k in range(3): t=tt(.2); add(fx,.045*np.tanh(2*np.sin(2*np.pi*np.cumsum(820+160*k+90*np.sin(2*np.pi*8*t))/SR))*np.hanning(len(t)),24.32+.24*k)
add(fx,water(1.35,.36),24.4); add(fx,pop(560,.24),24.55); add(fx,ding(84,.07),24.6); add(fx,water(1.2,.22),25.25)
# ---- write it down
for i in range(4): t=26.0+i*b; add(dr,kick(135,48,.3,.55,.1),t); [add(dr,shaker(.04+.02*(s==2),r),t+s*b/4) for s in range(4)]
add(fx,nz(.35,500,3800,lambda x:np.sin(np.pi*x))*.14,25.72); add(fx,thud(.26,150),26.08); add(mu,pad([65,69,72],2.0,.10,2400),26.0)
for i in range(3): add(fx,nz(.24,2600,7500,lambda x:.6+.4*np.sin(x*40))*.075,26.08+.27*i); add(fx,pop(620*1.12**i,.20),26.30+.27*i); add(fx,ding((81,84,88)[i],.055),26.32+.27*i)
add(fx,ding(91,.06),26.95); add(fx,nz(.4,500,3500,lambda x:np.sin(np.pi*x))*.12,27.7)
# ---- the needle
groove(28.0,5,[G],3,.8); add(mu,pad([m+12 for m in G],2.5,.11,2600),28.0); add(fx,nz(.5,2500,8000,lambda x:(1-x)**1.5)*.07,28.35)
def slide(d,f0,f1,v): t=tt(d); f=f0*(f1/f0)**(np.sin(t/d*PI/2)); return v*np.sin(2*np.pi*np.cumsum(f*(1+.01*np.sin(2*np.pi*7*t)))/SR)*np.sin(np.pi*np.clip(t/d,0,1))**.6
PI=np.pi
for t0,d,a_,z_ in ((28.5,.55,520,330),(29.05,.55,330,700),(29.6,.45,700,470),(30.05,.40,470,1046)): add(fx,slide(d,a_,z_,.060),t0)
E_=30.5; add(dr,kick(135,46,.4,.95,.12),E_); add(mu,bass(36,1.1,.34),E_); [add(mu,mar(m,.13,1.0),E_+.03*i) for i,m in enumerate((72,76,79,84))]; add(mu,pad([72,76,79],1.3,.12,3000),E_-.05); add(fx,nz(.6,2500,9000,lambda x:(1-x)**2.2)*.13,30.42); add(dr,clap(.22,r),E_+.25)
for i in range(6): add(fx,ding((88,91,96,93,100,96)[i],.03,.7),30.5+.12*i)
x=reverb(dr,.8,.09,3)*.9+reverb(mu,1.4,.21,5)*1.05+reverb(fx,1.3,.17,9)*1.05
n=int(D*SR); x=x[:n]; f=int(.3*SR); x[-f:]*=np.linspace(1,0,f)
x=np.tanh(x/np.percentile(np.abs(x),99.6)*.88)*.93; wavfile.write('snd.wav',SR,(np.stack([x,.92*x+.08*np.roll(x,260)],1)*32767).astype(np.int16)); print(len(x)/SR)
for a,z in ((0,3.4),(3.5,9.9),(10,13.8),(14,19.4),(21,26),(26,28),(28,31.5)): y=x[int(a*SR):int(z*SR)]; print(a,z,'rms',round(float(np.sqrt((y**2).mean())),3))
