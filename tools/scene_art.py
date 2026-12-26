# Site-style emoji scene (1200x630) without a browser: python3 tools/scene_art.py out.jpg "#c1" "#c2" big left right  (26 Dec 2026)
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
out, c1, c2, a, b, c = sys.argv[1:7]
W, H = 1200, 630
def hexc(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
A, B = hexc(c1), hexc(c2)
bg = Image.new("RGB", (W, H))
px = bg.load()
for y in range(H):
    for x in range(W):
        t = (x / W + y / H) / 2
        px[x, y] = tuple(int(A[i] + (B[i] - A[i]) * t) for i in range(3))
bg = bg.convert("RGBA")
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for (x, y, s) in ((220, -70, 760), (-80, 330, 360), (W - 240, -60, 300)):
    d.ellipse((x, y, x + s, y + s), fill=(255, 255, 255, 41))
bg = Image.alpha_composite(bg, ov)
EF = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
def emoji(ch, size, rot):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((80, 80), ch, font=EF, embedded_color=True, anchor="mm")
    al = im.getchannel("A").point(lambda v: 0 if v < 12 else v); im.putalpha(al)
    im = im.crop(al.getbbox()).resize((size, size), Image.BICUBIC)
    im.putalpha(im.getchannel("A").point(lambda v: 0 if v < 12 else v))
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    return im
def place(img, ch, size, x, y, rot=0):
    e = emoji(ch, size, rot)
    P = 50
    al = Image.new("L", (e.width + 2*P, e.height + 2*P), 0); al.paste(e.getchannel("A").point(lambda v: int(v * .30)), (P, P))
    sh = Image.new("RGBA", al.size, (0, 0, 0, 0)); sh.putalpha(al.filter(ImageFilter.GaussianBlur(14)))
    img.alpha_composite(sh, (x - P, y + 14 - P)); img.alpha_composite(e, (x, y))
place(bg, a, 300, 450, 150)
place(bg, b, 175, 150, 320, 8)
place(bg, c, 170, W - 330, 110, -8)
tf = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
d = ImageDraw.Draw(bg)
d.text((38, H - 26), "ashayojana.com", font=tf, fill=(0, 0, 0, 90), anchor="ls")
d.text((36, H - 28), "ashayojana.com", font=tf, fill=(255, 255, 255, 235), anchor="ls")
bg.convert("RGB").save(out, quality=88)
