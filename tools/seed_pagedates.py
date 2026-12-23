# One-time helper (23 Dec 2026): fills pagedates.json from git history so pages get real dates.
#   yojana/<slug>: pub = first commit that mentions the slug
#   guides/<slug>: pub = first commit where the guide exists in guides.py, mod = last commit that changed it, h = content hash
# build.py keeps pagedates.json up to date after this (new pages get the build date; a guide's mod moves only when its text changes).
import json, subprocess, hashlib, os, sys
sys.path.insert(0, os.getcwd())
def git(*a): return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout
def ghash(g): return hashlib.sha1(json.dumps({k: g.get(k) for k in ("hi", "en", "src", "rel", "icon")}, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]
PD = json.load(open("pagedates.json")) if os.path.exists("pagedates.json") else {}
# guides: walk guides.py history oldest -> newest
for line in git("log", "--reverse", "--format=%H %as", "--", "guides.py").split("\n"):
    if not line: continue
    sha, day = line.split()
    ns = {}
    try: exec(compile(git("show", f"{sha}:guides.py"), "guides.py", "exec"), ns)
    except Exception: continue
    for g in ns.get("GUIDES", []):
        k = "guides/" + g["slug"]; h = ghash(g); r = PD.get(k)
        if not r: PD[k] = {"pub": day, "mod": day, "h": h}
        elif r["h"] != h: r["mod"] = day; r["h"] = h
# yojana: first commit mentioning the slug
SLUGS = [os.path.basename(f)[:-5] for f in git("ls-tree", "--name-only", "origin/main", "yojana/").split() if f.endswith(".html") and not f.endswith("index.html")]
for s in SLUGS:
    k = "yojana/" + s
    if k in PD: continue
    out = git("log", "--reverse", "--format=%as", "-S", s, "--", "*.py").split()
    PD[k] = {"pub": out[0] if out else "2026-11-15"}
json.dump(PD, open("pagedates.json", "w"), indent=0, sort_keys=True, ensure_ascii=False)
print(len(PD), "entries")
