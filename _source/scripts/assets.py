from PIL import Image, ImageDraw, ImageFilter
import os
SRC='/mnt/user-data/uploads/d8b91ad5-image.png'
OUT='/home/claude/vf/assets'
im=Image.open(SRC).convert('RGB')
W,H=im.size
# sample colours
for p in [(400,430),(900,430),(1300,430),(1700,560),(2200,560),(2100,1500//2+120)]:
    try: print(p, '#%02x%02x%02x'%im.getpixel(p))
    except Exception as e: print(p,e)
# make transparent: match each pixel to nearest brand colour, alpha from distance to white
import math
PAL=[(0x41,0x5e,0x80),(0x58,0x82,0xb6),(0x6d,0xa7,0xec),(0x64,0x8b,0xbb)]
PD=[(255-r,255-g,255-b) for r,g,b in PAL]
PN=[math.sqrt(sum(c*c for c in v)) for v in PD]
px=im.load()
rgba=Image.new('RGBA',(W,H))
rp=rgba.load()
cache={}
for y in range(H):
    for x in range(W):
        p=px[x,y]
        if p in cache: rp[x,y]=cache[p]; continue
        v=(255-p[0],255-p[1],255-p[2]); n=math.sqrt(sum(c*c for c in v))
        if n<8: out=(0,0,0,0)
        else:
            best=max(range(4),key=lambda i:sum(a*b for a,b in zip(v,PD[i]))/(n*PN[i]))
            a=min(1.0,n/PN[best])
            out=PAL[best]+(round(a*255),)
        cache[p]=out; rp[x,y]=out
bbox=rgba.getbbox(); print('bbox',bbox)
logo=rgba.crop(bbox)
def save_w(img,w,name):
    h=round(img.height*w/img.width)
    img.resize((w,h),Image.LANCZOS).save(os.path.join(OUT,name),optimize=True)
    print(name,w,h)
save_w(logo,720,'vertex-freight-logo.png')
# white version
white=Image.new('RGBA',logo.size,(255,255,255,0))
a=logo.split()[3]
white.putalpha(a)
wp=Image.new('RGBA',logo.size,(255,255,255,255)); wp.putalpha(a)
save_w(wp,720,'vertex-freight-logo-white.png')
# mark (chevrons only) - left part up to x ~ 1490 of original
mark=rgba.crop((bbox[0],bbox[1],1495,bbox[3]))
mb=mark.getbbox(); mark=mark.crop(mb); print('mark',mark.size)
s=max(mark.size); sq=Image.new('RGBA',(s,s),(0,0,0,0)); sq.paste(mark,((s-mark.width)//2,(s-mark.height)//2),mark)
for size,name in [(512,'icon-512.png'),(192,'icon-192.png'),(32,'favicon-32.png')]:
    sq.resize((size,size),Image.LANCZOS).save(os.path.join(OUT,name),optimize=True)
# apple touch icon: white bg with padding
at=Image.new('RGBA',(180,180),(255,255,255,255)); m=sq.resize((140,140),Image.LANCZOS); at.paste(m,(20,20),m); at.convert('RGB').save(os.path.join(OUT,'apple-touch-icon.png'))
# OG image 1200x630: deep slate with white logo
og=Image.new('RGB',(1200,630),(31,49,73))
d=ImageDraw.Draw(og,'RGBA')
# faint large chevrons on right
def chev(d,x,col):
    d.polygon([(x,-40),(x+330,315),(x,670),(x+130,315)],fill=col)
chev(d,760,(255,255,255,10)); chev(d,900,(109,167,236,22)); chev(d,1040,(109,167,236,40))
wl=Image.open(os.path.join(OUT,'vertex-freight-logo-white.png'))
w=760; h=round(wl.height*w/wl.width); wl=wl.resize((w,h),Image.LANCZOS)
og.paste(wl,(90,(630-h)//2),wl)
og.save(os.path.join(OUT,'og-image.jpg'),quality=88)
print('done')
