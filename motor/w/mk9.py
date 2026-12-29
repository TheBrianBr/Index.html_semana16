s=open('w8.html').read();i=s.index('const S8=');j=s.index('function rays(');k=s.index('function initall(){mkroom()}')
J=r'''
// ===== corpo inteiro, tamarutaca e fundo do mar =====
function ik(a,b,l1,l2,d){const dx=b[0]-a[0],dy=b[1]-a[1],D=Math.min(Math.hypot(dx,dy),l1+l2-1),q=Math.atan2(dy,dx),c=Math.acos(cl((l1*l1+D*D-l2*l2)/(2*l1*D),-1,1));return[a[0]+cos(q+d*c)*l1,a[1]+sin(q+d*c)*l1]}
const mix=(a,b,k)=>a.map((v,i)=>Array.isArray(v)?mix(v,b[i],k):v+(b[i]-v)*k);
function sea(t,o={}){const H=['#1e6fd0','#1c80d8','#1a93dc','#1aa6da','#22b8d2','#36c8cc'];H.forEach((c,i)=>R(-400,-400+i*330,1900,340,c));
 for(let i=0;i<5;i++){g.globalAlpha=.16;const x=-60+i*270+40*sin(t*.5+i);B([[x,-300],[x+110,-300],[x-190,1650],[x-420,1650]].map(q=>q),null,null);g.beginPath();g.moveTo(x,-300);g.lineTo(x+110,-300);g.lineTo(x-190,1650);g.lineTo(x-420,1650);g.fillStyle='#e8fff4';g.fill();g.globalAlpha=1}
 for(let i=0;i<9;i++){const x=i*150-60,h=120+rnd(i+2)*240;B([[x-110,1500],[x-60,1500-h],[x+10,1500-h*1.1],[x+80,1500-h*.8],[x+130,1500]],i%2?'#2a86b8':'#3494c0',null)}
 for(const[x,h,q]of[[60,640,0],[150,420,2],[960,560,1],[1040,760,3]]){const p=[];for(let k=0;k<=8;k++)p.push([x+sin(k*.7+t*1.6+q)*(10+k*6),1520-k*h/8]);L(p,OUT,44);L(p,q%2?'#2fae5e':'#58c84a',28);for(let k=1;k<8;k++){const s=k%2?1:-1,[a,b]=p[k];B([[a,b],[a+s*50,b-34],[a+s*84,b-22+8*sin(t*2+k)],[a+s*46,b+10]],q%2?'#58d07a':'#8fe05a',OUT,7)}}
 inC([[-200,1500],[60,1470],[300,1492],[560,1468],[820,1494],[1100,1466],[1400,1500],[1400,2300],[-200,2300]],()=>{for(let i=0;i<7;i++){const y=1530+i*62;L([[-100,y],[160,y-18],[420,y+10],[700,y-16],[980,y+8],[1250,y-12]],i%2?'#d8a860':'#ffe2a0',12)}for(let i=0;i<30;i++)E(rnd(i)*1080,1520+rnd(i+40)*400,8,6,i%3?'#c8924c':'#fff0c0')},'#f0c478',12);
 for(let i=0;i<16;i++){const v=(t*(.10+.12*rnd(i))+rnd(i+9))%1,r=8+rnd(i+3)*20,x=rnd(i+20)*1080+20*sin(t*2+i);E(x,1500-v*1600,r,r,null,'#e8fcff',7);E(x-r*.3,1500-v*1600-r*.3,r*.22,r*.22,'#fff')}}
function grid(a,b,t){R(-400,-400,1900,2800,a);for(let i=0;i<24;i++){R(-400+i*90,-400,6,2800,b);R(-400,-400+i*90,1900,6,b)}}
function hnd(x,y,r,o={}){at(x,y,o.s||1,r,()=>{const C=o.hurt?{b:'#e0604a',l:'#f59070',s:'#a83a36'}:SK;inC([[-40,-38],[20,-46],[50,-24],[54,14],[34,42],[-30,42],[-50,8]],()=>{R(-60,16,120,40,C.s);L([[-30,-28],[16,-34]],C.l,12)},C.b,11);for(let i=0;i<3;i++)L([[14,-20+i*20],[50,-18+i*18]],C.s,7);L([[-16,2],[14,6]],OUT,20);L([[-16,2],[14,6]],C.l,10)})}
function limb(a,b,c,w,col,hi){L([a,b,c],OUT,w+24);L([a,b,c],col,w);const o=w*.24;L([[a[0]-o,a[1]-o],[b[0]-o,b[1]-o],[c[0]-o,c[1]-o]],hi,w*.17)}
function shoe(x,y,r=0){at(x,y,1,r,()=>{inC([[-46,-44],[14,-48],[40,-22],[92,-6],[104,30],[-52,30]],()=>{R(-70,14,200,30,'#c8c4dc');L([[20,-34],[46,-14]],'#ff5a5a',12);L([[-30,-30],[4,-34]],'#fff',10)},'#f4f1fb',11)})}
// p: hip, chest, f1/f2 pes, h1 mao da frente, h2 mao de tras
function hero(x,y,s,p,t,o={}){at(x,y,s,o.rot||0,()=>{const b=sin(t*4)*5,hip=[p.hip[0],p.hip[1]+b*.5],ch=[p.ch[0],p.ch[1]+b],sh1=[ch[0]+58,ch[1]-28],sh2=[ch[0]-70,ch[1]-34];
 limb(sh2,ik(sh2,p.h2,135,135,1),p.h2,62,HO.s,HO.b);hnd(p.h2[0],p.h2[1],p.r2||0);
 const PC='#34508c',PH_='#5c7cc0';limb([hip[0]-34,hip[1]],ik([hip[0]-34,hip[1]],p.f2,165,165,-1),[p.f2[0],p.f2[1]-30],78,'#28407a',PC);shoe(p.f2[0],p.f2[1],p.s2||0);limb([hip[0]+34,hip[1]],ik([hip[0]+34,hip[1]],p.f1,165,165,-1),[p.f1[0],p.f1[1]-30],82,PC,PH_);shoe(p.f1[0],p.f1[1],p.s1||0);
 const q=(a,c)=>[ch[0]+a+(hip[0]-ch[0])*cl((c+60)/230),ch[1]+c];
 inC([q(-112,-60),q(-60,-92),q(60,-92),q(112,-56),q(112,60),q(96,190),q(0,214),q(-96,190),q(-116,60)],()=>{B([q(40,-100),q(140,-80),q(140,230),q(20,230),q(64,80)],HO.s,null);L([q(-86,-40),q(-92,60),q(-78,160)],HO.h,14);L([q(-96,176),q(0,198),q(96,176)],HO.s,20)},HO.b,12);
 at(ch[0]+4,ch[1]+36,.62,0,()=>B([[0,-60],[12,-14],[56,0],[12,14],[0,72],[-12,14],[-56,0],[-12,-14]],'#d8def0',OUT,12));
 inC([[ch[0]-104,ch[1]-88],[ch[0]-60,ch[1]-122],[ch[0]+60,ch[1]-122],[ch[0]+104,ch[1]-84],[ch[0]+70,ch[1]-34],[ch[0],ch[1]-18],[ch[0]-70,ch[1]-34]],()=>L([[ch[0]-84,ch[1]-84],[ch[0]-30,ch[1]-50]],HO.h,12),HO.l,11);
 at(ch[0]+8,ch[1]-84,.47,(p.hr||0),()=>{g.translate(-540,-1100);head({e:p.e,m:p.m,open:p.open,lx:p.lx==null?.9:p.lx,ly:p.ly||0},t)});
 limb(sh1,ik(sh1,p.h1,135,135,1),p.h1,66,HO.b,HO.l);hnd(p.h1[0],p.h1[1],p.r1||0,{hurt:p.hurt,s:p.hurt?1.45:1.1})})}
const P0={hip:[0,0],ch:[10,-210],f1:[130,300],f2:[-130,300],h1:[170,-220],h2:[70,-150],e:'tenso',m:'tenso'},
PW={hip:[-40,10],ch:[-50,-196],f1:[130,300],f2:[-160,300],h1:[-30,-170],h2:[110,-210],e:'tenso',m:'tenso',hr:-.06},
PP={hip:[50,20],ch:[110,-180],f1:[190,300],f2:[-210,300],h1:[372,-196],h2:[10,-110],e:'tenso',m:'tenso',hr:.10},
PF={hip:[0,0],ch:[-70,-190],f1:[190,120],f2:[60,220],h1:[150,-330],h2:[-190,-330],e:'choque',m:'choque',hr:-.3,lx:.9},
PC_={hip:[0,40],ch:[0,-160],f1:[120,300],f2:[-120,300],h1:[70,-250],h2:[-60,-250],e:'choque',m:'choque'};
function pose(a,b,k){const o={...b};for(const q of['hip','ch','f1','f2','h1','h2'])o[q]=mix(a[q],b[q],k);o.hr=(a.hr||0)+((b.hr||0)-(a.hr||0))*k;return o}
// tamarutaca virada para a esquerda; ext 0..1 = soco
function club(sx,sy,ext,o={}){const A=[sx,sy],a1=PI*(.80-.0*ext),E1=[sx-20-110*ext,sy+120-60*ext],W=[sx+30-300*ext,sy+30+30*ext];L([A,E1],OUT,74);L([A,E1],'#2f9e5a',50);L([[A[0]-8,A[1]-6],[E1[0]-8,E1[1]-8]],'#8ff0a0',10);L([E1,W],OUT,60);L([E1,W],'#e8a030',38);at(W[0],W[1],1+.05*ext,ext>.5?0:.6,()=>{inC([[-66,-10],[-46,-50],[10,-58],[52,-30],[56,24],[14,54],[-44,44]],()=>{B([[0,60],[70,20],[70,-20],[90,90],[-60,90],[-50,30]],'#b01c28',null);L([[-44,-22],[-10,-42]],'#ffd0b8',14)},'#ff4638',13)});return W}
function shrimp(x,y,s,t,o={}){at(x,y,s,o.rot||0,()=>{const w=k=>14*sin(t*4-k*.7);
 for(let k=0;k<5;k++){const X=110+k*92;for(const q of[0,1])L([[X+q*34,70+w(k)],[X+q*34-16+14*sin(t*9+k+q),150],[X+q*34-34+20*sin(t*9+k+q),196]],OUT,30);for(const q of[0,1])L([[X+q*34,70+w(k)],[X+q*34-16+14*sin(t*9+k+q),150],[X+q*34-34+20*sin(t*9+k+q),190]],q?'#ff8a3c':'#ffb050',14)}
 for(const[a,c]of[[-.75,'#3a7cf0'],[-.35,'#ff6a3c'],[.05,'#3a7cf0'],[.45,'#ff6a3c']])at(596,-6+w(6),1,a+.06*sin(t*3),()=>inC([[0,-34],[120,-62],[176,-10],[126,46],[0,34]],()=>{L([[20,0],[150,-6]],'#ffe08a',12)},c,12));
 for(let k=5;k>=0;k--){const X=110+k*88,Y=-6+w(k),r=104-k*7;inC([[X-62,Y-r],[X+44,Y-r+4],[X+70,Y],[X+44,Y+r-14],[X-62,Y+r-8],[X-40,Y]],()=>{R(X-80,Y+r*.35,180,120,'#f2c45a');R(X+34,Y-140,30,300,k%2?'#1c6a4c':'#c23a3a');L([[X-40,Y-r+26],[X+10,Y-r+24]],'#b8ffb0',14);for(let i=0;i<4;i++)E(X-30+rnd(i+k*4)*70,Y-r*.5+rnd(i+k*7)*50,8,8,'#1c6a4c')},k%2?'#2f9e5a':'#3cb868',12)}
 inC([[-150,20],[-140,-70],[-70,-126],[40,-130],[112,-90],[120,60],[60,110],[-70,112]],()=>{B([[0,150],[140,60],[140,-140],[70,-100],[60,40]],'#1f7a4a',null);R(-180,70,320,60,'#f2c45a');for(const[a,b,r]of[[-60,-60,20],[-10,-80,15],[30,-40,19],[70,-70,13],[-20,-20,13],[60,10,16]]){E(a,b,r,r,'#fff0b8',OUT,7);E(a,b,r*.4,r*.4,'#8a3a1c')}},'#3cb868',13);
 for(const q of[-1,1]){const p=[[-120,-60],[-230,-170-q*40+10*sin(t*3+q)],[-330+q*20,-220-q*70+24*sin(t*2+q)]];L(p,OUT,22);L(p,'#ff7a4a',10)}
 for(const q of[0,1]){const X=-108+q*96,Y=-196+6*sin(t*3+q*2);L([[-70+q*50,-108],[X,Y+30]],OUT,48);L([[-70+q*50,-108],[X,Y+30]],'#58b8f0',26);E(X,Y,56,62,'#c8f0ff',OUT,13);R(X-52,Y-9,104,18,'#7a5cf0');E(X-18+(o.lx||0)*10,Y,17,20,OUT);E(X-24+(o.lx||0)*10,Y-8,7,7,'#fff');L(q?[[X-34,Y-50],[X+42,Y-72]]:[[X-48,Y-72],[X+28,Y-46]],OUT,17)}
 B([[-156,-112],[-40,-150],[70,-146],[118,-108],[122,-76],[50,-110],[-40,-112],[-150,-74]],'#f7f3ee',OUT,11);
 if(o.happy)B([[-140,24],[-60,30],[-90,72],[-126,62]],'#5a1030',OUT,9);else L([[-140,40],[-104,30],[-66,44]],OUT,13);
 club(-30,92,o.ext2||0);club(-76,96,o.ext||0)})}
function shell(x,y,s,crack){at(x,y,s,0,()=>{inC([[-150,60],[-140,-40],[-70,-130],[40,-140],[130,-70],[150,40],[190,110],[60,140],[-90,130]],()=>{B([[60,-140],[200,-60],[210,160],[-60,160],[80,80]],'#c8683c',null);const p=[];for(let i=0;i<40;i++){const a=i*.42,r=132-i*3.2;p.push([10+cos(a)*r,-4+sin(a)*r])}L(p,'#8a3c28',17);L(p.map(([a,b])=>[a-6,b-9]),'#ffe0b0',8);for(let i=0;i<9;i++)L([[10+cos(i*.7)*90,-4+sin(i*.7)*90],[10+cos(i*.7)*128,-4+sin(i*.7)*128]],'#e8945c',8)},'#f4b478',13);if(crack)for(const q of[[[150,-30],[90,-10],[60,-60],[10,-30]],[[150,-30],[96,30],[50,24],[20,80]],[[90,-10],[96,30]]])L(q,OUT,11*Math.min(1,crack*2))})}
function shfrag(x,y,v,t){for(let i=0;i<20;i++){const a=PI*.5+rnd(i)*4.2+.2,sp=240+rnd(i+7)*520,w=1-Math.exp(-v*2.2);at(x+cos(a)*sp*w-40*w,y+sin(a)*sp*w*.8+130*v*v,.5+rnd(i+11)*.7,a+v*(i%2?2:-2),()=>inC([[-50,-22],[10,-48],[48,-8],[18,34],[-28,24]],()=>L([[-40,0],[30,-20]],i%2?'#8a3c28':'#ffe0b0',12),i%3?'#f4b478':'#e8945c',11))}}
function bub(x,y,r,n,t,c='#e8fcff'){for(let i=0;i<n;i++){const a=i/n*6.28+rnd(i),d=r*(.3+.8*rnd(i+4)),q=r*(.10+.22*rnd(i+8));E(x+cos(a)*d,y+sin(a)*d,q,q,'#9fe8ff',OUT,8);E(x+cos(a)*d-q*.3,y+sin(a)*d-q*.3,q*.28,q*.28,'#fff')}}
function pow(x,y,s,t){at(x,y,s,Math.floor(t*14)*.7,()=>{const p=[];for(let i=0;i<22;i++){const a=i*PI/11,d=i%2?84:180;p.push([cos(a)*d,sin(a)*d])}g.beginPath();p.forEach(q=>g.lineTo(...q));g.closePath();g.fillStyle='#ffe24a';g.fill();g.strokeStyle=OUT;g.lineWidth=14;g.lineJoin='round';g.stroke();E(0,0,58,58,'#fff')})}
const S9=[0,3.5,7.6,12.2,17,22,27,99];
function draw(t){let i=0;while(t>=S9[i+1])i++;const u=t-S9[i];
 if(i==0){const h=2.5,v=u-h,sm=v>0?Math.max(.0,1-v/.9):0;const p=u<1.5?P0:u<2.34?pose(P0,PW,es((u-1.5)/.6)):v<0?pose(PW,PP,Math.pow(cl((u-2.34)/.16),1.5)):{...pose(PP,PF,es((v-.12)/.5)),hurt:1};begin(1+.10*es(u/2.3)+(v>0?.10*Math.exp(-v*4):0),560,955,v>0?46*Math.exp(-v*5):0,t);sea(t);
  Rr(660,1330,420,220,70,'#7a86b8',OUT,14);L([[720,1370],[860,1360]],'#b8c4ea',16);hero(300-(v>.12?90*es((v-.12)/.8):0),1190-(v>.12?40*sin(cl((v-.12)/.8)*PI):0),1,p,t);
  shrimp(840,1250,.52,t,{ext:v>-.05&&v<.55?1:0,lx:-1});if(v>=-.03&&v<.3)pow(690,1010,1+v*1.6,t);if(v>-.03&&v<.7)bub(690,1010,90+320*v,12,t)}
 else if(i==1){begin(1.12-.10*es(u/.6),540,1010,u<.3?26:0,t);sea(t);lines(t,560,960,600,26,'#e8fff8');shrimp(410,960,1.12,t,{ext:u>2.6&&u<2.85?1:0,ext2:u>2.9&&u<3.15?1:0,lx:-.6});
  Rr(120,1420,850,96,12,'#ffd64a',OUT,13);for(let k=0;k<=20;k++)R(144+k*40,1434,8,k%5?30:56,OUT);}
 else if(i==2){const c=u<2.5?es((u-.8)/1.5):0,rel=u>=3.1?Math.min(1,(u-3.1)/.09):0,cc=u<3.1?Math.max(c,u>=2.5?1:0):1-rel;begin(1+.06*cc,540,980,u>3.1&&u<3.6?50*Math.exp(-(u-3.1)*5):cc>.9?5:0,t);grid('#17408c','#2256ae',t);
  const K=cc,ex=rel;Rr(560,760,470,250,110,'#3cb868',OUT,16);L([[640,810],[900,800]],'#b8ffb0',20);R(760,776,26,218,'#1c6a4c');
  L([[640,890],[372,930]],OUT,128);L([[640,890],[372,930]],'#2f9e5a',98);
  // sela-mola
  const sq=1-.55*K,cor=K>.66?'#ff4a3c':K>.33?'#ffc23c':'#58d8ff';L([[600,1010],[520,1010+120*sq],[430,1040+60*sq],[350,1010+130*sq],[352,950]],OUT,74);L([[600,1010],[520,1010+120*sq],[430,1040+60*sq],[350,1010+130*sq],[352,950]],cor,46);L([[590,1000],[516,1000+112*sq],[430,1030+54*sq]],'#fff',10);
  for(let k=0;k<3;k++)if(K>.1&&!ex)at(690-k*74-K*20,1140+k*4,.9*K,0,()=>B([[40,-16],[0,-16],[0,-40],[-50,0],[0,40],[0,16],[40,16]],'#ffe24a',OUT,10));
  const an=2.25-.9*K-.0+ex*1.35,bx=300,by=960,Lh=330,wx=bx+cos(an)*Lh*(ex?1:1),wy=by-sin(an)*Lh*.9;const a2=ex?PI+.15-.25*Math.min(1,(u-3.1)*2):an,wX=bx+cos(a2)*(ex?250:Lh),wY=by-sin(a2)*Lh*.9;
  L([[bx+60,by-30],[wX,wY]],OUT,104);L([[bx+60,by-30],[wX,wY]],'#e8a030',76);L([[bx+50,by-50],[wX-14,wY-14]],'#ffe08a',14);E(bx+60,by-30,58,58,'#8f9ad0',OUT,15);E(bx+60,by-30,22,22,'#e8ecff');
  at(wX,wY,1.75,-a2,()=>inC([[-66,-10],[-46,-50],[10,-58],[52,-30],[56,24],[14,54],[-44,44]],()=>{B([[0,60],[70,20],[70,-20],[90,90],[-60,90],[-50,30]],'#b01c28',null);L([[-44,-22],[-10,-42]],'#ffd0b8',14)},'#ff4638',10));
  if(K>.95){const lk=es((u-2.3)/.2);Rr(438,690-(1-lk)*200,130,110,18,'#c8d0ea',OUT,14);L([[466,692-(1-lk)*200],[466,640-(1-lk)*200],[540,640-(1-lk)*200],[540,692-(1-lk)*200]],OUT,34);L([[466,692-(1-lk)*200],[466,640-(1-lk)*200],[540,640-(1-lk)*200],[540,692-(1-lk)*200]],'#8f9ad0',16);E(503,742-(1-lk)*200,14,18,OUT)}
  if(ex&&u<3.7){for(let k=0;k<7;k++)L([[wX+150+k*20,wY-130+k*44],[wX+420+k*24,wY-130+k*44]],'#fff',14);pow(wX-90,wY,1.1,t)}mini(170,1430,86,'#58a8ff',ex?'feliz':'medo',t,{lx:.6,ly:-1});mini(900,1430,86,'#ff93ad',ex?'feliz':'medo',t+1,{lx:-.6,ly:-1})}
 else if(i==3){const h=2.5,v=u-h,x=v<0?Math.pow(cl((u-.5)/2.0),2.2):1;begin(1.02+.12*es(u/2.4),500,1010,v>0?60*Math.exp(-v*4):u>.5?4:0,t);sea(t*.35);for(let k=0;k<26;k++){const y=560+k*36,q=(rnd(k)*1500+u*(300+900*x))%1700;L([[1250-q,y],[1250-q+120+260*x,y]],'#e8fcff',6+8*rnd(k+5))}
  if(v<0)shell(210,1080,1.25,0);else{shfrag(210,1080,v,t)}
  shrimp(980-50*x,1010,1.15,t*.35,{lx:-1});const cx=850-460*x,cy=1130-30*x;L([[930,1130],[cx+240,cy+70],[cx,cy]],OUT,100);L([[930,1130],[cx+240,cy+70],[cx,cy]],'#e8a030',68);for(let k=1;k<6;k++){g.globalAlpha=.5-k*.08;E(cx+k*64*x,cy,90-k*6,78-k*6,'#ff9a78');g.globalAlpha=1}
  at(cx,cy,1.7,0,()=>inC([[-66,-10],[-46,-50],[10,-58],[52,-30],[56,24],[14,54],[-44,44]],()=>{B([[0,60],[70,20],[70,-20],[90,90],[-60,90],[-50,30]],'#b01c28',null);L([[-44,-22],[-10,-42]],'#ffd0b8',14)},'#ff4638',10));
  if(v>0&&v<.35)pow(290,1080,1.5+v*2,t);if(x>.4)bub(cx-110,cy,60+150*cl(v),9,t);if(v>0&&v<.09)glow('#ffffff',.85)}
 else if(i==4){const g1=es(u/1.9),col=u>2.5?Math.min(1,(u-2.5)/.14):0,v=u-2.64;begin(1.04+.10*es(u/2.5),540,1000,v>0?70*Math.exp(-v*4.5):0,t);grid('#5a1c7a','#702a94',t);const r=(90+230*g1)*(1-col*.96)*(1+.03*sin(t*20));
  at(900+60*es(u/2),1000,2.6,0,()=>inC([[-66,-10],[-46,-50],[10,-58],[52,-30],[56,24],[14,54],[-44,44]],()=>{B([[0,60],[70,20],[70,-20],[90,90],[-60,90],[-50,30]],'#b01c28',null);L([[-44,-22],[-10,-42]],'#ffd0b8',12)},'#ff4638',7));
  if(v<0||v<0)shell(150,1040,1.5,.6);else shfrag(170,1040,v,t);
  if(v<0){E(520,1000,r,r,'#8fe6ff',OUT,16);E(520,1000,r*.86,r*.86,null,'#fff',12);E(520-r*.35,1000-r*.4,r*.2,r*.14,'#fff',null,0,-.6);if(r>120)bub(520,1010,r*.62,10,t);for(let k=0;k<6;k++){const a=k*1.047+t*.5;if(u>1.9)at(520+cos(a)*(r+120),1000+sin(a)*(r+120),1,a,()=>B([[60,-20],[10,-20],[10,-46],[-44,0],[10,46],[10,20],[60,20]],'#ffe24a',OUT,11))}}
  else{const q=1-Math.exp(-v*3);if(v<1){g.globalAlpha=1-v;E(520,1000,120+620*q,120+620*q,null,'#fff39a',30);E(520,1000,60+420*q,60+420*q,null,'#ffffff',20);g.globalAlpha=1}if(v<.5)pow(520,1000,2.2-v*2,t);bub(520,1000,160+300*q,14,t);if(v<.1)glow('#ffffff',.9)}
  mini(200,1480,86,'#58a8ff',v>0?'medo':'feliz',t,{lx:.8,ly:-.8});mini(880,1480,86,'#ff93ad',v>0?'medo':'feliz',t+1,{lx:-.8,ly:-.8})}
 else if(i==5){const h=2.0,v=u-h;const p=u<.9?P0:u<1.75?pose(P0,PW,es((u-.9)/.5)):v<0?pose(PW,PP,.55*cl((u-1.75)/.25)):{...pose(PP,PF,es(v/.25)),hurt:1};begin(v<0?1.06:1.12-.12*es(v/.5),540,955,v>0?70*Math.exp(-v*4):0,t);sea(t);Rr(700,1370,420,200,70,'#7a86b8',OUT,14);L([[760,1410],[900,1400]],'#b8c4ea',16);
  if(v>0&&v<1.1)lines(t,560,1040,360,30,'#fff8c8');const f=v>0?1-Math.exp(-v*2.4):0;hero(250+90*es((u-1.75)/.25)-(v>0?70*f:0),1190-(v>0?260*sin(Math.min(1,v/1.6)*PI):0),1,v>1.6?{...PC_,hurt:1,lx:0}:p,t,{rot:v>0&&v<1.6?-6.283*es(v/1.6):0});
  shrimp(880,1280,.58,t,{ext:v>-.05&&v<.4?1:0,lx:-1,happy:v>.6});if(v>-.03&&v<.3)pow(640,1080,1.4+v*2,t);if(v>-.03&&v<.9)bub(620,1070,100+260*v,14,t);if(v>1.7)for(let k=0;k<5;k++){const a=t*4+k*1.257;star(60+190+cos(a)*150-190+60,700+sin(a)*40,1,a,'#ffe24a')}}
 else{begin(1.02,540,960,0,t);rays(540,900,'#28b8e0','#1c90d0','#c8f6ff');me({e:u%2.4<1.4?'feliz':'tenso',m:'feliz',lx:0,ly:-.5},t);shrimp(520,372,.42,t,{happy:1,ext:(u%1.2)<.2?1:0});fist(400,1420+10*sin(t*3),{bdg:1,rot:.05*sin(t*3)},t);bub(140,1500,90,6,t);bub(960,1250,70,5,t)}
 return c.toDataURL()}
'''
open('w9.html','w').write(s[:i]+s[s.index('function brc('):s.index('function draw(t){let i=0;while(t>=S8')]+J+s[j:k]+'function initall(){mkroom()}\n</script>')
r=open('rw8.py').read()
r=r.replace("SC={'e':","SC={'f':[0,3.5,7.6,12.2,17,22,27,99],'e':").replace("T={'e':","T={'f':31.6,'e':").replace("w8.html","w9.html").replace("-r 30 -i -","-r 60 -i -").replace("P(F(i/30)),i/30","P(F(i/60)),i/60")
a=r.index("RD=(255,80,70)");b=r.index("def capc(");c=r.index("def over(",b);d=r.index("GL['=']",c)
r=r[:a]+'''RD=(255,80,70);GN_=(120,255,170);BL=(110,220,255)
# palavras no ritmo: (inicio, fim, texto, cor)
KW=[(.15,.7,'VOCÊ',WH),(.7,1.2,'CONTRA',WH),(1.2,1.75,'O SOCO',WH),(1.75,2.5,'MAIS RÁPIDO',YE),(2.62,3.45,'DO MAR!',RD),
(3.65,4.6,'TAMARUTACA',YE),(4.7,5.3,'ELA CABE',WH),(5.3,6.0,'NA SUA MÃO',WH),(6.1,6.75,'MAS O SOCO',WH),(6.75,7.55,'É ABSURDO',RD),
(7.75,8.4,'O BRAÇO',WH),(8.4,9.2,'É UMA MOLA',BL),(9.2,9.95,'APERTA...',YE),(9.95,10.65,'TRAVA...',OR),(10.7,11.25,'E SOLTA!',RD),(11.3,12.1,'TIPO ESTILINGUE',WH),
(12.4,13.0,'EM MENOS DE',WH),(13.0,13.8,'3 MILÉSIMOS',YE),(13.8,14.6,'DE SEGUNDO',WH),(14.7,15.6,'CRAAAC!',RD),(15.7,16.9,'ADEUS, CONCHA',WH),
(17.15,17.7,'É TÃO RÁPIDO',WH),(17.7,18.3,'QUE A ÁGUA',WH),(18.3,19.0,'VIRA BOLHA',BL),(19.05,19.6,'E ELA...',WH),(19.64,20.4,'ESTOURA!',RD),(20.5,21.1,'É O SEGUNDO',WH),(21.1,21.95,'GOLPE!',YE),
(22.15,23.1,'REVANCHE?',YE),(23.1,23.95,'AGORA VAI...',WH),(24.2,25.1,'NEM VIU',RD),(25.1,26.0,'O SOCO!',RD),(26.1,26.95,'DE NOVO...',WH)]
def hud(d,a,b,col):
    w=max(tw(a)*1,tw(b)*2)+18;x,y=14,40
    d.rectangle((x-3,y-3,x+w+2,y+37),fill=(16,8,24));d.rectangle((x-1,y-1,x+w,y+35),fill=(222,214,255));d.rectangle((x+1,y+1,x+w-2,y+33),fill=(40,24,72))
    for q,z in((x+3,y+3),(x+w-5,y+3),(x+3,y+30),(x+w-5,y+30)): d.rectangle((q,z,q+1,z+1),fill=(222,214,255))
    _t(d,a,x+int(w/2-tw(a)/2),y+4,1,WH);_t(d,b,x+int(w/2-tw(b)),y+17,2,col)
'''+r[b:c]+'''def over(a,t):
    i=max(k for k in range(7) if t>=SC[k]);u=t-SC[i];p=Image.fromarray(a);d=ImageDraw.Draw(p)
    if i==0: hud(d,'DESAFIO','VOCÊ VS ?',YE)
    elif i==1: hud(d,'TAMANHO',f'{int(10*min(1,max(0,(u-.6)/1.2)))} CM',BL)
    elif i==2: hud(d,'ENERGIA',f'{int(100*(min(1,max(0,(u-.8)/1.5)) if u<3.1 else max(0,1-(u-3.1)/.1)))}%',RD if .8<u<3.1 and u>1.9 else YE)
    elif i==3: hud(d,'VELOCIDADE',f'{int(83*(min(1,max(0,(u-.5)/2))**2.2))} KM/H',RD if u>2.2 else YE)
    elif i==4: hud(d,'FORÇA DO SOCO','ATÉ 1500 N',YE)
    elif i==5: hud(d,'PLACAR',f'VOCÊ 0 X {1 if u<2 else 2}',RD if u>2 else YE)
    for s,e,w,c in KW:
        if s<=t<e: k=t-s;z=5 if tw(w)*4<250 else 4;out(d,w,116+int(7*max(0,1-k/.09)),z,c)
    if i==6:
        out(d,'VOCÊ 0 X 2',32,5 if tw('VOCÊ 0 X 2')*4<250 else 4,RD)
        capc(d,u-.9,['QUAL BICHO','É O PRÓXIMO?'] if u<3 else ['NÃO TENTE','COM UMA DE VERDADE'])
    return np.array(p)
GL['%']='11001 11010 00010 00100 01000 01011 10011'
'''+r[d:]
open('rw9.py','w').write(r)
