import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
D=33.4; b=.5947; BELL,SW,GT=11.35,26.35,28.35; N=int((D+3)*SR); r=np.random.default_rng(41); A=np.zeros(N); V=np.zeros(N); X=np.zeros(N); tt=lambda d:t_(int(d*SR))
def boom(f,d,v): t=tt(d); return v*np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*26))/26*3))*np.exp(-t*(3.6/d))+v*.3*lowp(r.standard_normal(len(t)),900)*np.exp(-t*30)
def bow(m,d,v,c=1400): t=tt(d); f=note(m)*(1+.004*np.sin(2*np.pi*5.2*t)); ph=2*np.pi*np.cumsum(f)/SR; s=sum(np.sin(k*ph)/k for k in range(1,9)); return v*lowp(s,c)*np.clip(t/.12,0,1)*np.clip((d-t)/.15,0,1)
def stac(m,v,d=.26,c=2600): t=tt(d); f=note(m); ph=2*np.pi*f*t; s=sum(np.sin(k*ph)/k for k in range(1,10)); return v*lowp(s,c)*np.clip(t/.006,0,1)*np.exp(-t*13)
def trem(m,d,v,c=2200): t=tt(d); return bow(m,d,v,c)*(.62+.38*np.sin(2*np.pi*11*t))
def bell(m,d,v): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4)+.4*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*9)+.2*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*18))
def gong(v,f=196.): t=tt(3.4); return v*sum(a*np.sin(2*np.pi*f*q*t+q)*np.exp(-t*k) for q,a,k in ((.5,.8,.9),(1,1,1.1),(1.19,.55,1.5),(1.5,.45,1.7),(2,.6,2.2),(2.74,.35,3.2),(3.76,.22,5),(5.4,.12,8)))*np.clip(t/.002,0,1)
def nz(d,lo,hi,sh): n=int(d*SR); return bp(r.standard_normal(n),lo,hi)*sh(np.linspace(0,1,n))
def tick(f,v): t=tt(.05); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*160)+.4*bp(r.standard_normal(len(t)),3000,9000)*np.exp(-t*260))
def pop(f,v): t=tt(.12); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*28)
def flick(v): t=tt(.035); return v*(bp(r.standard_normal(len(t)),1400,7500)*np.exp(-t*170)+.5*np.sin(2*np.pi*(520+260*r.random())*t)*np.exp(-t*190))
def flips(t0,v=.16):  # split-flap clatter that thins out as the digits settle
    for i in range(5):
        for k in range(6+i*2): add(X,flick(v*(.7+.5*r.random())),t0+.03*i+k/17+r.random()*.008)
def whistle(v,d=1.0): t=tt(d); e=np.clip(t/.07,0,1)*np.clip((d-t)/.25,0,1); w=1-.03*np.exp(-t*9); return e*v*(sum(np.sin(2*np.pi*np.cumsum(note(m)*w*np.ones(len(t)))/SR) for m in (74,77,81))/3+.10*bp(r.standard_normal(len(t)),1500,6000))
def chuff(v): return v*nz(.16,300,3200,lambda x:np.exp(-x*6)*np.clip(x/.05,0,1))
def thud(v,f=95): t=tt(.26); return v*(np.sin(2*np.pi*(f*t+f*.4*(1-np.exp(-t*35))/35))*np.exp(-t*15)+.25*lowp(r.standard_normal(len(t)),900)*np.exp(-t*45))
# ---- before midnight : clock and low strings
for k in range(12): add(X,tick(2100 if k%2 else 1650,.17 if k<4 else .10),float(k))
for m in (45,52): add(V,bow(m,3.5,.09,700),0)
add(V,trem(72,1.6,.028),1.5); add(V,trem(71,1.7,.028),2.6); add(X,nz(.9,300,2600,lambda x:x**1.6)*.10,2.55)
PR=[(45,(57,60,64)),(41,(57,60,65)),(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69))]
for j,(lo,ch) in enumerate(PR):
    t0=3.5+j*2*b; add(V,bow(lo-0,2*b,.10,600),t0); add(A,boom(66,.6,.50),t0); add(A,boom(110,.25,.16),t0+1.5*b)
    for s in range(8):
        m=(ch[0],ch[1],ch[2],ch[1])[s%4]; add(V,stac(m,.085 if s%4 else .12),t0+s*b/4)
        add(A,shaker(.045+.02*(s%2==0),r),t0+s*b/4)
flips(3.5); flips(5.72); flips(7.82)
for t0,m in ((4.4,76),(6.62,74),(8.72,79)): add(X,bell(m,1.0,.06),t0); add(X,bell(m+5,1.0,.045),t0+.07)
add(X,pop(330,.24),8.32); add(X,nz(.25,400,2600,lambda x:np.sin(np.pi*x))*.12,8.75); add(X,nz(.65,500,4200,lambda x:np.sin(np.pi*x)**1.3)*.13,9.55); add(X,pop(760,.22),10.2); add(X,thud(.40,130),10.42); add(X,tick(1200,.30),10.44); [add(X,bell(m,1.0,.045),10.44+.05*i) for i,m in enumerate((76,81,84))]
# ---- midnight
add(X,nz(.5,300,5000,lambda x:x**2.4)*.16,BELL-.5); add(X,gong(.36),BELL); add(X,gong(.27),BELL+.62); add(A,boom(44,1.8,.80),BELL); add(V,bow(33,2.0,.11,400),BELL); add(V,trem(76,1.9,.020),BELL+.1)
# ---- the zeros
for t0,ms,lo in ((13.40,(57,60,63),45),(15.10,(56,59,62),44)):
    add(A,boom(52,1.0,.62),t0); add(V,bow(lo-12,1.6,.11,420),t0); [add(V,trem(m,1.6,.034,1800),t0) for m in ms]; flips(t0+.05,.21)
    for k in range(7): add(X,pop(620/1.13**k,.12),t0+.30+.09*k)
    add(X,pop(150,.34),t0+1.0)
flips(16.35,.18)
# ---- the train : chug, strings, whistle
add(X,whistle(.085,.42),16.45); add(X,whistle(.085,.62),16.95); add(X,nz(1.0,300,2400,lambda x:(1-x)**1.4)*.14,17.0)
T0=17.05; PT=[(45,(57,60,64)),(45,(57,60,64)),(41,(57,60,65)),(41,(57,60,65)),(48,(60,64,67)),(48,(60,64,67)),(43,(59,62,67)),(43,(59,62,67)),(45,(60,64,69)),(45,(60,64,69)),(41,(60,65,69)),(41,(60,65,69)),(43,(59,62,67)),(43,(59,62,67)),(43,(59,62,67)),(43,(59,62,67)),(43,(59,65,67)),(43,(59,65,67)),(43,(59,65,67))]
for q,(lo,ch) in enumerate(PT):
    u=T0+q*b; lv=.78 if q<2 else 1; add(A,boom(66,.45,.56*lv),u); add(A,clap(.20*lv,r),u+b/2) if q>2 else None
    add(V,bow(lo,b+.03,.11,520),u); [add(V,bow(m,b+.03,.026,1700),u) for m in ch]
    for s in range(4): add(X,chuff((.20,.10,.15,.10)[s]*lv),u+s*b/4); add(V,stac((ch[0]+12,ch[2],ch[1]+12,ch[2])[s],.075),u+s*b/4)
MEL=[(3.2,76),(4,77),(5,79),(6.2,81),(7,79),(8.2,76),(9,77),(10.2,79),(11,81),(12,84),(13,83),(14.2,86)]
for q,m in MEL: add(V,bow(m,b*.95,.040,3000),T0+q*b); add(X,bell(m+12,.8,.022),T0+q*b)
for k in range(9): add(X,tick(700+60*(k%2),.10),17.2+k*.215)
for h in (19.25,21.35,23.2,24.6): add(X,nz(.3,500,3000,lambda x:np.sin(np.pi*x))*.10,h-.95); add(X,pop(420,.26),h+.02); add(X,thud(.42,120),h+.42); add(X,nz(.28,500,3000,lambda x:np.sin(np.pi*x))*.12,h+.62); add(X,thud(.18,170),h+1.0); add(X,bell(84,.9,.055),h+.80); add(X,bell(88,.9,.045),h+.88)
for a,c in ((20.7,21.2),(22.7,23.0),(24.0,24.3)): 
    for k in range(4): add(X,tick(720+70*(k%2),.08),a+k*.13)
add(X,whistle(.10,.95),25.3)
# ---- tunnel, then day breaks at the gate
add(X,nz(1.2,80,700,lambda x:np.sin(np.pi*x)**1.2)*.42,SW-.6); add(X,nz(1.7,300,7000,lambda x:x**2.2)*.26,GT-1.7); [add(V,trem(m,2.0,.03,2600),GT-2.0) for m in (67,71,74,79)]
add(A,boom(50,1.6,.95),GT); add(X,nz(1.1,3000,9000,lambda x:(1-x)**2)*.16,GT); [add(X,bell(m,1.8,.075),GT+.03*i) for i,m in enumerate((72,76,79,84,88))]
PD=[(48,(60,64,67)),(48,(60,64,67)),(43,(59,62,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,62,67)),(43,(59,62,67))]
for q,(lo,ch) in enumerate(PD):
    u=GT+q*b
    if q: add(A,boom(66,.45,.58),u)
    add(A,clap(.24,r),u+b/2); add(V,bow(lo,b+.03,.12,560),u); add(V,bow(lo-12,b+.03,.07,300),u); [add(V,bow(m+12,b+.03,.030,2400),u) for m in ch]
    for s in range(4): add(X,chuff((.16,.08,.12,.08)[s]),u+s*b/4); add(V,stac((ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12)[s],.085),u+s*b/4)
for q,m in ((0,84),(1,83),(1.5,84),(2,86),(3,83),(4,84),(5,81),(6,83),(7,86)): add(V,bow(m,b*.95,.045,3200),GT+q*b); add(X,bell(m,.9,.03),GT+q*b)
add(X,nz(.4,600,3500,lambda x:x**1.5)*.14,30.2); add(X,thud(.36,130),30.62)
for i in range(3): add(X,pop(620*1.12**i,.24),30.87+.42*i); add(X,bell((84,86,91)[i],1.0,.075),30.90+.42*i)
E_=GT+8*b; add(A,boom(48,1.4,.85),E_); [add(V,bow(m,1.0,.045,2600),E_) for m in (60,64,67,72,76)]; add(V,bow(36,1.0,.12,500),E_); [add(X,bell(m,1.6,.055),E_+.04*i) for i,m in enumerate((72,79,84,91))]
x=A+reverb(V,1.6,.26,7)*1.12+reverb(X,1.3,.17,3); n=int(D*SR); x=x[:n]; f=int(.25*SR); x[-f:]*=np.linspace(1,0,f)
x=np.tanh(x/np.percentile(np.abs(x),99.6)*.9)*.93; wavfile.write('snd.wav',SR,(np.stack([x,.9*x+.1*np.roll(x,300)],1)*32767).astype(np.int16)); print(len(x)/SR)
for a,z in ((0,3.4),(3.5,10.6),(11.3,13.3),(13.4,16.9),(17.1,25),(25.5,28.3),(28.4,33)): y=x[int(a*SR):int(z*SR)]; print(a,z,'rms',round(float(np.sqrt((y**2).mean())),3))
