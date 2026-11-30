# -*- coding: utf-8 -*-
# Upcoming deadlines page (/deadlines.html). Only dates already reported in a verified khabar post. Past dates drop off automatically at build time.
# Fields: date (ISO), news (khabar slug it comes from), related (yojana slug), hi/en = (title, one-line note). Add new rows from the daily routine.
DEADLINES = [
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
 {'date': '2027-03-31', 'news': 'pm-surya-ghar-archiving-inactive-applications-30-november-2026', 'related': 'pm-surya-ghar-muft-bijli-yojana', 'hi': ('पीएम सूर्य घर: इंस्टॉलेशन पूरा कर ब्योरा डालने की अंतिम तारीख़', 'रिपोर्टों के अनुसार सब्सिडी के लिए 31 मार्च 2027 तक इंस्टॉलेशन और पोर्टल पर जानकारी ज़रूरी; अटके आवेदन 30 नवंबर, 10/20/30 दिसंबर को आर्काइव हो सकते हैं।'), 'en': ('PM Surya Ghar: last date to complete installation and upload details', 'Reports say installation and portal details are needed by 31 March 2027 for the subsidy; stalled applications may be archived on 30 November and 10/20/30 December.')},
]
