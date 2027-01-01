import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
M='/home/user/lemomo-ai/lemo-opuscar/core/tts/'; k=Kokoro(M+'kokoro-v1.0.onnx',M+'voices-v1.0.bin'); w=WhisperModel('base.en',compute_type='int8',cpu_threads=2)
L=json.load(open('lines.json'))
for i,(n,t,s) in enumerate(L):
    if i%2!=int(sys.argv[1]): continue
    x,sr=k.create(t,voice='am_michael',speed=s,lang='en-us'); e=np.abs(x)>.01; a,b=np.argmax(e),len(e)-np.argmax(e[::-1]); x=x[max(0,a-int(.02*sr)):b+int(.06*sr)]; sf.write(f'voice/{n}.wav',x,sr)
    W=[(q.word.strip(),round(q.start,2),round(q.end,2)) for g in w.transcribe(f'voice/{n}.wav',word_timestamps=True,language='en')[0] for q in g.words]; print(n,round(len(x)/sr,2),W,flush=True)
