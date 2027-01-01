import json,sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,"../cb"); from pick0 import f0
END=(sys.argv[1],float(sys.argv[2])) if len(sys.argv)>2 else ("16_0",2.2)
DEEP=120   # the middle pitch of every line, in Hz
# name, take, from word start, to word end (None = the edge), place in the film
C=[('01a','01_0',None,1.70,.68),('01b','01_0',1.70,None,2.12),('02','02_0',None,None,4.95),('03a','03_0',None,1.54,7.58),('03b','03_0',1.54,None,8.94),('04','04_1',None,None,10.98),('05a','05_1',None,1.57,12.90),('05b','05_1',1.57,None,14.52),('06','06_1',None,None,15.95),('07','07_0',None,None,18.47),('08a','08_1',None,2.35,20.40),('08b','08_1',2.35,None,23.84),('09a','09_1',None,1.06,25.93),('09b','09_1',1.06,None,26.90),('10a','10_0',None,1.02,28.25),('10b','10_0',1.02,2.16,29.22),('10c','10_0',2.16,None,30.34),('11a','11_1',None,1.12,31.74),('11b','11_1',1.12,None,33.05),('12a','12_0',None,.86,35.93),('12b','12_0',.86,2.17,36.70),('12c','12_0',2.17,None,38.02),('14a','14_1',None,.6,39.37),('14b','14_1',.6,1.25,40.01),('14c','14_1',1.25,1.86,40.67),('14d','14_1',1.86,None,41.33),('16',END[0],None,None,43.42)]
V=[]
for n,f,a,b,at in C:
    x,sr=sf.read(f'../cb/o/onf_{f}.wav'); h=int(.01*sr); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); e=np.convolve(e,np.ones(3)/3,'same')
    def q(t): i=int(t*100); l=max(0,i-16); return (l+int(np.argmin(e[l:i+17])))*h
    i0=0 if a is None else q(a); i1=len(x) if b is None else q(b); y=x[i0:i1]; E=e[i0//h:i1//h]; on=np.where(E>.022*e.max())[0]; s=max(0,on[0]*h-int(.02*sr)); z=min(len(y),on[-1]*h+int(.09*sr)); y=y[s:z].copy()
    if n=='16':   # no hole between "network" and "dot net"
        g=int(END[1]*sr)-i0-s; E=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); m=g//h; l=r=m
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
    w=int(.006*sr); y[:w]*=np.linspace(0,1,w); w=int(.03*sr); y[-w:]*=np.linspace(1,0,w); sf.write(f'voice4/{n}.wav',y/np.abs(y).max()*.9,sr); p=100*2**(np.median(f0(y,sr))/12); st=float(np.clip(12*np.log2(DEEP/p),-2,2))
    if abs(st)>.3: subprocess.run(['ffmpeg','-v','error','-y','-i',f'voice4/{n}.wav','-af',f'rubberband=pitch={2**(st/12):.4f}:formant=preserved:pitchq=quality','-ar',str(sr),'voice4/t.wav'],check=True); subprocess.run(['mv','voice4/t.wav',f'voice4/{n}.wav'])
    print('   ',n,f'{p:.0f} Hz, moved {st:.1f}'); V.append([n,at]); print(n,at,'->',round(at+len(y)/sr,2))
for (n,a),(m,b) in zip(V,V[1:]):
    d=len(sf.read(f'voice4/{n}.wav')[0])/24000
    if a+d>b: print('OVERLAP',n,m,round(a+d-b,2))
json.dump(V,open('vo4.json','w'))
