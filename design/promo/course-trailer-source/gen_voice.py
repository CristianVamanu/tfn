import sys,json,torch,warnings,numpy as np,soundfile as sf,time; warnings.filterwarnings('ignore'); torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
w,n,tag,ref,ex,cfg=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],float(sys.argv[5]),float(sys.argv[6]); keys=sys.argv[7].split(',') if len(sys.argv)>7 else None; takes=[int(x) for x in (sys.argv[8] if len(sys.argv)>8 else '0,1').split(',')]
m=ChatterboxTTS.from_local('m','cpu'); m.prepare_conditionals(ref,exaggeration=ex); L=json.load(open('lines.json')); J=[(k,t) for t in takes for k in (keys or L)]
for i,(k,t) in enumerate(J):
    if i%n!=w: continue
    a=time.time(); torch.manual_seed(100*t+7); x=m.generate(L[k][0],exaggeration=ex,cfg_weight=cfg,temperature=.75)[0].numpy(); sf.write(f'o/{tag}_{k}_{t}.wav',x,m.sr); print(tag,k,t,round(len(x)/m.sr,2),'s in',round(time.time()-a),flush=True)
print('end')
