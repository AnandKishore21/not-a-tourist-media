import numpy as np, subprocess, os, wave, sys
from PIL import Image, ImageFilter
W,H,FPS,D=1080,1920,30,12.0
P='/home/claude/posters/'
def music(path,bpm,prog,beat,pad_g,arp_div):
    sr=44100; n=int(D*sr); t=np.arange(n)/sr; bt=60/bpm; rg=np.random.default_rng(2)
    M=np.zeros((2,n))
    def put(a,st,g=1.0,pan=.5):
        s=int(st*sr)
        if s>=n: return
        e=min(n,s+len(a)); a=a[:e-s]; M[0,s:e]+=a*g*(1-pan)*1.4; M[1,s:e]+=a*g*pan*1.4
    kt=np.arange(int(.4*sr))/sr; kick=np.sin(2*np.pi*(48*kt+90*(1-np.exp(-30*kt))/30))*np.exp(-kt*9)
    nz=rg.standard_normal(int(.2*sr)); hat=np.diff(nz,prepend=0)*np.exp(-np.arange(len(nz))/sr*70)
    if beat:
        for i in range(int(D/bt)+1): put(kick,i*bt,.6); put(hat,i*bt+bt/2,.12,.6)
    seg=bt*4; 
    for i in range(int(D/seg)+2):
        r,c=prog[i%len(prog)]; T0=i*seg; ln=int(seg*sr)+int(.8*sr); tt=np.arange(ln)/sr
        env=np.minimum(1,tt/.7)*np.clip((seg+.8-tt)/.8,0,1)
        pad=sum(np.sin(2*np.pi*f*tt)*.5+np.sin(2*np.pi*f*2*tt)*.1 for f in c)*env*.05*pad_g
        put(pad,T0)
        put(np.sin(2*np.pi*r*tt)*env*.10,T0)
        step=seg/arp_div
        for j in range(arp_div):
            f=c[(j*2)%len(c)]*2; tl=np.arange(int(.6*sr))/sr
            put(np.sin(2*np.pi*f*tl)*np.exp(-tl*6)*.07,T0+j*step,1,.3+.4*(j%2))
    M*=.6/np.abs(M).max(); fade=np.minimum(1,t/.4)*np.clip((D-t)/1.2,0,1); M*=fade
    st=(M.T*32767).astype('<i2')
    with wave.open(path,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes())
CH={'am':[(110,[220,261.63,329.63,392]),(87.31,[174.61,220,261.63,329.63]),(130.81,[261.63,329.63,392,493.88]),(98,[196,246.94,293.66,392])],
    'pa':[(87.31,[174.61,220,261.63,329.63,392]),(130.81,[261.63,329.63,392,493.88]),(110,[220,261.63,329.63,392]),(98,[196,246.94,293.66,392])],
    'sw':[(73.42,[146.83,220,293.66,369.99]),(98,[196,246.94,293.66,392]),(110,[220,261.63,329.63,392]),(82.41,[164.81,246.94,329.63,392])]}
cfg={'amsterdam':(122,CH['am'],True,1.0,8),'paris':(76,CH['pa'],False,1.3,6),'swiss':(92,CH['sw'],True,1.2,8)}
for name,(bpm,prog,beat,pg,ad) in cfg.items():
    poster=Image.open(P+name+'.png').convert('RGB')
    bg=poster.resize((W,int(poster.height*H/poster.height*1.0)))  # placeholder
    s=max(W/poster.width,H/poster.height); bg=poster.resize((int(poster.width*s)+1,int(poster.height*s)+1)).crop((0,0,W,H)).filter(ImageFilter.GaussianBlur(40))
    bg=Image.eval(bg,lambda v:int(v*0.55))
    bgarr=np.array(bg)
    music(f'/home/claude/reels/{name}.wav',bpm,prog,beat,pg,ad)
    p=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'/home/claude/reels/{name}.wav',
        '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'/home/claude/reels/{name}.tmp.mp4'],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
    for i in range(int(D*FPS)):
        z=1.0+0.05*(i/(D*FPS)); fw=int(1080*z); fh=int(1350*z)
        fg=poster.resize((fw,fh),Image.BILINEAR)
        fr=bgarr.copy(); y0=(H-1350)//2; 
        cx=(fw-1080)//2; cy=(fh-1350)//2
        fr[y0:y0+1350,:]=np.array(fg.crop((cx,cy,cx+1080,cy+1350)))
        p.stdin.write(fr.tobytes())
    p.stdin.close()
    if p.wait()==0: os.rename(f'/home/claude/reels/{name}.tmp.mp4',f'/home/claude/reels/not_a_tourist_{name}_reel.mp4')
