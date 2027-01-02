# Crops photos/<slug>.jpg (originals) to 1200x630 -> img/news-<slug>-{hi,en}.jpg. Run from repo root BEFORE build.py.
# CROPS: slug -> (x0 fraction, y0 fraction, width fraction); height follows the 1200:630 ratio. BLUR: fractional boxes (x0,y0,x1,y1).
import os, json
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
CROPS = {
 "up-free-health-cover-ration-card-families-mukhyamantri-jan-arogya-abhiyan-2-04-crore-families-cabinet-31-december-2026": (0, .05, 1.0),
 "up-cabinet-pension-rs-1500-old-age-destitute-women-disability-from-1-january-2027-31-december-2026": (0, .25, 1.0),
 "telangana-cheyutha-pension-yojana": (0, .10, 1.0),
 "tamil-nadu-pongal-gift-2027-rs-1000-rice-sugar-sugarcane-2-26-crore-ration-cards-30-december-2026": (0, .27, 1.0),
 "small-savings-rates-unchanged-jan-march-2027-ppf-7-1-ssy-8-2-scss-8-2-31-december-2026": (0, .10, 1.0),
 "central-pension-ppo-status-bhavishya-cpao-guide": (0, .02, 1.0),
 "bihar-samajik-suraksha-pension-yojana": (0, .08, 1.0),
 "pm-kisan-samman-nidhi": (0, .03, 1.0),
 "pm-kisan-24th-instalment-not-received-status-check-ekyc-land-seeding": (0, .03, 1.0),
 "aadhaar-mobile-email-verify-linked-number-guide": (0, 0, 1.0),
 "kisan-credit-card-new-rbi-rules-six-year-tenure-collateral-free-2-lakh-from-1-january-2027": (.06, .045, .88),
 "trai-network-outage-compensation-rebate-validity-from-1-january-2027": (.04, 0, .92),
 "nsp-central-scholarships-31-december-2026-last-week-list-verification-january": (0, .06, .92),
 "up-mukhyamantri-kisan-kalyan-yojana-rs-12500-crore-supplementary-budget-17-december-2026": (.02, .03, .92),
 "ais-tis-form-26as-check-before-itr-guide": (0, .075, .92),
 "rbi-loan-recovery-agent-rules-calling-hours-phone-lock-from-1-january-2027": (0, .075, .92),
 "haryana-rabi-crop-insurance-agristack-id-31-december-2026": (.04, .02, .92),
 "bank-nominee-add-death-claim-guide": (0, .05, .92),
 "aadhaar-pvc-card-order-guide": (.02, .06, .92),
 "aadhaar-biometric-lock-unlock-guide": (0, 0, 1.0),
 "lost-mobile-block-ceir-sanchar-saathi-guide": (0, .10, 1.0),
 "chhattisgarh-krishak-unnati-total-paddy-loss-input-assistance-10-december-2026": (0, .40, 1.0),
 "telangana-indiramma-family-insurance-last-day-18-december-2026": (0, .10, 1.0),
 "maharashtra-e-pik-pahani-offline-registration-31-december-2026": (0, .05, 1.0),
 "name-change-gazette-notification-guide": (0.03, 0.17, 0.94),
 "ews-certificate-income-asset-guide": (0, 0.04, 1.0),
 "fastag-buy-close-wrong-deduction-guide": (0, 0.3, 1.0),
 "central-aicte-pragati-scholarship": (0, 0.31, 1.0),
 "central-aicte-saksham-scholarship": (0, 0.19, 1.0),
 "karnataka-ration-card-ekyc-extended-31-december-2026": (0, .18, 1.0),
 "up-cm-kamal-yojana-portal-online-apply-fake-websites-15-december-2026": (0, .0, 1.0),
 "uttarakhand-baini-bhuli-cabinet-approves-rs-20000-shg-women-15-december-2026": (0, .22, 1.0),
 "sim-binding-whatsapp-messaging-apps-1-january-2027": (0, .30, 1.0),
 "west-bengal-annapurna-money-from-14-december-2026": (0, .15, 1.0),
 "up-cm-kamal-yojana": (0, .232, 1.0),
 "gujarat-namo-lakshmi-yojana": (0, .14, 1.0),
 "apaar-id-student-guide": (.045, .21, .91),
 "cbse-duplicate-marksheet-migration-certificate-guide": (0, .12, 1.0),
 "ayushman-bharat-pmjay": (0, .12, 1.0),
 "pm-surya-ghar-muft-bijli-yojana": (.25, .02, .75),
 "rajasthan-450-gas-cylinder-yojana": (0, .36, 1.0),
 "maharashtra-lek-ladki-yojana": (0, .06, 1.0),
 "mudra-loan-apply-steps-guide": (.22, .25, .78),
 "maharashtra-ladki-bahin-october-instalment-sc-women-319-crore-gr": (0, .09, 1.0),
 "mp-ladli-behna-43rd-instalment-13-december-2026": (0, .39, 1.0),
 "rajasthan-palanhar-yojana": (0, .211, 1.0),
 "rajasthan-social-security-pension-rs-100-hike-rs-1450-from-1-january-2027": (0, .0, 1.0),
 "tamilnadu-cm-elderly-health-insurance": (0, .12, 1.0),
 "up-cm-kamal-yojana-forms-14-22-december-2026": (.40, .468, .50),
 "chhattisgarh-rte-admission-2027-28-apply-31-december-2026": (0, .14, 1.0),
 "rajasthan-ambedkar-dbt-voucher-last-date-31-december-2026": (0, .10, 1.0),
 "haryana-sugarcane-subsidy-10-acre-last-date-31-december-2026": (0, .20, 1.0),
 "jharkhand-savitribai-phule-kishori-samriddhi-yojana": (0, .34, 1.0),
 "himachal-sukh-shiksha": (.05, .38, .60),
 "udid-card-disability-certificate-online-guide": (0, .158, 1.0),
 "haryana-sc-farmer-tractor-subsidy-3-lakh-last-date-15-december-2026": (0, .20, 1.0),
 "west-bengal-krishak-bandhu-renamed-atal-krishak-samriddhi-8-december-2026": (0, .08, 1.0),
 "rajasthan-pension-annual-verification-31-december-2026": (0, .31, 1.0),
 "bihar-cluster-horticulture-subsidy-apply-31-december-2026": (0, .17, 1.0),
 "central-pm-divyangjan-pension": (0, 0.04, 1.0),
 "rajasthan-rabi-crop-insurance-31-december-2026": (0, 0.02, 1.0),
 "karnataka-ration-card-ekyc-extended-15-december-2026": (0.3, 0.38, 0.62),
 "central-pm-janman": (0, 0.15, 1.0),
 "up-sugarcane-price-hike-rs-450-430-380-3-december-2026": (0, 0.1, 1.0),
 "up-divyang-leprosy-pension-rs-1500-rs-3000-announced-3-december-2026": (0, 0.36, 1.0),
 "passport-renewal-reissue-online-guide": (0, .20, 1.0),
 "ayushman-card-download-guide": (0, .03, 1.0),
 "bank-kyc-update-guide": (0, .08, 1.0),
 "up-voter-enrolment-special-drive-ssr-2027": (0, .05, 1.0),
 "himachal-apna-parivar-sukhi-parivar-starts-11-december-2026": (0, .50, 1.0),
 "free-credit-report-cibil-dispute-guide": (0, .30, 1.0),
 "nsp-scholarships-last-date-extended-31-december-2026": (0, .12, 1.0),
 "chhattisgarh-mahtari-vandan-34th-instalment-5-december-2026": (0, .08, 1.0),
 "pm-jay-public-hospital-packages-proposal": (0, .45, 1.0),
 "jeevan-pramaan-life-certificate-30-november-2026": (0, .09, 1.0),
 "bihar-pmfby-rabi-2026-27-applications": (0, .12, 1.0),
 "karnataka-ration-card-ekyc-deadline-30-november": (.24, .452, .76),
 "stand-up-india-extended-2031": (0, .084, 1.0),
 "pm-surya-ghar-50-lakh-installations": (0, .20, 1.0),
 "pm-surya-ghar-portal-reopen-4-january-2027-new-applications-7-day-vendor-rule": (0, .20, 1.0),
 "pm-surya-ghar-archiving-inactive-applications-30-november-2026": (0, .12, 1.0),
}
BLUR = {"sim-binding-whatsapp-messaging-apps-1-january-2027": [(.432,.414,.585,.604)], "west-bengal-annapurna-money-from-14-december-2026": [(.135,.52,.185,.585),(.245,.665,.30,.73),(.435,.575,.49,.67)], "up-cm-kamal-yojana": [(.195, .562, .278, .602)], "pm-jay-public-hospital-packages-proposal": [(.30, .735, .40, .775), (.67, .755, .77, .79)]}
BRIGHT = {"pm-jay-public-hospital-packages-proposal": 1.25}
# FIT: tall subjects a wide crop would cut off. slug -> (y0, y1) fractions kept; shown whole over a blurred copy.
FIT = {"central-pm-usp-csss-scholarship": (.17, .68), "rajasthan-kalibai-bheel-scooty-yojana": (.09, .93), "apprenticeship-registration-naps-nats-guide": (.352, .815), "epf-balance-passbook-check-guide": (.24, .73), "rajasthan-scholarship-scooty-last-date-31-december-2026": (.215, .87)}
# LANGCROPS: (slug, lang) -> crop for photos/<lang>/<slug>.jpg (one photo per language)
LANGCROPS = {("kisan-credit-card-new-rbi-rules-six-year-tenure-collateral-free-2-lakh-from-1-january-2027", "hi"): (.07, .055, .85)}
# POLY: soft blur inside a polygon (fractional points), e.g. a tilted phone screen with app text.
POLY = {"epf-balance-passbook-check-guide": [(.455, .280), (.756, .312), (.583, .693), (.266, .641)]}
# OVAL: soft-edged oval blur for faces, fractional boxes (x0,y0,x1,y1).
OVAL = {"telangana-indiramma-family-insurance-last-day-18-december-2026": [(.580,.150,.668,.275), (.497,.352,.578,.470), (.462,.428,.562,.580)], "central-aicte-pragati-scholarship": [(.485,.335,.665,.515)], "central-aicte-saksham-scholarship": [(.295,.215,.37,.34), (.39,.31,.465,.44)], "up-cm-kamal-yojana": [(.575, .305, .735, .445)], "central-pm-usp-csss-scholarship": [(.50, .272, .655, .382)], "gujarat-namo-lakshmi-yojana": [(.630, .358, .690, .548)], "rajasthan-kalibai-bheel-scooty-yojana": [(0.35, 0.37, 0.412, 0.42), (0.39, 0.505, 0.43, 0.532)], "apaar-id-student-guide": [(0.16, 0.535, 0.2, 0.612), (0.085, 0.432, 0.12, 0.495), (0.122, 0.37, 0.148, 0.415), (0.306, 0.352, 0.329, 0.39), (0.342, 0.371, 0.364, 0.413), (0.394, 0.413, 0.422, 0.472), (0.499, 0.468, 0.534, 0.537), (0.513, 0.336, 0.535, 0.372), (0.608, 0.346, 0.63, 0.38), (0.725, 0.378, 0.75, 0.425), (0.903, 0.386, 0.939, 0.444)], "apprenticeship-registration-naps-nats-guide": [(0.3, 0.432, 0.408, 0.5), (0.672, 0.416, 0.762, 0.482), (0.528, 0.598, 0.612, 0.664)], "ayushman-bharat-pmjay": [(.465, .515, .568, .640)], "maharashtra-lek-ladki-yojana": [(.345, .368, .405, .488), (.606, .345, .670, .452)], "mudra-loan-apply-steps-guide": [(.325, .366, .380, .450), (.390, .408, .432, .478), (.624, .408, .672, .490)], "udid-card-disability-certificate-online-guide": [(.482, .567, .526, .649)], "rajasthan-scholarship-scooty-last-date-31-december-2026": [(.545, .262, .775, .456)]}
def _taller(x0, y0, w, h, OH):
    # turn the reviewed 1200:630 crop into 1200:OH without showing anything outside it (Gemini marks, poster borders):
    # same top and bottom, a little narrower around its centre
    if OH == 630: return x0, y0, w, h
    nw = int(h*1200/OH)
    return x0 + (w - nw)//2, y0, nw, h
def run(OH=630, sub=""):
    # OH=675, sub="og/" -> 16:9 share images in img/og/ (26 Dec 2026); default keeps the 1200x630 heroes
    import glob
    slugs = [os.path.basename(f)[:-4] for f in sorted(glob.glob("photos/*.jpg"))]
    try: cred = json.load(open("photos/credits.json", encoding="utf-8"))
    except Exception: cred = {}
    for slug in slugs:
        x0f, y0f, wf = CROPS.get(slug, (0, None, 1.0))  # auto photos: full width, vertically a bit above centre (faces/subjects sit high)
        src = f"photos/{slug}.jpg"
        im = Image.open(src).convert("RGB"); W, H = im.size
        for (a, b, c, d) in BLUR.get(slug, []):
            box = (int(a*W), int(b*H), int(c*W), int(d*H))
            im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(25)), box)
        if slug in POLY:
            mask = Image.new("L", im.size, 0); ImageDraw.Draw(mask).polygon([(int(a*W), int(b*H)) for a, b in POLY[slug]], fill=255)
            im = Image.composite(im.filter(ImageFilter.GaussianBlur(W//60)), im, mask.filter(ImageFilter.GaussianBlur(W//250)))
        for (a, b, c, d) in OVAL.get(slug, []):
            mask = Image.new("L", im.size, 0); ImageDraw.Draw(mask).ellipse((int(a*W), int(b*H), int(c*W), int(d*H)), fill=255)
            im = Image.composite(im.filter(ImageFilter.GaussianBlur(W//45)), im, mask.filter(ImageFilter.GaussianBlur(W//150)))
        pre = cred.get(slug, {}).get("out", "img/news-").replace("img/", "img/" + sub, 1)  # news default; guides -> img/guide-, schemes -> img/
        if slug in FIT:
            a, b = FIT[slug]; part = im.crop((0, int(a*H), W, int(b*H)))
            bh = int(W*OH/1200); mid = int((a+b)/2*H)
            bg = im.crop((0, mid-bh//2, W, mid-bh//2+bh)).resize((1200, OH)).filter(ImageFilter.GaussianBlur(30))
            fg = part.resize((int(part.width*OH/part.height), OH), Image.LANCZOS)
            bg.paste(fg, ((1200-fg.width)//2, 0))
            for lang in ("hi", "en"): bg.save(f"{pre}{slug}-{lang}.jpg", quality=86)
            continue
        w = int(wf*W); h = int(w*630/1200); x0 = int(x0f*W)
        if h > H: h = H; w = int(h*1200/630); x0 = (W-w)//2  # very wide photo: trim the sides, never pad with black
        y0 = min(int((y0f if y0f is not None else max(0.0, (H-h)*0.4/H))*H), H-h)
        x0, y0, w, h = _taller(x0, y0, w, h, OH)
        out = im.crop((x0, y0, x0+w, y0+h)).resize((1200, OH), Image.LANCZOS)
        if slug in BRIGHT: out = ImageEnhance.Brightness(out).enhance(BRIGHT[slug])
        for lang in ("hi", "en"): out.save(f"{pre}{slug}-{lang}.jpg", quality=86)
    # per-language photos (26 Dec 2026): photos/hi/<slug>.jpg or photos/en/<slug>.jpg replaces that language's crop (LANGCROPS, else CROPS)
    for lang in ("hi", "en"):
        for f in sorted(glob.glob(f"photos/{lang}/*.jpg")):
            slug = os.path.basename(f)[:-4]
            x0f, y0f, wf = LANGCROPS.get((slug, lang), CROPS.get(slug, (0, 0, 1.0)))
            im = Image.open(f).convert("RGB"); W, H = im.size
            w = int(wf*W); h = int(w*630/1200); x0 = int(x0f*W); y0 = min(int(y0f*H), H-h)
            x0, y0, w, h = _taller(x0, y0, w, h, OH)
            pre = cred.get(slug, {}).get("out", "img/news-").replace("img/", "img/" + sub, 1)
            im.crop((x0, y0, x0+w, y0+h)).resize((1200, OH), Image.LANCZOS).save(f"{pre}{slug}-{lang}.jpg", quality=86)
if __name__ == "__main__": run()
