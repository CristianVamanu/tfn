import json,numpy as np,soundfile as sf; from w4 import asr,k
x,sr=sf.read('w4_1.wav'); h=int(.01*sr); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); e/=e.max(); c=32+int(np.argmin(np.convolve(e,np.ones(2)/2,'same')[32:62])); print('learn|build at',c/100,round(e[c],3)); P=[('14a',0,c),('14b',c,86),('14c',86,138),('14d',138,len(e))]
def save(n,y):
    E=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); on=np.where(E>.015*E.max())[0]; y=y[max(0,on[0]*h-int(.01*sr)):min(len(y),on[-1]*h+int(.05*sr))].copy(); w=int(.005*sr); y[:w]*=np.linspace(0,1,w); w=int(.02*sr); y[-w:]*=np.linspace(1,0,w); y=y/abs(y).max()*.9; sf.write(f'voice5/{n}.wav',y,sr); return y
for n,a,b in P: y=save(n,x[a*h:b*h]); print(n,round(len(y)/sr,2),asr(y))
for sp in (1.0,1.06,1.12):
    y,_=k.create('And at the end, one real project.',voice='am_adam',speed=sp,lang='en-us'); y=save('12a',y); print('12',sp,round(len(y)/sr,2))
    if len(y)/sr<=2.04: break
V=[v for v in json.load(open('vo5.json')) if v[0]!='12b']; json.dump(V,open('vo5.json','w'))
