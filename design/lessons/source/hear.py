import json,re,difflib,os
os.chdir('/tmp/claude-0/s/018426793369/scratchpad/vl')
from faster_whisper import WhisperModel
m=WhisperModel('base.en',compute_type='int8',cpu_threads=3); w=[x for s in m.transcribe('lesson.mp4',word_timestamps=True,language='en')[0] for x in s.words]; n=lambda x:re.sub(r'[^a-z0-9]','',x.lower())
T=json.load(open('tl.json')); A=[(n(x),c['a']) for c in T['caps'] for x in c['t'].split()]; B=[n(x.word) for x in w]; M=difflib.SequenceMatcher(None,[a for a,_ in A],B,autojunk=False).get_matching_blocks()
k=sum(b.size for b in M); i=0; off=[]
for c in T['caps']:
    for b in M:
        if b.a<=i<b.a+b.size: off.append((round(w[b.b+i-b.a].start-c['a'],2),c['t'][:30]))
    i+=len(c['t'].split())
print('words matched',k,'of',len(A),'| caption start vs voice, worst:',sorted(off,key=lambda o:-abs(o[0]))[:5])
