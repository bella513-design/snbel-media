import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile; from scipy.signal import resample_poly
D=30.4; ST=1.35; BT=.675; S0=1.2; CR=10.125; RW0=11.625; FX=13.3; WH=15.1; TW=24.55; TH=25.43; TK=[16.45+ST*j for j in range(6)]; N=int((D+2)*SR); r=np.random.default_rng(31); A=np.zeros(N); V=np.zeros(N); X=np.zeros(N); HT=[2.025+ST*j for j in range(6)]+[CR]
tt=lambda d:t_(int(d*SR))
def boom(f,d,v): t=tt(d); return v*np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*26))/26*3))*np.exp(-t*(3.6/d))+v*.35*lowp(r.standard_normal(len(t)),900)*np.exp(-t*30)
def clack(k,v): t=tt(.16); f=1500/1.22**k; return v*(np.sin(2*np.pi*f*t)*np.exp(-t*70)+.7*np.sin(2*np.pi*f*2.41*t)*np.exp(-t*110)+.8*bp(r.standard_normal(len(t)),f*.8,min(f*4,16000))*np.exp(-t*120))
def tick(f,v): t=tt(.05); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*160)+.4*bp(r.standard_normal(len(t)),3000,9000)*np.exp(-t*260))
def bow(m,d,v,b=1400): 
    t=tt(d); f=note(m)*(1+.004*np.sin(2*np.pi*5.2*t)); ph=2*np.pi*np.cumsum(f)/SR; s=sum(np.sin(k*ph)/k for k in range(1,9)); return v*lowp(s,b)*np.clip(t/.12,0,1)*np.clip((d-t)/.15,0,1)
def stab(ms,d,v): x=0; [None for _ in ()]; return sum(bow(m,d,v,2600)*np.exp(-tt(d)*3.2) for m in ms)
def noise(d,f0,f1,v,up=True):
    n=int(d*SR); w=r.standard_normal(n); o=np.zeros(n); L=n/14
    for q in range(14): fc=f0*(f1/f0)**(q/13); o+=bp(w,fc*.7,min(fc*1.5,20000))*np.clip(1-np.abs(np.arange(n)-(q+.5)*L)/L,0,1)
    e=np.linspace(0,1,n)**2.2 if up else np.linspace(1,0,n)**1.6; return v*o*e/np.abs(o).max()
def bell(m,d,v): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4)+.4*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*9)+.2*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*18))
def pop(f,v): t=tt(.12); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*28)
# --- phase 1
add(A,boom(62,1.0,.75),0); add(V,stab([45,57,60],1.2,.16),0)
for k in range(30): add(X,tick(2300 if k%2 else 1750,.10+.004*k),k*BT/2)
add(X,clack(-1,.18),.30); add(X,clack(-1,.12),.52); add(X,noise(.8,300,1800,.12),S0)
root=[45,46,48,49,51,52]
for i,h in enumerate(HT[:6]):
    add(X,clack(i,.42),h); add(A,boom(84/1.09**i,.85+.12*i,.42+.075*i),h); add(A,boom(120/1.05**i,.3,.15+.035*i),h+BT); add(A,boom(135,.22,.08+.02*i),h+BT/2)
    if i>1: add(A,boom(135,.22,.13+.03*i),h+BT*1.5)
    ch=[root[i],root[i]+12,root[i]+15,root[i]+19]; add(V,stab(ch,.8 if i<5 else 1.3,.085+.012*i),h); add(V,stab(ch,.6,.045+.008*i),h+BT); add(V,bow(root[i]-12,1.35,.10+.01*i,600),h)
    q=tt(.95); add(A,(.05+.012*i)*lowp(r.standard_normal(len(q)),340)*np.sin(np.pi*np.linspace(0,1,len(q)))**1.5*(1+.5*np.sin(2*np.pi*11*q)),h+.10)
    if i>2: [add(X,shaker(.05+.015*i,r),h+s*BT/4) for s in range(8)]
add(X,noise(1.35,250,7000,.42),HT[5]); add(V,bow(64,1.35,.06,3000),HT[5])
# --- impact + aftermath
add(A,boom(40,2.2,1.25),CR); add(A,boom(70,.8,.6),CR); add(X,noise(1.3,3500,300,.5,False),CR); add(X,clack(6,.6),CR); add(X,clack(7,.22),CR+.23)
for q in range(26): d=.02+r.random()*.05; n=int(d*SR); add(X,(.05+.05*r.random())*bp(r.standard_normal(n),2500,9000)*np.hanning(n),CR+.2+r.random()*1.1)
add(V,bow(33,1.4,.12,300),CR+.1)
for q in (.75,.93): add(A,boom(50,.35,.34),CR+q)
# --- rewind of the real mix
pre=reverb(V,1.6,.25,7)+A+reverb(X,1.1,.14,3); seg=pre[int(.75*SR):int(RW0*SR)][::-1]; rw=resample_poly(seg,2,13); rw=bp(rw,200,9000); rw=rw[:int((FX-RW0)*SR)]; add(X,.85*rw/np.abs(rw).max()*np.clip(np.linspace(0,8,len(rw)),0,1),RW0); add(X,noise(FX-RW0,600,4200,.2),RW0); add(X,tick(900,.35),FX)
# --- found it : two soft questions, then the fix (C major)
for k,m in enumerate((57,60)): add(V,bow(m-12,.66,.08,700),FX+.03+BT*k); add(X,bell(m+24,.8,.05),FX+.17+BT*k)
for k in range(5): add(X,tick(1750+300*(k%2),.14),FX+.05+k*BT/2)
add(X,noise(.6,500,5200,.26),WH-.62)
for m in (72,76,79,84): add(X,bell(m,1.8,.10),WH)
add(A,boom(66,.9,.8),WH)
def bar(t,L,b,ch,j,first=False):
    add(V,bow(b,L+.03,.12,500),t); [add(V,bow(m,L+.03,.035,1800),t) for m in ch]
    for q in range(round(L/BT)):
        u=t+q*BT
        if not(first and q==0): add(A,boom(66,.5,.60 if q%2==0 else .42),u)
        add(A,clap(.28,r),u+BT/2); add(A,boom(100,.25,.20),u+BT*.75); [add(X,shaker(.05+.03*(s%2==0),r),u+s*BT/4) for s in range(4)]
        for s,m in enumerate((ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12) if q%2==0 else (ch[2]+12,ch[1]+12,ch[0]+24,ch[2]+12)): add(X,pluck(m,.35,.13,seed=j*8+q*4+s),u+s*BT/4)
P1=[(48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69)),(48,(60,64,67)),(43,(59,62,67)),(41,(60,65,69))]
for j,(b,ch) in enumerate(P1): bar(WH+ST*j,ST,b,ch,j,j==0)
add(V,bow(43,.86,.10,500),TW)
P2=[(45,(60,64,69)),(43,(59,62,67)),(48,(60,64,67)),(41,(60,65,69)),(43,(59,62,67)),(48,(60,64,67)),(48,(60,64,72))]
for j,(b,ch) in enumerate(P2): bar(TH+BT*j,BT,b,ch,j+9)
add(X,pop(620,.24),WH+.05)
for i,t in enumerate(TK): add(X,pop(560*1.122**(i+1),.24),t); add(X,bell((72,74,76,79,81,84)[i],1.0,.09),t); add(X,noise(.55,500,3600,.12),t-.55)
add(X,noise(.6,3600,400,.24,False),TW-.02)
q=tt(.9); add(A,.30*lowp(r.standard_normal(len(q)),260)*np.linspace(.1,1,len(q))**1.6*(1+.4*np.sin(2*np.pi*9*q)),TW-.02)
add(X,clack(0,.6),TH); add(A,boom(58,.9,.9),TH); [add(X,clack(1,.22*.6**k),TH+.37+.37*k) for k in range(3)]; q=tt(1.0); add(A,.16*lowp(r.standard_normal(len(q)),240)*np.linspace(1,0,len(q))**1.4,TH+.1)
for i in range(7): add(X,pop(520*1.1**i,.13),TH+.1*i+.05)
add(X,noise(1.0,400,3000,.2),TW+1.70)
for m in (72,76,79,84,88): add(X,bell(m,2.0,.075),TW+2.70)
add(X,bell(84,1.4,.10),TW+3.33); add(V,bow(48,1.1,.10,700),TH+BT*7); [add(X,bell(m,1.4,.05),TH+BT*7) for m in (72,79,84)]
x=A+reverb(V,1.6,.25,7)*1.15+reverb(X,1.1,.14,3); n=int(D*SR); x=x[:n]; f=int(.06*SR); x[-f:]*=np.linspace(1,0,f)
g=np.ones(n); g[int(RW0*SR):int(FX*SR)]*=.75; x*=g
x=np.tanh(x/np.percentile(np.abs(x),99.6)*.9)*.93; wavfile.write('snd.wav',SR,(np.stack([x,.9*x+.1*np.roll(x,300)],1)*32767).astype(np.int16)); print(len(x)/SR)
