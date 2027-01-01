import numpy as np
def f0(x,sr):
    o=[]; h=int(.02*sr); W=int(.045*sr)
    for i in range(0,len(x)-W,h):
        s=x[i:i+W]*np.hanning(W)
        if np.sqrt((s**2).mean())<.015: continue
        c=np.fft.irfft(np.abs(np.fft.rfft(s,2*W))**2)[:W]; a,b=int(sr/350),int(sr/65); j=a+np.argmax(c[a:b])
        if c[j]>.45*c[0]: o.append(12*np.log2(sr/j/100))
    return np.array(o) if o else np.zeros(1)
