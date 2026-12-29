import re
src=open('../build.py').read(); a=src.index('rng='); b=src.index('def music')
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100; exec(src[a:b]); exec(src[src.index('def put'):src.index('for k,(v')])
n=1;m=np.zeros(1);x=np.zeros(1)
lp=lambda s,c:sosfilt(butter(2,c,'low',fs=SR,output='sos'),s)
def tune(t0,t1,notes,b,g,bass,off=0):
    i=0
    while t0+i*b<t1-.02:
        q=notes[i%len(notes)]
        if q: put(m,tone(f(q),.22,.09),t0+i*b,g)
        if i%4==0: put(m,tone(f(bass[(i//8)%len(bass)]),.3,.14,'sin'),t0+i*b,g*2.4)
        if i%2: k=int(.04*SR); put(m,np.diff(rng.standard_normal(k),prepend=0)*env(k,.001,.01),t0+i*b,g*.35)
        i+=1
game=[72,76,79,76,74,77,81,77,72,76,79,84,83,79,74,71]
def talk(t0,t1,p,g,yell=0):   # voz de "bip"
    t=t0
    while t<t1:
        d=.075; k=int(d*SR); tt=np.arange(k)/SR; fr=p*2**(rng.uniform(-3,4)/12)
        ph=2*np.pi*(fr*tt*(1+.4*tt)); s=np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph)+(.5*np.sin(5*ph) if yell else 0)
        s=np.tanh(s*(3 if yell else 1))*np.sin(np.pi*np.arange(k)/k)**.6; put(x,s,t,g); t+=d+rng.choice([.012,.012,.05])
def boom(fq=55,d=.9,g=1):
    k=int(d*SR); t=np.arange(k)/SR; s=np.sin(2*np.pi*(fq*t+fq*.12*(1-np.exp(-t*18))))*env(k,.002,d*.3); return (np.tanh(s*2.5)+lp(rng.standard_normal(k),300)*env(k,.001,.06)*2)*g

def P(t): put(x,pop(),t,.5)
def tk(t0,k):
    for i in range(k): put(x,tone(1900 if i%2 else 1600,.03,.008,'sin'),t0+i*.031,.22)
def bub(t0,g=.3): k=int(.12*SR);q=np.arange(k)/SR;put(x,np.sin(2*np.pi*(600*q+3000*q*q))*env(k,.003,.035),t0,g)

bt=[57,57,60,57,63,62,60,56]; A=[60,64,67,72,67,64,62,64,57,60,65,69,65,60,62,59]; H=[72,76,79,84,79,76,74,76,69,72,77,81,77,72,74,79]; SAD=[60,63,67,63,58,62,65,62]
def chop(t0,g=.5): k=int(.05*SR);put(x,rng.standard_normal(k)*env(k,.001,.012),t0,g);put(x,tone(190,.08,.03),t0,g*.7)
def noise(t0,d,lo,hi,g): k=int(d*SR);q=np.arange(k)/SR;put(x,sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rng.standard_normal(k))*np.sin(np.pi*q/d)**.6,t0,g)
def crack(t0):
    put(x,boom(60,.9),t0,1.0)
    for i in range(7): k=int(.03*SR);put(x,rng.standard_normal(k)*env(k,.0005,.008),t0+i*.028+rng.uniform(0,.01),.9)
def end(k,T):
    mx=(lp(m,5200)*1.05+x)[:n]; mx[-int(.6*SR):]*=np.linspace(1,0,int(.6*SR)); mx=np.tanh(mx*1.25)*.9
    wavfile.write(k+'.wav',SR,(mx*32767).astype(np.int16)); print(k,np.abs(mx).max(),20*np.log10(np.sqrt((mx**2).mean())))
def new(T):
    global n,m,x; n=int(T*SR);m=np.zeros(n+SR);x=np.zeros(n+SR)
# --- corte
new(34.4);S=[0,3.9,6.2,9.6,13.2,17.6,22.2,26.8,30.0]
tune(0,3.3,H,.15,.2,[48,53]);tune(6.2,9.6,bt,.11,.2,[45,44]);tune(9.6,13.2,bt,.14,.16,[45,44]);tune(13.2,17.6,A,.12,.2,[48,53,45,55]);tune(17.6,22.2,bt,.115,.2,[45,48]);tune(22.2,26.8,A,.15,.18,[48,53,45,55]);tune(26.8,34,H,.14,.2,[48,53,45,55])
for i in range(8): chop(.2+i*.419)
for i in range(3): put(x,tone(1319,.08,.03,'sin'),1.0+i*.6,.3);put(x,tone(1760,.1,.04,'sin'),1.08+i*.6,.3)
noise(3.25,.16,2500,8000,1.0);put(x,bad(),3.4,.7);talk(3.42,3.85,520,.5,1)
for i in range(5): put(x,boom(58,.4),3.95+i*.45,.6)
talk(4.1,5.0,420,.35,1);put(x,tone(660,.6,.3),5.2,.2)
for t0 in S[1:]: put(x,whoosh(),t0-.06,.45)
for t0 in S[2:8]: tk(t0+.12,24);tk(t0+1.15,28)
for i in range(18): bub(6.3+i*.18,.25)
for i in range(4): noise(9.8+i*.52,.4,200,900,.35)
for i in range(22): P(13.4+i*.16);put(x,tone(500+i*25,.06,.02),13.42+i*.16,.25)
for i in range(6): chop(18.2+i*.8,.6);bub(18.3+i*.8,.45)
for i in range(16): P(22.4+i*.24)
put(x,ok(),25.4,.6);k=int(.8*SR);q=np.arange(k)/SR;put(x,np.sin(2*np.pi*(900*q-450*q*q))*np.sin(np.pi*q/.8)*.4,27.0,.5);put(x,ok(),28.2,.7)
put(x,ok(),30.1,.7);P(30.6);put(x,tone(1047,.5,.2),31.8,.35);put(x,tone(1319,.6,.25),32,.35);end('a',34.4)
# --- moto
new(35.4);S=[0,3.9,6.3,9.6,13,17.8,21.8,26.2,30.6]
def motor(t0,d,f0,f1,g):
    k=int(d*SR);q=np.arange(k)/SR;f=np.linspace(f0,f1,k)*(1+.03*np.sin(2*np.pi*3*q));p=2*np.pi*np.cumsum(f)/SR;put(x,lp(np.tanh(2.5*np.sin(p)+1.2*np.sin(p*.5)+.4*rng.standard_normal(k)),900)*np.minimum(1,np.minimum(q/.15,(d-q)/.1+1e-3)),t0,g)
motor(0,2.8,85,120,.3);motor(2.7,1.1,190,240,.3)
tune(0,2.7,H,.14,.2,[48,53]);tune(6.3,9.6,bt,.105,.22,[45,44]);tune(9.6,13,bt,.15,.16,[45,44]);tune(13,17.8,SAD,.24,.15,[48,46]);tune(17.8,21.8,A,.15,.18,[48,53,45,55]);tune(21.8,26.2,A,.12,.2,[48,53,45,55]);tune(26.2,35,H,.14,.2,[48,53,45,55])
noise(2.75,1.1,1500,5000,.8);talk(2.9,3.7,420,.4,1);crack(3.92)
for i in range(6): put(x,tone(1500+300*(i%2),.12,.05,'sin'),4.6+i*.27,.22)
for t0 in S[2:]: put(x,whoosh(),t0-.06,.45)
crack(6.32)
for t0 in S[2:8]: tk(t0+.12,26);tk(t0+1.15,30)
for i in range(20): P(9.7+i*.09)
for i in range(4): put(x,tone(988,.12,.06,'sin'),13.2+i*1.05,.3)
k=int(1.6*SR);q=np.arange(k)/SR;put(x,(np.sin(2*np.pi*(500*q+120*q*q))*.4+.15*np.sin(2*np.pi*1900*q))*np.sin(np.pi*q/1.6),14.5,.45);put(x,tone(1760,.5,.15),16.0,.3)
for j in range(4):
    for i in range(6): k=int(.03*SR);put(x,rng.standard_normal(k)*env(k,.001,.01),16.05+j*.26+i*.035,.35)
    put(x,tone(1200,.1,.04),16.25+j*.26,.35)
for i in range(14): bub(18+i*.25,.3)
for i in range(26):
    put(x,tone(rng.choice([1480,1660,1865]),.09,.03),21.95+i*.16,.4);chop(21.95+i*.16,.25)
put(x,ok(),26.6,.6);put(x,ok(),28.6,.6);motor(30.6,4.4,80,105,.22);put(x,ok(),30.7,.6);P(31.9);put(x,tone(1047,.5,.2),33,.35);put(x,tone(1319,.6,.25),33.2,.35);end('b',35.4)
