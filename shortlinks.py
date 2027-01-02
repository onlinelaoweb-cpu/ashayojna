# Short share links for social posts, so viewers do not see UTM tags.
# /w/<code>/ = WhatsApp channel, /f/<code>/ = Facebook Page. build.py writes a small noindex redirect page for each
# (not in sitemap) that adds the UTM tags and copies the target page's preview card. "" = home page.
# Keep old codes: links already posted must keep working.
LINKS = {
    "": "",
    "gaura": "yojana/uttarakhand-nanda-gaura.html",
    "kamal": "yojana/up-cm-kamal-yojana.html",
    "pmusp": "yojana/central-pm-usp-csss-scholarship.html",
    "lpgekyc": "guides/lpg-aadhaar-ekyc-guide.html",
}
CHANNELS = {"w": ("whatsapp", "channel"), "f": ("facebook", "page")}

LINKS.update({"kamalportal": "khabar/up-cm-kamal-yojana-portal-online-apply-fake-websites-15-december-2026.html", "pragati": "yojana/central-aicte-pragati-scholarship.html", "fastag": "guides/fastag-buy-close-wrong-deduction-guide.html"})

LINKS.update({"indiramma": "khabar/telangana-indiramma-family-insurance-last-day-18-december-2026.html", "tngoat": "khabar/tamil-nadu-free-milch-cow-goat-scheme-applications-17-december-2026.html", "epik": "khabar/maharashtra-e-pik-pahani-offline-registration-31-december-2026.html", "swanath": "yojana/central-aicte-swanath-scholarship.html"})

LINKS.update({"mmcpy": "khabar/odisha-mmcpy-e-medhabruti-fresh-applications-last-date-28-december-2026.html", "dda": "khabar/dda-housing-schemes-booking-extended-31-december-2026.html", "hpkanyadan": "yojana/himachal-mukhyamantri-kanyadan-yojana.html", "epfclaim": "guides/epf-withdrawal-claim-online-guide.html"})

LINKS.update({"cgfasal": "khabar/chhattisgarh-krishak-unnati-total-paddy-loss-input-assistance-10-december-2026.html", "ecomrule": "khabar/e-commerce-rules-prior-price-sponsored-ads-dark-patterns-from-1-january-2027.html", "lostphone": "guides/lost-mobile-block-ceir-sanchar-saathi-guide.html"})

LINKS.update({"delhibijli": "khabar/delhi-power-subsidy-opt-in-portal-postponed-april-2027-register-annually.html", "rbibank": "khabar/rbi-mis-selling-rules-banks-consent-no-forced-bundling-from-1-january-2027.html", "biolock": "guides/aadhaar-biometric-lock-unlock-guide.html"})

LINKS.update({"sirlist": "khabar/sir-final-voter-list-22-december-2026-check-name-appeal.html", "hrrabi": "khabar/haryana-rabi-crop-insurance-agristack-id-31-december-2026.html", "nominee": "guides/bank-nominee-add-death-claim-guide.html"})

LINKS.update({"recoveryrule": "khabar/rbi-loan-recovery-agent-rules-calling-hours-phone-lock-from-1-january-2027.html", "upkisan": "khabar/up-mukhyamantri-kisan-kalyan-yojana-rs-12500-crore-supplementary-budget-17-december-2026.html", "aistis": "guides/ais-tis-form-26as-check-before-itr-guide.html"})

LINKS.update({"nspjan": "khabar/nsp-central-scholarships-31-december-2026-last-week-list-verification-january.html", "traiout": "khabar/trai-network-outage-compensation-rebate-validity-from-1-january-2027.html", "pmsby": "yojana/pm-suraksha-bima-yojana.html"})

LINKS.update({"upration": "khabar/up-free-ration-chana-soybean-oil-salt-cabinet-17-december-2026.html", "bihargannaa": "khabar/bihar-sugarcane-farmers-state-aid-rs-20-per-quintal-cabinet-11-december-2026.html", "ayushvay": "yojana/ayushman-vay-vandana-yojana.html"})

LINKS.update({"vbgramg": "yojana/central-vb-g-ram-g.html", "deathcert": "guides/death-certificate-registration-guide.html", "bijlinew": "guides/new-electricity-connection-guide.html"})

LINKS.update({"fraudcomp": "khabar/rbi-digital-fraud-compensation-85-percent-rs-25000-sms-alert-rule-from-1-january-2027.html", "rajpension": "khabar/rajasthan-social-security-pension-rs-100-hike-rs-1450-from-1-january-2027.html"})

LINKS.update({'census27': 'khabar/census-2027-self-enumeration-10-24-january-2027-house-visits-25-january.html', 'kccnew': 'khabar/kisan-credit-card-new-rbi-rules-six-year-tenure-collateral-free-2-lakh-from-1-january-2027.html'})
LINKS.update({"aadhaarmob": "guides/aadhaar-mobile-email-verify-linked-number-guide.html"})

LINKS.update({"pmkisan24": "khabar/pm-kisan-24th-instalment-not-received-status-check-ekyc-land-seeding.html"})

LINKS.update({"punjabstay": "khabar/punjab-high-court-stays-mawan-dhiyan-satkar-yojana-1-january-instalment-in-doubt-24-december-2026.html", "itrlate": "khabar/belated-itr-ay-2026-27-last-date-31-december-2026-late-fee-1000-5000-revised-return-fee-from-january.html", "mhdrought": "khabar/maharashtra-drought-relief-package-rs-2000-per-month-january-may-2027-announced-15-december-2026.html", "itrrefund": "guides/itr-refund-status-check-reissue-guide.html"})

LINKS.update({"suryaghar": "khabar/pm-surya-ghar-portal-reopen-4-january-2027-new-applications-7-day-vendor-rule.html"})

LINKS.update({"aadhaarmail": "khabar/aadhaar-email-update-free-till-31-december-2026-aadhaar-app-rs-75-after.html", "himsukh": "khabar/himachal-mukhya-mantri-sukh-swasthya-bima-yojana-rs-10-lakh-cover-from-1-january-2027.html"})

LINKS.update({"aadhaaremail2": "khabar/aadhaar-email-update-free-till-31-december-2026-aadhaar-app-rs-75-after.html", "himsukh2": "khabar/himachal-mukhya-mantri-sukh-swasthya-bima-yojana-rs-10-lakh-cover-from-1-january-2027.html"})

LINKS.update({"lpgsubsidy": "guides/lpg-subsidy-not-received-pahal-dbtl-status-guide.html", "edrive": "yojana/central-pm-e-drive.html"})
LINKS.update({"kvsreg": "khabar/kvs-admission-2027-28-class-1-balvatika-online-registration-4-23-january-2027.html", "appmply": "khabar/andhra-pradesh-pmply-rs-20000-one-time-aid-breadwinner-death-bpl-families-apply-rdo-26-december-2026.html", "kanyasum": "yojana/up-kanya-sumangala-yojana.html"})
LINKS.update({"kvsreg2": "khabar/kvs-admission-2027-28-class-1-balvatika-online-registration-4-23-january-2027.html", "appmply2": "khabar/andhra-pradesh-pmply-rs-20000-one-time-aid-breadwinner-death-bpl-families-apply-rdo-26-december-2026.html", "kanyasum2": "yojana/up-kanya-sumangala-yojana.html"})

LINKS.update({"usedcar": "khabar/used-vehicle-dealer-sale-rules-form-29c-10-day-take-back-from-1-january-2027.html", "pensionppo": "guides/central-pension-ppo-status-bhavishya-cpao-guide.html"})
LINKS.update({"biharpen": "yojana/bihar-samajik-suraksha-pension-yojana.html"})
LINKS.update({"usedcar2": "khabar/used-vehicle-dealer-sale-rules-form-29c-10-day-take-back-from-1-january-2027.html", "biharpen2": "yojana/bihar-samajik-suraksha-pension-yojana.html", "pensionppo2": "guides/central-pension-ppo-status-bhavishya-cpao-guide.html"})
LINKS.update({"pongal27": "khabar/tamil-nadu-pongal-gift-2027-rs-1000-rice-sugar-sugarcane-2-26-crore-ration-cards-30-december-2026.html", "savrates27": "khabar/small-savings-rates-unchanged-jan-march-2027-ppf-7-1-ssy-8-2-scss-8-2-31-december-2026.html", "zeroliab": "guides/unauthorised-bank-transaction-zero-liability-rbi-guide.html", "goadsss": "yojana/goa-dayanand-social-security-scheme.html"})

LINKS.update({'uppen1500': 'khabar/up-cabinet-pension-rs-1500-old-age-destitute-women-disability-from-1-january-2027-31-december-2026.html', 'uphealth5': 'khabar/up-free-health-cover-ration-card-families-mukhyamantri-jan-arogya-abhiyan-2-04-crore-families-cabinet-31-december-2026.html', 'inop': 'guides/inoperative-dormant-bank-account-reactivate-rbi-rules-guide.html', 'cheyutha': 'yojana/telangana-cheyutha-pension-yojana.html', 'upschol27': 'yojana/up-scholarship.html'})
LINKS.update({"uppen2": "khabar/up-cabinet-pension-rs-1500-old-age-destitute-women-disability-from-1-january-2027-31-december-2026.html", "uphealth2": "khabar/up-free-health-cover-ration-card-families-mukhyamantri-jan-arogya-abhiyan-2-04-crore-families-cabinet-31-december-2026.html", "cheyutha2": "yojana/telangana-cheyutha-pension-yojana.html"})
LINKS.update({"uppen3": "khabar/up-cabinet-pension-rs-1500-old-age-destitute-women-disability-from-1-january-2027-31-december-2026.html"})
