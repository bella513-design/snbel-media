import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
b=.6; D=28.4; N=int((D+3)*SR); r=np.random.default_rng(21); dr=np.zeros(N); mu=np.zeros(N); un=np.zeros(N); fx=np.zeros(N); tt=lambda d:t_(int(d*SR))
TD=[3.35,4.95,6.55,8.10]; POP=12.05; BT=[17.15,17.95,18.75]
def dum(v): t=tt(.42); return v*(np.sin(2*np.pi*(82*t+46*(1-np.exp(-t*30))/30))*np.exp(-t*9)+.25*lowp(r.standard_normal(len(t)),700)*np.exp(-t*40))
def tek(v,f=1500): t=tt(.12); return v*(bp(r.standard_normal(len(t)),f,9000)*np.exp(-t*60)+.6*np.sin(2*np.pi*f*.62*t)*np.exp(-t*75))
def riq(v): t=tt(.16); return v*bp(r.standard_normal(len(t)),5500,14000)*np.exp(-t*26)*(1+.5*np.sin(2*np.pi*31*t))
def oud(m,d,v,seed): return pluck(m,d,v,seed=seed)+pluck(m+.06,d,v*.7,seed=seed+77)
def groove(B,t0,beats,full=1.):
    for q in range(int(beats)):
        t=t0+q*b; k=q%4
        if k==0: add(B,dum(.80*full),t); add(B,tek(.28*full),t+b/2)
        if k==1: add(B,tek(.28*full),t+b/2); add(B,tek(.11*full,2100),t+b*.75)
        if k==2: add(B,dum(.70*full),t); add(B,tek(.10*full,2100),t+b*.5)
        if k==3: add(B,tek(.32*full),t); add(B,tek(.12*full,2300),t+b*.5); add(B,tek(.12*full,2300),t+b*.75)
        for s in range(4): add(B,riq((.070 if s%2 else .042)*full),t+s*b/4)
kurd=[62,63,65,67,69,70,72,74]; ajam=[60,62,64,65,67,69,71,72,74,76]
# --- on deck : a few loose notes
for i,(t,k) in enumerate(((0,4),(.6,3),(.9,2),(1.2,1),(1.65,0))): add(mu,oud(kurd[k],1.3,.25,i),t)
add(mu,pad([50,57,62],2.6,.09,1000),0)
# --- sinking : everything muffled, one falling phrase per day
groove(un,2.55,12,.62)
for i,T in enumerate(TD):
    for j,(q,k) in enumerate(((0,7-i),(.5,6-i),(1,5-i),(1.75,4-i))): add(un,oud(kurd[k],1.4,.34,30+i*5+j),T-.10+q*b)
    add(un,pluck((43,41,39,38)[i],1.6,.42,seed=60+i),T-.10); add(un,pad([(55,53,51,50)[i],(62,60,58,57)[i]],1.7,.11,900),T-.10)
add(un,pad([38,45,50],2.0,.14,500),9.2)
# --- the wave : full maqsum
groove(dr,POP,6,1.0); add(dr,dum(1.0),POP)
for i,(q,k) in enumerate(((0,7),(.5,6),(1,5),(1.5,6),(2,4),(2.5,3),(2.75,4),(3,3),(3.5,2),(4,3),(4.5,1),(5,0))): add(mu,oud(kurd[k]+(12 if q<1 else 0),.9,.27,80+i),POP+q*b)
for q in range(0,6,2): add(mu,pluck((38,43,38)[q//2],1.0,.36,seed=100+q),POP+q*b)
add(mu,pad([50,57,62],3.4,.09,1500),POP)
# --- the light : major, one idea per buoy
add(mu,pad([48,55,60,64],1.9,.12,1500),15.55); [add(mu,oud(m,1.3,.22,120+i),15.65+.20*i) for i,m in enumerate((60,64,67,72,76))]
G=16.85; groove(dr,G,9,.82)
mel=[(0,4),(.5,5),(1,7),(1.5,5),(2,4),(2.75,3),(3,2),(3.5,4),(4,3),(4.5,4),(5,5),(5.5,7),(6,8),(6.5,7),(7,5),(7.5,4),(8,4),(8.5,5)]
for i,(q,k) in enumerate(mel): add(mu,oud(ajam[k],.9,.25,140+i),G+q*b)
for q,m in ((0,48),(2,43),(4,41),(6,43),(8,48)): add(mu,pluck(m-0,1.1,.34,seed=170+q),G+q*b); add(mu,pad([m+12,m+16 if m!=43 else m+16,m+19],1.25,.065,1600),G+q*b)
# --- dawn : the tune opens up
H2=22.85; groove(dr,H2,8,1.0)
mel2=[(0,7),(.5,8),(1,9),(1.75,8),(2,7),(2.5,5),(3,7),(4,8),(4.5,7),(5,5),(5.5,4),(6,5),(6.5,7),(7,7)]
for i,(q,k) in enumerate(mel2): add(mu,oud(ajam[k],1.0,.28,200+i),H2+q*b); add(mu,.35*oud(ajam[k]-12,1.0,.22,230+i),H2+q*b)
for q,m in ((0,48),(2,45),(4,41),(6,43)): add(mu,pluck(m,1.2,.38,seed=250+q),H2+q*b); add(mu,pad([m+12,m+19,m+24],1.3,.085,2000),H2+q*b)
add(dr,dum(1.0),H2+8*b); add(mu,oud(72,1.4,.32,300),H2+8*b); add(mu,oud(60,1.4,.30,301),H2+8*b); add(mu,pluck(36,1.4,.40,seed=302),H2+8*b); add(mu,pad([60,64,67,72],1.2,.09,2000),H2+8*b)
# --- fx
def nz(d,lo,hi,sh): n=int(d*SR); return bp(r.standard_normal(n),lo,hi)*sh(np.linspace(0,1,n))
def sea(a,z,v,lo=180,hi=1500):
    n=int((z-a)*SR); t=np.arange(n)/SR; w=bp(r.standard_normal(n),lo,hi)*(.55+.45*np.sin(2*np.pi*.19*t+r.random()*6)); f=np.clip(np.minimum(t/.5,(t[-1]-t)/.5),0,1); return v*w*f
add(fx,sea(0,2.6,.10),0); add(fx,sea(0,9.6,.13,40,260),1.9); add(fx,sea(0,17.0,.075),11.4)
def ding(m,v,d=1.1): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.4*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*8))
def pop(f,v): t=tt(.11); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*30)
def blub(f,v): t=tt(.10); return v*np.sin(2*np.pi*np.cumsum(f*(1+1.3*t/.10))/SR)*np.hanning(len(t))
def bell(v,f=392): t=tt(2.6); return v*sum(a*np.sin(2*np.pi*f*q*t+.3*i)*np.exp(-t*k) for i,(q,a,k) in enumerate(((.5,.55,1.2),(1,1,1.7),(1.19,.5,2.2),(1.5,.38,2.6),(2,.55,3.2),(2.74,.3,5),(3.76,.18,8))))*np.clip(t/.003,0,1)
def plop(v): t=tt(.30); return v*(np.sin(2*np.pi*np.cumsum(260*np.exp(-t*9)+90)/SR)*np.exp(-t*12)+.35*bp(r.standard_normal(len(t)),700,5000)*np.exp(-t*16))
sp=lambda x:(.35+.65*np.abs(np.sin(x*np.pi*4.2)))*np.clip(x*30,0,1)*np.clip((1-x)*20,0,1)
add(fx,.13*nz(1.0,2600,7500,sp),.08); add(fx,pop(420,.20),1.10); add(fx,ding(88,.04),1.14); add(fx,plop(.55),2.05); add(fx,.20*nz(.5,900,6000,lambda x:(1-x)**2),2.06)
for i in range(26): t0=2.35+i*.27; add(fx,blub(260+240*r.random(),.045+.03*r.random()),t0+.1*r.random())
for i,T in enumerate(TD): add(fx,ding((79,77,75,74)[i],.06),T); add(fx,.09*nz(.22,1800,6000,lambda x:np.hanning(len(x))),T+.45)
t=tt(1.3); add(fx,.10*np.sin(2*np.pi*np.cumsum(150+70*np.sin(np.pi*t/1.3)**2+4*np.sin(2*np.pi*5*t))/SR)*np.hanning(len(t)),5.05)
add(fx,.16*lowp(r.standard_normal(int(.4*SR)),420)*np.exp(-tt(.4)*10),9.22)
for k,(q,v) in enumerate(((0,.42),(.38,.30),(.76,.25),(1.14,.18))): add(fx,bell(v),10.05+q)
for i in range(34): add(fx,blub(320+520*r.random(),.05+.05*r.random()),10.95+1.05*r.random())
add(fx,.24*nz(1.35,300,5200,lambda x:np.sin(np.pi*x)**1.3*(.4+.6*x)),10.95)
add(fx,.42*nz(1.1,250,6500,lambda x:np.clip(x*40,0,1)*(1-x)**2.2),POP-.02); add(fx,pop(520,.30),POP+.40); add(fx,.16*nz(.45,1200,7000,lambda x:np.sin(np.pi*x)),POP+.45)
add(fx,.5*dum(1.0),POP+1.93); add(fx,.30*tek(1.0,900),POP+2.05)
add(fx,.13*nz(.4,900,5200,lambda x:np.sin(np.pi*x)),15.38)
add(fx,pop(240,.28),16.05); [add(fx,ding(m,.06),16.08+.04*i) for i,m in enumerate((76,83,88))]
for i,T in enumerate(BT): add(fx,pop(520*1.12**i,.24),T); add(fx,ding((79,83,86)[i],.085),T+.04); add(fx,.07*nz(.7,500,3200,lambda x:np.sin(np.pi*x)),T-.62)
add(fx,pop(700,.20),19.87); add(fx,ding(88,.07),19.90); add(fx,ding(91,.05),20.0)
for i in range(3): add(fx,pop(620/1.12**i,.12),22.75+.1*i)
add(fx,.16*nz(1.1,400,4200,lambda x:np.sin(np.pi*x)**1.2),23.72); add(fx,.20*lowp(r.standard_normal(int(.3*SR)),700)*np.exp(-tt(.3)*14),24.70)
for i in range(3): add(fx,ding((79,83,86)[i],.07),24.80+.28*i)
und=reverb(lowp(un,1500),1.8,.32,6); x=reverb(dr,.9,.12,3)*.92+reverb(mu,1.6,.24,5)*1.0+und*1.15+reverb(fx,1.4,.22,9)*1.05
n=int(D*SR); x=x[:n]; f=int(.25*SR); x[-f:]*=np.linspace(1,0,f); g=np.ones(n); a,z=int(2.1*SR),int(10.9*SR); g[a:z]=1.22; x*=g
x=np.tanh(x/np.percentile(np.abs(x),99.6)*.88)*.93; wavfile.write('snd.wav',SR,(np.stack([x,.9*x+.1*np.roll(x,290)],1)*32767).astype(np.int16)); print(len(x)/SR)
