"""Score, sound design and mix for the TFN promo. Everything is synthesised here; no samples."""
import json, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
from scipy.ndimage import uniform_filter1d, maximum_filter1d
SR=48000; DUR=41.0; N=int(SR*DUR); R=np.random.default_rng(4)
T=lambda d: np.arange(int(d*SR))/SR
def flt(x,f,k,o=2): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
lp=lambda x,f:flt(x,min(f,20000),'low'); hp=lambda x,f:flt(x,f,'high'); bp=lambda x,a,b:flt(x,[a,b],'band')
nz=lambda d:R.standard_normal(int(d*SR)); nm=lambda x,p=1:x*(p/(np.abs(x).max()+1e-9)); hz=lambda m:440*2**((m-69)/12)
music=np.zeros((N,2)); fx=np.zeros((N,2)); vox=np.zeros((N,2))
def put(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i)
    if n<=0: return
    b[i:i+n,0]+=x[:n]*g*np.cos((pan+1)*np.pi/4)*1.414; b[i:i+n,1]+=x[:n]*g*np.sin((pan+1)*np.pi/4)*1.414
def ph(f): return 2*np.pi*np.cumsum(f)/SR
def saw(f,d,det=0): t=T(d); return 2*((t*f*(1+det)+R.random())%1)-1
def sweep(x,f0,f1,n=48,kind='low',curve=1):   # moving filter in short overlapping blocks
    L=len(x); out=np.zeros(L); w=np.zeros(L); h=L//n+1; win=np.hanning(2*h)
    for i in range(-1,n+1):
        a=i*h; s0=max(0,a); s1=min(L,a+2*h)
        if s1<=s0: continue
        f=f0*(f1/f0)**(np.clip((i+.5)/n,0,1)**curve); pre=max(0,s0-2000); y=flt(x[pre:s1],min(f,18000),kind)[s0-pre:]
        ww=win[s0-a:s1-a]; out[s0:s1]+=y*ww; w[s0:s1]+=ww
    return out/np.maximum(w,.05)
# ---- one-shots
def kick(): t=T(.42); return np.tanh(2.2*np.sin(ph(46+150*np.exp(-t*38)))*np.exp(-t*8))*.9+hp(nz(.42),3000)*np.exp(-t*220)*.25
def snare(): t=T(.34); return nm(bp(nz(.34),900,7500)*np.exp(-t*15)+.7*np.sin(ph(190+60*np.exp(-t*40)))*np.exp(-t*20))
def hat(d=.05): t=T(d); return hp(nz(d),8000)*np.exp(-t*(3.2/d))
def impact(d=2.6,f=38):
    t=T(d); sub=np.sin(ph(f+70*np.exp(-t*14)))*np.exp(-t*2.1); body=lp(nz(d),420)*np.exp(-t*7)*2.2; cr=bp(nz(d),1500,7000)*np.exp(-t*11)*.35
    return np.tanh(1.7*(sub+body+cr))
def braam(m,d=2.4):
    t=T(d); x=sum(saw(hz(m+o),d,e) for o in (0,12,7) for e in (-.006,.0,.007)); e=np.minimum(1,t/.03)*np.exp(-t*1.35); x=sweep(x,2600,240,30); return nm(np.tanh(x*.5)*e)
def whoosh(d=.5,up=True,lo=300,hi=7000):
    t=T(d); x=nz(d); x=sweep(x,lo,hi,24,curve=1) if up else sweep(x,hi,lo,24); return nm(hp(x,180)*(np.power(t/d,2.4) if up else np.exp(-t*7)))
def riser(d):
    t=T(d); a=sweep(nz(d),300,9000,40); f=hz(38)*2**(2*(t/d)**2); b=np.sign(np.sin(ph(f)))*.25+np.sin(ph(f*1.5))*.3; return nm((hp(a,300)+b)*(t/d)**2.2)
def glitch(d=.2):
    x=np.zeros(int(d*SR)); i=0
    while i<len(x): n=int(R.uniform(.006,.03)*SR); f=R.choice([220,440,880,1760,3300]); s=np.sign(np.sin(2*np.pi*f*np.arange(n)/SR))*R.choice([0,1,1])+R.standard_normal(n)*R.choice([0,.8]); x[i:i+n]=s[:len(x[i:i+n])]; i+=n
    return nm(bp(x,300,9000))
def clang(p=1):
    d=1.8; t=T(d); return nm(sum(a*np.sin(2*np.pi*f*p*t+i)*np.exp(-t*k) for i,(f,a,k) in enumerate([(523,.9,3.2),(1131,.8,4.4),(1874,.6,6),(2790,.5,8),(4110,.35,11),(5630,.25,14)]))+hp(nz(d),2500)*np.exp(-t*90)*1.2)
def tick(p=1): t=T(.07); return nm(np.sin(2*np.pi*2100*p*t)*np.exp(-t*90)+np.sin(2*np.pi*3400*p*t)*np.exp(-t*130)*.6+hp(nz(.07),5000)*np.exp(-t*300)*.6)
def blip(m): d=.35; t=T(d); return nm(sum(np.sin(2*np.pi*hz(m)*k*t)/k for k in (1,2,3))*np.exp(-t*13))
def paper(): d=.16; t=T(d); return nm(bp(nz(d),1800,8500)*np.sin(np.pi*t/d)**1.5)
# ---- bed (D minor), beats at .25 + .5n
B=.5; O=.25
def pad(notes,a,b,g,cut=900):
    d=b-a+.8; t=T(d); e=np.minimum(1,t/.5)*np.minimum(1,(d-t)/.8)
    for p,k in ((-.7,-.004),(.7,.004)): put(music,lp(sum(saw(hz(n),d,k+.001*i) for i,n in enumerate(notes)),cut)*e*.10,a,g,p)
C4=[[38,50,57,62,65],[34,46,53,58,62],[41,48,53,57,60],[36,48,55,60,64]]
prog=[(4.75+2*i,C4[i%4]) for i in range(14)]
pad([26,38,45],0,4.6,1.5,320); pad([50,53,57],2.3,4.6,.7,600)
for i,(a,n) in enumerate(prog):
    if a<32: pad(n,a,min(a+2,32.2),1.0,700+110*i)
pad([36,48,55,60,64],32.25,35.2,1.2,2200); pad([38,45,50,57,62,66],35.25,40.6,1.5,2400)
def bass(m,d=.23): t=T(d); return np.tanh(1.8*(lp(saw(hz(m),d)+saw(hz(m),d,.006),520)+.8*np.sin(2*np.pi*hz(m)*t)))*np.minimum(1,t/.004)*np.exp(-t*5)
def root(t):
    for a,n in prog[::-1]:
        if t>=a-.01: return n[0]
    return 38
b=O; k=0
while b<35.1:
    on=(4.7<b<7.6) or (7.7<b<26.2) or (27.7<b<32.1) or (32.2<b<35.1); full=(7.7<b<26.2) or (28.7<b<32.1)
    if on or b>2.2:
        for q in range(4): put(music,hat(.035 if q%2 else .055),b+q*B/4,(.11 if on else .06)*(1 if q%2==0 else .6),.35 if q%2 else -.35)
    if on and b>7.7:
        rt=root(b) if b<32.2 else 36
        for q in (0,1,2,3): put(music,bass(rt if q!=3 else rt+12),b+q*B/4,.30 if q==0 else .19)
        if k%2==0 or full and k%8==7: put(music,kick(),b,.75)
        if k%4==2 and (full or b>32.2): put(music,snare(),b,.38,.05)
    elif on: put(music,kick(),b,.5)
    b+=B; k+=1
for b0 in (.25,1.25,2.25,3.25): put(music,kick(),b0,.42); put(music,kick(),b0+.18,.26)
arp=[62,65,69,74,69,65]
b=7.75; i=0
while b<32.1:
    if not 26.2<b<27.7: put(music,lp(blip(arp[i%6]+(0 if (b//4)%2 else -2 if i%6<2 else 0)),3800),b,.075,np.sin(i)*.6)
    b+=.25; i+=1
# ---- picture hits
cuts=[(2.35,'z'),(3.25,'z'),(4.75,'F'),(7.75,'z'),(11.25,'z'),(14.25,'w'),(17.0,'z'),(18.75,'w'),(20.75,'w'),(22.75,'z'),(24.95,'w'),(26.25,'g'),(27.75,'g'),(29.75,'z'),(32.15,'z'),(35.2,'F')]
for t,k in cuts:
    if k in 'zwF': put(fx,whoosh(.42),t-.42,.34,-.4); put(fx,whoosh(.4,False),t,.22,.4)
    if k=='g': put(fx,glitch(.24),t-.10,.30)
    put(fx,impact(1.2,44),t,.42 if k!='F' else .0)
put(fx,impact(2.5,34),.12,.55); put(fx,braam(26,3),.12,.38)
sn=nz(1.9); put(fx,nm(bp(sn,900,6000))*np.minimum(1,T(1.9)/.4),.05,.05); put(fx,glitch(.2),1.86,.22)   # screens full of static, then the logo
put(fx,riser(1.9),2.85,.36); put(fx,riser(2.9),32.3,.42); put(fx,riser(1.3),14.4,.30)
for t,g in ((4.75,.7),(5.45,.75),(5.73,.9)): put(fx,impact(2.4,36),t,g)
put(fx,braam(26,3.2),5.73,.55)
for i in range(9): t=7.87+i*.13; put(fx,whoosh(.26),t+.12,.10,-.6+.15*i); put(fx,tick(.8+.05*i),t+.42,.22,-.6+.15*i); put(fx,impact(.5,58),t+.42,.16)   # dashboard cards landing
for i,x in enumerate((.38,1.12,2.20)): put(fx,tick(1+.12*i),11.25+x,.42); put(fx,blip((74,77,81)[i]),11.25+x,.20); put(fx,impact(.9,52),11.25+x,.34)
put(fx,clang(.86),14.77,.32); put(fx,impact(1.1,48),14.77,.5); put(fx,impact(3,33),15.71,1.0); put(fx,braam(26,2.6),15.71,.42); put(fx,clang(.6),15.71,.34)
put(fx,whoosh(.55),17.18,.24,.5); put(fx,tick(),17.74,.42); put(fx,blip(77),17.74,.18); put(fx,impact(.9,50),17.74,.4)
for i in range(7): put(fx,blip(69+(0,3,5,7,10,12,15)[i]),18.95+i*.25,.09,-.5+(i%2)); put(fx,tick(.9),18.95+i*.25,.12,-.5+(i%2))
for i,x in enumerate((.42,.58,.72)): put(fx,whoosh(.3),20.75+x-.3,.16,(0,-.6,.6)[i]); put(fx,impact(.7,52),20.75+x,.32); put(fx,tick(),20.75+x,.2)
for t,m in ((22.80,74),(23.30,77),(23.80,81)): put(fx,blip(m),t,.17); put(fx,tick(),t,.24); put(fx,impact(.5,56),t,.2)
put(fx,whoosh(.36),25.40,.35); put(fx,impact(1.6,40),25.75,.8)
for i,x in enumerate((.15,.35,.56,.76)): put(fx,tick(.8),26.25+x,.42); put(fx,impact(.5,60),26.25+x,.18)
for i,x in enumerate((.10,.28,.46,.64)): put(fx,tick(1.1+.1*i),27.75+x,.40); put(fx,blip(74+i*3),27.75+x,.10)
put(fx,impact(2.2,36),28.89,.95); put(fx,clang(.7),28.89,.22)
for i in range(30): put(fx,tick(.7+.025*i),29.90+1.47*((i+1)/30)**(1/.85),.10+.004*i,-.6+.04*i)   # the month filling up
put(fx,riser(1.35),30.04,.24); put(fx,impact(2.4,36),31.41,.85); put(fx,clang(.8),31.41,.2)
for i,x in enumerate((.12,.78,1.44,2.10)): put(fx,impact(1.6,38+3*i),32.29+x,.85); put(fx,braam(26+(0,3,5,7)[i],1.0),32.29+x,.24)
d=3.2; t=T(d); put(fx,nm(bp(nz(d),90,1400)*(1+.5*np.sin(ph(7+3*np.sin(5*t))))*np.minimum(1,t/.15)*np.exp(-t*.9)),35.2,.36)   # fire
put(fx,impact(3.2,32),35.22,.7); put(fx,impact(4,30),36.4,1.0); put(fx,braam(26,4.2),36.4,.55); put(fx,clang(.55),36.4,.30)
# ---- voice
vo=json.load(open('vo.json'))
for k,at in vo:
    x,sr=sf.read(f'voice/final/{k}.wav'); x=resample_poly(x,SR,sr) if sr!=SR else x
    x=hp(x,75); x=x+.55*bp(x,95,230)+.28*hp(x,3200)
    e=np.sqrt(uniform_filter1d(x*x,int(.012*SR)))+1e-5; g=np.minimum(1,(.10/np.maximum(e,.10))**.62); x=nm(np.tanh(1.5*nm(x*g)),.92); put(vox,x,at,1.0)
ir=nz(.9)*np.exp(-T(.9)*7); ir=bp(ir,250,5200); ir/=np.sqrt((ir**2).sum()); v=vox[:,0]; wet=fftconvolve(v,ir)[:N]; ir2=np.roll(ir,331); vox[:,0]+=wet*.085; vox[:,1]+=fftconvolve(v,ir2)[:N]*.085
env=maximum_filter1d(np.abs(v),int(.10*SR)); env=uniform_filter1d(env,int(.09*SR)); duck=1-.58*np.clip(env/.35,0,1); music*=duck[:,None]; fx*=(1-.36*np.clip(env/.35,0,1))[:,None]
rv=fftconvolve(fx.mean(1),nz(1.8)*np.exp(-T(1.8)*3))[:N]; rv=nm(bp(rv,200,6000),.10); fx+=rv[:,None]
for g0,g1 in ((4.52,4.75),(34.98,35.2),(15.50,15.71)): i0,i1=int(g0*SR),int(g1*SR); music[i0:i1]*=.3
music[:int(4.7*SR)]*=.62
mix=music*.62+fx*.66+vox*.92
f=int(.5*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]; mix=np.where(np.abs(mix)>.7,np.sign(mix)*(.7+.28*np.tanh((np.abs(mix)-.7)/.28)),mix)
sf.write('mix_raw.wav',mix,SR)
print('peak',np.abs(mix).max(),'voice rms',np.sqrt((vox**2).mean()),'music',np.sqrt((music**2).mean()),'fx',np.sqrt((fx**2).mean()))
