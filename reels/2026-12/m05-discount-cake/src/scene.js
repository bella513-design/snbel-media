// «خصم 10%» : a ten-tier cake is the price, two tiers are the profit, a discount balloon lifts one of them away
const TOT=29.6,CT=1500,CBY=1470,TH=74,TW=400;
const HX=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mx=(a,b,u)=>{const p=HX(a),q=HX(b);return`rgb(${p.map((v,i)=>Math.round(lerp(v,q[i],cl(u)))).join()})`};
const JT=i=>4.35+.15*i,TUG=12.95,LAND=14.45,LIFT=14.85,EAT=18.25,C2=20.35,OUT=23.55,BD=24.15;
function cam(t){const c=kf([[0,540,1180,1.07,1192],[3.7,540,1180,1.10,1192],[4.5,540,1180,1,1180],[13.7,540,1180,1,1180],[14.6,540,960,1,1190],[16.1,555,800,1.0,1190],[17.3,560,690,1.15,1150],[19.8,560,690,1.17,1150],[21.1,540,1165,.86,1200],[23.5,540,1165,.87,1200],[24.7,540,1180,1,1180],[TOT,540,1180,1.025,1180]],t,sm);return c}
// ---------- shop
const SHELF=(()=>{seed=19;const A=[];for(const[x,n]of[[-160,4],[860,4]])for(let r=0;r<3;r++)for(let i=0;i<n;i++)A.push([x+i*98+rnd()*14,470+r*212,Math.floor(rnd()*3),rnd()]);return A})();
const BULB=(()=>{const A=[];for(let r=0;r<2;r++)for(let i=0;i<15;i++){const u=i/14,x=-260+u*1600;A.push([x,(r?-150:150)+120*Math.sin(PI*((u*2)%1)),i+r*3])}return A})();
function treat(g,x,y,k){at(g,x,y,()=>{if(k==0){g.beginPath();g.moveTo(-30,0);g.lineTo(-22,-34);g.lineTo(22,-34);g.lineTo(30,0);g.closePath();fil(g,'#0f5068');g.beginPath();g.moveTo(-34,-32);g.bezierCurveTo(-34,-78,34,-78,34,-32);g.closePath();fil(g,'#1a6f8a')}else if(k==1){rr(g,-34,-46,68,46,8);fil(g,'#125a72');rr(g,-34,-46,68,15,7);fil(g,'#2b7f97');circ(g,0,-54,8);fil(g,'#2b7f97')}else{ell(g,0,-24,33,24);fil(g,'#14586d');ell(g,0,-28,11,8);fil(g,'#083447')}})}
function shop(g,t,c){const y0=-900;g.fillStyle=lg(g,0,-300,0,1500,'#052a3b','#0a4055','#0d4c62');g.fillRect(-500,y0,2100,2400);
 g.save();g.globalAlpha=.5;for(let x=-460;x<1600;x+=120){g.fillStyle='rgba(143,176,189,.05)';g.fillRect(x,y0,60,2400)}g.restore();
 // arched window behind the cake
 const w=310;g.save();g.beginPath();g.moveTo(540-w,1400);g.lineTo(540-w,690);g.arc(540,690,w,PI,2*PI);g.lineTo(540+w,1400);g.closePath();fil(g,lg(g,0,380,0,1400,'#02202e','#0b4a5e','#1a7f86'));g.clip();seed=5;for(let i=0;i<34;i++){const x=540-w+rnd()*2*w,y=400+rnd()*560;g.globalAlpha=.25+.55*Math.abs(Math.sin(t*1.1+i));circ(g,x,y,1.4+rnd()*2.4);fil(g,'#e6f4f2')}g.globalAlpha=1;for(let i=0;i<7;i++){const x=540-w-20+i*108,h=130+((i*73)%5)*46;rr(g,x,1400-h,92,h+20,[10,10,0,0]);fil(g,'#073849');for(let q=0;q<3;q++){rr(g,x+16+((q*31)%46),1400-h+28+q*40,18,20,4);fil(g,q%2?'rgba(255,221,154,.75)':'rgba(255,221,154,.35)')}}g.restore();
 g.beginPath();g.moveTo(540-w,1400);g.lineTo(540-w,690);g.arc(540,690,w,PI,2*PI);g.lineTo(540+w,1400);str(g,'#8fb0bd',16);g.beginPath();g.moveTo(540-w+12,1400);g.lineTo(540-w+12,690);g.arc(540,690,w-12,PI,2*PI);g.lineTo(540+w-12,1400);str(g,'rgba(230,238,241,.35)',4);
 for(let r=0;r<3;r++)for(const x of[-230,836]){rr(g,x,470+r*212,430,16,6);fil(g,'#1b6680');g.fillStyle='rgba(0,20,31,.30)';g.fillRect(x,486+r*212,430,10)}SHELF.forEach(([x,y,k])=>treat(g,x+40,y,k));
 for(let r=0;r<2;r++){g.beginPath();for(let i=0;i<=60;i++){const u=i/60,x=-260+u*1600,y=(r?-150:150)+120*Math.sin(PI*((u*2)%1.0000001));i?g.lineTo(x,y):g.moveTo(x,y)}str(g,'rgba(143,176,189,.45)',4)}BULB.forEach(([x,y,i])=>{const a=.55+.45*Math.sin(t*2+i*1.9);circ(g,x,y+14,11);fil(g,mx('#C0760F','#FFDD9A',a));glow(g,x,y+14,70,'rgba(255,221,154,.45)',a)});
 for(const x of[110,970]){g.beginPath();g.moveTo(x,y0);g.lineTo(x,250);str(g,'#0a2a38',7);g.beginPath();g.moveTo(x-78,330);g.quadraticCurveTo(x-60,250,x,246);g.quadraticCurveTo(x+60,250,x+78,330);g.closePath();fil(g,lg(g,x-78,0,x+78,0,P.em,P.em2));ell(g,x,330,78,13);fil(g,P.amL);glow(g,x,350,330,'rgba(255,214,140,.30)')}}
function counter(g){rr(g,-520,CT,2140,46,14);fil(g,lg(g,0,CT,0,CT+46,'#ffffff','#c9d6dc'));g.fillStyle=lg(g,0,CT+46,0,CT+420,P.em2,P.em3,'#073a30');g.fillRect(-520,CT+46,2140,900);g.fillStyle='rgba(0,20,31,.16)';for(let x=-510;x<1620;x+=64)g.fillRect(x,CT+46,18,900);g.fillStyle='rgba(0,20,31,.35)';g.fillRect(-520,CT+46,2140,14);const q=g.getTransform(),py=q.d*(CT+144)+q.f,al=1-sm((py-1640)/70);if(al>0){g.save();g.globalAlpha*=al;rr(g,410,CT+82,260,104,30);fil(g,P.siL);g.restore();T(g,'محلّك',540,CT+158,72,P.em3,{sh:0,al})}}
// ---------- cake
const DR=[.52,.9,.62,1,.55,.82,.66,.95,.5];
function tier(g,x,yb,w,h,k,o={}){const ry=w*.058,C=k?['#1fd597',P.em,P.em2,'#46E6AE','#b9f7de']:['#ffffff','#f1f6f7','#b4c8d1','#ffffff','#8fb0bd'],y=yb-h;
 g.beginPath();g.moveTo(x-w/2,y);g.lineTo(x-w/2,yb);g.ellipse(x,yb,w/2,ry,0,PI,0,true);g.lineTo(x+w/2,y);g.closePath();fil(g,lg(g,x-w/2,0,x+w/2,0,[0,C[0]],[.35,C[1]],[1,C[2]]));
 g.beginPath();g.ellipse(x,yb-3,w/2-1,ry,0,.04*PI,.96*PI);str(g,k?'rgba(6,58,46,.40)':'rgba(11,59,80,.28)',5);
 ell(g,x,y,w/2,ry);fil(g,k?'#5cf0bb':'#ffffff');
 // icing with drips, on the front of the rim
 const n=DR.length;g.beginPath();g.moveTo(x-w/2,y);for(let i=0;i<n;i++){const a0=PI-PI*i/n,a1=PI-PI*(i+1)/n,x0=x+w/2*Math.cos(a0),x1=x+w/2*Math.cos(a1),y0=y+ry*Math.sin(a0),y1=y+ry*Math.sin(a1),d=(k?30:24)*DR[(i+(o.i||0)*4)%n]+5;g.bezierCurveTo(x0,y0+d*1.25,x1,y1+d*1.25,x1,y1+3)}g.ellipse(x,y,w/2,ry,0,0,PI,true);g.closePath();fil(g,k?C[3]:'#c3d3da');}
function cherry(g,x,y,s=1){at(g,x,y,()=>{g.beginPath();g.moveTo(0,-34);g.quadraticCurveTo(10,-74,36,-86);str(g,P.em3,6);circ(g,0,-20,25);fil(g,rg(g,-8,-30,44,P.amL,P.am,P.amD));circ(g,-9,-29,6);fil(g,'rgba(255,255,255,.8)')},s)}
function stand(g,x){g.beginPath();g.moveTo(x-34,CT+8);g.lineTo(x-20,CBY+16);g.lineTo(x+20,CBY+16);g.lineTo(x+34,CT+8);g.closePath();fil(g,P.si2);ell(g,x,CT+10,120,14);fil(g,'#7d9ba8');ell(g,x,CBY+12,TW/2+44,25);fil(g,'#7d9ba8');ell(g,x,CBY+5,TW/2+44,25);fil(g,lg(g,x-240,0,x+240,0,'#ffffff','#e6eef1','#a9c0ca'))}
const hop=(t,i)=>{let q=0;for(let j=0;j<=i;j++){const h=t-JT(j);if(h>0&&h<.42)q+=20*Math.sin(PI*h/.42)*(1-h/.7)}return q};
function cake(g,x,t,n,o={}){stand(g,x);for(let i=0;i<n;i++){const k=i>=8,f=k?damp(t,8.05+.14*(i-8),11,3.2)*-16:0,pu=t>TUG&&t<TUG+1&&i==5?-15*Math.abs(Math.sin((t-TUG)*9))*(1-(t-TUG)):0,hl=i<8?sm((t-6.25-.03*i)/.2)*(1-sm((t-7.6)/.4)):0;tier(g,x+pu,CBY-i*TH-(o.main?hop(t,i):0)+f,TW*(1+.012*(k?damp(t,8.05,11,3):0)),TH,k,{i});if(o.main&&hl>0){g.save();g.globalAlpha*=.55*hl;rr(g,x-TW/2-10,CBY-i*TH-TH+8,TW+20,TH-10,20);str(g,P.amL,5);g.restore()}}}
// ---------- balloon
function balloon(g,x,y,r,o={}){const t=o.t||0;at(g,x,y,()=>{g.beginPath();g.moveTo(-11,1.10*r);g.lineTo(11,1.10*r);g.lineTo(18,1.24*r);g.lineTo(-18,1.24*r);g.closePath();fil(g,P.amD);g.beginPath();g.moveTo(0,-1.08*r);g.bezierCurveTo(.62*r,-1.08*r,.96*r,-.62*r,.94*r,-.12*r);g.bezierCurveTo(.92*r,.44*r,.36*r,.98*r,0,1.12*r);g.bezierCurveTo(-.36*r,.98*r,-.92*r,.44*r,-.94*r,-.12*r);g.bezierCurveTo(-.96*r,-.62*r,-.62*r,-1.08*r,0,-1.08*r);g.closePath();fil(g,rg(g,-.32*r,-.45*r,1.9*r,[0,'#FFE7B4'],[.30,'#F9C365'],[.62,P.am],[1,P.amD]));g.save();g.translate(-.46*r,-.55*r);g.rotate(-.6);ell(g,0,0,.10*r,.26*r);fil(g,'rgba(255,255,255,.6)');g.restore();
  const e=o.eat||0;face(g,0,-.12*r,.72*r,{t,mood:e>.05?0:o.mood||2,lx:o.lx||0,ly:o.ly||0,bl:o.bl??blink(t,3),ink:'#5a2f05'});if(e>.05){ell(g,0,.30*r,.40*r*(.55+.45*e),.36*r*e);fil(g,'#5a2f05');g.save();g.clip();ell(g,0,.30*r+.26*r*e,.26*r,.16*r);fil(g,'#FF9D6B');g.restore()}
  for(const k of[-1,1]){ell(g,k*.56*r,.20*r,.12*r,.075*r);fil(g,'rgba(224,110,40,.32)')}},1+(o.sq||0),1-(o.sq||0),o.ro||0)}
function dtag(g,x,y,s,ro,k=1){at(g,x,y,()=>{g.save();g.shadowColor='rgba(0,10,18,.45)';g.shadowBlur=16;g.shadowOffsetY=6;rr(g,-126,-42,252,84,22);fil(g,'#fff');g.restore();rr(g,-126,-42,252,84,22);str(g,P.am,6);num(g,s,0,18,50,'#A85F00')},k,Math.max(.05,k),ro)}
const LV=t=>210*sm((t-LIFT)/1.25)+14*Math.sin((t-LIFT)*2)*sm((t-LIFT-.6)/.8);
function bpos(t){const H=[202,880],A=[540,CBY-10*TH-265];const K=[[0,...H],[9.55,...H],[10.6,196,770],[12.2,190,800],[12.75,172,872],[13.85,172,872],[LAND,...A],[99,...A]];const p=kf(K,t,sm);p[0]+=9*Math.sin(t*1.5)*(t<LAND-.4?1:.3);p[1]+=11*Math.sin(t*1.9+1)*(t<LAND-.4?1:.4);if(t>TUG&&t<TUG+1)p[0]-=20*Math.abs(Math.sin((t-TUG)*9))*(1-(t-TUG));if(t>LIFT){p[1]-=LV(t);p[0]-=70*sm((t-LIFT)/1.3)}if(t>19.3){const u=ei((t-19.3)/1.0);p[0]-=260*u;p[1]-=1200*u}return p}
function discount(g,t){if(t>20.5)return;const[x,y]=bpos(t),r=118*(1+.20*bk((t-EAT-.55)/.35)*(t>EAT+.55?1:0)),kn=y+1.22*r;const s0=t<9.55,hk=t>12.75&&t<13.95,har=t>LAND-.05&&t<EAT+.1,sl=[540-70*sm((t-LIFT)/1.3),CBY-9*TH-(t>LIFT?LV(t):0)];
 g.save();const line=(a,b,c,d,q)=>{g.beginPath();g.moveTo(a,b);g.quadraticCurveTo((a+c)/2+q,(b+d)/2,c,d);str(g,'#E6EEF1',5)};
 if(s0)line(x,kn,233,1345,16*Math.sin(t*2));else if(hk)line(x,kn,342,CBY-5*TH-36,30);else if(har){line(x,kn,sl[0]-TW/2+34,sl[1]-TH+8,0);line(x,kn,sl[0]+TW/2-34,sl[1]-TH+8,0)}else line(x,kn,x+20*Math.sin(t*2.2),kn+150,24*Math.sin(t*2.6));
 if(hk&&t<13.2){circ(g,342,CBY-5*TH-36,13);fil(g,P.am);circ(g,342,CBY-5*TH-36,13);str(g,'#fff',4)}
 // slab that leaves with it
 if(t>=LIFT&&t<EAT+.62){const u=ei(seg(t,EAT,EAT+.55)),k=lerp(1,.16,u);at(g,lerp(sl[0],x,u),lerp(sl[1],y+.38*r+10,u),()=>{tier(g,0,0,TW,TH,1,{i:9});cherry(g,0,-TH)},k,k,.05*Math.sin(t*2.2)*(1-u))}
 const ee=t>EAT-.25&&t<EAT+.66?sm((t-EAT+.25)/.25)*(1-sm((t-EAT-.52)/.14)):0,ch=t>EAT+.6&&t<EAT+1.5?.06*Math.sin((t-EAT)*20)*(1-(t-EAT-.6)/.9):0;const up=t>13.9&&t<15;
 if(t>=EAT+.0&&t<EAT+.62){}
 balloon(g,x,y,r,{t,eat:ee,sq:ch,mood:t>9.6&&t<12.6?0:2,lx:t<9.5?.8:t<13.9?.9:t>16&&t<EAT?0:.3,ly:up?.9:t>10.8&&t<12.3?.8*Math.sin((t-10.8)*4.2):t>15.2&&t<EAT?.9:.1,bl:t>EAT+.6&&t<EAT+1.5?.92:undefined,ro:.05*Math.sin(t*1.7)});
 if(t>=EAT&&t<EAT+.56){const u=ei(seg(t,EAT,EAT+.55)),k=lerp(1,.16,u);at(g,lerp(sl[0],x,u),lerp(sl[1],y+.38*r+10,u),()=>{tier(g,0,0,TW,TH,1,{i:9});cherry(g,0,-TH)},k,k)}
 const fl=t<9.95?1:Math.abs(Math.cos(PI*seg(t,9.95,10.3)));if(!har||t<LAND+.3||1)dtag(g,x+(hk?-6:0),kn+(har?64:62),t<10.12?'خصم 10%':'100 دينار',.06*Math.sin(t*2.1),t<10.35&&t>9.9?Math.max(.08,fl):1);
 if(t>EAT+.5)crumbs(g,x,y+.4*r,t-EAT-.5);g.restore()}
function crumbs(g,x,y,h){if(h<0||h>1)return;seed=88;for(let i=0;i<22;i++){const a=-PI*rnd(),v=260+240*rnd(),px=x+Math.cos(a)*v*h,py=y+Math.sin(a)*v*h*.7+760*h*h;rr(g,px-7,py-7,10+rnd()*9,10+rnd()*7,4);g.save();g.globalAlpha*=1-h;fil(g,i%4?P.emL:P.amL);g.restore()}}
// ---------- cards, board
function info(g,x,y,a,b,u,o={}){if(u<=0)return;const k=bk(u,2.1)*(o.k||1);at(g,x,y,()=>{g.save();g.shadowColor='rgba(0,10,18,.5)';g.shadowBlur=24;g.shadowOffsetY=10;rr(g,-120,-76,240,152,28);fil(g,'#fff');g.restore();rr(g,-120,-76,240,152,28);g.save();g.clip();g.fillStyle=o.c||P.k3;g.fillRect(-120,-76,240,58);g.restore();num(g,a,0,-33,40,'#fff');num(g,b,0,54,82,o.n||P.k1);if(o.st>0){g.beginPath();g.moveTo(78,8);g.lineTo(lerp(78,-78,o.st),lerp(8,44,o.st));str(g,P.am,10)}},k,k*(o.fy??1))}
function brace(g,x,y0,y1,u,c){if(u<=0)return;const m=(y0+y1)/2,h=(y1-y0)/2*eo(u);g.beginPath();g.moveTo(x-16,m-h);g.quadraticCurveTo(x,m-h,x,m-h+18);g.lineTo(x,m+h-18);g.quadraticCurveTo(x,m+h,x-16,m+h);str(g,c,7);g.beginPath();g.moveTo(x,m);g.lineTo(x+18,m);str(g,c,7)}
function board(g,t){const u=t<BD?0:1-Math.exp(-(t-BD)*6.2)*Math.cos((t-BD)*4.6);if(t<BD)return;const y=lerp(-250,880,u);for(const k of[-1,1]){g.beginPath();g.moveTo(540+k*330,-900);g.lineTo(540+k*330,y-200);str(g,'#8fb0bd',8)}
 at(g,540,y,()=>{g.save();g.shadowColor='rgba(0,10,18,.6)';g.shadowBlur=40;g.shadowOffsetY=20;rr(g,-455,-235,910,470,40);fil(g,P.siL);g.restore();rr(g,-435,-215,870,430,28);fil(g,lg(g,0,-215,0,215,'#06394c','#022331'));num(g,'نفس الـ100 دينار',0,-136,58,P.siL);
  const row=(yy,a,n,c,p,t0,hi,dim)=>{const v=eo(seg(t,t0,t0+.35));if(v<=0)return;g.save();g.globalAlpha*=v*(1-.62*dim);g.translate(-40*(1-v),0);if(hi>0){rr(g,-415,yy-66,830,132,26);g.save();g.globalAlpha*=hi;fil(g,'rgba(16,183,127,.24)');rr(g,-415,yy-66,830,132,26);str(g,P.emL,5);g.restore()}num(g,a,287,yy+18,52,'#fff');const w=350,cw=w/n,x0=-204;for(let i=0;i<n;i++){const q=n-1-i,f=eo(seg(t,t0+.2+.03*i,t0+.42+.03*i));rr(g,x0+q*cw+3,yy-36,(cw-6)*f,72,n>4?8:16);fil(g,i==0?P.am:c)}num(g,p,-306,yy+27,80,P.amL);g.restore()};
  const d=sm((t-26.85)/.4);row(-32,'من السعر',10,P.si2,'10%',BD+.55,0,d);row(118,'من الربح',2,P.em,'50%',25.5,sm((t-25.75)/.3),0);if(d>0)badge(g,-436,60,1,seg(t,26.0,26.3),42)},1,1,.012*Math.sin(t*1.6))}
function cupcake(g,x,y,s,t){at(g,x,y,()=>{g.beginPath();g.moveTo(-46,0);g.lineTo(-62,-66);g.lineTo(62,-66);g.lineTo(46,0);g.closePath();fil(g,lg(g,-60,0,60,0,P.siL,P.si2));for(let i=-2;i<=2;i++){g.beginPath();g.moveTo(i*18,-4);g.lineTo(i*24,-62);str(g,'rgba(11,59,80,.25)',4)}for(const[a,b,r]of[[-34,-76,30],[34,-76,30],[0,-84,36],[-16,-112,26],[18,-112,26],[0,-138,20]]){circ(g,a,b,r);fil(g,lg(g,-60,-150,60,-60,'#5cf0bb',P.em))}cherry(g,0,-146,.72)},s)}
// ---------- people
function folks(g,t){const o6=sm((t-19.9)/1.0)*(1-sm((t-23.7)/1.0)),xl=170-150*o6+52*sm((t-24)/.8),xr=905+180*o6-46*sm((t-24)/.8),s=1.75,y=1592,b=ph=>Math.sin(t*2.4+ph)*1.6;const up=t>14.2&&t<19.9;
 at(g,xl,y,()=>person(g,{t,c:[P.em,P.em2],hj:'#E6EEF1',hj2:'#b7cad3',mood:t>14.6&&t<19.5?1:2,lx:t>9.6&&t<12.4?.2:.8,ly:t<9.6?-.7:up?-1:-.2,bl:blink(t,1),hL:[-46,-62],hR:t<9.6?[36,-141]:t<10.4?[50,-150]:t>26.9?[62,-104]:[46,-66]}),s);
 const wow=t>14.6&&t<23.4,hl=t<3.6&&t>1.2?[-60,-118+8*Math.sin(t*9)]:wow?[-50,-148]:[-46,-64],hr=wow?[50,-148]:t>7.9&&t<9.2?[58,-128]:[46,-62];
 at(g,xr,y,()=>{person(g,{t,ph:1.4,c:['#ffffff',P.si],hair:'#1d1410',beard:1,mood:wow&&t<20.4?1:wow?0:t>9.7&&t<14?0:2,lx:t>14&&t<19.9?-.5:-.8,ly:t<4?-.2:up?-1:t<14&&t>4.2?-.5:-.2,bl:blink(t,2),hL:hl,hR:hr});at(g,0,b(1.4)-(t>14.6?26*Math.abs(damp(t,14.6,7,2.6)):0),()=>{rr(g,-36,-214,72,32,8);fil(g,lg(g,-36,0,36,0,'#ffffff',P.si));for(const[a,q,r]of[[-28,-228,24],[28,-228,24],[0,-238,30]]){circ(g,a,q,r);fil(g,lg(g,-50,-260,50,-200,'#ffffff','#d3e0e5'))}rr(g,-30,-228,60,22,8);fil(g,'#f6fafb');g.beginPath();g.moveTo(-36,-190);g.lineTo(36,-190);str(g,P.em,6)})},s)}
// ---------- words
const big=(g,t,a,b,s,y,fs,c)=>{if(t<a||t>b)return;const v=1-sm((t-b+.18)/.18);T(g,s,540,y,fs,c,{al:cl((t-a)/.16)*v,sc:.90+.10*bk((t-a)/.32,2)})};
function words(g,t){g.fillStyle=lg(g,0,0,0,600,'rgba(0,22,33,.94)','rgba(0,24,36,.80)','rgba(0,26,39,0)');g.fillRect(0,0,W,600);g.fillStyle=lg(g,0,1640,0,H,[0,'rgba(0,26,39,0)'],[.42,'rgba(0,24,36,.86)'],[1,'rgba(0,22,33,.94)']);g.fillRect(0,1640,W,280);
 if(t<3.95){const v=1-sm((t-3.75)/.2);T(g,'خصم 10%',540,286,168,P.amL,{al:v,sc:1+.02*damp(t,0,14,4)});big(g,t,2.55,3.95,'بسيطة… صح؟',430,108,'#fff')}
 big(g,t,4.25,9.45,'بايع بـ1,000 دينار',262,112,'#fff');big(g,t,6.15,7.80,'التكلفة 800',400,116,P.siL);big(g,t,7.92,9.45,'والربح 200',400,124,P.emL);
 big(g,t,9.90,12.55,'الخصم 100',262,124,P.amL);big(g,t,11.15,12.55,'من وين راحت؟',400,112,'#fff');
 big(g,t,12.75,14.02,'مش من التكلفة',336,120,'#fff');big(g,t,14.15,16.05,'راحت من الربح!',336,132,P.emL);
 big(g,t,16.20,19.95,'خصم 10%',256,116,'#fff');big(g,t,18.05,19.95,'أكل نصّ ربحك!',404,136,P.amL);
 big(g,t,20.20,23.75,'صار لازم تبيع مرتين',256,102,'#fff');big(g,t,21.95,23.75,'عشان تربح زي أول',396,112,P.emL);
 big(g,t,24.10,99,'قبل ما تعطي خصم',256,104,'#fff');big(g,t,25.50,99,'احسبه من الربح',396,126,P.emL);
 T(g,'أرقام للتوضيح',540,1788,30,P.si,{w:700});T(g,'snbelsystem@',540,1836,36,P.siL,{w:700})}
// ---------- frame
function draw(g,t){const[cx,cy,z,oy]=cam(t);g.fillStyle=P.k1;g.fillRect(0,0,W,H);g.save();g.translate(540,oy);g.scale(z,z);g.translate(-cx,-cy);
 shop(g,t);folks(g,t);counter(g);
 const s6=sm((t-19.95)/1.0),of=ei(seg(t,OUT,OUT+.75)),x1=540-215*s6-1100*of,n1=t<LIFT?10:9;
 if(t<OUT+.8){glow(g,x1,1050,520,'rgba(120,235,215,.16)');cake(g,x1,t,n1,{main:1});if(t<LIFT)cherry(g,x1,CBY-10*TH-hop(t,9)-(damp(t,8.05,11,3.2)*16));
  if(t>LIFT+.2&&t<20.1){const a=sm((t-LIFT-.4)/.4)*(1-sm((t-19.8)/.3));g.save();g.globalAlpha*=a*(.6+.25*Math.sin(t*5));g.setLineDash([18,14]);rr(g,x1-TW/2,CBY-10*TH-4,TW,TH-6,16);str(g,P.amL,6);g.restore()}}
 if(t>C2-.1&&t<OUT+.8){const x2=lerp(1500,755,bk(seg(t,C2,C2+.75),1.1))+1000*of;glow(g,x2,1050,520,'rgba(120,235,215,.16)');cake(g,x2,99,9);const y=CBY-9*TH-104;for(const[x,d]of[[x1,0],[x2,.18]])info(g,x,y,'ربح','100',seg(t,21.25+d,21.55+d)*(1-seg(t,OUT-.3,OUT-.1)),{c:P.em2,k:.86});if(t>22.05){const u=seg(t,22.1,22.4)*(1-seg(t,OUT-.3,OUT-.1));if(u>0){g.save();g.globalAlpha*=u;num(g,'+',540,y+30,110,P.amL);g.restore()}}}
 // braces and cards beside the first cake
 const a1=eo(seg(t,6.2,6.6))*(1-seg(t,14.0,14.25)),a2=eo(seg(t,7.95,8.3))*(1-seg(t,19.75,20));
 if(a1>0){brace(g,770,CBY-8*TH+8,CBY-6,a1,P.siL);info(g,912,1010,'التكلفة','800',a1,{c:P.k3})}
 if(a2>0){const fl=seg(t,18.75,19.05),b2=t>LIFT+.5;brace(g,770,CBY-(b2?9:10)*TH+6,CBY-8*TH-8,a2,P.emL);info(g,b2?lerp(912,892,sm((t-16)/.8)):912,b2?lerp(800,836,sm((t-LIFT-.4)/.6)):800,'الربح',fl<.5?'200':'100',a2,{c:P.em2,n:fl<.5?P.em2:'#A85F00',fy:fl>0&&fl<1?Math.max(.06,Math.abs(Math.cos(PI*fl))):1,k:1+.10*damp(t,19.05,16,4)})}
 board(g,t);if(t>26.6){cupcake(g,430+0*t,CT+6,bk(seg(t,26.75,27.1),2.2),t);sparks(g,430,CT-90,t-27.0,12,P.amL,120)}
 discount(g,t);if(t>13.2&&t<14.1)badge(g,352,CBY-5*TH-36,0,seg(t,13.2,13.45)*(1-seg(t,13.95,14.1)),50);if(t>11.1&&t<12.55){const p=bpos(t);at(g,p[0]+128,p[1]-92,()=>{const u=bk(seg(t,11.15,11.4),2.4)*(1-sm((t-12.4)/.15));at(g,0,0,()=>{circ(g,0,0,50);fil(g,'#fff');num(g,'؟',0,28,82,P.k1)},u)})}
 if(t>27.0)confetti(g,540,1180,t-27.05,46,560,[P.emL,P.amL,'#ffffff',P.em]);
 g.restore();words(g,t)}
function subs(f){const t=f/30,a=cam(t),b=cam(t+1/30);let d=Math.max(Math.abs((b[1]-a[1])*a[2]),Math.abs((b[0]-a[0])*a[2]),Math.abs(a[2]-b[2])*900);const p=bpos(t),q=bpos(t+1/30);if(t<20.5)d=Math.max(d,Math.hypot(p[0]-q[0],p[1]-q[1])*.8);if(t>C2-.05&&t<C2+.7||t>OUT&&t<OUT+.8||t>BD&&t<BD+.5||t>EAT&&t<EAT+.6)d=Math.max(d,24);return d<4?4:Math.min(12,Math.ceil(d/4.5)+3)}
const CV=document.createElement('canvas');CV.width=W;CV.height=H;const GG=CV.getContext('2d');const AC=document.createElement('canvas');AC.width=W;AC.height=H;const AG=AC.getContext('2d');
window.frame=(f,sub=1)=>{if(sub<=1){GG.setTransform(1,0,0,1,0,0);draw(GG,f/30);return CV.toDataURL('image/jpeg',.94).split(',')[1]}for(let i=0;i<sub;i++){GG.setTransform(1,0,0,1,0,0);draw(GG,Math.max(0,(f+(i+.5)/sub*.6-.3)/30));AG.globalAlpha=1/(i+1);AG.drawImage(CV,0,0)}return AC.toDataURL('image/jpeg',.94).split(',')[1]};window.subs=subs;
