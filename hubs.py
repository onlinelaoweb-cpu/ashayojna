# -*- coding: utf-8 -*-
# Three hub pages built from facts already verified elsewhere on the site:
#   kist.html (instalment tracker), portals.html (official portals directory, auto from scheme data), glossary.html (full forms).
# Update KIST_ASOF and the KIST rows whenever a khabar post reports a new instalment. Never add a date that is not in a source.
from urllib.parse import urlparse

KIST_ASOF = {"hi": "21 दिसंबर 2026", "en": "21 December 2026"}

# slug (yojana page), khabar slug or None, hi/en: (latest, next)
KIST = [
 dict(slug="mp-ladli-behna-yojana", news="mp-ladli-behna-43rd-instalment-13-december-2026",
  hi=("43वीं किस्त 13 दिसंबर 2026 को जारी: ₹1,500 प्रति महिला, 1.24 करोड़ से अधिक महिलाएँ (अमर उजाला)।", "44वीं किस्त की तारीख़ घोषित नहीं मिली।"),
  en=("43rd instalment released on 13 December 2026: ₹1,500 per woman, over 1.24 crore women (Amar Ujala).", "No announced date for the 44th instalment.")),
 dict(slug="chhattisgarh-mahtari-vandan", news="chhattisgarh-mahtari-vandan-34th-instalment-5-december-2026",
  hi=("34वीं किस्त 5 दिसंबर 2026 को: रिपोर्टों के अनुसार करीब ₹632 करोड़, लगभग 67.42 लाख महिलाओं को; e-KYC पूरा करने वालों को मिली।", "अगली किस्त की तारीख़ हमें नहीं मिली।"),
  en=("34th instalment on 5 December 2026: reports say about ₹632 crore to around 67.42 lakh women; it reached those who had completed e-KYC.", "We found no date for the next instalment.")),
 dict(slug="punjab-mawan-dhiyan-satkar-yojana", news="punjab-mawan-dhiyan-satkar-second-instalment-1-december-2026",
  hi=("दूसरी किस्त 1 दिसंबर 2026 को: ट्रिब्यून के अनुसार 11.60 लाख महिलाओं को राशि जारी।", "ट्रिब्यून के अनुसार अगली किस्त 1 जनवरी को देने की घोषणा हुई।"),
  en=("Second instalment on 1 December 2026: The Tribune reports payments to 11.60 lakh women.", "The Tribune reports the next instalment is announced for 1 January.")),
 dict(slug="maharashtra-ladki-bahin-yojana", news="maharashtra-ladki-bahin-october-instalment-sc-women-319-crore-gr",
  hi=("अक्टूबर की किस्त ₹1,500, चरणों में आ रही है। 2 दिसंबर के शासन निर्णय की रिपोर्टों के अनुसार SC और नवबौद्ध महिलाओं के लिए ₹319.26 करोड़ जारी हुए।", "नवंबर की किस्त की पुष्टि हमें नहीं मिली।"),
  en=("October instalment of ₹1,500 is being paid in phases. Reports on a 2 December Government Resolution say ₹319.26 crore was released for SC and neo-Buddhist women.", "We could not confirm the November instalment.")),
 dict(slug="westbengal-annapurna-bhandar-yojana", news="west-bengal-annapurna-money-from-14-december-2026",
  hi=("रिपोर्टों के अनुसार दिसंबर की ₹3,000 किस्त का भुगतान 14-15 दिसंबर 2026 से शुरू हुआ (Angel One, Asianet News बांग्ला)। सभी खातों में पैसा एक साथ नहीं आता; अपनी पासबुक देखें।", "अगली किस्त की तारीख़ हमें नहीं मिली।"),
  en=("Reports say payment of the December ₹3,000 instalment began on 14-15 December 2026 (Angel One, Asianet News Bangla). Not every account is credited at once; check your passbook.", "We found no date for the next instalment.")),
 dict(slug="jharkhand-maiyan-samman", news=None,
  hi=("News Aroma (5 दिसंबर 2026) के अनुसार नवंबर की किस्त करीब 17 नवंबर से शुरू हुई; राशि ₹2,500 प्रति महिला बताई गई।", "28वीं (दिसंबर) किस्त की तारीख़ उस रिपोर्ट तक घोषित नहीं थी।"),
  en=("News Aroma (5 Dec 2026) says November payments began around 17 November; the amount is reported as ₹2,500 per woman.", "As of that report no date had been announced for the 28th (December) instalment.")),
 dict(slug="pm-kisan-samman-nidhi", news=None,
  hi=("24वीं किस्त 30 अक्टूबर 2026 को जारी हुई (GKToday, ड्रिष्टि IAS)।", "25वीं किस्त की तारीख़ सरकार ने घोषित नहीं की। आजतक (1 दिसंबर 2026) के अनुसार फ़रवरी 2027 के आसपास की उम्मीद है; यह आधिकारिक तारीख़ नहीं है।"),
  en=("24th instalment released on 30 October 2026 (GKToday, Drishti IAS).", "The government has not announced a date for the 25th. AajTak (1 Dec 2026) expects around February 2027; this is not an official date.")),
]

# (abbr, hi full name / meaning, en full name / meaning, yojana-or-guide path)
GLOSS = [
 ("PMSBY", "प्रधानमंत्री सुरक्षा बीमा योजना। दुर्घटना बीमा। हमारे पेज के अनुसार ₹20 सालाना पर ₹2 लाख तक।", "Pradhan Mantri Suraksha Bima Yojana. Accident insurance. As per our page, ₹20 a year for up to ₹2 lakh.", "yojana/pm-suraksha-bima-yojana.html"),
 ("PMJJBY", "प्रधानमंत्री जीवन ज्योति बीमा योजना। एक साल की नवीनीकरण योग्य जीवन बीमा। हमारे पेज के अनुसार ₹436 सालाना पर ₹2 लाख का कवर।", "Pradhan Mantri Jeevan Jyoti Bima Yojana. A one-year renewable life insurance. As per our page, ₹436 a year for ₹2 lakh cover.", "yojana/pm-jeevan-jyoti-bima-yojana.html"),
 ("PM-SYM", "प्रधानमंत्री श्रम योगी मानधन योजना। असंगठित मज़दूरों के लिए पेंशन। हमारे पेज के अनुसार 60 साल के बाद कम से कम ₹3,000 मासिक।", "Pradhan Mantri Shram Yogi Maandhan Yojana. Pension for unorganised workers. As per our page, at least ₹3,000 a month after 60.", "yojana/pm-shram-yogi-maandhan-yojana.html"),
 ("PM-KMY", "पीएम किसान मान-धन पेंशन योजना। छोटे और सीमांत किसानों के लिए पेंशन; हमारे पेज के अनुसार प्रवेश उम्र 18 से 40 साल।", "PM Kisan Maan-Dhan Pension Scheme. Pension for small and marginal farmers; as per our page, entry age is 18 to 40.", "yojana/pm-kisan-maandhan-yojana.html"),
 ("PMUY", "प्रधानमंत्री उज्ज्वला योजना। गरीब परिवार की महिला को मुफ़्त एलपीजी कनेक्शन।", "Pradhan Mantri Ujjwala Yojana. A free LPG connection for a woman from a poor family.", "yojana/pm-ujjwala-yojana.html"),
 ("PMVVY", "प्रधानमंत्री वय वंदना योजना। वरिष्ठ नागरिकों की पेंशन योजना।", "Pradhan Mantri Vaya Vandana Yojana. A pension scheme for senior citizens.", "yojana/central-pmvvy-pradhan-mantri-vaya-vandana-yojana.html"),
 ("PMMY / Mudra", "प्रधानमंत्री मुद्रा योजना। छोटे कारोबार के लिए कर्ज़; हमारे पेज के अनुसार शिशु (₹50,000 तक), किशोर, तरुण और तरुण प्लस श्रेणियाँ।", "Pradhan Mantri Mudra Yojana. Loans for small businesses; as per our page, Shishu (up to ₹50,000), Kishor, Tarun and Tarun Plus categories.", "yojana/pm-mudra-yojana.html"),
 ("PMFBY", "प्रधानमंत्री फसल बीमा योजना। फसल के नुकसान पर बीमा।", "Pradhan Mantri Fasal Bima Yojana. Crop insurance against loss.", "yojana/pm-fasal-bima-yojana.html"),
 ("PMAY-G", "प्रधानमंत्री आवास योजना (ग्रामीण)। गाँवों में पक्के घर के लिए मदद।", "Pradhan Mantri Awas Yojana (Gramin). Help for a pucca house in villages.", "yojana/pm-awas-yojana-gramin.html"),
 ("PMMVY", "प्रधानमंत्री मातृ वंदना योजना। गर्भवती और स्तनपान कराने वाली महिलाओं के लिए सहायता।", "Pradhan Mantri Matru Vandana Yojana. Support for pregnant and lactating women.", "yojana/pm-matru-vandana-yojana.html"),
 ("PMGKAY", "प्रधानमंत्री गरीब कल्याण अन्न योजना। राशन कार्ड पर मुफ़्त अनाज।", "Pradhan Mantri Garib Kalyan Anna Yojana. Free grain on a ration card.", "yojana/pm-garib-kalyan-anna-yojana.html"),
 ("PM-JAY", "आयुष्मान भारत प्रधानमंत्री जन आरोग्य योजना। परिवारों के लिए स्वास्थ्य बीमा।", "Ayushman Bharat Pradhan Mantri Jan Arogya Yojana. Health cover for families.", "yojana/ayushman-bharat-pmjay.html"),
 ("APY", "अटल पेंशन योजना। असंगठित क्षेत्र के लिए पेंशन योजना।", "Atal Pension Yojana. A pension scheme for the unorganised sector.", "yojana/atal-pension-yojana.html"),
 ("SSY", "सुकन्या समृद्धि योजना। बेटी के नाम बचत खाता।", "Sukanya Samriddhi Yojana. A savings account in a daughter's name.", "yojana/sukanya-samriddhi-yojana.html"),
 ("KCC", "किसान क्रेडिट कार्ड। किसानों के लिए कर्ज़ की सुविधा।", "Kisan Credit Card. A credit facility for farmers.", "yojana/kisan-credit-card.html"),
 ("PMEGP", "प्रधानमंत्री रोज़गार सृजन कार्यक्रम। नया उद्यम लगाने पर कर्ज़ और सब्सिडी।", "Prime Minister's Employment Generation Programme. Loan and subsidy for starting an enterprise.", "yojana/pmegp-yojana.html"),
 ("VB-G RAM G", "ग्रामीण रोज़गार गारंटी कानून। हमारे पेज के अनुसार 1 जुलाई 2026 से मनरेगा की जगह; साल में 125 दिन काम की माँग। लोग इसे 'वीबी जी राम जी' लिखते हैं।", "The rural employment guarantee law. As per our page, it replaced MGNREGA from 1 July 2026; 125 days of work a year can be demanded. People search it as 'VB Ji Ram Ji'.", "yojana/central-vb-g-ram-g.html"),
 ("DBT", "डायरेक्ट बेनिफिट ट्रांसफ़र। सरकारी पैसा सीधे बैंक खाते में आना।", "Direct Benefit Transfer. Government money paid straight into a bank account.", "guides/aadhaar-bank-dbt-seeding.html"),
 ("PFMS", "पब्लिक फ़ाइनेंशियल मैनेजमेंट सिस्टम। भुगतान की स्थिति देखने का सरकारी पोर्टल।", "Public Financial Management System. The government portal for checking payment status.", "guides/dbt-payment-not-received-pfms-status-guide.html"),
 ("e-KYC", "इलेक्ट्रॉनिक KYC। आधार आदि से पहचान की ऑनलाइन पुष्टि; कई योजनाओं में किस्त के लिए ज़रूरी।", "Electronic KYC. Online identity confirmation with Aadhaar etc.; required for instalments in several schemes.", "guides/pm-kisan-ekyc-guide.html"),
 ("NSP", "नेशनल स्कॉलरशिप पोर्टल (scholarships.gov.in)।", "National Scholarship Portal (scholarships.gov.in).", "guides/nsp-otr-scholarship-status-guide.html"),
 ("OTR", "वन टाइम रजिस्ट्रेशन। NSP पर आवेदन से पहले बनने वाला 14 अंकों का नंबर।", "One Time Registration. The 14-digit number made on NSP before applying.", "guides/nsp-otr-scholarship-status-guide.html"),
 ("APAAR ID", "विद्यार्थियों की एक पहचान संख्या (ऑटोमेटेड परमानेंट एकेडेमिक अकाउंट रजिस्ट्री)।", "A student identity number (Automated Permanent Academic Account Registry).", "guides/apaar-id-student-guide.html"),
 ("UDID", "यूनिक डिसेबिलिटी आईडी। दिव्यांगता का राष्ट्रीय पहचान कार्ड।", "Unique Disability ID. The national disability identity card.", "guides/udid-card-disability-certificate-online-guide.html"),
 ("UAN", "यूनिवर्सल अकाउंट नंबर। EPF खाते की पहचान संख्या।", "Universal Account Number. The identity number of an EPF account.", "guides/uan-activation-umang-face-authentication-guide.html"),
 ("CSC", "कॉमन सर्विस सेंटर। गाँव या कस्बे का सेवा केंद्र जहाँ कई सरकारी सेवाओं के फ़ॉर्म भरे जाते हैं।", "Common Service Centre. A local service centre where many government forms are filled.", "guides/pm-kisan-ekyc-guide.html"),
]


def _dom(u):
    try:
        n = urlparse(u).netloc.lower()
        return n[4:] if n.startswith("www.") else n
    except Exception:
        return u


def kist_body(lang, t, e, Y, view):
    H = lang == "hi"
    by = {y["slug"]: y for y in Y}
    cards = ""
    for r in KIST:
        y = by.get(r["slug"])
        if not y:
            continue
        nm = view(y, lang)["name"]
        a, b = r[lang]
        links = f'<a href="yojana/{r["slug"]}.html">{"योजना पेज" if H else "Scheme page"}</a>' + (f' · <a href="khabar/{r["news"]}.html">{"पूरी खबर" if H else "Full story"}</a>' if r["news"] else "")
        cards += (f'<div class="card"><h3>{y["icon"]} {e(nm)}</h3>'
                  f'<p><b>{"ताज़ा" if H else "Latest"}:</b> {e(a)}</p><p><b>{"अगली" if H else "Next"}:</b> {e(b)}</p><p>{links}</p></div>')
    lead = (f"जिन योजनाओं की किस्त हमारी खबरों में जाँची गई है, उनकी ताज़ा और अगली किस्त एक जगह। आख़िरी बार जाँचा: {KIST_ASOF['hi']}। तारीख़ें समाचार रिपोर्टों पर आधारित हैं और बदल सकती हैं।" if H
            else f"The latest and next instalment of schemes we have checked in our news posts, in one place. Last checked: {KIST_ASOF['en']}. Dates come from news reports and can change.")
    note = ("पैसा न दिखे तो पहले अपनी पासबुक और आधार से जुड़ा बैंक खाता देखें, फिर योजना के आधिकारिक पोर्टल पर स्थिति जाँचें। किसी एजेंट को OTP या पैसा न दें।" if H
            else "If the money does not show, first check your passbook and Aadhaar-linked bank account, then the status on the scheme's official portal. Never give an agent your OTP or money.")
    return lead, f'<div class="grid">{cards}</div><p class="note">⚠️ {e(note)}</p><p><a class="btn" href="status.html">📋 {"स्टेटस कैसे जाँचें" if H else "How to check status"}</a> <a class="btn btn2" href="deadlines.html">⏰ {"अंतिम तारीख़ें" if H else "Deadlines"}</a></p>'


def portals_body(lang, t, e, Y, view, sname, STATES):
    H = lang == "hi"
    groups = {}
    for y in Y:
        v = view(y, lang)
        groups.setdefault(y.get("state"), []).append((v["name"], v["url"], y["slug"]))
    order = [None] + [k for k in STATES if k in groups]
    out = ""
    for k in order:
        rows = groups.get(k)
        if not rows:
            continue
        gname = (t["central"] if k is None else sname(k, lang))
        li = "".join(f'<li><a href="yojana/{s}.html">{e(n)}</a> — <a href="{e(u)}" target="_blank" rel="noopener nofollow">{e(_dom(u))}</a></li>' for n, u, s in sorted(rows))
        out += f'<details{" open" if k is None else ""}><summary><b>{e(gname)}</b> ({len(rows)})</summary><ul>{li}</ul></details>'
    lead = ("हर योजना का वह सरकारी पोर्टल जो उसके पेज पर दिया गया है। फ़ॉर्म भरने से पहले पता देखें: सरकारी पोर्टल आम तौर पर .gov.in या .nic.in पर होते हैं। कोई लिंक न खुले तो योजना पेज पर पूरी जानकारी देखें।" if H
            else "The government portal given on each scheme's page. Check the address before filling any form: official portals are usually on .gov.in or .nic.in. If a link does not open, see the scheme page.")
    warn = ("हम सरकारी साइट नहीं हैं और कोई फ़ीस नहीं लेते। नकली साइट पहचानने का तरीक़ा: " if H else "We are not a government site and charge no fee. How to spot a fake site: ")
    return lead, f'{out}<p class="note">⚠️ {e(warn)}<a href="guides/fake-scheme-website-check.html">{"नकली योजना वेबसाइट जाँच गाइड" if H else "fake scheme website check guide"}</a></p>'


def glossary_body(lang, t, e, Y, view):
    H = lang == "hi"
    lead = ("योजनाओं में आने वाले छोटे नामों के पूरे नाम और मतलब। रकम और नियम हमारे योजना पेज से हैं; आवेदन से पहले आधिकारिक पोर्टल से पक्का करें।" if H
            else "Full names and meanings of the short names used in schemes. Amounts and rules are from our scheme pages; confirm on the official portal before applying.")
    rows = "".join(f'<div class="card"><h3>{e(a)}</h3><p>{e(h if H else en)}</p><p><a href="{p}">{"पूरा पेज पढ़ें" if H else "Read the full page"} →</a></p></div>' for a, h, en, p in GLOSS)
    return lead, f'<div class="grid">{rows}</div>'
