import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin')
lines=[
"Are you interested in travelling Europe... the way it's meant to be seen?",
"This is Not A Tourist. Experience Europe. Don't just visit it.",
"Fully flexible planning. You design every day, and change it, anytime.",
"A very closed group. Maximum five guests. No strangers. No crowded coaches.",
"One experienced Europe guide, who drives, and looks after you, all twelve days.",
"Twelve days. Seven countries. Local food, hidden corners, and real mountain adventure.",
"Not a bus tour. Not a checklist. A small, private journey, that is truly yours.",
"Your Europe. Your pace. Seats are limited. Message us to join.",
]
out=[]
for i,l in enumerate(lines):
    s,sr=k.create(l,voice='bm_george',speed=1.1,lang='en-gb')
    s=np.trim_zeros(s,'fb') if False else s
    # trim silence
    a=np.abs(s); idx=np.where(a>0.01)[0]; s=s[idx[0]:idx[-1]+1]
    sf.write(f'vo_{i}.wav',s,sr); out.append(len(s)/sr); print(i,round(len(s)/sr,2))
json.dump(out,open('vo.json','w'))
