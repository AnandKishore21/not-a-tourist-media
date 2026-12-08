import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1350
FD='/usr/share/fonts/truetype/google-fonts/'
SERIF='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-SemiBoldItalic.ttf'
def F(n,s): return ImageFont.truetype(n if n.startswith('/') else FD+n,s)
SAND=(243,235,221); ORANGE=(240,140,84); FOREST=(26,46,26)
UP='/mnt/user-data/uploads/'
def cover(path,y0=None,xc=0.5,yc=0.5):
    im=Image.open(path).convert('RGB'); w,h=im.size; s=max(W/w,H/h)
    im=im.resize((int(w*s+1),int(h*s+1)),Image.LANCZOS)
    x=int((im.width-W)*xc); y=int((im.height-H)*yc) if y0 is None else y0
    return im.crop((x,y,x+W,y+H))
def grad(base,pts):  # pts: list of (y,alpha) dark-forest overlay
    ys=np.arange(H); a=np.interp(ys,[p[0] for p in pts],[p[1] for p in pts])
    arr=np.array(base).astype(np.float32); f=np.array(FOREST,np.float32)
    arr=arr*(1-a[:,None,None])+f*a[:,None,None]
    return Image.fromarray(arr.astype(np.uint8))
def tw(t,f,tr): return sum(f.getlength(c) for c in t)+tr*(len(t)-1) if tr else f.getlength(t)
def text(img,xy,t,fn,size,col,tr=0,maxw=None,anchor='l',shadow=True):
    f=F(fn,size)
    if maxw:
        w=tw(t,f,tr)
        if w>maxw: size=int(size*maxw/w); f=F(fn,size); w=tw(t,f,tr)
    w=tw(t,f,tr); x,y=xy
    if anchor=='c': x=x-w/2
    layer=Image.new('RGBA',img.size,(0,0,0,0)); sh=Image.new('L',img.size,0)
    d=ImageDraw.Draw(layer); ds=ImageDraw.Draw(sh)
    def draw(dd,fill,dx=0,dy=0):
        xx=x
        if tr:
            for c in t: dd.text((xx+dx,y+dy),c,font=f,fill=fill); xx+=f.getlength(c)+tr
        else: dd.text((x+dx,y+dy),t,font=f,fill=fill)
    draw(d,col+(255,))
    if shadow:
        draw(ds,200,0,4); sh=sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*0.7))
        base=Image.new('RGBA',img.size,(0,0,0,0)); base.putalpha(sh); layer=Image.alpha_composite(base,layer)
    img.paste(layer,(0,0),layer)
    return size
def pill(img,x,y,w,h,label,size=38):
    d=ImageDraw.Draw(img)
    d.rounded_rectangle((x,y,x+w,y+h),radius=h//2,fill=ORANGE)
    f=F('Poppins-Bold.ttf',size); lw=f.getlength(label)
    d.text((x+(w-lw)/2,y+(h-size*1.45)/2+2),label,font=f,fill=FOREST)
def brand(img,y=62):
    text(img,(60,y),"NOT A TOURIST",'Poppins-Medium.ttf',28,SAND,tr=9)
    ImageDraw.Draw(img).rectangle((60,y+46,60+90,y+50),fill=ORANGE)
def footer(img,y):
    text(img,(W/2,y),"Small group  ·  Max 4–5 guests  ·  Fully flexible",'Poppins-Regular.ttf',27,SAND,anchor='c',maxw=960)

def amsterdam():
    im=cover(UP+'5e17639d-image.jpg',xc=0.5)
    im=grad(im,[(0,0.60),(200,0.18),(330,0.0),(480,0.0),(700,0.70),(900,0.84),(1350,0.94)])
    brand(im)
    text(im,(60,668),"AMSTERDAM",'Poppins-Medium.ttf',30,ORANGE,tr=9)
    text(im,(60,722),"Feel Amsterdam",'Poppins-Bold.ttf',104,SAND,maxw=960)
    text(im,(56,842),"with your closest friends.",SERIF,112,ORANGE,maxw=960)
    text(im,(60,990),"Canals, bikes and brown cafés. No crowds, no rush,",'Poppins-Regular.ttf',34,SAND,maxw=960)
    text(im,(60,1036),"just your people.",'Poppins-Regular.ttf',34,SAND,maxw=960)
    pill(im,60,1130,620,100,"Message us to plan yours")
    footer(im,1262)
    return im
def paris():
    im=cover(UP+'01141309-image.jpg',y0=60)
    im=grad(im,[(0,0.55),(330,0.12),(520,0.0),(880,0.0),(1030,0.78),(1350,0.94)])
    brand(im)
    text(im,(60,150),"PARIS",'Poppins-Medium.ttf',30,ORANGE,tr=9)
    text(im,(60,200),"Paris, without",'Poppins-Bold.ttf',108,SAND,maxw=960)
    text(im,(56,322),"the hurry.",SERIF,150,ORANGE,maxw=960)
    text(im,(60,1060),"Slow mornings, hidden corners and sunset by the Seine,",'Poppins-Regular.ttf',31,SAND,maxw=960)
    text(im,(60,1104),"with only your loved ones.",'Poppins-Regular.ttf',31,SAND,maxw=960)
    pill(im,60,1160,620,100,"Message us to plan yours")
    footer(im,1288)
    return im
def swiss():
    im=cover(UP+'458c7e51-image.jpg',y0=470)
    im=grad(im,[(0,0.62),(160,0.22),(300,0.0),(560,0.0),(740,0.55),(1000,0.75),(1180,0.55),(1350,0.40)])
    brand(im)
    text(im,(60,690),"SWISS ALPS",'Poppins-Medium.ttf',30,ORANGE,tr=9)
    text(im,(60,742),"Go wild in the",'Poppins-Bold.ttf',100,SAND,maxw=960)
    text(im,(56,858),"Swiss Alps.",SERIF,150,ORANGE,maxw=960)
    text(im,(60,1040),"Passes, peaks and a camper under the stars,",'Poppins-Regular.ttf',31,SAND,maxw=960)
    text(im,(60,1084),"with your crazy friends.",'Poppins-Regular.ttf',31,SAND,maxw=960)
    pill(im,420,1170,600,96,"Message us to plan yours",size=34)
    text(im,(720,1290),"Max 4–5 guests  ·  Fully flexible",'Poppins-Regular.ttf',25,SAND,anchor='c',maxw=600)
    return im
for n,f in (('amsterdam',amsterdam),('paris',paris),('swiss',swiss)):
    f().save(f'/home/claude/posters/{n}.png')
