import json,sys,os,re,difflib
os.chdir('/tmp/claude-0/s/018426793369/scratchpad/vl')
from faster_whisper import WhisperModel
m=WhisperModel('base.en',compute_type='int8',cpu_threads=3); L=json.load(open('script.json')); D=json.load(open('dur.json')); out={}; n=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
for id,t in L:
    seg,_=m.transcribe(f'vo/{id}.wav',word_timestamps=True,language='en'); hw=[w for s in seg for w in s.words]; print(id,' '.join(w.word.strip() for w in hw),flush=True)
    W=t.split(); st=[None]*len(W)
    for b in difflib.SequenceMatcher(None,[n(w) for w in W],[n(w.word) for w in hw],autojunk=False).get_matching_blocks():
        for k in range(b.size): st[b.a+k]=(hw[b.b+k].start,hw[b.b+k].end)
    tot=sum(len(w)+1 for w in W); c=0
    for i,w in enumerate(W):
        if st[i] is None: st[i]=(D[id]*c/tot,D[id]*(c+len(w))/tot)
        c+=len(w)+1
    out[id]=[[w,round(a,2),round(b,2)] for w,(a,b) in zip(W,st)]
json.dump(out,open('words.json','w'))
