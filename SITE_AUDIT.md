# Site audit - 2026-12-09 (local build, 590 pages)

## Numbers (visible text words, header/footer/nav removed)
| Page type | Count (hi, en same) | Median words | Under 300 |
|---|---|---|---|
| yojana (scheme) | 154 | 1,138 hi / 1,066 en | 0 |
| guides | 43 | 605 | 0 |
| khabar | 39 | 483 hi / 460 en | 1 hi, 2 en |
| category | 7 | ~810 | 1 |
| state hubs | 30 | ~170 | ALL 30 |
| utility pages (saved, checklist, contact, 404, calculators etc.) | ~24 | ~190 | most |

## Findings
1. Strong: 154 scheme pages with 1,000+ words, FAQs, official-portal links; 43 guides at 600+; privacy policy covers GA, Clarity, AdSense, OneSignal, storage; about, contact, disclaimer and how-we-verify pages exist; dupcheck 0 duplicates; check.py 0 problems.
2. Weak (risk for "Low-value content"): 30 state hub pages are 80-170 words, only a list of links. Add a short verified intro per state (number of schemes listed, main departments) or mark them noindex until filled.
3. Weak: about 24 utility pages (saved, checklist, contact, 404) are under 100 words. AdSense loader is on all 593 pages incl. 404/saved/contact; auto ads there = "ads on screens without publisher content". Option: drop the loader from 404, saved, checklist, contact (owner decides; AdSense site verification needs it only on some pages).
4. Weak: khabar median 483 words is fine but 3 posts are under 300; expand or merge.
5. Missing: no editorial-policy / author page. About page is 241 words; add who runs the site, how schemes are picked and checked, correction contact. This is the cheapest E-E-A-T gain.
6. Content is "informational reprocessing" of government data; value comes from verified dates, steps, FAQs. Keep photos with credits, keep "as per this page" hedging, never invent figures.
7. Traffic signal is improving (28-day: 446 clicks, 40.7k impressions; 7 Dec 81 clicks) which helps user-interest.

## Plan (priority)
1. About + editorial/correction policy page (hi+en) - owner OK needed for facts about himself.
2. Short verified intros on 30 state hubs.
3. Decide on AdSense loader on utility pages.
4. Continue 5 weak pages/day from ADSENSE_AUDIT.md.
5. Re-check Search Console 14 Dec; request AdSense review only after items 1-3 are live and 3-4 weeks have passed (owner decides).

## AdSense review timing (sourced)
- Google's pages give no fixed waiting period. Review is requested in Policy center (Fix > Start review process). If rejected several times recently the button is disabled and the console shows the date you can retry. Source: https://support.google.com/adsense/answer/7003627
- Practical estimate (ours, not Google's): fix, then wait 3-4 weeks for recrawl, then request once.

## Other networks (all vendor/blog claims, dated; verify on primary pages)
- Raptive: 25,000 monthly pageviews, but 40-50% traffic from US/UK/CA/NZ/AU (ppc.land, Jan 2026). Not suited to Hindi/India traffic.
- Mediavine: main program $5,000 annual ad revenue; Journey from 10,000 sessions; must be in good standing with AdSense (ppc.land).
- Ezoic: sources conflict (no pageview limit vs 250k hike); language must be AdSense-supported.
- Media.net: English content, Tier-1 traffic; India not in list (hostadvice, undated).
- Infolinks, PropellerAds, ylliX: "fast approval" claims by a review site; low quality/payout risk, can hurt user experience.
- Non-ad income not needing approval: affiliate links (clearly labelled), own WhatsApp channel sponsorships.
Sources: ppc.land article 2026-01-03; newormedia.com vendor blog; hostadvice.com review.
