import numpy as np,soundfile as sf; from kokoro_onnx import Kokoro; from pick0 import f0
M='/home/user/lemomo-ai/lemo-opuscar/core/tts/'; k=Kokoro(M+'kokoro-v1.0.onnx',M+'voices-v1.0.bin'); g=k.get_voice_style
T="Listen to me. Right now, somebody out there needs exactly what you can build. So stop waiting. Learn the skill. Do the work. And show them what you are made of."
for n,v in dict(adam=g('am_adam'),eric=g('am_eric'),mic=g('am_michael'),echo=g('am_echo'),liam=g('am_liam'),ony2=g('am_onyx'),adon=.55*g('am_adam')+.45*g('am_onyx'),ermi=.5*g('am_eric')+.5*g('am_michael')).items():
    x,sr=k.create(T,voice=v.astype(np.float32),speed=.97,lang='en-us'); sf.write(f'ref_{n}.wav',x,sr); p=f0(x,sr); print(n,round(len(x)/sr,1),f'{100*2**(np.median(p)/12):.0f}Hz spread {np.percentile(p,90)-np.percentile(p,10):.1f}')
