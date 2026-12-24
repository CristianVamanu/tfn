cd /tmp/claude-0/s/018426793369/scratchpad/promo; PY=/home/user/lemomo-ai/lemo-opuscar/.venv/bin/python
$PY - <<'E2'
import soundfile as sf,numpy as np
x,sr=sf.read('voice/earn/e2.wav'); y=x[int(.49*sr):].copy(); y[:240]*=np.linspace(0,1,240); sf.write('voice/final/14d.wav',y,sr)
E2
$PY audio.py
G=$(ffmpeg -i mix_raw.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print -13.5-($2)}'); ffmpeg -v error -y -i mix_raw.wav -af "volume=${G}dB,alimiter=limit=0.87:attack=3:release=60:level=false" mix.wav
ffmpeg -i mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|LRA|Peak):"; timeout 90 $PY hear.py 2>&1 | tail -1
ffmpeg -v error -y -i mix.wav -lavfi "showwavespic=s=1600x240:colors=lime" wave.png
