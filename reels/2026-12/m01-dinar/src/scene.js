const TOT=44*B,SL=3*B,TI=[4*B,8*B,12*B,15*B],VAL=[100,65,37,21,8],X=[0,-1350,-2700,-4050,-5500],X4=X[4];
const T0=18*B,T1=22*B,DR=26.6*B,T2=30*B,RT=33.6*B,T3=34*B,TB=38*B,MZ=TB+.36,LZ=42*B;
function value(t){let v=100;TI.forEach((q,i)=>{if(t>=q)v=lerp(VAL[i],VAL[i+1],eo((t-q)/.55))});if(t>DR)v=lerp(8,5,eo((t-DR)/.3));if(t>RT)v=lerp(5,8,bk((t-RT)/.35));return v}
const rad=v=>165*(v/100)**.34;
const DX=[[0,270],[2.52,270],[3.60,X[1]+285],[4.42,X[1]+285],[5.48,X[2]+275],[6.20,X[2]+275],[6.90,X[3]+300],[7.62,X[3]+300],[8.30,X4+175]];
const cam=t=>kf([[0,270,1.92,1575],[1.0,270,2.0,1582],[1.46,5,1.10,1540],[2.52,-5,1.17,1548],[3.60,X[1]+15,1.07,1540],[4.42,X[1]+8,1.13,1546],[5.48,X[2]+25,1.12,1546],[6.2,X[2]+15,1.19,1552],[6.90,X[3]+20,1.10,1546],[7.62,X[3]+10,1.17,1552],[8.30,X4+168,2.2,1430],[10.2,X4+168,2.42,1440],[10.85,X4+20,1.62,1500],[11.35,X4-60,1.42,1500],[12.0,X4-88,1.38,1500],[13.9,X4-95,1.33,1500],[14.45,X4-55,1.10,1535],[17.7,X4-50,1.14,1540]],t,t>2.5&&t<8.4?sm:io);
// ---------- prerendered backdrops
function cv(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c}
function skyline(w,h,c1,c2,lit,hmin,hmax,sd){seed=sd;const c=cv(w,h),g=c.getContext('2d');let x=0;while(x<w-60){const bw=70+rnd()*130,bh=hmin+rnd()*(hmax-hmin);const ww=Math.min(bw,w-x);g.fillStyle=lg(g,0,h-bh,0,h,c1,c2);const k=rnd();g.beginPath();g.roundRect(x,h-bh,ww,bh,[k<.3?ww/2:10,k<.3?ww/2:10,0,0]);g.fill();if(rnd()<.3){g.fillRect(x+ww/2-3,h-bh-50,6,54)}if(rnd()<.35){g.beginPath();g.roundRect(x+ww*.2,h-bh-26,ww*.35,30,6);g.fill()}
 for(let yy=h-bh+34+(k<.3?ww/3:0);yy<h-40;yy+=38)for(let xx=x+16;xx<x+ww-24;xx+=30)if(rnd()<lit){g.fillStyle=rnd()<.25?'rgba(242,169,59,.62)':'rgba(70,230,174,.32)';g.fillRect(xx,yy,13,18)}x+=ww+rnd()*14}return c}
const SK1=skyline(2400,760,'#07364a','#052b3c',.16,220,640,11),SK2=skyline(2600,560,'#0a4459','#063145',.26,120,430,29);
const BUSH=(()=>{seed=5;const c=cv(700,360),g=c.getContext('2d');g.filter='blur(9px)';for(let i=0;i<16;i++){circ(g,90+rnd()*520,300-rnd()*130,60+rnd()*60);fil(g,i%3?'#03202b':'#06382f')}return c})();
const STARS=(()=>{seed=3;return [...Array(90)].map(()=>[rnd()*1300-100,rnd()*1050,rnd()*2.4+.8,rnd()*6])})();
function tile(g,c,x,y,sc){const w=c.width*sc;let q=((x%w)+w)%w-w;for(;q<W;q+=w)if(q+w>0)g.drawImage(c,q,y-c.height*sc,w+1,c.height*sc)}
function back(g,C){const[cx,z,oy]=C;g.fillStyle=lg(g,0,0,0,oy,[0,'#001521'],[.35,P.k1],[.75,'#06394b'],[1,'#0b5563']);g.fillRect(0,0,W,H);
 for(const[a,b,r,p]of STARS){circ(g,((a-cx*.03)%1300+1300)%1300-100,b,r);g.save();g.globalAlpha*=.35+.35*Math.sin(p+cx*.004);fil(g,P.siL);g.restore()}
 glow(g,540,oy-60,760,'rgba(16,183,127,.30)');const z1=1+(z-1)*.35,z2=1+(z-1)*.6;tile(g,SK1,-cx*.18*z1,oy+6,z1);tile(g,SK2,-cx*.42*z2+300,oy+6,z2);
 g.fillStyle=lg(g,0,oy-300,0,oy,'rgba(6,57,75,0)','rgba(11,80,96,.55)');g.fillRect(0,oy-300,W,300);
 g.fillStyle=lg(g,0,oy,0,H,'#0a4153',P.k2,P.k0);g.fillRect(0,oy,W,H-oy);g.fillStyle='rgba(70,230,174,.45)';g.fillRect(0,oy,W,4);
 const n=170*z;let q=((-cx*z)%n+n)%n-n;for(;q<W;q+=n){g.fillStyle='rgba(201,214,220,.20)';g.beginPath();g.moveTo(q,oy+110*z);g.lineTo(q+92*z,oy+110*z);g.lineTo(q+80*z,oy+126*z);g.lineTo(q-14*z,oy+126*z);g.fill()}}
function front(g,C){const[cx,z,oy]=C;const z3=1+(z-1)*1.2;for(let i=-11;i<3;i++){const x=540+(i*690+330-cx*1.5)*z3;if(x>-760&&x<W+300)g.drawImage(BUSH,x-350*z3,H-250*z3,700*z3,360*z3)}}
// coins thrown between two points
function throwCoins(g,t,t0,A,Bp,n,r,hgt,dt=.045,dur=.5){for(let i=0;i<n;i++){const u=(t-t0-i*dt)/dur;if(u<=0||u>=1)continue;const e=sm(u)*.35+u*.65;qirsh(g,lerp(A[0],Bp[0],e)+Math.sin(i*2.3)*26*Math.sin(PI*u),lerp(A[1],Bp[1],e)-hgt*(1+.22*Math.sin(i*1.7))*Math.sin(PI*u),r*(1-.25*u),u*14+i,u*3+i)}}
const stackXY=k=>[X4+5,-14-k*20];
function world(g,t,C){const[cx,z,oy]=C;g.save();let sh=0;for(const[q,a]of[[SL,20],[TI[0]+.05,7],[TI[1]+.55,9],[TI[2]+.58,9],[6.93,18],[TI[3]+.5,8],[DR,16]])if(t>q)sh+=a*Math.sin((t-q)*75)*Math.exp(-(t-q)*9);g.translate(540+sh*.5,oy+sh);g.scale(z,z);g.translate(-cx,0);
 const vis=x=>Math.abs(x-cx)*z<1050;
 // --- 1 payroll
 if(vis(-190)&&t>1.38){const k=bk((t-1.42)/.38,1.6),x=-190,up=sm((t-TI[0]+.12)/.15)*(1-sm((t-2.75)/.2));at(g,x,0,()=>{glow(g,0,-300,430,'rgba(16,183,127,.35)');rr(g,-250,-560,500,560,34);fil(g,lg(g,0,-560,0,0,'#0d5f58','#083f45'));rr(g,-214,-430,428,250,22);fil(g,P.k1);for(let i=0;i<8;i++){g.beginPath();g.moveTo(-286+i*71.5,-560);g.lineTo(-214.5+i*71.5,-560);g.lineTo(-214.5+i*71.5,-468);g.arc(-250.2+i*71.5,-468,35.7,0,PI);g.closePath();fil(g,i%2?P.siL:P.em)}rr(g,-296,-586,592,42,20);fil(g,P.em2);sign(g,0,-670,430,'الرواتب')},1,k);
  [[-330,250,P.si,0],[-190,285,P.em,.11],[-50,245,P.am,.22]].forEach(([bx,h,c,d],i)=>{const kk=bk((t-1.5-d*.6)/.3),j=up*Math.abs(Math.sin((t-TI[0])*10+i*1.1))*70;bean(g,bx,-j,h*Math.max(.01,kk),c,{up,t,j,lx:.03,hair:['#2b1a10','#14100e','#4a2a14'][i],skin:['#D6A276','#C08A5C','#E0B088'][i]})})}
 // --- 2 purchases
 if(vis(X[1]-190)){const x=X[1]-190,dv=kf([[2.75,-900],[3.45,0]],t,eo)[0],door=sm((t-3.40)/.18)*(1-sm((t-TI[1]-.52)/.12)),lv=0;truck(g,x+dv+lv,0,{door,w:(dv+lv)/54,b:10*damp(t,3.45,20,6)+14*damp(t,TI[1]+.62,26,5)-3*Math.abs(Math.sin(t*22))*(dv||lv?1:.25),rot:-.03*damp(t,3.42,14,5)})}
 // --- 3 rent
 if(vis(X[2]-190)){const x=X[2]-190,q=sm((t-TI[2]+.22)/.16)*(1-sm((t-TI[2]-.52)/.09)),gu=damp(t,TI[2]+.6,20,6);sign(g,x,-810,330,'الإيجار',{rot:.04*Math.sin(t*3)});house(g,x,0,{eat:q,sx:1+.05*gu+.03*q,sy:1-.06*gu,lx:.7,ly:.8,sly:t<TI[2]-.25})}
 // --- 4 expenses monster
 if(vis(X[3]-190)&&t<9){const x=X[3]-190,u=seg(t,6.62,6.93),y=t<6.93?-1500*(1-u*u):0,sq=damp(t,6.93,18,7),mo=sm((t-TI[3]+.06)/.12)*(1-sm((t-TI[3]-.62)/.1));if(t>6.6){puff(g,x,0,t-6.93,9);at(g,x,0,()=>monster(g,0,0,{t,y,mouth:.35+.75*mo+(t>7.7?.25*Math.abs(Math.sin(t*14)):0),lx:.9,hL:[-190,-300-60*mo+20*Math.sin(t*9)],hR:[250,-250-120*mo]}),1+.16*sq,1-.18*sq);sign(g,x+10,-790,400,'المصاريف',{sc:Math.max(.001,bk((t-6.98)/.3)),c:P.si,rot:-.03})}}
 // --- 5..7 the profit pile, the return of the monster, the screen
 const last=t>T1-.2&&t<TB+.9;
 if(last&&t>T2-.1){const k=bk((t-T2)/.42,1.2)*(1-ei((t-17.32)/.36)),al=Math.max(0,(t-T2-.42));at(g,X4-45,0,()=>{if(t>17&&k<.03)return;g.translate(0,1500*(1-k));glow(g,0,-640,620,'rgba(16,183,127,.38)');for(const q of[-1,1]){rr(g,q*250-16,-420,32,420,10);fil(g,'#0a3346')}rr(g,-420,-900,840,520,44);fil(g,'#0a2c3b');rr(g,-420,-900,840,520,44);str(g,P.si2,10);rr(g,-392,-872,784,464,26);fil(g,lg(g,0,-872,0,-408,'#05293a','#04202e'));
   T(g,'مصاريف هالشهر',366,-800,52,P.siL,{align:'right',sh:0,w:800});const hs=[92,120,100,138,112,126,236],bl=.5+.5*Math.sin(t*12);hs.forEach((h,i)=>{const e=eo((t-T2-.25-i*.045)/.35),L=i==6,hh=(L&&t>RT?lerp(236,130,eo((t-RT)/.4)):h)*e;rr(g,350-i*103-74,-440-hh,74,hh,14);fil(g,L&&t<RT?lg(g,0,-440-hh,0,-440,P.amL,P.am):lg(g,0,-440-hh,0,-440,P.emL,P.em2))});
   const w=t<RT;if(al>0){const k2=bk(al/.25,2.4);at(g,-276,-740,()=>{if(w)glow(g,0,0,190,'rgba(242,169,59,.7)',bl);rr(g,-112,-48,224,92,40);fil(g,w?P.am:P.em);T(g,w?'300+':'✓',0,24,w?74:64,w?P.k1:'#fff',{sh:0})},k2)}},1,1)}
 if(last){const mx=kf([[11.0,X4-1000],[11.62,X4-300],[16.15,X4-300],[17.1,X4-1300]],t,sm)[0],wk=(t>11&&t<11.62)||t>16.15,gr=sm((t-25*B+.2)/.15)*(1-sm((t-12.75)/.2)),sad=t>T2+.42,st=damp(t,T2+.42,30,6);
  if(t>11&&t<17.2){const la=!sad&&t>12.7;at(g,mx,0,()=>monster(g,0,0,{s:.98,t,y:wk?-34*Math.abs(Math.sin(t*13)):la?-16*Math.abs(Math.sin(t*15)):-50*Math.max(0,st),sad,mouth:gr?.85:la?.5+.3*Math.sin(t*30):.25,lx:t>16.3?-.9:.95,ly:sad?.6:.2,rot:la?.05*Math.sin(t*15):0,hR:sad?[190,-120]:gr?[290,-150-20*k3(t)]:[240,-190],hL:sad?[-180,-110]:[-205,-160]}),1,1-.30*sm((t-T2-.42)/.18)*(1-sm((t-16.0)/.25)));
   if(sad&&t<16.3){g.save();g.globalAlpha*=.8*(1-sm((t-16.1)/.2))*sm((t-T2-.42)/.15);ell(g,mx,4,235,30);str(g,P.am,9);g.restore()}}
  // pile
  for(let k=0;k<8;k++){const a=T1+.58+.12*k,[sx,sy]=stackXY(k),D=dinPos(t),j=7-k,u0=(t-a+.34)/.34;if(u0<=0)continue;
   if(u0<1){const u=u0;qirsh(g,lerp(D.x,sx,u),lerp(-110,sy,u)-210*Math.sin(PI*u),38,u*9);continue}
   const o=TB+.05*k;if(t>o){const u=(t-o)/.3;if(u<1)qirsh(g,lerp(sx,D.x,u),lerp(sy,-110,u)-190*Math.sin(PI*u),38,u*9);continue}
   if(j<3){const f=(25+.5*j)*B,r=(32+.5*(2-j))*B,M=[mx+20,-215];if(t>f&&t<f+.5){const u=(t-f)/.5;qirsh(g,lerp(sx,M[0],u),lerp(sy,M[1],u)-190*Math.sin(PI*u),38,u*12);continue}if(t>=f+.5&&t<=r)continue;if(t>r&&t<r+.5){const u=(t-r)/.5;qirsh(g,lerp(M[0],sx,u),lerp(M[1],sy,u)-240*Math.sin(PI*u),38,-u*12);continue}}
   const lt=j<3&&t>RT-1?(32+.5*(2-j))*B+.5:a;const b=t>lt?-10*Math.abs(damp(t,lt,24,12)):0;qflat(g,sx+Math.sin(k*2.1)*3,sy+b,44)}
  if(t>RT)sparks(g,X4+5,-120,t-RT,14,P.emL,170)}
 // --- the dinar
 const D=dinPos(t);puff(g,270,0,t-SL,11,'rgba(201,214,220,.6)',230);dinar(g,D);
 TI.forEach((q,i)=>{const n=[9,8,7,7][i],to=[[-190,-250],[X[1]+80,-215],[X[2]-190,-110],[X[3]-190,-215]][i],sp=i==0?160:0;if(t>q-.05&&t<q+1.1){sparks(g,D.x,-D.r*1.5,t-q,10,P.amL,D.r*1.25);if(i==0)for(let c=0;c<3;c++)throwCoins(g,t,q+.02*c,[D.x-60,-240],[-330+140*c,-250],3,26,230,.12,.48);else throwCoins(g,t,q,[D.x-60,-D.r*1.5],to,n,i==3?25:27,220,.045,.5)}});
 [[40,-800,'3,500 دينار',TI[0]+.38,2.9],[X[1]+40,-520,'2,800 دينار',TI[1]+.38,4.7],[X[2]+70,-640,'1,600 دينار',TI[2]+.38,6.5],[X[3]+100,-660,'1,300 دينار',TI[3]+.38,8.0]].forEach(([x,y,s,a,b])=>{if(t>a&&t<b)tag(g,x,y+8*Math.sin(t*4),s,(t-a)/.3)});
 g.restore()}
const k3=t=>Math.sin(t*20);
function dinPos(t){const v=value(t),r=rad(v),x=kf(DX,Math.max(0,t),sm)[0],d=.02,x2=kf(DX,Math.max(0,t+d),sm)[0],sp=Math.abs(x2-x)/d,run=cl(sp/700);
 const s={t,x,gy:0,r,run,ph:-x/(r*.62)*1.0,mood:0,lx:-.5,ly:0,y:0,sx:1,sy:1,rot:0,aL:.95,aR:.95,bl:0};
 const bt=((t%2.3)+2.3)%2.3;s.bl=bt<.13?Math.sin(bt/.13*PI):0;
 if(run>.05){s.y=-Math.abs(Math.sin(s.ph))*r*.20*run;s.rot=-.16*run;s.aL=.6+1.1*Math.sin(s.ph)*run;s.aR=.6-1.1*Math.sin(s.ph)*run;s.lx=-.9}
 else{s.sy=1+.018*Math.sin(t*5);s.sx=1-.018*Math.sin(t*5)}
 const m=[[TI[0],.2],[TI[1],.45],[TI[2],.62],[TI[3],.85],[T1,.15],[25*B,1],[T2+.42,.5],[32*B+.5,.1]];for(const[q,a]of m)if(t>=q)s.mood=a;
 if(t<1.5){s.lx=.1*Math.sin(t*2);s.aR=-1.05+.38*Math.sin(t*12);s.joy=.5;s.rot=.05*Math.sin(t*4);s.y=-Math.abs(Math.sin(t*2*PI/ (14/15)))*26;const c=seg(t,.86,1.0),j=seg(t,1.0,SL),e=sm((t-1)/.07);if(t>.86&&t<=1.0){s.sy=1-.17*sm(c);s.sx=1+.13*sm(c);s.y*=1-c}else if(t>1&&t<SL){s.y=-560*4*j*(1-j)*(1-.15*j);s.sy=lerp(.83,1+.12*(1-j),e);s.sx=lerp(1.13,1-.09*(1-j),e);s.tuck=Math.sin(PI*j);s.rot=2*PI*io(j);s.aL=lerp(.95,-.9,e);s.aR=lerp(-1.05,-.9,e)}}
 if(t>=SL&&t<SL+.9){const q=sm((t-SL)/.045)*Math.cos((t-SL)*24)*Math.exp(-(t-SL)*8);s.sy*=1-.30*q;s.sx*=1+.24*q}
 TI.forEach((q,i)=>{const u=t-q;if(u>-.12&&u<0){s.sy*=1+.10*sm((u+.12)/.12);s.sx*=1-.07*sm((u+.12)/.12)}if(u>=0&&u<.95){const z=lerp(-.5,1,sm(u/.06))*Math.cos(u*26)*Math.exp(-u*6);s.sy*=1-.20*z;s.sx*=1+.17*z;s.rot+=.10*Math.sin(u*30)*Math.exp(-u*5);s.aL=-.75;s.aR=-.55;s.lx=-.9;s.ly=-.1}});
 if(t>8.3&&t<T1){const u=t-T0;s.lx=u<.45?0:.0;s.ly=u>.42?-1:.2;s.aL=1.15-.75*sm((u-.42)/.2);s.aR=1.15-.75*sm((u-.42)/.2);s.y=-34*Math.abs(damp(t,T0+.42,14,5));s.rot=.05*Math.sin(t*3)}
 if(t>=T1&&t<25*B){s.lx=-.8;s.ly=.4;s.aL=-.2+.6*Math.sin((t-T1)*26*2)*.3;s.y=-16*Math.abs(Math.sin((t-T1)*13))}
 if(t>=25*B&&t<T2+.4){s.lx=-.95;s.ly=0;s.aL=-1.1+.25*Math.sin(t*30);s.aR=-1.1-.25*Math.sin(t*30);s.rot=.045*Math.sin(t*34)*(t<13?1:.3);s.y=-80*Math.abs(damp(t,25*B,11,4));if(t>DR){const q=sm((t-DR)/.05)*Math.cos((t-DR)*24)*Math.exp(-(t-DR)*6);s.sy*=1-.25*q;s.sx*=1+.2*q}}
 if(t>=T2+.4&&t<32*B+.4){s.lx=-.95;s.ly=-.2;s.aL=-.28+.06*Math.sin(t*18);s.aR=.4;s.rot=-.09;s.y=-40*Math.abs(damp(t,T2+.42,12,6))}
 if(t>=32*B+.4&&t<TB){s.lx=-.6;s.joy=1;s.aL=-1.05+.3*Math.sin(t*16);s.aR=-1.05-.3*Math.sin(t*16);s.y=-60*Math.abs(Math.sin((t-RT)*7.0));s.sy*=1+.06*Math.sin((t-RT)*14)}
 if(t>=TB){s.mood=0;s.joy=1;s.lx=0;s.aL=s.aR=-1;s.y=-30*Math.abs(Math.sin((t-TB)*12))}
 return s}
// ---------- the route map (finale)
const PT=[[830,560],[300,700],[790,880],[300,1070],[790,1250],[450,1500]];
const PATHP=(()=>{const o=[];for(let i=0;i<PT.length-1;i++){const a=PT[i],b=PT[i+1];for(let k=0;k<40;k++){const u=k/40,m=(a[1]+b[1])/2;const bx=(1-u)**3*a[0]+3*(1-u)**2*u*a[0]+3*(1-u)*u*u*b[0]+u**3*b[0],by=(1-u)**3*a[1]+3*(1-u)**2*u*m+3*(1-u)*u*u*m+u**3*b[1];o.push([bx,by])}}o.push(PT[5]);return o})();
function road(g,n,c,w,dash){g.beginPath();for(let i=0;i<=n;i++){const p=PATHP[Math.min(i,PATHP.length-1)];i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])}if(dash)g.setLineDash(dash);str(g,c,w);g.setLineDash([])}
function map(g,t){const u=t-MZ,pr=cl((u-.18)/.92),n=Math.floor((sm(pr)*.6+pr*.4)*(PATHP.length-1));g.save();const zi=ei((t-LZ)/.55),z=lerp(1.5,1,eo(u/.5))*lerp(1,3.4,zi),fx=lerp(540,450,zi),fy=lerp(1000,1390,zi);g.translate(540,1000);g.scale(z,z);g.translate(-fx,-fy);
 g.globalAlpha*=sm(u/.25)*(1-sm((t-LZ-.28)/.24));
 road(g,PATHP.length-1,'rgba(0,14,22,.55)',104);road(g,PATHP.length-1,'#0c4a5e',88);road(g,PATHP.length-1,'rgba(201,214,220,.35)',5,[24,26]);if(n>0){g.save();g.shadowColor=P.emL;g.shadowBlur=30;road(g,n,P.em,30);g.restore();road(g,n,P.emL,9)}
 const S=[[1,'الرواتب','3,500',()=>{bean(g,-60,0,150,P.si,{t});bean(g,10,0,170,P.em,{t});bean(g,78,0,148,P.am,{t})},-1],[2,'المشتريات','2,800',()=>at(g,20,0,()=>truck(g,0,0,{door:0}),.46),1],[3,'الإيجار','1,600',()=>at(g,0,0,()=>house(g,0,0,{lx:.2}),.33),-1],[4,'المصاريف','1,300',()=>at(g,0,0,()=>monster(g,0,0,{t,mouth:.3,sad:false}),.42),1]];
 for(const[i,nm,v,f,sd]of S){const q=(i*40-14)/(PATHP.length-1),on=(u-.18)/.92>q*.92,k=bk((u-.18-.92*q*.92)/.26,2.2);const p=PT[i];if(!on)continue;const ix=p[0]+sd*-0+(sd<0?-90:90),iy=p[1]+40;at(g,ix,iy,()=>{glow(g,0,-70,190,'rgba(16,183,127,.35)');f()},k);at(g,p[0]+(sd<0?330:-330),p[1]+18,()=>{T(g,nm,0,-34,62,P.siL,{w:800});rr(g,-142,-14,284,80,40);fil(g,P.em);T(g,v+' دينار',0,44,52,'#fff',{sh:0})},k)}
 const k=bk((u-1.02)/.3,2.2);if(u>1.02){at(g,735,1500,()=>{T(g,'ربحك',0,-34,74,P.am);rr(g,-152,-14,304,96,48);fil(g,P.am);T(g,'800 دينار',0,54,62,P.k1,{sh:0})},k);sparks(g,450,1440,u-1.02,14,P.amL,190)}
 const p=PATHP[n],q=PATHP[Math.min(n+1,PATHP.length-1)],mv=pr>0&&pr<1;const dn={t,x:p[0],gy:p[1]+14,r:62,run:mv?.9:0,ph:u*26,y:mv?-Math.abs(Math.sin(u*26))*16:-46*Math.abs(Math.sin((u-1.02)*9)),mood:0,joy:1,lx:mv?Math.sign(q[0]-p[0])*.7:0,aL:mv?.6:-1,aR:mv?.6:-1};if(t<LZ+.2)dinar(g,dn);g.restore()}
// ---------- words
const nq=v=>'دينار',fmt=v=>v.toLocaleString('en-US');
function duo(g,t,a,b,s1,f1,s2,f2,c2,y1=236,y2=424,d2=.3){if(t<a||t>=b)return;const q=1-cl((t-b+.13)/.13),u=(t-a)/.24;T(g,s1,540,y1+34*(1-eo(u)),f1,'#fff',{al:cl(u*1.6)*q});const w=t-a-d2;if(w>0){const k=bk(w/.26,2.4);T(g,s2,540,y2,f2,c2,{sc:lerp(.55,1,k),al:cl(w/.08)*q,rot:.05*(1-eo(w/.35))})}}
function words(g,t){const E=16*B;let k=null;if(t<1.3)k=1-sm((t-1.06)/.2);if(t>TOT-.35)k=sm((t-TOT+.35)/.3);
 if(k!==null&&k>0){T(g,'وين راحوا',540,236-50*(1-k),116,'#fff',{al:k});T(g,'الـ10,000؟',540,440-50*(1-k),206,P.am,{al:k})}
 if(t>=1.42&&t<T0){const n=TI.filter(q=>t>=q).length,q=1-cl((t-T0+.12)/.12),u=(t-1.42)/.25;T(g,'ضل من مبيعات الشهر',540,216+20*(1-eo(u)),88,'#fff',{al:cl(u)*q});const v=Math.round(value(t)*2)*50,w=n?t-TI[n-1]:9,e=n?1+.20*Math.exp(-w*7):.8+.2*bk(u),hot=n&&w<.62;g.save();g.globalAlpha*=q*cl(u*2);const s=fmt(v);g.font='900 200px TJ';const nw=g.measureText(s).width;g.font='900 96px TJ';const uw=g.measureText(nq(v)).width,tw=nw+uw+34;at(g,540,430,()=>{T(g,s,tw/2-nw/2,0,200,hot?P.am:P.emL);T(g,nq(v),-tw/2+uw/2,0,96,'#fff')},e);g.restore()}
 duo(g,t,T0,T1-.02,'وربحك منهم؟',112,'800 دينار بس',146,P.am,236,424,.62);
 duo(g,t,T1+.1,26*B,'وإذا المصاريف',118,'زادت 300 دينار؟',122,P.am);duo(g,t,26*B+.05,T2,'ربحك بيصير',118,'500 دينار بس',146,P.am);duo(g,t,T2+.05,T3,'عرفتها أول بأول؟',118,'بتلحقها',206,P.emL);duo(g,t,T3+.05,TB,'وربحك',118,'بيرجع 800',190,P.emL);
 duo(g,t,TB+.1,LZ+.12,'اعرف وين بيروح',112,'كل دينار',206,P.emL,216,416,.47);
 T(g,'أرقام للتوضيح',540,1768,30,P.si2,{w:700});T(g,'snbelsystem@',540,1816,36,P.siL,{w:700})}
function draw(g,t){g.globalAlpha=1;g.setTransform(1,0,0,1,0,0);const C=cam(t),mo=t>MZ-.02?1:0;
 if(t<MZ+.45){back(g,C);const o=seg(t,MZ,MZ+.42);g.save();if(o>0){const z=lerp(1,.42,eo(o));g.globalAlpha=1-sm(o);g.translate(540,1000);g.scale(z,z);g.translate(-540,-1000)}world(g,t,C);g.restore();if(t<MZ)front(g,C)}
 if(t>=MZ){if(t>=MZ+.45)back(g,[X4-45-(t-MZ)*60,1.05,1510]);g.save();g.globalAlpha=.55*sm((t-MZ)/.4)*(1-sm((t-LZ-.3)/.4));g.fillStyle='#00202e';g.fillRect(0,0,W,H);g.restore();map(g,t);
  if(t>LZ+.2){const tt=t-TOT,o=sm((t-LZ-.2)/.42);if(o>0){const C2=cam(0);g.save();g.globalAlpha=o;back(g,C2);g.restore();const z=lerp(.34,1,eo((t-LZ-.2)/.62));g.save();g.globalAlpha=cl((t-LZ-.2)/.12);g.translate(540,1130);g.scale(z,z);g.translate(-540,-1130);world(g,tt,C2);g.restore();if(o>=1)front(g,C2)}}}
 // night + spotlight on the last eight
 const n=sm((t-8.2)/.22)*(1-sm((t-T1-.05)/.35));if(n>0){const[cx,z,oy]=C,D=dinPos(t),x=540+(D.x-cx)*z;g.save();g.globalAlpha=n;g.fillStyle='rgba(0,14,22,.80)';g.beginPath();g.rect(0,0,W,H);g.moveTo(x-60,0);g.lineTo(x-250,oy+20);g.ellipse(x,oy+20,250,46,0,PI,0,true);g.lineTo(x+60,0);g.closePath();g.fill('evenodd');g.fillStyle=lg(g,0,0,0,oy,'rgba(255,230,180,.02)','rgba(255,230,180,.20)');g.beginPath();g.moveTo(x-60,0);g.lineTo(x-250,oy+20);g.ellipse(x,oy+20,250,46,0,PI,0,true);g.lineTo(x+60,0);g.fill();g.restore()}
 g.fillStyle=lg(g,0,0,0,620,'rgba(0,20,31,.80)','rgba(0,20,31,0)');g.fillRect(0,0,W,620);g.fillStyle=lg(g,0,1600,0,H,'rgba(0,20,31,0)','rgba(0,20,31,.85)');g.fillRect(0,1600,W,320);
 const f=TI.reduce((a,q)=>a+(t>=q?.07*Math.exp(-(t-q)*16):0),0)+(t>=SL?.05*Math.exp(-(t-SL)*14):0)+(t>=RT?.07*Math.exp(-(t-RT)*12):0);if(f>.004){g.fillStyle=`rgba(255,240,210,${f})`;g.fillRect(0,0,W,H)}
 words(g,t)}
const M=cv(W,H),MG=M.getContext('2d',{willReadFrequently:false}),A=cv(W,H),AG=A.getContext('2d');
window.subs=f=>{const t=f/30,a=cam(t-.015),b=cam(t+.015),v=Math.abs(b[0]-a[0])*a[1]+600*Math.abs(b[1]-a[1])+Math.abs(b[2]-a[2]);const w=[[.95,1.75],[2.7,3.5],[6.6,7.05],[11.0,11.7],[13.95,14.55],[17.3,17.75],[18.05,18.6],[19.6,20.25]].some(q=>t>=q[0]&&t<=q[1]);return Math.max(w?12:4,Math.min(18,Math.round(v/4)))};
window.frame=(f,sub,q=.94)=>{const t=f/30;if(sub<2){draw(AG,t)}else for(let i=0;i<sub;i++){draw(MG,Math.min(TOT-1e-4,t+(i/sub-.25)*.55/30));AG.globalAlpha=1/(i+1);AG.drawImage(M,0,0);AG.globalAlpha=1}return A.toDataURL('image/jpeg',q).slice(23)};
