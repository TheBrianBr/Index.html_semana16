exec(open('s.py').read().split("def P(t)")[0].split('n=1;m=')[0]);T=32.4;n=int(T*SR);m=np.zeros(n+2*SR);x=np.zeros(n+2*SR)
q=open('s.py').read();exec(q[q.index('lp=lambda'):q.index('def P(t)')])
S=[0,3.9,7.7,12,15.3,19.6,24.2,28,T];HT=[1.6,1.5,1.7,1.9,0,2.6]
def ns(t0,d,lo,hi,g,tau=.3): k=int(d*SR);s=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rng.standard_normal(k));put(x,s*env(k,.002,d*tau),t0,g)
def sw(t0,d,a,b,g):k=int(d*SR);w=np.arange(k)/SR;fr=np.linspace(a,b,k);put(x,np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*w/d),t0,g)
A=[60,64,67,72,67,64,62,64,57,60,65,69,65,60,62,59];ten=[57,0,57,58,0,57,0,60];H=[72,76,79,84,79,76,74,76,69,72,77,81,77,72,74,79]
for r in(0,1,2,3,5):
    a=S[r];h=a+HT[r];b=S[r+1];br=r<2
    tune(a,h-.35,(A if br else [v-3 if v else 0 for v in ten]) ,.125,.20,[48,53] if br else [45,44])
    for i in range(3 if r!=5 else 7): put(x,boom(48,.25,.35),h-.45-.28*i,.8)          # coracao
    sw(h-.42,.34,220,520,.16);ns(h-.10,.14,600,6000,.7,.5)
    put(x,boom(52,1.0,1),h,1.2);ns(h,.18,200,5000,1.6)
    if r==0:
        for i in range(7): ns(h+.03+.05*i,.05,2500,9000,.8*(1-i*.1))
        ns(h+.25,.35,200,900,.8)
    if r==1: ns(h+.02,.6,150,1800,1.6); [sw(h+.15+.07*i,.07,300+90*i,700+60*i,.2) for i in range(8)]
    if r==2: put(x,tone(196,.4,.12),h,.8);put(x,tone(311,.3,.08),h,.6)
    if r==3: [ns(h+.02+.045*i,.05,900,6000,1.3) for i in range(4)]
    if r==5: put(x,tone(2093,1.4,.5,'sin'),h,.5);put(x,tone(3136,1.2,.4,'sin'),h+.03,.35);[ns(h+.05+.04*i,.05,900,6000,1.3) for i in range(7)]
    if br:
        for i,v in enumerate((72,76,79,84)): put(x,tone(f(v),.22,.09),h+.75+i*.08,.4)
        tune(h+1.1,b,H,.11,.2,[48,53,55,48]);talk(h+.5,h+1.0,420,.14)
    else:
        talk(h+.12,h+.85,560,.30,1);[put(x,tone(f(v),.3,.13),h+1.0+i*.2,.35) for i,v in enumerate((64,63,62,61))]
        [sw(h+.9+.27*i,.2,900,520,.10) for i in range(int((b-h-1)/.27))]
for a,b,z in((S[4],S[5],0),(S[6],S[7],1)):
    ns(a,.3,1000,8000,.8);put(x,tone(110,1.2,.5,'saw' if 0 else 'sin'),a,.7)
    if z: [ns(a+.05+.07*i,.05,900,6000,1.1) for i in range(9)]
    else: ns(a+.12,.08,900,6000,1.4)
    i=0
    while a+.6+i*.5<b-.1: put(x,tone(988,.09,.05,'sin'),a+.6+i*.5,.28);i+=1
    tune(a+.3,b-.05,[57,60,64,60,56,59,64,59],.15,.15,[45,44])
    [talk(a+1.0+k_*.9,a+1.35+k_*.9,700,.10) for k_ in range(3)]
a=S[7];tune(a,T-.15,H,.12,.24,[48,53,55,48]);[put(x,tone(f(v),.3,.12),a+.05+i*.09,.35) for i,v in enumerate((60,64,67,72))];put(x,pop(),a+.5,.5);put(x,pop(),a+1.9,.6);ns(T-.35,.35,500,6000,.7,.9)
for c in S[1:8]: ns(c-.1,.22,500,6000,.5,.5)
y=(lp(m,6500)*.9+x*.8)[:n];y=np.tanh(y*1.15)*.9;y[-900:]*=np.linspace(1,0,900);wavfile.write('c5.wav',SR,(y*32767).astype(np.int16));print(np.abs(y).max(),20*np.log10(np.sqrt((y**2).mean())))
