# Trilha original do trailer: 62 s, 120 BPM (1 batida = 0,5 s). Gerada do zero com numpy.
import numpy as np, wave
SR=44100;T=62.0;N=int(SR*T);L=np.zeros(N);Rr=np.zeros(N)
t=np.arange(N)/SR;BEAT=.5
rng=np.random.default_rng(7)
def lp(x,a): return x
def env(n,a,d,s=0.0,r=0.0):
    e=np.ones(n);na=max(1,int(a*SR));nd=max(1,int(d*SR))
    e[:na]=np.linspace(0,1,na)
    e[na:na+nd]=np.linspace(1,s,len(e[na:na+nd]))
    e[na+nd:]=s
    return e
def add(buf,start,sig,pan=0.0,g=1.0):
    i=int(start*SR);j=min(N,i+len(sig))
    if i>=N:return
    L[i:j]+=sig[:j-i]*g*(1-max(0,pan));Rr[i:j]+=sig[:j-i]*g*(1+min(0,pan))
def saw(f,n,det=0.0):
    tt=np.arange(n)/SR;s=0
    for d in (-det,0,det):s=s+2*((tt*f*(1+d))%1)-1
    return s/3
note=lambda m:440*2**((m-69)/12)
# progressão (Lá menor): Am F C G  — 1 acorde por compasso (2 s)
PROG=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
ROOT=[45,41,48,43]
def section(a,b):return lambda tt:a<=tt<b
# PAD (o tempo todo, mais aberto depois de 32 s)
for bar in range(31):
    st=bar*2.0;ch=PROG[bar%4];n=int(2.05*SR)
    sig=sum(saw(note(m),n,.004) for m in ch)/3
    sig*=env(n,.25,.4,.8)*np.concatenate([np.ones(n-int(.15*SR)),np.linspace(1,0,int(.15*SR))])
    g=.10 if st<30 else (.13 if st<46 else .1)
    if 46<=st<50:g=.16
    add(L,st,sig,pan=-.3,g=g);add(Rr,st,np.roll(sig,300),pan=.3,g=g)
# KICK
def kick():
    n=int(.45*SR);tt=np.arange(n)/SR;f=50+110*np.exp(-tt*28);ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-tt*7)
K=kick()
def snare():
    n=int(.25*SR);tt=np.arange(n)/SR;nz=rng.standard_normal(n)
    nz=nz-np.convolve(nz,np.ones(6)/6,'same')
    return (nz*.7+np.sin(2*np.pi*190*tt)*.5)*np.exp(-tt*16)
S=snare()
def hat(o=False):
    n=int((.18 if o else .05)*SR);nz=rng.standard_normal(n);nz=nz-np.convolve(nz,np.ones(3)/3,'same')
    return nz*np.exp(-np.arange(n)/SR*(14 if o else 70))
HC=hat();HO=hat(True)
def drums(a,b,full=True):
    x=a
    while x<b-1e-6:
        beat=int(round((x)/BEAT))
        add(L,x,K,g=.85);add(Rr,x,K,g=.85)
        if full and beat%2==1:add(L,x,S,pan=-.05,g=.35);add(Rr,x,S,pan=.05,g=.35)
        add(L,x+.25,HO if full else HC,pan=-.4,g=.12);add(Rr,x+.25,HO if full else HC,pan=.4,g=.12)
        if full:add(L,x,HC,pan=.4,g=.08);add(Rr,x,HC,pan=-.4,g=.08)
        x+=BEAT
# pulso suave a partir de 8 s, batida cheia 32-46 e 50-56
for x in np.arange(8,24,1.0):add(L,x,K,g=.45);add(Rr,x,K,g=.45)
drums(24,30,full=False)
drums(32,46);drums(50,56)
# BAIXO (colcheias) durante as partes com batida
def bass(a,b):
    x=a
    while x<b-1e-6:
        bar=int(x//2);m=ROOT[bar%4]-12;n=int(.24*SR)
        s=saw(note(m),n,.002)+.5*np.sin(2*np.pi*note(m)*np.arange(n)/SR)
        s*=env(n,.005,.2,.3)
        add(L,x,s,g=.22);add(Rr,x,s,g=.22);x+=.25
bass(16,30);bass(32,46);bass(50,56)
# ARPEJO (melodia) de 32 a 46
seq=[0,2,1,2,0,2,1,2]
x=32.0
while x<46-1e-6:
    bar=int(x//2);ch=PROG[bar%4];k=int(round((x-32)/.25))%8
    m=ch[seq[k]]+12;n=int(.22*SR);s=saw(note(m),n,.003)*env(n,.003,.18,.0)
    add(L,x,s,pan=-.5 if k%2 else .5,g=.07);add(Rr,x,s,pan=.5 if k%2 else -.5,g=.07);x+=.25
# SUBIDAS (ruído crescendo) antes das viradas
def riser(st,dur):
    n=int(dur*SR);nz=rng.standard_normal(n);tt=np.linspace(0,1,n)
    hp=nz-np.convolve(nz,np.ones(30)/30,'same')
    return hp*tt**2.2*.35
for st,d in [(28,4),(48,2),(54,2)]:add(L,st,riser(st,d),g=1);add(Rr,st,riser(st,d),g=1)
# IMPACTOS (cartelas e logo)
def boom():
    n=int(3.5*SR);tt=np.arange(n)/SR;f=38+60*np.exp(-tt*6)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*1.4)
    nz=rng.standard_normal(n);s+=np.convolve(nz,np.ones(40)/40,'same')*np.exp(-tt*5)*.6
    return s
B=boom()
for st in [0.0,32.0,56.0]:add(L,st,B,g=.7);add(Rr,st,B,g=.7)
# acorde final
n=int(6*SR);fin=sum(saw(note(m),n,.006) for m in [45,57,60,64,69])/5*env(n,.02,5.9,0)
add(L,56,fin,pan=-.2,g=.25);add(Rr,56,fin,pan=.2,g=.25)
# whooshes nas cartelas
def whoosh():
    n=int(.9*SR);nz=rng.standard_normal(n);tt=np.linspace(0,1,n)
    return (nz-np.convolve(nz,np.ones(20)/20,'same'))*np.sin(np.pi*tt)**2*.25
for st in [7.6,15.6,21.6,45.6,49.6]:add(L,st,whoosh(),pan=-.6,g=1);add(Rr,st,whoosh(),pan=.6,g=1)
# mixagem: leve compressão + fade final
mix=np.stack([L,Rr],1)
mix=np.tanh(mix*1.4)/np.tanh(1.4)
mix[-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR))[:,None]
mix/=np.max(np.abs(mix))*1.05
w=wave.open('trilha.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR)
w.writeframes((mix*32767).astype('<i2').tobytes());w.close();print('ok')
