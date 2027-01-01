import numpy as np,soundfile as sf; from kokoro_onnx import Kokoro; from pick0 import f0
M='/home/user/lemomo-ai/lemo-opuscar/core/tts/'; k=Kokoro(M+'kokoro-v1.0.onnx',M+'voices-v1.0.bin'); g=k.get_voice_style
T="This is your moment! Stop waiting, and start building something real! Every single day you learn a new skill, you build it, and you prove it! Are you ready? Then let's go!"
for n,v in (('onyx',g('am_onyx')),('onfen',.65*g('am_onyx')+.35*g('am_fenrir')),('onmic',.6*g('am_onyx')+.4*g('am_michael')),('onadam',.6*g('am_onyx')+.4*g('am_adam'))):
    x,sr=k.create(T,voice=v.astype(np.float32),speed=1.0,lang='en-us'); sf.write(f'ref_{n}.wav',x,sr); p=f0(x,sr); print(n,round(len(x)/sr,1),f'{100*2**(np.median(p)/12):.0f}Hz spread {np.percentile(p,90)-np.percentile(p,10):.1f}')
