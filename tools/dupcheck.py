# Duplicate content checker. Run after build.py: python3 tools/dupcheck.py
# FAIL (exit 1): same slug/title, same paragraph reused, or two items of one type very similar.
# WARN: fairly similar pairs (also news vs updates) - read both and merge/rewrite if they say the same thing.
import sys, re, itertools, collections
sys.path.insert(0, ".")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import build, news, guides, updates

def norm(s): return " ".join(re.findall(r"[a-z0-9₹]+", s.lower()))
def sh(s, n=5):
    w = norm(s).split(); return {" ".join(w[i:i+n]) for i in range(len(w)-n+1)}

docs = []  # (type, id, title, [paragraphs])
for y in build.Y:
    e = build.EN[y["slug"]]
    docs.append(("scheme", y["slug"], e["name"], [e["short"], e["about"]] + list(e["benefits"]) + list(e["elig"]) + list(e["steps"])))
for n in news.NEWS:
    docs.append(("news", n["slug"], n["en"]["title"], [n["en"]["summary"]] + n["en"]["body"]))
for g in guides.GUIDES:
    d = g["en"]; docs.append(("guide", g["slug"], d["title"], [d["intro"]] + d["steps"] + d["tips"]))
for i, u in enumerate(updates.ITEMS):
    docs.append(("update", f'{u["date"]}#{i}', u["en"][0], [u["en"][1], u["en"][2]]))

fail, warn = [], []
for key, label in ((1, "slug"), (2, "title")):
    c = collections.Counter((d[0], norm(d[key]) if key == 2 else d[key]) for d in docs)
    fail += [f"same {label} twice: {k}" for k, v in c.items() if v > 1]
seen = {}
for t, i, _, ps in docs:
    for p in ps:
        if len(norm(p).split()) >= 25:
            k = norm(p)
            if k in seen and seen[k] != (t, i): (fail if t != "scheme" else warn).append(f"same paragraph: {seen[k][1]} <> {i}")
            seen[k] = (t, i)
S = [(t, i, sh(" ".join(ps))) for t, i, _, ps in docs]
for (t1, i1, a), (t2, i2, b) in itertools.combinations(S, 2):
    if not a or not b or not (t1 == t2 or {t1, t2} == {"news", "update"}): continue
    sim = len(a & b) / min(len(a), len(b))
    if sim >= 0.5 and t1 == t2: fail.append(f"{sim:.0%} similar {t1}: {i1} <> {i2}")
    elif sim >= 0.2: warn.append(f"{sim:.0%} similar: {i1} <> {i2}")
for w in warn: print("WARN", w)
for f in fail: print("DUPLICATE", f)
print(f"checked {len(docs)} items | DUPLICATES: {len(fail)} | warnings: {len(warn)}")
sys.exit(1 if fail else 0)
