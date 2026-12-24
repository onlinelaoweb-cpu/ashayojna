# Auto real photos for khabar posts that have none yet. Runs in GitHub Actions (needs UNSPLASH_KEY; the dev sandbox cannot reach Unsplash).
# For every news item without photos/<slug>.jpg: search Unsplash (landscape, India-flavoured query), download, record credit in photos/credits.json.
# Then tools/apply_photos.py crops all photos/*.jpg to img/news-<slug>-{hi,en}.jpg. No photo found -> the emoji scene image stays (safe fallback).
import os, re, json, sys, urllib.request, urllib.parse
sys.path.insert(0, os.getcwd())
KEY = os.environ.get("UNSPLASH_KEY", "")
# topic words (in the English title/summary/related slug) -> search phrase. First match wins; always suffixed with "india".
TOPICS = [
 (r"laptop|computer|tablet", "student using laptop india"),
 (r"pension|elderly|senior|jeevan pramaan|life certificate", "elderly indian man village"),
 (r"farm|kisan|crop|pmfby|fasal|paddy|wheat|rabi|kharif", "indian farmer field"),
 (r"solar|surya|rooftop|electricity|power", "solar panels rooftop india"),
 (r"hospital|health|ayushman|pm-jay|medical", "indian hospital patient"),
 (r"scholarship|student|school|education|exam", "indian school students"),
 (r"loan|mudra|stand-up|startup|msme|business|entrepreneur", "indian small business owner"),
 (r"women|mahila|ladli|girl|beti|matru|maternity", "indian woman village"),
 (r"ration|food|anna|nfsa|gas|lpg|ujjwala", "indian ration shop"),
 (r"housing|awas|house|gramin", "indian village house"),
 (r"bank|aadhaar|dbt|kyc|ekyc|account|upi", "indian woman smartphone bank"),
 (r"job|employment|rozgar|skill|training|mgnrega|nrega", "indian workers"),
]
CATQ = {"kisan": "indian farmer field", "swasthya": "indian hospital patient", "mahila": "indian woman village", "rozgar": "indian small business owner",
        "bima": "elderly indian man village", "ghar": "indian village house", "shiksha": "indian school students"}
# per-slug query overrides (used when the automatic topic query gave a poor photo)
OVERRIDE = {"death-certificate-registration-guide": "certificate pen paper desk",
            "kerala-priyadarshini-free-bus": "indian women bus",
            "maharashtra-mahila-shetkari-praman-patra": "indian woman farmer",
            "aadhaar-update-guide": "indian man using smartphone",
            "tamil-nadu-free-milch-cow-goat-scheme-applications-17-december-2026": "indian woman cow village",
            "manipur-we-women-empowerment-shg-scheme": "indian women self help group",
            "bihar-asha-incentive-hike-payment": "indian health worker village",
            "marriage-certificate-registration-guide": "indian wedding ceremony",
            "bank-kyc-update-guide": "indian woman bank counter",
            "caste-domicile-certificate-guide": "indian government office documents",
            "goa-cm-scholarship-portal-2026-27": "indian college students",
            "pm-awas-yojana-urban-2": "urban housing apartment india",
            "central-pm-e-drive": "electric rickshaw india",
            "nps-vatsalya-yojana": "indian child parent",
            "maharashtra-gramin-pashudhan-udyojakta-yojana-applications-open-26-november-2026": "indian dairy cow farmer",
            "pan-aadhaar-link-status-guide": "indian man smartphone",
            "land-record-khatauni-check-guide": "indian farmland village",
            "learner-driving-licence-online-guide": "driving car india",
            "ayushman-card-download-guide": "indian woman hospital",
            "education-loan-vidya-lakshmi-pm-vidyalaxmi-guide": "indian college students",
            "e-shram-card-registration-guide": "indian construction workers",
            "haryana-chirayu-ayushman-bharat": "indian hospital patient",
            "goa-griha-aadhar": "indian woman home",
            "pmay-beneficiary-list-name-check-guide": "indian village house",
            "himachal-sukh-shiksha": "indian school students",
            "himachal-apna-parivar-sukhi-parivar-yojana": "indian family",
            "himachal-cabinet-rs-1500-women-300-units-13-november-2026": "indian woman village",
            "delhi-free-lpg-cylinder-diwali-transfer-rs-142-crore": "indian woman cooking gas stove",
            "delhi-ayushman-bharat-widow-disability-pensioners": "indian hospital patient",
            "delhi-old-age-pension-yojana": "elderly indian woman",
            "ayushman-bharat-pmjay": "indian hospital doctor patient",
            "inspire-she-scholarship-applications-7-december-2026": "indian girl student science",
            "kerala-karunya-arogya-suraksha-padhathi": "indian hospital patient",
            "kerala-sthree-suraksha-pension": "elderly indian woman",
            "ap-stree-shakti-free-bus": "indian women bus",
            "tamilnadu-tamil-pudhalvan": "indian school boys",
            "pm-surya-ghar-muft-bijli-yojana": "rooftop solar panels house india",
            "punjab-free-electricity": "indian house electric meter",
            "punjab-mawan-dhiyan-satkar-yojana": "indian mother daughter",
            "gujarat-ma-yojana-pmjay": "indian hospital patient",
            "central-pm-ajay": "indian students village",
            "central-pm-poshan": "indian school children midday meal",
            "karnataka-shakti-yojana": "indian women bus",
            "odisha-madhu-babu-pension-yojana": "elderly indian man village",
            "nsp-scholarships-30-november-2026-deadline": "indian college students",
            "uttarakhand-baini-bhuli-5-lakh-women-announcement": "indian woman village",
            "jeevan-pramaan-life-certificate-guide": "elderly indian man",
            "uttarakhand-atal-ayushman": "indian hospital patient",
            "up-kanya-sumangala-yojana": "indian girl school",
            "rajasthan-450-gas-cylinder-yojana": "indian woman cooking gas cylinder",
            "pm-matru-vandana-yojana": "indian pregnant woman",
            "odisha-pmay-g-5-lakh-houses-announced-14-november-2026": "indian village house"}
# Pages whose current stock photo is only generic: replace it in place with a topic-specific Unsplash photo (old one is kept if nothing is found).
# Done for a slug once photos/credits.json query == the query below. Dict is merged into OVERRIDE.
REFRESH = {
 "death-certificate-registration-guide": "certificate pen paper desk",  # 2 Dec: object-only photo, never faces
 "rbi-ombudsman-bank-complaint-guide": "bank india",  # 2 Dec: looked identical to instant-e-pan guide photo
 "himachal-sukh-samman-nidhi": "elderly indian woman",
 "lakhpati-didi-yojana": "indian women self help group", "maharashtra-majhi-kanya-bhagyashree-yojana": "indian girl child school",
 "scss-senior-citizen-savings-scheme": "elderly indian couple", "tamilnadu-magalir-urimai-thogai": "indian woman homemaker",
 "telangana-cheyutha-pension-26-november-2026": "elderly indian woman village", "rajasthan-kalibai-bheel-scooty-yojana": "indian girl student scooter",
 "rajasthan-maa-yojana": "indian pregnant woman hospital", "chhattisgarh-mahtari-vandan": "indian woman village",
 "gujarat-vahali-dikri-yojana": "indian father daughter",
 "arunachal-cmaay": "indian hospital patient", "meghalaya-mhis": "indian family doctor", "bihar-samajik-suraksha-pension-yojana": "elderly indian woman",
 "pm-suraksha-bima-yojana": "indian motorcycle rider", "income-certificate-guide": "indian government office application",
 "westbengal-ayushman-bharat-swasthya-sathi": "indian hospital doctor patient", "punjab-sehat-yojana": "indian hospital nurse",
 "telangana-aarogyasri": "indian hospital doctor", "central-national-family-benefit-scheme": "indian widow family",
 "rajasthan-social-security-pension": "elderly indian woman", "haryana-lado-lakshmi-yojana": "indian woman village",
 "jk-ladli-beti": "indian girl child", "mp-ladli-behna-42nd-instalment-13-november-2026": "indian women village",
 "mizoram-health-care": "indian health clinic", "mp-mukhyamantri-kanya-vivah-yojana": "indian wedding bride",
 "up-samuhik-vivah-yojana": "indian wedding ceremony", "karnataka-gruha-jyothi-yojana": "electric bulb home india",
 "odisha-subhadra": "indian woman village", "maharashtra-ladki-bahin-yojana": "indian woman village",
 "pm-jan-dhan-yojana": "indian woman bank passbook", "pm-internship-scheme": "indian young professionals office",
 "dbt-payment-not-received-pfms-status-guide": "indian bank atm", "voter-id-correction-e-epic-guide": "india election voting ink",
 "central-vb-g-ram-g": "indian workers rural road", "sukanya-samriddhi-yojana": "indian girl child",
 "central-nikshay-poshan-yojana": "indian tuberculosis patient", "janani-suraksha-yojana": "indian pregnant woman hospital",
 "e-shram-card": "indian worker", "up-kanya-sumangala-yojana": "indian girl school",
}
REFRESH.update({  # second pass: first result was off-topic or unchanged
 "pan-aadhaar-link-status-guide": "pan card india", "odisha-pmay-g-5-lakh-houses-announced-14-november-2026": "village house construction india",
 "education-loan-vidya-lakshmi-pm-vidyalaxmi-guide": "college students india classroom", "goa-cm-scholarship-portal-2026-27": "students india university",
 "chhattisgarh-mahtari-vandan": "rural indian woman portrait", "mp-ladli-behna-42nd-instalment-13-november-2026": "indian women smiling saree",
 "maharashtra-ladki-bahin-yojana": "maharashtra woman portrait",
})
REJECT = {"EddF0lavUgA", "rXWB1dF_Mh0", "Rlq0iN1b3Lg", "utKvDtFIXII", "UA36KzaazB0", "GTeDMxSmMdA", "E_dEt0lmBJg", "addEU6TScGI", "6hOlSAQ-L98", "0Zx1kdPiBXY", "21Nhd42_1sM", "6WTcS_rECpA", "82KmwUp077k", "8PO0DSilqdM", "BYQrA_uhX2Y", "CTj7uBO03WA", "FY33apL3IR8", "HmZmUZnbJNY", "Ic3DqWiv970", "Jo1do2FgPU0", "K5Mw_ZUoRPc", "KcEdp_sCcYI", "MJ9LRDCL4hM", "MKkLO8NpeO0", "MuYeaGA_nEA", "NW0EAC_l7Hs", "O8GuX9X06Is", "OMd1ukUPAPs", "OPLabX1xpBI", "O_H7BlvtZ8Y", "QodKPA29nVI", "SrMrQuA7yVo", "UA36KzaazB0", "WcFak0SsEjA", "X5iYqzIHkJw", "YsoSh9x5704", "aKI2qiO5TUs", "afy2dUzai-M", "cfoYM6Dl6ZA", "dL2TBiOvrTw", "h2OuCuRXEOI", "h_cXaObOCVo", "kXhseACs6qk", "m0y4bNpABng", "maatU3uQCIk", "n0y5x4dQJtk", "o9CQk3UnGM8", "oAC8L1cEXs4", "oFeQab7EZ_Y", "pQeZmNMRA6A", "uHh3YhMz7S0", "uZ1vTIwyNxc", "w6caoaJzXIE", "4wLLDz5muOs", "7PMGUqYQpYc", "1vpaLARyulI", "Ee0P95h8nW4", "rZdODBdZWj0", "vxUHLRTW-X0", "mQMN0u6Kwp0", "EDpwSPsmLNU", "tQ23YNHU4vE", "Y1ICadjMb0g", "zb-FFqPSLaU", "RPYszGgMRpU", "EJOFqKmIlD4", "oVndAB6NOM0", "oHS2WfgMmrg", "juVmjD_aDaY", "6-PyM8iUiZ8", "SrUuVcjShQo", "dUa8soDql9k", "ry7zt1kbbtg", "KNmtTbVmXn4", "mtDheA4BWPM", "khcMIUH4y2A", "8oevAgGa5Fc", "YIqANSWjCo4", "KT3r730FVkA", "dFSJMba6ctg", "S8MYjkLE9oo", "o1pBVygJwtg", "4Q42gv54Dkc", "D-9ieeKJNFM", "xqIlCBqdWkE", "kjSsAu5juH8", "yxZcYFv51T8", "6qZ0361rZ4w", "_inb075aOqM", "tcppYP5yaKw", "CqaeH9Z4HDg", "utyOEK4GwDM", "Xf1vpE7EVPg", "PShHmsUIMCw", "3UuHCNyvAeI", "Q7PmSgJdn0w", "1hNuvPCMRvs", "EkFbpx9jceE", "vJrLqO-Jw-E", "4F0c6Yyb1FA", "zk1KY3GQEZA", "q_BXcEDVN-4", "NR7HDaV8nLY"}  # photo ids that were replaced on purpose
REFRESH["odisha-laptop-scheme-godabarisha-last-date-10-december-2026"] = "student typing on laptop"  # 5 Dec: owner flagged mismatched photo
REFRESH.update({
 "goa-laadli-laxmi-scheme": "indian mother holding baby girl",
 "gujarat-namo-lakshmi-yojana": "indian schoolgirls uniform",
 "himachal-cabinet-rs-1500-women-300-units-13-november-2026": "himalayan village woman",
 "himachal-sukh-aashray-yojana": "indian orphan children smiling",
 "passport-apply-online-guide": "passport document travel",
 "punjab-mawan-dhiyan-satkar-second-instalment-1-december-2026": "indian woman counting rupee notes",
 "up-voter-enrolment-special-drive-ssr-2027": "voting ink finger india",
 "uttarakhand-nanda-gaura-applications-extended-15-december-2026": "indian college girl books",
 "uttarakhand-old-age-pension": "elderly man himalayas portrait",
 "rajasthan-maa-yojana": "hospital ward nurse patient india",
 "odisha-subhadra": "indian woman holding money",
 "arunachal-cmaay": "doctor stethoscope patient",
 "bihar-125-unit-free-bijli-yojana": "electricity meter",
 "birth-certificate-online-guide": "newborn baby feet",
 "central-pm-matsya-sampada-yojana": "indian fisherman net boat",
 "central-pmvvy-pradhan-mantri-vaya-vandana-yojana": "elderly indian couple sitting",
 "driving-licence-renewal-duplicate-guide": "steering wheel driving india",
 "fake-loan-app-check-guide": "smartphone in hand closeup",
 "karnataka-gruha-jyothi-yojana": "light bulb glowing home",
 "karnataka-shakti-yojana": "indian city bus women passengers",
 "karnataka-yuva-nidhi": "indian young graduate job",
 "manipur-we-women-empowerment-shg-scheme": "indian women group meeting",
 "nagaland-cmlis": "indian family portrait village",
 "new-electricity-connection-guide": "electric meter wiring",
 "new-voter-registration-form-6-guide": "india election voter finger ink",
 "pan-correction-update-guide": "documents form pen desk",
 "passport-renewal-reissue-online-guide": "passport in hand",
 "pm-jan-dhan-yojana": "bank passbook rupee india",
 "post-office-monthly-income-scheme": "indian rupee coins savings",
 "post-office-savings-account-guide": "piggy bank coins saving",
 "ppf-public-provident-fund": "coins jar savings plant",
 "rajasthan-450-gas-cylinder-yojana": "lpg gas stove flame kitchen",
 "rajasthan-kalibai-bheel-scooty-yojana": "girl riding scooter helmet",
 "rajasthan-palanhar-yojana": "indian grandmother with child",
 "rajasthan-rajshri-yojana": "indian little girl with mother",
 "rajasthan-shri-annapurna-rasoi-yojana": "indian thali meal",
 "sikkim-aama-sashaktikaran-yojana": "sikkim woman",
 "tamilnadu-pudhumai-penn": "indian schoolgirls smiling",
 "telangana-gruha-jyothi": "ceiling light switch home",
 "telangana-mahalakshmi-free-bus": "women boarding bus india",
 "unclaimed-bank-deposit-udgam-guide": "old bank passbook documents",
 "up-kanya-sumangala-yojana": "indian girl child studying",
 "pmay-beneficiary-list-name-check-guide": "indian village brick house",
 "nsc-national-savings-certificate": "rupee notes savings certificate"
})  # 5 Dec full-site mismatch audit (owner request)
REFRESH.update({"up-voter-enrolment-special-drive-ssr-2027": "ballot box election", "new-voter-registration-form-6-guide": "inked finger election", "passport-renewal-reissue-online-guide": "india passport", "unclaimed-bank-deposit-udgam-guide": "indian rupee banknotes"})  # second try
REFRESH.update({"gujarat-namo-lakshmi-yojana": "indian school girls classroom", "rajasthan-rajshri-yojana": "indian mother daughter smiling", "bihar-125-unit-free-bijli-yojana": "power lines india", "sikkim-aama-sashaktikaran-yojana": "indian mother child portrait", "rajasthan-maa-yojana": "doctor patient consultation", "uttarakhand-nanda-gaura-applications-extended-15-december-2026": "indian girl studying books"})  # second try
OVERRIDE["epf-withdrawal-claim-online-guide"] = "indian rupee banknotes hand"  # 18 Dec owner request
REFRESH["epf-withdrawal-claim-online-guide"] = "indian rupee banknotes hand"
OVERRIDE["himachal-mukhyamantri-kanyadan-yojana"] = "indian wedding bride hands mehndi"
REFRESH["himachal-mukhyamantri-kanyadan-yojana"] = "indian wedding bride hands mehndi"
PRIORITY = set(list(REFRESH)[-60:])
OVERRIDE["haryana-rabi-crop-insurance-agristack-id-31-december-2026"] = "mustard field india"  # 21 Dec owner request: pick by API
OVERRIDE["up-free-ration-chana-soybean-oil-salt-cabinet-17-december-2026"] = "food grains sacks market"  # 24 Dec owner request (first query found nothing)
OVERRIDE["bihar-sugarcane-farmers-state-aid-rs-20-per-quintal-cabinet-11-december-2026"] = "sugarcane field"  # 24 Dec owner request
OVERRIDE.update(REFRESH)
def query_for(n):
    if n.get("slug") in OVERRIDE: return OVERRIDE[n["slug"]]
    text = " ".join([n.get("slug", ""), n.get("related", ""), n["en"]["title"], n["en"].get("summary", ""), n["en"].get("desc", "")]).lower()
    for pat, q in TOPICS:
        if re.search(pat, text): return q + " india" if "india" not in q else q
    return CATQ.get(n.get("cat"), "indian government office documents")
def api(path, **params):
    params["client_id"] = KEY
    req = urllib.request.Request("https://api.unsplash.com" + path + "?" + urllib.parse.urlencode(params), headers={"Accept-Version": "v1"})
    return json.load(urllib.request.urlopen(req, timeout=30))
def pick(results, used=()):
    for r in results:
        if r["id"] in used or r["id"] in REJECT: continue  # never reuse a photo on another page
        if r.get("width", 0) >= 1600 and r["width"] > r["height"] * 1.3:
            if r.get("premium") or r.get("plus"): continue
            return r
def fetch(n, used=()):
    q0 = query_for(n); r = None
    # specific query first, then the category query, then a generic one (so no page is left without a photo)
    for q in dict.fromkeys([q0] + ([] if n.get("slug") in OVERRIDE else [CATQ.get(n.get("cat"), q0)])):  # no generic fallback: it gave unrelated photos
        res = api("/search/photos", query=q, orientation="landscape", per_page=20, content_filter="high").get("results", [])
        r = pick(res, used)
        if r: break
    if not r: return None
    url = r["urls"]["raw"] + ("&" if "?" in r["urls"]["raw"] else "?") + "w=1800&fit=max&q=80&fm=jpg"
    data = urllib.request.urlopen(urllib.request.Request(url), timeout=60).read()
    try: api(urllib.parse.urlparse(r["links"]["download_location"]).path)  # required by Unsplash API terms: count the download
    except Exception: pass
    open(f"photos/{n['slug']}.jpg", "wb").write(data)
    return {"name": r["user"]["name"], "link": r["user"]["links"]["html"], "id": r["id"], "query": q, "out": n["out"]}
NOPHOTO = set()  # death-certificate guide now gets an object-only photo (documents), never faces: see OVERRIDE
NOPHOTO |= set(["up-voter-enrolment-special-drive-ssr-2027", "passport-renewal-reissue-online-guide", "manipur-we-women-empowerment-shg-scheme", "gujarat-namo-lakshmi-yojana", "rajasthan-450-gas-cylinder-yojana", "rajasthan-kalibai-bheel-scooty-yojana"])  # 5 Dec audit: stock search gave wrong photos, keep the topic icon image
ART = set(NOPHOTO)  # custom drawn art guides: no stock photo (keep in sync with build.py ART)
MAX_EXTRA = int(os.environ.get("MAX_EXTRA", "8"))  # guides/schemes per run -> whole site covered gradually, nothing floods the quota
def items():
    import random, datetime
    import news, guides
    for n in news.NEWS: yield dict(n, out="img/news-")
    extra = [dict(g, out="img/guide-", en=dict(g["en"], summary=g["en"].get("intro", ""))) for g in guides.GUIDES]
    import build  # scheme list Y (runs a build; harmless here)
    for y in build.Y:
        e = build.view(y, "en")
        extra.append(dict(slug=y["slug"], cat=y["cat"], related="", out="img/", en=dict(title=e["name"], summary=e.get("short", ""))))
    random.Random(datetime.date.today().toordinal()).shuffle(extra)
    extra.sort(key=lambda x: (x["slug"] not in PRIORITY, x["out"] != "img/guide-"))  # replacements first  # guides first (shown on the homepage)
    for x in extra: yield x
def main():
    if not KEY: print("UNSPLASH_KEY missing"); return 0
    cp = "photos/credits.json"
    cred = json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else {}
    used = {c["id"] for c in cred.values() if "id" in c}
    os.makedirs("photos", exist_ok=True); got = extra = 0
    for n in items():
        have = os.path.exists(f"photos/{n['slug']}.jpg")
        if n['slug'] in ART: continue
        if have and not (n['slug'] in REFRESH and cred.get(n['slug'], {}).get('query') != REFRESH[n['slug']]): continue
        is_extra = n["out"] != "img/news-"
        if is_extra and extra >= MAX_EXTRA: break
        try: c = fetch(n, used)
        except Exception as ex: print("FAIL", n["slug"], ex); continue
        if is_extra: extra += 1
        if c: cred[n["slug"]] = c; used.add(c["id"]); got += 1; print("OK", n["slug"], "<-", c["query"], c["name"])
        else: print("no photo", n["slug"])
    json.dump(cred, open(cp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("new photos:", got)
if __name__ == "__main__": main()
