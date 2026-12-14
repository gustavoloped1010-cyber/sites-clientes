from PIL import Image, ImageDraw, ImageFont
D='/tmp/claude-tool-results/4c5503b5-633f-5ff1-a585-2ca78e8f9949/'
import glob
POR=glob.glob(D+'*1797269870829-t17vpb*')[0]; ROOM=glob.glob(D+'*1797269870829-twjnsa*')[0]
GF='/usr/share/fonts/truetype/google-fonts/'
def F(p,s,w):
    f=ImageFont.truetype(p,s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
SERIF=lambda s,w=600: F(GF+'ofl/gelasio/Gelasio[wght].ttf',s,w)
ITAL=lambda s,w=500: F(GF+'ofl/gelasio/Gelasio-Italic[wght].ttf',s,w)
SANS=lambda s,w=500: F(GF+'ofl/montserrat/Montserrat[wght].ttf',s,w)
CREAM=(246,236,222); BROWN=(92,58,36); GOLD=(176,128,70); WHITE=(255,255,255); PLUM=(58,28,66)
def cover(im,w,h,fy=.5):
    r=max(w/im.width,h/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-w)//2; y=int((im.height-h)*fy); return im.crop((x,y,x+w,y+h))
def center(d,y,t,f,fill,W=1080):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
def pill(d,cx,y,t,f,bg,fg,px=50,h=88):
    tw=d.textlength(t,font=f); d.rounded_rectangle([cx-tw/2-px,y,cx+tw/2+px,y+h],radius=h//2,fill=bg)
    bb=f.getbbox(t); d.text((cx-tw/2,y+(h-(bb[3]-bb[1]))/2-bb[1]),t,font=f,fill=fg)
W,H=1080,1350
a=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(a)
room=cover(Image.open(ROOM).convert('RGB').crop((360,0,1012,872)),W,560,.45)
a.paste(room,(0,0))
por=Image.open(POR).convert('RGB').crop((470,40,1010,580)).resize((360,360),Image.LANCZOS)
m=Image.new('L',(360,360),0); ImageDraw.Draw(m).ellipse([0,0,360,360],fill=255)
d.ellipse([352,372,728,748],fill=CREAM); d.ellipse([356,376,724,744],outline=GOLD,width=6)
a.paste(por,(360,380),m)
center(d,780,'Seu corpo pede',SERIF(78,600),BROWN)
center(d,868,'uma pausa.',ITAL(84,500),GOLD)
center(d,985,'Massagens terapêuticas para soltar tensões',SANS(32,500),BROWN)
center(d,1028,'e reconectar você com seu corpo.',SANS(32,500),BROWN)
pill(d,W//2,1100,'Agende sua sessão pelo WhatsApp',SANS(34,700),BROWN,CREAM,52,84)
pill(d,W//2,1200,'(47) 99665-9122',SANS(34,800),(37,211,102),WHITE,46,64)
center(d,1290,'MIIA LUZ  ·  MASSAGENS E TERAPIAS',SANS(22,700),GOLD)
a.save('mia_arte_feed.png'); print('ok')
