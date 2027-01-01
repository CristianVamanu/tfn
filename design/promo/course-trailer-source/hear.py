import sys,re
src=open('/home/user/lemomo-ai/lemo-opuscar/core/tts/asr_check.py').read()
from faster_whisper import WhisperModel
m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=2)
s,_=m.transcribe('mix.wav',language='en'); print(' '.join(x.text.strip() for x in s))
