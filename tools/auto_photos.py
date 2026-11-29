# Auto real photos for khabar posts that have none yet. Runs in GitHub Actions (needs UNSPLASH_KEY; the dev sandbox cannot reach Unsplash).
# For every news item without photos/<slug>.jpg: search Unsplash (landscape, India-flavoured query), download, record credit in photos/credits.json.
# Then tools/apply_photos.py crops all photos/*.jpg to img/news-<slug>-{hi,en}.jpg. No photo found -> the emoji scene image stays (safe fallback).
import os, re, json, sys, urllib.request, urllib.parse
sys.path.insert(0, os.getcwd())
KEY = os.environ.get("UNSPLASH_KEY", "")
# topic words (in the English title/summary/related slug) -> search phrase. First match wins; always suffixed with "india".
TOPICS = [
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
OVERRIDE = {"aadhaar-update-guide": "indian man using smartphone",
            "tamil-nadu-free-milch-cow-goat-scheme-applications-17-december-2026": "indian woman cow village",
            "manipur-we-women-empowerment-shg-scheme": "indian women self help group",
            "bihar-asha-incentive-hike-payment": "indian health worker village"}
REJECT = {"Ee0P95h8nW4"}  # photo ids that were replaced on purpose
def query_for(n):
    if n.get("slug") in OVERRIDE: return OVERRIDE[n["slug"]]
    text = " ".join([n.get("slug", ""), n.get("related", ""), n["en"]["title"], n["en"].get("summary", ""), n["en"].get("desc", "")]).lower()
    for pat, q in TOPICS:
        if re.search(pat, text): return q + " india" if "india" not in q else q
    return CATQ.get(n.get("cat"), "india village people")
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
    for q in dict.fromkeys([q0] + ([] if n.get("slug") in OVERRIDE else [CATQ.get(n.get("cat"), q0), "india village people", "india street life"])):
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
ART = set()  # custom drawn art guides: no stock photo (keep in sync with build.py ART)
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
    extra.sort(key=lambda x: x["out"] != "img/guide-")  # guides first (shown on the homepage)
    for x in extra: yield x
def main():
    if not KEY: print("UNSPLASH_KEY missing"); return 0
    cp = "photos/credits.json"
    cred = json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else {}
    used = {c["id"] for c in cred.values() if "id" in c}
    os.makedirs("photos", exist_ok=True); got = extra = 0
    for n in items():
        if os.path.exists(f"photos/{n['slug']}.jpg") or n['slug'] in ART: continue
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
