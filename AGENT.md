# Daily content routine for ashayojana.com (Asha Yojana)

Owner: Prabhash (replies in Hinglish, wants short practical reports). The site is a bilingual (Hindi + English) static
guide to Indian government schemes, built by `build.py` from the data files. Live at https://ashayojana.com
(repo `onlinelaoweb-cpu/ashayojna`, GitHub Pages serves branch `main`). This branch (`source`) holds the generator.

## Goal each day
Add **5 to 10 new, genuinely useful scheme pages** (state or central), both languages, then publish.
Quality beats quantity: if you cannot find 5 schemes you can verify properly, add fewer and say so. Never pad.
Why: the site is new and goes for AdSense; thin or copied pages can get it marked as low-value/scaled content.

## What to add (priority order)
1. Real, currently running schemes with high search demand and payment/eligibility questions (pension, women cash
   benefit, farmer aid, scholarship, health cover, free power, gas cylinder, housing, ration, marriage aid, etc.).
2. States that have only 1-2 schemes (see "N योजनाएँ" counts on the home page) before big states.
3. Central schemes not yet on the site.
Skip anything already present (check `DAILY_LOG.md` and `grep -h 'slug=' data*.py` / `B("` lines) and anything
discontinued, renamed, or that you cannot confirm exists today.

## How to research (mandatory)
- Use WebSearch (and WebFetch where allowed). Government portals often block fetches; then rely on 2+ independent
  reputable sources (Vikaspedia, PIB, myScheme, state dept pages, major newspapers). Today's date is available from the
  `current_time` tool - do not trust old numbers; amounts and rules change.
- Write only facts you found. If unsure, hedge in the text ("रिपोर्टों के अनुसार" / "as per reports") and keep the
  generic warning NOTE. Never invent amounts, helpline numbers, URLs, dates, or eligibility rules.
- Official link: use a domain you saw in the sources. If unsure of the exact page, link the main official domain.
- Do not copy source text; write original, simple Hindi and clear English. Both languages must say the same thing.
- Each page should answer: what is it, benefits, who is eligible/not eligible, documents, step-by-step apply, FAQ,
  and a useful warning (e.g. "beware of agents asking money").

## How to add a page
Append a `B(...)` call to `data_daily.py` (full signature and many examples in `data8.py`; bilingual tuples are
`(hindi, english)`; list lengths are automatically kept equal). Then register tags:
`tags.TAGS["<slug>"] = "w d f e s b h g wid dis"` (space separated audience codes; see tags.py).
Slug convention: `<state-key>-<scheme-name>` (state keys are in `STATES` in build.py, e.g. up, bihar, mp). For central
schemes pass `None` as the state argument (central entries have `state=None`) and a slug like `central-<name>` or the official short name.
Category keys: kisan, swasthya, mahila, rozgar, bima, ghar (see CATS in data1.py).
Optional extras: `data9.EXTRA` / `data10.py` hold "how to check status" and "payment not received" sections - only add
those if you verified the steps.

## Build, check, publish
```
git clone <repo> && cd <repo>            # use add_repo with push access if the repo is not attached
git checkout source
python3 build.py && python3 check.py     # must print PROBLEMS: 0
# visual spot check (Playwright/chromium is preinstalled): open 2 new pages at 390px width, make sure nothing overflows
git worktree add ../pub main
cd ../pub && git rm -rq . && cp -a ../<repo>/site/. . && touch .nojekyll
git add -A && git commit -m "Daily: add N schemes (...)" && git push origin main
cd ../<repo> && update DAILY_LOG.md && git add -A && git commit -m "Log" && git push origin source
```
(Superseded 23 Dec 2026: do NOT set LASTMOD; sitemap dates come from pagedates.json, see 'Daily routine: dates' at the end.) Leave `UPD` alone unless you re-verified existing pages.
After pushing, confirm the remote hash equals the local one (`git ls-remote origin main`).
Commit trailers: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`.

## Log and report
Append to `DAILY_LOG.md`: date, slugs added, 1-2 source URLs per slug, anything skipped and why.
Final message (Hinglish, short): how many pages added, their names, anything uncertain or worth Prabhash checking.
If a step fails (build error, push denied), fix it or report exactly what failed; never force-push.

## Update 2026-11-16: daily task is now two parts
- Part A: 3-5 new verified pages (as above).
- Part B: re-verify 3-4 OLDER pages per day (pages from before 2026-11-16, oldest/thinnest and high-traffic central schemes first). Fix outdated facts, replace vague "as per reports" with verified facts where possible, expand thin sections, note sources checked. Discontinued/renamed schemes: say so or remove, and log. Do not bump the global UPD date; log refreshed slugs and a "could not verify" list in DAILY_LOG.md.
- Keep og-image.png (copied by build.py) and see TRAFFIC_PLAN.md. AI-detection evasion is not a goal; accuracy, sources and dates are.

## Update 2026-11-18: Part C = 1-2 'Taaza Khabar' posts daily (Google Discover + RSS)
- Add 1-2 short, verified news-update posts per day to `news.py` (NEWS list; fields in the file header). Topic: a real, dated development on a scheme (extension, instalment released, amount/rule change, deadline) found in an official/major source from the last days. Both hi+en, 3-4 short paragraphs, say what was NOT confirmed, list 2-3 sources, link `related` = an existing yojana slug. date = today (ISO). Never invent.
- Then run `python3 tools/make_images.py` (makes img/<slug>-<lang>.jpg for schemes AND news-<slug>-<lang>.jpg; commit img/), `python3 build.py && python3 check.py`. Pages: /khabar/<slug>.html, /en/khabar/..., feeds /feed.xml and /en/feed.xml, section index /khabar/index.html. Publish the same way (site/ includes img/).
- Always run make_images.py after adding new schemes too, otherwise their og:image 404s.
- If there is no genuinely new verified development that day, post fewer (0 is fine); never pad.

## Guides, scholarships and trust pages (added 2026-11-20)
- `guides.py` holds evergreen how-to guides (hi+en, fields in the file header). Each daily run may add 1 new guide to
  `guides.GUIDES` if it can verify the steps with 2+ sources (backlog ideas: Jan Dhan account, PAN-Aadhaar link, Voter ID
  correction, birth certificate, Ayushman card download, e-Shram card, Digilocker, Udyam registration, bank KYC update).
  Keep state-specific facts hedged. Link related yojana slugs in `rel`.
- Scholarship schemes (state-wise, with last dates when official) are a priority for Part A; category `rozgar`/`kisan`
  etc. are fine, scholarships go under the education category used in data1 CATS.
- `/status.html` is built from `data9.EXTRA` (status sections); `/checklist.html` is built from every scheme's docs/steps.
  `/how-we-verify.html` describes our method - do not claim anything there that the routine does not actually do.
- Every yojana page links to guides, status hub, checklist and "report a mistake" (mailto). Do not remove these.

## Discover readiness (added 22 Nov 2026)
- Guides now get per-guide share/Discover images (`img/guide-<slug>-<lang>.jpg`, made by `tools/make_images.py`) plus Article+HowTo schema. After adding a guide or khabar post ALWAYS run `python3 tools/make_images.py` and commit `img/`.
- NewsArticle/Article schema uses the PUBLISHER object (name, url, logo) and full ISO timestamps. Keep featured images 1200px wide.
- Do not add spam tactics (mass AI posts, adding strangers to WhatsApp groups).

## Push notifications (OneSignal, 22 Nov 2026)
- OneSignal app "Asha Yojana" (App ID in build.py `ONESIGNAL_APP_ID`); worker file `OneSignalSDKWorker.js` is written to site root by build.py. Slidedown prompt shows after 25s + a scroll, or via the footer bell button. Do not make it more aggressive (AdSense/UX).

- Daily routine: after adding khabar posts run `python3 tools/push_draft.py` (writes PUSH_TODAY.md with title/message/launch URL for the owner to paste into OneSignal; max 1-2 pushes/day) and commit it with SHARE_TODAY.md.

## Khabar images (22 Nov 2026)
- Khabar cards and article pages now show `img/news-<slug>-<lang>.jpg`, a topic scene made by `tools/make_images.py` (emoji scene, no headline text). For EVERY new khabar post add a specific 3-emoji entry to `SCENES` in tools/make_images.py (centre emoji = main topic) before running it; the category default is only a fallback. Never use a scene that misrepresents the news.
- Real photos: if `photos/<slug>.jpg` exists (original from Pexels, owner-supplied) and has a CROPS entry in tools/apply_photos.py, make_images.py uses it instead of the emoji scene. Keep credits in photos/CREDITS.md. Never take photos from news sites or Google Images.

## Auto photos (GitHub Action)
**PAUSED since 2026-12-06 (Unsplash production review pending; runs only by hand, do not re-enable or call the Unsplash API without the owner's word).** `.github/workflows/auto-photos.yml` used to run daily 13:00 IST (and on demand): `tools/auto_photos.py` finds Unsplash landscape photos (secret `UNSPLASH_KEY`) for khabar posts lacking `photos/<slug>.jpg`, saves credit in `photos/credits.json` (shown as "Photo: name / Unsplash" on the post), `tools/apply_photos.py` crops every `photos/*.jpg` (auto crop unless listed in CROPS), builds, checks, pushes `source` and publishes `main`. No photo found -> emoji scene stays. To pick a photo yourself, drop `photos/<slug>.jpg`; the Action skips slugs that already have one. Keep topic regexes in `TOPICS` updated.
Extra pages: the same Action also adds photos to guides and scheme pages, MAX_EXTRA=8 per run (random, seeded by date, no photo reused). Pages show a hero photo only when `photos/<slug>.jpg` exists; `photos/credits.json` `out` says where the cropped image goes (img/guide-, img/, img/news-).

## Auto photos trigger
The Action also runs on every push to `source` that changes news.py, so a new khabar gets its photo minutes after the daily routine pushes it (news items are fetched before guides/schemes).
Daily routine note: the photo Action pushes to `source` (photos/, img/) and publishes `main` too, so ALWAYS `git pull --rebase origin source` before pushing source and `git pull origin main` in the mainwt worktree before publishing. Do not delete photos/*.jpg or photos/credits.json.

## Traffic report (backup to Supermetrics)
`.github/workflows/traffic-report.yml` runs Mondays 09:30 IST: `tools/traffic_report.py` reads GA4 + Search Console read-only with a Google service account (secrets `GCP_SA_KEY`, `GA_PROPERTY_ID`) and commits `TRAFFIC_REPORT.md` to source. No secret = it skips. Never commit the key.

## Part D - Daily useful guides (added 2026-11-24, owner request)
Every daily run ALSO adds 2 to 3 new, unique, evergreen guides to `guides.GUIDES` on things people search every day for basic needs (not scheme news): documents and IDs (Aadhaar, PAN, voter ID, ration card, birth/death/income/caste/domicile certificate, driving licence, passport, DigiLocker, Udyam, e-Shram), banking and DBT (KYC update, Jan Dhan, UPI/fraud safety, pension life certificate), health and housing paperwork (Ayushman card, land record/khatauni check, electricity bill/connection), student basics (scholarship OTR, NSP status), and scam/fake-website warnings.
- Pick topics NOT already in guides.py (check slugs first; never repeat a topic). Mix categories across days.
- Verify with 2+ sources, at least one official (portal, PIB, department FAQ) where readable; fetch pages (search results give only titles). Write original Hindi + English, hedge anything state-specific or that sources disagree on, never invent fees, URLs, helplines or deadlines. If a topic cannot be verified (e.g. official portal blocked and only aggregators readable), drop it and pick another; 1 good guide beats 3 weak ones. Add `rel` = related yojana slugs.
- Fields: slug, icon, rel, src [(name,url)], hi/en: title, desc, intro, steps, docs, tips (see file header). After adding run `python3 tools/make_images.py`, `python3 build.py && python3 check.py`, then publish like the rest. Log guide slugs + sources + could-not-verify in DAILY_LOG.md.
- Done so far (23 guides, see guides.py slugs). Backlog ideas (28 Nov 2026): death certificate, ration card new/apply by state, Aadhaar mobile/address update steps refresh, PAN new/correction, EPF passbook/UAN activation, pension (PPO) status, caste/EWS certificate refresh, Ayushman card hospital list, bank account closure/complaint (RBI Ombudsman), cyber-fraud/fake loan app warning, post office savings account/PO apps, scholarship state portals, FASTag/e-challan basics, gas connection/KYC, e-Shram/Labour card benefits, school admission/TC documents, marriage certificate, NPS/APY statement. Pick topics not yet in guides.py.

SEO boost: `seo_boost.py` holds extra FAQ entries that mirror real Search Console queries (answers only from facts on the page, hedge otherwise). The daily routine may add more there; keep both hi and en.

## Search Console priorities (added 2026-11-25, owner approved)
- Part B: refresh these first (Google already shows them near top 10, so accuracy matters most): punjab-free-electricity, uttarakhand-nanda-gaura, telangana-mahalakshmi-free-bus, telangana-aarogyasri, pm-awas-yojana-gramin (33 impressions, position ~37: strengthen apply-online and documents sections), then the rest of the unrefreshed list.
- `seo_boost.py`: add FAQ entries (hi + en) that mirror real queries, answers only from facts already verified on the page: Gaura Devi Kanya Dhan spelling variants (gaura/gora devi, kanya dhan), 'free electricity units in punjab' / '300 unit conditions', 'delhi ayushman card for disabled', 'asha payment status bihar' only if page facts support it. Skip off-topic queries (e.g. 'funny ukhane').
- Pull queries via Supermetrics GW (sc-domain:ashayojana.com, report_type STANDARD) when available; GA4 property id 564355542. Early data is thin (1-3 impressions per query), so do not over-fit.

## Engagement features (scheme pages)
- build.py: `_jump` (jump nav), `_echeck` (tick-box eligibility checker, inline JS), 6 related cards (same state first, then category), home "Handy tools" grid. CSS at end of style.css.

## Deadlines page
- `deadlines.py` DEADLINES feeds /deadlines.html (hi+en). Daily routine: when a khabar post reports a dated last date (application/e-KYC/certificate), ALSO append a row (date, news slug, related slug, hi/en title+note). Only reported dates; past dates auto-hide at build and in the browser.

## Save, weekly, ask-a-question
- Scheme pages: save button (localStorage `ay_saved`, no login) + /saved.html (noindex, not in sitemap); /weekly.html = last 7 days of NEWS + deadlines in next 21 days (rebuilt on every publish, so keep the daily publish going); `_askq` mailto under FAQ.

## Savings schemes (added 2026-11-28)
PPF, SCSS, POMIS, NSC, KVP are in data_daily.py; calculators in calcs3.py. Rates are Oct-Dec 2026 and are reset every quarter: update facts, calcs3 defaults and the _SN note each quarter (1 Jan, 1 Apr, 1 Jul, 1 Oct).


## Owner update 2026-11-28: Part D and Part E are part of EVERY daily run
- Part D: 2-3 new guides daily (rules above). Guides with several weak points should be dropped, not published. Guides may be researched by subagents that write a `NEW=[dict(...)]` file; merge into guides.py, check hi/en list lengths match, run make_images + build + check.
- Part E: add 1-2 FAQ entries to seo_boost.py (facts already on the page), keep deadlines.py current (future dated last dates only), update small-savings rates each quarter (1 Jan/1 Apr/1 Jul/1 Oct), keep rel/related links between guides, schemes and khabar.

## Part A priority (added 2026-11-28, owner supplied official PDF)
- DONE 28 Nov (page exists). NDFDC "Divyangjan Swavalamban Yojana" (central concessional loans for persons with 40%+ disability, UDID needed, age 18+ [14+ for intellectual disability; no age limit for education loans], up to Rs 50 lakh, simple interest 5-9% self-employment / 5-7% home / 4% education, 10-year repayment, 1% rebate for women and non-OH PwD on self-employment loans up to Rs 50,000, applied via state channelising agencies). Source: NDFDC scheme guideline PDF (undated, owner-provided). Before writing the page confirm it is still running and how to apply from a second source (depwd.gov.in NDFDC page, myscheme.gov.in/schemes/sbstspddsy, Vikaspedia) and read the current NDFDC rates there; slug suggestion central-divyangjan-swavalamban-yojana.

## Part A/B priority from Search Console (2026-11-28) — do these in the daily run
1. Karnataka ration card e-KYC: on/after 1 Dec 2026 search for the latest status (deadline was 30 Nov). Update news `karnataka-ration-card-ekyc-deadline-30-november` and guide `ration-card-ekyc-name-add`; if no news found, say "status could not be verified". Do not invent an extension.
2. Bihar ASHA payment status: research official source (ASHA incentive/payment status check); update/create page only with verified steps; log if portal unreadable.
3. Optional new page: PMVVY (Pradhan Mantri Vaya Vandana Yojana) — site has no page; searched at pos 50-95.
Mark each DONE in DAILY_LOG.md when finished.

## Part D backlog from owner's audience list (2026-11-28) - DONE: dbt-payment-not-received-pfms-status-guide, education-loan-vidya-lakshmi-pm-vidyalaxmi-guide, pmay-beneficiary-list-name-check-guide (26 guides total)
Next, in this order (one-two per daily run, verify first, hedge unreadable portals):
1. ration card: new card / add name (state-wise portals, hedge) 2. marriage certificate online 3. startup/Stand-Up India loan 4. post office schemes + FD rates compare for seniors (quarterly facts) 5. vridha/vidhwa/divyang pension "kitni milti hai" state table (only verified states) 6. Skill India / free training 7. free laptop / scooty / coaching scheme list (state-wise, verified only) 8. how-to-check sarkari naukri result/admit card via official sites (NO live dates).
Never publish helpline numbers unless read on an official page. Guide cards need an icon mapping in build.py GSLUG (else emoji fallback).

## TOPIC MAP (owner decision 2026-11-28): "sarkari + daily-life utility", deep clusters, not random niches
Why: AI answers take generic "what is X" clicks. Win with things AI cannot do: calculators/tools, status + deadline pages, state-wise specifics, printable forms/checklists, fresh news. Do NOT drift into unrelated topics (sports, recipes, gadget reviews). Part D guides and new tools should pick from the 3 ACTIVE clusters below, rotating, until each has ~8-10 pieces; then open the next cluster.

ACTIVE CLUSTER 1 - Documents and sarkari services (hub: guides/index + a future /documents hub)
 Micro niches, one guide each (verify, hedge unreadable portals): ration card new/add name/e-KYC (e-KYC DONE), marriage certificate, death certificate, PAN new/correction, driving licence renewal/duplicate, Aadhaar mobile/address update refresh, caste/EWS refresh, name-change/gazette, lost document FIR/duplicate, passport renewal/police verification, domicile by state. Mini-micro: "status check", "rejection reasons", "fees (only if official page read)", "documents list", state-wise variants for the top 5 states.
 Done: aadhaar-update, income, caste-domicile, birth, voter-id, learner-licence, digilocker, passport-apply, land-record, electricity connection, pan-aadhaar-link, ration-card-ekyc.
ACTIVE CLUSTER 2 - Money and bank (DBT, KYC, savings, loans, fraud)
 Micro: payment-not-received (DONE), bank KYC (DONE), jan dhan (DONE), UPI fraud (DONE), education loan (DONE), startup/Stand-Up India loan, Mudra apply steps, FD vs post office schemes for seniors (quarterly), PPF/SSY/SCSS rate changes each quarter (calculators exist), EPF/UAN activation and passbook, pension PPO status, bank complaint/RBI ombudsman, fake loan app warning, cheque bounce/account closure basics. Mini-micro: "per-bank" KYC pages only if official facts available.
ACTIVE CLUSTER 3 - Education and scholarship
 Micro: NSP OTR (DONE), scholarship status/rejection reasons (state-wise: UP, Bihar, MP, Rajasthan, Maharashtra), post-matric/pre-matric pages exist, education loan (DONE), free coaching schemes, PM Internship (page exists), skill India/free training, student credit card by state, exam fee waiver schemes. Mini-micro: "kab aayegi" (disbursal timing) only with official or two-source facts.
NEXT CLUSTERS (open after the above reach ~8-10 each): 4 Health (Ayushman card download, hospital search path, mahila health), 5 Kisan and gaon (khatauni by state, mandi, KCC, fasal bima claim), 6 Jobs/exams how-to only (how to check result/admit card on official sites; never live dates), 7 Senior citizens (pension amounts per state table, life certificate, SCSS).
TOOLS to add (AI cannot replicate; also good for AdSense value): EMI/education loan EMI, pension amount estimator per state (verified only), document checklist per scheme (checklist.html exists - extend), eligibility checker (exists on scheme pages - extend), deadline calendar (exists), "will my payment come" checklist, scholarship eligibility finder.
Rule of thumb per run: 1 guide or tool in the active clusters + 1 state-wise page; log the cluster and micro niche in DAILY_LOG.md so we can see coverage.

## ROADMAP (owner approved 2026-11-28): see ROADMAP.md
Follow ROADMAP.md phases together with the TOPIC MAP. Daily run keeps doing Parts A-E; when a run has spare capacity, work on the current phase items (hubs, trust pages, tools, printable checklists, corrections log). Never publish anything about the owner's family or the Asha Techno Management Institute without the owner's exact approval.

## Search Console finding 2026-11-30 (owner exported "Crawled - currently not indexed", 52 pages) - Part B PRIORITY
- Most of the 52 are the 28 Nov batch (new guides/pages; Google usually needs 2-4 weeks, do nothing). "Page with redirect" (26) = http:// and www URLs redirecting to https, normal, ignore. feed.xml / weekly / calculators not being indexed is fine.
- Part B: refresh these OLDER thin pages FIRST (before any other Part B page), with verified facts + 2 sources, expand thin sections (eligibility, documents, steps, FAQ), remove vague hedges where a source confirms: tamilnadu-pudhumai-penn, karnataka-yuva-nidhi, odisha-madhu-babu-pension-yojana, haryana-chirayu-ayushman-bharat, mizoram-bana-kaih-handholding-scheme, post-office-monthly-income-scheme, ppf-public-provident-fund. Then thin recent ones: tamilnadu-tamil-pudhalvan, ap-stree-shakti-free-bus, central-divyangjan-swavalamban-yojana. Log each in DAILY_LOG.md; mark DONE.
- Do not add more thin/hedged-only pages while the not-indexed list is high; 1 solid page beats 3 weak ones. Keep adding internal links (home now shows latest 6 guides; every guide shows 4 more guides).
- DONE 1 Dec 2026: karnataka-yuva-nidhi, tamilnadu-pudhumai-penn, haryana-chirayu-ayushman-bharat, odisha-madhu-babu-pension-yojana (first run), mizoram-bana-kaih-handholding-scheme, post-office-monthly-income-scheme, ppf-public-provident-fund, tamilnadu-tamil-pudhalvan, ap-stree-shakti-free-bus, central-divyangjan-swavalamban-yojana (second run). Priority list complete; official portals were unreadable for all, so re-check when they open. Next quarter rates 1 Jan 2027 (PPF/POMIS).

## Search Console export 2026-12-01 (3 months, owner sent) - what to do with it
- Totals: ~47 clicks, ~6,600 impressions, 99% India (ignore other countries), mobile 32 clicks/pos 12, desktop 15 clicks/pos 21. Impressions jumped 29 Nov (3,334/day, 18 clicks).
- Zero-click pages ranking in top 10 (fix title/description/first paragraph so the snippet answers the query; do NOT add claims you cannot verify): NSP OTR guide (1,191 impressions for 'nsp otr', pos 9.3; title changed 1 Dec), Gaura/Gora Devi Kanya Dhan (934 impressions, 4 clicks, pos 7.4), Punjab free electricity (149, pos 9), Karnataka ration e-KYC khabar+guide (deadline 30 Nov passed: update status/extension from news, else say 'could not verify'), PM-KISAN e-KYC guide (85, pos 12; queries 'pm kisan kyc csc login' - only verified steps), Telangana Mahalakshmi bus (106, pos 7.6; queries on e-deluxe/express/super luxury bus: add FAQ ONLY if the page facts cover bus types), AP Stree Shakti (ultra deluxe bus queries), Bihar ASHA payment status (pos 6.9), PMAY-G apply online (pos 10-40).
- Long tail acronym queries (pmjjby, pmsby, pmvvy, pmmvy, pmsym; pos 50-100) will not move soon; keep FAQ full-form lines, do not spend time.
- Ignore 'test 123 pmmvy' (owner's own test).

## Part D backlog 2026-12-02 (owner idea): New voter registration (Form 6) guide + school voter-form FAQ
- Write guide `new-voter-registration-form-6-guide` (cluster 1, documents). Sources already read 2 Dec: The Week/PTI + Deccan Chronicle 4 Nov 2026 (UP drive, qualifying date 1 Jan 2027, Form 6 for names on no roll, ELCs), CBSE/ECI letter via KVS (13 Dec 2022: Form 6 on NVSP portal, four qualifying dates 1 Jan/1 Apr/1 Jul/1 Oct), ECI SVEEP manual July 2023 (Forms 6/6A/7/8 at colleges/high schools; Voter Helpline 1950). NOT verified: Form 6 document list, age-proof rules, current portal URL (Goa BLO patrika named tmp.eci.gov.in/voters-services-portal, voters.eci.gov.in unreadable), who fills Form 6A. Read an official page (ECI/CEO) for these before publishing; else drop.
- Owner's school-form text (parents asked for name/EPIC/mobile) came from an AI summary; the only HT item found is a 10 Mar 2019 Lucknow article. Do NOT claim the form is 'not compulsory' or what data it collects. A generic FAQ is fine: ask the school who receives the data; Aadhaar/bank details are not needed for voter enrolment ONLY if an official page says so.
- news.py now supports items without a scheme: set related="" and relguide="<guide slug>".

## Part F - "आज के सरकारी अपडेट" (owner approved 2026-12-03; TRIAL 3 Dec to 17 Dec 2026)
Part of EVERY daily run. Add up to 4-6 short items to `updates.py` (hi+en; format in its header), then build/publish as usual (/updates.html and /en/updates.html; last 14 days shown).
- ONLY things that directly affect ordinary people: new/changed rules (bank, ration, Aadhaar, PAN, pension, LPG, tax, telecom), last dates and extensions, cabinet decisions that change money/services/costs, official recruitment/exam notices (official source; no guessed dates).
- NOT: politics, statements, allegations, election promises, inaugurations, visits, MoUs, proposals presented as decisions, unverified viral claims.
- Each item: one official source or two reputable ones, fetched and read; what happened, what it means for you, source links. Fewer is fine (2 or even 0); never pad. Do not repeat items; a big topic still gets a full Taaza Khabar post instead (do not duplicate it here beyond one line).
- Log item headlines in DAILY_LOG.md and mention the count in the final report.
- On the first run on/after 17 Dec 2026: report Search Console / GA4 data for /updates.html (TRAFFIC_REPORT.md or Supermetrics) and ask the owner whether to continue. Notify him for this decision.

## Part G - Duplicate content check (owner request 2026-12-03, EVERY daily run)
After `build.py` + `check.py` and BEFORE publishing run `python3 tools/dupcheck.py` (compares English text and titles of schemes, news, guides, updates).
- Any DUPLICATE involving something added or changed today: merge, rewrite with distinct verified facts, or drop it, then rerun. Do not publish it.
- Read each WARN involving today's items. Also before writing any item, check that the same topic is not already on the site (a text checker cannot catch a reworded repeat).
- Do not game the score by shuffling words. Mention the result in DAILY_LOG.md and in the final report.

## Daily quantities - OWNER DECISION 2026-12-03 (overrides every earlier count in this file)
- Part A: 1 to 2 new scheme pages (0 is fine). Part B: 5 older pages per day (Search Console near-top-10 and thin pages first; also improve title/first line/FAQ so the snippet answers the query, using verified facts only). Part D: 1 guide.
- Part C (khabar), Part E, Part F, Part G unchanged. Quality over quantity. When Part B's old list is finished, continue with pages not verified for longest.

## Part D backlog 2026-12-04: Sarathi portal guide
- Search Console: 15+ "sarathi parivahan / sarathi portal / state selection" queries, position 6-9, 0 clicks. Decision: NO new guide, because `learner-driving-licence-online-guide` already covers Sarathi (select state/RTO, services, status) and a second page would be a thin duplicate.
- sarathi.parivahan.gov.in renders by JavaScript (fetch tool saw only title "SarathiOnWeb"); parivahan.gov.in blocked by robots. Official fee/age/document facts could not be read, so none were added.
- Next: if the guide stays flat in Search Console on the 14 Dec re-check, adjust its title/description to the query wording ("Sarathi Parivahan portal") using only facts already in the guide.
- 2026-12-04 update: owner sent Sarathi screenshots (home, UP Licence-Menu, UP contactless notice, mobile-update popup, fraud warning). Added to existing learner-licence guide only (state selection, menu list, fraud warning, mobile update, UP contactless note). Still no separate Sarathi guide.

## Part H - Photo request list for the owner (owner request 2026-12-06, EVERY daily run that adds khabar posts)
- Auto-photos is paused (no Unsplash API). The owner downloads photos by hand from the Unsplash or Pexels WEBSITES and sends them in chat.
- After adding khabar posts, send ONE push notification (exception to "push only on failure") wrapped in <routine_summary>: first sentence "Aaj ki khabar ke liye photo chahiye (optional)." then for each new khabar post: slug, Hindi/English title, one-line tagline, 2-3 English search keywords for Unsplash/Pexels (landscape photo, no clear faces, no logos or text), and the filename `photos/<slug>.jpg`. Put the same list in the final message and in SHARE_TODAY.md under a heading "Photo list".
- Never fetch photos from any API. When the owner sends a photo: save it as `photos/<slug>.jpg`, run tools/apply_photos.py (crops to 1200x630), add a credit line in photos/CREDITS.md (source site, photographer if known), build, check, publish. Without a photo the site's make_images scene stays.

## Part I - AdSense "Low-value content" fix (owner OK 2026-12-06, EVERY daily run until told otherwise)
- AdSense status: Needs attention, Low-value content. Read ADSENSE_AUDIT.md. In Part B, take the 5 pages from its "30 weakest" list first (tick them off in DAILY_LOG.md), using only verified facts.
- Khabar posts: 350+ words with "kya matlab hai aapke liye"; no short rewrites. Prefer 1-2 strong posts over 3 thin ones.
- Do not add new thin pages. Never request AdSense review; owner decides after 3-4 weeks.

## Part I addendum - Search Console data 2026-12-06 (owner export, 3 months to 4 Dec)
- Growth: 0 clicks on 19 Nov -> 51 on 30 Nov, then 32-42 a day; 243 clicks, ~26k impressions, average position ~9.5. India 239 clicks, mobile 76%.
- Biggest impression/low-click pages (improve with verified facts, answer the query in the first lines; titles of 1-3 were already changed 4-5 Dec, do not rewrite again before the 14 Dec re-check): en/guides/nsp-otr-scholarship-status-guide (4,025 imp, 1 click), yojana/uttarakhand-nanda-gaura (2,239 imp, 0.45% CTR, many spellings), guides/birth-certificate-online-guide (650 imp, 0.46%), en/yojana/karnataka-yuva-nidhi (641 imp), en/guides/pm-kisan-ekyc-guide (405 imp, 0 clicks), guides/learner-driving-licence-online-guide (272 imp).
- Query clusters worth a FAQ or tip (only with verified facts): "pm kisan csc / kyc csc login" (many variants), "birth certificate kitne din me banta hai" (dozens of variants), "karnataka ration card ekyc last date", "tnahschemes.gov.in", "sarathi parivahan state selection", "form 8 voter id correction".
- Ignore junk queries (pasted SMS texts, single words like yes/ho/up).
- AdSense (6 Dec): status Needs attention - Low-value content; ads.txt Authorised. Traffic growth helps the "user interest" signal; the content fixes in this part still come first.

## Part I addendum 2 - Search Console export 2026-12-08 (owner, 3 months to 5 Dec; Web only)
- Totals: 305 clicks, 30,122 impressions, CTR ~1%, avg position ~9-10; India 299 clicks; mobile 242 / desktop 62. 19 Nov 0 clicks -> 30 Nov 51 clicks (5,647 imp) -> 32-42/day -> 5 Dec record 62 clicks (CTR 1.56%).
- What wins: dated Taaza Khabar with a deadline (TN free cow-goat 17 Dec: 20 clicks; Maharashtra rabi crop insurance 15 Dec: 20 clicks, pos 4; CTR 2-5%). Keep posting verified, dated khabar; guides get lower CTR.
- Do NOT change titles again before the 14 Dec re-check: nsp-otr guide (en 4,324 imp / 3 clicks, query 'nsp otr' 3,099 imp), karnataka-yuva-nidhi en (692 imp / 1 click); both titles changed 5 Dec, effect not yet in this data.
- Part B/E picks (verified facts only, answer the query in the first lines or FAQ):
  1. uttarakhand-nanda-gaura hi: 2,291 imp, 10 clicks; spelling variants gaura/gora/gauri/nanda devi/kanya dhan -> FAQ/first-line wording ('Nanda Gaura Devi Kanya Dhan, also written Gaura/Gora Devi').
  2. birth-certificate-online-guide: 40+ 'kitne din me banta hai' variants (hi 767 imp, 3 clicks, pos 6.8) -> put the verified time answer first; do not invent days, hedge by state.
  3. central-vb-g-ram-g (hi 421 imp, 16 clicks; en 36 imp): add spelling variants (vb ji ram ji, bb ji ram ji, v ram ji, 'VB-G RAM G') in FAQ/intro; en page needs a stronger first line.
  4. pm-kisan-ekyc-guide en: 454 imp, 0 clicks, pos 11.5 (queries 'pm kisan kyc csc login'); only verified steps.
  5. tamil-nadu animal husbandry/free cow-goat: queries 'tnahschemes tn gov in' (73 imp, 5 clicks), 'free goat scheme tamilnadu apply online'; link/steps only if the portal is read.
  6. maharashtra crop insurance last date queries (pos 2-3): refresh the khabar when dates change.
- Ignore: pasted SMS texts (Chirayu, PMSBY), 'yes', 'ho', 'up', acronym queries at position 60-90 (pmjjby, pmvvy, pmsby).
- Next export check: 14 Dec (title changes of 4-5 Dec) and every Monday.

## WhatsApp share posts in Hindi (owner decision 2026-12-09)
- SHARE_TODAY.md posts and the share posts in the final report are written in pure Hindi (Devanagari), not Hinglish. Names of apps/portals (e.g. RajSSP) may stay as they are. Last line: 'और योजनाएँ: https://ashayojana.com'. Same limits as before (2-3 posts, under 400 characters, verified facts only). The rest of the report to the owner stays Hinglish.

## Part I addendum 3 - Search Console export 2026-12-09 (owner, 28 days to 7 Dec; Web)
- Totals: 446 clicks, 40,753 impressions; 7 Dec record 81 clicks. Growth continues; dated khabar with deadlines still win (TN free cow-goat, Maharashtra rabi insurance).
- Done 9 Dec: central-vb-g-ram-g got a spelling-variant FAQ (VB-G RAM G / VB Ji Ram Ji / V Ram Ji), hi + en, only page facts.
- Still open (verified facts only): nanda-gaura spellings, birth-certificate 'kitne din' answer first, pm-kisan-ekyc en, TN goat scheme steps, karnataka yuva nidhi en.
- Keep the 14 Dec re-check for nsp-otr and birth-certificate titles; no title rewrites before it.
- UTM rule (owner OK 2026-12-09): every ashayojana.com link in SHARE_TODAY.md and in the report's share posts ends with `?utm_source=whatsapp&utm_medium=channel&utm_campaign=daily` (homepage: `/?utm_...`). Do not put UTM in canonical URLs, sitemap or internal links.
- State hub pages now get a data-driven intro from build.py (count, categories, first 6 schemes, verification note); never replace it with invented text.
- AdSense loader is NOT included on 404, saved, checklist, contact (hi+en): see NOADS in build.py (owner OK 2026-12-10). Do not re-add.

## Part I addendum 4 - Search Console export 2026-12-10 (owner, 3 months to 8 Dec; Web)
- Totals: 511 clicks, 45,253 impressions, CTR 1.13%; last 7 days 378 clicks / 28,779 imp; 7 Dec 81 clicks, 8 Dec 65. India 501 clicks; mobile 426 / desktop 83.
- Indexing (Page indexing report): Indexed 491, Not indexed 170 (5-7 Dec); was 322 indexed on 17 Nov, 400 on 28 Nov. Not-indexed reasons: Discovered - currently not indexed 66 (validation started), Alternative page with proper canonical 61, Page with redirect 32 (http->https URLs; normal), Crawled - currently not indexed 9, Excluded by noindex 2 (404/saved pages; intended).
- Action: add internal links (khabar/guides/home) to scheme pages that are only 'Discovered'; do NOT add new thin pages. Ask owner for the per-reason URL lists (Page indexing > reason > Export) when deciding which pages to improve.
- Top pages: central-vb-g-ram-g 90 clicks; EN TN free cow-goat khabar 41 clicks (English queries dominate; hi khabar only 6 imp); EN Maharashtra rabi insurance 22; new-electricity guide 16; death-certificate guide 12 (21-day answer already on page).
- VB-G RAM G: many misspellings (vv/bb/vbg/vb ji ram ji, 'वी बी जी राम जी नरेगा' CTR 21.9%). Variants added to FAQ 10 Dec. Do not add more FAQ rows; page is fine.
- Still open: nanda-gaura (2,291 imp, 10 clicks), nsp-otr en (4,834 imp, 4 clicks), karnataka-yuva-nidhi en (912 imp, 4 clicks); titles stay unchanged until the 14 Dec re-check.
- Junk queries to ignore: pasted SMS texts (HKRNL Chirayu, PMSBY), 'yes', 'ha', 'ho', 'up', 'test 123 pmmvy', pmjjby/pmsby acronyms at position 50-90.
- 10 Dec GSC 'Crawled - currently not indexed' (9 URLs, crawled 8-9 Dec = recent, wait): en/updates, en guides pmay-beneficiary-list / post-office-savings-account / jan-dhan-account-opening, en post-office-monthly-income, apaar-id-student-guide (hi+en), feed.xml (hi+en; feeds are not meant to be indexed). Pages are 400-2,200 words, not thin. Only post-office-savings-account-guide (~415 words) is short: in a Part B slot expand it (hi+en) with verified facts from indiapost.gov.in only. Re-check these 9 on 24 Dec; do not rewrite the rest.

## Part I addendum 5 - Search Console export 2026-12-11 (owner, 3 months to 9 Dec; Web)
- Totals: 574 clicks, 48,681 impressions (mobile 487 / desktop 85 / tablet 2; India 564). Daily clicks 7 Dec 81, 8 Dec 65, 9 Dec 63; CTR up to 1.84% on 9 Dec, but impressions fell 5,645 -> 4,500 -> 3,428 and avg position 9.0 -> 11.9 (latest day may be partial; re-check on 14 Dec before reacting).
- Top pages: central-vb-g-ram-g 123 clicks (2.7% CTR); EN TN cow-goat khabar 44; EN Maharashtra rabi insurance 22; death-certificate guide hi 17 (+en 8); new-electricity guide 16; pm-matru-vandana 12.
- Top queries: 'vb ji ram ji' 18 clicks, 'वीबी जी राम जी' 16, tnahschemes 9, 'वी बी जी राम जी नरेगा' 7. Everything else is long-tail with 1 click.
- Keep: dated khabar with a deadline; VB-G RAM G page as is; do not touch nsp-otr / nanda-gaura / yuva-nidhi titles before the 14 Dec re-check.

## Part I addendum 6 - Search Console export 2026-12-12 (owner, 3 months to 10 Dec; Web)
- Totals: 597 clicks, 49.7k impressions (mobile 508 / desktop 87; India 587). Daily 10 Dec: 23 clicks, 2,414 impressions, pos 11.4. Impressions have now fallen 4 days in a row (7 Dec 5,645 -> 4,500 -> 3,428 -> 2,414); latest day may be partial and 30 Nov-7 Dec may have been a news/VB-G spike decaying. Do NOT react before the 14 Dec export; if 11-13 Dec stay near 2-3k impressions, the plateau is the real baseline.
- Top pages: central-vb-g-ram-g 128 clicks; EN TN cow-goat khabar 45; EN Maharashtra rabi insurance 22; death-certificate guide hi 20 (+en 8, up after the 11 Dec short answer was added only from 11 Dec, so too early to credit); new-electricity guide 16; uttarakhand-old-age-pension 14.
- Biggest CTR gap: EN nsp-otr guide 5,043 impressions, 6 clicks (0.12%, pos 9.6); 'nsp otr' query 3,349 impressions 1 click. Title decision still waits for 14 Dec.
- Other gaps (impressions, ~0 clicks): hi guide birth-certificate 929 imp / 4 clicks; EN yuva-nidhi 1,032 imp / 4 clicks; uttarakhand-nanda-gaura hi 2,291 imp / 10 clicks (0.44%); EN pm-kisan-ekyc guide 676 imp / 0 clicks (pos 10.8).
- Core Web Vitals shows no data in GSC (too little traffic), not an error.

## Part I addendum 7 - Facebook share posts (owner OK 2026-12-13)
- The owner now has a Facebook Page (facebook.com/ashayojana). Every day SHARE_TODAY.md has TWO sections: "# WHATSAPP (channel)" (2-3 posts) and "# FACEBOOK (Asha Yojana Page ...)" with the SAME 2-3 posts as FB-1..FB-3.
- Facebook UTM: `?utm_source=facebook&utm_medium=page&utm_campaign=daily` (homepage as `/?utm_...`). WhatsApp keeps `utm_source=whatsapp&utm_medium=channel&utm_campaign=daily`. Same Hindi text, same verified-facts rule, last line 'और योजनाएँ: <homepage + UTM>'.
- The final report to the owner shows both sets, each in its own code block, WhatsApp first.
- Never mention the owner's name, phone, other Pages or ATMI/Guide House in any post. The Page is anonymous. Do not suggest sharing from his personal profile, adding friends, boosting, or connecting WhatsApp/Instagram to the Page.
- Facebook Page cannot be posted to by the agent; the owner pastes the text by hand.

## Short share links (owner OK 2026-12-14; replaces the long UTM links in Part I addenda 3 and 7)
- Share posts (SHARE_TODAY.md and the final report) must NOT show UTM tags. Use short links: WhatsApp `https://ashayojana.com/w/<code>/`, Facebook `https://ashayojana.com/f/<code>/`; last line `और योजनाएँ: https://ashayojana.com/w/` (Facebook: `/f/`).
- For every page shared today add `"<code>": "<site path>"` to `shortlinks.py` LINKS (short lowercase English code, not used before). build.py creates the redirect pages, which add the same UTM tags as before. So pick the share posts and add the codes BEFORE the build and publish.
- Never remove or reuse an old code: links already posted must keep working.

## Part H2 - Daily auto-photo run (owner decision 2026-12-18; replaces "auto-photos paused" for khabar only)
- After the daily publish (khabar posts live on main), trigger the Unsplash photo workflow ONCE by hand: `gh api -X POST repos/onlinelaoweb-cpu/ashayojna/actions/workflows/426300131/dispatches -f ref=source`, poll `gh api "repos/onlinelaoweb-cpu/ashayojna/actions/runs?per_page=1&event=workflow_dispatch"` until completed, then `git pull --rebase origin source` and `git -C ../pub pull origin main` and confirm photos/<slug>.jpg exist for today's khabar slugs.
- The workflow has MAX_EXTRA "0": it only photographs khabar posts that have none (never guides/schemes). Its push/schedule triggers stay commented out, so the API is "off" except for this one daily dispatch. Do NOT re-enable the triggers or raise MAX_EXTRA. Skip the dispatch if no khabar post was added that day.
- Photos are a nice-to-have: if the run fails or finds no photo, say so in the report; the emoji scene stays. If the owner sent a photo by hand for a slug, the workflow skips it.
- Because the workflow pushes to source and main, always `git pull --rebase origin source` before pushing source afterwards.

## Share post rule (owner screenshot 2026-12-18)
- Facebook/WhatsApp build the link preview from the FIRST URL in the post text. Never write a portal domain (e.g. scholarship.odisha.gov.in) in the post body; say "official portal" in words. The only URLs in a share post are our short link (line 4) and the final 'और योजनाएँ' link, so the preview shows our own photo card.

## Home banner (20 Dec 2026, owner request)
- Hindi home page shows `img/home-banner-v2*.{jpg,webp}` above the hero, and `img/home-banner-v2.jpg` (1600x738) is the Hindi home share image (og:image, also used by the /w/ and /f/ share links). Keep these files and the `hbanner` block in build.py; English home keeps og-image.png.

## Audit fixes (23 Dec 2026, owner approved)
- Real dates: `pagedates.json` (commit it) holds first-publish dates and content fingerprints. build.py fills sitemap `<lastmod>` and schema datePublished/dateModified from it: yojana = VERIFIED iso, khabar = post date, guides = date their text last changed, other pages = date their content last changed. New pages get the build date (IST). Do not hand-edit dates there; `LASTMOD` no longer drives the sitemap. `tools/seed_pagedates.py` was a one-time seed from git history.
- Khabar posts whose last date (from deadlines.py rows for that post, or a `last-date-<d>-<month>-<yyyy>` slug) has passed get a "आख़िरी तारीख़ निकल चुकी है" note automatically at build.
- build.py writes a WebP copy of every JPG in site/img and site/img/t; on-page <img> use WebP, og:image and JSON-LD keep JPG. Keep making JPGs as before.
- New static page `terms` (Terms of Use, hi+en, footer link); Contact page expanded. Edit them in static_hi.py / static_en.py.

## Daily routine: dates (owner OK 2026-12-23; overrides every older LASTMOD instruction in this file and in the task prompt)
- Do NOT edit `LASTMOD` in build.py any more; sitemap lastmod and schema dates are generated from `pagedates.json`.
- After `python3 build.py`, commit `pagedates.json` together with the other source changes. Never edit its dates by hand.
- Last dates for a khabar post come from its row in `deadlines.py` (or a `last-date-<d>-<month>-<yyyy>` slug); build.py adds the 'last date has passed' note by itself, so keep those rows correct.
- Set a per-page `VERIFIED` date only when the page was truly re-verified that day (for yojana pages it also drives sitemap lastmod and schema dateModified).
- English home (23 Dec 2026, owner request): shows `img/home-banner-en*.{jpg,webp}` (1600x738, Gemini mark cropped off) in the same `hbanner` block; English og:image stays og-image.png.

## Part I addendum 8 - Search Console export 2026-12-25 (owner, 3 months to 22 Dec; Web only)
- Totals: 760 clicks, 67.9k impressions, CTR 1.1%; India 749 clicks; mobile 654 / desktop 104 (desktop pos 17.5 vs mobile 9.4). Peak 7 Dec 81 clicks; last 7 days ~10 clicks and ~1,150 impressions a day (about -85% from peak), average position drifted from ~9-10 to ~13-16. Do not panic: new-page boost and trending topics (VB-G RAM G, TN cow-goat) are cooling; 24-31 Dec is also slow. central-vb-g-ram-g alone = 150 clicks (20%).
- Part B priority list for the next 3-4 days (verified facts only, answer the query in title/first line/FAQ; no invented amounts or dates; nothing is written before the sources are read):
  1. en/guides/nsp-otr-scholarship-status-guide (5,292 imp, 7 clicks, pos 9.7; 50+ variants: how to know OTR number, forgot OTR, OTR eKYC/face, login, CSC).
  2. TN free milch cow-goat: the khabar (5,370 imp, 46 clicks) is past its 17 Dec last date; build an evergreen yojana page (status, portal, how to apply) + Hindi; queries 'tnahschemes', 'free goat scheme tamilnadu apply online'.
  3. uttarakhand-nanda-gaura (2,538 imp, 13 clicks): spelling variants gaura/gora/gauri/nanda devi/kanya dhan in title/first line, latest last-date status.
  4. birth-certificate-online-guide (hi 943 imp, 4 clicks) and death-certificate-registration-guide: put the verified 'kitne din' answer in the title/first line, hedge by state.
  5. en/yojana/karnataka-yuva-nidhi (1,097 imp, 4 clicks): 'is it stopped / amount' FAQ from current news.
  6. PFMS error wording (frozen, pending at PFMS, not sent to PFMS, data not found on PFMS): FAQ in dbt-payment-not-received-pfms-status-guide (pos 5.4) only if an official or two-source meaning is read.
  7. central-nikshay-poshan-yojana and pm-matru-vandana-yojana: 'paisa/kist kab aayegi' answers from official sources only.
  8. Update status on expired deadlines that still rank: maharashtra-rabi-crop-insurance (15 Dec), rajasthan-pension-annual-verification, karnataka ration e-KYC; en/guides/pm-kisan-ekyc-guide (677 imp, 0 clicks).
- Smaller: 'mahila shetkari praman patra' (Maharashtra), 'pension kab aayegi' (consider a state-wise official-date tracker inside kist.html), marriage-certificate guide title ('kahan aur kaise banta hai').
- Ignore: foreign-country impressions (Brazil, Argentina, Vietnam...), pasted SMS queries, acronym queries at position 60-90 (pmjjby, pmsby, pmvvy), http:// URL variants.
- Owner to send next: Discover performance export and the Page indexing export (re-check of the 9 'crawled - not indexed' pages was due 24 Dec).
- Owner posters (26 Dec 2026): a khabar can show a full portrait poster per language as its hero: put img/poster-news-<slug>-<lang>.jpg (1200x1600, Gemini mark removed). build.py _nposter uses it; cards/og keep img/news-<slug>-<lang>.jpg. Per-language crops: photos/<lang>/<slug>.jpg + LANGCROPS in tools/apply_photos.py.
- Image cache-busting (26 Dec 2026, owner request): build.py ends with a pass that adds ?v=<md5 of the file> to every /img/ URL in site/*.html (src, srcset, og:image, JSON-LD). Replaced photos with the same file name now show at once. Keep it last, after shortlinks.

## 26 Dec 2026 (owner approved): share images, captions, layout
- 16:9 share images: after `tools/make_images.py` / `tools/apply_photos.py` (new photos, news, guides), run `python3 tools/og_images.py`
  (about 2 min) before `build.py`. It writes img/og/<same name> at 1200x675 (generated cards padded, photos re-cropped inside the
  reviewed 630 crop) and img/og/state-<key>-<lang>.jpg. build.py uses img/og/ for og:image and lists it first in JSON-LD; when a
  file is missing it falls back to the 1200x630 image, so nothing breaks. Commit img/og/.
- Owner-supplied (Gemini/AI) photos: credits.json name "Owner-supplied" -> page shows a small "प्रतीकात्मक तस्वीर" /
  "Representative image" caption under the hero automatically. Keep that name for every owner photo.
- Share/save row now sits after the hero and the first text block (build.py _place_tshare); yojana pages show a "ताज़ा अपडेट"
  box with the newest khabar whose `related` is that scheme (build.py _latest). Set `related` on every khabar that is about a scheme.

## Low-value clean-up (27 Dec 2026, owner approved) - prune.py
- `prune.py` MERGED: thin/superseded khabar folded into a newer page; build makes the old hi+en URL an instant redirect (canonical + meta refresh) and drops the post from lists, feeds and sitemap. NOINDEX: old expired short posts kept for old links, noindex, out of sitemap/feeds. Never delete entries.
- When a new khabar supersedes an older one on the same topic (new extension, next instalment), prefer updating the newer post and add the older slug to MERGED instead of leaving a chain of short posts.
- State hubs with fewer than 3 schemes are noindex automatically until the state gets a 3rd scheme. State hubs now show an at-a-glance table (first fact of each scheme, audience tags, official site), state news, upcoming dates and guides, all built from existing data.
- Eligibility checker (find.html, 27 Dec 2026): rules in `elig.py` (age, gender, income ceiling, occupation, caste, needs, closed), taken only from each scheme page's eligibility lines; null = not stated. When you add a scheme, add its ELIG line from the verified eligibility; when a scheme closes to new applicants set "closed": True. Audience tags (tags.py) are used as a soft "made for people like you" signal.

## Part I addendum 9 - Search Console export 2026-12-31 (owner, 6 months to 29 Dec; Web)
- Totals: 931 clicks, 79.2k impressions (India 918); mobile 808 / desktop 120 (desktop pos 19.3 vs mobile 8.9). Recovery after the 20 Dec low (4 clicks): 24-29 Dec 22, 22, 28, 20, 23, 41 clicks; 29 Dec 41 clicks, CTR 2.07%, position 7.7 (best since launch). Fresh dated khabar and corrected pages are working; keep the daily routine.
- Top pages: central-vb-g-ram-g 240 clicks (2.5%); EN TN cow-goat khabar 47 (past 17 Dec, 5,402 imp); death-certificate guide hi 35 (+en 8); EN manipur-we-women-empowerment 26 (3.4%); EN Maharashtra rabi insurance 22; Bihar ASHA incentive page 22 en + 5 hi; EN Himachal Sukh Swasthya khabar 22 clicks on only 297 imp (7.4%, posted 28 Dec: fast khabar on a 1 Jan change wins).
- Biggest gaps (impressions, almost no clicks): EN nsp-otr guide 5,475 imp / 7 clicks (0.13%, pos 9.7); uttarakhand-nanda-gaura 2,714 / 14; EN karnataka-yuva-nidhi 1,136 / 4; birth-certificate-online-guide hi 962 / 4; EN pm-kisan-ekyc-guide 680 / 0; pm-matru-vandana hi 1,740 / 14 (pos 11.5).
- Past-deadline khabar still shown: nsp-scholarships-30-november, punjab-mawan-dhiyan second instalment, jeevan-pramaan 30 Nov, rajasthan scooty 31 Dec (auto 'last date passed' note applies; consider MERGED/NOINDEX in prune.py if they stay zero-click).
- Query ideas with verified-facts-only FAQ potential: 'death certificate kitne din' (already answered on page), 'tb patient paisa kab milega' (central-nikshay-poshan, 15 clicks), 'mnssby hp gov in' (15 clicks: himachal-sukh-shiksha page), 'asha payment status check bihar mobile number', 'mahila shetkari praman patra', 'ayushman card for widow/disabled in delhi'.
- Ignore: foreign countries (Brazil, Argentina, Vietnam...), pasted SMS queries, acronym queries at position 60-90.

## Part I addendum 10 - Page indexing export 2026-12-31 (owner, data to 28 Dec)
- Indexed 624 (322 on 17 Nov, 400 on 28 Nov, 491 on 5 Dec, 567 on 15 Dec); not indexed 229. Sitemap has 704 URLs, so about 89% of the sitemap is indexed. Indexed count rose every week; not-indexed oscillates 152-231.
- Reasons: Discovered - currently not indexed 123 (validation started; the main gap), Alternative page with proper canonical 62, Page with redirect 33 (http->https and merged-khabar stubs, normal), Crawled - currently not indexed 8 (was 9 on 10 Dec), Excluded by noindex 3 (404/saved, intended). No non-critical issues; sitemap read OK.
- Action: Discovered 123 = Google knows the URL but has not crawled it yet (low crawl priority on a young site). Do not add pages; keep internal links to newest scheme/guide/khabar pages (home, hubs, related cards) and keep the daily cadence. Ask the owner for the per-reason URL lists (Page indexing > reason > Export) for Discovered and Crawled-not-indexed before deciding which pages to improve; check whether /w/ and /f/ short-link pages appear in the 62 'Alternative page' or the Discovered list.

## Part I addendum 11 - 'Discovered - currently not indexed' list (owner export 2026-12-31, 123 URLs, 28 Dec)
- Analysis: 117 of the 123 are real, indexable pages that ARE in the sitemap (80 Hindi: 41 yojana, 17 khabar, 16 guides; 43 English). 4 are merged-khabar redirect stubs (harmless), 2 noindex. All 117 have 5+ internal inbound links (median 8), so they are not orphans: Google simply has not crawled them yet (last crawled 1970 = never). 25 of them date from the 15 Nov launch day; 60 have no first-publish key in pagedates.json (older pages). Affected count rose 66 (1 Dec) -> 128 (22 Dec) because pages are added faster than Google crawls.
- Not a content-quality problem. Actions: (1) owner uses URL Inspection > Request indexing, about 10 a day, for the best of the list; (2) a home-page block 'recently refreshed schemes' (links to the 12 newest VERIFIED pages) could raise crawl priority (not built yet; build only if owner agrees); (3) do not add more pages in bulk; keep daily cadence; (4) re-check the count on 14 Jan 2027.
- First 10 for owner to request (high search demand): yojana/chhattisgarh-mahtari-vandan, yojana/jharkhand-maiyan-samman, yojana/odisha-subhadra, yojana/up-scholarship, yojana/central-pm-vidyalaxmi, yojana/rajasthan-450-gas-cylinder-yojana, yojana/telangana-mahalakshmi-free-bus, yojana/up-kanya-sumangala-yojana, guides/pm-kisan-ekyc-guide, guides/ayushman-card-download-guide.

## Share posts: Unsplash link when no photo (owner 2026-01-01)
- In SHARE_TODAY.md and the final report, every share post (WhatsApp and Facebook) whose page has no photos/<slug>.jpg gets an extra line right after its 'पूरी जानकारी' link: `(Photo – Unsplash: https://unsplash.com/s/photos/<2-3-keywords-hyphenated>)`. The line is outside the post text (owner pastes only the post). The owner downloads the photo by hand and sends it. No link needed for posts whose page already has a photo.

## Eligibility checker test suite (2 Jan 2027)
- Duet keeps a private test suite for find.html (repo asha-yojana-elig-tests, 1,574 tests, verified on source b0a9996f / main c7406bc). Whenever elig.py or the checker JS in build.py changes, give the commit hash (source and main) in the final report so Duet can re-run it. Rule fields added so far: closed, tg, alt, agq, need girl_young / girl_q; see the comments at the top of elig.py.

## Part I addendum 12 - Search Console export 2027-01-02 (owner, 3 months to 31 Dec; Web)
- Totals: 1,011 clicks, ~83k impressions, CTR ~1.2%; India 995 clicks (ignore foreign impressions: Brazil 579, Argentina 262, Vietnam, Pakistan... 0 clicks). Mobile 885 clicks / pos 8.7; desktop 124 / pos 19.6.
- Recovery is real: 18-24 Dec = 82 clicks; 25-31 Dec = 215 clicks (about 30 a day, 2.6x). 31 Dec: 45 clicks, CTR 2.25%, position 8.1 (best since launch). Impressions still about 1.5-2k a day, far below the 7 Dec peak (5.6k), so growth is from CTR and position, not volume.
- Top pages: central-vb-g-ram-g 291 clicks (10.9k imp, 2.67%); EN TN cow-goat khabar 47 (5.4k imp, past its 17 Dec date); death-certificate guide hi 35 (+en 8); EN manipur-we-women-empowerment 26 (3.2%); EN Himachal Sukh Swasthya khabar 26 on 497 imp (5.2%, posted 28 Dec); EN bihar-asha-incentive 25 (pos 4.9); EN Maharashtra rabi insurance 22; central-nikshay-poshan 21 hi + 8 en; new-electricity guide 16; uttarakhand-old-age-pension 16.
- Biggest impression/click gaps (Part B candidates, verified facts only, answer the query in title/first line/FAQ): en/guides/nsp-otr-scholarship-status-guide (5,580 imp, 7 clicks, 0.13%, pos 9.7; titles were changed 1-5 Dec and never again, consider a final wording test now that the 14 Dec re-check is long past); uttarakhand-nanda-gaura hi (2,746 imp, 14 clicks, 0.51%); en karnataka-yuva-nidhi (1,145 imp, 4 clicks; page refreshed 2 Jan with the 'stopped?' answer, wait 2 weeks); pm-matru-vandana hi (1,828 imp, 14 clicks, pos 11.5); birth-certificate-online-guide hi 966 imp / 4 clicks and en 586 / 5 (kitne din answer); en pm-kisan-ekyc-guide (681 imp, 0 clicks); dbt-payment-not-received guide hi (701 imp, 6 clicks, pos 6.3); en kerala-priyadarshini-free-bus (472 imp, 4 clicks); en ap-stree-shakti (478 imp, 2 clicks); en haryana-chirayu (488 imp, 3 clicks); en pm-surya-ghar archiving khabar (560 imp, 4 clicks).
- Query clusters with clicks: 'mnssby hp gov in' (15 clicks, 7.4%) = himachal-sukh-shiksha; 'asha payment status check bihar mobile number' (8 clicks, pos 5.4); 'tnahschemes' (9 clicks); 'crop insurance maharashtra last date 2026' (pos 3); 'mukhyamantri sukh shiksha yojana apply online'. Many VB-G RAM G misspellings already covered by the FAQ.
- New query ideas (only with verified facts): 'tb patient paisa kab milega' (nikshay poshan pages rank, 21+8 clicks), 'death certificate kitne din' (35+8 clicks, keep the answer first), 'mahila shetkari praman patra' (EN page 6 clicks), 'ayushman card for widow/disabled in delhi', 'pension december payment dates' (pension kab aayegi tracker idea), 'samuhik vivah yojana 2027 last date' (UP page refreshed 2 Jan).
- Ignore: pasted SMS queries, phone numbers, 'yes/ha/ho', pmjjby/pmsby/pmvvy/kcc acronyms at position 60-90, foreign countries.
- Lesson: dated khabar with a near date or a 1 January change win fastest (Himachal 5.2% CTR on day 2). Keep posting verified, dated khabar plus a refreshed scheme page.
