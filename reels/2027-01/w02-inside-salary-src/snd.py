import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
b=.575; D=32.5; N=int((D+3)*SR); r=np.random.default_rng(31); dr=np.zeros(N); mu=np.zeros(N); fx=np.zeros(N); tt=lambda d:t_(int(d*SR))
T1,T2,T3,T4,T5=2.45,4.75,8.75,12.85,19.35; TUP,TC=24.2,28.75
def dum(v): t=tt(.42); return v*(np.sin(2*np.pi*(84*t+48*(1-np.exp(-t*30))/30))*np.exp(-t*8.5)+.25*lowp(r.standard_normal(len(t)),700)*np.exp(-t*40))
def tk(v,f=1550): t=tt(.12); return v*(bp(r.standard_normal(len(t)),f,9500)*np.exp(-t*62)+.6*np.sin(2*np.pi*f*.62*t)*np.exp(-t*75))
def rq(v): t=tt(.16); return v*bp(r.standard_normal(len(t)),5800,14500)*np.exp(-t*27)*(1+.5*np.sin(2*np.pi*31*t))
def oud(m,d,v,seed): return pluck(m,d,v,seed=seed)+pluck(m+.06,d,v*.7,seed=seed+77)
def ney(m,d,v): 
    t=tt(d); f=note(m)*(1+.007*np.sin(2*np.pi*5.1*t)*np.clip((t-.18)/.3,0,1)); ph=2*np.pi*np.cumsum(f)/SR; e=np.clip(t/.09,0,1)*np.clip((d-t)/.14,0,1)
    return v*e*(np.sin(ph)+.28*np.sin(2*ph)+.10*np.sin(3*ph)+.22*bp(r.standard_normal(len(t)),note(m)*.8,note(m)*3.2))
def groove(t0,beats,full=1.,cl=True):
    for q in range(int(beats)):
        t=t0+q*b; k=q%4
        if k==0: add(dr,dum(.82*full),t); add(dr,tk(.28*full),t+b/2)
        if k==1: add(dr,tk(.28*full),t+b/2); add(dr,tk(.11*full,2100),t+b*.75)
        if k==2: add(dr,dum(.72*full),t); add(dr,tk(.10*full,2100),t+b*.5)
        if k==3: add(dr,tk(.32*full),t); add(dr,tk(.12*full,2300),t+b*.5); add(dr,tk(.13*full,2300),t+b*.75)
        if cl and k in (1,3): add(dr,clap(.13*full,r),t)
        for s in range(4): add(dr,rq((.070 if s%2 else .042)*full),t+s*b/4)
        if cl: add(dr,.55*kick(120,46,.28,.55*full,.08),t)
bay=[62,63.5,65,67,69,70,72,74,75.5]; hij=[62,63,66,67,69,70,72,74]
def play(sc,mel,t0,v=.27,seed=0,dbl=False):
    for i,(q,k) in enumerate(mel):
        add(mu,oud(sc[k],.95,v,seed+i),t0+q*b)
        if dbl: add(mu,.4*oud(sc[k]-12,.95,v,seed+200+i),t0+q*b)
def bs(t0,seq,v=.36,seed=500):
    for i,(q,m) in enumerate(seq): add(mu,pluck(m,1.0,v,seed=seed+i),t0+q*b)
# ---- closed envelope: question on three notes
for i,(t,k) in enumerate(((.05,0),(.35,3),(.62,4),(1.2,5),(1.5,4))): add(mu,oud(bay[k],1.3,.24,i),t)
add(mu,pad([50,57,62],2.5,.085,1000),0); add(dr,dum(.35),0); add(dr,dum(.30),1.15)
for s in range(4): add(dr,rq(.05),1.15+s*.33)
# ---- envelope open: the tune, one phrase per card
groove(T1,25)
A=[(0,4),(.5,3),(1,2),(1.5,3),(2,4),(3,5),(3.5,4)]; B1=[(0,3),(.5,2),(1,1),(1.5,2),(2,3),(2.75,2),(3,1),(3.5,0)]; C=[(0,7),(.5,6),(1,5),(1.5,4),(2,5),(2.5,6),(3,4)]; E=[(0,4),(.5,5),(1,4),(1.5,3),(2,2),(2.5,1),(3,0)]
for j,(P,s) in enumerate(((A,0),(B1,4),(A,8),(C,12),(E,16),(C,20))): play(bay,P,T1+s*b,.25 if s<12 else .28,20+j*20,dbl=s>=16)
bs(T1,[(0,38),(2,45),(4,43),(6,38),(8,38),(10,45),(12,41),(14,43),(16,38),(18,45),(20,43),(22,45)])
for s,c_ in ((0,[50,57,62]),(8,[50,57,65]),(12,[53,57,60]),(16,[50,57,62]),(20,[55,58,62])): add(mu,pad(c_,4*b*1.9,.062,1500),T1+s*b)
add(dr,dum(1.0),T1+25*b)
# ---- behind the envelope: the floor drops, hijaz
G2=T5; add(mu,pad([38,45,50],2.9,.16,520),16.85); add(mu,pad([57,62,63],2.4,.05,1300),17.3)
for q in range(4): add(dr,dum(.34+.07*q),17.05+q*b); add(dr,dum(.16+.04*q),17.05+q*b+.20)
for i in range(8): add(dr,tk(.05+.022*i,2300),T5-.60+.075*i)
add(mu,ney(62,.9,.050),17.2); add(mu,ney(63,1.0,.055),18.1)
for q in range(8):
    t=G2+q*b
    if q%4==0: add(dr,dum(.95),t)
    if q%4==2: add(dr,tk(.30),t); add(dr,clap(.16,r),t)
    if q%4==3: add(dr,dum(.45),t+b/2)
    for s in range(4): add(dr,rq(.055 if s%2 else .03),t+s*b/4)
for i,(q,k,d) in enumerate(((0,7,.9),(1,6,.5),(1.5,5,.5),(2,4,1.1),(4,5,.5),(4.5,4,.5),(5,3,.5),(5.5,2,.5),(6,1,.6),(7,0,1.1))): add(mu,ney(hij[k],d*b*1.05,.085),G2+q*b); add(mu,.5*oud(hij[k]-12,1.1,.24,300+i),G2+q*b)
bs(G2,[(0,38),(1.5,38),(2.5,39),(4,38),(5.5,43),(6.5,39)],.42,540); add(mu,pad([50,54,57],4.6,.085,1200),G2)
# ---- full price: everybody plays
G3=TUP; groove(G3,8,1.05)
play(bay,[(0,4),(.5,5),(1,7),(1.5,6),(2,5),(2.5,4),(3,5),(3.5,6),(4,7),(4.5,6),(5,5),(5.5,4),(6,3),(6.5,2),(7,1),(7.5,2)],G3,.27,400,True)
for q,k,d in ((0,7,1.8),(2,5,1.8),(4,7,1.8),(6,3,1.6)): add(mu,ney(bay[k],d*b,.050),G3+q*b)
bs(G3,[(0,38),(2,43),(4,41),(6,45)],.40,560); [add(mu,pad(c_,2*b*1.15,.075,1800),G3+q*b) for q,c_ in ((0,[50,57,62]),(2,[55,58,62]),(4,[53,57,60]),(6,[57,60,64]))]
# ---- back into the envelope: a falling run, then the last word
groove(TC,3,.8,False)
for i,k in enumerate((8,7,6,5,4,3,2,1)): add(mu,oud(bay[k],.7,.25,440+i),TC+.02+i*.2875/1.0*.76)
add(mu,oud(62,1.5,.30,460),TC+3*b); add(mu,pluck(38,1.5,.38,seed=461),TC+3*b); add(mu,pad([50,57,62],1.9,.08,1200),TC+3*b)
add(dr,dum(.75),31.9); add(mu,oud(74,1.0,.20,470),31.9); add(mu,oud(50,1.0,.24,471),31.9)
# ---- fx
def nz(d,lo,hi,sh): n=int(d*SR); return bp(r.standard_normal(n),lo,hi)*sh(np.linspace(0,1,n))
def ding(m,v,d=1.1): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.4*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*8))
def pop(f,v): t=tt(.11); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*30)
def tick(f,v): t=tt(.03); return v*np.sin(2*np.pi*f*t)*np.exp(-t*180)
def coin(v,f=3100): t=tt(.5); return v*sum(a*np.sin(2*np.pi*f*q*t)*np.exp(-t*k) for q,a,k in ((1,1,11),(1.51,.6,14),(2.27,.4,20),(3.1,.25,28)))
def thud(v): t=tt(.16); return v*(np.sin(2*np.pi*(130*t+40*(1-np.exp(-t*50))/50))*np.exp(-t*28)+.5*bp(r.standard_normal(len(t)),700,4200)*np.exp(-t*70))
hump=lambda x:np.sin(np.pi*x)**1.4; fall=lambda x:np.clip(x*30,0,1)*(1-x)**2; rise=lambda x:x**2.2*np.clip((1-x)*25,0,1)
def slide(v,d=.42): return v*nz(d,1500,8500,lambda x:np.clip(x*12,0,1)*(1-x)**1.3*(.65+.35*np.abs(np.sin(x*46))))
add(fx,pop(520,.16),1.78); add(fx,.20*nz(.20,1800,8000,fall),1.80); add(fx,.24*nz(.75,900,6500,hump),1.98); add(fx,.10*nz(.5,300,1500,hump),2.05)
for k,t in enumerate((T1,T2,T3,T4)): add(fx,slide(.40),t+.02); add(fx,thud(.20),t+.30); add(fx,pop(560+70*k,.17),t+.50)
def count(t0,d,n,f0): [add(fx,tick(f0+55*k,.055*(1-.4*k/n)),t0+d*(1-(1-k/n)**.42)) for k in range(n)]
count(T1+.45,.7,22,1300); add(fx,ding(81,.05),T1+1.12)
add(fx,.20*nz(.30,700,5200,rise),T2+.62); add(fx,.26*nz(.22,350,2600,fall),T2+.92); count(T2+1.75,.7,16,1500); add(fx,ding(79,.05),T2+2.42)
for k in range(6): add(fx,coin(.055,2700+130*k),T3+1.08+.13*k)
count(T3+2.55,.6,18,1500); add(fx,ding(77,.05),T3+3.12)
for k in range(4): add(fx,thud(.24),T4+1.03+.14*k); add(fx,slide(.10,.16),T4+.95+.14*k)
count(T4+1.35,.9,24,1300); [add(fx,ding(m,.045),T4+2.25+.05*i) for i,m in enumerate((74,81,86))]
add(fx,.30*nz(2.3,240,3600,hump),17.05); add(fx,.12*nz(1.0,3000,11000,rise),T5-1.0); [add(fx,ding(m,.030,1.6),18.65+.10*i) for i,m in enumerate((74,75,78,81))]
t=tt(1.2); add(fx,.55*(np.sin(2*np.pi*(46*t+20*(1-np.exp(-t*20))/20))*np.exp(-t*4)+.22*lowp(r.standard_normal(len(t)),2200)*np.exp(-t*15)),T5); add(fx,slide(.34,.5),T5+.04); add(fx,pop(440,.18),T5+.50); count(T5+2.15,.8,24,1200); [add(fx,ding(m,.05),T5+2.95+.05*i) for i,m in enumerate((74,78,81))]
add(fx,.30*nz(1.7,300,5200,hump),TUP+.05); add(fx,thud(.28),TUP+1.62); [add(fx,ding(m,.05),TUP+1.75+.06*i) for i,m in enumerate((81,86,89))]
for k in range(4): add(fx,slide(.20,.38),TC+.16*k+.22); add(fx,thud(.24),TC+.16*k+.80)
add(fx,.24*nz(.8,700,5600,hump),31.02); add(fx,thud(.32),31.86); add(fx,pop(480,.20),31.90); add(fx,ding(86,.05),31.94)
kd=np.ones(N)
x=reverb(dr,.9,.12,3)*.92+reverb(mu,1.6,.24,5)*1.0+reverb(fx,1.3,.20,9)*1.0
n=int(D*SR); tail=x[n:n+int(.5*SR)].copy(); x=x[:n]; x[:len(tail)]+=tail*np.linspace(.8,0,len(tail))
x=np.tanh(x/np.percentile(np.abs(x),99.6)*.88)*.93; wavfile.write('snd.wav',SR,(np.stack([x,.9*x+.1*np.roll(x,290)],1)*32767).astype(np.int16)); print(len(x)/SR)
