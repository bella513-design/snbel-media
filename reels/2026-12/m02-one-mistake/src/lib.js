// shared 2D motion kit — SNBEL palette
const W=1080,H=1920,B=14/30,PI=Math.PI;
const P={k0:'#00141f',k1:'#002333',k2:'#063042',k3:'#0B3B50',k4:'#0f5068',em:'#10B77F',em2:'#0B7A55',em3:'#0F5A52',emL:'#46E6AE',si:'#C9D6DC',siL:'#E6EEF1',si2:'#8FB0BD',am:'#F2A93B',amL:'#FFDD9A',amD:'#C0760F',amX:'#8a5208'};
const cl=x=>Math.max(0,Math.min(1,x)),lerp=(a,b,u)=>a+(b-a)*u,sm=x=>{x=cl(x);return x*x*(3-2*x)},eo=x=>1-(1-cl(x))**3,ei=x=>cl(x)**2.4,io=x=>{x=cl(x);return x<.5?4*x**3:1-(-2*x+2)**3/2},bk=(x,s=1.9)=>{x=cl(x)-1;return 1+(s+1)*x**3+s*x*x};
const seg=(t,a,b)=>cl((t-a)/(b-a)),damp=(t,t0,f,d)=>t<t0?0:Math.sin((t-t0)*f)*Math.exp(-(t-t0)*d);
function kf(K,t,e=io){if(t<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++)if(t<K[i][0]){const a=K[i-1],b=K[i],u=e((t-a[0])/(b[0]-a[0]));return a.slice(1).map((v,j)=>lerp(v,b[j+1],u))}return K[K.length-1].slice(1)}
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const lg=(g,x0,y0,x1,y1,...s)=>{const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach((c,i)=>q.addColorStop(Array.isArray(c)?c[0]:i/(s.length-1),Array.isArray(c)?c[1]:c));return q};
const rg=(g,x,y,r,...s)=>{const q=g.createRadialGradient(x,y,0,x,y,r);s.forEach((c,i)=>q.addColorStop(Array.isArray(c)?c[0]:i/(s.length-1),Array.isArray(c)?c[1]:c));return q};
const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
const circ=(g,x,y,r)=>{g.beginPath();g.arc(x,y,Math.max(0,r),0,2*PI)},ell=(g,x,y,a,b,ro=0)=>{g.beginPath();g.ellipse(x,y,Math.max(0,a),Math.max(0,b),ro,0,2*PI)};
const fil=(g,c)=>{g.fillStyle=c;g.fill()},str=(g,c,w)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.stroke()};
function at(g,x,y,f,sx=1,sy=sx,ro=0){g.save();g.translate(x,y);if(ro)g.rotate(ro);g.scale(sx,sy);f();g.restore()}
function T0(g,s,x,y,fs,c,o={}){g.save();g.translate(x,y);if(o.rot)g.rotate(o.rot);const k=o.sc??1;g.scale(k,k);g.globalAlpha*=o.al??1;g.font=`${o.w||900} ${fs}px TJ`;g.textAlign=o.align||'center';g.textBaseline='alphabetic';g.direction='rtl';if(o.sh!==0){g.shadowColor='rgba(0,16,26,.75)';g.shadowBlur=26;g.shadowOffsetY=8}g.fillStyle=c;g.fillText(s,0,0);g.restore()}
let TQ=null;function T(g,s,x,y,fs,c,o={}){const a=(o.al??1);if(a<=.004)return;if(a>=.996||!g.canvas||g.canvas.width!=W)return T0(g,s,x,y,fs,c,o);if(!TQ){const q=document.createElement('canvas');q.width=W;q.height=H;TQ=q.getContext('2d')}TQ.setTransform(1,0,0,1,0,0);TQ.clearRect(0,0,W,H);TQ.setTransform(g.getTransform());T0(TQ,s,x,y,fs,c,{...o,al:1});g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha*=a;g.drawImage(TQ.canvas,0,0);g.restore()}
function glow(g,x,y,r,c,a=1){g.save();g.globalAlpha*=a;g.globalCompositeOperation='lighter';g.fillStyle=rg(g,x,y,r,c,'rgba(0,0,0,0)');g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function limb(g,x0,y0,x1,y1,bx,by,w,c){g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo((x0+x1)/2+bx,(y0+y1)/2+by,x1,y1);str(g,c,w)}
// small coin (one qirsh)
function qirsh(g,x,y,r,sp=0,ro=0){const k=Math.max(.12,Math.abs(Math.cos(sp)));at(g,x,y,()=>{ell(g,r*.16*(1-k)+r*.06,r*.05,r*k,r);fil(g,P.amX);ell(g,0,0,r*k,r);fil(g,lg(g,-r,-r,r,r,P.amL,P.am,P.amD));ell(g,0,0,r*k*.76,r*.76);str(g,'rgba(255,240,205,.75)',r*.08);if(r>34){g.save();g.scale(k,1);T(g,'100',0,r*.26,r*.72,P.amX,{sh:0});g.restore()}},1,1,ro)}
function qflat(g,x,y,r){ell(g,x,y+r*.24,r,r*.42);fil(g,P.amX);g.fillStyle=P.amD;g.fillRect(x-r,y,2*r,r*.24);ell(g,x,y,r,r*.42);fil(g,lg(g,x-r,y,x+r,y,P.amL,P.am,P.amD));ell(g,x,y,r*.68,r*.27);str(g,'rgba(255,240,205,.8)',r*.07)}
// the hero : a dinar with a face
function dinar(g,s){const r=s.r,run=s.run||0,ph=s.ph||0,m=s.mood||0,leg=.52*r;
 g.save();g.translate(s.x,s.gy);const air=cl(-(s.y||0)/260);g.save();g.globalAlpha*=.55*(1-.65*air);ell(g,0,4,r*(1.05-.4*air),r*.17);fil(g,'#000c14');g.restore();
 g.translate(0,s.y||0);const lw=r*.17,L='#0a2a38';
 for(const k of[-1,1]){const p=ph+(k>0?PI:0),fx=k*.30*r+run*Math.sin(p)*.62*r,fy=-Math.max(0,Math.cos(p))*run*.42*r-(s.tuck||0)*.35*r;limb(g,k*.26*r,-leg-.25*r,fx,fy-.07*r,-.12*r*run+k*(s.tuck||0)*.3*r,0,lw,L);ell(g,fx-.09*r,fy-.07*r,.25*r,.125*r,run*Math.sin(p)*.25);fil(g,P.em)}
 g.translate(0,-leg-r*(s.sy||1)*.98);g.rotate(s.rot||0);
 const hand=(k,a)=>{const sx=k*.93*r,sy=.12*r,hx=sx+Math.cos(a)*.66*r*k,hy=sy+Math.sin(a)*.66*r;limb(g,sx,sy,hx,hy,k*.05*r,.16*r,lw*.92,L);circ(g,hx,hy,.135*r);fil(g,P.siL)};
 if(s.back)hand(1,s.aR??.9);
 g.scale((s.sx||1),(s.sy||1));const tw=s.turn??-.12;
 circ(g,-tw*r,.02*r,r);fil(g,lg(g,0,-r,0,r,P.amD,P.amX));
 circ(g,0,0,r);fil(g,rg(g,-.32*r,-.42*r,1.75*r,[0,'#FFE7B4'],[.28,'#F9C365'],[.62,P.am],[1,P.amD]));
 for(let i=0;i<44;i++){const a=i/44*2*PI;circ(g,Math.cos(a)*.90*r,Math.sin(a)*.90*r,.022*r);fil(g,'rgba(138,82,8,.55)')}
 circ(g,0,0,.80*r);str(g,'rgba(255,238,200,.65)',.035*r);
 g.beginPath();g.arc(0,0,.90*r,PI*1.08,PI*1.42);str(g,'rgba(255,255,255,.55)',.07*r);
 const lx=(s.lx||0),ly=(s.ly||0),bl=s.bl||0;
 for(const k of[-1,1]){const ex=k*.30*r+lx*.07*r,ey=-.13*r+ly*.05*r,rx=.185*r,ry=.25*r*(1-bl*.92)*(1+.10*m);ell(g,ex,ey,rx,ry);fil(g,'#fff');g.save();ell(g,ex,ey,rx,ry);g.clip();circ(g,ex+lx*.085*r,ey+ly*.10*r,.115*r*(1-.18*m));fil(g,P.k1);circ(g,ex+lx*.085*r-.035*r,ey+ly*.10*r-.045*r,.036*r);fil(g,'#fff');g.restore();
  const by=ey-.37*r-.03*r*(1-m),q=(s.angry?-.10:lerp(.015,.14,m))*r;g.beginPath();g.moveTo(ex-k*.15*r,by-q);g.quadraticCurveTo(ex,by-.06*r,ex+k*.15*r,by+q);str(g,P.amX,.062*r)}
 const mx=lx*.06*r,my=.33*r,mw=.27*r;g.beginPath();
 if(m<.34){g.moveTo(mx-mw,my-.05*r);g.quadraticCurveTo(mx,my+.02*r,mx+mw,my-.05*r);g.quadraticCurveTo(mx+mw*.8,my+.27*r*(1+(s.joy||0)*.3),mx,my+.27*r*(1+(s.joy||0)*.3));g.quadraticCurveTo(mx-mw*.8,my+.27*r*(1+(s.joy||0)*.3),mx-mw,my-.05*r);fil(g,'#5a2f05');g.save();g.clip();ell(g,mx,my+.25*r,.17*r,.10*r);fil(g,'#FF9D6B');g.restore()}
 else if(m<.66){g.moveTo(mx-mw*.8,my+.07*r);g.bezierCurveTo(mx-mw*.3,my-.03*r,mx+mw*.2,my+.15*r,mx+mw*.8,my+.04*r);str(g,'#5a2f05',.065*r)}
 else{ell(g,mx,my+.08*r,.13*r,.17*r*(1+.12*Math.sin((s.t||0)*22)));fil(g,'#5a2f05')}
 for(const k of[-1,1]){ell(g,k*.55*r,.20*r,.11*r,.07*r);fil(g,'rgba(224,110,40,.30)')}
 if(m>.6){const q=((s.t||0)*1.5)%1;g.globalAlpha*=(1-q);g.beginPath();const dx=.80*r,dy=(-.55+q*.55)*r;g.moveTo(dx,dy-.16*r);g.quadraticCurveTo(dx+.13*r,dy+.05*r,dx,dy+.09*r);g.quadraticCurveTo(dx-.13*r,dy+.05*r,dx,dy-.16*r);fil(g,'#BFE9F5');g.globalAlpha=1}
 g.scale(1/(s.sx||1),1/(s.sy||1));hand(-1,s.aL??.9);if(!s.back)hand(1,s.aR??.9);g.restore()}
// little employee
function bean(g,x,y,h,c,o={}){at(g,x,y,()=>{const w=h*.46;g.save();g.globalAlpha*=.45;ell(g,0,3-(o.j||0),w*.62,h*.07);fil(g,'#000c14');g.restore();
 for(const k of[-1,1]){const a=lerp(.75,-1.15,o.up||0)+(o.up||0)*.22*Math.sin((o.t||0)*16+k);limb(g,k*w*.42,-h*.50,k*w*.42+k*Math.cos(a)*h*.30,-h*.50+Math.sin(a)*h*.34,k*4,6,h*.095,o.skin||'#B98357');}
 for(const k of[-1,1]){rr(g,k*w*.24-h*.055,-h*.17,h*.11,h*.17,h*.05);fil(g,P.k0)}
 rr(g,-w/2,-h*.64,w,h*.53,w*.42);fil(g,lg(g,-w/2,0,w/2,0,c,c,'rgba(0,0,0,0)'.length?c:c));g.save();g.clip();g.fillStyle='rgba(0,20,31,.22)';g.fillRect(w*.12,-h,w,h*2);g.restore();
 circ(g,0,-h*.79,h*.185);fil(g,o.skin||'#D6A276');g.save();g.clip();circ(g,h*.02,-h*.90,h*.19);fil(g,o.hair||'#2b1a10');g.restore();
 for(const k of[-1,1]){circ(g,k*h*.065+(o.lx??.02)*h,-h*.775,h*.022);fil(g,P.k0)}g.beginPath();g.arc((o.lx??.02)*h,-h*.735,h*.05,.15*PI,.85*PI);str(g,P.k0,h*.018)},1,1)}
function sign(g,x,y,w,s,o={}){const h=o.h||112;at(g,x,y,()=>{rr(g,-w/2,-h/2,w,h,h*.34);fil(g,P.k1);rr(g,-w/2,-h/2,w,h,h*.34);g.save();g.shadowColor=o.c||P.emL;g.shadowBlur=28;str(g,o.c||P.emL,7);g.restore();T(g,s,0,h*.20,h*.62,o.c||P.emL,{sh:0})},o.sc??1,o.sc??1,o.rot||0)}
function tag(g,x,y,s,u,o={}){if(u<=0)return;const w=o.w||400;at(g,x,y,()=>{g.save();g.shadowColor='rgba(0,12,20,.6)';g.shadowBlur=24;g.shadowOffsetY=10;rr(g,-w/2,-52,w,104,52);fil(g,o.bg||P.am);g.restore();T(g,s,0,24,66,o.c||P.k1,{sh:0})},bk(u,2.6),bk(u,2.6),o.rot??-.05)}
function truck(g,x,y,o={}){at(g,x,y+(o.b||0),()=>{g.save();g.globalAlpha*=.5;ell(g,0,4-(o.b||0),330,26);fil(g,'#000c14');g.restore();
 rr(g,-120,-372,420,300,26);fil(g,lg(g,0,-372,0,-72,P.em,P.em2));g.save();g.clip();g.fillStyle='rgba(255,255,255,.10)';g.fillRect(-120,-372,420,34);g.fillStyle='rgba(0,20,31,.18)';for(let i=0;i<6;i++)g.fillRect(-90+i*70,-338,8,270);g.restore();
 T(g,'المشتريات',88,-196,70,'#fff',{sh:0});
 const d=o.door??1;rr(g,266,-346,42,250,12);fil(g,P.k0);if(d>.02){g.save();g.translate(306,-346);g.transform(1,-.30*d,0,1,0,0);rr(g,0,0,150*d+8,250,10);fil(g,P.em3);rr(g,14*d,18,120*d,214,8);str(g,'rgba(70,230,174,.55)',5);g.restore()}
 g.beginPath();g.moveTo(-128,-72);g.lineTo(-128,-292);g.lineTo(-205,-292);g.quadraticCurveTo(-256,-288,-280,-214);g.lineTo(-312,-186);g.quadraticCurveTo(-330,-172,-330,-140);g.lineTo(-330,-72);g.closePath();fil(g,lg(g,0,-292,0,-72,P.siL,P.si2));
 g.beginPath();g.moveTo(-152,-190);g.lineTo(-152,-268);g.lineTo(-204,-268);g.quadraticCurveTo(-236,-264,-256,-206);g.lineTo(-258,-190);g.closePath();fil(g,lg(g,-256,-268,-152,-190,P.k4,P.k2));
 circ(g,-306,-124,22);fil(g,P.amL);glow(g,-316,-124,120,'rgba(255,211,138,.55)');rr(g,-338,-88,640,24,12);fil(g,P.k0);
 for(const q of[-216,60,196]){at(g,q,-44-(o.b||0),()=>{circ(g,0,0,54);fil(g,P.k0);circ(g,0,0,30);fil(g,P.si2);for(let i=0;i<5;i++){const a=i/5*2*PI+(o.w||0);circ(g,Math.cos(a)*17,Math.sin(a)*17,5);fil(g,P.k1)}})}},1,1,o.rot||0)}
function house(g,x,y,o={}){const q=o.eat||0;at(g,x,y,()=>{g.save();g.globalAlpha*=.5;ell(g,0,4,250,24);fil(g,'#000c14');g.restore();const w=390,h=640;
 rr(g,-w/2+22,-h+8,w,h-8,[30,30,6,6]);fil(g,P.k0);rr(g,-w/2,-h,w,h,[30,30,6,6]);fil(g,lg(g,-w/2,-h,w/2,0,'#2a7d92','#14586d',P.k3));rr(g,-w/2-20,-h-26,w+40,52,20);fil(g,P.si2);rr(g,-w/2-20,-h-26,w+40,20,10);fil(g,P.siL);
 rr(g,70,-h-110,54,90,8);fil(g,P.si2);for(let r=0;r<1;r++)for(let c=0;c<3;c++){rr(g,-148+c*108,-h+48,80,74,12);fil(g,(c+r)%2?P.amL:'#0b4357')}
 for(const k of[-1,1]){rr(g,k*84-56,-h+162,112,128,34);fil(g,'#fff');circ(g,k*84+(o.lx??.4)*26,-h+232+(o.ly||0)*18,30);fil(g,P.k1);circ(g,k*84+(o.lx??.4)*26-9,-h+221+(o.ly||0)*18,9);fil(g,'#fff');rr(g,k*84-62,-h+(o.sly?150:140),124,44,20);fil(g,'#1a6175')}
 const mh=lerp(170,250,q),mw=lerp(150,188,q);rr(g,-mw/2,-mh,mw,mh,[mw*.46,mw*.46,0,0]);fil(g,P.k0);rr(g,-mw/2,-mh,mw,mh,[mw*.46,mw*.46,0,0]);str(g,P.siL,12);if(q>.05){glow(g,0,-mh*.45,150*q,'rgba(242,169,59,.5)')}else{rr(g,-mw/2+12,-mh+12,mw-24,mh-12,[mw*.4,mw*.4,0,0]);fil(g,P.em2);circ(g,42,-78,10);fil(g,P.amL)}
 },o.sx||1,o.sy||1)}
// the expenses monster
function monster(g,x,y,o={}){const t=o.t||0,s=o.s||1;at(g,x,y,()=>{g.save();g.globalAlpha*=.5;ell(g,0,4-(o.y||0)/s,185,24);fil(g,'#000c14');g.restore();g.translate(0,o.y||0);
 limb(g,120,-60,225,-30-20*Math.sin(t*6),30,60,20,P.k0);at(g,232,-34-20*Math.sin(t*6),()=>{rr(g,-6,-24,44,48,10);fil(g,P.si2);g.fillStyle=P.siL;g.fillRect(36,-16,26,9);g.fillRect(36,8,26,9)});
 for(const k of[-1,1]){rr(g,k*70-34,-46,68,50,24);fil(g,'#0a3346')}
 g.beginPath();const N=44;for(let i=0;i<=N;i++){const a=i/N*2*PI,ry=205+7*Math.sin(a*9+t*5),rx=182+7*Math.sin(a*9+t*5);const px=Math.cos(a)*rx,py=-218+Math.sin(a)*ry*(Math.sin(a)>0?.94:1.02);i?g.lineTo(px,py):g.moveTo(px,py)}g.closePath();fil(g,rg(g,-60,-320,420,'#2f93ad','#15617a','#0a3a4e'));g.save();g.clip();ell(g,30,-90,150,100);fil(g,'rgba(143,176,189,.28)');g.strokeStyle='rgba(70,230,174,.6)';g.lineWidth=16;g.beginPath();g.arc(0,-218,196,-.5,.9);g.stroke();g.restore();
 for(const k of[-1,1]){g.beginPath();g.moveTo(k*104,-384);g.quadraticCurveTo(k*176,-420,k*168,-496);g.quadraticCurveTo(k*112,-476,k*58,-412);g.closePath();fil(g,lg(g,0,-496,0,-384,P.siL,P.si2))}
 const fl=.75+.25*Math.sin(t*17)*Math.sin(t*5);glow(g,0,-492,170,'rgba(255,205,120,.75)',fl);rr(g,-24,-452,48,40,8);fil(g,P.si2);circ(g,0,-494,46);fil(g,rg(g,-10,-506,60,'#fff',P.amL,P.am));
 const lx=o.lx||0;for(const k of[-1,1]){const er=k<0?62:52;circ(g,k*68,-286,er);fil(g,'#fff');circ(g,k*68+lx*24,-280+(o.ly||0)*16,er*.46);fil(g,P.k1);circ(g,k*68+lx*24-9,-291+(o.ly||0)*16,er*.15);fil(g,'#fff');g.save();circ(g,k*68,-286,er+2);g.clip();const ld=o.sad?.30:.52;g.fillStyle='#1d7188';g.beginPath();g.moveTo(k*68-80,-286-er);g.lineTo(k*68+80,-286-er);g.lineTo(k*68+80,-286-er+2*er*ld*(k>0===!!o.sad?.95:.55));g.lineTo(k*68-80,-286-er+2*er*ld*(k>0===!!o.sad?.55:.95));g.fill();g.restore()}
 const mo=o.mouth??.4;if(o.sad){g.beginPath();g.arc(0,-128,52,1.15*PI,1.85*PI);str(g,P.k0,15)}else{g.save();g.beginPath();g.moveTo(-112,-196);g.quadraticCurveTo(0,-168,112,-196);g.quadraticCurveTo(96,-196+150*mo+20,0,-196+168*mo+26);g.quadraticCurveTo(-96,-196+150*mo+20,-112,-196);fil(g,P.k0);g.clip();g.fillStyle=P.siL;for(let i=-2;i<=2;i++){g.beginPath();g.moveTo(i*42-20,-200);g.lineTo(i*42+20,-200);g.lineTo(i*42,-154);g.fill()}ell(g,0,-196+168*mo+22,60,34);fil(g,P.amD);g.restore()}
 const ar=(k,h)=>{limb(g,k*160,-216,h[0],h[1],k*26,40,44,'#125a72');for(const a of[-.7,0,.7]){limb(g,h[0],h[1],h[0]+Math.cos(a+(o.ha??0))*34*(o.hd||1),h[1]+Math.sin(a+(o.ha??0))*34,0,0,20,'#2f93ad')}circ(g,h[0],h[1],30);fil(g,'#2f93ad')};
 ar(-1,o.hL||[-205,-150+12*Math.sin(t*5)]);ar(1,o.hR||[215,-150-12*Math.sin(t*5)]);},s,s,o.rot||0)}
function puff(g,x,y,t,n=7,c='rgba(201,214,220,.5)',R=120){if(t<0||t>.55)return;const u=t/.55;for(let i=0;i<n;i++){const a=PI*(i+.5)/n,d=R*eo(u)*(1+.3*((i*7)%3));circ(g,x+Math.cos(a)*d,y-Math.sin(a)*d*.32-6,26*(1-u)*(1+.4*((i*5)%3)));g.save();g.globalAlpha*=(1-u);fil(g,c);g.restore()}}
function sparks(g,x,y,t,n=12,c=P.amL,R=190){if(t<0||t>.6)return;const u=t/.6;for(let i=0;i<n;i++){const a=i/n*2*PI+.3*(i%3),d=R*eo(u)*(1+.35*((i*7)%4)/3),l=34*(1-u);g.beginPath();g.moveTo(x+Math.cos(a)*d,y+Math.sin(a)*d);g.lineTo(x+Math.cos(a)*(d+l),y+Math.sin(a)*(d+l));str(g,c,8*(1-u)+1)}}
