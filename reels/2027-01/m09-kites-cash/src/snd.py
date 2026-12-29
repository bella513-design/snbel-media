import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
D=35.2; b=.55; N=int((D+3)*SR); r=np.random.default_rng(47); dr=np.zeros(N); mu=np.zeros(N); fx=np.zeros(N); tt=lambda d:t_(int(d*SR))
def mal(m,d=.7,v=.2): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*20)+.10*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*48))
def whis(m,d,v,m0=None):
    t=tt(d); f=note(m)*np.ones(len(t)); g=np.clip(t/.07,0,1); 
    if m0: f=note(m0)+(note(m)-note(m0))*g
    f=f*(1+.008*np.sin(2*np.pi*5.4*t)*np.clip((t-.15)/.25,0,1)); ph=2*np.pi*np.cumsum(f)/SR; e=np.clip(t/.05,0,1)*np.clip((d-t)/.10,0,1); return v*e*(np.sin(ph)+.06*np.sin(2*ph)+.05*bp(r.standard_normal(len(t)),note(m)*.9,note(m)*1.6))
def groove(t0,beats,full=1.,k4=True):
    for q in range(int(beats)):
        t=t0+q*b
        if k4: add(dr,kick(130,47,.30,.80*full,.12),t)
        add(dr,hat(.075*full,.06,r,open_=True)*.5,t+b/2)
        if q%2==1: add(dr,clap(.22*full,r),t)
        for s in range(4): add(dr,shaker((.05+.035*(s==2))*full,r),t+s*b/4)
        for s,f in ([(3,330)] if q%4==0 else [(2,240),(3,250)] if q%4==1 else [(1,330),(3,300)] if q%4==2 else [(2,280)]): add(dr,conga(f,.22*full),t+s*b/4)
CH={'C':[60,64,67],'G':[59,62,67],'Am':[57,60,64],'F':[57,60,65],'Dm':[57,62,65],'E':[56,59,64]}
def chords(t0,seq,v=1.):
    for i,c in enumerate(seq):
        t=t0+i*2*b; m=CH[c]; add(mu,pad([x+12 for x in m],2*b*1.12,.050*v,2200),t); lo=min(m)-24+(12 if min(m)<58 else 0)
        for s in (0,1.5,2.5,3.5): add(mu,logdrum(m[0]-12 if m[0]>57 else m[0],.42,.32*v),t+s*b/2)
        for s in (1,3): [add(mu,pluck(x+12,.35,.055*v,seed=i*7+x),t+s*b/2) for x in m]
def mel(t0,seq,v=.05,mar=.13):
    p=None
    for q,m,d in seq: 
        if v: add(mu,whis(m,d*b*1.02,v,p),t0+q*b)
        if mar: add(mu,mal(m-12,.6,mar),t0+q*b)
        p=m
# hook : breeze and a whistled question
add(mu,pad([60,64,67,72],2.6,.075,1800),0); groove(.0,6,.75,False)
mel(.05,[(0,79,.5),(.5,76,.5),(1,72,1),(2,74,.5),(2.5,76,.5),(3,79,1.4),(4.75,81,1.1)],.055,.10)
A=3.4; groove(A,17); chords(A,['C','G','Am','F','C','G','F','G'])
mel(A,[(0,72,.5),(.5,74,.5),(1,76,1),(2,79,.5),(2.5,76,.5),(3,74,1)],.040); mel(A+4*b,[(0,76,.5),(.5,79,.5),(1,81,1),(2,79,.5),(2.5,76,.5),(3,72,1)],.040); mel(A+8*b,[(0,72,.5),(.5,74,.5),(1,76,.5),(1.5,79,1),(2.5,81,.5),(3,83,1)],.040); mel(A+12*b,[(0,84,1.4),(1.5,81,.5),(2,79,1),(3,76,1)],.040)
# the bill : minor, half the drums
C_=12.85; add(dr,kick(120,42,.5,.9,.2),C_)
for i,(c,t) in enumerate((('Am',12.85),('Dm',14.5),('Am',15.6),('E',17.0))): add(mu,pad([x for x in CH[c]],1.75,.11,1200),t); add(mu,pluck(CH[c][0]-24 if CH[c][0]-24>30 else 33,1.2,.34,seed=60+i),t)
for q in range(9): add(dr,shaker(.05,r),C_+q*b); add(dr,conga(200,.15),C_+q*b+b/2) if q%2 else None
mel(13.1,[(0,76,1),(1.2,74,.6),(2,72,1.4),(4.2,71,.8),(5.2,72,.6),(6,69,1.6)],.045,.09)
# the fix
F_=18.35; groove(F_,20,1.0); chords(F_,['F','G','C','Am','F','G','C','C','F','G'])
for k,(s,q) in enumerate(((0,72),(1,74),(2,76))): add(mu,mal(q,.7,.18),F_+s*b*.5)
mel(20.0,[(0,76,.5),(.5,79,.5),(1,77,.5),(1.5,76,1)],.036); mel(21.95,[(0,79,.5),(.5,81,.5),(1,79,.5),(1.5,76,1)],.036)
for i in range(18): add(mu,mal([60,64,67,72,76,79][i%6]+(2 if i>=12 else 0),.35,.085),23.75+i*b/4)
mel(26.6,[(0,84,.5),(.5,83,.5),(1,79,1)],.045); mel(28.4,[(0,86,.5),(.5,84,.5),(1,81,1)],.045)
G_=29.35; groove(G_,7,1.05); chords(G_,['C','Am','F','G'],1.05)
mel(G_,[(0,79,.5),(.5,81,.5),(1,84,1),(2,83,.5),(2.5,81,.5),(3,79,1),(4,76,.5),(4.5,79,.5),(5,81,1),(6,79,1)],.048)
E_=33.2; add(mu,pad([60,64,67,72],2.0,.09,2000),E_); add(dr,kick(130,45,.4,.8,.15),E_); groove(E_,3,.6,False); mel(E_,[(0,79,.5),(.5,76,.5),(1,72,.8),(2,74,.5),(2.5,76,.9)],.052,.12)
# fx
def nz(d,lo,hi,sh): n=int(d*SR); return bp(r.standard_normal(n),lo,hi)*sh(np.linspace(0,1,n))
hump=lambda x:np.sin(np.pi*x)**1.5; fall=lambda x:np.clip(x*30,0,1)*(1-x)**2
def ding(m,v,d=1.1): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.4*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*8))
def pop(f,v): t=tt(.11); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*30)
def tick(f,v): t=tt(.03); return v*np.sin(2*np.pi*f*t)*np.exp(-t*180)
def flut(v,d=.16): return v*nz(d,500,3200,lambda x:np.sin(np.pi*x)**2)
def paper(v,d=.10): return v*nz(d,1800,9000,fall)
def thud(v,f=110): t=tt(.22); return v*(np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*40))/40))*np.exp(-t*20)+.4*bp(r.standard_normal(len(t)),600,3500)*np.exp(-t*70))
wd=nz(D,250,1400,lambda x:np.ones(len(x))); m_=.5+.5*np.sin(2*np.pi*.23*np.arange(len(wd))/SR+1); add(fx,wd*m_*.035,0)
for i in range(5): add(fx,.16*nz(.5,500,4200,hump),.0+.12*i); add(fx,pop(520+90*i,.12),3.55+.22*i); add(fx,ding([72,76,79,83,84][i],.04),3.58+.22*i)
def land(t,n):
    add(fx,.24*nz(1.0,400,5200,hump),t-.95)
    for i in range(n): add(fx,paper(.26),t-.05+.055*i+.32); add(fx,tick(1500+90*i,.06),t+.055*i+.34)
    add(fx,thud(.30),t+.42); [add(fx,ding(m,.055),t+.5+.06*j) for j,m in enumerate((79,84,88))]
land(6.2,6); land(26.45,8); land(28.25,7)
add(fx,.18*nz(1.6,300,2600,hump),7.2)
for i in range(17): add(fx,flut(.20 if i<9 else .09),9.7+.185*i)
add(fx,.22*nz(.45,1500,8000,fall),10.55); add(fx,thud(.40,90),11.72); add(fx,paper(.3,.2),10.98)
for q in (13.85,14.05): add(fx,pop(300,.22),q)
add(fx,.18*nz(.3,700,4000,hump),15.2); add(fx,pop(260,.16),15.35); add(fx,.14*nz(.9,400,3000,hump),18.0)
for i,t in enumerate((18.36,20.06,21.96,23.76)): add(fx,pop(560+60*i,.24),t); add(fx,ding((79,81,83,84)[i],.07),t+.03)
for i in range(4): add(fx,pop(640+70*i,.13),20.27+.24*i)
for d in (0,.85): 
    for m,v in ((91,.07),(96,.05),(103,.025)): add(fx,ding(m,v,.9),21.98+d); add(fx,ding(m,v*.7,.7),22.12+d)
t=23.75
while t<29.25: add(fx,tick(900+120*((int(t*40))%3),.075),t); t+=.105
add(fx,.10*nz(5.4,900,3600,lambda x:.6+.4*np.sin(x*150)),23.8)
[add(fx,ding(m,.06),29.12+.05*i) for i,m in enumerate((84,88,91,96))]; add(fx,.16*nz(.7,2500,9000,fall),29.42)
add(fx,pop(500,.20),33.6); add(fx,ding(84,.05),33.64)
kd=np.ones(N)
for i in range(60):
    a=int((A+i*b)*SR); n=int(.2*SR); q=np.linspace(.62,1,n); kd[a:a+n]=np.minimum(kd[a:a+n],q)
x=dr*.80+reverb(mu,1.5,.22,5)*1.12*kd+reverb(fx,1.2,.16,9)*1.0
n=int(D*SR); x=x[:n]; f=int(.35*SR); x[-f:]*=np.linspace(1,0,f)
x=np.tanh(x/np.percentile(np.abs(x),99.6)*.88)*.93; wavfile.write('snd.wav',SR,(np.stack([x,.9*x+.1*np.roll(x,270)],1)*32767).astype(np.int16)); print(len(x)/SR)
