import sys,os,base64,subprocess,time,numpy as np,cv2
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
W,H=360,640; src=open('../px/px.py').read(); import math
exec(src[src.index("GL={"):src.index("def label(")])
GL['²']='110 001 010 100 111 000 000'
K=sys.argv.pop(1)
PN=f'p4_{K}.npy'
SC={'c':[0,3.9,7.7,12,15.3,19.6,24.2,28,99],'a':[0,3.9,6.2,9.6,13.2,17.6,22.2,26.8,30.0,99],'b':[0,3.9,6.3,9.6,13,17.8,21.8,26.2,30.6,99]}[K];T={'c':32.4,'a':34.4,'b':35.4}[K]
YE=(255,226,70)
def label(d,u,a,b,px=None,py=None):
    if u<0:return
    n=int(u*32); boxt(d,a[:max(1,n)],20,62,2,WH)
    if n>len(a): boxt(d,b[:n-len(a)],20,92,3 if tw(b)*3<310 else 2,OR)
    if px and u>.55:
        k=min(1,(u-.55)/.3);y0=120;y=int(y0+(py-y0)*k); d.rectangle((px-2,y0,px+2,y),fill=(18,10,26));d.line((px,y0,px,y),fill=WH); d.rectangle((px-5,y-5,px+5,y+5),fill=(18,10,26));d.rectangle((px-3,y-3,px+3,y+3),fill=WH if int(u*6)%2 else OR)
def cap(d,u,ls,y=462):
    if u<0:return
    n=int(u*36)
    for i,l in enumerate(ls):
        z=3 if tw(l)*3<330 else 2
        if n>0: w=tw(l)*z;x=int(W/2-w/2);d.rectangle((x-7,y+i*33-9,x+w+6,y+i*33+27),fill=(18,10,26));text(d,l[:n],x,y+i*33,z,WH)
        n-=len(l)
EV={'a':{2:('> NA HORA','ABRIU UM CORTE!',186,265,['O SANGUE ESCAPA','DO VASO']),3:('>> SEGUNDOS','O VASO APERTA',90,404,['PRA PERDER MENOS','SANGUE']),4:('>> MINUTOS','PLAQUETAS EM AÇÃO',180,330,['ELAS GRUDAM E','FAZEM UM TAMPÃO']),5:('>> HORAS','HORA DA FAXINA',180,250,['GLÓBULOS BRANCOS','COMEM OS GERMES']),6:('>> DIAS','PELE NOVA',180,330,['CÉLULAS NOVAS','FECHAM O BURACO']),7:('>> SEMANAS','QUASE SEM MARCA',180,170,['A CASCA CAI','SOZINHA'])},
'b':{2:('> NA HORA','FÊMUR QUEBROU!',186,316,['É O OSSO MAIS','FORTE DO CORPO']),3:('>> MINUTOS','O SANGUE COAGULA',186,300,['VIRA UM CURATIVO','NATURAL']),4:('>> CIRURGIA','ENTRA A HASTE',180,236,['TODO MUNDO DORME:','É A ANESTESIA']),5:('>> SEMANAS','CALO MOLE',250,316,['UMA PONTE MACIA','SEGURA AS PARTES']),6:('>> MESES','CALO VIRA OSSO',250,316,['COSTUMA LEVAR','UNS 5 MESES']),7:('>> 1 ANO OU MAIS','OSSO REFORMADO',228,316,['ELE VOLTA PRO','FORMATO CERTO'])}}
GL['Ú']=GL['U']
AC['Ú']=('U','00010 00100')
GN_=(110,255,150);RD=(255,80,70);HT=[1.6,1.5,1.7,1.9,9,2.6,9,9]
NM=['OVO','MELANCIA','COCO','TIJOLO','','DIAMANTE']
C0=[['QUEM QUEBRA','PRIMEIRO?'],['E AGORA?'],['ESSE É DURO...'],['NÃO FAZ ISSO...'],0,['ÚLTIMA RODADA...']]
C1=[['FOI FÁCIL!'],['SUCO PRA TODO','MUNDO!'],['O COCO NEM','SENTIU'],['ISSO FOI UM','OSSO?!'],0,['NEM UM ARRANHÃO','NELE']]
BG=['CRAC!','SPLASH!','AI!!!','CROC!!',0,'CRAAAC!']
def capc(d,u,ls):
    y0=428 if len(ls)==1 else 419
    if u<0:return
    n=int(u*36)
    for i,l in enumerate(ls):
        if n>0: w=tw(l)*2;x=int(W/2-w/2);y=y0+i*25;d.rectangle((x-6,y-8,x+w+5,y+17),fill=(16,8,24));_t(d,l[:n],x,y,2,WH if i==0 else OR)
        n-=len(l)
def over(a,t):
    i=max(k for k in range(8) if t>=SC[k]);u=t-SC[i];p=Image.fromarray(a);d=ImageDraw.Draw(p)
    if i==4: label(d,u-.75,'> RAIO-X','FRATURA DO BOXEADOR');cap(d,u-1.5,['QUEBROU O OSSO QUE','LIGA O MINDINHO'],560)
    elif i==6:
        label(d,u-.2,'> RAIO-X','OSSO? QUE OSSO?')
        cap(d,u-1.2,['DIAMANTE 1 X 0','SUA MÃO INTEIRA'],560)
    elif i==7:
        if u<1.9: boxt(d,'PLACAR FINAL',0,34,3,WH,True); u>.5 and boxt(d,'OBJETOS 3 X 2 VOCÊ',0,70,2,OR,True)
        else: boxt(d,'PRÓXIMA RODADA:',0,34,3,WH,True) if tw('PRÓXIMA RODADA:')*2<258 else 0; boxt(d,'VOCÊ VS...?',0,70,3,OR,True)
        capc(d,u-2.3,['COMENTA O OBJETO!']) if u>1.9 else capc(d,u-.8,['NÃO TENTE EM CASA'])
    else:
        h=HT[i];v=u-h
        if v<0 or v>1.05:
            boxt(d,'VOCÊ VS',0,34,3,WH,True)
            z=4 if u>.12 else 6
            out(d,NM[i],72,z,YE if v<0 else (GN_ if i<2 else RD))
        elif v>.02: out(d,BG[i],36+int(R3(int(t*20))*5),7 if len(BG[i])<7 else 6,YE if i<2 else RD)
        if v<0: capc(d,u-.35,C0[i])
        elif v>.35: capc(d,v-.35,C1[i])
    return np.array(p)
GL['=']='00000 00000 11111 00000 11111 00000 00000'
def R3(i): v=math.sin(i*127.1+11.7)*43758.5; return v-math.floor(v)

W,H=270,480
_t=text
ZM={2:2,3:2,4:3,5:4,6:4,7:5,8:5}
def boxt(d,s,x,y,z,col,center=False):
    z=ZM[z];w=tw(s)*z;x=int(x*.75);y=int(y*.75)
    if center:x=int(W/2-w/2)
    d.rectangle((x-5,y-7,x+w+4,y+7*z+4),fill=(16,8,24));_t(d,s,x,y,z,col);return x,w
def out(d,s,y,z,col):
    z=ZM[z];x=int(W/2-tw(s)*z/2);y=int(y*.75)
    for a in(-2,0,2):
        for b in(-2,0,2,4):_t(d,s,x+a,y+b,z,(16,8,24))
    _t(d,s,x,y,z,col)
def label(d,u,a,b,px=None,py=None):
    if u<0:return
    n=int(u*32);boxt(d,a[:max(1,n)],16,58,2,WH)
    if n>len(a):boxt(d,b[:n-len(a)],16,90,2,OR)
    if px and u>.55:
        px=int(px*.75);py=int(py*.75);k=min(1,(u-.55)/.3);y0=86;y=int(y0+(py-y0)*k);d.rectangle((px-1,y0,px+1,y),fill=(16,8,24));d.line((px,y0,px,y),fill=WH);d.rectangle((px-3,y-3,px+3,y+3),fill=(16,8,24));d.rectangle((px-2,y-2,px+2,y+2),fill=WH if int(u*6)%2 else OR)
def cap(d,u,ls,y=462):
    if u<0:return
    n=int(u*36);y=int(y*.75)
    for i,l in enumerate(ls):
        if n>0:
            w=tw(l)*2;x=int(W/2-w/2);d.rectangle((x-6,y+i*24-7,x+w+5,y+i*24+17),fill=(16,8,24));_t(d,l[:n],x,y+i*24,2,WH)
        n-=len(l)
def run():
    a=sys.argv[1:]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('w5.html')+'?k='+K);g.evaluate('initall()')
        F=lambda t:cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate('t=>draw(t)',t)[22:]),np.uint8),1)[...,::-1]
        import sh4
        if a[0]=='pal':
            np.save(PN,sh4.mklut([sh4.shade(F(t))[0] for t in np.linspace(.6,T-1.2,14)]));return
        lut=np.load(PN); P=lambda im:sh4.dith(*sh4.shade(im),lut)
        if a[0]=='sheet':
            fs=[over(P(F(float(t))),float(t)) for t in a[2:]];n=8;fs+=[fs[0]*0]*(-len(fs)%n);cv2.imwrite(a[1],np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)])[...,::-1]);return
        if 1:
            i0,i1,o=int(a[0]),int(a[1]),a[2];e=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 270x480 -r 30 -i - -vf scale=1080:1920:flags=neighbor,format=yuv420p -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p t_{o}',shell=True,stdin=subprocess.PIPE);t0=time.time()
            for i in range(i0,i1): e.stdin.write(over(P(F(i/30)),i/30).tobytes())
            e.stdin.close();assert e.wait()==0;os.rename('t_'+o,o);print(o,time.time()-t0)
run()
