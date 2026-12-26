# 16:9 share images (1200x675) for og:image and JSON-LD, in img/og/ (26 Dec 2026). Run from repo root AFTER
# tools/make_images.py (or after adding a photo), BEFORE build.py:  python3 tools/og_images.py
# 1) every 1200x630 share image (scheme, news-, guide-) gets a 16:9 copy: the image whole, with soft blurred bands above/below
# 2) owner/auto photos are cropped again from photos/ at 16:9 (apply_photos.run(675, "og/")), keeping the reviewed bottom edge
# 3) each state page gets its own card: img/og/state-<key>-<lang>.jpg
import os, re, sys, glob, io, contextlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "."); sys.path.insert(0, "tools")
OH = 675
os.makedirs("img/og", exist_ok=True)

def pad(src, dst):
    im = Image.open(src).convert("RGB")
    if im.size != (1200, 630): return False
    bg = im.resize((1200, OH)).filter(ImageFilter.GaussianBlur(40))
    bg.paste(im, (0, (OH - 630) // 2))
    bg.save(dst, quality=86, optimize=True, progressive=True)
    return True

n = 0
for f in sorted(glob.glob("img/*.jpg")):
    b = os.path.basename(f)
    if not re.search(r"-(hi|en)\.jpg$", b) or b.startswith(("poster-", "home-banner", "state-")): continue
    if pad(f, "img/og/" + b): n += 1
print("og padded", n)

import apply_photos; apply_photos.run(OH, "og/")
print("og photos re-cropped")

with contextlib.redirect_stdout(io.StringIO()):
    import build
from data1 import Y
F = "fonts/"
DEV = lambda s: ImageFont.truetype(F + "noto-sans-devanagari-devanagari-700-normal.woff2", s, layout_engine=ImageFont.Layout.RAQM)
LAT = lambda s: ImageFont.truetype(F + "noto-sans-devanagari-latin-700-normal.woff2", s, layout_engine=ImageFont.Layout.RAQM)
EF = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)

def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((80, 80), ch, font=EF, embedded_color=True, anchor="mm")
    return im.crop(im.getchannel("A").getbbox()).resize((size, size), Image.LANCZOS)

def mixed(d, xy, text, size, fill):
    # Devanagari font subset has no digits or punctuation: draw each run with the right font
    x, y = xy
    for run in re.findall(r"[\u0900-\u097F\u200c\u200d ]+|[^\u0900-\u097F\u200c\u200d ]+", text):
        f = DEV(size) if re.search(r"[\u0900-\u097F]", run) else LAT(size)
        d.text((x, y), run, font=f, fill=fill, anchor="lm"); x += f.getlength(run)

def fit(text, mk, maxw, start):
    s = start
    while s > 40:
        f = mk(s)
        if f.getlength(text) <= maxw: return f
        s -= 4
    return mk(40)

def state_card(key, lang):
    W = 1200
    A, B = (15, 90, 74), (23, 137, 111)
    bg = Image.new("RGB", (W, OH)); px = bg.load()
    for y in range(OH):
        for x in range(0, W):
            t = (x / W + y / OH) / 2
            px[x, y] = tuple(int(A[i] + (B[i] - A[i]) * t) for i in range(3))
    bg = bg.convert("RGBA")
    ov = Image.new("RGBA", (W, OH), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for (x, y, s) in ((560, -160, 760), (-120, 420, 380)):
        d.ellipse((x, y, x + s, y + s), fill=(255, 255, 255, 26))
    bg = Image.alpha_composite(bg, ov); d = ImageDraw.Draw(bg)
    hi = lang == "hi"
    mk = DEV if hi else LAT
    cnt = sum(1 for y in Y if y.get("state") == key)
    chip = "राज्य की सरकारी योजनाएँ" if hi else "State government schemes"
    cf = mk(34); cw = cf.getlength(chip)
    ov2 = Image.new("RGBA", (W, OH), (0, 0, 0, 0))
    ImageDraw.Draw(ov2).rounded_rectangle((70, 64, 70 + cw + 48, 64 + 62), radius=31, fill=(255, 255, 255, 46))
    bg = Image.alpha_composite(bg, ov2); d = ImageDraw.Draw(bg)
    d.text((94, 95), chip, font=cf, fill="white", anchor="lm")
    bg.alpha_composite(emoji("📍", 120), (W - 70 - 120, 40))
    name = build.STATES[key][0 if hi else 1]
    nf = fit(name, mk, W - 140, 104)
    d.text((70, 330), name, font=nf, fill="white", anchor="lm")
    sub = (f"{cnt} योजनाएँ: पात्रता, लाभ और आवेदन" if hi else f"{cnt} schemes: eligibility, benefits, how to apply") if cnt else ("पात्रता, लाभ और आवेदन" if hi else "Eligibility, benefits, how to apply")
    mixed(d, (72, 430), sub, 40, (255, 255, 255, 230))
    site = "आशा योजना" if hi else "Asha Yojana"
    d.text((70, OH - 64), site, font=mk(36), fill=(255, 255, 255, 240), anchor="ls")
    d.text((W - 70, OH - 64), "ashayojana.com", font=LAT(34), fill=(255, 255, 255, 220), anchor="rs")
    bg.convert("RGB").save(f"img/og/state-{key}-{lang}.jpg", quality=88, optimize=True, progressive=True)

for k in build.STATES:
    for lang in ("hi", "en"): state_card(k, lang)
print("state cards", len(build.STATES) * 2)
