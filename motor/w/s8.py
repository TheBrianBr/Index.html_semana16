QQ=open('s5.py').read();exec(QQ[:QQ.index('S=[0,')].replace('T=32.4','T=31.4'));exec(QQ[QQ.index('def ns('):QQ.index('A=[60')])
S=[0,3.4,8.2,12.8,17.6,22.2,27,T]
A=[60,64,67,72,67,64,62,64,57,60,65,69,65,60,62,59];H=[72,76,79,84,79,76,74,76,69,72,77,81,77,72,74,79];N=[57,0,60,0,64,0,63,0,57,0,60,0,65,0,64,0]
def chord(ns_,t0,d,g):
    for v in ns_: k=int(d*SR);w=np.arange(k)/SR;put(m,np.sin(2*np.pi*f(v)*w)*np.sin(np.pi*w/d)**.6,t0,g)
# 0
tune(0,3.35,[69,72,76,72,68,72,76,80],.125,.2,[45,44]);[put(x,tone(1500 if i%2 else 1150,.04,.01,'sin'),i*.2,.35) for i in range(16)];put(x,boom(52,.8,1),.6,.9);put(x,boom(48,.9,1),1.2,1.0);talk(2.1,3.0,330,.12)
# 1 adenosina caindo
a=S[1];tune(a,S[2]-.1,A,.16,.18,[48,53,45,43])
for k_ in range(24): put(x,tone(f(84-k_*.9),.16,.05,'sin'),a+.45+k_*.15,.26);put(x,boom(90,.12,.4),a+.45+k_*.15,.35)
sw(a+3.6,1.0,420,190,.22)
# 2 microssono
a=S[2]
for i in range(8): put(m,tone(f(N[i*2] or 57),.4,.2),a+i*(.24+.02*i),.24*(1-i*.08))
sw(a+.8,1.7,300,85,.25)
for q_ in(1.5,2.2): k=int(.55*SR);w=np.arange(k)/SR;put(x,lp(rng.standard_normal(k),500)*np.sin(np.pi*w/.55)*(1+.8*np.sin(2*np.pi*26*w)),a+q_,1.6)   # ronco
e=a+2.9;put(x,boom(60,.8,1),e,1.3);ns(e,.3,500,7000,1.2);talk(e+.05,e+.6,620,.32,1);[put(x,tone(1760,.07,.03,'sq') if 0 else tone(1760,.07,.03,'sin'),e+.1+i*.1,.35) for i in range(6)];tune(e+.2,S[3]-.05,[69,72,76,81],.1,.18,[45,45])
# 3 tonto
a=S[3];t0=a;i=0
while t0<S[4]-.2: d=.21+.05*np.sin(i*.9);put(m,tone(f([60,63,66,62,65,61,64,59][i%8]),.35,.14),t0,.24);i%3==0 and put(m,tone(f([41,43,40][i//3%3]),.4,.2,'sin'),t0,.5);t0+=d;i+=1
for j in range(6): sw(a+j*.75,.7,380 if j%2 else 620,620 if j%2 else 380,.12)
[put(x,tone(2349+200*(j%3),.2,.06,'sin'),a+.3+j*.37,.12) for j in range(12)]
# 4 amigdala
a=S[4]
for i in range(10): put(x,boom(50,.2,.4),a+i*.13,.7)
sw(a+.1,1.2,160,760,.28);ns(a+1.3,.12,1500,9000,1.6);put(x,boom(42,1.0,1),a+1.33,1.4);talk(a+1.4,a+2.1,170,.5,1)
tune(a+1.5,S[5]-.05,[57,57,60,57,63,62,60,56],.11,.24,[33,33,36,32]);[put(x,boom(55,.18,.4),a+1.5+i*.22,.9) for i in range(13)];talk(a+3.2,a+3.9,150,.35,1)
# 5 sono
a=S[5];[chord(c,a+i*1.2,1.5,.13) for i,c in enumerate(([60,64,67,71],[57,60,64,69],[65,69,72,76],[55,59,62,67]))]
for i,v in enumerate([84,79,76,79,83,79,76,74,81,77,72,77,79,74,71,74]): put(x,tone(f(v),.6,.2,'sin'),a+.1+i*.29,.15)
for k_ in range(14): put(x,pop(),a+1.6+k_*.22,.32)
for q_ in(.4,2.0,3.6): k=int(.9*SR);w=np.arange(k)/SR;put(x,lp(rng.standard_normal(k),700)*np.sin(np.pi*w/.9)**2,a+q_,.6)
# 6 fim
a=S[6];[put(x,tone(f(v),.35,.13),a+.05+i*.09,.35) for i,v in enumerate((60,64,67,72,76))];tune(a+.1,T-.1,H,.12,.24,[48,53,55,48]);put(x,pop(),a+.9,.5)
for c in S[1:7]: ns(c-.1,.2,500,6000,.4,.5)
y=(lp(m,6500)*.9+x*.8)[:n];y=np.tanh(y*1.2)*.9;y[-900:]*=np.linspace(1,0,900);wavfile.write('c8.wav',SR,(y*32767).astype(np.int16));print(np.abs(y).max(),20*np.log10(np.sqrt((y**2).mean())))
