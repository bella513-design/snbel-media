// isometric kit + people : 1 unit = U px ; x → down-right , y → down-left , z ↑
const U=150,CO=Math.cos(PI/6),iso=(x,y,z=0)=>[(x-y)*CO*U,(x+y)*.5*U-z*U];
const pg=(g,A,c,s)=>{g.beginPath();A.forEach((p,i)=>{const q=iso(...p);i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])});g.closePath();if(c){fil(g,c);if(s!==0){g.strokeStyle=c;g.lineWidth=1.2;g.lineJoin='round';g.stroke()}}};
function ibox(g,x,y,z,w,d,h,c){const X=x+w,Y=y+d,Z=z+h;pg(g,[[x,Y,z],[X,Y,z],[X,Y,Z],[x,Y,Z]],c[1]);pg(g,[[X,Y,z],[X,y,z],[X,y,Z],[X,Y,Z]],c[2]);pg(g,[[x,y,Z],[X,y,Z],[X,Y,Z],[x,Y,Z]],c[0])}
const tf=(g,a,b,c,d,x,y,z,f)=>{const q=iso(x,y,z);g.save();g.transform(a,b,c,d,q[0],q[1]);f();g.restore()};
const planeY=(g,x,y,z,f)=>tf(g,CO,.5,0,1,x,y,z,f),planeX=(g,x,y,z,f)=>tf(g,CO,-.5,0,1,x,y,z,f),planeZ=(g,x,y,z,f)=>tf(g,CO,.5,-CO,.5,x,y,z,f);
const pt=(g,x,y,z,f,sx=1,sy=sx,ro=0)=>{const q=iso(x,y,z);at(g,q[0],q[1],f,sx,sy,ro)};
const fmt=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,',');
// people : feet at (0,0), about 190 high
function person(g,o={}){const t=o.t||0,c=o.c||[P.em,P.em2],sk=o.sk||'#D9A67A',m=o.mood||0,b=Math.sin(t*2.4+(o.ph||0))*1.6,D=o.pant||'#0a2a38';
 g.save();g.globalAlpha*=.42;ell(g,0,-2,48,20);fil(g,'#000c14');g.restore();const h=o.hop?-Math.abs(Math.sin(t*8+(o.ph||0)))*16*o.hop:0;g.save();g.translate(0,h);
 for(const k of[-1,1]){rr(g,k*16-11,-52,22,48,9);fil(g,D);ell(g,k*18,-6,18,9);fil(g,P.k0)}g.translate(0,b);
 const hand=(k,p)=>{limb(g,k*33,-104,p[0],p[1],k*8,10,17,c[1]);circ(g,p[0],p[1],10.5);fil(g,sk)};
 const hl=o.hL||[-46,-62],hr=o.hR||[46,-62];if(o.behind){hand(-1,hl);hand(1,hr)}
 g.beginPath();g.moveTo(-37,-46);g.lineTo(-39,-92);g.quadraticCurveTo(-37,-122,0,-122);g.quadraticCurveTo(37,-122,39,-92);g.lineTo(37,-46);g.quadraticCurveTo(0,-36,-37,-46);g.closePath();fil(g,lg(g,-39,0,39,0,c[0],c[0],c[1]));
 if(o.tie){g.beginPath();g.moveTo(-15,-121);g.lineTo(15,-121);g.lineTo(0,-92);g.closePath();fil(g,'#fff');g.beginPath();g.moveTo(-5,-116);g.lineTo(5,-116);g.lineTo(8,-78);g.lineTo(0,-68);g.lineTo(-8,-78);g.closePath();fil(g,o.tie)}
 if(o.card){g.beginPath();g.moveTo(-16,-120);g.lineTo(0,-86);g.lineTo(16,-120);str(g,P.siL,3);rr(g,-12,-88,24,28,5);fil(g,'#fff');rr(g,-7,-76,14,4,2);fil(g,P.em)}
 const hy=-160;if(o.hj){g.beginPath();g.moveTo(-46,hy);g.quadraticCurveTo(-48,-108,-30,-104);g.quadraticCurveTo(0,-90,30,-104);g.quadraticCurveTo(48,-108,46,hy);g.closePath();fil(g,o.hj);circ(g,0,hy-3,47);fil(g,lg(g,-46,0,46,0,o.hj,o.hj,o.hj2||o.hj));ell(g,1,hy+3,33,36);fil(g,sk)}
 else{rr(g,-11,-130,22,22,8);fil(g,sk);circ(g,0,hy,41);fil(g,sk);for(const k of[-1,1]){ell(g,k*41,hy+4,7,10);fil(g,sk)}const hc=o.hair||'#2b1a10';g.save();circ(g,0,hy,42.5);g.clip();if(!o.bald){g.beginPath();g.ellipse(6,hy-37,50,25,.10,0,2*PI);fil(g,hc)}g.beginPath();g.ellipse(-44,hy-14,11,22,0,0,2*PI);g.ellipse(44,hy-14,11,22,0,0,2*PI);fil(g,hc);g.restore();
  if(o.beard){g.save();circ(g,0,hy,41.5);g.clip();g.beginPath();g.moveTo(-44,hy+6);g.quadraticCurveTo(-30,hy+14,-22,hy+12);g.quadraticCurveTo(0,hy+4,22,hy+12);g.quadraticCurveTo(30,hy+14,44,hy+6);g.lineTo(44,hy+50);g.lineTo(-44,hy+50);g.closePath();fil(g,hc);g.restore()}}
 face(g,(o.lx||0)*4,hy-4,o.hj?38:42,{mood:m,lx:o.lx||0,ly:o.ly||0,bl:o.bl||0,t,ink:o.beard&&m!=2?'#120a06':'#3a2010'});
 if(o.gl){for(const k of[-1,1]){circ(g,k*15+(o.lx||0)*4,hy-4,13);str(g,P.k1,3.2)}g.beginPath();g.moveTo(-3,hy-5);g.lineTo(3,hy-5);str(g,P.k1,3.2)}
 if(!o.behind){hand(-1,hl);hand(1,hr)}g.restore()}
const blink=(t,i)=>{const q=((t+i*.83)%3.1+3.1)%3.1;return q<.13?Math.sin(q/.13*PI):0};
// a floating paper / panel, centre at (0,0)
function card(g,w,h,ti,big,o={}){g.save();g.shadowColor='rgba(0,10,18,.55)';g.shadowBlur=26;g.shadowOffsetY=12;rr(g,-w/2,-h/2,w,h,20);fil(g,'#fff');g.restore();g.save();rr(g,-w/2,-h/2,w,h,20);g.clip();fil(g,lg(g,-w/2,-h/2,w/2,h/2,'#fff','#fff',P.siL));const hh=o.hh||54;g.fillStyle=o.hc||lg(g,0,-h/2,0,-h/2+hh,P.em,P.em2);g.fillRect(-w/2,-h/2,w,hh);g.restore();num(g,ti,0,-h/2+hh*.72,hh*.66,o.tc||'#fff');if(big!==undefined)num(g,big,0,-h/2+hh+(h-hh)*(o.by||.62),o.fs||66,o.c||P.em2)}
function bubble(g,s,u,o={}){if(u<=0)return;const w=o.w||230,k=bk(u,2.2);at(g,0,0,()=>{g.save();g.shadowColor='rgba(0,10,18,.5)';g.shadowBlur=20;g.shadowOffsetY=8;g.beginPath();g.roundRect(-w/2,-92,w,68,26);g.moveTo(-14,-26);g.lineTo(o.tx||0,2);g.lineTo(16,-26);fil(g,o.bg||'#fff');g.restore();num(g,s,0,-44,o.fs||42,o.c||P.k1)},k)}
function confetti(g,x,y,t,n,R,cs){if(t<0||t>1.6)return;seed=77;for(let i=0;i<n;i++){const a=-PI*(.12+.76*rnd()),v=R*(.55+.6*rnd()),px=x+Math.cos(a)*v*t*1.5,py=y+Math.sin(a)*v*t*1.7+620*t*t;g.save();g.globalAlpha*=cl((1.6-t)/.5);g.translate(px,py);g.rotate(rnd()*6+t*(4+5*rnd()));g.scale(1,Math.cos(t*9+i));g.fillStyle=cs[i%cs.length];g.fillRect(-9,-5,18,10);g.restore()}}
