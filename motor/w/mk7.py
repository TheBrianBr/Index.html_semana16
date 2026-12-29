s=open('w5.html').read()
s=s.replace("for(const z of[0,1]){g.save();if(z){g.translate(c+o.k*26","for(const z of o.k<.02?[]:[0,1]){g.save();if(z){g.translate(c+o.k*26")
def rp(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
i=s.index('const RC=');j=s.index("function lab(")
s=s[:i]+r'''const RC=[['#38b6f0','#1c86d0','#a8ecff'],['#46c06a','#1f9150','#b0f0a0'],['#ff7a3c','#d84a2a','#ffc08a'],['#8a5cff','#5f36d0','#c4a8ff'],0,0,0,['#ffb347','#ff8a3c','#ffd27a']];
const SM=2.8,SS=[0,3.6,9.5,15.6,22.9,99],HT=[1.5,1.5,1.7,1.9];
'''+s[j:]
rp("br=r<2","br=r==0")
rp("for(let i=0;i<5;i++){const x=300+i*120,ok=i<2;","for(let i=0;i<4;i++){const x=360+i*120,ok=i<1;")
rp("pips((r==5?4:r)+(v>.15?1:0))","pips(r+(v>.15?1:0))")
rp("r==5","r==2");rp("r>2?'medo'","r>1?'medo'");rp("(r>2&&v<0)","(r>1&&v<0)")
a=s.index("if(r==0){if(i%4==1)B(");b=s.index("}else{if(i%4==1)E(0,0,11,17")
s=s[:a]+"if(r==0){B([[-46,-26],[4,-52],[44,-8],[18,40],[-26,24]].map(([p,q])=>[p,q*(i%3?1:.6)]),i%3==0?'#e8fbff':i%3==1?'#8fdcfa':'#4fb4f0',OUT,10);L([[-24,-16],[2,-32]],'#fff',9)"+s[b:]
a=s.index(" if(r==0){const k=1-Math.exp(-v*4)");b=s.index("function fight(")
s=s[:a]+"}\n"+s[b:]
a=s.index("const OB=[");b=s.index("function star(")
s=s[:a]+r'''const OB=[
()=>{inC([[-120,-134],[0,-140],[120,-134],[138,-110],[142,0],[138,110],[120,134],[0,140],[-120,134],[-138,110],[-142,0],[-138,-110]],()=>{B([[60,-150],[160,-150],[160,160],[-150,160],[-150,90],[50,80]],'#4fb4f0',null);R(-140,-140,190,40,'#e8fbff');L([[-100,40],[-20,-60]],'#fff',16);L([[-70,70],[-30,20]],'#fff',10);for(let i=0;i<12;i++)E(-100+rnd(i)*210,-80+rnd(i+20)*180,8,8,'#d8f6ff')},'#8fdcfa',13)},
()=>{B([[-150,60],[-164,96],[0,126],[164,96],[150,60]],'#f0d890',OUT,12);inC([[-160,70],[-146,-40],[-80,-126],[0,-148],[80,-126],[146,-40],[160,70],[0,98]],()=>{for(const[x,y,q]of[[0,-60,58],[-96,-30,50],[96,-30,50],[-52,44,50],[52,44,50],[0,-150,46],[-150,50,46],[150,50,46]]){const p=[];for(let i=0;i<6;i++)p.push([x+cos(i*PI/3)*q,y+sin(i*PI/3)*q*.86]);g.beginPath();p.forEach(z=>g.lineTo(...z));g.closePath();g.fillStyle='#5fb84a';g.fill();g.strokeStyle='#1c5a2a';g.lineWidth=11;g.stroke();L([[x-q*.5,y-q*.3],[x-q*.2,y-q*.55]],'#b8f08a',8)}},'#2f8a3c',13)},
()=>{inC([[-60,-20],[60,-20],[46,40],[100,96],[104,140],[-104,140],[-100,96],[-46,40]],()=>{R(10,-30,120,180,'#2f3348')},'#565c78',13);inC([[-170,-96],[-150,-120],[130,-124],[150,-110],[152,-40],[120,-10],[-70,-6],[-130,-50]],()=>{R(-180,-128,360,26,'#c3cbe2');R(-180,-40,360,50,'#2f3348');L([[-120,-86],[90,-88]],'#a4abc2',9)},'#6b7290',13)},
t=>{Rr(-120,-160,240,320,8,'#fffaf0',OUT,13);R(-100,-140,200,34,'#ff5a5a');for(let i=0;i<5;i++)R(-100,-86+i*28,[180,140,190,120,160][i],11,'#9a92b0');Rr(-6,62,108,30,4,'#ffd64a',OUT,6);let x=-100;for(let i=0;i<22;i++){const w=4+Math.floor(rnd(i+3)*3)*4;R(x,106,w,40,OUT);x+=w+5;if(x>96)break}},
];
'''+s[b:]
a=s.index("function end(");
s=s[:a]+r'''
const eo=v=>1-Math.pow(1-cl(v),3);
function crk(p,k,w=9){const n=p.length-1,m=k*n;const q=[p[0]];for(let i=1;i<=n;i++){if(m>=i)q.push(p[i]);else{const f=m-i+1;if(f>0)q.push([p[i-1][0]+(p[i][0]-p[i-1][0])*f,p[i-1][1]+(p[i][1]-p[i-1][1])*f]);break}}if(q.length>1){g.lineJoin='miter';g.beginPath();q.forEach(z=>g.lineTo(...z));g.strokeStyle='#ff3040';g.lineWidth=w;g.stroke()}}
function dark(cx,cy,v){R(-600,-600,2400,3200,'#14286e');for(let i=0;i<28;i++){const a=i/28*2*PI+v*.05,r=430+rnd(i)*160;g.beginPath();g.moveTo(cx+cos(a)*r,cy+sin(a)*r);g.lineTo(cx+cos(a-.03)*1900,cy+sin(a-.03)*1900);g.lineTo(cx+cos(a+.03)*1900,cy+sin(a+.03)*1900);g.closePath();g.fillStyle=i%2?'#2c50b4':'#20409a';g.fill()}}
function rg(x,y,r,a){const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,`rgba(255,40,60,${a})`);q.addColorStop(1,'rgba(255,40,60,0)');E(x,y,r,r,q)}
function shards(x,y,v,n,sp,seed){if(v<=0)return;for(let i=0;i<n;i++){const a=rnd(i+seed)*6.28,d=22+eo(v/1.6)*(60+rnd(i+seed+4)*sp)+v*14;at(x+cos(a)*d,y+sin(a)*d*.9,.38+.42*rnd(i+seed+8),a+v*(i%2?1.1:-1.1),()=>B([[-26,-14],[8,-30],[30,4],[-4,28]],i%4?'#f4fbff':'#ff6a6a',OUT,11))}}
// golpe em camera lenta: punho em raio-x encostado no objeto
function slow(r,v,t){const arm=r==2,x=488,y=1270,tb=1.05,k=v<tb?0:.35*eo((v-tb)/.10)+.65*eo((v-tb)/1.5),zi=es(v/.45),out=es((v-2.55)/.25);
 const cx=540+((arm?x+400:x+45)-540)*zi,cy=980+(y-980)*zi,z=1.05+((arm?1.95:2.45)+.13*v-1.05)*zi-.5*out;const sh=v>tb&&v<tb+.3?34*(1-(v-tb)/.3):v>.5&&v<tb?5*(v-.5):0;
 begin(z,cx,cy,sh,t);g.translate(cx,cy);g.rotate((arm?-.05:.06)*zi);g.translate(-cx,-cy);dark(arm&&v>.5?x+430:x-100,y,v);
 Rr(-420,1220,490,104,16,'#3a4270',OUT,13);Rr(40,1176,52,192,14,'#2c335c',OUT,12);at(240,y,1,0,()=>OB[r](t));
 const bd=arm?46*k:0;const S=[[x+1100,y+40],[x+700,y+22-bd*.3],[x+430,y+14-bd],[x+150,y]];
 for(const[c,w,e]of[[OUT,216,16],['#3f8fe8',192,4],['#173a86',164,-9]]){L(S,c,w);B([[x-70-e,y-112-e],[x+40,y-122-e],[x+150+e,y-84-e],[x+154+e,y+82+e],[x+40,y+118+e],[x-70-e,y+108+e],[x-112-e,y+40],[x-112-e,y-44]],c,c,2)}
 const bend=arm?-46*k:0;
 bn([x+232,y-34],[x+840,y-26],36,arm?{k:Math.max(k,.0001),c:.38,d:-54,r:.16}:{});bn([x+236,y+42],[x+840,y+50],30,arm?{k:v<tb+.35?.0001:eo((v-tb-.35)/1.2),c:.33,d:46,r:-.14}:{});
 [[176,-58,26],[182,-6,28],[180,44,27],[212,-32,24],[214,20,24]].forEach(([a,b,q])=>{E(x+a,y+b,q,q*.95,'#dff3ff',OUT,9);E(x+a+5,y+b+7,q*.5,q*.35,'#8fc4ee')});
 for(let i=0;i<4;i++){const Y=y-80+i*53,b=!arm&&(i==1||i==2&&v>tb+.35||i==0&&v>tb+.6),q=!b?0:i==1?k:eo((v-tb-(i==2?.35:.6))/1.3),hit=!arm&&i==1&&v<tb;bn([x+146,Y+(i-1.5)*-6],[x-14,Y],25,b?{k:Math.max(q,.0001),c:.52,d:[-24,-34,30][i],r:[-.3,-.5,.42][i]}:{});const o=b?q:0;bn([x-22-18*o,Y+[-10,-20,18,0][i]*o],[x-98-10*o,Y+[-16,-12,14,0][i]*o],22);
  if(hit)crk([[x+72,Y-20],[x+58,Y-9],[x+70,Y-1],[x+52,Y+8],[x+64,Y+20]],cl((v-.45)/.55))}
 if(arm&&v<tb)crk([[x+470,y-58],[x+452,y-44],[x+474,y-34],[x+448,y-22],[x+462,y-6]],cl((v-.45)/.55),12);
 const P=arm?[[x+462,y-34],[x+437,y+46]]:[[x+62,y-27],[x+62,y+26],[x+62,y-80]];P.forEach(([a,b],i)=>{const v0=v-tb-(arm?[0,.35]:[0,.35,.6])[i];if(v0>0){rg(a,b,(arm?190:120)*eo(v0/.3),.55-.15*eo(v0));shards(a,b,v0,arm?12:8,arm?150:90,i*40+7)}else if(i==0&&v>.45)rg(a,b,100,.35*(v-.45))});
 if(v<tb){const q=v/tb;g.globalAlpha=1-q;E(x-118,y,60+q*230,60+q*230,null,'#fff39a',16);E(x-118,y,30+q*140,30+q*140,null,'#fff',10);g.globalAlpha=1;for(let i=0;i<8;i++){const a=rnd(i)*6.28,d=60+q*170*(.5+rnd(i+3));star(x-118+cos(a)*d,y+sin(a)*d,.45*(1-q*.6),a+v)}}
 if(arm)for(let i=0;i<3;i++)mini(x+[110,330,640][i],y+[190,215,190][i]+6*sin(t*16+i),36,'#d42a44','medo',t+i,{ly:-1});else for(let i=0;i<2;i++)mini(x+[-20,120][i],y+[190,-180][i]+5*sin(t*16+i),28,'#d42a44','medo',t+i);
 const f=Math.max(v<.10?1-v/.10:0,Math.max(0,.75-Math.abs(v-tb)/.06),cl((v-2.68)/.12));if(f>0)glow('#ffffff',cl(f))}
function rib(s,i){const y=930+i*92,w=[190,238,262,270,250][i];return[[540+s*26,y],[540+s*w*.7,y-30],[540+s*w,y+50],[540+s*w*.72,y+118],[540+s*70,y+112]]}
function heart(v,t){const tb=1.25,k=v<tb?0:.3*eo((v-tb)/.1)+.7*eo((v-tb)/1.4),zi=es(v/.45),hx=575,hy=1190;const z=.95+(.62+.12*v)*zi;begin(z,540+(hx-540)*zi,1000+(hy-1000)*zi,v>tb&&v<tb+.3?34*(1-(v-tb)/.3):0,t);dark(hx,hy,v);
 for(const[c,w]of[[OUT,0],['#3f8fe8',14],['#173a86',30]]){B([[540,660+w],[660,720+w],[840,800+w],[930-w,960],[900-w,1300],[860-w,1900],[220+w,1900],[180+w,1300],[150+w,960],[240,800+w],[420,720+w]],c,c,3)}
 for(let i=0;i<10;i++)Rr(508,790+i*84,64,58,14,'#dff3ff',OUT,9);for(let i=0;i<5;i++)for(const s of[-1,1]){L(rib(s,i),OUT,44);L(rib(s,i),'#dff3ff',28);L(rib(s,i).map(([a,b])=>[a,b+7]),'#8fc4ee',8)}
 for(const s of[-1,1]){L([[540+s*30,800],[540+s*180,770],[540+s*320,820]],OUT,46);L([[540+s*30,800],[540+s*180,770],[540+s*320,820]],'#dff3ff',30)}
 rg(hx,hy,330,.35+.25*k);const bt=v<tb?1+.10*Math.pow(abs(sin(v*5.2)),6):1.06;
 const sh=()=>{const H=[[0,-62],[40,-112],[104,-108],[138,-50],[120,26],[62,92],[0,142],[-62,92],[-120,26],[-138,-50],[-104,-108],[-40,-112]];inC(H,()=>{B([[60,-120],[160,-120],[160,150],[-40,150],[80,40]],'#a8182c',null);L([[-104,-40],[-90,-76],[-56,-88]],'#ff9aa0',18)},'#ea3048',13);for(const q of[-1,1]){E(q*42,-20,26,27,'#fff',OUT,8);E(q*42+(v<tb?0:0),-12+4*sin(t*30),9,10,OUT);L([[q*24,-58],[q*66,-50]],OUT,11)}E(0,42,20,24,'#5a0c1c',OUT,8);for(const q of[-1,1])if(v>.6)drop(q*62,20+((v*50+q*20)%50),.5)};
 const Z=[[8,-170],[14,-96],[-16,-52],[18,-14],[-14,26],[14,64],[-8,104],[6,180]];
 if(k<=0){at(hx,hy,bt,0,()=>{sh();crk(Z.slice(1,7),cl((v-.5)/.7),13)})}else for(const s of[-1,1])at(hx+s*(18+62*k),hy+40*k*k,bt,s*.34*k,()=>{g.save();g.beginPath();Z.forEach(p=>g.lineTo(...p));g.lineTo(s*260,180);g.lineTo(s*260,-170);g.closePath();g.clip();sh();g.restore();g.beginPath();Z.slice(1,7).forEach(p=>g.lineTo(...p));g.strokeStyle=OUT;g.lineWidth=14;g.stroke()});
 shards(hx,hy,v-tb,12,240,90);if(v>tb)for(let i=0;i<7;i++){const q=(v-tb),a=-PI/2+(i-3)*.42,d=eo(q/1.7)*(230+rnd(i)*90);at(hx+cos(a)*d,hy+sin(a)*d+60*q*q,.8,q*2+i,()=>{E(0,0,34*abs(cos(q*2+i))+6,34,'#ffd23c',OUT,9);E(0,0,14*abs(cos(q*2+i))+2,18,'#d8902a')})}
 const f=Math.max(v<.1?1-v/.1:0,Math.max(0,.75-Math.abs(v-tb)/.06),cl((v-2.68)/.12));if(f>0)glow('#ffffff',cl(f))}
function bol(u,t){const h=HT[3],aft=u>h+SM,v=u-h-SM;if(u>=h&&!aft)return heart(u-h,t);begin(aft?1.03:1+.10*es((u-.7)/1.1),540,980,0,t);lab(3,t);Rr(-120,1220,250,104,16,'#8c93b8',OUT,13);R(-120,1236,236,20,'#d6deee');
 const see=u>1.1;g.save();g.translate(690,1130+(aft?26*es(v/.4):0));g.scale(.88,.88);g.translate(-540,-1100);me({e:see?'choque':'feliz',m:see?'choque':'feliz',lx:-.95,ly:.35,jit:aft?6:0,rot:aft?.05*sin(t*5):-.03},t);if(aft)for(const s of[-1,1])for(let k=0;k<4;k++){const w=(t*1.5+k/4)%1;drop(540+s*(110+w*170),880+w*w*300-80*w,.95*(1-w*.4),-s*.5)}else if(see)sweat(t,5);g.restore();
 at(240,1270,1+(aft?0:.04*sin(t*4)),-.05+.03*sin(t*3),()=>OB[3](t));if(!aft)for(let k=0;k<3;k++){const w=(t*.9+k/3)%1;star(110+k*130,1090+(k%2)*320,.9*sin(w*PI),t,'#fff')}
 fist(700,1290+10*sin(t*(aft?22:4)),{bdg:1,rot:.04*sin(t*3)},t);g.setTransform(1/4,0,0,1/4,0,0);bench(3,t);mini(96,1530,64,'#d42a44',see?'medo':'feliz',t,{lx:.8,ly:-.6});mini(990,1530,64,'#e8425a',see?'medo':'feliz',t+.7,{lx:-1,ly:-.6});pips(aft?4:3)}
function end2(u,t){begin(1,540,960,0,t);lab(7,t);g.save();g.translate(600,1130);g.scale(.98,.98);g.translate(-540,-1100);me({e:u%2.2>1.2?'feliz':'tenso',m:'feliz',lx:0,ly:0},t);g.restore();
 for(const[a,b,w]of[[[150,1130],[930,1130],0]]){}fist(330,1300+10*sin(t*3),{bdg:1,rot:.05*sin(t*3)},t);
 for(let i=0;i<5;i++)L([[560+i*88,1220+i*10],[590+i*88,1300+i*12],[566+i*88,1400+i*12]],'#fbf7f0',52);
 bench(7,t);mini(96,1530-30*abs(sin(t*6)),64,'#d42a44','feliz',t);mini(990,1530-30*abs(sin(t*6+1)),64,'#e8425a','feliz',t+.7);pips(4)}
function draw(t){let i=0;while(t>=SS[i+1])i++;const u=t-SS[i];if(i==4)end2(u,t);else if(i==3)bol(u,t);else if(i==0)fight(0,u,t);else{const v=u-HT[i];if(v<0)fight(i,u,t);else if(v<SM)slow(i,v,t);else fight(i,u-SM,t)}return c.toDataURL()}
function initall(){}
</script>'''
open('w7.html','w').write(s)
r=open('rw5.py').read()
r=r.replace("SC={'c':[0,3.9,7.7,12,15.3,19.6,24.2,28,99]","SC={'d':[0,3.6,9.5,15.6,22.9,99]").replace("T={'c':32.4","T={'d':27.6").replace('w5.html','w7.html')
a=r.index("GN_=(");b=r.index("def capc(");c=r.index("def over(",b);d=r.index("GL['=']",c)
r=r[:a]+'''GN_=(110,255,150);RD=(255,80,70);HT=[1.5,1.5,1.7,1.9];SM=2.8
NM=['GELO','CASCO','BIGORNA','BOLETO']
C0=[['PARTE 2:','AGORA PIOROU'],['DE TARTARUGA...'],['BIGORNA?!','SÉRIO?'],['ESSE É SÓ PAPEL!']]
C1=[['GELADINHO!'],['O CASCO NEM','SENTIU'],['CHAMA O','ORTOPEDISTA!'],['NEM PRECISOU','SOCAR']]
BN=[0,'OSSO DA MÃO','RÁDIO E ULNA','CORAÇÃO'];BG=['CRAC!','FRATURA!','DUPLA!!','FALIU!!!'];TB=[0,1.05,1.05,1.25]
'''+r[b:c]+'''def slowt(d,i,v):
    d.rectangle((0,0,W,30),fill=(8,4,14));d.rectangle((0,H-30,W,H),fill=(8,4,14))
    if v<TB[i]:
        if v>.3: boxt(d,BN[i][:int((v-.3)*30)+1],0,64,3,WH,True)
    elif v<2.6:
        k=v-TB[i];out(d,BG[i],60+int(R3(int(k*24))*(7 if k<.4 else 2)),8 if k<.12 else 7 if len(BG[i])<9 else 6,RD if int(k*10)%2 or k>.6 else WH)
        if k>.5: capc(d,k-.5,[['UM SOCO,','TRÊS OSSOS'],['OS DOIS OSSOS','DO ANTEBRAÇO'],['VENCEU ONTEM','R$ 999,99']][i-1])
def over(a,t):
    i=max(k for k in range(5) if t>=SC[k]);u=t-SC[i];p=Image.fromarray(a);d=ImageDraw.Draw(p)
    if i==4:
        if u<1.9: boxt(d,'PLACAR FINAL',0,34,3,WH,True); u>.5 and boxt(d,'OBJETOS 3 X 1 VOCÊ',0,70,2,OR,True)
        else: boxt(d,'PARTE 3:',0,34,3,WH,True); boxt(d,'VOCÊ VS...?',0,70,3,OR,True)
        capc(d,u-2.3,['COMENTA O OBJETO!']) if u>1.9 else capc(d,u-.6,['NÃO TENTE EM CASA'])
        return np.array(p)
    h=HT[i];v=u-h
    if i and 0<=v<SM: slowt(d,i,v);return np.array(p)
    if i and v>=SM: v-=SM
    if v<0 or v>1.0 or i:
        boxt(d,'VOCÊ VS',0,34,3,WH,True);out(d,NM[i],72,4,YE if v<0 else GN_ if i==0 else RD)
    else: out(d,BG[0],36+int(R3(int(t*20))*5),7,YE)
    if v<0: capc(d,u-.3,C0[i] if not(i==3 and u>1.1) else ['PERA AÍ...'])
    elif v>.25: capc(d,v-.25,C1[i])
    return np.array(p)
GL['$']='00100 01111 10100 01110 00101 11110 00100'
'''+r[d:]
open('rw7.py','w').write(r)
