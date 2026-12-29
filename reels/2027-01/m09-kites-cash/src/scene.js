// «بعت كثير، وين الكاش؟» : every credit sale is a kite in the sky; the cash comes only when you reel the thread in
const TOT=35.2,GY=1560,BX=752,HX=452,HY=1212;
const KT=[{n:'محل النور',a:'1,500',v:1500,x:800,y:705,r:158,c:'em',d:'10/1',L:25.75,q:.3},{n:'مطعم الساحة',a:'1,200',v:1200,x:236,y:752,r:150,c:'si',d:'15/1',L:27.55,q:1.7},{n:'صالون لمسة',a:'800',v:800,x:556,y:935,r:126,c:'k',d:'20/1',L:99,q:2.9},{n:'مكتب هندسي',a:'500',v:500,x:122,y:1030,r:106,c:'em3',d:'25/1',L:99,q:4.1},{n:'نقدي',a:'1,000',v:1000,x:868,y:1060,r:128,c:'am',L:5.55,q:5.2}];
const COL={em:['#1fd394',P.em,P.em2,'#fff'],si:['#ffffff',P.siL,P.si,P.k1],k:['#2a7d92','#14586d',P.k3,'#fff'],em3:['#13916a',P.em2,P.em3,'#fff'],am:['#FFE3AE',P.am,'#d98f22',P.k1]};
const LD=1.05; // landing length
const cash=t=>1000*sm(seg(t,6.55,7.05))+1500*sm(seg(t,26.85,27.4))+1200*sm(seg(t,28.65,29.2));
const wind=t=>1+.35*Math.sin(t*.9);
function kp(i,t){const k=KT[i];let far=sm(seg(t,7.1,9.0))*(1-sm(seg(t,18.6,20.2))),wx=Math.sin(t*1.25+k.q)*20*wind(t)+Math.sin(t*2.3+k.q*2)*6,wy=Math.cos(t*1.05+k.q)*17,ro=Math.sin(t*1.25+k.q+.5)*.10,s=1;
 const en=i<5?eo(seg(t,-.35+.12*i,.75+.12*i)):1;let x=lerp(HX,k.x,en)+wx,y=lerp(HY,k.y,en)+wy;x+=far*(k.x<HX?-26:26)*(i==2?.2:1);y-=far*(i==2?70:i==3?120:24);s*=1-.10*far;
 const w=sm(seg(t,23.7,25.4))*(1-sm(seg(t,29.0,30.4)));y+=w*(i>1&&i<4?34:52)+w*7*Math.sin(t*16);
 const u=seg(t,k.L,k.L+LD);if(u>0){const e=sm(u);const tx=BX,ty=GY-330;x=lerp(x,tx,e)+Math.sin(u*PI)*(i==1?120:i==4?40:90)*(i==1?1:1);y=lerp(y,ty,e*e*.35+e*.65);ro=lerp(ro,(i==1?-1:1)*.5*Math.sin(u*PI*2),1);s*=lerp(1,.42,e)}
 const pp=1+.16*Math.sin(PI*seg(t,3.55+.22*i,3.95+.22*i));return{x,y,s:s*pp,ro,gone:u>=1,en}}
function cam(t){return kf([[0,500,1130,1.10,1180],[1.4,505,1120,1.06,1170],[3.3,520,1090,1.02,1140],[5.4,525,1090,1.05,1140],[6.3,690,1290,1.34,1260],[7.1,690,1290,1.36,1260],[8.0,520,1030,1.0,1100],[9.8,520,1020,.98,1090],[10.8,640,1200,1.18,1190],[12.8,640,1200,1.20,1190],[13.5,700,1290,1.26,1335],[15.0,700,1290,1.28,1335],[15.8,410,1280,1.30,1300],[18.0,410,1280,1.34,1300],[18.8,520,1090,1.02,1140],[23.5,520,1090,1.03,1140],[24.2,440,1240,1.36,1250],[25.5,440,1240,1.38,1250],[26.4,640,1230,1.20,1210],[29.4,640,1240,1.22,1220],[30.6,540,1160,1.08,1180],[33.0,535,1150,1.06,1175],[34.2,515,1100,1.03,1150],[35.2,515,1100,1.03,1150]],t,sm)}
// ---------- sky, city on the hills
const CL=(()=>{seed=91;return Array.from({length:9},(_,i)=>[rnd()*1700-300,430+rnd()*720,.6+rnd()*.8,8+rnd()*14])})(),HS=(()=>{seed=37;return[0,1,2].map(r=>Array.from({length:r==0?30:r==1?24:17},(_,i)=>[(i-4)*(r==0?52:r==1?68:98)+rnd()*22,46+rnd()*(r==0?56:r==1?66:80),70+rnd()*(r==0?90:r==1?80:80),rnd(),rnd()]))})();
function cloud(g,x,y,s,a){g.save();g.globalAlpha*=a;g.fillStyle='#d9f1ec';g.beginPath();for(const[dx,dy,r]of[[-92,8,42],[-44,-18,58],[18,-30,68],[78,-4,50],[124,12,34]]){g.moveTo(x+dx*s+r*s,y+dy*s);g.arc(x+dx*s,y+dy*s,r*s,0,2*PI)}g.roundRect(x-134*s,y+8*s,292*s,40*s,20*s);g.fill();g.restore()}
function sky(g,t){g.fillStyle=lg(g,0,-500,0,1620,[0,'#032233'],[.26,'#0a4358'],[.52,'#146f7c'],[.76,'#2aa08f'],[.92,'#8fd6bb'],[1,'#f3dcae']);g.fillRect(-900,-900,3000,3200);glow(g,900,1330,620,'rgba(255,214,140,.50)');
 CL.forEach(([x,y,s,v],i)=>cloud(g,((x+t*v+600)%1900)-420,y,s*.86,.17+.05*(i%3)));
 for(let i=0;i<7;i++){const u=(t*.34+i*.37)%1,y=560+i*118,x=-250+u*1650;g.save();g.globalAlpha=.30*Math.sin(PI*u);g.beginPath();g.moveTo(x,y);g.bezierCurveTo(x+90,y-26,x+170,y+22,x+260,y-6);if(i%2)g.bezierCurveTo(x+310,y-22,x+300,y-62,x+270,y-52);str(g,'#fff',5);g.restore()}}
function city(g,t){const Cx=[['#1f7f80','#17696f'],['#125a68','#0d4a5a'],['#0b4152','#083443']],by=[1392,1452,1530],am=[60,48,34];HS.forEach((row,r)=>{const f=x=>by[r]+am[r]*Math.sin(x*.0042+r*2.1);row.forEach(([x,w,h,q,b],i)=>{const y=f(x)-h*.55;rr(g,x,y,w,h+90,6);fil(g,Cx[r][i%2]);if(r>0)for(let a=0;a<2;a++)for(let c=0;c<2;c++){g.fillStyle=(a*2+c+i)%3==0?'rgba(255,221,154,.85)':'rgba(0,20,31,.25)';g.fillRect(x+w*(.2+.4*c),y+14+a*30,w*.2,14)}if(b>.72){rr(g,x+w*.3,y-14,w*.3,16,4);fil(g,Cx[r][(i+1)%2])}});g.beginPath();g.moveTo(-900,2200);for(let x=-900;x<=2100;x+=30)g.lineTo(x,f(x)+46);g.lineTo(2100,2200);g.closePath();fil(g,Cx[r][1])});
 for(const x of[78,128,178]){rr(g,x,1286,18,112,5);fil(g,'#2f9f95')}rr(g,66,1272,144,18,6);fil(g,'#2f9f95');rr(g,60,1396,156,14,5);fil(g,'#2f9f95')}
function hill(g,t){g.beginPath();g.moveTo(-900,2300);g.lineTo(-900,1640);g.bezierCurveTo(-300,1560,60,1548,430,1552);g.bezierCurveTo(820,1548,1200,1560,2100,1680);g.lineTo(2100,2300);g.closePath();fil(g,lg(g,0,1545,0,1900,'#19a877','#0c7a58','#06402f'));seed=5;for(let i=0;i<46;i++){const x=-300+i*38+rnd()*20,y=1562+rnd()*150,h=16+rnd()*16,s=Math.sin(t*2.2+x*.02)*6;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+s*.4,y-h*.6,x+s,y-h);str(g,i%4?'rgba(70,230,174,.45)':'rgba(255,221,154,.45)',5)}}
// ---------- kites
function kite(g,x,y,r,cn,k,o={}){const c=COL[cn],t=o.t||0,q=k.q;at(g,x,y,()=>{g.beginPath();g.moveTo(0,1.18*r);const pts=[];for(let i=1;i<=6;i++){pts.push([Math.sin(t*3.1+q+i*.75)*(6+i*5),1.18*r+i*36])}pts.forEach(p=>g.lineTo(p[0],p[1]));str(g,'rgba(230,238,241,.85)',5);pts.forEach(([a,b],i)=>{if(i%2==1||i==5){for(const s of[-1,1]){g.beginPath();g.moveTo(a,b);g.lineTo(a+s*24,b-12);g.lineTo(a+s*24,b+12);g.closePath();fil(g,i%4==1?P.am:'#ffffff')}}});
 const D=[[0,-1.12*r],[.88*r,-.06*r],[0,1.18*r],[-.88*r,-.06*r]],pg=(a)=>{g.beginPath();a.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath()};g.save();g.shadowColor='rgba(0,20,31,.42)';g.shadowBlur=26;g.shadowOffsetY=14;pg(D);fil(g,c[1]);g.restore();
 pg([D[0],[0,-.06*r],D[3]]);fil(g,c[0]);pg([D[0],[0,-.06*r],D[1]]);fil(g,c[1]);pg([D[3],[0,-.06*r],D[2]]);fil(g,c[1]);pg([D[1],[0,-.06*r],D[2]]);fil(g,c[2]);pg(D);g.lineJoin='round';str(g,cn=='si'?'#ffffff':'rgba(255,255,255,.55)',6);
 g.beginPath();g.moveTo(0,-1.12*r);g.lineTo(0,1.18*r);g.moveTo(-.88*r,-.06*r);g.lineTo(.88*r,-.06*r);str(g,'rgba(0,20,31,.16)',4);
 num(g,k.n,0,-.24*r,r*(k.n.length>9?.215:.25),c[3]);num(g,k.a,0,.24*r,r*.47,c[3])},o.s||1,o.s||1,o.ro||0)}
const attach=p=>[p.x+Math.sin(p.ro)*10,p.y-.02*p.s*100];
function thread(g,p,t,i){const[ax,ay]=attach(p),sg=t>23.7&&t<29.5?14:46;const mx=(HX+ax)/2+Math.sin(t*1.4+i)*9,my=(HY+ay)/2+sg;g.beginPath();g.moveTo(HX,HY);g.quadraticCurveTo(mx,my,ax,ay);str(g,'rgba(240,248,246,.80)',3.6);return u=>[(1-u)**2*HX+2*u*(1-u)*mx+u*u*ax,(1-u)**2*HY+2*u*(1-u)*my+u*u*ay]}
function dates(g,p,k,i,t){if(!k.d)return;const u=seg(t,20.25+.24*i,20.6+.24*i);if(u<=0||t>k.L-.1)return;const q=1.18*k.r*p.s+30,x=p.x-Math.sin(p.ro)*q,y=p.y+Math.cos(p.ro)*q;at(g,x,y,()=>{g.save();g.shadowColor='rgba(0,16,26,.5)';g.shadowBlur=16;g.shadowOffsetY=7;rr(g,-62,-33,124,66,16);fil(g,'#fff');g.restore();rr(g,-62,-33,124,18,[16,16,0,0]);fil(g,P.em);num(g,k.d,0,22,38,P.k1)},bk(u,2.2),bk(u,2.2),Math.sin(t*1.6+i)*.06)}
function ping(g,f,k,i,t){if(!k.d)return;for(const d of[0,.62]){const u=seg(t,22.05+.12*i+d,22.65+.12*i+d);if(u>0&&u<1){const[x,y]=f(sm(u));glow(g,x,y,70,'rgba(255,221,154,.85)');circ(g,x,y,13);fil(g,P.amL)}}}
function bell(g,x,y,s,t,a){at(g,x,y,()=>{g.beginPath();g.moveTo(-34,20);g.quadraticCurveTo(-24,8,-24,-10);g.quadraticCurveTo(-22,-38,0,-40);g.quadraticCurveTo(22,-38,24,-10);g.quadraticCurveTo(24,8,34,20);g.closePath();fil(g,lg(g,-30,-40,30,20,P.amL,P.am));circ(g,0,26,9);fil(g,P.amD);circ(g,0,-43,6);fil(g,P.am)},s,s,a)}
// ---------- the box, the notes, the bill
function note(g,x,y,s,ro){at(g,x,y,()=>{rr(g,-46,-25,92,50,8);fil(g,lg(g,-46,0,46,0,'#1fd394',P.em));rr(g,-38,-17,76,34,5);str(g,'rgba(255,255,255,.6)',3);circ(g,0,0,11);fil(g,'rgba(255,255,255,.85)')},s,s,ro)}
function chest(g,t){const v=cash(t),hit=[6.55,26.85,28.65].reduce((a,q)=>a+Math.exp(-Math.max(0,t-q)*8)*(t>q?1:0),0),sq=1+.05*Math.min(1,hit)*Math.sin(t*40);at(g,BX,GY+4,()=>{g.save();g.globalAlpha=.4;ell(g,0,2,205,22);fil(g,'#00241a');g.restore();rr(g,-180,-262,360,262,30);fil(g,lg(g,0,-262,0,0,P.k4,P.k3,P.k1));rr(g,-196,-286,392,66,22);fil(g,lg(g,0,-286,0,-220,'#2a7d92','#14586d'));rr(g,-86,-270,172,22,11);fil(g,P.k0);rr(g,-150,-186,300,116,22);fil(g,P.k0);rr(g,-150,-186,300,116,22);str(g,v>2000?P.emL:P.si2,5);T(g,Math.round(v/50)*50>=1000?(Math.round(v/50)*50).toLocaleString('en-US'):String(Math.round(v/50)*50),0,-104,82,v>2000?P.emL:'#fff',{sh:0});num(g,'الصندوق',0,-26,38,P.siL)},1/sq,sq);if(hit>.02)glow(g,BX,GY-300,240,'rgba(70,230,174,.6)',Math.min(1,hit))}
function pay(g,t){for(const[a,n]of[[6.45,6],[26.7,8],[28.5,7]])for(let i=0;i<n;i++){const u=seg(t,a+i*.055,a+i*.055+.42);if(u<=0||u>=1)continue;const x=BX+(i-n/2+.5)*46*(1-u),y=lerp(GY-350-60*Math.sin(PI*Math.min(1,u*1.4)),GY-262,u*u);g.save();g.beginPath();g.rect(-500,-500,2500,GY-262+500);g.clip();note(g,x,y,lerp(1,.62,u),(i-n/2)*.25*(1-u));g.restore()}}
function bird(g,x,y,t,s=1){const f=Math.sin(t*17);at(g,x,y,()=>{g.beginPath();g.moveTo(66,2);g.lineTo(128,-16);g.lineTo(122,26);g.closePath();fil(g,P.si);ell(g,0,0,78,46,.12);fil(g,lg(g,0,-46,0,46,'#ffffff',P.si));circ(g,-66,-34,32);fil(g,P.siL);g.beginPath();g.moveTo(-94,-38);g.lineTo(-126,-28);g.lineTo(-94,-20);g.closePath();fil(g,P.am);circ(g,-74,-42,7);fil(g,P.k0);g.beginPath();g.moveTo(-26,-12);g.quadraticCurveTo(6,-20-104*f,74,-30-84*f);g.quadraticCurveTo(56,8,-4,16);g.closePath();fil(g,lg(g,0,-90,0,20,P.si2,P.siL))},s,s,Math.sin(t*3)*.05)}
function bill(g,t){if(t<9.75)return;const go=sm(seg(t,18.0,19.3)),x=lerp(lerp(1500,790,eo(seg(t,9.75,10.7))),936,go),y=lerp(lerp(640,962,eo(seg(t,9.75,10.7)))+Math.sin(t*2.6)*9*(1-go),1352,go),s=lerp(1,.47,go),un=bk(seg(t,10.55,11.0),1.1);
 if(go<1&&t<18.8){const q=ei(seg(t,18.0,18.8));bird(g,x+10+q*700,y-250-q*420,t,1)}
 if(go>0){rr(g,x-7,y+60,14,GY+10-y-60,6);g.save();g.globalAlpha*=go;fil(g,P.si2);g.restore()}
 at(g,x,y-190,()=>{if(go<1){g.save();g.globalAlpha*=1-go;g.beginPath();g.moveTo(-110,6);g.lineTo(-20,-44);g.moveTo(110,6);g.lineTo(30,-44);str(g,P.siL,5);g.restore()}
  const h=70+300*cl(un)+18*(un>1?un-1:0);g.save();g.shadowColor='rgba(0,16,26,.5)';g.shadowBlur=30;g.shadowOffsetY=14;rr(g,-190,0,380,h,18);fil(g,lg(g,0,0,0,h,'#fff',P.siL));g.restore();rr(g,-202,-12,404,34,17);fil(g,P.am);
  if(un>.7){const a=seg(t,10.8,11.05);g.save();g.globalAlpha*=a;num(g,'الإيجار والرواتب',0,92,50,P.k1);g.restore();const b=seg(t,11.7,12.0);if(b>0)at(g,0,196,()=>num(g,'1,800',0,34,124,P.amD),bk(b,2),bk(b,2));g.save();g.globalAlpha*=a;num(g,'دينار',0,300,46,P.k3);g.restore()}
  const ok=seg(t,29.1,29.45);if(ok>0)at(g,0,190,()=>{circ(g,0,0,122);fil(g,P.em);circ(g,0,0,122);str(g,'#fff',12);g.beginPath();g.moveTo(-52,4);g.lineTo(-14,42);g.lineTo(56,-38);str(g,'#fff',24)},bk(ok,2),bk(ok,2),-.12)},s,s,Math.sin(t*2.6)*.03*(1-go))}
function gap(g,t){const u=seg(t,13.85,14.2)*(1-seg(t,15.05,15.3));if(u<=0)return;at(g,BX,GY-352,()=>{rr(g,-150,-46,300,92,46);fil(g,P.am);num(g,'ناقص 800',0,20,56,P.k1)},bk(u,2),bk(u,2),.03*Math.sin(t*7))}
// ---------- the shop owner
function man(g,t){const wind_=t>23.7&&t<29.3,sad=t>13.0&&t<18.2,joy=t>29.3,br=Math.sin(t*2.4)*3,m=joy?2:sad?1:t<3.3?0:2,look=t>23.7&&t<29.3?.4:sad?(t>15.6?-.1:.9):.5,ly=sad?(t>15.6&&t<16.7?-.9:.4):t<10?-.9:t<13?-.3:joy?.2:-.9,hp=joy?-Math.abs(Math.sin((t-29.3)*7))*22*Math.exp(-(t-29.3)*1.1):0;
 at(g,330,GY+6+hp,()=>{g.save();g.globalAlpha=.4;ell(g,0,2-hp,130,18);fil(g,'#00241a');g.restore();
 for(const k of[-1,1]){rr(g,k*38-27,-150,54,140,20);fil(g,P.k1);ell(g,k*42+6,-12,42,18);fil(g,P.k0)}
 const hx=HX-330,hy=HY-GY-6-hp;
 // far arm holds the reel
 rr(g,-88,-392+br,176,268,66);fil(g,lg(g,-88,0,88,0,'#ffffff',P.siL,P.si));rr(g,-62,-318+br,124,206,22);fil(g,lg(g,0,-318,0,-112,P.em,P.em2));rr(g,-30,-250+br,60,44,10);str(g,'rgba(255,255,255,.55)',5);for(const k of[-1,1]){g.beginPath();g.moveTo(k*46,-312+br);g.lineTo(k*38,-392+br);str(g,P.em2,14)}
 const hd=-470+br,til=sad?.05:0;at(g,0,hd,()=>{circ(g,-78,8,17);fil(g,'#c78f60');circ(g,78,8,17);fil(g,'#c78f60');circ(g,0,0,84);fil(g,'#D9A67A');g.save();circ(g,0,0,84);g.clip();g.beginPath();g.moveTo(-100,-6);g.quadraticCurveTo(-60,-52,10,-44);g.quadraticCurveTo(66,-40,100,-14);g.lineTo(100,-120);g.lineTo(-100,-120);g.closePath();fil(g,'#2b1a10');g.restore();face(g,6,6,78,{mood:m,lx:look,ly,t,ink:P.k0,bl:Math.abs(Math.sin(t*.9+1))>.995?1:0});g.beginPath();g.moveTo(-24,42);g.quadraticCurveTo(6,30,36,42);str(g,'#2b1a10',9);
  if(sad){const q=(t*1.2)%1;g.save();g.globalAlpha*=1-q;g.beginPath();const dx=-92,dy=-30+q*44;g.moveTo(dx,dy-16);g.quadraticCurveTo(dx+13,dy+6,dx,dy+10);g.quadraticCurveTo(dx-13,dy+6,dx,dy-16);fil(g,'#BFE9F5');g.restore()}},1,1,til);
 limb(g,80,-352+br,hx+2,hy+20,10,40,40,P.siL);circ(g,hx+2,hy+20,23);fil(g,'#D9A67A');
 let lx,lyy;if(wind_){const a=t*13;lx=hx-6+Math.cos(a)*40;lyy=hy+6+Math.sin(a)*40}else if(joy){lx=-168;lyy=-560+14*Math.sin(t*9)}else if(sad&&t>15.2){lx=-150;lyy=-190}else if(sad){lx=-96;lyy=-500}else{lx=-140;lyy=-238+8*Math.sin(t*2)}
 if(sad&&t>15.2){const q=bk(seg(t,15.2,15.6),2);at(g,-104,-150,()=>{g.beginPath();g.moveTo(0,-16);g.quadraticCurveTo(-58*q,-10,-62*q,26*q+8);g.quadraticCurveTo(-34*q,38*q,0,18);g.closePath();fil(g,'#fff');str(g,P.si2,4)},1,1,0)}
 limb(g,-80,-352+br,lx,lyy,wind_?30:-34,wind_?50:24,40,P.siL);circ(g,lx,lyy,23);fil(g,'#D9A67A');
 },1,1);
 at(g,HX,HY,()=>{const a=wind_?t*13:t*.4,R=wind_?lerp(30,44,seg(t,23.7,28.6)):t>28.6?44:30;for(const s of[-1,1]){rr(g,s*36-9,-58,18,116,9);fil(g,s<0?P.amD:P.am)}rr(g,-34,-R,68,2*R,14);fil(g,lg(g,0,-R,0,R,'#fff',P.siL,P.si));for(let i=0;i<5;i++){const y=((i/5*2*R+a*9)%(2*R))-R;g.beginPath();g.moveTo(-32,y);g.lineTo(32,y);str(g,'rgba(11,122,85,.55)',4)}},1,1,-.12)}
// ---------- words
const big=(g,t,a,b,s,y,fs,c)=>{if(t<a||t>b)return;const v=1-sm((t-b+.18)/.18);T(g,s,540,y,fs,c,{al:cl((t-a)/.16)*v,sc:.90+.10*bk((t-a)/.32,2)})};
function words(g,t){g.fillStyle=lg(g,0,0,0,620,'rgba(0,22,33,.95)','rgba(0,24,36,.80)','rgba(0,26,39,0)');g.fillRect(0,0,W,620);g.fillStyle=lg(g,0,1660,0,H,[0,'rgba(0,26,39,0)'],[.42,'rgba(0,24,36,.82)'],[1,'rgba(0,22,33,.94)']);g.fillRect(0,1660,W,260);
 if(t<3.35){const v=1-sm((t-3.17)/.18);T(g,'بعت كثير هالشهر…',540,262,108,'#fff',{al:v});big(g,t,1.6,3.35,'وين الكاش؟',408,142,P.amL)}
 big(g,t,3.5,5.5,'المبيعات',256,112,'#fff');big(g,t,4.0,5.5,'5,000 دينار',400,134,P.emL);
 big(g,t,5.65,7.05,'1,000 وصلت',330,134,P.emL);
 big(g,t,7.2,9.8,'4,000 لسا طايرين',258,112,P.amL);big(g,t,8.55,9.8,'عند الزباين',396,118,'#fff');
 big(g,t,9.98,12.95,'وإجا الإيجار والرواتب',330,98,'#fff');
 big(g,t,13.1,15.05,'بالصندوق',256,112,'#fff');big(g,t,13.75,15.05,'1,000 بس!',400,134,P.amL);
 big(g,t,15.25,18.05,'ربحان عالورق',256,118,'#fff');big(g,t,16.85,18.05,'ومش قادر تدفع',398,112,P.amL);
 big(g,t,18.35,19.95,'الحل 3 خطوات',330,130,P.emL);
 const st=(a,b,n,s)=>{if(t<a||t>b)return;const v=(1-sm((t-b+.18)/.18)),u=bk((t-a)/.32,2);at(g,540,200,()=>{circ(g,0,0,54);g.save();g.globalAlpha*=v;fil(g,P.em);g.restore();T(g,n,0,24,68,'#fff',{sh:0,al:v})},u,u);T(g,s,540,378,104,'#fff',{al:cl((t-a-.08)/.16)*v})};
 st(20.05,21.85,'1','موعد لكل زبون');st(21.95,23.65,'2','ذكّره قبل الموعد');st(23.75,25.75,'3','لِفّ الخيط أول بأول');
 big(g,t,26.05,27.75,'+1,500 وصلت',330,130,P.emL);big(g,t,27.85,29.65,'+1,200 وصلت',330,130,P.emL);
 big(g,t,29.85,32.85,'البيع ما بيكمل',256,118,'#fff');big(g,t,31.15,32.85,'إلا لما المصاري توصل',396,98,P.emL);
 big(g,t,33.05,99,'كم طيّارة إلك',256,122,'#fff');big(g,t,33.6,99,'بالجو؟',404,142,P.amL);
 T(g,'أرقام للتوضيح',540,1788,30,P.si,{w:700});T(g,'snbelsystem@',540,1836,36,P.siL,{w:700})}
function draw(g,t){g.fillStyle=P.k0;g.fillRect(0,0,W,H);const[cx,cy,z,oy]=cam(t);g.save();g.translate(540,oy);g.scale(z,z);g.translate(-cx,-cy);sky(g,t);city(g,t);hill(g,t);
 const F=KT.map((k,i)=>kp(i,t)),fs=[];[1,0,3,2,4].forEach(i=>{if(!F[i].gone)fs[i]=thread(g,F[i],t,i)});
 [1,0,3,2,4].forEach(i=>{if(F[i].gone||KT[i].L<t)return;kite(g,F[i].x,F[i].y,KT[i].r,KT[i].c,KT[i],{t,s:F[i].s,ro:F[i].ro})});
 KT.forEach((k,i)=>{if(fs[i]&&!F[i].gone){dates(g,F[i],k,i,t);ping(g,fs[i],k,i,t)}});
 if(t>21.95&&t<23.8){const u=bk(seg(t,21.95,22.25),2)*(1-seg(t,23.55,23.8));bell(g,HX+150,HY-20,1.5*u,t,.35*Math.sin(t*26)*Math.exp(-((t-21.95)%.85)*3))}
 man(g,t);chest(g,t);pay(g,t);bill(g,t);gap(g,t);
 KT.forEach((k,i)=>{if(!F[i].gone&&k.L<=t)kite(g,F[i].x,F[i].y,k.r,k.c,k,{t,s:F[i].s,ro:F[i].ro})});
 for(const q of[6.62,26.82,28.62])sparks(g,BX,GY-300,t-q,14,P.emL,230);if(t>29.4)confetti(g,BX,GY-420,t-29.45,46,520,[P.emL,P.amL,'#ffffff',P.em]);g.restore();words(g,t)}
function subs(f){const t=f/30,a=cam(t),b=cam(t+1/30);let d=Math.max(Math.abs((b[1]-a[1])*a[2]),Math.abs((b[0]-a[0])*a[2]),Math.abs(a[2]-b[2])*900);for(const k of KT)if(t>k.L&&t<k.L+LD+.4)d=Math.max(d,30);if(t<1||t>9.7&&t<11||t>18&&t<19)d=Math.max(d,24);if(t>23.7&&t<29.3)d=Math.max(d,14);return d<4?3:Math.min(10,Math.ceil(d/4.5)+2)}
const CV=document.createElement('canvas');CV.width=W;CV.height=H;const GG=CV.getContext('2d');const AC=document.createElement('canvas');AC.width=W;AC.height=H;const AG=AC.getContext('2d');
window.frame=(f,sub=1)=>{if(sub<=1){GG.setTransform(1,0,0,1,0,0);draw(GG,f/30);return CV.toDataURL('image/jpeg',.94).split(',')[1]}for(let i=0;i<sub;i++){GG.setTransform(1,0,0,1,0,0);draw(GG,Math.max(0,(f+(i+.5)/sub*.6-.3)/30));AG.globalAlpha=1/(i+1);AG.drawImage(CV,0,0)}return AC.toDataURL('image/jpeg',.94).split(',')[1]};window.subs=subs;
