QQ=open('s5.py').read();exec(QQ[:QQ.index('S=[0,')].replace('T=32.4','T=27.6'))
exec(QQ[QQ.index('def ns('):QQ.index('A=[60')])
A=[60,64,67,72,67,64,62,64,57,60,65,69,65,60,62,59];ten=[57,0,57,58,0,57,0,60];H=[72,76,79,84,79,76,74,76,69,72,77,81,77,72,74,79]
S=[0,3.6,9.5,15.6,22.9,T];HT=[1.5,1.5,1.7,1.9];SM=2.8;TB=[0,1.05,1.05,1.25]
def low(t0,d,c,g,tau=.4): k=int(d*SR);put(x,np.tanh(lp(rng.standard_normal(k),c)*6)*env(k,.002,d*tau),t0,g)
def hb(t0,g=1.1): put(x,boom(46,.3,.5),t0,g);put(x,boom(40,.3,.4),t0+.17,g*.8)
for r in range(4):
    a=S[r];h=a+HT[r]
    if r<3:
        tune(a,h-.35,A if r==0 else [v-3 if v else 0 for v in ten],.125,.2,[48,53] if r==0 else [45,44])
        for i in range(3): put(x,boom(48,.25,.35),h-.45-.28*i,.8)
        sw(h-.42,.34,220,520,.16);ns(h-.1,.14,600,6000,.7,.5);put(x,boom(52,1.0,1),h,1.2);ns(h,.18,200,5000,1.5)
    else:
        tune(a,a+1.05,H,.12,.22,[48,53]);sw(a+1.1,.5,700,180,.3);talk(a+1.25,h-.1,480,.16)
    if r==0:
        for i in range(8): ns(h+.03+.05*i,.06,3000,12000,.9*(1-i*.1));put(x,tone(2400+rng.uniform(0,1500),.15,.03,'sin'),h+.05*i,.2)
        for i,v in enumerate((72,76,79,84)): put(x,tone(f(v),.22,.09),h+.75+i*.08,.4)
        tune(h+1.0,S[1],H,.11,.2,[48,53,55,48]);continue
    # camera lenta
    sw(h+.02,.6,260,42,.6);low(h,1.2,180,.9);k=int(2.7*SR);w=np.arange(k)/SR
    put(x,(np.sin(2*np.pi*41*w)+.5*np.sin(2*np.pi*61.7*w))*np.sin(np.pi*w/2.7)**.5,h,.28)
    for z in(.45,.95 if r<3 else .85): hb(h+z,.9)
    c=h+TB[r]
    for i in range(12): ns(h+.45+(TB[r]-.45)*(i/12)**.7,.035,1200,5000,.25+.05*i)     # osso estalando
    for m_ in([0,.35,.6] if r==1 else [0,.35] if r==2 else [0]):
        put(x,boom(38,1.3,1),c+m_,1.5 if m_==0 else .9);low(c+m_,.7,900,1.3)
        for i in range(9): ns(c+m_+.028*i*(1+i*.18),.09,350,3200,1.7*(1-i*.08))
    ns(c+.1,1.4,1500,6000,.18,.5)
    if r==3:
        for i in range(9): put(x,tone(rng.choice([1976,2349,2637,3136]),.4,.1,'sin'),c+.25+i*.13,.22)
    ns(h+2.35,.45,500,7000,.55,2.0);sw(h+2.3,.5,120,900,.3)                              # volta
    e=h+SM;b=S[r+1];put(x,boom(60,.7,1),e,1.1);ns(e,.15,300,5000,1.2)
    talk(e+.08,e+.75,560,.3,1);[put(x,tone(f(v),.3,.13),e+.75+i*.17,.35) for i,v in enumerate((64,63,62,60)) if e+.75+i*.17<b]
    if r==3: tune(e+.3,b,[69,0,65,0,64,0,62,0],.17,.2,[50,46])
a=S[4];tune(a,T-.12,H,.12,.24,[48,53,55,48]);[put(x,tone(f(v),.3,.12),a+.05+i*.09,.35) for i,v in enumerate((60,64,67,72))];put(x,pop(),a+.5,.5);put(x,pop(),a+1.9,.6)
for c in S[1:5]: ns(c-.1,.22,500,6000,.5,.5)
y=(lp(m,6500)*.9+x*.8)[:n];y=np.tanh(y*1.15)*.9;y[-900:]*=np.linspace(1,0,900);wavfile.write('c7.wav',SR,(y*32767).astype(np.int16));print(np.abs(y).max(),20*np.log10(np.sqrt((y**2).mean())))
