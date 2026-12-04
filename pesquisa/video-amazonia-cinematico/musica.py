# Trilha original gerada por síntese (sem direitos de terceiros)
import numpy as np, wave
SR=44100; T=50.7; N=int(SR*T); t=np.arange(N)/SR
rng=np.random.default_rng(7)
L=np.zeros(N); R=np.zeros(N)
def add(sig, start, pan=0.0, g=1.0):
    i=int(start*SR); n=min(len(sig), N-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*g*(1-pan)/1.0; R[i:i+n]+=sig[:n]*g*(1+pan)/1.0
def lp(x, fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.empty_like(x); s=0.0
    for k in range(len(x)): s=(1-a)*x[k]+a*s; y[k]=s
    return y
def lp_fast(x, fc):  # filtro por FFT
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/np.sqrt(1+(f/fc)**4); return np.fft.irfft(X,len(x))
def hp_fast(x, fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=(f/fc)**2/np.sqrt(1+(f/fc)**4); return np.fft.irfft(X,len(x))
def saw(f, n, det=0.0):
    ph=np.cumsum(np.full(n, f*(1+det))/SR); return 2*(ph%1)-1
def note(m): return 440*2**((m-69)/12)
# --- pad de cordas: Dm  Bb  F  C  Dm  Gm  A  Dm
prog=[[38,50,53,57,62],[34,46,50,53,58],[41,48,53,57,60],[36,48,52,55,60],[38,50,53,57,62],[43,50,55,58,62],[45,49,52,57,61],[38,50,53,57,62]]
seg=T/len(prog)
for k,ch in enumerate(prog):
    n=int((seg+2.5)*SR); tt=np.arange(n)/SR
    env=np.minimum(1,tt/1.8)*np.minimum(1,np.maximum(0,(seg+2.5-tt)/2.5))
    s=np.zeros(n)
    for m in ch:
        for d in (-0.004,0.0,0.005): s+=saw(note(m),n,d)/3
    s=lp_fast(s, 900 if k<3 else 1500)*env*0.05
    add(s, k*seg, pan=(-0.3 if k%2 else 0.3), g=1)
# --- vento/ambiente da floresta
w=lp_fast(rng.standard_normal(N),500)*0.25; w*=np.clip(1-(t-14)/3,0.25,1)*np.clip(t/2,0,1)
L+=w*0.9; R+=np.roll(w,3000)*0.9
# --- pássaros (chirps sintéticos) até 15 s
for _ in range(26):
    st=rng.uniform(0.5,14.5); n=int(rng.uniform(.06,.16)*SR); tt=np.arange(n)/SR
    f0=rng.uniform(2200,4200); f1=f0*rng.uniform(.7,1.5)
    ph=2*np.pi*np.cumsum(np.linspace(f0,f1,n))/SR; env=np.sin(np.pi*tt/tt[-1])**2
    for r in range(rng.integers(1,4)): add(np.sin(ph)*env*0.05, st+r*0.13, pan=rng.uniform(-.8,.8))
# --- impactos graves (braam + sub)
def boom(g=1.0):
    n=int(4.5*SR); tt=np.arange(n)/SR
    f=35+40*np.exp(-tt*6); sub=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*0.9)
    br=sum(saw(note(m),n,d) for m in (26,38,45) for d in (-.006,.006))/6
    br=lp_fast(br,420)*np.exp(-tt*0.7)*np.minimum(1,tt/0.03)
    nz=lp_fast(rng.standard_normal(n),2000)*np.exp(-tt*9)
    return (sub*0.9+br*0.55+nz*0.25)*g
for s_,g in [(15.33,.8),(27.17,1.0),(33.08,.8),(40.08,.9),(45.58,1.1)]: add(boom(g), s_)
# --- tambores (taiko) a partir da subida
def taiko(g):
    n=int(1.2*SR); tt=np.arange(n)/SR
    b=np.sin(2*np.pi*np.cumsum(70+60*np.exp(-tt*25))/SR)*np.exp(-tt*5)
    b+=lp_fast(rng.standard_normal(n),900)*np.exp(-tt*30)*0.4
    return b*g
beat=60/72
k=0; x=15.33
while x<45.3:
    inten=0.25 if x<27 else (0.45 if x<40 else 0.6)
    add(taiko(inten*(1.0 if k%4==0 else .6)), x, pan=(-.2 if k%2 else .2))
    if x>27 and k%2==1: add(taiko(inten*.45), x+beat/2, pan=.4)
    x+=beat; k+=1
# --- pulso de relógio (tensão) 27 a 45
x=27.17
while x<45.4:
    n=int(.05*SR); c=hp_fast(rng.standard_normal(n),5000)*np.exp(-np.arange(n)/SR*80)*0.08
    add(c, x, pan=.5); x+=beat/2
# --- risers antes dos cortes grandes
def riser(d):
    n=int(d*SR); tt=np.arange(n)/SR; nz=rng.standard_normal(n)
    out=np.zeros(n); parts=24
    for p in range(parts):
        a,b=p*n//parts,(p+1)*n//parts; out[a:b]=lp_fast(nz[a:b],300+p*400)[:b-a]
    return out*(tt/d)**2*0.35
add(riser(2.2),15.33-2.2); add(riser(2.4),27.17-2.4); add(riser(1.6),45.58-1.6)
# --- nota final suspensa
n=int(5*SR); tt=np.arange(n)/SR
fin=sum(np.sin(2*np.pi*note(m)*tt) for m in (50,57,62,69))/4*np.exp(-tt*0.5)*np.minimum(1,tt/0.5)*0.12
add(fin,45.6)
# --- reverb simples (convolução com ruído decaindo)
ir_n=int(2.2*SR); ir=rng.standard_normal(ir_n)*np.exp(-np.arange(ir_n)/SR*3.2); ir=lp_fast(ir,4000); ir/=np.sqrt((ir**2).sum())
def conv(x): m=len(x)+ir_n; F=np.fft.rfft(x,m)*np.fft.rfft(ir,m); return np.fft.irfft(F,m)[:len(x)]
L=L+conv(L)*0.35; R=R+conv(R)*0.35
# fade e normalização
fade=np.clip(t/1.5,0,1)*np.clip((T-t)/1.2,0,1); L*=fade; R*=fade
m=max(abs(L).max(),abs(R).max()); L=np.tanh(L/m*1.4)*0.89; R=np.tanh(R/m*1.4)*0.89
st=np.stack([L,R],1); pcm=(st*32767).astype('<i2')
with wave.open('trilha.wav','wb') as wf: wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(pcm.tobytes())
print('ok')
