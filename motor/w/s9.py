QQ=open('s5.py').read();exec(QQ[:QQ.index('S=[0,')].replace('T=32.4','T=31.6'));exec(QQ[QQ.index('def ns('):QQ.index('A=[60')])
S=[0,3.5,7.6,12.2,17,22,27,T];A=[57,60,64,69,67,64,60,64,55,59,62,67,65,62,59,62];H=[72,76,79,84,79,76,74,76,69,72,77,81,77,72,74,79]
def low(t0,d,c,g,tau=.4): k=int(d*SR);put(x,np.tanh(lp(rng.standard_normal(k),c)*6)*env(k,.002,d*tau),t0,g)
def bl(t0,n_=6,g=.22): [sw(t0+.05*i+rng.uniform(0,.03),.07,380+60*i+rng.uniform(0,200),800+90*i,g) for i in range(n_)]
def hit(t0,g=1.3): put(x,boom(52,.9,1),t0,g);ns(t0,.16,250,6000,1.5);low(t0,.4,600,.8);bl(t0+.08,9,.2)
def tick(t0): put(x,pop(),t0,.28)
import re
for t0 in[float(v) for v in re.findall(r"\((\d*\.\d+),\d+\.?\d*,'",open('rw9.py').read().split('KW=[')[1].split('def hud')[0])]: tick(t0)
# 0
tune(0,2.3,A,.125,.24,[45,45,43,41]);[put(x,boom(50,.2,.4),i*.25,.7) for i in range(9)];sw(1.6,.7,180,560,.18);hit(2.5);talk(2.6,3.2,560,.26,1)
# 1
a=S[1];ns(a,.4,400,7000,.8);put(x,boom(46,.9,1),a,1.0);tune(a+.1,S[2]-.1,A,.125,.24,[45,45,43,41]);[put(x,tone(900+i*70,.05,.015,'sin'),a+.6+i*.12,.25) for i in range(10)];hit(a+2.6,.7);hit(a+2.9,.7)
# 2 mola
a=S[2];tune(a,a+.8,A,.125,.18,[45,45]);k=int(1.7*SR);w=np.arange(k)/SR;put(x,np.sin(2*np.pi*(110*w+90*w*w)+1.6*np.sin(2*np.pi*13*w))*(w/1.7)**.7,a+.8,.32);[ns(a+.8+i*.14,.04,1500,5000,.3+.03*i) for i in range(12)]
ns(a+2.5,.06,1500,8000,1.4);put(x,tone(1200,.12,.03,'sin'),a+2.5,.5);[put(x,boom(48,.2,.4),a+2.6+i*.17,.8) for i in range(3)];hit(a+3.1,1.2);sw(a+3.08,.35,1300,260,.35);k=int(.7*SR);w=np.arange(k)/SR;put(x,np.sin(2*np.pi*(190*w+6*np.sin(2*np.pi*22*w)))*env(k,.002,.2),a+3.15,.4);tune(a+3.6,S[3]-.05,H,.11,.2,[48,53])
# 3 camera lenta
a=S[3];low(a,2.4,170,.7,1.0);k=int(2.5*SR);w=np.arange(k)/SR;put(x,np.sin(2*np.pi*(45*w+26*w*w*w/2))*(w/2.5)**1.2,a,.55);[put(x,boom(44,.3,.5),a+.3+i*.55,.9) for i in range(4)];ns(a+1.6,.9,300,2500,.5,2.0)
hit(a+2.5,1.6);[ns(a+2.52+.045*i,.09,500,5000,1.5*(1-i*.09)) for i in range(9)];tune(a+3.3,S[4]-.1,H,.12,.22,[48,53,55,48])
# 4 bolha
a=S[4];tune(a,a+1.9,[57,60,63,66,63,60,57,54],.14,.18,[45,44]);k=int(2.4*SR);w=np.arange(k)/SR;put(x,np.sin(2*np.pi*(150*w+70*w*w))*(1+.5*np.sin(2*np.pi*11*w))*(w/2.4),a+.05,.28);[bl(a+.3+i*.4,4,.16) for i in range(5)];sw(a+2.45,.18,900,90,.5)
hit(a+2.64,1.8);put(x,boom(36,1.5,1),a+2.64,1.2);ns(a+2.7,1.2,800,6000,.3,.5);bl(a+3.0,12,.2);tune(a+3.4,S[5]-.05,H,.12,.22,[48,53,55,48])
# 5 revanche
a=S[5];tune(a,a+1.6,[69,0,69,0,72,0,71,69],.125,.22,[45,45]);[put(x,boom(50,.2,.4),a+i*.25,.7) for i in range(7)];sw(a+1.1,.8,180,600,.2);hit(a+2.0,1.6);sw(a+2.1,1.4,1100,240,.3);talk(a+2.1,a+2.9,640,.3,1);put(x,boom(70,.3,.6),a+3.6,.9);[put(x,tone(2093+160*(i%4),.18,.05,'sin'),a+3.7+i*.13,.16) for i in range(9)];[put(x,tone(f(v),.3,.13),a+4.0+i*.2,.3) for i,v in enumerate((64,63,62,61))]
# 6
a=S[6];[put(x,tone(f(v),.3,.12),a+.05+i*.09,.35) for i,v in enumerate((60,64,67,72))];tune(a+.1,T-.1,H,.12,.24,[48,53,55,48])
for c in S[1:7]: ns(c-.1,.2,500,6000,.45,.5)
y=(lp(m,6500)*.9+x*.8)[:n];y=np.tanh(y*1.15)*.9;y[-900:]*=np.linspace(1,0,900);wavfile.write('c9.wav',SR,(y*32767).astype(np.int16));print(np.abs(y).max(),20*np.log10(np.sqrt((y**2).mean())))
