import json,sys,os,subprocess,bisect,numpy as np,cv2
cv2.setNumThreads(1); os.chdir('/tmp/claude-0/s/018426793369/scratchpad/vl')
T=json.load(open('tl.json')); E=json.load(open('ev.json')); FPS=30; X0,Y0,WW,WH=112,24,1696,954
FR={l:sorted([(e['t'],e['name']) for e in E if e['k']=='frame' and e['layer']==l]) for l in('main','pop')}; FT={l:[x[0] for x in FR[l]] for l in FR}
CUR=[(e['t'],e['x'],e['y'],e['layer']) for e in E if e['k']=='cur']; CT=[c[0] for c in CUR]; CAM=[(e['t'],e['x'],e['y'],e['z']) for e in E if e['k']=='cam']; BT=[(e['t'],e['id']) for e in E if e['k']=='beat']; OV={'d4':(480,385,1.35)}; CAM=[(c[0],*OV.get(([b for t,b in BT if t<=c[0]] or [''])[-1],c[1:])) for c in CAM]; CMT=[c[0] for c in CAM]; POP=[(e['t'],e['on']) for e in E if e['k']=='pop']; PT=[c[0] for c in POP]; CL=[(e['t'],e['x'],e['y'],e['layer']) for e in E if e['k']=='click']
segs=T['segs']; N=int(T['total']*FPS); st=[s['out'] for s in segs]
def srct(t):
    s=segs[max(0,bisect.bisect_right(st,t)-1)]; return s,(s['src']+min(t-s['out'],s['len']) if s['kind']=='rec' else None)
# smooth camera and popup over the whole film, so every worker sees the same movement
cam=np.zeros((N,3)); pp=np.zeros(N); c=np.array([640,360,1.]); v=np.zeros(3); p=0.; om=6.2; first=True
for n in range(N):
    s,u=srct(n/FPS)
    if u is None: c=np.array([640,360,1.]);v[:]=0;p=0;cam[n]=c;continue
    i=bisect.bisect_right(CMT,u+.15)-1; g=np.array(CAM[i][1:] if i>=0 else (640,360,1.)); dt=1/FPS
    for _ in range(4): a=om*om*(g-c)-2*om*v; v+=a*dt/4; c=c+v*dt/4
    j=bisect.bisect_right(PT,u)-1; on=POP[j][1] if j>=0 else 0; p+=(on-p)*(1-np.exp(-dt*13)); cam[n]=c; pp[n]=p
rgba=lambda f:cv2.imread(f,cv2.IMREAD_UNCHANGED)
plate=cv2.imread('ov/plate.png'); CAPS=[rgba(f'ov/c{i}.png') for i in range(len(T['caps']))]; CH=[rgba(f'ov/ch{i}.png') for i in range(4)]
def over(im,o,x,y,a=1):
    h,w=o.shape[:2]; A=o[:,:,3:].astype(np.float32)/255*a; R=im[y:y+h,x:x+w]; im[y:y+h,x:x+w]=(R*(1-A)+o[:,:,:3]*A).astype(np.uint8)
def rmask(w,h,r):
    m=np.zeros((h*2,w*2),np.uint8); cv2.rectangle(m,(r*2,0),(w*2-r*2,h*2),255,-1); cv2.rectangle(m,(0,r*2),(w*2,h*2-r*2),255,-1)
    for x in(r*2,w*2-r*2-1):
        for y in(r*2,h*2-r*2-1): cv2.circle(m,(x,y),r*2,255,-1)
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)[:,:,None].astype(np.float32)/255
WM=rmask(WW,WH,20); PW,PH=1290,849; PM=rmask(PW,PH,18); ARW=np.array([[0,0],[0,17],[4.2,13.2],[7,19.6],[9.8,18.4],[7.1,12.1],[12.6,12.1]])*2.35
cache={}
def load(l,t):
    i=max(0,bisect.bisect_right(FT[l],t)-1); f=FR[l][i][1]
    if cache.get(l,(None,))[0]!=f: cache[l]=(f,cv2.imread(f))
    return cache[l][1]
def arrow(im,x,y,sc=1):
    P=((ARW*sc+[x,y])*16).astype(np.int32); cv2.fillPoly(im,[P+48],(0,0,0),cv2.LINE_AA,4); cv2.fillPoly(im,[P],(255,255,255),cv2.LINE_AA,4); cv2.polylines(im,[P],True,(20,20,20),3,cv2.LINE_AA,4)
def ring(im,x,y,q):
    if not(0<=q<1): return
    r=int(14+46*(1-(1-q)**3)); o=im.copy(); cv2.circle(o,(int(x),int(y)),r,(0,255,183),-1,cv2.LINE_AA); cv2.addWeighted(o,.28*(1-q),im,1-.28*(1-q),0,im); o=im.copy(); cv2.circle(o,(int(x),int(y)),r,(0,255,183),4,cv2.LINE_AA); cv2.addWeighted(o,1-q,im,q,0,im)
def frame(n):
    t=n/FPS; s,u=srct(t); ci=next((i for i,c in enumerate(T['caps']) if c['a']<=t<c['b']),None)
    if u is None:
        im=cv2.imread(f'sc/{n}.jpg'); 
        if im is None: im=cv2.imread(f'sc/{n-1}.jpg')
    else:
        im=plate.copy(); src=load('main',u); H,W=src.shape[:2]; cx,cy,z=cam[n]; z=max(1,z); hw,hh=640/z,360/z; cx=min(max(cx,hw),1280-hw); cy=min(max(cy,hh),720-hh); k=WW/(2*hw); q=k*1280/W
        M=np.float32([[q,0,-(cx-hw)*k],[0,q,-(cy-hh)*k]]); win=cv2.warpAffine(src,M,(WW,WH),flags=cv2.INTER_AREA if q<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        ki=bisect.bisect_right(CT,u)-1; cu=CUR[ki] if ki>=0 else None; P=pp[n]
        def marks(img,l,f):
            for ct,x,y,cl in CL:
                if cl==l and 0<=u-ct<.5: ring(img,*f(x,y),(u-ct)/.5)
            if cu and cu[3]==l: arrow(img,*f(cu[1],cu[2]))
        if P<.5: marks(win,'main',lambda x,y:((x-cx+hw)*k,(y-cy+hh)*k))
        if P>.01:
            win=(win*(1-.55*P)).astype(np.uint8); ps=load('pop',u); h=int(ps.shape[1]*500/760); pi=cv2.resize(ps[:h],(PW,PH),interpolation=cv2.INTER_AREA if ps.shape[1]>PW else cv2.INTER_CUBIC); kk=PW/760; marks(pi,'pop',lambda x,y:(x*kk,y*kk))
            sc=.93+.07*P; w2,h2=int(PW*sc),int(PH*sc); pi=cv2.resize(pi,(w2,h2),interpolation=cv2.INTER_AREA); m=cv2.resize(PM,(w2,h2))[:,:,None]*P; x,y=(WW-w2)//2,(WH-h2)//2; R=win[y:y+h2,x:x+w2]; win[y:y+h2,x:x+w2]=(R*(1-m)+pi*m).astype(np.uint8)
        R=im[Y0:Y0+WH,X0:X0+WW]; im[Y0:Y0+WH,X0:X0+WW]=(R*(1-WM)+win*WM).astype(np.uint8); i='bcde'.index(s['id'][0]); over(im,CH[i],100,984)
        d=min(t-segs[3]['out'],segs[-3]['out']-t)
        if d<.3: im=(im*max(0,d/.3)+np.array([8,13,11])*(1-max(0,d/.3))).astype(np.uint8)
    if ci is not None: c=T['caps'][ci]; over(im,CAPS[ci],400,984,min(1,(t-c['a'])/.12+.15))
    cv2.rectangle(im,(0,1074),(int(1920*n/N),1080),(0,255,183),-1); return im
if sys.argv[1]=='stills':
    q=[float(x) for x in sys.argv[2:]]; A=np.zeros((540*((len(q)+1)//2),1920,3),np.uint8)
    for i,t in enumerate(q): A[(i//2)*540:(i//2+1)*540,(i%2)*960:(i%2+1)*960]=cv2.resize(frame(int(t*FPS)),(960,540),interpolation=cv2.INTER_AREA)
    cv2.imwrite('s.png',A)
else:
    i,k=int(sys.argv[1]),int(sys.argv[2]); a,b=N*i//k,N*(i+1)//k
    f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','1',f'part{i:02d}.mp4'],stdin=subprocess.PIPE)
    for n in range(a,b): f.stdin.write(frame(n).tobytes())
    f.stdin.close(); f.wait(); print('part',i,b-a,flush=True)
