import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
D=36.4; b=.6; N=int((D+3)*SR); r=np.random.default_rng(63); dr=np.zeros(N); mu=np.zeros(N); fx=np.zeros(N); tt=lambda d:t_(int(d*SR))
def btl(m,d,v):  # breath over a bottle
    t=tt(d); f=note(m)*(1-.012*np.exp(-t*18)); ph=2*np.pi*np.cumsum(f)/SR; e=np.clip(t/.03,0,1)*np.clip((d-t)/.08,0,1); return v*e*(np.sin(ph)+.16*np.sin(2*ph)+.22*bp(r.standard_normal(len(t)),note(m)*.9,note(m)*2.2))
def gls(m,v,d=.9): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*8)+.5*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*14)+.25*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*26))
def sq(ms,d,v,cut): 
    x=sum(saw(m,d,.5,.14,3)[:int(d*SR)] for m in ms)/len(ms); return v*lowp(x,cut)
CH={'F':[53,57,60,64],'G':[55,59,62,65],'Em':[52,55,59,62],'Am':[57,60,64,67],'C':[48,52,55,59],'Dm':[50,53,57,60]}
def groove(t0,beats,full=1.,half=False):
    for q in range(int(beats)):
        t=t0+q*b; k=q%4
        if k==0: add(dr,kick(125,45,.38,.9*full,.12),t)
        if k==1 and not half: add(dr,kick(125,45,.30,.55*full,.08),t+b*.75)
        if k==2: add(dr,snare(.34*full,.24,185,r),t); add(dr,clap(.18*full,r),t)
        for s in range(4): add(dr,hat(.05*full*(1.4 if s==2 else 1),.03,r),t+s*b/4)
        if k==3 and not half: [add(dr,hat(.045*full,.02,r),t+b*.5+j*b/12) for j in range(6)]
def wall(t0,seq,v=1.,cut=2600):
    for i,c in enumerate(seq):
        t=t0+i*2*b; m=[x+12 for x in CH[c]]
        for q,d in ((0,.70),(.75,.42),(1.25,.62)): add(mu,sq(m,d*b*1.05,.115*v,cut),t+q*b)
        add(mu,bass(CH[c][0]-12 if CH[c][0]>50 else CH[c][0],2*b*.95,.30*v,'sine'),t)
def tune(t0,seq,v=.12): [ (add(mu,btl(m,d*b,v),t0+q*b), add(mu,gls(m+12,v*.28),t0+q*b)) for q,m,d in seq ]
# closed fridge: hum, then light
t=tt(3.4); add(mu,.045*np.sin(2*np.pi*100*t)*np.clip(t/.1,0,1)*np.clip((3.4-t)/.4,0,1)+.018*np.sin(2*np.pi*200*t),0)
add(mu,pad([65,69,72,76],2.6,.10,2400),.9); tune(1.05,[(0,72,.5),(.5,76,.5),(1,79,1),(2,76,.5),(2.5,72,.5)],.10); add(dr,kick(125,45,.4,.8,.12),1.0)
# one bottle getting old: same tune, each time lower and slower filter
A=3.6; groove(A,15); wall(A,['F','G','Em','Am'],.9,2800); tune(A,[(0,76,.5),(.5,79,.5),(1,84,1),(2,83,.5),(2.5,79,.5),(3,76,.9)]); tune(A+4*b,[(0,76,.5),(.5,74,.5),(1,72,1),(2,71,.5),(2.5,72,.5),(3,69,.9)],.11)
wall(A+8*b,['Dm','Em','F'],.8,1300); tune(A+8*b,[(0,69,.8),(1,68,.8),(2,67,1.2)],.10); tune(A+11.5*b,[(0,65,.8),(1,64,1.6)],.10)
add(mu,pad([50,53,57],1.4,.10,900),12.2)
# your fridge: a note stack, one chord per shelf
B_=13.65; groove(B_,6,.85,True); wall(B_,['F','G','Am'],.85,2200); tune(B_+.0,[(0,72,.5),(.5,74,.5),(1,76,.5),(1.5,79,1),(3,81,.5),(3.5,79,1)],.10)
for i,(t0,c) in enumerate(((17.05,'C'),(18.95,'G'),(21.15,'Am'),(23.05,'Dm'))):
    L=[1.9,2.2,1.9,2.4][i]; n=int(L/b); groove(t0,n,.9-.1*i,i==3); m=[x+12 for x in CH[c]]
    for k in range(int(L/(b/2))): add(mu,gls(m[k%4]+12-(12 if i>1 else 0),.055),t0+k*b/2)
    add(mu,sq(m,L*.96,.085,[2600,2000,1400,900][i]),t0); add(mu,bass(CH[c][0]-(12 if CH[c][0]>50 else 0),L*.95,.30,'sine'),t0)
# three rules: full drop
R=25.45; groove(R,12,1.05); wall(R,['F','G','Em','Am','F','G'],1.05,3400); tune(R,[(0,84,.5),(.5,83,.5),(1,79,.5),(1.5,76,1),(3,79,.5),(3.5,83,1),(5,84,.5),(5.5,86,.5),(6,88,1),(7,86,.5),(7.5,84,.5),(8,83,1),(9,79,.5),(9.5,81,.5),(10,83,1.4)],.115)
E_=33.1; add(mu,pad([65,69,72,76],3.0,.10,2200),E_); add(dr,kick(125,45,.4,.8,.12),E_); tune(E_,[(0,72,.5),(.5,76,.5),(1,79,1),(2.2,76,.5),(2.7,72,1.4)],.10); add(mu,bass(41,2.4,.26,'sine'),E_)
# fx
def nz(d,lo,hi,sh): n=int(d*SR); return bp(r.standard_normal(n),lo,hi)*sh(np.linspace(0,1,n))
hump=lambda x:np.sin(np.pi*x)**1.5; fall=lambda x:np.clip(x*30,0,1)*(1-x)**2
def ding(m,v,d=1.1): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.4*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*8))
def pop(f,v): t=tt(.11); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*30)
def tick(f,v): t=tt(.03); return v*np.sin(2*np.pi*f*t)*np.exp(-t*180)
def clink(v,f=2100): t=tt(.35); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*24)+.6*np.sin(2*np.pi*f*1.63*t)*np.exp(-t*34)+.4*np.sin(2*np.pi*180*t)*np.exp(-t*40))
def thud(v,f=95): t=tt(.25); return v*(np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*40))/40))*np.exp(-t*17)+.35*bp(r.standard_normal(len(t)),400,2500)*np.exp(-t*60))
def dopen(t): add(fx,pop(170,.40),t); add(fx,.26*nz(.16,300,2200,fall),t); add(fx,.20*nz(.9,600,6500,hump),t+.05); add(fx,ding(88,.03),t+.4)
def dclose(t): add(fx,.14*nz(.5,400,3000,hump),t-.45); add(fx,thud(.65,70),t); [add(fx,clink(.06,1900+300*i),t+.03+.05*i) for i in range(4)]
dopen(.32); dclose(13.28); dopen(13.64)
for q in (1.75,2.25,2.75): add(fx,clink(.07,2300),q)
for k in range(24): add(fx,tick(1400+30*k,.05),3.9+2.3*(k/24))
for i,t in enumerate((6.67,7.47,9.97)): add(fx,.14*nz(.35,300,2600,hump),t-.38); add(fx,clink(.26,2000-220*i),t); add(fx,thud(.30,100-12*i),t)
for k in range(20): add(fx,tick(1200-10*k,.045),7.6+1.9*(k/20))
for i in range(9): add(fx,pop(230+70*r.random(),.12),8.05+.13*i); 
for i in range(10): add(fx,pop(170+60*r.random(),.13),10.1+.24*i)
for i in range(4): add(fx,pop(520+80*i,.13),15.02+.16*i)
for i,(t0,n) in enumerate(((17.05,4),(18.95,2),(21.15,2),(23.05,1))):
    for k in range(n): add(fx,clink(.22,2300-240*i+90*k),t0+.44+.12*k)
    add(fx,ding((79,76,72,69)[i],.05),t0+.78)
for k in range(14):
    if k%7<5: add(fx,ding(93 if k%2 else 90,.05,.10),25.5+k*.055)
add(fx,.22*nz(.6,500,6000,hump),26.2); add(fx,pop(300,.3),26.62); [add(fx,.20*nz(.10,1800,9000,fall),26.66+.05*i) for i in range(8)]; [add(fx,ding(m,.06),26.72+.05*i) for i,m in enumerate((84,88,91))]
add(fx,.17*nz(1.0,500,3400,lambda x:np.clip(x*12,0,1)*np.clip((1-x)*12,0,1)*(.7+.3*np.sin(x*90))),27.5); t=tt(.95); add(fx,.07*np.sin(2*np.pi*np.cumsum(300+500*(t/.95)**1.5)/SR)*np.clip(t/.1,0,1),27.5); add(fx,ding(88,.09),28.36); add(fx,pop(600,.2),28.34)
add(fx,.12*nz(.9,400,3000,hump),29.7); add(fx,thud(.45,120),30.55); add(fx,clink(.28,1700),30.72); add(fx,pop(210,.25),30.72); add(fx,pop(560,.18),29.5); add(fx,pop(520,.18),27.26); add(fx,pop(480,.18),25.42)
t=tt(1.2); add(fx,.035*np.sign(np.sin(2*np.pi*np.cumsum(95+25*np.sin(t*5))/SR))*np.hanning(len(t)),33.1); add(fx,pop(560,.16),34.2)
kd=np.ones(N)
for t0,n in ((A,15),(R,12)):
    for q in range(n):
        if q%4 in (0,2): a=int((t0+q*b)*SR); n_=int(.24*SR); kd[a:a+n_]=np.minimum(kd[a:a+n_],np.linspace(.5,1,n_))
x=dr*.78+reverb(mu,1.5,.22,5)*1.08*kd+reverb(fx,1.1,.15,9)*1.0
n=int(D*SR); x=x[:n]; f=int(.4*SR); x[-f:]*=np.linspace(1,0,f); x=np.tanh(x/np.percentile(np.abs(x),99.6)*.88)*.93; wavfile.write('snd.wav',SR,(np.stack([x,.9*x+.1*np.roll(x,270)],1)*32767).astype(np.int16)); print(len(x)/SR)
