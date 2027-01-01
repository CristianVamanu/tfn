# output timeline: list of segments {id,out,len,src,kind}, captions, clicks
import json,os
os.chdir('/tmp/claude-0/s/018426793369/scratchpad/vl'); L=json.load(open('script.json')); D=json.load(open('dur.json')); W=json.load(open('words.json')); E=json.load(open('ev.json'))
B={e['id']:e['t'] for e in E if e['k']=='beat'}; N={e['id']:e['t'] for e in E if e['k']=='end'}
t=0.7; segs=[]; 
for id,_ in L:
    k=id[0]
    if k in 'af': ln=D[id]+{'a1':.5,'a2':.5,'a3':.6,'f1':.6,'f2':.9,'f3':1.9}[id]; segs.append(dict(id=id,out=t,len=ln,kind='intro' if k=='a' else 'outro'))
    else: ln=N[id]-B[id]; segs.append(dict(id=id,out=t,len=ln,src=B[id],kind='rec'))
    t+=ln
segs[0]['out']=0; segs[0]['len']+=.7; segs[0]['lead']=.7
caps=[]
for s in segs:
    o=s['out']+s.get('lead',0); w=W[s['id']]; J=lambda g:' '.join(y[0] for y in g); sen=[]; cur=[]
    for x in w:
        cur.append(x)
        if x[0][-1] in '.?!': sen.append(cur); cur=[]
    if cur: sen.append(cur)
    parts=[]
    for g in sen:
        if len(J(g))>62:
            best=min(range(3,len(g)-2),key=lambda i:abs(len(J(g[:i]))-len(J(g))/2)-(14 if g[i-1][0][-1] in ',:' else 0)); parts+=[g[:best],g[best:]]
        else: parts.append(g)
    groups=[]
    for g in parts:
        if groups and len(J(groups[-1]+g))<=50 and (len(J(g))<24 or len(J(groups[-1]))<16): groups[-1]=groups[-1]+g
        else: groups.append(g)
    for j,g in enumerate(groups):
        a=o+g[0][1]-.05 if j else o; b=o+groups[j+1][0][1]-.05 if j+1<len(groups) else min(o+g[-1][2]+.55,s['out']+s['len'])
        caps.append(dict(a=round(max(0,a),2),b=round(b,2),t=' '.join(y[0] for y in g)))
clicks=[]
for e in E:
    if e['k']=='click':
        for s in segs:
            if s['kind']=='rec' and s['src']<=e['t']<s['src']+s['len']: clicks.append(round(s['out']+e['t']-s['src'],3))
json.dump(dict(segs=segs,caps=caps,clicks=clicks,total=round(t,2)),open('tl.json','w'),indent=0)
ts=lambda x:'%02d:%02d:%06.3f'%(x//3600,x%3600//60,x%60)
open('lesson.vtt','w').write('WEBVTT\n\n'+'\n'.join(f"{ts(c['a'])} --> {ts(c['b'])}\n{c['t']}\n" for c in caps))
print('total',round(t,1),'caps',len(caps),'longest',max(len(c['t']) for c in caps),'clicks',len(clicks)); print('\n'.join(f"{c['a']:.1f} {c['t']}" for c in caps))
