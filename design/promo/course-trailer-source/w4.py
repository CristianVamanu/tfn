import sys,numpy as np,soundfile as sf; sys.path.insert(0,'.'); from ctl0 import k,A; from scipy.signal import resample_poly
def asr(x): z=np.concatenate([np.zeros(8000,'float32'),resample_poly(x,2,3).astype('float32'),np.zeros(8000,'float32')]); return [' '.join(s.text.strip() for s in m.transcribe(z,language='en',beam_size=5)[0]) for m in A]
def gaps(x,sr):
    h=int(.01*sr); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); q=e<.02*e.max(); o=[]; s=None
    for i,b in enumerate(list(q)+[False]):
        if b and s is None: s=i
        if not b and s is not None:
            if i-s>=6: o.append((s/100,i/100))
            s=None
    return o
if __name__=="__main__":
  for j,(t,sp) in enumerate([('Learn. Build. Prove. Earn.',1.0),('Learn... Build... Prove... Earn...',1.0),('Learn, build, prove, and earn.',.95),('Learn! Build! Prove! Earn!',1.0),('We learn. We build. We prove. We earn.',1.0)]):
      x,sr=k.create(t,voice='am_adam',speed=sp,lang='en-us'); sf.write(f'w4_{j}.wav',x,sr); print(j,t,round(len(x)/sr,2),asr(x),gaps(x,sr),flush=True)
