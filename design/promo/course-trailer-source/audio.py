"""Score, sound design and mix for the TFN promo. Everything is synthesised here; no samples."""
import json, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
from scipy.ndimage import uniform_filter1d, maximum_filter1d
SR=48000; DUR=48.1; N=int(SR*DUR); R=np.random.default_rng(4)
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
prog=[(7.75+2*i,C4[i%4]) for i in range(16)]
pad([26,38,45],0,4.7,1.7,260); pad([26,33,41],2.2,4.7,.9,500); pad([38,45,50,57],4.75,7.3,1.1,1500)
for i,(a,n) in enumerate(prog): pad(n,a,min(a+2,39.2),.9 if a<35.7 or a>37.2 else .7,700+100*i)
pad([36,48,55,60,64],39.25,42.3,1.2,2200); pad([38,45,50,57,62,66],42.3,47.7,1.5,2400)
def bass(m,d=.23): t=T(d); return np.tanh(1.8*(lp(saw(hz(m),d)+saw(hz(m),d,.006),520)+.8*np.sin(2*np.pi*hz(m)*t)))*np.minimum(1,t/.004)*np.exp(-t*5)
def root(t):
    for a,n in prog[::-1]:
        if t>=a-.01: return n[0]
    return 38
b=O; k=0
while b<42.2:
    calm=(18.2<b<19.2) or (35.7<b<37.2); on=b>4.7 and not calm; full=(7.7<b<18.2) or (19.7<b<35.7) or (37.2<b<39.2)
    if on:
        for q in range(4): put(music,hat(.035 if q%2 else .055),b+q*B/4,.11*(1 if q%2==0 else .6),.35 if q%2 else -.35)
    if on and b>7.7:
        rt=root(b) if b<39.2 else 36
        for q in (0,1,2,3): put(music,bass(rt if q!=3 else rt+12),b+q*B/4,.30 if q==0 else .19)
        if k%2==0 or full and k%8==7: put(music,kick(),b,.75)
        if k%4==2 and (full or b>39.2): put(music,snare(),b,.38,.05)
    elif on: put(music,kick(),b,.55); put(music,bass(26+(b>6.2)*3),b+.25,.2)
    b+=B; k+=1
for b0 in (.25,1.25,2.25,3.25,4.0): put(music,kick(),b0,.45); put(music,kick(),b0+.18,.28)   # a heartbeat under the messages
arp=[62,65,69,74,69,65]
b=7.75; i=0
while b<39.1:
    if not (18.2<b<19.7 or 35.7<b<37.2): put(music,lp(blip(arp[i%6]+(0 if (b//4)%2 else -2 if i%6<2 else 0)),3800),b,.075,np.sin(i)*.6)
    b+=.25; i+=1
# ---- picture hits
MODE=sys.argv[1] if len(sys.argv)>1 else 'full'
if MODE!='full':
    music[:]=0; braam=lambda m,d=2.4: np.zeros(int(d*SR)); blip=lambda m: np.zeros(int(.35*SR)); clang=lambda p=1: np.zeros(int(1.8*SR))
    def riser(d): t=T(d); return nm(hp(sweep(nz(d),300,9000,40),300)*(t/d)**2.2)
cuts=[(4.75,'F'),(7.25,'z'),(10.75,'z'),(12.75,'z'),(15.75,'z'),(18.25,'w'),(20.25,'z'),(23.75,'w'),(25.75,'z'),(28.25,'w'),(29.25,'g'),(30.25,'g'),(31.25,'z'),(35.75,'z'),(39.25,'z'),(42.3,'F')]
for t,k in cuts:
    if k in 'zwF': put(fx,whoosh(.42),t-.42,.34,-.4); put(fx,whoosh(.4,False),t,.22,.4)
    if k=='g': put(fx,glitch(.24),t-.10,.28)
    put(fx,impact(1.2,44),t,.42 if k!='F' else .0)
ding=(lambda m:nm(blip(m)+np.concatenate([np.zeros(int(.07*SR)),blip(m+5)])[:int(.35*SR)])) if MODE=='full' else (lambda m:np.concatenate([tick(.9),tick(1.25)]))
for i,t in enumerate([.15,.95,1.65,2.2,2.6,2.9,3.15,3.35,3.5,3.65,3.78,3.9,4.0,4.1]): put(fx,ding(81-(i%3)*2),t+.05,.30 if i<4 else .16,[0,-.5,.5,-.7,.7][i%5]); put(fx,impact(.6,55),t+.1,.34 if i<4 else .14)   # messages landing
put(fx,impact(2.5,34),.1,.4); put(fx,riser(3.0),1.75,.42); put(fx,braam(26,3),.15,.25); put(fx,impact(2.4,34),4.75,.9); put(fx,clang(.7),4.75,.25)
for i in range(11): t=4.77+i*.165+.42; put(fx,whoosh(.3),t-.3,.13,-.6); put(fx,tick(1+.03*i),t,.26,.1); put(fx,blip(69+(0,3,5,7,10,12,15)[i%7]),t+.05,.16,.5)   # answered, one by one
put(fx,riser(1.6),6.1,.30)
put(fx,impact(3,33),7.73,1.0); put(fx,braam(26,3.2),7.73,.55); put(fx,clang(.6),7.73,.34); put(fx,impact(2,38),8.95,.75); put(fx,clang(.86),8.95,.2)
put(fx,tick(),11.85,.4); put(fx,blip(81),11.85,.2); put(fx,riser(.9),11.85,.18)
for i in range(5): t=12.87+.5*i; put(fx,whoosh(.28),t-.22,.2,.5); put(fx,tick(.9+.08*i),t,.45); put(fx,blip((69,72,74,77,81)[i]),t,.22); put(fx,impact(1,48+3*i),t,.5)   # one more step each time
put(fx,sweep(nz(.6),600,6000,20,'high')*np.sin(np.pi*T(.6)/.6)*.1,16.25,.5); put(fx,tick(),16.5,.3); put(fx,tick(1.1),16.62,.3); put(fx,impact(1.6,40),17.17,.8); put(fx,clang(1.1),17.17,.22); put(fx,blip(74),17.17,.2)
put(fx,tick(1.3),19.35,.5); put(fx,impact(2,36),19.37,.85); put(fx,clang(.86),19.37,.3); put(fx,ding(81),19.4,.22)
for i,t in enumerate((20.6,21.4,22.2,22.95)): put(fx,ding((74,81,74,84)[i]),t+.08,.26,(.4,-.4)[i%2]); put(fx,impact(.6,54),t+.12,.3)
put(fx,impact(1.5,38),23.1,.45); put(fx,whoosh(.3),24.05,.2); put(fx,impact(3,33),24.61,1.0); put(fx,clang(.6),24.61,.34); put(fx,braam(26,2),24.61,.3)
for i in range(5): put(fx,whoosh(.24),25.8+i*.45,.14,-.5+.25*i); put(fx,tick(.9+.07*i),26.0+i*.45,.24,-.5+.25*i)
for i in range(3): t=28.35+i; put(fx,impact(1.8,36+2*i),t,.9); put(fx,braam(26+(0,3,7)[i],1.1),t,.32); put(fx,clang(.7+.12*i),t,.18)
put(fx,impact(2.4,34),31.78,.85); put(fx,braam(26,2.6),31.78,.4)
for i in range(31): put(fx,tick(.8+.02*i),31.75+1.0*((i+1)/31)**.8,.13,-.7+.045*i)   # the wall lighting up
put(fx,whoosh(1.4,True,200,5000),33.1,.2); put(fx,riser(1.5),34.2,.26)
for i in range(3): t=36.07+.32*i; put(fx,tick(1+.1*i),t,.4); put(fx,blip((74,77,81)[i]),t,.18); put(fx,impact(.8,52),t,.35)
put(fx,riser(.9),36.35,.3); put(fx,impact(3,32),37.27,1.0); put(fx,clang(.7),37.27,.32); put(fx,braam(26,2.4),37.27,.42)
put(fx,riser(2.9),39.4,.42)
for i,x in enumerate((.12,.78,1.44,2.10)): put(fx,impact(1.6,38+3*i),39.39+x,.85); put(fx,braam(26+(0,3,5,7)[i],1.0),39.39+x,.24)
d=3.2; t=T(d); put(fx,nm(bp(nz(d),90,1400)*(1+.5*np.sin(ph(7+3*np.sin(5*t))))*np.minimum(1,t/.15)*np.exp(-t*.9)),42.3,.36)   # fire
put(fx,impact(3.2,32),42.32,.7); put(fx,impact(4,30),43.5,1.0); put(fx,braam(26,4.2),43.5,.55); put(fx,clang(.55),43.5,.30)
# ---- voice
VD=sys.argv[3] if len(sys.argv)>3 else 'voice'
vo=json.load(open(sys.argv[2] if len(sys.argv)>2 else 'vo.json'))
for k,at in vo:
    x,sr=sf.read(f'{VD}/{k}.wav'); x=resample_poly(x,SR,sr) if sr!=SR else x
    x=hp(x,75); x=x+.55*bp(x,95,230)+.28*hp(x,3200)
    e=np.sqrt(uniform_filter1d(x*x,int(.012*SR)))+1e-5; g=np.minimum(1,(.10/np.maximum(e,.10))**.62); x=nm(np.tanh(1.5*nm(x*g)),.92); put(vox,x,at,1.0)
ir=nz(.9)*np.exp(-T(.9)*7); ir=bp(ir,250,5200); ir/=np.sqrt((ir**2).sum()); v=vox[:,0]; wet=fftconvolve(v,ir)[:N]; ir2=np.roll(ir,331); vox[:,0]+=wet*.085; vox[:,1]+=fftconvolve(v,ir2)[:N]*.085
env=maximum_filter1d(np.abs(v),int(.10*SR)); env=uniform_filter1d(env,int(.09*SR)); duck=1-.58*np.clip(env/.35,0,1); music*=duck[:,None]; fx*=(1-.36*np.clip(env/.35,0,1))[:,None]
rv=fftconvolve(fx.mean(1),nz(1.8)*np.exp(-T(1.8)*3))[:N]; rv=nm(bp(rv,200,6000),.10); fx+=rv[:,None]
if MODE=='voice': fx[:]=0
for g0,g1 in ((4.5,4.72),(7.5,7.72),(42.08,42.3),(24.4,24.6)): i0,i1=int(g0*SR),int(g1*SR); music[i0:i1]*=.3
music[:int(4.7*SR)]*=.8
mix=music*.62+fx*.66+vox*.92
f=int(.5*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]; mix=np.where(np.abs(mix)>.7,np.sign(mix)*(.7+.28*np.tanh((np.abs(mix)-.7)/.28)),mix)
sf.write('mix_raw.wav' if MODE=='full' else f'mix_{MODE}_raw.wav',mix,SR)
print('peak',np.abs(mix).max(),'voice rms',np.sqrt((vox**2).mean()),'music',np.sqrt((music**2).mean()),'fx',np.sqrt((fx**2).mean()))
