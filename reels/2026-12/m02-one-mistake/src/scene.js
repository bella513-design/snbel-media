const TOT=30.4,ST=1.35,S0=1.2,HT=[0,1,2,3,4,5].map(j=>2.025+ST*j),CR=10.125,RW0=11.625,FX=13.3,WH=15.1,G0=15.665,TK=[0,1,2,3,4,5].map(j=>16.45+ST*j),TW=24.55,TH=25.43,SP=640;
const RI=[52,66,84,104,128,154],NAMES=['كشف الزبون','المبيعات','الضريبة','الأرباح','التقارير','القرار'],DRAW=[customer,board,calc,sack,binder,manager];
const TXT={bad:['17,400','15,000','2,400','ربح وهمي','كلها غلط','توسّع!'],ok:['1,740','1,500','240','ربح حقيقي','مضبوطة','قرار صح']};
const dirOf=i=>((i%2)+2)%2==0?-1:1;            // even shelves : rolls to the left
// position on the run : hits H[i] at x=0 of shelf i
function run(t,H,rf,ts,x0,y0){let i=-1;while(i<H.length-1&&t>=H[i+1])i++;const r=rf(t);
 if(i<0){const u=cl((t-ts)/(H[0]-ts));if(u<.5){const v=u/.5;return{x:lerp(x0,345,v),y:lerp(y0,-r,v)-SP+(-190*Math.sin(PI*Math.min(1,v*1.02))),r,i:-1,air:v<.96}}const v=(u-.5)/.5;if(v<.45){const w=v/.45;return{x:345+26*Math.sin(PI*w),y:-SP-r+(SP)*w*w,r,i:-1,air:true}}return{x:lerp(345,0,(v-.45)/.55),y:-r,r,i:-1}}
 if(i>=H.length-1)return{x:0,y:i*SP-r,r,i};const u0=(t-H[i])/(H[i+1]-H[i]),u=u0-.35*Math.sin(2*PI*u0)/(2*PI),d=dirOf(i);
 if(u<.36)return{x:d*345*(u/.36),y:i*SP-r,r,i};if(u<.70){const w=(u-.36)/.34;return{x:d*(345+30*Math.sin(PI*w)),y:i*SP-r+SP*w*w,r,i,air:true}}return{x:d*345*(1-(u-.70)/.30),y:(i+1)*SP-r,r,i}}
const rz=t=>{let r=43;HT.forEach((h,i)=>{r=lerp(r,RI[i],bk((t-h)/.25,2))});return t>HT[5]?lerp(r,250,sm((t-HT[5])/1.1)):r};
function zpos(t){ // the bad zero in act one
 if(t<S0){const y=t<.30?lerp(-470,-128,ei(t/.30)):-128-(t>.95?12*Math.abs(Math.sin((t-.95)*13)):0);return{x:146,y:-SP+y,r:43,sit:true,sq:t<.30?0:damp(t,.30,30,9)}}
 if(t<HT[5])return run(t,HT,rz,S0,146,-128);
 const u=cl((t-HT[5])/(CR-HT[5])),r=rz(t),h=4*600*u*(1-u);if(t<CR)return{x:-20*Math.sin(PI*u),y:5*SP-140*(1-u)-r-h-(u>.9?0:0),r,air:true,big:true};return{x:0,y:5*SP-r-30-26*Math.abs(damp(t,CR,13,4.5)),r,won:true}}
const cam1=t=>kf([[0,0,-SP,1.62,1500],[S0,0,-SP,1.70,1508],[HT[0]-.06,0,0,1.32,1330],...HT.slice(0,5).flatMap((h,i)=>[[h+.22,0,i*SP,1.32,1330],[h+1.24,0,(i+1)*SP,1.32,1330]]),[HT[5]+.17,0,5*SP,1.2,1390],[CR-.62,0,5*SP,.90,1530],[CR-.13,0,5*SP,.90,1530],[CR+.11,0,5*SP,1.12,1460],[RW0,0,5*SP,1.02,1480]],t,sm);
const cam2=t=>kf([[FX,0,-SP,1.66,1500],[G0,0,-SP,1.56,1490],[TK[0]-.05,0,0,1.32,1330],...TK.slice(0,5).flatMap((h,i)=>[[h+.22,0,i*SP,1.32,1330],[h+1.24,0,(i+1)*SP,1.32,1330]]),[TK[5]+.4,0,5*SP,1.36,1340]],t,sm);
// ---------- the ledger world
const PAPER=(()=>{const c=document.createElement('canvas');c.width=1080;c.height=720;const g=c.getContext('2d');for(let y=0;y<=720;y+=48){g.fillStyle=y%240==0?'rgba(70,230,174,.20)':'rgba(143,176,189,.10)';g.fillRect(0,y,1080,y%240==0?3:2)}for(const x of[180,420,660,900]){g.fillStyle='rgba(143,176,189,.12)';g.fillRect(x,0,2,720)}seed=21;g.globalAlpha=.075;for(let i=0;i<15;i++){g.save();g.translate(60+rnd()*960,90+rnd()*600);g.rotate((rnd()-.5)*.5);T(g,['1,740','240','1,500','0','16%','9','350','4,200','7'][i%9],0,0,60+rnd()*90,P.siL,{sh:0});g.restore()}return c})();
function backz(g,C,tint=0){const[cx,by,z,oy]=C;g.fillStyle=lg(g,0,0,0,H,'#001b29','#05364a','#04283a');g.fillRect(0,0,W,H);const s=1+(z-1)*.4,ph=720*s;let y=((-by*.55*s)%ph+ph)%ph-ph;for(;y<H;y+=ph)g.drawImage(PAPER,540-540*s*1.05,y,1080*s*1.05,ph+1);glow(g,540,950,820,'rgba(16,183,127,.20)');if(tint>0)glow(g,540,950,900,'rgba(242,169,59,.24)',tint)}
function shelf(g,i,floor){const d=dirOf(i),x0=floor?-900:d<0?-286:-640,x1=floor?900:d<0?640:286;rr(g,x0,14,x1-x0,40,14);fil(g,P.k0);rr(g,x0,0,x1-x0,40,14);fil(g,lg(g,0,0,0,40,'#1d7188','#0c4a5e'));g.fillStyle='rgba(70,230,174,.65)';g.fillRect(x0+8,0,x1-x0-16,4);if(!floor){const ex=d<0?-286:286;circ(g,ex-d*-22,20,8);fil(g,P.emL)}}
function plate(g,i,c){at(g,0,96,()=>{rr(g,-190,-42,380,84,30);fil(g,P.k1);rr(g,-190,-42,380,84,30);str(g,c,6);T(g,i<0?'الفاتورة':NAMES[i],0,20,54,c,{sh:0})})}
function ground(g){g.fillStyle=lg(g,0,40,0,900,'#06384b',P.k0);g.fillRect(-1200,40,2400,1400)}
// one station; m = 1 falling act, 2 = fixed act ; h = seconds since it was hit / checked
function station(g,i,m,h,t){const d=dirOf(i),D=DRAW[i];
 if(m==1){const f=h>0?Math.min(1,h/.24):0,ang=i==5?0:d*(Math.PI*.46)*(h>0?bk(h/.42,1.1)*(h<.02?0:1):0),j=h>0?-70*Math.sin(PI*Math.min(1,h/.36)):0,o={t,bad:h>0,dim:h<=0,mood:h>0?1:0,lx:h>-.5&&h<=0?-d*.9:0,ly:h<0?-.5:0,txt:h>0?TXT.bad[i]:'؟',bl:bl(t,i),over:h>0?bk(h/.3,2):0,inf:i==3&&h>0?1+.42*Math.sin(PI*Math.min(1,h/.5)):1};
  if(i==5){const c=t-CR;o.mood=t>HT[5]?1:0;o.ly=t>HT[5]&&c<0?-1:0;o.br=c>0?Math.min(1,bk(c/.22,1.5)):0;o.my=c>0?-420*4*cl(c/.8)*(1-cl(c/.8))*.6+ (c>.8?0:0):t>HT[5]?-16*Math.abs(Math.sin((t-HT[5])*20))*Math.exp(-(t-HT[5])*4):0;o.mr=c>0?2*PI*io(c/.8):0;at(g,c>0?-250*eo(c/.8):0,0,()=>D(g,{...o,br:0,...(c>0?{}:{})}),c>0?.0001:1);if(c>0){at(g,0,0,()=>desk(g,o));at(g,-300*eo(c/.8),0,()=>boss(g,o))}return}
  at(g,d*110*f,j,()=>D(g,o),1,1,ang);if(h>0)badge(g,-d*150,-330,false,h/.2,50)}
 else{const ok=h>0,hop=ok?-54*Math.abs(Math.sin(Math.min(h,.72)*PI/.36))*Math.exp(-h*2.2):0,q=ok?Math.cos(h*22)*Math.exp(-h*7)*sm(h/.04):0;at(g,0,hop,()=>D(g,{t,bad:false,dim:!ok,mood:ok?2:0,txt:ok?TXT.ok[i]:'؟',lx:ok?0:-d*.6,ly:ok?0:-.4,bl:bl(t,i)}),1+.08*q,1-.10*q);if(ok){badge(g,i==5?178:150,-330,true,h/.2,50);sparks(g,0,-170,h,14,P.emL,190)}}}
const bl=(t,i)=>{const q=((t+i*.7)%2.6+2.6)%2.6;return q<.13?Math.sin(q/.13*PI):0};
function boss(g,o){manager_only(g,o)}
function manager_only(g,o){g.save();g.beginPath();g.rect(-400,-1400,800,1400-60);g.clip();const s=manager;g.restore();at(g,0,(o.my||0),()=>{rr(g,-74,-190,148,180,56);fil(g,lg(g,-74,0,74,0,'#1a6f8a','#0c4a5e'));g.beginPath();g.moveTo(-9,-180);g.lineTo(9,-180);g.lineTo(13,-114);g.lineTo(0,-96);g.lineTo(-13,-114);g.closePath();fil(g,P.em);circ(g,0,-244,66);fil(g,'#C99264');g.save();circ(g,0,-244,66);g.clip();g.beginPath();g.ellipse(-6,-304,78,36,0,0,2*PI);fil(g,'#1d1410');g.restore();face(g,0,-238,60,{mood:1,t:o.t,ink:'#2f1a0c'});for(const k of[-1,1]){limb(g,k*66,-150,k*138,-236,k*10,10,24,'#12607a');circ(g,k*140,-242,17);fil(g,'#C99264');rr(g,k*34-15,-24,30,30,8);fil(g,P.k0)}},1,1,o.mr||0)}
function desk(g,o){for(const k of[-1,1])at(g,k*o.br*60,0,()=>{g.beginPath();g.moveTo(0,-126);g.lineTo(k*236,-126);g.lineTo(k*236,-92);g.lineTo(k*216,-92);g.lineTo(k*206,0);g.lineTo(k*150,0);g.lineTo(k*150,-60);g.lineTo(0,-60);g.closePath();fil(g,lg(g,0,-126,0,0,P.siL,P.si2));rr(g,k>0?0:-244,-140,244,30,10);fil(g,'#fff')},1,1,-k*o.br*.38)}
// the heap after the crash
const HEAP=[[-330,1.25,.86],[330,-1.35,.86],[-190,-1.05,.80],[205,1.1,.82],[-395,.5,.70]];
function heap(g,t){HEAP.forEach(([x,a,s],k)=>{const u=(t-CR-.10-.10*k)/.42;if(u<=0)return;const y=u<1?-1500*(1-u*u):-60*Math.abs(damp(t,CR+.10+.10*k+.42,16,6));at(g,x,5*SP+y-20,()=>DRAW[k](g,{t,bad:true,mood:1,txt:TXT.bad[k],over:0}),s,s,a*Math.min(1.0,u))})}
function run1(g,t){const C=cam1(t),[cx,by,z,oy]=C;backz(g,C,sm((t-HT[4])/1.5));g.save();let sh=0;HT.forEach((q,i)=>{if(t>q)sh+=(5+3*i)*Math.sin((t-q)*78)*Math.exp(-(t-q)*10)});if(t>CR)sh+=46*Math.sin((t-CR)*70)*Math.exp(-(t-CR)*5);g.translate(540+sh*.6,oy+sh);g.scale(z,z);g.translate(-cx,-by);const vis=y=>Math.abs((y-by)*z)<2000;
 at(g,0,5*SP,()=>ground(g));for(const k of[-1,1]){g.fillStyle=lg(g,k*560-14,0,k*560+14,0,P.k0,'#14586d',P.k0);g.fillRect(k*560-14,-2*SP,28,7*SP)}
 const Z=zpos(t),bdv=t>=.30;
 if(vis(-SP)){at(g,0,-SP,()=>{shelf(g,-1);plate(g,-1,P.emL);at(g,0,0,()=>invoice(g,{t,mood:t<.30?0:t<.6?1:t<2.4?1:4,lx:t<.3?.3:.9,ly:t<.3?-.8:.2,txt:bdv?(t<S0?'15,00':'15,000'):'1,500',tx:bdv&&t<S0?-33:0,wide:bdv?bk((t-.30)/.2):0,bad:bdv,bl:t<.3?0:bl(t,8)}),1+.05*damp(t,.30,34,9),1-.06*damp(t,.30,34,9));if(bdv)badge(g,150,-446,false,(t-.42)/.2,44)})}
 for(let i=0;i<6;i++)if(vis(i*SP))at(g,0,i*SP,()=>{shelf(g,i,i==5);if(i<5||t<CR)plate(g,i,t>HT[i]?P.am:P.si2);if(i==5||t<CR+.10+.10*i)station(g,i,1,t-HT[i],t)});
 if(t>CR-.1)heap(g,t);
 HT.forEach((q,i)=>{sparks(g,0,i*SP-150,t-q,14,P.amL,170+14*i);puff(g,0,i*SP,t-q,7,'rgba(201,214,220,.5)',150)});if(t>CR){puff(g,0,5*SP,t-CR,15,'rgba(230,238,241,.75)',430);sparks(g,0,5*SP-120,t-CR,22,P.am,420)}
 if(!Z.air&&Z.i>=0||Z.big){g.save();g.globalAlpha=.4;ell(g,Z.x,Z.big?5*SP-134:Math.round((Z.y+Z.r)/SP)*SP+3,Z.r*(Z.big?.5+.6*cl(1-(5*SP-Z.y-Z.r)/800):.9),Z.r*.14);fil(g,'#000c14');g.restore()}
 const ro=Z.sit?0:Z.won?.08*Math.sin(t*9):Z.big?2*PI*io((t-HT[5])/(CR-HT[5])):-Z.xr||0;
 zero(g,Z.x,Z.y,Z.r,{t,rot:Z.sit||Z.won||Z.big?ro:roll(t),lx:Z.sit?(t>.5?-.7:0):0,ly:Z.big?.8:0,legs:false,sx:1+.16*(Z.sq||0),sy:1-.18*(Z.sq||0)});
 if(t>.44&&t<1.62)at(g,0,-SP-206,()=>{const k=bk((t-.44)/.2,2.4)*(1-ei((t-1.48)/.14));rr(g,-122*k,-32*k,244*k,64*k,32*k);fil(g,P.am);T(g,'صفر زيادة',0,17*k,Math.max(1,46*k),P.k1,{sh:0})},1,1,-.05);
 if(t>=.02&&t<.62){const u=t<.3?ei(t/.3):1-ei((t-.36)/.26);at(g,250+190*(1-u),-SP-150-260*(1-u),()=>{pen(g)},1,1,.18)}
 g.restore()}
function pen(g){g.save();g.rotate(.72);rr(g,-19,-330,38,270,16);fil(g,lg(g,-19,0,19,0,P.em,P.em2));g.fillStyle=P.siL;g.fillRect(-19,-104,38,16);g.beginPath();g.moveTo(-19,-62);g.lineTo(19,-62);g.lineTo(0,-4);g.closePath();fil(g,'#E9C893');g.beginPath();g.moveTo(-7,-24);g.lineTo(7,-24);g.lineTo(0,-2);g.closePath();fil(g,P.k0);g.restore()}
// accumulated rolling angle
const ROLL=(()=>{const a=[0];let p=null;for(let k=0;k<=680;k++){const t=S0+k*.012,z=t<HT[5]?run(t,HT,rz,S0,146,-128):null;if(z&&p)a.push(a[a.length-1]+(z.x-p.x)/z.r);else if(z)a.push(0);p=z}return a})();const roll=t=>{const k=(t-S0)/.012;if(k<=0)return 0;const i=Math.min(ROLL.length-2,Math.floor(k));return lerp(ROLL[i],ROLL[i+1],Math.min(1,k-i))};
function run2(g,t){const C=cam2(t),[cx,by,z,oy]=C;backz(g,C);g.save();let sh=0;for(const[q,a]of[[WH,16]])if(t>q)sh+=a*Math.sin((t-q)*76)*Math.exp(-(t-q)*9);g.translate(540+sh*.5,oy+sh);g.scale(z,z);g.translate(-cx,-by);const vis=y=>Math.abs((y-by)*z)<2000;at(g,0,5*SP,()=>ground(g));for(const k of[-1,1]){g.fillStyle=lg(g,k*560-14,0,k*560+14,0,P.k0,'#14586d',P.k0);g.fillRect(k*560-14,-2*SP,28,7*SP)}
 const ok=t>=WH,h=t-WH;
 if(vis(-SP))at(g,0,-SP,()=>{shelf(g,-1);plate(g,-1,P.emL);const q=ok?Math.cos(h*22)*Math.exp(-h*7)*sm(h/.04):0;at(g,0,ok?-44*Math.abs(Math.sin(Math.min(h,.72)*PI/.36))*Math.exp(-h*2.4):0,()=>invoice(g,{t,mood:ok?2:t>FX+.2?0:4,lx:ok?0:.8,ly:-.2,txt:ok?'1,500':'15,00',tx:ok?0:-33,wide:ok?0:1,bad:!ok,bl:bl(t,8)}),1+.07*q,1-.09*q);if(!ok)badge(g,150,-446,false,1,44);else{badge(g,150,-446,true,h/.2,50);sparks(g,40,-120,h,20,P.emL,260)}});
 for(let i=0;i<6;i++)if(vis(i*SP))at(g,0,i*SP,()=>{shelf(g,i,i==5);plate(g,i,t>TK[i]?P.emL:P.si2);station(g,i,2,t-TK[i],t)});
 if(!ok){const near=t>WH-.62,k=seg(t,FX+.11,FX+.31);g.beginPath();g.ellipse(146,-SP-126,66,74,0,-PI/2,-PI/2+2*PI*eo(k));if(k>0)str(g,P.am,9);zero(g,146,-SP-128-(near?9*Math.abs(Math.sin(t*20)):0),43,{t,lx:near?.9:-.6,ly:near?-.6:0,rot:near?.10*Math.sin(t*30):.06*Math.sin(t*5)})}else if(h<.9)zero(g,146-1150*eo(h/.8),-SP-128-520*Math.sin(PI*cl(h/.8)*.62),43+40*h,{t,rot:-16*h,dizzy:true});
 if(t>WH-.75&&t<WH+.62){const a=seg(t,WH-.72,WH-.18),b=seg(t,WH-.18,WH),c=seg(t,WH+.18,WH+.56);let x=lerp(820,470,eo(a)),y=lerp(-900,-330,eo(a)),r=lerp(.6,.35,a);x=lerp(x,190,ei(b));y=lerp(y,-120,ei(b));r=lerp(r,-.10,ei(b));if(h>0&&h<.16){x+=26*Math.sin(h*80)}x=lerp(x,900,ei(c));y=lerp(y,-640,ei(c));eraser(g,x,-SP+y,r,t)}
 // the good news running down the same way
 if(t>G0&&t<TK[5]+.02){const p=run(t,TK,()=>46,G0,0,-300);const b=(k)=>{const q=run(t-k,TK,()=>46,G0,0,-300);return[q.x,q.y]};g.save();g.lineCap='round';for(let k=9;k>0;k--){if(t-k*.026<G0+.03)continue;const[a,c]=b(k*.026),[d,e]=b((k-1)*.026);g.beginPath();g.moveTo(a,c);g.lineTo(d,e);g.strokeStyle=`rgba(70,230,174,${.55*(1-k/10)})`;g.lineWidth=64*(1-k/12);g.stroke()}g.restore();glow(g,p.x,p.y,150,'rgba(70,230,174,.55)');badge(g,p.x,p.y,true,1,46)}
 g.restore()}
// ---------- the pyramid : everybody balances on one correct invoice
const PY=[[0,-250,0,.66],[1,0,0,.66],[2,248,0,.66],[3,-128,1,.68],[4,128,1,.68],[5,0,2,.64]],LVY=[0,-284,-498];
function plank(g,w){rr(g,-w/2,8,w,24,12);fil(g,P.k0);rr(g,-w/2,-4,w,26,12);fil(g,lg(g,0,-4,0,22,'#2a8aa3','#0f5068'));g.fillStyle='rgba(70,230,174,.65)';g.fillRect(-w/2+10,-4,w-20,4)}
function tower(g,t,oy){backz(g,[0,(t-TW)*60,1,1600]);g.save();g.translate(0,oy);const zz=.975+.035*sm((t-TW-2.58)/3.2);g.translate(540,1620);g.scale(zz,zz);at(g,0,0,()=>{ground(g);shelf(g,0,true)});glow(g,0,-620,700,'rgba(16,183,127,.38)');
 const h=t-TH,sw=h>0?Math.sin(h*7.4)*Math.exp(-h*1.55):0,joy=t>TW+2.68,q=h>0?Math.cos(h*26)*Math.exp(-h*7)*sm(h/.04):0;
 at(g,0,0,()=>{invoice(g,{t,mood:h>0&&h<.5?0:2,lx:t<TH+.6&&t>TW+.33?-.9:0,txt:'1,500',bad:false,bl:bl(t,8)});badge(g,170,-250,true,1,54)},.94+.05*q,.94-.05*q);
 const top=-432*(.94-.05*q)/.94-4;for(let L=0;L<3;L++){const e=eo(seg(t,TW+.12+.12*L,TW+.50+.12*L)),bx=[34,70,104][L]*sw,an=[.115,.15,.17][L]*sw;at(g,bx,top+LVY[L]-(1-e)*620,()=>{if(L<2)plank(g,[800,560][L]);for(const[k,x,l,s]of PY){if(l!=L)continue;const wave=joy?-30*Math.max(0,Math.sin((t-TW-2.68)*7.2-k*.8))*sm((t-TW-2.68)/.3):0,pu=t-TH-.12-.10*k;at(g,x,-4+wave,()=>{DRAW[k](g,{t,bad:false,mood:h>0&&h<.8?1:2,txt:TXT.ok[k],lx:h>0&&h<.9?.8*Math.sign(sw):0,bl:bl(t,k)});badge(g,k==5?205:[128,150,122,118,128][k],k==5?-250:k==1?-250:-262,true,1,46*(1+(pu>0&&pu<.36?.42*Math.sin(PI*pu/.36):0)))},s)}},1,1,an)}
 if(t<TW+2.48&&t>TW+.33){const a=seg(t,TW+.36,TH),b=Math.max(0,h);let zx=lerp(-760,-250,ei(a)),zy=-96,r=96,ro=(zx+760)/96;if(h>0){zx=-246-(520*(1-Math.exp(-2.1*b)))-(b>.9?330*ei((b-.9)/.7):0);zy=-96-210*Math.max(0,Math.sin(PI*Math.min(1,b/.62)))*(b<.62?1:0);ro=5.35-b*7}zero(g,zx,zy,r,{t,rot:ro,dizzy:h>0,crack:h>0});if(h>0){sparks(g,-170,-150,h,18,P.am,230);}}
 if(joy)for(let k=0;k<54;k++){const s=(k*7919%997)/997,s2=(k*104729%991)/991,tt=((t-TW-2.68)-s*1.5);if(tt<0)continue;const yy=-1500+tt*430*(1+.5*s2);if(yy>0)continue;at(g,(s-.5)*1100+36*Math.sin(tt*3+k),yy,()=>{rr(g,-9,-15,18,30,4);fil(g,[P.em,P.am,P.siL,P.emL][k%4])},Math.cos(tt*7+k),1,tt*3+k)}
 g.restore()}
// ---------- words
function duo(g,t,a,b,s1,f1,s2,f2,c2,y1=236,y2=424,d2=.3,c1='#fff'){if(t<a||t>=b)return;const q=1-cl((t-b+.12)/.12),u=(t-a)/.22;T(g,s1,540,y1+34*(1-eo(u)),f1,c1,{al:cl(u*1.6)*q});const w=t-a-d2;if(s2&&w>0){const k=bk(w/.26,2.4);T(g,s2,540,y2,f2,c2,{sc:lerp(.55,1,k),al:cl(w/.08)*q,rot:.05*(1-eo(w/.35))})}}
function pair(g,t,a,b,n,v,c,fs){if(t<a||t>=b)return;const q=1-cl((t-b+.07)/.07),u=(t-a)/.18;g.font=`900 ${fs}px TJ`;const A=g.measureText(n).width,Bw=g.measureText(v).width,tw=A+Bw+40;at(g,540,350,()=>{g.globalAlpha*=cl(u*3)*q;T(g,n,tw/2-A/2,0,fs,'#fff');T(g,v,-tw/2+Bw/2,0,fs,c)},.80+.20*bk(u,2.4))}
function words(g,t){if(t<1.86){const k=1-sm((t-1.66)/.18);T(g,'غلطة وحدة',540,250-50*(1-k),168,'#fff',{al:k});T(g,'بتوقّع الكل',540,404-50*(1-k),128,P.am,{al:k})}
 HT.forEach((a,i)=>pair(g,t,a-.02,i<5?HT[i+1]-.02:CR-.05,NAMES[i],'غلط',P.am,[116,142,152,152,146,160][i]));
 if(t>=CR&&t<RW0){const h=t-CR,s=16*Math.exp(-h*6),q=1-cl((t-RW0+.1)/.1);T(g,'والكل وقع!',540+s*Math.sin(t*90),360+s*Math.cos(t*77),178,P.am,{al:cl(h/.05)*q,sc:1.35-.35*eo(h/.2)})}
 if(t>=RW0&&t<FX+.02){const q=cl((t-RW0)/.1)*(1-cl((t-FX+.1)/.1));g.save();g.globalAlpha*=q;const o=16*Math.sin((t-RW0)*10)**2;for(const k of[0,1]){g.beginPath();const x=540+58-k*104-o;g.moveTo(x+52,170);g.lineTo(x-44,222);g.lineTo(x+52,274);g.closePath();fil(g,P.am);str(g,P.am,14)}g.restore();T(g,'خلّينا نرجع لأولها',540,400,114,'#fff',{al:q})}
 duo(g,t,FX+.10,WH-.02,'لقيناها…',96,'صفر زيادة!',168,P.am,222,392,.14);
 duo(g,t,WH,TK[0]-.08,'صلّحها من أولها',126,'',10,P.emL,340,0,9,P.emL);
 TK.forEach((a,i)=>pair(g,t,a-.06,i<5?TK[i+1]-.06:TW+.08,i==5?'والقرار':NAMES[i],i==5?'على رقم صح':'صح',P.emL,[122,150,158,160,152,102][i]));
 duo(g,t,TW+.33,TW+2.48,'هزّها قد ما بدّك',118,'ما بتوقع',160,P.emL,196,346,.85);
 if(t>=TW+2.68){const u=(t-TW-2.68)/.2;T(g,'صلّحها من أولها',540,206,122,P.emL,{sc:.8+.2*bk(u),al:cl(u*2)});const w=(t-TW-3.33)/.25;if(w>0)T(g,'والباقي بيضل واقف',540,322+24*(1-eo(w)),86,'#fff',{al:cl(w)})}
 T(g,'أرقام للتوضيح',540,1768,30,P.si2,{w:700});T(g,'snbelsystem@',540,1816,36,P.siL,{w:700})}
function rwt(t){let u=cl((t-RW0)/(FX-RW0));u=u*u*(3-2*u)*.55+u*.45;return lerp(RW0-.03,.75,u)}
function draw(g,t){g.globalAlpha=1;g.setTransform(1,0,0,1,0,0);
 if(t<RW0)run1(g,t);else if(t<FX){run1(g,rwt(t));const q=Math.min(1,(t-RW0)/.1,(FX-t)/.12);g.save();g.globalAlpha=.16*q;for(let k=0;k<7;k++){const y=((k*311+t*2600)%2200)-140;g.fillStyle=k%2?P.siL:P.emL;g.fillRect(0,y,W,10+26*(k%3))}g.globalAlpha=.30*q;g.fillStyle='#001521';for(let y=0;y<H;y+=8)g.fillRect(0,y,W,3);g.restore()}
 else if(t<TW+.42){const e=io((t-TW+.02)/.44);g.save();g.translate(0,-H*e);run2(g,t);g.restore();if(t>TW-.02){g.save();g.beginPath();g.rect(0,H*(1-e),W,H);g.clip();tower(g,t,H*(1-e));g.restore()}}else tower(g,t,0);
 const gh=t>TW+.2?510:620;g.fillStyle=lg(g,0,0,0,gh,[0,'rgba(0,24,37,.98)'],[.60,'rgba(0,26,40,.95)'],[1,'rgba(0,28,43,0)']);g.fillRect(0,0,W,gh);g.fillStyle=lg(g,0,1620,0,H,'rgba(0,20,31,0)','rgba(0,20,31,.88)');g.fillRect(0,1620,W,300);
 if(t>=CR&&t<CR+.4){g.fillStyle=`rgba(255,240,210,${.07*Math.exp(-(t-CR)*16)})`;g.fillRect(0,0,W,H)}words(g,t)}
const M=cvz(W,H),MG=M.getContext('2d'),A=cvz(W,H),AG=A.getContext('2d');function cvz(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c}
window.subs=f=>{const t=f/30;const w=[[.0,.34],[S0,HT[0]],[HT[5],HT[5]+.3],[CR-.25,CR+.85],[RW0-.05,FX+.05],[WH-.25,WH+.4],[TW-.07,TW+.58],[TH-.15,TH+.4]].some(q=>t>=q[0]&&t<=q[1]);const c=t<RW0?cam1:t<FX?null:t<TW?cam2:null;let v=0;if(c){const a=c(t-.015),b=c(t+.015);v=Math.abs(b[1]-a[1])*a[2]+600*Math.abs(b[2]-a[2])}return Math.max(w?12:(t<TW-.1&&t>1.4)?8:4,Math.min(18,Math.round(v/4)))};
window.frame=(f,sub,q=.94)=>{const t=f/30;if(sub<2)draw(AG,t);else for(let i=0;i<sub;i++){draw(MG,Math.max(0,Math.min(TOT-1e-4,t+(i/sub-.25)*.55/30)));AG.globalAlpha=1/(i+1);AG.setTransform(1,0,0,1,0,0);AG.drawImage(M,0,0);AG.globalAlpha=1}return A.toDataURL('image/jpeg',q).slice(23)};
