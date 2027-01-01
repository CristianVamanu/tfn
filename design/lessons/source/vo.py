import json,sys,os,numpy as np,soundfile as sf
os.chdir('/tmp/claude-0/s/018426793369/scratchpad/vl'); os.makedirs('vo',exist_ok=True)
from kokoro_onnx import Kokoro
k=Kokoro('/home/user/lemomo-ai/lemo-opuscar/core/tts/kokoro-v1.0.onnx','/home/user/lemomo-ai/lemo-opuscar/core/tts/voices-v1.0.bin')
L=json.load(open('script.json')); n,m=int(sys.argv[1]),int(sys.argv[2])
for i,(id,t) in enumerate(L):
    if i%m!=n: continue
    x,sr=k.create(t.replace('n8n','N eight N'),voice='am_michael',speed=0.97,lang='en-us'); e=np.abs(x)>0.01; a,b=np.argmax(e),len(e)-np.argmax(e[::-1]); x=x[max(0,a-int(.03*sr)):b+int(.08*sr)]; sf.write(f'vo/{id}.wav',x,sr)
