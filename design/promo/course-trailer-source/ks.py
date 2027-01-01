import json,numpy as np,soundfile as sf; from kokoro_onnx import Kokoro; from pick0 import f0
M='/home/user/lemomo-ai/lemo-opuscar/core/tts/'; k=Kokoro(M+'kokoro-v1.0.onnx',M+'voices-v1.0.bin'); g=k.get_voice_style; T=json.load(open('lines.json'))['s'][0]
for n,v,sp in (('konyx','am_onyx',1.0),('kadam','am_adam',1.0),('keric','am_eric',.95),('kecho','am_echo',1.0)):
    x,sr=k.create(T,voice=v,speed=sp,lang='en-us'); sf.write(f'o/samp_{n}.wav',x,sr); p=f0(x,sr); print(n,round(len(x)/sr,1),f'{100*2**(np.median(p)/12):.0f}Hz spread {np.percentile(p,90)-np.percentile(p,10):.1f}')
