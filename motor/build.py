import sys,json,numpy as np
from voice import *
from scipy.signal import butter,sosfilt
V_={
'v1':[('hook',["O Roblox quase teve outro nome!"]),
('nome',["No começo, ele se chamava DynaBlocks.","Depois virou Roblox: robôs mais blocos."]),
('fisica',["A ideia nasceu de um simulador de física usado em escolas."]),
('ano',["Abriu pra todo mundo em 2006.|dois_mil_e_seis.","Já tem 20|vinte anos!"]),
('tix',["E existia uma moeda grátis: os Tix!","Você ganhava só por entrar todo dia.","Em 2016,|dois_mil_e_dezesseis, ela foi removida."]),
('fim',["Você jogava nessa época? Comenta aí!"])],
'v2':[('hook',["Quatro fatos que parecem mentira, mas são verdade!"]),
('venus',["Em Vênus, o dia dura mais que o ano!","Um giro leva 243|duzentos_e_quarenta_e_três dias.","A volta no Sol, só 225.|duzentos_e_vinte_e_cinco."]),
('vombate',["O vombate faz cocô em forma de cubo!","Igual a um bloco."]),
('polvo',["O polvo tem três corações.","E um deles para quando ele nada!"]),
('tubarao',["E os tubarões existem há mais tempo que as árvores!"]),
('fim',["Qual te surpreendeu mais? Comenta aí!"])],
'v3':[('hook',["Verdade ou mentira? Duvido você acertar as três!"]),
('q1',["Um.|um. O Roblox é mais velho que o Minecraft.","*","Verdade! 2006|dois_mil_e_seis contra 2009.|dois_mil_e_nove."]),
('q2',["Dois. Da Lua, dá pra ver a Muralha da China.","*","Mentira! A olho nu, não dá."]),
('q3',["Três. Um jogo do Roblox já juntou 25|vinte_e_cinco milhões de pessoas ao mesmo tempo.","*","Verdade! É mais que o dobro de Portugal!"]),
('fim',["Quantas você acertou? Comenta aí!"])]}
rng=np.random.default_rng(1)
def env(n,a=.005,d=.2): t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def tone(f,d,dec,kind='sq'):
    n=int(d*SR);t=np.arange(n)/SR
    w=np.sin(2*np.pi*f*t)
    if kind=='sq': w=(np.tanh(3*w)+.3*np.sin(4*np.pi*f*t))*.7
    return w*env(n,.004,dec)
def whoosh():
    n=int(.35*SR);x=rng.standard_normal(n);t=np.linspace(0,1,n)
    return sosfilt(butter(2,[500,4000],'band',fs=SR,output='sos'),x)*np.sin(np.pi*t)**2*.5
def pop(): n=int(.12*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(300*t+2500*t*t))*env(n,.002,.05)
def ok(): return sum(np.pad(tone(f,.6,.2,'sin'),(int(i*.09*SR),int((3-i)*.09*SR))) for i,f in enumerate([523,659,784,1047]))*.45
def bad(): return np.concatenate([tone(196,.18,.2),tone(147,.4,.25)])*.5
def tick(): return tone(1200,.08,.025,'sin')*.6
f=lambda m:440*2**((m-69)/12)
def music(T,k):
    out=np.zeros(int((T+2)*SR)); b=60/[122,112,128][k]; tr=[0,-3,2][k]
    ch=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]; ar=[0,1,2,1,2,0,1,2]
    lp=butter(2,2600,'low',fs=SR,output='sos'); bl={}
    i=0
    while i*b/2<T+.5:
        t0=int(i*b/2*SR); c=ch[(i//8)%4]
        def add(x,g,o=0):
            s=t0+o; e=min(len(out),s+len(x)); out[s:e]+=x[:e-s]*g
        add(tone(f(c[ar[(i*(1+k%2))%8]]+12+tr),.3,.11),.16)
        if i%2==0: add(tone(f(c[0]-12+tr),.4,.18,'sin'),.5)
        if i%8 in(3,6): add(tone(f(c[2]+24+tr),.4,.15,'sin'),.12)
        if i%2==0:
            n=int(.2*SR);t=np.arange(n)/SR; add(np.sin(2*np.pi*(48*t+6*(1-np.exp(-t*30))))*env(n,.002,.08),.7)
        n=int(.05*SR); h=rng.standard_normal(n)*env(n,.001,.012); add(np.diff(h,prepend=0),.09 if i%2 else .04)
        if i%4==2: n=int(.14*SR); add(rng.standard_normal(n)*env(n,.001,.04),.16)
        i+=1
    return sosfilt(lp,out)
def put(a,x,t,g=1):
    s=int(t*SR); e=min(len(a),s+len(x)); a[s:e]+=x[:e-s]*g
for k,(v,sc) in enumerate(V_.items()):
    t=.15; S=[]; vox=np.zeros(60*SR); fx=np.zeros(60*SR)
    for name,ss in sc:
        s0=t-.15 if S else 0; if_=len(S)
        o=dict(id=name,start=s0,marks=[],words=[],q=None)
        put(fx,whoosh(),max(0,s0-.1),.5)
        for s in ss:
            if s=='*':
                o['q']=t-s0
                for j in range(3): put(fx,tick(),t+j*.6,.8)
                t+=1.85; put(fx,bad() if name=='q2' else ok(),t-.05,.6); continue
            x,w=say(s,0); d=len(x)/SR; o['marks'].append(t-s0); put(vox,x,t); put(fx,pop(),t,.3)
            tot=sum(sum(q[1:]) for q in w); c=0
            for q in w:
                a=c; c+=q[1]; o['words'].append([q[0],t+d*a/tot,t+d*c/tot]); c+=sum(q[2:])
            o['words'][-1][2]=t+d+.12; o['words'][-1].append(1)
            t+=d+.17
        o['end']=t+.12; t+=.27; S.append(o)
    for a,b in zip(S,S[1:]): a['end']=b['start']
    T=t+.45; S[-1]['end']=T
    n=int(T*SR); vox=vox[:n]; fx=fx[:n]; m=music(T,k)[:n]
    en=np.convolve(np.abs(vox[::100]),np.ones(80)/80,'same').repeat(100); en=np.pad(en,(0,n))[:n]
    duck=1-.6*np.clip(en*12,0,1); fade=np.clip((T-np.arange(n)/SR)/.6,0,1); m=m/np.abs(m).max()
    for nm,mx in(('voz',vox*.85+m*duck*.32*fade+fx*.5),('semvoz',m*.6*fade+fx*.6)):
        mx=np.tanh(mx*1.1)*.9; wavfile.write(f'{v}_{nm}.wav',SR,(mx*32767).astype(np.int16))
    json.dump(dict(id=v,T=T,scenes=S),open(v+'.json','w'),ensure_ascii=False); print(v,round(T,2),[(s['id'],round(s['start'],1)) for s in S])
