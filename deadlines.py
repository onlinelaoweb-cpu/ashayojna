# -*- coding: utf-8 -*-
# Upcoming deadlines page (/deadlines.html). Only dates already reported in a verified khabar post. Past dates drop off automatically at build time.
# Fields: date (ISO), news (khabar slug it comes from), related (yojana slug), hi/en = (title, one-line note). Add new rows from the daily routine.
DEADLINES = [
 dict(date="2026-12-28", news="odisha-mmcpy-e-medhabruti-fresh-applications-last-date-28-december-2026", related="",
      hi=("ओडिशा: मेधावी छात्र प्रोत्साहन योजना (ई-मेधावृत्ति आदि), नए छात्र", "रिपोर्टों के अनुसार scholarship.odisha.gov.in पर नए छात्रों के आवेदन की अंतिम तारीख़ 28 दिसंबर 2026; संस्थान सत्यापन 11 जनवरी 2027 तक।"),
      en=("Odisha: Medhabi Chhatra Protsahan Yojana (e-Medhabruti etc.), fresh students", "Reports say fresh students must apply on scholarship.odisha.gov.in by 28 December 2026; institute validation by 11 January 2027.")),
 dict(date="2026-12-31", news="dda-housing-schemes-booking-extended-31-december-2026", related="",
      hi=("DDA आवास योजनाएँ: फ्लैट बुकिंग (कर्मयोगी, कर्मजीवी, नागरिक)", "रिपोर्टों के अनुसार पहले आओ, पहले पाओ बुकिंग की तारीख़ 31 दिसंबर 2026 तक बढ़ी; DDA के पोर्टल पर पुष्टि करें।"),
      en=("DDA housing schemes: flat booking (Karmayogi, Karmajeevi, Nagrik)", "Reports say first-come, first-served booking is extended till 31 December 2026; confirm on DDA's portal.")),

 dict(date="2026-12-31", news="nsp-scholarships-last-date-extended-31-december-2026", related="central-pm-usp-csss-scholarship",
      hi=("PM-USP कॉलेज स्कॉलरशिप (CSSS)", "NSP की सूची के अनुसार छात्र आवेदन 31 दिसंबर 2026 तक; कॉलेज सत्यापन 15 जनवरी 2027 तक।"),
      en=("PM-USP college scholarship (CSSS)", "The NSP list shows student applications till 31 December 2026 and institute verification till 15 January 2027.")),
 dict(date="2026-11-30", news="jeevan-pramaan-life-certificate-30-november-2026", related="central-ignoaps-old-age-pension",
      hi=("पेंशनधारकों का जीवन प्रमाण पत्र (Jeevan Pramaan)", "रिपोर्टों के अनुसार केंद्र/राज्य सरकार के पेंशनधारकों को 30 नवंबर 2026 तक जमा करना है, वरना दिसंबर से पेंशन रुक सकती है।"),
      en=("Life certificate (Jeevan Pramaan) for pensioners", "Reports say central and state government pensioners must submit it by 30 November 2026, or pension may pause from December.")),
 dict(date="2026-11-30", news="karnataka-ration-card-ekyc-deadline-30-november", related="pm-garib-kalyan-anna-yojana",
      hi=("कर्नाटक: राशन कार्ड e-KYC", "रिपोर्टों के अनुसार तारीख़ 10 से बढ़ाकर 30 नवंबर 2026 की गई है; e-KYC राशन दुकान या Anna Seva ऐप से हो सकता है।"),
      en=("Karnataka: ration card e-KYC", "Reports say the date was moved from 10 to 30 November 2026; e-KYC can be done at the ration shop or on the Anna Seva app.")),
 dict(date="2026-11-30", news="nsp-scholarships-30-november-2026-deadline", related="central-post-matric-scholarship-sc",
      hi=("NSP छात्रवृत्तियाँ (छात्र आवेदन की अंतिम तारीख़)", "नेशनल स्कॉलरशिप पोर्टल की सूची में AICTE, PM YASASVI, UGC आदि कई योजनाओं के लिए 30-11-2026 दिखती है।"),
      en=("NSP scholarships (student application deadline)", "The National Scholarship Portal's list shows 30-11-2026 for AICTE, PM YASASVI, UGC and other schemes.")),
 dict(date="2026-12-07", news="inspire-she-scholarship-applications-7-december-2026", related="central-nmmss-scholarship",
      hi=("INSPIRE-SHE छात्रवृत्ति (DST)", "12,000 अवार्ड के लिए आवेदन खुले हैं; अंतिम तारीख़ 7 दिसंबर 2026, रात 11:59 बजे।"),
      en=("INSPIRE-SHE scholarship (DST)", "Applications are open for 12,000 awards; last date 7 December 2026, 11:59 pm.")),
 dict(date="2026-12-15", news="maharashtra-rabi-crop-insurance-15-december-2026", related="pm-fasal-bima-yojana",
      hi=("महाराष्ट्र: रबी फसल बीमा", "ज़िला-स्तर की रिपोर्टों के अनुसार सिंचित गेहूँ, चना और रबी प्याज़ के लिए अंतिम तारीख़ 15 दिसंबर 2026; Farmer ID ज़रूरी।"),
      en=("Maharashtra: rabi crop insurance", "District-level reports say the last date for irrigated wheat, gram and rabi onion is 15 December 2026; Farmer ID required.")),
 dict(date="2027-01-15", news="bihar-pmfby-rabi-2026-27-applications", related="pm-fasal-bima-yojana",
      hi=("बिहार: PM फसल बीमा (रबी 2026-27)", "रिपोर्टों के अनुसार आवेदन 15 नवंबर 2026 से 15 जनवरी 2027 तक लिए जा रहे हैं।"),
      en=("Bihar: PM Fasal Bima (Rabi 2026-27)", "Reports say applications run from 15 November 2026 to 15 January 2027.")),

 dict(date="2026-12-17", news="tamil-nadu-free-milch-cow-goat-scheme-applications-17-december-2026", related="tamilnadu-magalir-urimai-thogai",
      hi=("तमिलनाडु: मुफ़्त गाय / बकरी योजना (महिलाएँ)", "रिपोर्टों के अनुसार tnahschemes.tn.gov.in पर ऑनलाइन आवेदन की अंतिम तारीख़ 17 दिसंबर 2026।"),
      en=("Tamil Nadu: free milch cow / goat scheme (women)", "Reports say the last date for online applications on tnahschemes.tn.gov.in is 17 December 2026.")),
 dict(date="2026-12-18", news="telangana-indiramma-family-life-insurance-rs-5-lakh-enrolment-18-december-2026", related="telangana-aarogyasri",
      hi=("तेलंगाना: इंदिरम्मा परिवार जीवन बीमा (₹5 लाख)", "रिपोर्ट के अनुसार नामांकन शिविर 19 नवंबर से 18 दिसंबर 2026 तक; राशन कार्ड e-KYC पहले पूरा करें।"),
      en=("Telangana: Indiramma family life insurance (₹5 lakh)", "A report says enrolment camps run 19 November to 18 December 2026; complete ration card e-KYC first.")),
 {'date': '2027-03-31', 'news': 'pm-surya-ghar-portal-reopen-4-january-2027-new-applications-7-day-vendor-rule', 'related': 'pm-surya-ghar-muft-bijli-yojana', 'hi': ('पीएम सूर्य घर: इंस्टॉलेशन पूरा कर ब्योरा डालने की अंतिम तारीख़', 'रिपोर्टों के अनुसार केंद्रीय सब्सिडी के लिए 31 मार्च 2027 तक इंस्टॉलेशन का ब्योरा पोर्टल पर ज़रूरी; समय-सीमा चूकने वाले आवेदन हर हफ़्ते आर्काइव होते हैं।'), 'en': ('PM Surya Ghar: last date to complete installation and upload details', 'Reports say installation details must be on the portal by 31 March 2027 for the central subsidy; applications that miss a deadline are archived every week.')},
 {'date': '2026-12-15', 'news': 'pmfby-rabi-2026-27-31-december-mp-up-odisha-15-december', 'related': 'pm-fasal-bima-yojana', 'hi': ('ओडिशा: रबी फसल बीमा', 'रिपोर्टों के अनुसार PMFBY रबी 2026-27 पंजीकरण की आख़िरी तारीख़ 15 दिसंबर 2026।'), 'en': ('Odisha: rabi crop insurance', 'Reports say PMFBY Rabi 2026-27 registration closes on 15 December 2026.')},
 {'date': '2026-12-31', 'news': 'pmfby-rabi-2026-27-31-december-mp-up-odisha-15-december', 'related': 'pm-fasal-bima-yojana', 'hi': ('मप्र और झांसी (यूपी): रबी फसल बीमा', 'रिपोर्टों के अनुसार आख़िरी तारीख़ 31 दिसंबर 2026; अपनी फसल की तारीख़ स्थानीय स्तर पर जाँचें।'), 'en': ('MP and Jhansi (UP): rabi crop insurance', 'Reports give 31 December 2026; check the date for your crop locally.')},
 {'date': '2026-12-15', 'news': 'uttarakhand-nanda-gaura-applications-extended-15-december-2026', 'related': 'uttarakhand-nanda-gaura', 'hi': ('उत्तराखंड: नंदा गौरा योजना', 'रिपोर्टों के अनुसार आवेदन की तारीख़ 15 दिसंबर 2026 तक बढ़ाई गई है।'), 'en': ('Uttarakhand: Nanda Gaura Yojana', 'Reports say applications are extended to 15 December 2026.')},
 {'date': '2026-12-10', 'news': 'odisha-laptop-scheme-godabarisha-last-date-10-december-2026', 'related': '', 'hi': ('ओडिशा: लैपटॉप योजना (₹30,000)', 'रिपोर्ट के अनुसार scholarship.odisha.gov.in पर आवेदन की तारीख़ 10 दिसंबर 2026 तक बढ़ाई गई है।'), 'en': ('Odisha: laptop scheme (Rs 30,000)', 'A report says applications on scholarship.odisha.gov.in are extended to 10 December 2026.')},
 {'date': '2026-12-31', 'news': 'nsp-scholarships-last-date-extended-31-december-2026', 'related': 'central-post-matric-scholarship-sc', 'hi': ('NSP छात्रवृत्तियाँ (कई केंद्रीय योजनाएँ)', 'रिपोर्टों के अनुसार कई योजनाओं की आख़िरी तारीख़ 31 दिसंबर 2026; अपनी योजना की तारीख़ पोर्टल पर देखें।'), 'en': ('NSP scholarships (many central schemes)', 'Reports say many schemes close on 31 December 2026; check your scheme on the portal.')},
]

DEADLINES += [
 {'date': '2026-12-15', 'news': 'karnataka-ration-card-ekyc-extended-15-december-2026', 'related': '', 'hi': ('कर्नाटक: राशन कार्ड e-KYC', 'रिपोर्टों के अनुसार बढ़ाई गई आख़िरी तारीख़; राशन दुकान या ऐप से कराएँ।'), 'en': ('Karnataka: ration card e-KYC', 'Extended last date as per reports; do it at the ration shop or through the app.')},
 {'date': '2026-12-31', 'news': 'rajasthan-rabi-crop-insurance-31-december-2026', 'related': 'pm-fasal-bima-yojana', 'hi': ('राजस्थान: रबी फसल बीमा', 'ऋणी किसान बीमा से बाहर रहना चाहें तो 24 दिसंबर तक बैंक को लिखित में दें; Farmer ID ज़रूरी।'), 'en': ('Rajasthan: rabi crop insurance', 'Loanee farmers opting out must tell the bank in writing by 24 December; Farmer ID required.')},
]

DEADLINES += [
 {'date': '2026-12-31', 'news': 'rajasthan-scholarship-scooty-last-date-31-december-2026', 'related': 'rajasthan-kalibai-bheel-scooty-yojana', 'hi': ('राजस्थान: स्कूटी और उच्च शिक्षा छात्रवृत्ति', 'रिपोर्टों के अनुसार बढ़ाई गई तारीख़; जन आधार पहले अपडेट करें।'), 'en': ('Rajasthan: scooty and higher education scholarships', 'Extended date as per reports; update Jan Aadhaar first.')},
 {'date': '2026-12-31', 'news': 'rajasthan-pension-annual-verification-31-december-2026', 'related': 'rajasthan-social-security-pension', 'hi': ('राजस्थान: पेंशन वार्षिक सत्यापन', 'ई-मित्र या RajSSP ऐप से सत्यापन कराएँ।'), 'en': ('Rajasthan: annual pension verification', 'Verify at e-Mitra or through the RajSSP app.')},
 {'date': '2026-12-31', 'news': 'bihar-cluster-horticulture-subsidy-apply-31-december-2026', 'related': '', 'hi': ('बिहार: क्लस्टर बागवानी अनुदान', 'कृषि विभाग के DBT पोर्टल से आवेदन; 30 दिसंबर से पहले कर लें।'), 'en': ('Bihar: cluster horticulture subsidy', 'Apply on the Agriculture Department DBT portal; do it before 30 December.')},
 {'date': '2026-12-15', 'news': 'haryana-sc-farmer-tractor-subsidy-3-lakh-last-date-15-december-2026', 'related': '', 'hi': ('हरियाणा: SC किसान ट्रैक्टर सब्सिडी', 'agriharyana.gov.in पर आवेदन; 45 HP से ऊपर के ट्रैक्टर पर ₹3 लाख तक।'), 'en': ('Haryana: SC farmer tractor subsidy', 'Apply on agriharyana.gov.in; up to ₹3 lakh on a tractor above 45 HP.')},
]

DEADLINES += [
 {'date': '2026-12-31', 'news': 'rajasthan-ambedkar-dbt-voucher-last-date-31-december-2026', 'related': '', 'hi': ('राजस्थान: अंबेडकर DBT वाउचर', 'किराए पर रहने वाले पात्र कॉलेज छात्र SSO पोर्टल या ई-मित्र से आवेदन करें।'), 'en': ('Rajasthan: Ambedkar DBT Voucher', 'Eligible male college students living on rent apply via the SSO portal or e-Mitra.')},
 {'date': '2026-12-31', 'news': 'haryana-sugarcane-subsidy-10-acre-last-date-31-december-2026', 'related': '', 'hi': ('हरियाणा: गन्ना अनुदान आवेदन', 'agriharyana.gov.in पर ऑनलाइन आवेदन करें।'), 'en': ('Haryana: sugarcane subsidy application', 'Apply online at agriharyana.gov.in.')},
]

DEADLINES += [
 {'date': '2026-12-22', 'news': 'up-cm-kamal-yojana-forms-14-22-december-2026', 'related': 'up-cm-kamal-yojana', 'hi': ('उत्तर प्रदेश: CM कमल योजना के फ़ॉर्म', 'रिपोर्टों के अनुसार महिलाओं के फ़ॉर्म 14 से 22 दिसंबर 2026 के बीच ग्राम सचिवालय, CSC या नगर निकाय केंद्र पर। दिन पहले पक्का करें।'), 'en': ('Uttar Pradesh: CM Kamal Yojana forms', 'Reports say women can submit forms between 14 and 22 December 2026 at the Gram Sachivalaya, CSC or urban body centre. Confirm the days first.')},
 {'date': '2026-12-31', 'news': 'chhattisgarh-rte-admission-2027-28-apply-31-december-2026', 'related': '', 'hi': ('छत्तीसगढ़: RTE दाख़िला 2027-28', 'निजी स्कूल की RTE सीटों के लिए ऑनलाइन आवेदन की आख़िरी तारीख़ 31 दिसंबर 2026 बताई गई है।'), 'en': ('Chhattisgarh: RTE admission 2027-28', 'The last date to apply online for RTE seats in private schools is reported as 31 December 2026.')},
]

DEADLINES += [{'date': '2026-12-31',
  'news': 'karnataka-ration-card-ekyc-extended-31-december-2026',
  'related': '',
  'hi': ('कर्नाटक: राशन कार्ड e-KYC', 'रिपोर्टों के अनुसार आख़िरी विस्तार; राशन दुकान या Anna Seva ऐप से कराएँ।'),
  'en': ('Karnataka: ration card e-KYC', 'Reported as the final extension; do it at the ration shop or on the Anna Seva app.')},
 {'date': '2026-12-31',
  'news': 'nsp-scholarships-last-date-extended-31-december-2026',
  'related': 'central-aicte-pragati-scholarship',
  'hi': ('AICTE प्रगति और सक्षम स्कॉलरशिप', 'NSP पर छात्र आवेदन 31 दिसंबर 2026 तक; कॉलेज सत्यापन 15 जनवरी 2027 तक।'),
  'en': ('AICTE Pragati and Saksham scholarships', 'Student applications on NSP till 31 December 2026; institute verification till 15 January 2027.')}]

# ---------- 17 Dec 2026 ----------
DEADLINES += [{'date': '2026-12-31',
  'news': 'maharashtra-e-pik-pahani-offline-registration-31-december-2026',
  'related': 'pm-fasal-bima-yojana',
  'hi': ('महाराष्ट्र ई-पीक पाहणी की ऑफ़लाइन नोंद', 'रिपोर्टों के अनुसार तकनीकी दिक्कत वाले मामलों में तलाठी 31 दिसंबर 2026 तक फ़सल ऑफ़लाइन दर्ज कर सकते हैं।'),
  'en': ('Maharashtra e-crop survey: offline entry', 'Reports say that where technical problems blocked the online survey, talathis can record crops offline till 31 December 2026.')},
 {'date': '2026-12-31',
  'news': 'nsp-scholarships-last-date-extended-31-december-2026',
  'related': 'central-aicte-swanath-scholarship',
  'hi': ('AICTE स्वनाथ स्कॉलरशिप', 'रिपोर्टों के अनुसार NSP पर आवेदन 31 दिसंबर 2026 तक; पोर्टल पर तारीख़ देख लें।'),
  'en': ('AICTE Swanath scholarship', 'Reports say NSP applications run till 31 December 2026; check the date on the portal.')}]

# 2026-12-20
DEADLINES += [{'date': '2027-09-30',
  'en': ('Free child Aadhaar biometric update (age 5-17)', 'Reports say free till 30 September 2027; get it done early.'),
  'hi': ('बच्चों का मुफ़्त आधार बायोमेट्रिक अपडेट (5-17 साल)', 'रिपोर्टों के अनुसार मुफ़्त सुविधा 30 सितंबर 2027 तक; पहले करा लें।'),
  'news': 'uidai-free-child-biometric-update-age-5-17-till-30-september-2027',
  'related': ''}]

DEADLINES.extend([{'date': '2026-12-24', 'news': 'haryana-rabi-crop-insurance-agristack-id-31-december-2026', 'related': 'pm-fasal-bima-yojana', 'hi': ('हरियाणा: ऋणी किसान — फसल बीमा से बाहर रहने की घोषणा', 'योजना के 7 दिन वाले नियम के अनुसार, बीमा न चाहने वाले ऋणी किसान 24 दिसंबर 2026 तक बैंक शाखा में लिखकर दें।'), 'en': ('Haryana: loanee farmers — crop insurance opt-out', "Under the scheme's seven-day rule, loanee farmers who do not want cover should tell their bank branch in writing by 24 December 2026.")}, {'date': '2026-12-31', 'news': 'haryana-rabi-crop-insurance-agristack-id-31-december-2026', 'related': 'pm-fasal-bima-yojana', 'hi': ('हरियाणा: रबी फसल बीमा और एग्रीस्टैक पंजीकरण', 'रिपोर्टों के अनुसार रबी 2026-27 बीमा और प्रीमियम की आख़िरी तारीख़ 31 दिसंबर 2026; एग्रीस्टैक ID ज़रूरी।'), 'en': ('Haryana: rabi crop insurance and AgriStack registration', 'Reports say the last date for rabi 2026-27 insurance and premium is 31 December 2026; AgriStack ID needed.')}, {'date': '2026-12-31', 'news': 'sir-final-voter-list-22-december-2026-check-name-appeal', 'related': '', 'hi': ('दिल्ली SIR: छूटे मतदाताओं के गणना फ़ॉर्म', 'रिपोर्ट के अनुसार सुप्रीम कोर्ट के आदेश के बाद छूटे पात्र मतदाता 31 दिसंबर 2026 तक BLO से फ़ॉर्म लेकर दे सकते हैं।'), 'en': ('Delhi SIR: forms for left-out voters', 'A report says that after a Supreme Court order, left-out eligible voters can submit forms (available with the BLO) till 31 December 2026.')}])

DEADLINES.extend([{'date': '2026-12-31', 'news': 'nsp-central-scholarships-31-december-2026-last-week-list-verification-january', 'related': 'central-post-matric-scholarship-sc',
  'hi': ('NSP: PM-USP CSSS सहित कई केंद्रीय छात्रवृत्तियों में छात्र आवेदन', 'NSP पन्ने के अनुसार PM-USP CSSS की आख़िरी तारीख़ 31-12-2026; बाक़ी योजनाओं की तारीख़ पोर्टल पर मिलाएँ।'),
  'en': ('NSP: student applications for PM-USP CSSS and other central scholarships', 'The NSP page gives 31-12-2026 for PM-USP CSSS; match the date of other schemes on the portal.')}])

DEADLINES.extend([{'date': '2027-01-24', 'news': 'census-2027-self-enumeration-10-24-january-2027-house-visits-25-january', 'related': '', 'hi': ('जनगणना 2027: ऑनलाइन स्वयं-गणना की आख़िरी तारीख़', 'रिपोर्टों के अनुसार यूपी, पंजाब, गोवा, उत्तराखंड, मणिपुर आदि को छोड़कर बाक़ी राज्यों में स्वयं-गणना 10 से 24 जनवरी 2027 तक; उसके बाद घर-घर गणना।'), 'en': ('Census 2027: last day of online self-enumeration', 'Reports say that outside UP, Punjab, Goa, Uttarakhand, Manipur and a few other areas, self-enumeration runs 10 to 24 January 2027, followed by house-to-house enumeration.')}])

DEADLINES += [{'date': '2026-12-31', 'news': 'belated-itr-ay-2026-27-last-date-31-december-2026-late-fee-1000-5000-revised-return-fee-from-january', 'related': '', 'hi': ('देर से (belated) ITR, आकलन वर्ष 2026-27 की आख़िरी तारीख़', 'आयकर पोर्टल के अनुसार 31 दिसंबर 2026 तक या आकलन पूरा होने से पहले; फ़ीस ₹1,000 (आय ₹5 लाख तक) या ₹5,000।'), 'en': ('Last date for belated ITR, AY 2026-27', 'Per the income tax portal: 31 December 2026 or before assessment is completed, whichever is earlier; fee ₹1,000 (income up to ₹5 lakh) or ₹5,000.')}]

DEADLINES += [{'date': '2027-02-28', 'news': 'pm-surya-ghar-portal-reopen-4-january-2027-new-applications-7-day-vendor-rule', 'related': 'pm-surya-ghar-muft-bijli-yojana', 'hi': ('पीएम सूर्य घर: नए लोन आवेदन की आख़िरी तारीख़', 'रिपोर्टों के अनुसार MNRE के 21 दिसंबर के आदेश में नए लोन आवेदन (JanSamarth पोर्टल) 28 फ़रवरी 2027 तक; पोर्टल 4 जनवरी 2027 शाम 4 बजे फिर खुलेगा।'), 'en': ('PM Surya Ghar: last date for fresh loan applications', "Reports say MNRE's 21 December order accepts fresh loan applications (JanSamarth portal) till 28 February 2027; the portal reopens at 4 PM on 4 January 2027.")}]


DEADLINES += [{'date': '2026-12-31', 'news': 'aadhaar-email-update-free-till-31-december-2026-aadhaar-app-rs-75-after', 'related': '', 'hi': ('आधार में ईमेल अपडेट मुफ़्त: आख़िरी तारीख़', 'रिपोर्टों के अनुसार आधार ऐप से ईमेल जोड़ना/बदलना 31 दिसंबर 2026 तक मुफ़्त; उसके बाद सामान्य शुल्क ₹75।'), 'en': ('Aadhaar email update free: last date', 'Reports say adding or changing an email in the Aadhaar App is free till 31 December 2026; the usual fee afterwards is reported as ₹75.')}]


DEADLINES += [{'date': '2027-01-23',
  'en': ('Kendriya Vidyalaya 2027-28: Class 1 / Balvatika-1, 3 registration', 'Reports say online registration runs from 4 January to 23 January 2027 (7 pm); confirm dates on the KVS website.'),
  'hi': ('केंद्रीय विद्यालय 2027-28: कक्षा 1 / बालवाटिका-1,3 पंजीकरण', 'रिपोर्टों के अनुसार ऑनलाइन पंजीकरण 4 जनवरी 2027 से 23 जनवरी 2027 (शाम 7 बजे) तक; तारीख़ें KVS की साइट पर पक्की करें।'),
  'news': 'kvs-admission-2027-28-class-1-balvatika-online-registration-4-23-january-2027',
  'related': ''},
 {'date': '2027-01-01', 'news': 'used-vehicle-dealer-sale-rules-form-29c-10-day-take-back-from-1-january-2027', 'related': '', 'hi': ('पुरानी गाड़ी डीलर को देने के नए नियम लागू', 'फ़ॉर्म 29C के बाद 10 दिन में गाड़ी वापस लेने का हक़, डीलर-से-डीलर ट्रांसफ़र पर सीमा; 1 जनवरी 2027 से (PIB, 16 दिसंबर 2026)।'), 'en': ('Used-vehicle dealer sale rules start', '10-day take-back after Form 29C, cap on dealer-to-dealer transfers; effective 1 Jan 2027 (PIB, 16 Dec 2026).')}]
