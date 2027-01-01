cd /tmp/claude-0/s/018426793369/scratchpad/tr2; m=$1; PY=/home/user/lemomo-ai/lemo-opuscar/.venv/bin/python
$PY audio.py $m vo4.json voice4 >/dev/null; G=$(ffmpeg -i mix_${m}_raw.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print -14-($2)}'); ffmpeg -v error -y -i mix_${m}_raw.wav -af "volume=${G}dB,alimiter=limit=0.87:attack=3:release=60:level=false" mix_$m.wav; $PY -c "
from faster_whisper import WhisperModel
w=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2); print('$m:',' '.join(x.text.strip() for x in w.transcribe('mix_$m.wav',language='en')[0]))"
