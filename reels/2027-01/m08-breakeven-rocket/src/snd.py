import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
D=33.2; B=.588; L0,LN,GO=20.08,23.6,28.62; N=int((D+3)*SR); r=np.random.default_rng(66); dr=np.zeros(N); mu=np.zeros(N); fx=np.zeros(N); tt=lambda d:t_(int(d*SR)); PI=np.pi
def sq(m,d,v,c=2400): return lowp(saw(m,d,v),c)*env(int(d*SR),.004,d,3)
def lead(m,d,v): t=tt(d); f=note(m)*(1+.006*np.sin(2*np.pi*5.2*t)*np.clip(t/.3,0,1)); ph=2*np.pi*np.cumsum(f)/SR; return v*(np.sin(ph)+.42*np.sin(2*ph)+.22*np.sin(3*ph)+.3*np.sin(ph*1.004))*np.clip(t/.015,0,1)*np.exp(-t*(1.0/d))*np.clip((d-t)/.05,0,1)
def nz(d,lo,hi,sh): n=int(d*SR); return bp(r.standard_normal(n),lo,hi)*sh(np.linspace(0,1,n))
def boom(f,d,v): t=tt(d); return v*np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*26))/26*3))*np.exp(-t*(3.6/d))+v*.32*lowp(r.standard_normal(len(t)),900)*np.exp(-t*28)
def ding(m,v,d=1.1): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.4*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*8))
def clink(m,v): t=tt(.5); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*12)+.6*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*18)+.3*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*30))
def pop(f,v): t=tt(.12); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*30)
def tick(f,v): t=tt(.03); return v*np.sin(2*np.pi*f*t)*np.exp(-t*190)
def engine(d,v,sh,lo=60,hi=900): t=tt(d); u=t/d; return v*(bp(r.standard_normal(len(t)),lo,hi)*(1+.35*np.sin(2*np.pi*23*t))+.25*np.sin(2*np.pi*52*t))*sh(u)
def rattle(t0,n,v):
    for k in range(n): f=1700+1500*r.random(); t=tt(.09); add(fx,v*(.6+.6*r.random())*(np.sin(2*np.pi*f*t)*np.exp(-t*70)+.5*np.sin(2*np.pi*f*1.53*t)*np.exp(-t*90)),t0+k*.045+r.random()*.015)
Am,F,C,G=[57,60,64],[53,57,60],[48,52,55],[55,59,62]
def bar(t0,ch,L,beats=4):
    add(mu,pad([m+12 for m in ch],beats*B+.05,.05+.012*L,1200+260*L),t0)
    for q in range(beats): add(dr,kick(132,45,.28,.78,.16),t0+q*B)
    if L>=2: [add(mu,sq(ch[0]-12+(12 if e%2 else 0),B/2*.9,.19,800),t0+e*B/2) for e in range(beats*2)]
    if L>=3: a=ch+[ch[0]+12]; [add(mu,sq(a[s%4]+12,B/4*.85,.068,3800),t0+s*B/4) for s in range(beats*4)]
    if L>=4: [add(dr,reverb(snare(.34,.30,190,r),1.1,.45,q),t0+q*B) for q in range(1,beats,2)]; [add(dr,hat(.05,.028,r),t0+e*B/2+B/4) for e in range(beats*2)]
    if L>=5: [add(mu,sq(ch[e%3]+24,B*.8,.045,5200),t0+e*B+B/2) for e in range(beats)]
# ---- on the pad : the shop hops but will not leave
add(mu,pad([57,60,64,69],3.6,.13,1500),0); [add(mu,sq((57,64,69,72)[k%4]+12,.13,.055,2600),k*B/4) for k in range(24)]; [add(dr,kick(132,45,.28,.55,.14),k*B) for k in range(6)]
add(fx,engine(3.3,.16,lambda u:np.clip(u/.05,0,1)*np.clip((1-u)/.2,0,1)),0)
for a,d,v in ((.35,.42,.22),(1.55,.5,.30),(2.35,.36,.16)): add(fx,nz(d,300,3200,lambda x:np.sin(np.pi*x))*v,a-.04); add(fx,boom(74,.35,.42),a+d)
# ---- three weights
add(mu,pad([57,60,64],3.2,.16,1300),3.5); [add(mu,sq(45 if k%2==0 else 57,B/2*.8,.34,900),3.65+k*B/2) for k in range(10)]; [add(fx,tick(1700-250*(k%2),.16),3.65+k*B/2) for k in range(10)]
for (a,f,n,ms) in ((6.42,64,7,(45,52,57)),(8.08,52,10,(43,50,55)),(10.08,82,5,(41,48,53))):
    h=a+.42; add(fx,nz(.45,300,2600,lambda x:x**2)*.20,a-.03); add(dr,boom(f,1.0,.95),h); add(dr,boom(f*2,.3,.3),h); rattle(h+.03,n,.085); add(mu,pad(ms,1.7,.13,900),h); add(mu,bass(ms[0]-12,1.2,.24),h)
    add(fx,nz(.5,900,5000,lambda x:(1-x)**2)*.07,h)
for k in range(9): add(fx,tick(900+45*k,.10),6.9+k*.05); add(fx,tick(900+45*k,.10),8.56+k*.05); add(fx,tick(900+45*k,.10),10.56+k*.05)
add(fx,ding(69,.09),11.72); add(fx,ding(64,.08),11.80); add(fx,engine(2.35,.36,lambda u:np.sin(np.pi*np.clip(u,0,1))**.6),12.05); rattle(12.15,40,.030); add(mu,pad([45,51,57],2.5,.12,900),11.95); t=tt(2.1); add(fx,.05*np.sin(2*np.pi*np.cumsum(170+120*(t/2.1)**2)/SR)*np.sin(np.pi*t/2.1),12.1); add(fx,boom(60,.7,.6),14.3)
# ---- one piece = three tens
for i,c in enumerate((C,G,Am)): add(mu,pad([m+12 for m in c],1.75,.10,2000),14.45+i*1.7)
[add(mu,sq((60,64,67,72,67,64)[k%6]+12,.12,.050,3000),14.5+k*B/4) for k in range(33)]; [add(dr,kick(132,45,.28,.45,.12),14.5+k*B) for k in range(8)]
add(fx,nz(.4,400,3500,lambda x:np.sin(np.pi*x))*.15,14.45); add(fx,pop(330,.26),14.85); add(fx,pop(640,.22),15.36); add(fx,ding(76,.06),15.40); add(fx,pop(240,.34),15.95); add(fx,nz(.3,1500,7000,lambda x:(1-x)**2)*.13,15.95)
for i,m in enumerate((84,86,88)): add(fx,clink(m,.13),16.02+.10*i)
add(fx,pop(300,.22),16.40); add(fx,clink(76,.15),17.28); add(fx,clink(74,.15),17.42); add(fx,nz(.6,1800,8000,lambda x:np.sin(np.pi*x))*.06,18.3); [add(fx,ding(m,.055),18.42+.07*k) for k,m in enumerate((79,84,88,91))]; add(fx,pop(560,.24),18.62)
# ---- launch
add(fx,nz(1.0,300,7500,lambda x:x**2.2)*.32,L0-1.0); add(fx,nz(.55,500,4000,lambda x:np.sin(np.pi*x))*.14,19.5); [add(dr,snare(.10+.05*k,.16,190,r),19.45+k*.10) for k in range(6)]
add(dr,boom(44,1.8,1.05),L0); add(fx,engine(3.7,.46,lambda u:np.clip(u/.03,0,1)*(1-.72*u)*np.clip((1-u)/.12,0,1),50,1400),L0-.05); rattle(L0+.1,12,.05)
bar(L0,F,5,3); bar(L0+3*B,G,5,3)
for q,m,d in ((0,81,1),(1,84,.5),(1.5,83,.5),(2,81,1),(3,83,1),(4,86,.5),(4.5,88,.5),(5,91,1)): add(mu,lead(m,d*B*1.05,.12),L0+q*B)
for i in range(38): add(fx,clink(84+(0,4,7,12,16)[i%5],.022),L0+.5+i*.074)
# ---- weightless on the line
add(dr,boom(52,1.2,.6),LN); [add(fx,ding(m,.09,2.0),LN+.10+.03*i) for i,m in enumerate((72,76,79,84))]
for i,(c,d) in enumerate((([60,64,67,71],1.75),([57,60,64,67],1.75),([53,57,60,64],1.6))): add(mu,pad([m+12 for m in c],d,.12,2200),LN+i*1.68)
for k in range(17): add(fx,ding((84,91,88,95,86,93)[k%6],.030,1.4),LN+.25+k*B/2)
for k in range(8): add(dr,kick(120,42,.35,.32,.08),LN+.02+k*B)
add(fx,pop(560,.22),25.37); add(fx,ding(79,.07),25.40); add(fx,pop(420,.22),25.92); add(fx,ding(74,.07),25.95); add(fx,nz(.6,400,3000,lambda x:np.sin(np.pi*x))*.11,27.0); add(fx,pop(640,.22),27.38); add(fx,nz(1.3,300,8000,lambda x:x**2.2)*.30,GO-1.3)
# ---- the 251st piece
add(dr,boom(44,1.6,1.0),GO); add(fx,engine(1.9,.36,lambda u:np.clip(u/.03,0,1)*(1-u)**.8,50,1600),GO); [add(fx,ding(m,.085,1.8),GO+.03*i) for i,m in enumerate((76,81,84,88))]; rattle(GO+.02,8,.06)
bar(GO,F,6,2); bar(GO+2*B,G,6,2); bar(GO+4*B,Am,5,2); bar(GO+6*B,C,4,1)
for q,m,d in ((0,84,1),(1,88,.5),(1.5,86,.5),(2,83,1),(3,86,1),(4,84,1),(5,88,1),(6,91,1.6)): add(mu,lead(m,d*B*1.05,.115),GO+q*B)
for i in range(16): add(fx,clink(84+(0,4,7,12)[i%4],.032),GO+.35+.10*i)
for k,a in enumerate((30.45,30.87,31.29)): add(fx,pop(480*1.13**k,.26),a+.04); add(fx,ding((79,83,88)[k],.075),a+.08); 
for a in (30.68,31.10): add(fx,tick(1300,.22),a)
add(mu,pad([60,64,67,72],1.6,.12,2600),GO+7*B)
x=reverb(dr,.9,.09,3)*.92+reverb(mu,1.5,.22,5)*1.02+reverb(fx,1.4,.18,9)
n=int(D*SR); x=x[:n]; f=int(.3*SR); x[-f:]*=np.linspace(1,0,f)
x=np.tanh(x/np.percentile(np.abs(x),99.6)*.88)*.93; wavfile.write('snd.wav',SR,(np.stack([x,.92*x+.08*np.roll(x,260)],1)*32767).astype(np.int16)); print(len(x)/SR)
for a,z in ((0,3.4),(3.5,6.3),(6.4,11.5),(11.6,14.3),(14.5,19.4),(20.1,23.5),(23.7,28.4),(28.7,33)): y=x[int(a*SR):int(z*SR)]; print(a,z,'rms',round(float(np.sqrt((y**2).mean())),3))
