import sys,json,torch,warnings,soundfile as sf; warnings.filterwarnings('ignore'); torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
m=ChatterboxTTS.from_local('m','cpu'); base=m.conds; T=json.load(open('lines.json'))['s'][0]
for a in sys.argv[1:]:
    n,r,ex,cfg=a.split(':'); torch.manual_seed(7)
    if r=='-': m.conds=base
    else: m.prepare_conditionals(r,exaggeration=float(ex))
    x=m.generate(T,exaggeration=float(ex),cfg_weight=float(cfg),temperature=.6)[0].numpy(); sf.write(f'o/samp_{n}.wav',x,m.sr); print('made',n,round(len(x)/m.sr,2),flush=True)
print('end')
