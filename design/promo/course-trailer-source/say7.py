import json,sys,numpy as np,soundfile as sf; sys.path.insert(0,'../cb'); from pick0 import f0; from kokoro_onnx import Kokoro
M='/home/user/lemomo-ai/lemo-opuscar/core/tts/'; k=Kokoro(M+'kokoro-v1.0.onnx',M+'voices-v1.0.bin')
# name, words, place in the film, longest it may be
L=[('01a','Somewhere, right now,',.68,1.42),('01b','a customer is waiting for a reply.',2.12,2.5),('02','You could build the thing that answers.',4.95,2.3),('03a','A.I. automation.',7.60,1.25),('03b','From zero to first client.',8.90,1.85),('04','Start with an empty screen.',10.98,1.75),('05a','Build your first automation.',12.90,1.6),('05b','No code.',14.54,1.1),('06','Teach it to read, and decide.',15.95,2.2),('07','You stay in charge.',18.47,1.6),('08a','Then build an agent that talks to customers,',20.40,3.2),('08b','and books the visit.',23.84,1.7),('09a','Show your work.',25.93,.95),('09b','Build your name.',26.90,1.1),('10a','Find the business.',28.27,.97),('10b','Send the message.',29.27,.97),('10c','Make the call.',30.27,.95),('11a','Thirty-two videos.',31.74,1.28),('11b','Every build, on a real screen.',33.05,2.4),('12a','And at the end,',35.93,.72),('12b','one real project.',36.68,1.3),('12c','Yours.',38.02,1.0),('14a','Learn.',39.37,.62),('14b','Build.',40.01,.64),('14c','Prove.',40.67,.64),('14d','Earn.',41.33,.8),('16','Start today, at the Forge Network dot net.',43.42,3.4)]
V=[]
for n,t,at,mx in L:
    sp=1.0
    for _ in range(5):
        x,sr=k.create(t,voice='am_adam',speed=sp,lang='en-us'); h=int(.01*sr); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); on=np.where(e>.015*e.max())[0]; y=x[max(0,on[0]*h-int(.015*sr)):min(len(x),on[-1]*h+int(.06*sr))].copy(); d=len(y)/sr
        if d<=mx or sp>=1.25: break
        sp=min(1.25,sp*max(1.03,d/mx))
    w=int(.005*sr); y[:w]*=np.linspace(0,1,w); w=int(.025*sr); y[-w:]*=np.linspace(1,0,w); y=y/abs(y).max()*.9; sf.write(f'voice5/{n}.wav',y,sr); V.append([n,at])
    print(n,f'{at:.2f}->{at+d:.2f} speed {sp:.2f} {100*2**(np.median(f0(y,sr))/12):.0f}Hz','LONG' if d>mx else '')
json.dump(V,open('vo5.json','w'))
