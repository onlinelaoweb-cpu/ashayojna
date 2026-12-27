# -*- coding: utf-8 -*-
# AdSense "Low-value content" clean-up (27 Dec 2026, owner approved: "Haan, shuru karo").
# build.py reads this file. Do NOT delete entries: old links (WhatsApp/Facebook posts, Google) must keep working.
#
# MERGED: thin or superseded Taaza Khabar posts folded into a newer/fuller page.
#   The post is dropped from every list, feed and the sitemap, and its old URL (hi + en) becomes an
#   instant redirect page (meta refresh + canonical to the target, noindex).
#   Target is a site path without the "en/" prefix; the English redirect goes to the English target.
MERGED = {
    # NSP central scholarships: three posts on one deadline -> newest, fullest one
    "nsp-scholarships-30-november-2026-deadline": "khabar/nsp-central-scholarships-31-december-2026-last-week-list-verification-january.html",
    "nsp-scholarships-last-date-extended-31-december-2026": "khabar/nsp-central-scholarships-31-december-2026-last-week-list-verification-january.html",
    # Karnataka ration e-KYC: deadline + first extension -> latest extension post
    "karnataka-ration-card-ekyc-deadline-30-november": "khabar/karnataka-ration-card-ekyc-extended-31-december-2026.html",
    "karnataka-ration-card-ekyc-extended-15-december-2026": "khabar/karnataka-ration-card-ekyc-extended-31-december-2026.html",
    # Himachal Apna Parivar Sukhi Parivar: cabinet note + postponed launch note -> the scheme page
    "himachal-cabinet-rs-1500-women-300-units-13-november-2026": "yojana/himachal-apna-parivar-sukhi-parivar-yojana.html",
    "himachal-apna-parivar-sukhi-parivar-starts-11-december-2026": "yojana/himachal-apna-parivar-sukhi-parivar-yojana.html",
    # Older instalment / announcement posts superseded by a newer post on the same scheme
    "mp-ladli-behna-42nd-instalment-13-november-2026": "khabar/mp-ladli-behna-43rd-instalment-13-december-2026.html",
    "punjab-mawan-dhiyan-satkar-second-instalment-1-december-2026": "khabar/punjab-high-court-stays-mawan-dhiyan-satkar-yojana-1-january-instalment-in-doubt-24-december-2026.html",
    "uttarakhand-baini-bhuli-5-lakh-women-announcement": "khabar/uttarakhand-baini-bhuli-cabinet-approves-rs-20000-shg-women-15-december-2026.html",
    # Short one-fact posts whose fact already sits on the full scheme page / guide
    "pm-surya-ghar-50-lakh-installations": "yojana/pm-surya-ghar-muft-bijli-yojana.html",
    "stand-up-india-extended-2031": "yojana/central-stand-up-india.html",
    "chhattisgarh-mahtari-vandan-34th-instalment-5-december-2026": "yojana/chhattisgarh-mahtari-vandan.html",
    "jeevan-pramaan-life-certificate-30-november-2026": "guides/jeevan-pramaan-life-certificate-guide.html",
}

# NOINDEX: old, short news whose date has passed and that has no better page to merge into.
#   The page stays for visitors who have the link, but gets noindex and leaves the sitemap and feeds.
NOINDEX = {
    "cabinet-nbs-fertiliser-subsidy-rabi-2026-27",
    "delhi-free-lpg-cylinder-diwali-transfer-rs-142-crore",
    "odisha-laptop-scheme-godabarisha-last-date-10-december-2026",
    "karnataka-drought-relief-rs-5000-farmers",
    "inspire-she-scholarship-applications-7-december-2026",
}
