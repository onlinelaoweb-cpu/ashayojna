# Site audit - 2026-12-31 (local build 704 sitemap URLs + live checks)

## Healthy
- 737 content pages (hi+en). Median words: scheme 1,561, category 1,165, guides 936, khabar 915, state hubs 675 (was ~170 on 9 Dec), root/utility 500. No indexable content page under ~290 words.
- 0 missing titles, 0 duplicate meta descriptions, 0 titles over 75 chars, 0 images without alt. Canonical + hreflang on all real pages. Sitemap 704 URLs, each with lastmod and hi/en alternates, no noindex URL inside.
- Live: home, /en/, feed, sitemap, ads.txt, robots all 200; unknown URL returns a real 404; http/www -> https 301.
- Mobile 390px: no overflow on 4 sampled pages; DOMContentLoaded 0.24-1.07 s, no console errors, no 4xx sub-requests; home 556 KB / 43 requests, content pages 24-42 KB.
- Internal links: 0 truly broken (3 hits are JS-built strings in find/saved/checklist).
- Freshness (scheme pages by days since VERIFIED): <=7d 43, 8-14d 35, 15-30d 88, >30d 3 (of 169).

## Issues, by priority
1. Accuracy depth: several pages rest on single or secondary sources because official portals cannot be read from here (pmjay.gov.in, sspy-up.gov.in, e-Labharthi, Jharkhand/Chhattisgarh portals, Rajasthan 450 cylinder only Patrika, Bihar 19 paise charge single report). Fix: owner sends official-page screenshots for the top 10 traffic schemes (worked for Sarathi).
2. Traffic concentration: central-vb-g-ram-g = 26% of clicks (240/931). Desktop position 19 vs mobile 9. Big impression/low click pages: EN nsp-otr guide (5,475 imp, 7 clicks), nanda-gaura (2,714/14), EN yuva-nidhi, birth-certificate hi, EN pm-kisan-ekyc (0 clicks).
3. Structured data: JSON-LD only on scheme/guide/khabar/home. Missing on ~110 indexable pages: 40 state hubs, 14 category pages, calculators and utility pages (about, author, contact, deadlines, glossary...). Add WebSite+Organization, BreadcrumbList, CollectionPage; WebApplication for calculators.
4. 26 merged-khabar stubs (titles 'Moved | Asha Yojana' / 'यह खबर अब यहाँ है') are indexable-looking redirect pages outside the sitemap. They canonicalise to the new post, so low risk; consider noindex on the stubs.
5. Home canonical is /index.html while people link to '/'. Consistent with the sitemap, so low risk; pick one form.
6. Repo/site size 308 MB (JPG + WebP copies, og + hero + t images). Fine for GitHub Pages now (soft limit 1 GB) but keep an eye; largest single image 365 KB.
7. Past-deadline khabar still ranking with zero clicks (NSP 30 Nov, Punjab Mawan Dhiyan, Jeevan Pramaan 30 Nov, Rajasthan scooty): merge/noindex via prune.py if still zero-click in 2 weeks.
8. Head-term acronym queries (pmjjby, pmsby, pmvvy, kcc) sit at position 50-90; no quick fix, keep full-form lines.

## Not checkable from here
Core Web Vitals field data (too little traffic), Page indexing report, AdSense status, backlinks, GA4. Owner export of Page indexing + AdSense Policy centre status would complete the picture.
