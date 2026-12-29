s=open('w5.html').read();i=s.index('function draw(t){let i=0;while(t>=SS')
J=r'''
const S8=[0,3.4,8.2,12.8,17.6,22.2,27,99];
function brc(x,y,s,m,t,o={}){at(x,y,s*(1+.02*sin(t*3)),(o.rot||0)+.02*sin(t*2),()=>{const j=o.j||0;L([[-150,140],[-170,250+j]],OUT,60);L([[-150,140],[-170,244+j]],'#e87796',42);L([[120,150],[140,250+j]],OUT,60);L([[120,150],[140,244+j]],'#e87796',42);
 const p=[[-270,40],[-290,-70],[-225,-170],[-120,-225],[0,-215],[110,-235],[225,-165],[280,-60],[262,60],[180,150],[60,180],[-80,178],[-200,140]];inC(p,()=>{B([[80,-260],[330,-200],[330,220],[-60,220],[140,110],[180,-40]],'#e0688c',null);B([[-260,-70],[-190,-160],[-90,-205],[-60,-160],[-170,-90],[-210,0]],'#ffc3cf',null);[[[-250,-60],[-190,-20],[-210,50]],[[-180,-160],[-140,-110],[-190,-80]],[[-90,-215],[-60,-150],[-120,-120]],[[0,-215],[10,-160],[-30,-130]],[[110,-230],[80,-170],[130,-130]],[[210,-160],[160,-120],[210,-70]],[[275,-50],[215,-20],[235,50]],[[-150,120],[-110,150],[-60,130]],[[90,140],[140,110],[190,120]]].forEach(q=>L(q,'#a83a64',13))},'#ff93ad',12);
 const lid=o.lid||0;for(const q of[-1,1]){if(m=='dorme')L([[q*78-46,-2],[q*78,22],[q*78+46,-2]],OUT,15);else{inC([[q*78-56,-6],[q*78-38,-52],[q*78,-68],[q*78+38,-52],[q*78+56,-6],[q*78+38,40],[q*78,56],[q*78-38,40]],()=>{E(q*78,6,19,20,OUT);E(q*78-6,-2,7,7,'#fff');if(lid>0){R(q*78-70,-80,140,130*lid,'#f08aa4');R(q*78-70,-84+130*lid,140,10,OUT)}},'#fff',9);L([[q*20,m=='medo'?-90:-74],[q*140,m=='medo'?-78:-94]],OUT,15)}}
 if(m=='dorme'){E(0,92,22,20,'#5a1030',OUT,8)}else if(m=='feliz')B([[-64,74],[64,74],[0,140]],'#5a1030',OUT,9);else E(0,100,30,24,'#5a1030',OUT,9)})}
function inside(a,b,c2,t){R(-300,-300,1700,2600,a);for(let i=0;i<13;i++){const p=[];for(let k=0;k<=12;k++)p.push([-120+k*110,60+i*160+44*sin(k*.9+i*1.7+t*.5)]);L(p,b,64);L(p.map(([x,y])=>[x,y-16]),c2,10)}for(let i=0;i<14;i++){const v=(t*.35+rnd(i))%1;E(rnd(i+9)*1080,1900-v*1900,7,7,c2)}}
function lids(k,e){for(const s of[-1,1]){const X=540+s*98,Y=832;B([[X-66,Y-50],[X,Y-66],[X+66,Y-50],[X+64,Y-58+k*78],[X,Y-46+k*92],[X-64,Y-58+k*78]],SK.b,null);L([[X-44,Y-40],[X,Y-50],[X+44,Y-40]],SK.l,9);L([[X-64,Y-58+k*78],[X,Y-44+k*90],[X+64,Y-58+k*78]],OUT,15);L([[X-52,Y-58],[X,Y-70],[X+52,Y-58]],SK.d,6);L([[X-46,Y+58],[X,Y+68],[X+46,Y+58]],'#7a4a6a',12)}}
function you(o,t,k){me(o,t);if(k!=null){g.save();const b=sin(t*2.4+.6)*7,j=o.jit?(rnd(Math.floor(t*24))-.5)*o.jit:0;g.translate(540+j,1100+b+(o.dy||0));g.rotate((o.rot||0)+sin(t*1.5)*.012);g.translate(-540,-1100);lids(k);g.restore()}}
function hold(t,o={}){pad(540,1640,1,0,t,1);hand(-1,t,o);hand(1,t,o)}
function clock(x,y,r,h,t){E(x,y,r,r,'#fff4d0',OUT,14);E(x,y,r*.86,r*.86,null,'#e6a83a',9);for(let i=0;i<12;i++){const a=i*PI/6;L([[x+cos(a)*r*.68,y+sin(a)*r*.68],[x+cos(a)*r*.78,y+sin(a)*r*.78]],OUT,10)}const m=h*2*PI,q=h*2*PI/12;L([[x,y],[x+sin(q)*r*.42,y-cos(q)*r*.42]],OUT,18);L([[x,y],[x+sin(m)*r*.66,y-cos(m)*r*.66]],'#ff5a5a',11);E(x,y,13,13,OUT)}
function draw(t){let i=0;while(t>=S8[i+1])i++;const u=t-S8[i];
 if(i==0){begin(1.02+.02*u,540,960,0,t);bgroom();clock(170,1010,112,u*3.2,t);you({e:u<1.9?'tenso':'feliz',open:1,m:u<1.9?'tenso':'feliz',lx:.3*sin(t*3),ly:.5},t);hold(t,{fast:15})}
 else if(i==1){begin(1.02,540,960,0,t);inside('#5a2a7e','#6c3594','#8a4cb4',t);const n=Math.floor(cl(u/3.6)*24);brc(540,1000+10*n/24,1.25,u>1.4?'medo':'feliz',t,{lid:cl((u-1.6)/2.6)*.62,j:0});for(let k=0;k<24;k++){const v=(u-k*.15)/.5;if(v<0)continue;const a=k*2.4,ex=540+[-330,-200,-70,70,200,330][k%6]+rnd(k)*30,ey=k<12?1400-Math.floor(k/6)*96+rnd(k+3)*20:780-Math.floor((k-12)/6)*92+abs(k%6-2.5)*40+rnd(k+4)*20;const q=1-Math.pow(1-cl(v),3);mini(ex,ey-(1-q)*1100,50,'#9a6cff',k%3?'dorme':'feliz',t+k)}}
 else if(i==2){const w=u<2.9?0:1,k=w?0:.25+.75*es((u-.5)/1.7),nod=w?0:es((u-.7)/1.9);begin(1.08+.06*nod,540,930,w&&u<3.3?50:0,t);bgroom();clock(170,1010,112,17+u*.3,t);you(w?{e:'choque',m:'choque',jit:u<3.6?16:4}:{e:'tenso',open:1,m:'normal',rot:.20*nod,dy:80*nod,ly:.6},t,w?null:k);hold(t,{fast:w?18:2});
  if(!w&&u>1.5)for(let q=0;q<4;q++){const v=((u-1.5)*.6+q/4)%1;g.globalAlpha=1-v;at(800+v*120,620-v*330,.8+v,.1,()=>{L([[-26,-24],[24,-24]],'#fff',12);L([[24,-24],[-26,24]],'#fff',12);L([[-26,24],[26,24]],'#fff',12)});g.globalAlpha=1}
  if(!w){const c=es((u-1.6)/.9);if(c>0){g.fillStyle='#1a1030';const h=c*1000;g.beginPath();g.moveTo(-300,-300);g.lineTo(1400,-300);g.lineTo(1400,-300+h);g.quadraticCurveTo(540,120+h*1.15,-300,-300+h);g.fill();g.beginPath();g.moveTo(-300,2300);g.lineTo(1400,2300);g.lineTo(1400,2300-h);g.quadraticCurveTo(540,1840-h*1.15,-300,2300-h);g.fill()}}else if(u<3.5)lines(t,540,860,560,40,'#fff3b0')}
 else if(i==3){begin(1.06,540,940,0,t);g.translate(540,960);g.rotate(.06*sin(t*2.1));g.translate(-540,-960);bgroom();clock(170,1010,112,24+u*.2,t);const d=60*sin(t*2.6);g.save();g.globalAlpha=.55;g.translate(-d-110,8);you({e:'tenso',open:1,m:'normal',rot:.13*sin(t*2.1),lx:cos(t*2)},t,.42);g.restore();g.save();g.translate(d*.5+40,0);you({e:'tenso',open:1,m:u%2<1?'feliz':'normal',rot:.13*sin(t*2.1),lx:cos(t*2.4),ly:.3*sin(t*2.4)},t,.42);g.restore();
  g.save();g.globalAlpha=.45;g.translate(-d,30);pad(540,1640,1,.2*sin(t*3),t,1);g.restore();pad(540+d*.6,1640,1,-.16*sin(t*2.6),t,1);hand(-1,t+1,{fast:2});hand(1,t,{fast:3});for(let k=0;k<6;k++){const a=t*2.6+k*1.047;at(540+cos(a)*330,430+sin(a)*76,1.15,a,()=>B([[0,-40],[10,-12],[40,-10],[16,8],[24,38],[0,20],[-24,38],[-16,8],[-40,-10],[-10,-12]],'#ffd23c',OUT,8))}}
 else if(i==4){const h=abs(sin(t*8)),br=u>1.3;begin(1.02,540,980,br&&u<1.8?50:8,t);inside('#8a1e3a','#a22c48','#d04a5c',t);lines(t,430,980,470,22,'#e2503c');
  // corda e freio
  const px=870+14*sin(t*20);if(!br){L([[600,1010],[740,1050],[px,1080]],OUT,30);L([[600,1010],[740,1050],[px,1080]],'#e8c98a',16)}else{L([[600,1010],[660,1100],[690,1210]],OUT,30);L([[600,1010],[660,1100],[690,1210]],'#e8c98a',16);L([[px-30,1090],[px-90,1170],[px-70,1260]],OUT,30);L([[px-30,1090],[px-90,1170],[px-70,1260]],'#e8c98a',16)}
  mini(px+20,1080+(br?30:0),96,'#58a8ff',br?'medo':'bravo',t,{lx:-1,rot:br?.3*sin(t*12):.22});
  const r=br?300+34*h:235+10*h;mini(410,1000-(br?70*h:20*h),r,br?'#ff2a3a':'#e8485a','bravo',t,{rot:br?.09*sin(t*17):.04*sin(t*9)});
  for(let k=0;k<6;k++){const v=(t*1.3+k/6)%1,s=k%2?1:-1;g.globalAlpha=1-v;E(410+s*(r*.8+v*150),760-v*330,30+v*46,26+v*40,'#fff',OUT,8);g.globalAlpha=1}
  if(br)for(let k=0;k<7;k++){const a=k*.9+Math.floor(t*9),d=r+90;at(410+cos(a)*d,1000+sin(a)*d*.9,1.2,a,()=>L([[0,-44],[14,-8],[-12,6],[4,46]],'#ffe24a',15))}}
 else if(i==5){begin(1.02,540,960,0,t);inside('#1c2f7a','#24408f','#4a78d0',t);for(let k=0;k<14;k++)star(rnd(k)*1080,480+rnd(k+30)*1100,.35+.4*abs(sin(t*2+k)),k,'#fff6c0');
  Rr(110,1180,860,330,60,'#7a5cff',OUT,14);Rr(90,1040,900,170,70,'#fff4e4',OUT,14);brc(540,980+8*sin(t*1.6),1.2,'dorme',t);inC([[90,1230],[300,1180],[540,1210],[780,1180],[990,1230],[1000,1540],[80,1540]],()=>{for(let k=0;k<7;k++)L([[60+k*160,1180],[90+k*160,1360],[60+k*160,1560]],'#ffd64a',16)},'#4fc0a8',14);
  for(let k=0;k<16;k++){const v=(u-.3-k*.22)/1.5;if(v>1)continue;const ex=540+[-340,-230,-110,20,140,250,350,-290][k%8],ey=(k<8?700:1130)+rnd(k)*60,q=cl(v),r=50*(1-q*q);if(r>3){g.globalAlpha=1-q*.6;mini(ex+sin(q*6+k)*50,ey-q*420,r,'#9a6cff','feliz',t+k);g.globalAlpha=1}if(v>.75&&v<1)burst(ex,ey-420,20,6,'#e0ccff',t)}
  for(let q=0;q<3;q++){const v=(t*.45+q/3)%1;g.globalAlpha=1-v;at(820+v*90,800-v*330,1+v*.9,.1,()=>{L([[-26,-24],[24,-24]],'#fff',12);L([[24,-24],[-26,24]],'#fff',12);L([[-26,24],[26,24]],'#fff',12)});g.globalAlpha=1}}
 else{begin(1.02,540,960,0,t);rays(540,840,'#ffb347','#ff8a3c','#ffdf9a');E(540,840,440,440,'#ffe08a');you({e:u%2.4<1.5?'feliz':'normal',open:u%2.4>=1.5,m:'feliz',lx:0},t);mini(170,1560-46*abs(sin(t*6)),88,'#ff93ad','feliz',t);mini(910,1560-46*abs(sin(t*6+1)),88,'#9a6cff','dorme',t)}
 return c.toDataURL()}
function rays(cx,cy,a,b,l){R(-200,-200,1600,2400,b);for(let i=0;i<20;i++){const q=i*PI/10+.08;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+cos(q)*2600,cy+sin(q)*2600);g.lineTo(cx+cos(q+.157)*2600,cy+sin(q+.157)*2600);g.closePath();g.fillStyle=a;g.fill()}for(let i=0;i<60;i++)E(rnd(i)*1080,rnd(i+90)*1900,5+rnd(i+5)*9,5+rnd(i+5)*9,l)}
function initall(){mkroom()}
</script>'''
open('w8.html','w').write(s[:i]+J)
r=open('rw5.py').read()
r=r.replace("SC={'c':","SC={'e':[0,3.4,8.2,12.8,17.6,22.2,27,99],'c':").replace("T={'c':","T={'e':31.4,'c':").replace('w5.html','w8.html')
a=r.index("GN_=(");b=r.index("def capc(");c=r.index("def over(",b);d=r.index("GL['=']",c)
r=r[:a]+'''RD=(255,80,70);GN_=(120,255,170)
E8={1:('> 12 HORAS ACORDADO','O SONO ACUMULA',['A ADENOSINA ENCHE','O SEU CÉREBRO']),2:('> 17 HORAS','OLHO PESADO',['MICROSSONO: VOCÊ','APAGA POR SEGUNDOS']),3:('> 24 HORAS','REFLEXO DE BÊBADO',['É COMO TER 0,10%','DE ÁLCOOL NO SANGUE']),4:('> VIROU A NOITE','EMOÇÃO SEM FREIO',['A AMÍGDALA REAGE','CERCA DE 60% MAIS']),5:('> ENFIM, CAMA','HORA DA FAXINA',['DORMINDO, O CÉREBRO','LIMPA A ADENOSINA'])}
'''+r[b:c]+'''def over(a,t):
    i=max(k for k in range(7) if t>=SC[k]);u=t-SC[i];p=Image.fromarray(a);d=ImageDraw.Draw(p)
    if i==0:
        boxt(d,'E SE VOCÊ FICAR'[:int(u*26)+1],0,34,2,WH,True)
        if u>.6: out(d,'24 HORAS',62,7,YE)
        if u>1.2: out(d,'SEM DORMIR?',118,5 if tw('SEM DORMIR?')*4<262 else 4,RD if int(u*6)%2 else WH)
    elif i==6:
        out(d,'VAI DORMIR!',36+int(3*math.sin(t*8)),5 if tw('VAI DORMIR!')*4<262 else 4,YE)
        capc(d,u-.9,['QUANTAS HORAS','VOCÊ DORMIU HOJE?'])
    else:
        e=E8[i];label(d,u-.1,e[0],e[1]);capc(d,u-(1.0 if i!=4 else 1.5),e[2])
        if i==2 and u>2.9 and u<3.7: out(d,'ACORDA!',150,6,YE)
        if i==4 and u>1.3 and u<2.1: out(d,'SOLTOU!!',150,6,YE)
    return np.array(p)
GL['%']='11001 11010 00010 00100 01000 01011 10011'
'''+r[d:]
open('rw8.py','w').write(r)
