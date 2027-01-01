import json,numpy as np,soundfile as sf
# name, take, from word start, to word end (None = the edge), place in the film
C=[('01a','01_0',None,1.72,.68),('01b','01_0',1.72,None,2.10),('02','02_0',None,None,4.95),('03a','03_0',None,1.0,7.62),('03b','03_0',1.0,None,8.80),('04','04_0',None,None,10.98),('05a','05_0',None,1.35,12.90),('05b','05_0',1.35,None,14.52),('06','06_0',None,None,15.95),('07','07_0',.70,None,18.47),('08a','08_0',None,2.3,20.40),('08b','08_0',2.3,None,23.84),('09a','09_0',None,1.02,25.93),('09b','09_0',1.02,None,26.88),('10a','10_0',None,1.26,28.27),('10b','10_0',1.26,2.55,29.22),('10c','10_0',2.55,None,30.34),('11a','11_2',None,1.13,31.74),('11b','11_2',1.13,None,33.05),('12a','12_1',None,.66,35.95),('12b','12_1',.66,1.9,36.66),('12c','12_1',1.9,None,38.02),('14a','14_1',.38,.95,39.37),('14b','14_1',.8,1.6,40.01),('14c','14_1',1.6,2.45,40.67),('14d','14_1',2.45,None,41.33),('16','16b_1',None,None,43.42)]
V=[]
for n,f,a,b,at in C:
    x,sr=sf.read(f'../cb/o/fen_{f}.wav'); h=int(.01*sr); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); e=np.convolve(e,np.ones(3)/3,'same')
    def q(t): i=int(t*100); l=max(0,i-16); return (l+int(np.argmin(e[l:i+17])))*h
    i0=0 if a is None else q(a); i1=len(x) if b is None else q(b); y=x[i0:i1]; E=e[i0//h:i1//h]; on=np.where(E>.075*e.max())[0]; s=max(0,on[0]*h-int(.02*sr)); z=min(len(y),on[-1]*h+int(.045*sr)); y=y[s:z].copy()
    if n=='16':   # no hole between "network" and "dot net"
        g=int(2.31*sr)-i0-s; E=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); m=g//h; l=r=m
        while E[l-1]<.07*E.max(): l-=1
        while E[r+1]<.07*E.max(): r+=1
        print('hole before .net',(r-l)*10,'ms'); k=max(0,(r-l)-5); y=np.concatenate([y[:(l+2)*h],y[(l+2+k)*h:]])
    if n in ('01a','14a','14b','10b','16'):   # shorten long breaths inside the line
        E=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); lo=E<.075*E.max(); k=0; keep=np.ones(len(y),bool)
        while k<len(lo):
            j=k
            while j<len(lo) and lo[j]: j+=1
            if j-k>14 and k>0 and j<len(lo): keep[(k+7)*h:(j-5)*h]=False; print('  breath cut',n,(j-k-12)*10,'ms')
            k=max(j,k+1)
        y=y[keep]
    w=int(.006*sr); y[:w]*=np.linspace(0,1,w); w=int(.03*sr); y[-w:]*=np.linspace(1,0,w); sf.write(f'voice2/{n}.wav',y/np.abs(y).max()*.9,sr); V.append([n,at]); print(n,at,'->',round(at+len(y)/sr,2))
for (n,a),(m,b) in zip(V,V[1:]):
    d=len(sf.read(f'voice2/{n}.wav')[0])/24000
    if a+d>b: print('OVERLAP',n,m,round(a+d-b,2))
json.dump(V,open('vo2.json','w'))
