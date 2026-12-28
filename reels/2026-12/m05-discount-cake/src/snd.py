import sys,numpy as np; sys.path.insert(0,'/home/claude/engine/scripts'); from styles import *
from scipy.io import wavfile
b=.6; D=29.6; N=int((D+3)*SR); r=np.random.default_rng(33); dr=np.zeros(N); mu=np.zeros(N); ch=np.zeros(N); fx=np.zeros(N); tt=lambda d:t_(int(d*SR))
JT=[4.35+.15*i for i in range(10)]; TUG,LAND,LIFT,EAT,C2,OUT,BD=12.95,14.45,14.85,18.25,20.35,23.55,24.15
F=[53,57,60,64]; G=[55,59,62,65]; A=[57,60,64,67]; C=[48,55,60,64]
def stab(ms,d,v,cut):  # future-bass chord : detuned saws that breathe in
    n=int(d*SR); t=t_(n); x=sum(saw(m+12,d,.05,.16,3) for m in ms); return v*lowp(x,cut)*np.minimum(1,t/(d*.45))**1.6*np.clip((d-t)/.03,0,1)
def mar(m,v,d=.55): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*8)+.35*np.sin(2*np.pi*3.93*f*t)*np.exp(-t*26)+.12*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*60))
def groove(t0,bars,lv,prog,cut=2600):
    for k in range(bars):
        a=t0+k*4*b; c=prog[k%len(prog)]
        if a>D: break
        for q in range(8): add(ch,stab(c,b/2,.95*lv,cut*(1+.35*(q%2))),a+q*b/2)
        add(dr,kick(150,48,.3,.72*lv),a); add(dr,kick(150,48,.3,.55*lv),a+1.5*b); add(dr,kick(150,48,.3,.60*lv),a+2.5*b)
        for q in (1,3): add(dr,clap(.34*lv,r),a+q*b)
        for e in range(8): add(dr,hat(.045*lv,.03,r),a+e*b/2+b/4)
        add(mu,bass(c[0]-12,1.4*b,.34*lv),a); add(mu,bass(c[0]-12,.9*b,.30*lv),a+2.5*b)
# opening : marimba and one soft pulse
for i,(q,m) in enumerate(((0,72),(.5,76),(1,79),(1.5,76),(2,84),(3,79),(3.5,76),(4,77),(4.5,81),(5,84),(5.5,81),(6,79))): add(mu,mar(m,.20),q*b)
add(ch,pad([60,64,67],2.5,.09,1500),0); add(ch,pad([57,60,65],1.9,.09,1500),2.35); [add(dr,kick(140,48,.3,.42),q*b) for q in (0,2,4)]; [add(dr,clap(.14,r),q*b) for q in (1,3,5)]
# counting the price
G1=4.35-.15; groove(G1,2,.80,[F,G]); 
for i,(q,m) in enumerate(((4,84),(5,81),(5.5,79),(6,81),(7,79))): add(mu,mar(m,.13),G1+q*b)
# where did it go : only a clock and muted chords
for k in range(8): add(dr,hat(.05,.03,r),9.55+k*b); add(mu,mar((69,72,69,76)[k%4],.11,.4),9.55+k*b)
add(ch,pad([57,60,64],2.6,.10,900),9.4); add(ch,pad([53,57,62],2.6,.10,900),11.9); add(mu,bass(45,1.8,.26),9.5); add(mu,bass(41,1.8,.26),11.9)
# off it goes, then the bite
G2=15.0; groove(G2,2,.88,[A,F],3200)
for q,m in ((0,76),(1,79),(1.5,81),(2.5,79),(3,76),(4,72),(4.5,74)): add(mu,mar(m+12,.10),G2+q*b)
# twice the work
G3=20.05; groove(G3,1,.80,[C]); groove(G3+4*b,1,.62,[G])
for q in range(6): add(mu,mar((72,76,79,76,74,79)[q],.13),G3+q*b)
# the board : bright and open
G4=24.4; groove(G4,2,.95,[F,C],3800)
for q,m in ((0,81),(.5,84),(1,88),(2,86),(2.5,84),(3,81),(4,84),(4.5,86),(5,88),(6,91),(7,88)): add(mu,mar(m,.12),G4+q*b); 
add(ch,pad([60,64,67,72],1.6,.10,2600),G4+7.6*b); add(mu,mar(96,.10,1.2),G4+8*b); add(dr,kick(140,46,.4,.7),G4+8*b); add(mu,bass(36,1.0,.30),G4+8*b)
# ---- effects
def nz(d,lo,hi,sh): n=int(d*SR); return bp(r.standard_normal(n),lo,hi)*sh(np.linspace(0,1,n))
def ding(m,v,d=1.1): t=tt(d); f=note(m); return v*(np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.4*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*8))
def pop(f,v): t=tt(.11); return v*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*45)))/SR)*np.exp(-t*30)
def thud(v,f=95): t=tt(.28); return v*(np.sin(2*np.pi*(f*t+f*.4*(1-np.exp(-t*35))/35))*np.exp(-t*15)+.30*lowp(r.standard_normal(len(t)),900)*np.exp(-t*45))
def slide(d,f0,f1,v): t=tt(d); u=t/d; f=f0*(f1/f0)**(u**1.2)*(1+.012*np.sin(2*np.pi*7*t)); return v*np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.clip(u,0,1))**.6
def squeak(v,f=900,d=.16): t=tt(d); f_=f*(1+.35*np.sin(2*np.pi*9*t)); x=np.sin(2*np.pi*np.cumsum(f_)/SR); return v*np.tanh(2*x)*np.hanning(len(t))
for t0 in (.12,1.5,2.7): add(fx,squeak(.028,700+90*r.random()),t0)
S=[72,74,76,77,79,81,83,84,86,88]
for i,T in enumerate(JT): add(fx,thud(.24),T+.40); add(fx,mar(S[i],.16,.4),T+.02)
add(fx,pop(520,.20),6.2); add(fx,ding(79,.05),6.24); add(fx,pop(640,.20),7.95); add(fx,ding(84,.06),7.99); add(fx,ding(88,.05),8.10)
add(fx,.10*nz(.7,500,3500,lambda x:np.sin(np.pi*x)),9.6); add(fx,.16*nz(.22,2500,9000,lambda x:(1-x)**2),10.0); add(fx,pop(460,.18),10.14); add(fx,pop(760,.18),11.15)
add(fx,pop(900,.16),12.77); [add(fx,squeak(.055,520+60*k,.18),TUG+.05+k*.35) for k in range(2)]; [add(fx,thud(.18,120),TUG+.12+k*.35) for k in range(2)]; add(fx,.5*pop(230,.40),13.22); add(fx,.5*pop(180,.40),13.34)
add(fx,.10*nz(.7,500,3800,lambda x:np.sin(np.pi*x)),13.85); add(fx,pop(980,.18),LAND-.02); add(fx,pop(1250,.14),LAND+.08)
add(fx,slide(1.15,330,1150,.10),LIFT); add(fx,.13*nz(1.2,400,5000,lambda x:np.sin(np.pi*x)**1.3),LIFT); add(fx,pop(300,.32),LIFT+.02)
def gulp(v): t=tt(.30); f=420*np.exp(-t*5)+90; return v*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)*np.clip(t/.01,0,1)
add(fx,slide(.45,500,900,.07),EAT-.05); add(fx,gulp(.60),EAT+.50); [add(fx,.17*nz(.07,1800,9000,lambda x:(1-x)**2),EAT+.62+.13*k) for k in range(5)]
add(fx,.16*nz(.22,2500,9000,lambda x:(1-x)**2),18.75); add(fx,pop(300,.24),19.02); add(fx,slide(.8,700,1500,.045),19.35)
add(fx,.16*nz(.75,250,3000,lambda x:np.sin(np.pi*x)**1.2),C2); add(fx,thud(.55,80),C2+.62); add(fx,pop(560,.20),21.27); add(fx,pop(660,.20),21.45); add(fx,ding(81,.06),22.12)
add(fx,.18*nz(.8,250,3200,lambda x:np.sin(np.pi*x)**1.2),OUT)
add(fx,.14*nz(.32,600,3500,lambda x:x**1.5),BD-.05); add(fx,thud(.40,130),BD+.32); add(fx,thud(.10,150),BD+.62); [add(fx,mar(84+k%3*2,.05,.25),BD+.78+.03*k) for k in range(10)]
add(fx,pop(520,.24),25.5); add(fx,ding(84,.08),25.72); add(fx,ding(91,.07),26.02); add(fx,pop(420,.26),26.77); add(fx,pop(260,.30),27.05); add(fx,.13*nz(.5,2500,9000,lambda x:(1-x)**2.2),27.06)
for i in range(6): add(fx,ding((88,91,96,93,100,96)[i],.028,.7),27.1+.14*i)
x=reverb(dr,.8,.10,3)*.95+reverb(mu,1.4,.20,5)*1.05+reverb(ch,1.6,.22,7)*.92+reverb(fx,1.3,.18,9)*1.1
n=int(D*SR); x=x[:n]; f=int(.3*SR); x[-f:]*=np.linspace(1,0,f)
x=np.tanh(x/np.percentile(np.abs(x),99.6)*.88)*.93; wavfile.write('snd.wav',SR,(np.stack([x,.9*x+.1*np.roll(x,290)],1)*32767).astype(np.int16)); print(len(x)/SR)
for a,z in ((0,4),(4.2,9.4),(9.5,14.4),(15,19.8),(20,24),(24.4,29)): y=x[int(a*SR):int(z*SR)]; print(a,z,'rms',round(float(np.sqrt((y**2).mean())),3))
