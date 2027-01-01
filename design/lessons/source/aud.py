import json,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,lfilter
T=json.load(open('tl.json')); SR=48000; X=np.zeros(int((T['total']+.05)*SR))
def put(x,t,g=1):
    i=int(t*SR); x=x[:len(X)-i]; X[i:i+len(x)]+=x*g
for s in T['segs']:
    v,sr=sf.read(f"vo/{s['id']}.wav"); v=resample_poly(v,SR,sr); n=int(.006*SR); v[:n]*=np.linspace(0,1,n); v[-n:]*=np.linspace(1,0,n); put(v,s['out']+s.get('lead',0))
r=np.random.default_rng(3); n=int(.03*SR); b,a=butter(2,[1200/(SR/2),5200/(SR/2)],'band'); ck=lfilter(b,a,r.normal(size=n))*np.exp(-np.arange(n)/(.0035*SR)); ck/=abs(ck).max()
for t in T['clicks']: put(ck,t,.06); put(ck,t+.07,.035)
sf.write('mix_raw.wav',X/max(1,abs(X).max()/.9),SR)
