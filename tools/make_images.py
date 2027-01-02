# Generates 1200x630 share/Discover images: img/<slug>-<lang>.jpg (run from repo root: python3 tools/make_images.py)
import os, sys, html
sys.path.insert(0, ".")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import build
from data1 import Y, CATS
from en6 import EN
from playwright.sync_api import sync_playwright
os.makedirs("img", exist_ok=True)
F = os.path.abspath("fonts")
CSS = f"""@font-face{{font-family:N;font-weight:700;src:url(file://{F}/noto-sans-devanagari-devanagari-700-normal.woff2);unicode-range:U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF}}
@font-face{{font-family:N;font-weight:700;src:url(file://{F}/noto-sans-devanagari-latin-700-normal.woff2);unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122}}
*{{margin:0;box-sizing:border-box;word-spacing:-10px}}body{{width:1200px;height:630px;background:linear-gradient(135deg,#0f5a4a,#17896f);font-family:N,Arial,sans-serif,'Noto Color Emoji';color:#fff;padding:60px 70px;display:flex;flex-direction:column;justify-content:space-between}}
.top{{display:flex;justify-content:space-between;align-items:center;font-size:34px}}.chip{{background:rgba(255,255,255,.18);padding:8px 24px;border-radius:40px}}
.ic{{font-size:110px;line-height:1}}h1{{font-size:{{fs}}px;line-height:1.25;font-weight:700}}
.bot{{display:flex;justify-content:space-between;font-size:34px;opacity:.95}}"""
def sp(t): return ''.join(f'<span style="margin-right:.25em;display:inline-block">{html.escape(w)}</span>' for w in t.split(' '))
def card(icon, name, cat, site, tag, fs):
    return f"<html><head><meta charset=utf-8><style>{CSS.replace('{fs}',str(fs))}</style></head><body><div class=top><span class=chip>{sp(cat)}</span><span class=ic>{icon}</span></div><h1>{sp(name)}</h1><div class=bot><span>{sp(site)}</span><span>{html.escape(tag)}</span></div></body></html>"

# ---- topic scene images for Taaza Khabar (no headline text; the headline is on the page) ----
SCENE_BG = {"kisan":("#2f7d32","#9bcf53"),"swasthya":("#0d6e8c","#5ec8d8"),"mahila":("#a23b72","#f2a1c4"),"rozgar":("#c25e00","#f7b955"),
            "bima":("#2c4a8f","#7aa7e8"),"ghar":("#b8512a","#f4b183"),"shiksha":("#5b3fa0","#b9a2ee")}
SCENE_CAT = {"kisan":["🌾","🚜","👨‍🌾"],"swasthya":["🏥","🩺","💊"],"mahila":["👩","👧","🤱"],"rozgar":["💼","🏭","🤝"],
             "bima":["🛡️","📄","👴"],"ghar":["🏡","💡","🔑"],"shiksha":["🎓","📚","🏫"]}
# per-slug override: 3 emojis (centre first). Add new ones for each khabar post if the default is not specific enough.
SCENES = {"aadhaar-email-update-free-till-31-december-2026-aadhaar-app-rs-75-after":["🪪", "📧", "📅"],"himachal-mukhya-mantri-sukh-swasthya-bima-yojana-rs-10-lakh-cover-from-1-january-2027":["🏥", "🏔️", "🛡️"],"pm-surya-ghar-portal-reopen-4-january-2027-new-applications-7-day-vendor-rule":["📝","☀️","📅"],"belated-itr-ay-2026-27-last-date-31-december-2026-late-fee-1000-5000-revised-return-fee-from-january":['💰', '🧾', '📅'],"maharashtra-drought-relief-package-rs-2000-per-month-january-may-2027-announced-15-december-2026":['🌾', '☀️', '💰'],"punjab-high-court-stays-mawan-dhiyan-satkar-yojana-1-january-instalment-in-doubt-24-december-2026":['⚖️', '👩', '🏦'],"census-2027-self-enumeration-10-24-january-2027-house-visits-25-january":["📋","🏠","📱"],"kisan-credit-card-new-rbi-rules-six-year-tenure-collateral-free-2-lakh-from-1-january-2027":["💳","🌾","🏦"],"rbi-digital-fraud-compensation-85-percent-rs-25000-sms-alert-rule-from-1-january-2027":["📲","🛡️","🚨"],"rajasthan-social-security-pension-rs-100-hike-rs-1450-from-1-january-2027":["💰","👵","🏠"],"up-free-ration-chana-soybean-oil-salt-cabinet-17-december-2026":["🧂","🛒","🛢️"],"bihar-sugarcane-farmers-state-aid-rs-20-per-quintal-cabinet-11-december-2026":["🌾","🚜","💰"],"nsp-central-scholarships-31-december-2026-last-week-list-verification-january":["🎓","📝","📅"],"trai-network-outage-compensation-rebate-validity-from-1-january-2027":["📶","📱","🧾"],'rbi-loan-recovery-agent-rules-calling-hours-phone-lock-from-1-january-2027':['📱', '📞', '🛡️'],'up-mukhyamantri-kisan-kalyan-yojana-rs-12500-crore-supplementary-budget-17-december-2026':['🌾', '👨\u200d🌾', '💰'],'sir-final-voter-list-22-december-2026-check-name-appeal':['📋', '🗳️', '🔍'],'haryana-rabi-crop-insurance-agristack-id-31-december-2026':['📅', '🌾', '🛡️'],'delhi-power-subsidy-opt-in-portal-postponed-april-2027-register-annually':['🏠', '💡', '🗓️'],'rbi-mis-selling-rules-banks-consent-no-forced-bundling-from-1-january-2027':['📝', '🏦', '↩️'],'uidai-free-child-biometric-update-age-5-17-till-30-september-2027':['🧒', '🪪', '👆'],"chhattisgarh-krishak-unnati-total-paddy-loss-input-assistance-10-december-2026":["⛈️","🌾","💰"],"e-commerce-rules-prior-price-sponsored-ads-dark-patterns-from-1-january-2027":["🛒","🏷️","📱"],"odisha-mmcpy-e-medhabruti-fresh-applications-last-date-28-december-2026":["📝","🎓","📅"],"dda-housing-schemes-booking-extended-31-december-2026":["🔑","🏠","📅"],'telangana-indiramma-family-insurance-last-day-18-december-2026':['🛡️', '👨\u200d👩\u200d👧', '⏳'],'maharashtra-e-pik-pahani-offline-registration-31-december-2026':['📱', '🌾', '📅'],"karnataka-ration-card-ekyc-extended-31-december-2026":['🪪', '🍚', '📅'],"up-cm-kamal-yojana-portal-online-apply-fake-websites-15-december-2026":['📝', '👩', '💻'],"uttarakhand-baini-bhuli-cabinet-approves-rs-20000-shg-women-15-december-2026":['🏔️', '👩', '💰'],"west-bengal-annapurna-money-from-14-december-2026":["🏦","👩","💰"],"sim-binding-whatsapp-messaging-apps-1-january-2027":["🔒","📱","💬"],"mp-ladli-behna-43rd-instalment-13-december-2026":["📱","👩","💰"],"maharashtra-ladki-bahin-october-instalment-sc-women-319-crore-gr":["🏦","👩","💰"],"up-cm-kamal-yojana-forms-14-22-december-2026":["📝","👩‍💼","💰"],"chhattisgarh-rte-admission-2027-28-apply-31-december-2026":["📅","🏫","🎒"],"rajasthan-ambedkar-dbt-voucher-last-date-31-december-2026":["💰","🎓","🏠"],"haryana-sugarcane-subsidy-10-acre-last-date-31-december-2026":["🚜","🌾","📅"],"haryana-sc-farmer-tractor-subsidy-3-lakh-last-date-15-december-2026":["📅","🚜","🌾"],"west-bengal-krishak-bandhu-renamed-atal-krishak-samriddhi-8-december-2026":["💰","👨‍🌾","🌾"],"rajasthan-scholarship-scooty-last-date-31-december-2026":["🎓","🛵","📅"],"rajasthan-pension-annual-verification-31-december-2026":["📱","👵","🪪"],"bihar-cluster-horticulture-subsidy-apply-31-december-2026":["🌱","🌳","💰"],"karnataka-ration-card-ekyc-extended-15-december-2026":["🪪","🍚","⏳"],"rajasthan-rabi-crop-insurance-31-december-2026":["🚜","🌾","🛡️"],"up-divyang-leprosy-pension-rs-1500-rs-3000-announced-3-december-2026":["♿","💰","🏠"],"up-sugarcane-price-hike-rs-450-430-380-3-december-2026":["🌾","🚜","💰"],"nsp-scholarships-last-date-extended-31-december-2026":["📝","🎓","📅"],"chhattisgarh-mahtari-vandan-34th-instalment-5-december-2026":["📱","👩","💰"],"himachal-apna-parivar-sukhi-parivar-starts-11-december-2026":["💡","👨‍👩‍👧","🏔️"],"odisha-laptop-scheme-godabarisha-last-date-10-december-2026":['💻', '🎓', '📅'],"punjab-mawan-dhiyan-satkar-second-instalment-1-december-2026":["👩","💰","🏦"],"pmfby-rabi-2026-27-31-december-mp-up-odisha-15-december":['🚜', '🌾', '🛡️'],"uttarakhand-nanda-gaura-applications-extended-15-december-2026":['🏔️', '👧', '🎓'],"up-voter-enrolment-special-drive-ssr-2027":['🗳️', '🎓', '📝'],"pm-surya-ghar-archiving-inactive-applications-30-november-2026":['📋', '☀️', '🏡'],"maharashtra-gramin-pashudhan-udyojakta-yojana-applications-open-26-november-2026":['🐐', '🐄', '💰'],"tamil-nadu-free-milch-cow-goat-scheme-applications-17-december-2026":["🐄","🐐","👩‍🌾"],
"punjab-pm-rkvy-second-tranche-rs-254-crore-17-november-2026":["🚜","🌾","🌱"],
"telangana-indiramma-family-life-insurance-rs-5-lakh-enrolment-18-december-2026":["🛡️","👨‍👩‍👧","📝"],
"odisha-pmay-g-5-lakh-houses-announced-14-november-2026":["🏠","🧱","🏡"],
"epfo-cbt-19-november-2026-swp-minimum-balance-10-percent":["👴","🏦","💰"],
"nsp-scholarships-30-november-2026-deadline":["🎓","📝","📅"],
"maharashtra-rabi-crop-insurance-15-december-2026":["🌾","🛡️","📅"],"inspire-she-scholarship-applications-7-december-2026":["🔬","🎓","📅"],"cabinet-nbs-fertiliser-subsidy-rabi-2026-27":["🌱","🌾","🧪"],"delhi-free-lpg-cylinder-diwali-transfer-rs-142-crore":["🔥","🏠","🪔"],"uttarakhand-baini-bhuli-5-lakh-women-announcement":["👩‍🌾","🏔️","💰"],"telangana-cheyutha-pension-26-november-2026":["👵","💳","🧵"],"himachal-cabinet-rs-1500-women-300-units-13-november-2026":["👩","🏔️","💡"],"stand-up-india-extended-2031":["🏭","💼","👩‍💼"],"pm-surya-ghar-50-lakh-installations":["☀️","🏡","🔌"],
          "bihar-pmfby-rabi-2026-27-applications":["🌾","☔","📝"],"karnataka-ration-card-ekyc-deadline-30-november":["🪪","🍚","📱"],
          "pm-jay-public-hospital-packages-proposal":["🏥","🩺","💳"],"jeevan-pramaan-life-certificate-30-november-2026":["👴","📱","🪪"],
          "karnataka-drought-relief-rs-5000-farmers":["🌾","☀️","💰"],"mp-ladli-behna-42nd-instalment-13-november-2026":["👩","💰","🏦"]}
SCENES.update({'andhra-pradesh-pmply-rs-20000-one-time-aid-breadwinner-death-bpl-families-apply-rdo-26-december-2026': ['🛡️', '👨\u200d👩\u200d👧', '💰'], 'kvs-admission-2027-28-class-1-balvatika-online-registration-4-23-january-2027': ['🏫', '🎒', '📝']})
SCENES.update({'used-vehicle-dealer-sale-rules-form-29c-10-day-take-back-from-1-january-2027': ['🚗','🔑','📄']})
SCENES.update({'up-cabinet-pension-rs-1500-old-age-destitute-women-disability-from-1-january-2027-31-december-2026': ['👵', '💰', '🏦'], 'up-free-health-cover-ration-card-families-mukhyamantri-jan-arogya-abhiyan-2-04-crore-families-cabinet-31-december-2026': ['🏥', '🪪', '👨\u200d👩\u200d👧']})
def scene(em, cat, site, date):
    c1, c2 = SCENE_BG[cat]
    a, b2, c = (em + ["📄","📄"])[:3]
    return f"""<html><head><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box;word-spacing:-10px}}body{{width:1200px;height:630px;overflow:hidden;position:relative;background:linear-gradient(135deg,{c1},{c2});font-family:'Noto Color Emoji',sans-serif}}
.o{{position:absolute;border-radius:50%;background:rgba(255,255,255,.16)}}.e{{position:absolute;line-height:1;filter:drop-shadow(0 14px 18px rgba(0,0,0,.28))}}
.s{{position:absolute;left:36px;bottom:24px;font:700 28px sans-serif;color:#fff;opacity:.9;text-shadow:0 2px 6px rgba(0,0,0,.35)}}.d{{position:absolute;right:36px;bottom:24px;font:700 26px sans-serif;color:#fff;opacity:.85;text-shadow:0 2px 6px rgba(0,0,0,.35)}}</style></head><body>
<div class=o style="width:760px;height:760px;left:220px;top:-70px"></div><div class=o style="width:360px;height:360px;left:-80px;top:330px"></div><div class=o style="width:300px;height:300px;right:-60px;top:-60px"></div>
<div class=e style="font-size:330px;left:405px;top:130px">{a}</div><div class=e style="font-size:190px;left:150px;top:300px;transform:rotate(-8deg)">{b2}</div><div class=e style="font-size:190px;right:140px;top:90px;transform:rotate(8deg)">{c}</div>
<div class=s>ashayojana.com</div><div class=d>{date}</div></body></html>"""

# ---- custom art for the Aadhaar-bank-DBT guide: generic ID card + passbook + link (no UIDAI logo / national emblem on purpose) ----
def dbt_art(lang):
    hi = lang == "hi"
    l1 = "आधार" if hi else "Aadhaar"; l2 = "बैंक खाता" if hi else "Bank account"; l3 = "DBT सीडिंग ✓" if hi else "DBT seeding ✓"
    nm = "नाम · जन्मतिथि" if hi else "Name · Date of birth"
    return f"""<html><head><meta charset=utf-8><style>@font-face{{font-family:N;font-weight:700;src:url(file://{F}/noto-sans-devanagari-devanagari-700-normal.woff2);unicode-range:U+0900-097F,U+200C-200D}}
@font-face{{font-family:N;font-weight:700;src:url(file://{F}/noto-sans-devanagari-latin-700-normal.woff2);unicode-range:U+0000-00FF,U+2000-206F,U+2713}}
*{{margin:0;box-sizing:border-box;word-spacing:-10px}}body{{width:1200px;height:630px;overflow:hidden;position:relative;background:linear-gradient(135deg,#0f5a4a,#2aa58a);font-family:N,'Noto Color Emoji',sans-serif;color:#fff}}
.o{{position:absolute;border-radius:50%;background:rgba(255,255,255,.12)}}
.card{{position:absolute;left:90px;top:150px;width:430px;height:270px;background:#fff;border-radius:22px;box-shadow:0 22px 40px rgba(0,0,0,.35);transform:rotate(-5deg);color:#1b2b3a;padding:22px 26px}}
.card .bar{{position:absolute;left:0;top:0;right:0;height:46px;border-radius:22px 22px 0 0;background:linear-gradient(90deg,#e8791f,#f6c15b)}}
.card .t{{position:absolute;top:8px;left:26px;font-size:26px;color:#fff}}
.ph{{position:absolute;left:26px;top:62px;width:110px;height:118px;border-radius:12px;background:#dfe7ee;font-size:78px;text-align:center;line-height:122px;color:#9fb0bf}}
.ln{{position:absolute;left:170px;height:16px;border-radius:8px;background:#d7e0e8}}
.num{{position:absolute;left:26px;bottom:20px;font:700 27px monospace;letter-spacing:2px;white-space:nowrap;color:#34495e}}
.pb{{position:absolute;right:90px;top:170px;width:400px;height:250px;background:#fff;border-radius:20px;box-shadow:0 22px 40px rgba(0,0,0,.35);transform:rotate(4deg);color:#1b2b3a;overflow:hidden}}
.pb .h{{height:72px;background:#1f4e8c;color:#fff;font-size:30px;padding:18px 24px}}
.pb .r{{height:14px;margin:18px 24px 0;border-radius:7px;background:#d7e0e8}}
.pb .bk{{position:absolute;right:20px;bottom:6px;font-size:96px;opacity:.9}}
.link{{position:absolute;left:520px;top:238px;width:160px;text-align:center;font-size:84px;filter:drop-shadow(0 8px 10px rgba(0,0,0,.3))}}
.chip{{position:absolute;bottom:60px;left:50%;transform:translateX(-50%);background:#fff;color:#0f5a4a;border-radius:44px;padding:12px 38px;font-size:40px;box-shadow:0 10px 24px rgba(0,0,0,.28);white-space:nowrap}}
.lab{{position:absolute;top:84px;font-size:38px;text-shadow:0 2px 6px rgba(0,0,0,.35)}}
.s{{position:absolute;left:36px;bottom:20px;font:700 26px sans-serif;opacity:.9}}</style></head><body>
<div class=o style="width:700px;height:700px;left:250px;top:-110px"></div><div class=o style="width:320px;height:320px;right:-70px;bottom:-90px"></div>
<div class=lab style="left:120px">{l1}</div><div class=lab style="right:150px">{l2}</div>
<div class=card><div class=bar></div><div class=t>{l1}</div><div class=ph>👤</div><div class=ln style="top:76px;width:210px"></div><div class=ln style="top:112px;width:150px"></div><div class=ln style="top:148px;width:190px"></div><div class=ln style="top:184px;width:110px"></div><div class=num>XXXX XXXX XXXX</div></div>
<div class=pb><div class=h>{l2}</div><div class=r style="width:260px"></div><div class=r style="width:200px"></div><div class=r style="width:230px"></div><div class=bk>🏦</div></div>
<div class=link>🔗</div><div class=chip>{l3}</div><div class=s>ashayojana.com</div></body></html>"""
CATEN = build.CATS_EN
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1200,"height":630})
    n = 0
    for y in Y:
        for lang in ("hi","en"):
            name = y["name"] if lang=="hi" else EN[y["slug"]]["name"]
            cat = CATS[y["cat"]][0] if lang=="hi" else CATEN[y["cat"]][0]
            tag = "ashayojana.com"
            site = "आशा योजना" if lang=="hi" else "Asha Yojana"
            fs = 64 if len(name) < 45 else 52
            pg.set_content(card(y.get("icon","📄"), name, cat, site, tag, fs)); pg.wait_for_timeout(60)
            pg.screenshot(path=f"img/{y['slug']}-{lang}.jpg", type="jpeg", quality=82); n += 1
    import news
    for n in news.NEWS:
        for lang in ("hi","en"):
            d = n[lang]; nm = d["title"]
            cat = "ताज़ा खबर" if lang=="hi" else "Latest update"
            site = "आशा योजना" if lang=="hi" else "Asha Yojana"
            fs = 64 if len(nm) < 45 else 52
            ycat = next((x for x in Y if x["slug"] == n.get("related")), {"cat": "mahila"})["cat"]
            em = SCENES.get(n["slug"]) or SCENE_CAT[ycat]
            pg.set_content(scene(em, ycat, site, n["date"])); pg.wait_for_timeout(120)
            pg.screenshot(path=f"img/news-{n['slug']}-{lang}.jpg", type="jpeg", quality=86); n_ = 0
    import guides
    for g in guides.GUIDES:
        for lang in ("hi","en"):
            nm = g[lang]["title"]
            cat = "गाइड" if lang=="hi" else "Guide"
            site = "आशा योजना" if lang=="hi" else "Asha Yojana"
            fs = 64 if len(nm) < 45 else 52
            pg.set_content(dbt_art(lang) if g["slug"] == "aadhaar-bank-dbt-seeding" else card(g["icon"], nm, cat, site, "ashayojana.com", fs)); pg.wait_for_timeout(120)
            pg.screenshot(path=f"img/guide-{g['slug']}-{lang}.jpg", type="jpeg", quality=82)
    b.close()
sys.path.insert(0, "tools")
import apply_photos; apply_photos.run()   # real photos (photos/<slug>.jpg) override the scene images
print("images", n)
SCENES.update({'tamil-nadu-pongal-gift-2027-rs-1000-rice-sugar-sugarcane-2-26-crore-ration-cards-30-december-2026': ['🌾','🍚','💰'], 'small-savings-rates-unchanged-jan-march-2027-ppf-7-1-ssy-8-2-scss-8-2-31-december-2026': ['🏦','💰','📅']})
