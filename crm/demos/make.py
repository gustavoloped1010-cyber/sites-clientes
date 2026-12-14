from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = '/tmp/claude-tool-results/4c5503b5-633f-5ff1-a585-2ca78e8f9949/'
SHIH = D + 'mcp-claude-in-chrome-blob-1797267383008-ro0mo3-e84ddcb7.jpg'
YORK = D + 'mcp-claude-in-chrome-blob-1797267383008-f1g4xf-153ab01c.jpg'
LOJA = D + 'mcp-claude-in-chrome-blob-1797267383008-386g0r-7253ac40.jpg'
HUSK = D + 'mcp-claude-in-chrome-blob-1797267383008-4vjxcj-955fc293.jpg'
GF = '/usr/share/fonts/truetype/google-fonts/'
NAVY = (22, 32, 52); CREAM = (248, 244, 236); GOLD = (201, 164, 92); WHITE = (255, 255, 255)

def font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f
SERIF = lambda s, w=700: font(GF + 'ofl/gelasio/Gelasio[wght].ttf', s, w)
SANS = lambda s, w=600: font(GF + 'ofl/montserrat/Montserrat[wght].ttf', s, w)

def load(p, box):
    return Image.open(p).convert('RGB').crop(box)

def cover(im, w, h, fy=0.5):
    r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - w) // 2; y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))

def stripes(d, x0, y0, x1, y1, n=18):
    w = (x1 - x0) / n
    for i in range(n):
        d.rectangle([x0 + i * w, y0, x0 + (i + 1) * w, y1], fill=NAVY if i % 2 == 0 else WHITE)

def center(d, y, text, f, fill, W=1080):
    tw = d.textlength(text, font=f); d.text(((W - tw) / 2, y), text, font=f, fill=fill)

def pill(d, cx, y, text, f, bg, fg, padx=48, h=96):
    tw = d.textlength(text, font=f); x0 = cx - tw / 2 - padx
    d.rounded_rectangle([x0, y, cx + tw / 2 + padx, y + h], radius=h // 2, fill=bg)
    bb = f.getbbox(text); d.text((cx - tw / 2, y + (h - (bb[3] - bb[1])) / 2 - bb[1]), text, font=f, fill=fg)

# ---------- Arte 1: feed 4:5, shih-tzu ----------
W, H = 1080, 1350
a = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(a)
stripes(d, 0, 0, W, 70)
photo = cover(load(SHIH, (250, 0, 1122, 872)), 960, 760, 0.25)
mask = Image.new('L', photo.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, *photo.size], 36, fill=255)
a.paste(photo, (60, 120), mask)
pill(d, W // 2, 820, 'BANHO & TOSA', SANS(26, 700), NAVY, CREAM, 34, 64)
center(d, 912, 'Cheirosinho, macio', SERIF(76), NAVY)
center(d, 1000, 'e lindo de novo.', SERIF(76), NAVY)
center(d, 1092, 'Banho e tosa com carinho de verdade na Garbo.', SANS(30, 500), (70, 78, 95))
pill(d, W // 2, 1160, 'Agende pelo WhatsApp', SANS(34, 700), GOLD, NAVY, 56, 80)
pill(d, W // 2, 1250, '(45) 99844-4741', SANS(34, 800), (37,211,102), WHITE, 48, 66)

a.save('/home/claude/demos/garbo/garbo_arte1_feed.png')

# ---------- Arte 2: stories 9:16, loja + pets ----------
W, H = 1080, 1920
b = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(b)
loja = cover(load(LOJA, (441, 0, 931, 872)), W, 1100, 0.30)
b.paste(loja, (0, 0))
grad = Image.new('L', (1, 1100)); [grad.putpixel((0, y), int(255 * max(0, (y - 600) / 500))) for y in range(1100)]
b.paste(Image.new('RGB', (W, 1100), NAVY), (0, 0), grad.resize((W, 1100)))
d = ImageDraw.Draw(b)
d.rounded_rectangle([250,100,830,172],radius=36,fill=NAVY); center(d, 118, 'BANHO E TOSA  ·  GARBO', SANS(30, 700), WHITE)
center(d, 860, 'Seu pet tratado', SERIF(92), WHITE)
center(d, 965, 'como merece.', SERIF(92, 400), GOLD)
for i, (p, box) in enumerate([(YORK, (441, 0, 931, 872)), (HUSK, (289, 0, 1083, 872))]):
    im = cover(load(p, box), 440, 440, 0.3)
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 440, 440], fill=255)
    x = 80 + i * 480
    ImageDraw.Draw(b).ellipse([x - 8, 1112, x + 448, 1568], fill=GOLD)
    b.paste(im, (x, 1120), m)
d = ImageDraw.Draw(b)
center(d, 1600, 'Banho · Tosa · Hidratação · Perfume', SANS(34, 500), CREAM)
pill(d, W // 2, 1660, 'Chama no WhatsApp e agende', SANS(38, 700), GOLD, NAVY, 60, 92)
pill(d, W // 2, 1768, 'WhatsApp (45) 99844-4741', SANS(36, 800), (37,211,102), WHITE, 52, 72)
stripes(d, 0, 1860, W, 1920, 20)
b.save('/home/claude/demos/garbo/garbo_arte2_stories.png')
print('ok')
