import numpy as np, math, sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json
W,H,FPS=1080,1920,30
VD=json.load(open('/home/claude/vid/vo.json'))
B=[0.0]
for d in VD: B.append(B[-1]+max(3.2,d+0.25+0.5))
D=B[-1]
VS=[B[i]+0.25 for i in range(len(VD))]
SERIF='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-SemiBoldItalic.ttf'
FD='/usr/share/fonts/truetype/google-fonts/'
BOLD,MED,LIGHT='Poppins-Bold.ttf','Poppins-Medium.ttf','Poppins-Light.ttf'
SAND=(243,235,221); ORANGE=(240,140,84); FOREST=(26,46,26)
_fc={}
def F(n,s):
    k=(n,s)
    if k not in _fc: _fc[k]=ImageFont.truetype(n if n.startswith('/') else FD+n,s)
    return _fc[k]
def lw(t,f,tr): return sum(f.getlength(c) for c in t)+tr*(len(t)-1) if tr else f.getlength(t)
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def eob(x):
    x=min(1,max(0,x)); c1=1.70158; c3=c1+1; return 1+c3*(x-1)**3+c1*(x-1)**2
def eout(x): x=min(1,max(0,x)); return 1-(1-x)**3

def make_layer(lines,maxw=920,gap=1.22,pad=50):
    items=[]
    for (t,fn,s,c,tr) in lines:
        f=F(fn,s); w=lw(t,f,tr)
        if w>maxw: s=int(s*maxw/w); f=F(fn,s); w=lw(t,f,tr)
        items.append((t,f,s,c,tr,w))
    hh=int(sum(i[2]*gap for i in items))+2*pad
    img=Image.new('RGBA',(W,hh),(0,0,0,0)); sh=Image.new('L',(W,hh),0)
    d=ImageDraw.Draw(img); ds=ImageDraw.Draw(sh); y=pad
    for (t,f,s,c,tr,w) in items:
        x=(W-w)/2
        if tr:
            for ch in t:
                d.text((x,y),ch,font=f,fill=c+(255,)); ds.text((x,y+5),ch,font=f,fill=255); x+=f.getlength(ch)+tr
        else:
            d.text((x,y),t,font=f,fill=c+(255,)); ds.text((x,y+5),t,font=f,fill=255)
        y+=s*gap
    sh=sh.filter(ImageFilter.GaussianBlur(11)).point(lambda v:int(v*0.6))
    base=Image.new('RGBA',(W,hh),(0,0,0,0)); base.putalpha(sh)
    return np.array(Image.alpha_composite(base,img)),hh

def card(title,bullets,fill,tcol,bcol,dot,h,bold_title):
    w=880; img=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.rounded_rectangle((0,0,w-1,h-1),radius=36,fill=fill)
    d.text((48,34),title,font=F(BOLD if bold_title else MED,42),fill=tcol)
    y=118
    for b in bullets:
        d.ellipse((50,y+16,70,y+36),fill=dot); d.text((92,y),b,font=F(MED,40),fill=bcol); y+=70
    return np.array(img)

els=[]  # dict(arr,x,y,t0,t1,out,slide,pulse)
def add(arr,x,yc,t0,t1,out=0.4,slide=50,pulse=False):
    els.append(dict(arr=arr,x=x,y=int(yc-arr.shape[0]/2),t0=t0,t1=t1,out=out,slide=slide,pulse=pulse))
def text(lines,yc,t0,t1,**k):
    arr,hh=make_layer(lines); add(arr,0,yc,t0,t1,**k); return hh
def scene(eb,big,sub,i,offs,yc=800):
    v=VS[i]; t1=B[i+1]
    text([(eb,MED,34,ORANGE,6)],yc-300,v+offs[0],t1)
    hh=text([(big[0],BOLD,104,SAND,0),(big[1],SERIF,138,ORANGE,0)],yc,v+offs[1],t1)
    text([(l,'Poppins-Regular.ttf',44,SAND,0) for l in sub],yc+hh/2+95,v+offs[2],t1)
# S1
v=VS[0]; t1=B[1]
text([("Are you interested in",'Poppins-Regular.ttf',54,SAND,0)],640,v,t1)
text([("travelling Europe",BOLD,92,SAND,0)],770,v+0.9,t1)
text([("the way it's meant",'Poppins-Regular.ttf',58,SAND,0)],930,v+1.9,t1)
text([("to be seen?",SERIF,160,ORANGE,0)],1070,v+2.5,t1)
# S2
v=VS[1]; t1=B[2]
text([("NOT A",MED,66,ORANGE,18),("TOURIST",BOLD,156,SAND,0)],740,v,t1,slide=30)
text([("Experience Europe.",'Poppins-Regular.ttf',46,SAND,0),("Don't just visit it.",SERIF,64,ORANGE,0)],1130,v+1.7,t1)
scene("FULLY FLEXIBLE PLANNING",["You design","every day."],["We plan it together. Change","the plan anytime, even mid-trip."],2,(0,1.3,2.7))
scene("A VERY CLOSED GROUP",["Max 4–5","guests."],["Private trips. No strangers,","no crowded coaches."],3,(0,1.4,3.0))
scene("YOUR HOST",["Experienced","Europe guide."],["One person drives, guides and","looks after you, all 12 days."],4,(0,0.2,2.6))
scene("THE TRIP",["12 days,","7 countries."],["Local food, hidden corners,","real mountain adventure."],5,(0,0.1,2.7))
# S7
v=VS[6]; t1=B[7]
text([("What makes it different",BOLD,56,SAND,0)],470,v,t1)
add(card("Regular group tour",["Big groups","Fixed schedule","Tick-box sights"],(18,28,20,170),(215,215,205),(200,200,190),(150,150,140),340,False),100,830,v+0.9,t1)
add(card("Not A Tourist",["4–5 guests","Your own schedule","Authentic, local moments"],ORANGE+(255,),FOREST,FOREST,FOREST,340,True),100,1230,v+2.7,t1)
# S8
v=VS[7]; t1=B[8]
text([("Your Europe.",BOLD,112,SAND,0),("Your pace.",SERIF,160,ORANGE,0)],720,v,t1,out=0)
text([("Seats are limited.",'Poppins-Regular.ttf',46,SAND,0)],1010,v+1.9,t1,out=0)
btn=Image.new('RGBA',(760,128),(0,0,0,0)); bd=ImageDraw.Draw(btn)
bd.rounded_rectangle((0,0,759,127),radius=64,fill=ORANGE+(255,)); f=F(BOLD,46); s_="Message us to join"
bd.text(((760-f.getlength(s_))/2,30),s_,font=f,fill=FOREST+(255,))
add(np.array(btn),160,1200,v+2.6,t1,out=0,pulse=True)
# watermark
text([("NOT A TOURIST",MED,30,SAND,10)],300,B[2]+0.3,B[8],out=0,slide=0)

# background
SP=2160
def ridge(base,amp,seed,ks):
    r=np.random.default_rng(seed); x=np.arange(SP); h=np.zeros(SP)
    for k,a in ks: h+=a*amp*np.sin(2*np.pi*k*x/SP+r.uniform(0,6.28))
    return (base+h).astype(np.int32)
LAY=[(ridge(1060,48,1,[(2,1),(5,.6),(11,.35),(23,.18)]),(120,160,150),0.55,14),
     (ridge(1240,50,2,[(3,1),(7,.55),(15,.3),(31,.15)]),(80,120,105),0.35,26),
     (ridge(1420,45,3,[(2,1),(6,.5),(13,.3),(29,.15)]),(48,82,60),0.15,42),
     (ridge(1600,40,4,[(3,1),(8,.5),(17,.3),(37,.14)]),(22,42,28),0.0,64)]
KT=B
KC=[((14,40,44),(84,130,118)),((22,48,40),(150,150,110)),((30,58,46),(226,158,96)),((24,46,62),(236,186,120)),
    ((34,52,48),(240,170,100)),((30,44,70),(232,131,74)),((22,36,52),(200,120,90)),((16,38,34),(240,196,130)),((14,32,24),(246,205,140))]
def sky_cols(t):
    for i in range(len(KT)-1):
        if t<=KT[i+1]:
            u=ease((t-KT[i])/(KT[i+1]-KT[i])); a,b=KC[i],KC[i+1]
            return tuple(np.array(a[j])*(1-u)+np.array(b[j])*u for j in (0,1))
    return KC[-1]
yy=np.arange(H)
g=np.clip((yy-450)/850,0,1)**1.4
xx=np.arange(W)[None,:]; yg=yy[:,None]
glow=np.exp(-(((xx-540)**2)/(2*380**2)+((yg-1130)**2)/(2*300**2))).astype(np.float32)*0.55
dark=np.ones(H,np.float32)
band=np.exp(-((yy-860)/520.0)**2); dark=1-0.34*band
rng=np.random.default_rng(5)
PX=rng.uniform(0,W,48); PY=rng.uniform(0,H,48); PS=rng.uniform(50,130,48); PF=rng.uniform(.3,.9,48); PP=rng.uniform(0,6.28,48)
def frame(t):
    top,hor=sky_cols(t)
    col=(np.array(top)[None,:]*(1-g[:,None])+np.array(hor)[None,:]*g[:,None]).astype(np.float32)
    fr=np.empty((H,W,3),np.float32); fr[:]=col[:,None,:]
    fr+=glow[...,None]*(np.array(ORANGE,np.float32)-fr)*0.8
    for (h,c,haze,sp) in LAY:
        tp=np.roll(h,-int(sp*t))[:W]; y0=int(tp.min()); 
        cc=np.array(c)*(1-haze)+np.array(hor)*haze
        m=(yg[y0:]>=tp[None,:]); sub=fr[y0:]; sub[m]=cc
    fr*=dark[:,None,None]
    fr=fr.astype(np.uint8)
    for i in range(48):
        px=int(PX[i]+25*math.sin(t*PF[i]+PP[i]))%(W-4); py=int(PY[i]-PS[i]*t)%(H-4)
        if py<1500:
            fr[py:py+4,px:px+4]=(fr[py:py+4,px:px+4]*0.45+np.array([255,230,190])*0.55).astype(np.uint8)
    # brand bar
    if VS[1]+0.9<t<B[2]-0.3:
        w=int(380*eout((t-VS[1]-0.9)/0.6)); a=1-ease((t-(B[2]-0.7))/0.4)
        if w>0:
            x0=540-w//2; r=fr[1000:1010,x0:x0+w].astype(np.float32); fr[1000:1010,x0:x0+w]=(r*(1-a)+np.array(ORANGE)*a).astype(np.uint8)
    for b_ in B[1:-1]:
        u=(t-(b_-0.2))/0.5
        if 0<u<1:
            cx=-150+(W+300)*ease(u)
            x0=int(max(0,cx-130)); x1=int(min(W,cx+130))
            if x1>x0:
                al=(0.5*(1-np.abs(np.arange(x0,x1)-cx)/130)).astype(np.float32)[None,:,None]
                r=fr[:,x0:x1].astype(np.float32); fr[:,x0:x1]=(r*(1-al)+np.array(ORANGE,np.float32)*al).astype(np.uint8)
    for e in els:
        if t<e['t0'] or t>e['t1']: continue
        a=ease((t-e['t0'])/0.35)
        if e['out']: a*=1-ease((t-(e['t1']-e['out']))/e['out'])
        if e['pulse']: a*=0.88+0.12*math.sin(t*5)
        if a<=0.003: continue
        dy=int(e['slide']*1.3*(1-eob((t-e['t0'])/0.55)))
        if e['out']: dy-=int(18*ease((t-(e['t1']-e['out']))/e['out']))
        arr=e['arr']; h,w=arr.shape[:2]; y=e['y']+dy; x=e['x']
        y0=max(0,y); y1=min(H,y+h)
        if y1<=y0: continue
        sub=arr[y0-y:y1-y]; al=sub[...,3:4].astype(np.float32)/255*a
        reg=fr[y0:y1,x:x+w].astype(np.float32)
        fr[y0:y1,x:x+w]=(reg*(1-al)+sub[...,:3]*al).astype(np.uint8)
    return fr

def audio(path):
    import wave
    sr=44100; n=int(D*sr); t=np.arange(n)/sr; rg=np.random.default_rng(3)
    bpm=118; bt=60/bpm
    M=np.zeros((2,n))
    def put(arr,st,g=1.0,pan=0.5):
        st=int(st*sr)
        if st>=n: return
        e=min(n,st+len(arr)); arr=arr[:e-st]; M[0,st:e]+=arr*g*(1-pan)*1.4; M[1,st:e]+=arr*g*pan*1.4
    kt=np.arange(int(0.4*sr))/sr
    kick=np.sin(2*np.pi*(48*kt+90*(1-np.exp(-30*kt))/30))*np.exp(-kt*9)
    nz=rg.standard_normal(int(0.2*sr)); hat=np.diff(nz,prepend=0)*np.exp(-np.arange(len(nz))/sr*70)
    clap=np.convolve(rg.standard_normal(int(0.25*sr)),np.ones(6)/6,'same')*np.exp(-np.arange(int(0.25*sr))/sr*20)
    nb=int(D/bt)+2
    for i in range(nb):
        T=i*bt
        put(kick,T,0.75); put(hat,T+bt/2,0.16,0.6)
        if i%4 in (1,3): put(clap,T,0.18)
    ch=[(110,[220,261.63,329.63,392]),(87.31,[174.61,220,261.63,329.63]),(130.81,[261.63,329.63,392,493.88]),(98,[196,246.94,293.66,392])]
    for i in range(int(D/(bt*8))+2):
        r,c=ch[i%4]; T0=i*bt*8; ln=int(bt*8*sr)+int(0.6*sr); tt=np.arange(ln)/sr
        env=np.minimum(1,tt/0.5)*np.clip((bt*8+0.6-tt)/0.6,0,1)
        pad=sum(np.sin(2*np.pi*f*tt)*0.5+np.sin(2*np.pi*f*2*tt)*0.1 for f in c)*env*0.045
        put(pad,T0,1.0,0.5)
        for j in range(16):
            st=T0+j*bt/2; tl=np.arange(int(0.45*sr))/sr
            put(np.sin(2*np.pi*r/2*tl)*np.exp(-tl*5)*0.30*(1.0 if j%2==0 else 0.6),st,1.0,0.5)
        for j in range(32):
            st=T0+j*bt/4; f=c[(j*3)%4]*2; tl=np.arange(int(0.25*sr))/sr
            put(np.sin(2*np.pi*f*tl)*np.exp(-tl*14)*0.06,st,1.0,0.25+0.5*((j%4)/3))
    for b_ in B[1:-1]:
        ln=int(0.6*sr); z=np.convolve(rg.standard_normal(ln),np.ones(40)/40,'same')*np.sin(np.linspace(0,np.pi/2,ln))**2
        put(z*0.9,b_-0.45,0.35)
    # duck
    mask=np.zeros(n)
    VO=np.zeros(n)
    for i,d in enumerate(VD):
        w=wave.open(f'/home/claude/vid/vo_{i}.wav') if False else None
        import soundfile as sf
        x,srv=sf.read(f'/home/claude/vid/vo_{i}.wav'); x=np.interp(np.arange(int(len(x)*sr/srv))/sr*srv,np.arange(len(x)),x)
        st=int(VS[i]*sr); e=min(n,st+len(x)); VO[st:e]+=x[:e-st]; mask[st:e]=1
    k=np.ones(int(0.25*sr))/int(0.25*sr); mask=np.convolve(mask,k,'same')
    M*= (1-0.62*mask)[None,:]
    M*=0.55/np.abs(M).max()
    VO*=0.95/np.abs(VO).max()
    fade=np.minimum(1,t/0.4)*np.clip((D-t)/1.3,0,1)
    out=np.tanh((M+VO[None,:]*1.0)*1.1)*fade[None,:]
    out*=0.92/np.abs(out).max()
    st=(out.T*32767).astype('<i2')
    with wave.open(path,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes())

if __name__=='__main__':
    if sys.argv[1]=='test':
        for t in map(float,sys.argv[2:]): Image.fromarray(frame(t)).save(f'/home/claude/vid/t_{t}.png')
    else:
        audio('/home/claude/vid/a.wav')
        p=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/home/claude/vid/a.wav',
            '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart','/home/claude/vid/out.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(int(D*FPS)): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); 
        if p.wait()==0: os.rename('/home/claude/vid/out.tmp.mp4','/home/claude/vid/not_a_tourist_ad_vo.mp4')
