# -*- coding: utf-8 -*-
import re, os, json, html, shutil, datetime
import calcs3, guides, news, data10, data_daily, calcs2, calcdata, data9, tags, data4, data5, data6, data7, data8, en3, en4, en5, en6, static_hi, static_en
calcs2.CALCS.extend(calcs3.CALCS)
from data1 import Y, CATS
EN = en6.EN
CALC = calcdata.CALC
import seo_boost; seo_boost.apply(Y, EN)  # extra FAQ for real Google queries
import seo_auto; seo_auto.apply(Y, EN)
import prune  # 27 Dec 2026: merged/noindexed thin khabar posts (see prune.py)
news.NEWS = [n for n in news.NEWS if n["slug"] not in prune.MERGED]

# ======= CONFIG: sirf ye 4 cheezein badalni hain =======
SITE_NAME   = "आशा योजना"
SITE_NAME_EN= "Asha Yojana"
SITE_URL    = "https://ashayojana.com"     # apna domain (bina / ke) - sitemap ke liye
ADSENSE_PUB = "ca-pub-5169642227203900"                            # e.g. "ca-pub-1234567890123456"  (approval ke baad)
FORM_URL = ""   # paste Google Form link here (https://forms.gle/...); when set, FAQ/report buttons use the form instead of email
CONTACT_EMAIL = "ashayojana.contact@gmail.com"                          # apna contact email
# ========================================================
PH = "YOUR-DOMAIN" in SITE_URL
# Search-Console driven title overrides (25 Nov 2026): only wording from facts already on the page.
SEO_TITLES = {
 "tamilnadu-free-milch-cow-goat-scheme": {"hi": "तमिलनाडु मुफ़्त गाय-बकरी योजना 2026: पात्रता, आवेदन और स्थिति", "en": "Tamil Nadu Free Cow & Goat Scheme 2026: Eligibility, Apply & Status"},
 "punjab-free-electricity": {"hi": "पंजाब 300 यूनिट मुफ़्त बिजली: पात्रता, शर्तें व आवेदन", "en": "Punjab 300 Units Free Electricity: Eligibility & How to Apply"},
 "uttarakhand-nanda-gaura": {"hi": "गौरा/गोरा देवी कन्या धन योजना (नंदा गौरा), उत्तराखंड – आवेदन", "en": "Gaura/Gora Devi Kanya Dhan Yojana (Nanda Gaura) Uttarakhand: Apply"},
 "westbengal-ayushman-bharat-swasthya-sathi": {"hi": "पश्चिम बंगाल आयुष्मान भारत (स्वास्थ्य साथी) – पात्रता व आवेदन", "en": "West Bengal Ayushman Bharat (Swasthya Sathi): Eligibility & Apply"},
 "central-national-family-benefit-scheme": {"hi": "राष्ट्रीय परिवार लाभ योजना (NFBS) ₹20,000 – पात्रता व आवेदन", "en": "National Family Benefit Scheme (NFBS) ₹20,000: Eligibility & Apply"},
 "ayushman-vay-vandana-yojana": {"hi": "आयुष्मान वय वंदना कार्ड (70+): पात्रता, लाभ व आवेदन", "en": "Ayushman Vay Vandana Card (70+): Eligibility, Benefits & Apply"},
 "central-nikshay-poshan-yojana": {"hi": "नि-क्षय पोषण योजना ₹1,000 महीना – पात्रता व आवेदन", "en": "Ni-kshay Poshan Yojana ₹1,000 a Month: Eligibility & Apply"},
 "karnataka-yuva-nidhi": {"hi": "कर्नाटक युवा निधि: बंद हुई? कब मिलेगा, ₹3,000 राशि व कैसे क्लेम करें", "en": "Karnataka Yuva Nidhi: Stopped? When Paid, ₹3,000 Amount & How to Claim"},
 "odisha-subhadra": {"hi": "सुभद्रा योजना ओडिशा: किस्त की स्थिति, आवेदन व पात्रता", "en": "Subhadra Yojana Odisha: Instalment Status, How to Apply & Eligibility"},
 "up-scholarship": {"hi": "यूपी छात्रवृत्ति 2026-27: स्टेटस चेक, आख़िरी तारीख़, पात्रता", "en": "UP Scholarship 2026-27: Status Check, Last Date & Eligibility"},
 "pm-matru-vandana-yojana": {"hi": "मातृ वंदना योजना (PMMVY): ₹5,000 दो किस्तों में – पात्रता व आवेदन", "en": "PM Matru Vandana Yojana (PMMVY): ₹5,000 in 2 Instalments – Apply"},
 "up-samuhik-vivah-yojana": {"hi": "यूपी सामूहिक विवाह योजना: ₹1 लाख, दुल्हन को ₹64,000 – आवेदन", "en": "UP Samuhik Vivah Yojana: ₹1 Lakh, ₹64,000 to Bride – Apply"},
}
LASTMOD = "2026-12-23"
# ---- real page dates (sitemap lastmod, datePublished/dateModified) - audit fix 23 Dec 2026 ----
# pagedates.json keeps first-publish dates and content fingerprints; a page's date moves only when its content changes.
import hashlib
TODAY = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)).date().isoformat()  # IST
PD = json.load(open("pagedates.json", encoding="utf-8")) if os.path.exists("pagedates.json") else {}
def _fp(obj): return hashlib.sha1(json.dumps(obj, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()[:12]
def pdate(key, obj=None):
    """first-publish date (and fingerprint-based modified date) for a page key like 'guides/<slug>'"""
    r = PD.get(key)
    if r is None: r = PD[key] = {"pub": TODAY, "mod": TODAY}
    if obj is not None:
        h = _fp(obj)
        if r.get("h") != h:
            if "h" in r: r["mod"] = TODAY
            r["h"] = h
    r.setdefault("mod", r["pub"])
    return r
SMOD = {}   # url -> lastmod for sitemap
PUBLISHER = {"@type":"Organization","name":"Asha Yojana","url":SITE_URL,"logo":{"@type":"ImageObject","url":SITE_URL+"/img/icon-512.png","width":512,"height":512}}
OUT = "site"
e = html.escape
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
CSS = open("style.css", encoding="utf-8").read()
import hashlib
CSSV = hashlib.md5(CSS.encode()).hexdigest()[:8]
open(OUT+"/style.css","w",encoding="utf-8").write(CSS)
shutil.copy("og-image.png", OUT+"/og-image.png")
if os.path.isdir("img"): shutil.copytree("img", OUT+"/img")
# listing-card thumbnails (600x315) so khabar/guide lists do not load full 1200x630 photos
def _make_thumbs():
    try:
        from PIL import Image
    except Exception:
        return
    os.makedirs(OUT+"/img/t", exist_ok=True)
    for fn in os.listdir(OUT+"/img"):
        if fn.endswith((("-hi.jpg","-en.jpg"))):
            try:
                im = Image.open(OUT+"/img/"+fn).convert("RGB")
                if im.width > 600:
                    im = im.resize((600, round(im.height*600/im.width)), Image.LANCZOS)
                im.save(OUT+"/img/t/"+fn, "JPEG", quality=72, optimize=True, progressive=True)
            except Exception:
                pass
_make_thumbs()
# audit fix 23 Dec 2026: WebP copies of every JPG (about half the size); pages show WebP, og:image/schema keep JPG
def _webp1(fp):
    try:
        from PIL import Image
        Image.open(fp).convert("RGB").save(fp[:-4]+".webp", "WEBP", quality=78, method=4)
        return True
    except Exception:
        try: os.remove(fp[:-4]+".webp")
        except OSError: pass
        return False
def _make_webp():
    try:
        import PIL  # noqa
    except Exception:
        return
    from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
    fs = [os.path.join(d, f) for d in (OUT+"/img", OUT+"/img/t") if os.path.isdir(d) for f in os.listdir(d) if f.endswith(".jpg") and not os.path.exists(os.path.join(d, f[:-4]+".webp"))]
    # Processes only when run as a script; when imported (tools/dupcheck.py) a process pool deadlocks, so use threads
    with (ProcessPoolExecutor() if __name__ == "__main__" else ThreadPoolExecutor()) as ex: ok = sum(ex.map(_webp1, fs, chunksize=16))
    print(f"webp: {ok}/{len(fs)} made" + ("" if ok == len(fs) else " (pages fall back to JPG for the rest)"))
if __name__ != "__mp_main__": _make_webp()  # also when tools/dupcheck.py imports build (it rebuilds site/), else the WebP files vanish
def _timg(name):
    return "/img/t/"+name if os.path.exists(OUT+"/img/t/"+name) else "/img/"+name
shutil.copy("BingSiteAuth.xml", OUT+"/BingSiteAuth.xml")
open(OUT+"/a8f45ee04a54231a085577bbe7ae63ec.txt","w").write("a8f45ee04a54231a085577bbe7ae63ec")  # IndexNow key file
open(OUT+"/OneSignalSDKWorker.js","w").write('importScripts("https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.sw.js");\n')

HDRJS = '<script>(function(){var h=document.querySelector(".hd");if(!h)return;var t=false,ly=0;var lk=0;function f(){t=false;var y=window.pageYOffset||0,n=Date.now();if(n<lk){return}var room=document.documentElement.scrollHeight-window.innerHeight;if(y>220&&room>520&&!h.classList.contains("shr")){var h0=h.offsetHeight;h.classList.add("shr");h.style.marginBottom=(18+h0-h.offsetHeight)+"px";lk=n+350}else if(y<30&&h.classList.contains("shr")){h.classList.remove("shr");h.classList.remove("rev");h.style.marginBottom="";lk=n+350}if(h.classList.contains("shr")){if(y<ly-14)h.classList.add("rev");else if(y>ly+14)h.classList.remove("rev")}if(Math.abs(y-ly)>14)ly=y}window.addEventListener("scroll",function(){if(!t){t=true;requestAnimationFrame(f)}},{passive:true});setInterval(function(){if(!t){t=true;requestAnimationFrame(f)}},400);f()})();</script><script>(function(){var b=document.createElement("button");b.id="totop";b.type="button";b.setAttribute("aria-label","Back to top");b.innerHTML="&#8679;";b.onclick=function(){window.scrollTo({top:0,behavior:"smooth"})};document.body.appendChild(b);var t=false;function f(){t=false;b.className=(window.pageYOffset||0)>500?"on":""}window.addEventListener("scroll",function(){if(!t){t=true;requestAnimationFrame(f)}},{passive:true});f()})();</script>'
STATES = {"up": ("उत्तर प्रदेश","Uttar Pradesh"), "bihar": ("बिहार","Bihar"), "mp": ("मध्य प्रदेश","Madhya Pradesh"), "rajasthan": ("राजस्थान","Rajasthan"), "maharashtra": ("महाराष्ट्र","Maharashtra"), "gujarat": ("गुजरात","Gujarat"), "delhi": ("दिल्ली","Delhi"), "haryana": ("हरियाणा","Haryana"), "karnataka": ("कर्नाटक","Karnataka"), "westbengal": ("पश्चिम बंगाल","West Bengal"), "tamilnadu": ("तमिलनाडु","Tamil Nadu"), "ap": ("आंध्र प्रदेश","Andhra Pradesh"), "arunachal": ("अरुणाचल प्रदेश","Arunachal Pradesh"), "assam": ("असम","Assam"), "chhattisgarh": ("छत्तीसगढ़","Chhattisgarh"), "goa": ("गोवा","Goa"), "himachal": ("हिमाचल प्रदेश","Himachal Pradesh"), "jharkhand": ("झारखंड","Jharkhand"), "kerala": ("केरल","Kerala"), "manipur": ("मणिपुर","Manipur"), "meghalaya": ("मेघालय","Meghalaya"), "mizoram": ("मिज़ोरम","Mizoram"), "nagaland": ("नागालैंड","Nagaland"), "odisha": ("ओडिशा","Odisha"), "punjab": ("पंजाब","Punjab"), "sikkim": ("सिक्किम","Sikkim"), "telangana": ("तेलंगाना","Telangana"), "tripura": ("त्रिपुरा","Tripura"), "uttarakhand": ("उत्तराखंड","Uttarakhand"), "jk": ("जम्मू और कश्मीर","Jammu & Kashmir")}
CATS_EN = {
 "kisan":("Farmer Schemes","Direct income support and cheap credit for farmers"),
 "swasthya":("Health Schemes","Free treatment and health insurance"),
 "mahila":("Women & Girl Schemes","Savings and support schemes for girls and women"),
 "rozgar":("Jobs & Loans","Loans and support to start your own work"),
 "bima":("Insurance & Pension","Low-premium protection and old-age pension"),
 "ghar":("Home, Ration & Energy","Housing, free ration, cooking gas and solar schemes"),
 "shiksha":("Education & Scholarships","Scholarships and education loans for studies"),
}
UPD = {"hi":"15 नवंबर 2026","en":"15 November 2026"}
T = {
 "hi": dict(lang="hi", loc="hi_IN", font="Noto+Sans+Devanagari", site=SITE_NAME, home="होम", other="English", otherlbl="Read in English",
   ded="माँ आशा जी को समर्पित", tagline="सरकारी योजनाओं की सरल हिंदी जानकारी। यह एक <b>निजी, गैर-सरकारी</b> सूचना वेबसाइट है और किसी सरकारी विभाग से संबद्ध नहीं है।",
   info="जानकारी", aboutl="हमारे बारे में", contactl="संपर्क करें", privl="गोपनीयता नीति", disl="अस्वीकरण", termsl="उपयोग की शर्तें", catl="श्रेणियाँ", statel="राज्य",
   copy="आवेदन से पहले हमेशा आधिकारिक वेबसाइट पर जानकारी की पुष्टि करें।", more="पूरी जानकारी →", ad="विज्ञापन",
   central="केंद्र सरकार", lastchk="अंतिम जाँच", what="योजना क्या है?", ben="मुख्य लाभ", elig="पात्रता – कौन आवेदन कर सकता है?", notelig="कौन पात्र नहीं है / ध्यान रखें",
   docs="ज़रूरी दस्तावेज़", steps="आवेदन कैसे करें? (स्टेप बाय स्टेप)", faq="अक्सर पूछे जाने वाले सवाल", also="इन्हें भी देखें",
   warn="<b>सावधान:</b> सरकारी योजना के आवेदन के नाम पर किसी एजेंट या वेबसाइट को पैसे न दें। आधिकारिक पोर्टल पर आवेदन आम तौर पर निःशुल्क होता है। OTP, PIN या बैंक की गोपनीय जानकारी किसी से साझा न करें।",
   ttl=" – पात्रता व आवेदन", cattl=" – सरकारी योजनाएँ",
   h1="सरकारी योजनाओं की सही और आसान जानकारी", hp="पात्रता, लाभ, दस्तावेज़ और आवेदन का तरीका – सरल हिंदी में। हर पेज पर आधिकारिक पोर्टल का लिंक।",
   findl="योजना खोजक", findh="आपके लिए कौन-सी योजना?", findp="अपना राज्य चुनें और बताएँ कि आप कौन हैं। हम आपके लिए काम की योजनाएँ दिखाएँगे।", findst="आपका राज्य", findall="सभी राज्य", findwho="मैं हूँ… (एक या ज़्यादा चुनें)", findbtn="योजनाएँ दिखाएँ", findres="आपके लिए ये योजनाएँ मिलीं", findnote="यह सिर्फ़ सुझाव है, पात्रता की पक्की जाँच नहीं। हर योजना के पेज पर पात्रता पढ़ें और आधिकारिक पोर्टल से पुष्टि करें।", findnone="कुछ चुनकर बटन दबाएँ।", findgo="🔎 आपके लिए कौन-सी योजना? (योजना खोजक)",
   dedtop="🪔 माँ आशा जी को समर्पित · हर घर तक योजनाओं की रोशनी", ph="🔍 योजना खोजें… जैसे: किसान, बीमा, पेंशन, लोन",
   statesh="राज्यवार योजनाएँ", statesub="अपने राज्य की योजनाएँ देखें। केंद्र शासित प्रदेशों के लिए केंद्र सरकार की योजनाएँ देखें।", cnt="योजनाएँ", central_h="केंद्र सरकार की योजनाएँ (पूरे देश के लिए)",
   statenote="नीचे दी गई योजनाएँ सिर्फ़ इस राज्य के निवासियों के लिए हैं। केंद्र सरकार की योजनाएँ हर राज्य में लागू हैं।", seecentral="केंद्र सरकार की योजनाएँ देखें →", soon="जल्द आ रहा है: और राज्य",
   how="हम कैसे काम करते हैं", howl=["जानकारी आधिकारिक पोर्टल और विश्वसनीय स्रोतों से जाँचकर लिखी जाती है।","हर पेज पर अंतिम जाँच की तारीख़ दी जाती है।","बदलने वाली रकम/दरों के लिए आधिकारिक पोर्टल की पुष्टि की सलाह दी जाती है।","हम आवेदन के बदले कोई पैसा नहीं लेते और न किसी एजेंट से जुड़े हैं।"],
   nores="कोई योजना नहीं मिली। दूसरा शब्द आज़माएँ।", homettl=" – सरकारी योजनाओं की जानकारी हिंदी में (पात्रता, लाभ, आवेदन)",
   homedesc="पीएम किसान, आयुष्मान भारत, उज्ज्वला, सुकन्या समृद्धि, मुद्रा लोन और भारत के सभी राज्यों की मुख्य योजनाओं की सरल हिंदी जानकारी।"),
 "en": dict(lang="en", loc="en_IN", font="Noto+Sans", site=SITE_NAME_EN, home="Home", other="हिन्दी", otherlbl="हिंदी में पढ़ें",
   ded="Dedicated to my mother, Asha ji", tagline="Simple information on government schemes. This is a <b>private, non-government</b> information website and is not affiliated with any government department.",
   info="Information", aboutl="About us", contactl="Contact us", privl="Privacy Policy", disl="Disclaimer", termsl="Terms of Use", catl="Categories", statel="States",
   copy="Always confirm the information on the official website before applying.", more="Full details →", ad="Advertisement",
   central="Central Government", lastchk="Last checked", what="What is the scheme?", ben="Key benefits", elig="Eligibility – who can apply", notelig="Who is not eligible / things to note",
   docs="Documents required", steps="How to apply (step by step)", faq="Frequently asked questions", also="Also see",
   warn="<b>Beware:</b> Do not pay any agent or website in the name of applying for a government scheme. Applying on the official portal is generally free. Do not share OTP, PIN or confidential bank details with anyone.",
   ttl=" – Eligibility & Apply", cattl=" – Government Schemes",
   h1="Accurate and easy information on government schemes", hp="Eligibility, benefits, documents and how to apply – in simple language. Every page links to the official portal.",
   findl="Scheme finder", findh="Which scheme is for you?", findp="Choose your state and tell us who you are. We will show schemes that may be useful for you.", findst="Your state", findall="All states", findwho="I am… (choose one or more)", findbtn="Show schemes", findres="Schemes that may suit you", findnote="This is only a suggestion, not a confirmation of eligibility. Read the eligibility on each scheme page and confirm on the official portal.", findnone="Pick something and press the button.", findgo="🔎 Which scheme is for you? (Scheme finder)",
   dedtop="🪔 Dedicated to my mother, Asha ji · Light of schemes for every home", ph="🔍 Search schemes… e.g. farmer, insurance, pension, loan",
   statesh="State-wise schemes", statesub="See schemes of your state. For Union Territories, see the Central Government schemes.", cnt="schemes", central_h="Central Government schemes (for all of India)",
   statenote="The schemes below are only for residents of this state. Central Government schemes apply in every state.", seecentral="See Central Government schemes →", soon="Coming soon: more states",
   how="How we work", howl=["Information is written after checking official portals and reliable sources.","The date of last check is shown on every page.","For amounts/rates that change, we advise confirming on the official portal.","We take no money for applications and are not tied to any agent."],
   nores="No scheme found. Try another word.", homettl=" – Government Schemes in Hindi & English",
   homedesc="Simple information on PM Kisan, Ayushman Bharat, Ujjwala, Sukanya Samriddhi, Mudra loan and state schemes of all states of India, in Hindi and English."),
}

ONESIGNAL_APP_ID = "5af3a852-10ca-4416-8c37-e204286772e1"
ONESIGNAL = """<script src="https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js" defer></script>
<script>window.OneSignalDeferred=window.OneSignalDeferred||[];OneSignalDeferred.push(async function(OneSignal){try{await OneSignal.init({appId:"%s",allowLocalhostAsSecureOrigin:false});var asked=false;var pv=1;try{pv=(+sessionStorage.getItem("ay_pv")||0)+1;sessionStorage.setItem("ay_pv",pv)}catch(e){}function ask(){if(asked||pv<2)return;asked=true;try{OneSignal.Slidedown.promptPush();}catch(e){}}setTimeout(function(){window.addEventListener("scroll",ask,{once:true,passive:true});},25000);var b=document.getElementById("pushbtn");if(b)b.addEventListener("click",function(ev){ev.preventDefault();try{OneSignal.Slidedown.promptPush({force:true});}catch(e){}});}catch(e){}});</script>""" % ONESIGNAL_APP_ID

CLARITY = """<script>(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i+"?ref=bwt";y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","zfpiaxq0te");</script>"""
GA_SNIPPET = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-MGNDZDNDG8"></script>
<script>window.dataLayer = window.dataLayer || [];function gtag(){dataLayer.push(arguments);}gtag('js', new Date());gtag('config', 'G-MGNDZDNDG8');document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="whatsapp.com/channel/"]');if(!a)return;gtag('event','whatsapp_join_click',{position:a.closest('.savewa')?'after_save':a.closest('.wabox')?'box':a.closest('.fcta')?'footer':'other',transport_type:'beacon'});},true);document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="facebook.com/ashayojana"]');if(!a)return;gtag('event','facebook_follow_click',{position:a.closest('.wabox')?'box':a.closest('.fcta')?'footer':a.closest('.fsoc')?'footer_link':'other',transport_type:'beacon'});},true);</script>"""
def adscript():
    return f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_PUB}" crossorigin="anonymous"></script>' if ADSENSE_PUB else ""
WA_URL = "https://whatsapp.com/channel/0029Vb93ObIKmCPZX9XLho1U"
FB_URL = "https://www.facebook.com/ashayojana"
def fbbtn(lang, short=False):
    tx = ("Facebook" if short else ("Facebook पेज फ़ॉलो करें" if lang=="hi" else "Follow us on Facebook"))
    return f'<a class="btn fbbtn" href="{FB_URL}" target="_blank" rel="noopener"><img src="/img/logo-facebook.png" width="22" height="22" alt="" style="background:#fff;border-radius:50%">{tx}</a>'
def wabox(lang):
    h = ("रोज़ नई सरकारी योजनाओं की जानकारी पाएँ", "नई योजनाएँ, नियम में बदलाव और आख़िरी तारीख़ की खबर, मुफ़्त।", "WhatsApp चैनल जॉइन करें") if lang=="hi" else ("Get new government scheme updates every day", "New schemes, rule changes and deadline alerts, free.", "Join our WhatsApp channel")
    return (f'<div class="wabox"><p class="wbt">{h[0]}</p><p class="wbs">{h[1]}</p><div class="wbtns">'
            f'<a class="btn wabtn" href="{WA_URL}" target="_blank" rel="noopener" onclick="window.clarity&&clarity(&quot;event&quot;,&quot;wa_join_box&quot;)"><img src="/img/logo-whatsapp-white.png" width="24" height="24" alt="">{h[2]}</a>'
            f'{fbbtn(lang)}</div></div>')

def adslot(t):
    # Auto ads (enabled in AdSense) place ads by themselves; manual slots need a data-ad-slot id, so none for now.
    return ""

T["hi"].update(statush="स्थिति (Status) कैसे जाँचें?", issuesh="पैसा नहीं आया? ये वजहें हो सकती हैं", calcgo="🧮 सुकन्या समृद्धि कैलकुलेटर", calcl="सुकन्या समृद्धि कैलकुलेटर", calcall="🧮 सभी कैलकुलेटर")
T["en"].update(statush="How to check your status", issuesh="Payment not received? Possible reasons", calcgo="🧮 Sukanya Samriddhi calculator", calcl="Sukanya Samriddhi calculator", calcall="🧮 All calculators")
BKHOSTS = "7nishchay-yojana.bihar 7nishchay-yuvaupmission maayojana.rajasthan aarogyasri.telangana agriculture.telangana ayushmanuttarakhand cg.gov.in dwcd.goa himachalservices jeevandayee kmut.tn kviconline medhasoft merayuva myscheme.gov.in/schemes/mkky orunodoi pmayg.nic pmjay.gov.in pmsvanidhi sarvajanpension socialjustice.mp sspy-up wcdcommpune".split()
T["hi"]["bk"] = "आधिकारिक साइट कभी-कभी धीमी या बंद रहती है। न खुले तो बाद में फिर कोशिश करें, या योजना का नाम यहाँ खोजें:"
T["en"]["bk"] = "Official sites are sometimes slow or down. If it doesn't open, try again later, or search the scheme name here:"
def view(y, lang):
    if lang == "hi":
        d = dict(y); d["url"], d["linklabel"] = y["link"]; return d
    x = EN[y["slug"]]; d = dict(y); d.update(x); d["url"] = y["link"][0]; d["linklabel"] = x["link_label"]; return d
def cname(k, lang): return CATS[k][0] if lang=="hi" else CATS_EN[k][0]
def cdesc(k, lang): return CATS[k][2] if lang=="hi" else CATS_EN[k][1]
def sname(k, lang): return STATES[k][0] if lang=="hi" else STATES[k][1]

_CRED = None
def _pcredit(slug, lang="hi"):
    # auto photos (tools/auto_photos.py) record the photographer in photos/credits.json; Unsplash asks for visible credit
    global _CRED
    if _CRED is None:
        try: _CRED = json.load(open("photos/credits.json", encoding="utf-8"))
        except Exception: _CRED = {}
    c = _CRED.get(slug)
    # owner-supplied images (Gemini/AI-made) get a small "representative image" caption (owner request 26 Dec 2026)
    if c and c.get("name") == "Owner-supplied":
        return f'<p class="pcr">{"प्रतीकात्मक तस्वीर" if lang == "hi" else "Representative image"}</p>'
    if not c or not c.get("link"): return ""  # own/blurred images carry no credit
    q = "?utm_source=ashayojana&utm_medium=referral"
    site, home = ("Pexels", "https://www.pexels.com/") if c.get("site") == "Pexels" else ("Unsplash", "https://unsplash.com/" + q)
    link = c["link"] if site == "Pexels" else c["link"] + q  # UTM referral tags are an Unsplash rule
    ex = "".join(f' &amp; <a href="{html.escape(x["link"] + (q if site == "Unsplash" else ""))}" target="_blank" rel="noopener nofollow">{html.escape(x["name"])}</a>' for x in c.get("extra", []))
    return f'<p class="pcr">Photo: <a href="{html.escape(link)}" target="_blank" rel="noopener nofollow">{html.escape(c["name"])}</a>{ex} / <a href="{html.escape(home)}" target="_blank" rel="noopener nofollow">{site}</a></p>'
ART = set()  # slugs with custom drawn art (tools/make_images.py) instead of a photo
def _hasimg(slug): return slug in ART or os.path.exists(f"photos/{slug}.jpg")
def _phero(slug, outprefix, lang, alt):
    if not _hasimg(slug): return ""
    return f'<img class="nhero" src="/img/{outprefix}{slug}-{lang}.jpg" alt="{html.escape(alt)}" width="1200" height="630">' + _pcredit(slug, lang)
def _cn(n, lang, t):
    return f"{n} योजना" if (n==1 and lang=="hi") else (f"{n} scheme" if n==1 else f"{n} {t['cnt']}")

def _srcp(src, lang):
    if not src: return ""
    return f'<p><a href="{e(src[0])}" target="_blank" rel="noopener nofollow">{e(src[1][0 if lang == "hi" else 1])} ↗</a></p>'

def _note(txt, lang, src=None):
    # short notes stay as they are; long source lists go into a collapsed box under a one-line caution
    if len(txt) <= 170:
        return f'<div class="note">⚠️ {e(txt)}</div>'
    hi = lang == "hi"
    short = "राशि और नियम राज्य या समय के अनुसार बदल सकते हैं। आवेदन से पहले आधिकारिक पोर्टल या हेल्पलाइन से पक्का करें।" if hi else "Amounts and rules can change by state or over time. Confirm on the official portal or helpline before applying."
    lab = "📚 स्रोत और जाँच का ब्योरा" if hi else "📚 Sources and what we checked"
    return f'<div class="note">⚠️ {short}<details class="srcs"><summary>{lab}</summary><p>{e(txt)}</p>{_srcp(src, lang)}</details></div>'

_MON = {"hi":["जनवरी","फ़रवरी","मार्च","अप्रैल","मई","जून","जुलाई","अगस्त","सितंबर","अक्टूबर","नवंबर","दिसंबर"],"en":["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]}
def _fd(iso, lang):
    y, m, d = iso.split("-")
    return f"{int(d)} {_MON[lang][int(m)-1]} {y}"

def _latest(slug, lang):
    # 26 Dec 2026: newest Taaza Khabar posts linked to this scheme (news.py "related"), shown near the top of the yojana page
    items = sorted([n for n in news.NEWS if n.get("related") == slug], key=lambda n: n["date"], reverse=True)[:3]
    if not items: return ""
    lab = "🆕 ताज़ा अपडेट" if lang == "hi" else "🆕 Latest updates"
    lis = "".join(f'<li><a href="../khabar/{n["slug"]}.html">{html.escape(n[lang]["title"])}</a> <small>{_fd(n["date"], lang)}</small></li>' for n in items)
    return f'<aside class="ylat"><b>{lab}</b><ul>{lis}</ul></aside>'

def _savebtn(slug, lang):
    return (f'<p><button class="savebtn" type="button" data-slug="{slug}" data-on="{"✅ सेव किया गया" if lang=="hi" else "✅ Saved"}" data-off="{"🔖 बाद के लिए सेव करें" if lang=="hi" else "🔖 Save for later"}">'
            f'{"🔖 बाद के लिए सेव करें" if lang=="hi" else "🔖 Save for later"}</button> <a class="savelink" href="../saved.html">{"मेरी सेव की हुई योजनाएँ" if lang=="hi" else "My saved schemes"}</a></p>'
            f'<div class="savewa" hidden><p>{"✅ सेव हो गई। इसकी अंतिम तारीख़ या बदलाव की खबर WhatsApp पर चाहिए?" if lang=="hi" else "✅ Saved. Want deadline or rule-change alerts for schemes like this on WhatsApp?"}</p><a class="btn wabtn" href="{WA_URL}" target="_blank" rel="noopener" onclick="window.clarity&&clarity(\'event\',\'wa_join_after_save\')"><img src="/img/logo-whatsapp-white.png" width="22" height="22" alt="" style="vertical-align:-5px;margin-right:6px">{"WhatsApp चैनल जॉइन करें" if lang=="hi" else "Join our WhatsApp channel"}</a></div>')

SAVEJS = ("<script>(function(){var K='ay_saved';function g(){try{return JSON.parse(localStorage.getItem(K)||'[]')}catch(e){return[]}}"
          "function p(a){try{localStorage.setItem(K,JSON.stringify(a))}catch(e){}}"
          "document.querySelectorAll('.savebtn').forEach(function(b){var s=b.dataset.slug;function r(){b.textContent=g().indexOf(s)>-1?b.dataset.on:b.dataset.off}r();"
          "b.addEventListener('click',function(){var a=g(),i=a.indexOf(s);var w=document.querySelector('.savewa');if(i>-1)a.splice(i,1);else a.push(s);p(a);r();if(w)w.hidden=i>-1})})})()</script>")

def _gm(sub):
    import urllib.parse as _u
    return "https://mail.google.com/mail/?view=cm&fs=1&to=%s&su=%s" % (CONTACT_EMAIL, _u.quote(sub))

def _svg(d): return '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+d+'</svg>'
TICON = {
 "find": ("#0f7a5f","#0a5a46", _svg('<circle cx="10.5" cy="10.5" r="6.2"/><path d="M15.2 15.2L21 21"/><path d="M8.2 10.5h4.6M10.5 8.2v4.6" stroke-width="1.5"/>')),
 "ssy": ("#e0568a","#b33a68", _svg('<circle cx="12" cy="12" r="9"/><path d="M8.5 7.8h7M8.5 11h7M8.5 7.8c4.2 0 4.2 6.2 0 6.2l5.2 4.2"/>')),
 "nps-vatsalya-calculator": ("#3b82c4","#25609b", _svg('<path d="M4 20v-5M10 20v-8M16 20v-11"/><path d="M3 20h18"/><path d="M5 9l5-4 3.5 2.5L20 3.5M16.5 3.5H20V7"/>')),
 "pm-surya-ghar-calculator": ("#f0a21a","#c97a06", _svg('<circle cx="12" cy="8.5" r="3.4"/><path d="M12 1.8v1.6M5.6 4.4l1.1 1.1M18.4 4.4l-1.1 1.1M3.8 10.5h1.6M18.6 10.5h1.6"/><path d="M3.5 21v-6.8L12 11l8.5 3.2V21z"/><path d="M9.5 21v-4h5v4"/>')),
 "pmegp-subsidy-calculator": ("#7a5cc9","#5a3fa6", _svg('<path d="M3 21V10.5l6 3.8v-3.8l6 3.8V6.5h3.2V21z"/><path d="M7 17.5h2M12 17.5h2M17 17.5h1" stroke-width="1.6"/>')),
 "ppf-calculator": ("#2f6fd0","#1d4c98", _svg('<path d="M3 9.5L12 4l9 5.5"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8"/><path d="M3 20.5h18"/>')),
 "scss-interest-calculator": ("#d9822b","#a85d12", _svg('<circle cx="12" cy="7.5" r="3.4"/><path d="M5.5 20c0-4 3-6.6 6.5-6.6s6.5 2.6 6.5 6.6"/><path d="M12 15.5c-1-1-2.6-.4-2.4 1 .2 1.2 2.4 2.6 2.4 2.6s2.2-1.4 2.4-2.6c.2-1.4-1.4-2-2.4-1z" stroke-width="1.4"/>')),
 "pomis-monthly-income-calculator": ("#d6453d","#a52a24", _svg('<rect x="3" y="5.5" width="18" height="13" rx="2.4"/><path d="M3.5 7l8.5 6.2L20.5 7"/><path d="M9.5 16.2h5" stroke-width="1.6"/>')),
 "nsc-calculator": ("#6b7a2a","#4b5819", _svg('<path d="M6 3.5h9l3.5 3.5v13.5H6z"/><path d="M14.5 3.8V7.5h3.8"/><path d="M9 11.5h6M9 14.5h6" stroke-width="1.6"/><circle cx="12" cy="18" r="1.5" stroke-width="1.4"/>')),
 "loan-emi-calculator": ("#14867f","#0c625c", _svg('<rect x="5" y="2.8" width="14" height="18.4" rx="2.4"/><rect x="8" y="6" width="8" height="3.4" rx="0.8"/><path d="M8.5 13h.01M12 13h.01M15.5 13h.01M8.5 16.6h.01M12 16.6h.01M15.5 16.6h.01" stroke-width="2.4"/>')),
}
def ticon(k, fallback=""):
    if k not in TICON: return f'<span class="ic">{fallback}</span>'
    a,b,sv = TICON[k]
    return f'<span class="tic" style="background:linear-gradient(145deg,{a},{b})">{sv}</span>'

CATICON = {
 "kisan": ("#4f9a2f","#35701d", _svg('<path d="M12 21V9"/><path d="M12 9c-3.2 0-4.6-2.2-4.6-4.6C10 4.4 12 5.8 12 9z"/><path d="M12 9c3.2 0 4.6-2.2 4.6-4.6C14 4.4 12 5.8 12 9z"/><path d="M12 14.5c-3 0-4.4-2-4.4-4.2 2.6 0 4.4 1.3 4.4 4.2z"/><path d="M12 14.5c3 0 4.4-2 4.4-4.2-2.6 0-4.4 1.3-4.4 4.2z"/><path d="M8 21h8"/>')),
 "swasthya": ("#d8453f","#a82c27", _svg('<path d="M12 20.5s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.8a4.3 4.3 0 0 1 7.5 2.5c0 5.6-7.5 10.2-7.5 10.2z"/><path d="M8.2 12.6h2.2l1.2-2.4 1.6 3.8 1-1.4h1.6" stroke-width="1.5"/>')),
 "mahila": ("#d9548d","#b0356a", _svg('<circle cx="12" cy="8" r="4"/><path d="M12 12v8.5M8.8 17.2h6.4"/>')),
 "rozgar": ("#2f6fd0","#1d4c98", _svg('<rect x="3.5" y="7.5" width="17" height="12" rx="2.3"/><path d="M9 7.5V6a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v1.5"/><path d="M3.5 13h17"/><path d="M11 13v1.8h2V13" stroke-width="1.6"/>')),
 "bima": ("#0f8a6a","#0a6350", _svg('<path d="M12 3l7.5 3v5.6c0 4.4-3.1 7.8-7.5 9.4-4.4-1.6-7.5-5-7.5-9.4V6z"/><path d="M8.6 12.2l2.4 2.4 4.4-4.8"/>')),
 "ghar": ("#e0932a","#b36a0e", _svg('<path d="M3.5 11.2L12 4l8.5 7.2"/><path d="M5.8 9.6V20h12.4V9.6"/><path d="M10 20v-5.5h4V20"/>')),
 "shiksha": ("#7a5cc9","#5a3fa6", _svg('<path d="M2.5 9.5L12 5l9.5 4.5L12 14z"/><path d="M6.5 11.8v4.2c0 1.2 2.5 2.6 5.5 2.6s5.5-1.4 5.5-2.6v-4.2"/><path d="M21.5 9.5V15"/>')),
}
def caticon(y):
    c = CATICON.get(y.get("cat"))
    if not c: return f'<span class="ic">{y["icon"]}</span>'
    return f'<span class="tic" style="background:linear-gradient(145deg,{c[0]},{c[1]})">{c[2]}</span>'

GICON = {
 "id": ("#3b82c4","#25609b", _svg('<rect x="3" y="5.5" width="18" height="13" rx="2.4"/><circle cx="8.6" cy="11" r="2"/><path d="M5.8 16c.6-1.6 1.7-2.3 2.8-2.3s2.2.7 2.8 2.3M14 10h4.5M14 13.5h3.5" stroke-width="1.6"/>')),
 "doc": ("#6b7a2a","#4b5819", _svg('<path d="M6 3.5h9l3.5 3.5v13.5H6z"/><path d="M14.5 3.8V7.5h3.8"/><path d="M9 11.5h6M9 14.5h6M9 17.5h4" stroke-width="1.6"/>')),
 "link": ("#14867f","#0c625c", _svg('<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>')),
 "map": ("#c0623a","#8f4020", _svg('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>')),
 "bolt": ("#f0a21a","#c97a06", _svg('<path d="M13 2.5L5 13.5h6l-1 8 8-11h-6z"/>')),
 "plane": ("#2f6fd0","#1d4c98", _svg('<path d="M21 3L10.5 13.5M21 3l-6.5 18-4-7.5L3 9.5z"/>')),
 "alert": ("#d6453d","#a52a24", _svg('<path d="M12 3.5l9.5 16.5h-19z"/><path d="M12 10v4.2M12 17.2h.01" stroke-width="2.2"/>')),
}
GSLUG = {"unauthorised-bank-transaction-zero-liability-rbi-guide":"alert","central-pension-ppo-status-bhavishya-cpao-guide":"doc","aadhaar-mobile-email-verify-linked-number-guide":"id","aadhaar-authentication-history-check-guide":"id","stand-up-india-loan-apply-guide":"@pmegp-subsidy-calculator","epf-withdrawal-claim-online-guide":"@ppf-calculator","lpg-aadhaar-ekyc-guide":"#ghar","ews-certificate-income-asset-guide":"doc","name-change-gazette-notification-guide":"doc","epf-balance-passbook-check-guide":"@ppf-calculator","udid-card-disability-certificate-online-guide":"id","apprenticeship-registration-naps-nats-guide":"#rozgar","apaar-id-student-guide":"id","free-credit-report-cibil-dispute-guide":"@ppf-calculator","unclaimed-bank-deposit-udgam-guide":"@ppf-calculator","post-office-savings-account-guide":"@ppf-calculator","driving-licence-renewal-duplicate-guide":"id","fake-loan-app-check-guide":"@ppf-calculator","instant-e-pan-aadhaar-guide":"id","pan-correction-update-guide":"doc","dbt-payment-not-received-pfms-status-guide":"@ppf-calculator","education-loan-vidya-lakshmi-pm-vidyalaxmi-guide":"#shiksha","pmay-beneficiary-list-name-check-guide":"#ghar","aadhaar-bank-dbt-seeding":"@ppf-calculator","jan-dhan-account-opening-guide":"@ppf-calculator","bank-kyc-update-guide":"@ppf-calculator","pm-kisan-ekyc-guide":"#kisan","aadhaar-update-guide":"id","learner-driving-licence-online-guide":"id","voter-id-correction-e-epic-guide":"id","income-certificate-guide":"doc","caste-domicile-certificate-guide":"doc","birth-certificate-online-guide":"doc","digilocker-account-documents-guide":"doc","ration-card-ekyc-name-add":"doc","jeevan-pramaan-life-certificate-guide":"#bima","fake-scheme-website-check":"#bima","upi-online-fraud-report-1930":"alert","ayushman-card-download-guide":"#swasthya","pan-aadhaar-link-status-guide":"link","udyam-registration-guide":"@pmegp-subsidy-calculator","e-shram-card-registration-guide":"#rozgar","land-record-khatauni-check-guide":"map","new-electricity-connection-guide":"bolt","passport-apply-online-guide":"plane","nsp-otr-scholarship-status-guide":"#shiksha","rbi-ombudsman-bank-complaint-guide":"@ppf-calculator","marriage-certificate-registration-guide":"doc","death-certificate-registration-guide":"doc","uan-activation-umang-face-authentication-guide":"id"}
def gicon(g):
    k = GSLUG.get(g["slug"])
    if k is None: return f'<span class="ic">{g["icon"]}</span>'
    c = CATICON[k[1:]] if k[0]=="#" else (TICON[k[1:]] if k[0]=="@" else GICON[k])
    return f'<span class="tic" style="background:linear-gradient(145deg,{c[0]},{c[1]})">{c[2]}</span>'

AUTHOR = {"hi": "प्रभाष", "en": "Prabhash"}  # 27 Dec 2026: owner approved showing his name as author/editor (only the name)
def _byline(lang, base):
    return f' · ✍️ {"संपादन" if lang=="hi" else "Edited by"}: <a href="{base}author.html">{AUTHOR[lang]}</a>'
def _person(lang):
    return {"@type": "Person", "name": "Prabhash", "url": SITE_URL + ("/en" if lang=="en" else "") + "/author.html"}
def _askq(lang):
    sub = "सवाल" if lang=="hi" else "Question"
    if FORM_URL:
        m = ("❓ आपका सवाल यहाँ नहीं है? <a href=\"%s\" target=\"_blank\" rel=\"noopener\">सवाल भेजें</a>। आम सवाल हम FAQ में जोड़ते रहते हैं।" if lang=="hi"
             else "❓ Your question is not here? <a href=\"%s\" target=\"_blank\" rel=\"noopener\">Send your question</a>. We add common questions to the FAQ.") % FORM_URL
        return f'<p class="note">{m}</p>'
    msg = ("❓ आपका सवाल यहाँ नहीं है? <a href=\"mailto:%s?subject=%s\">हमें लिखें</a> या Gmail में <a href=\"%s\" target=\"_blank\" rel=\"noopener\">यहाँ खोलें</a>। आम सवाल हम FAQ में जोड़ते रहते हैं।" if lang=="hi"
           else "❓ Your question is not here? <a href=\"mailto:%s?subject=%s\">Write to us</a> or <a href=\"%s\" target=\"_blank\" rel=\"noopener\">open in Gmail</a>. We add common questions to the FAQ.") % (CONTACT_EMAIL, sub, _gm(sub))
    return f'<p class="note">{msg}</p>'

def _jump(lang):
    return [("elig","✅ पात्रता" if lang=="hi" else "✅ Eligibility"),("docs","📄 दस्तावेज़" if lang=="hi" else "📄 Documents"),("apply","📝 आवेदन" if lang=="hi" else "📝 How to apply"),("faq","❓ FAQ")]

def _echeck(items, lang):
    if not items: return ""
    hi = lang=="hi"
    rows = "".join(f'<label><input type="checkbox"> <span>{e(x)}</span></label>' for x in items)
    ttl = "🧮 अपनी पात्रता जल्दी जाँचें" if hi else "🧮 Quick eligibility check"
    sub = "जो शर्तें आप पर लागू हों उन पर टिक करें। यह सिर्फ़ एक अंदाज़ा है, अंतिम फ़ैसला विभाग करता है।" if hi else "Tick the conditions that apply to you. This is only a rough guide; the department makes the final decision."
    return (f'<details class="echk"><summary>{ttl}</summary><p class="note">{sub}</p>{rows}'
            f'<p class="eres" aria-live="polite"></p></details>'
            + '<script>(function(){var d=document.currentScript.previousElementSibling,b=d.querySelectorAll("input"),r=d.querySelector(".eres"),H=@H@;'
              'function u(){var n=0;b.forEach(function(x){if(x.checked)n++});var m=b.length;'
              'r.textContent=n==0?"":(n==m?(H?"✅ आप सभी शर्तों पर खरे दिखते हैं। नीचे दिए दस्तावेज़ और आवेदन का तरीका देखें।":"✅ You appear to meet all the conditions. See the documents and how to apply below."):'
              '(H?n+"/"+m+" शर्तें पूरी। बाकी शर्तें विभाग या आधिकारिक पोर्टल से पक्की करें।":n+"/"+m+" conditions met. Confirm the rest with the department or official portal."))}'
              'b.forEach(function(x){x.addEventListener("change",u)})})()</script>').replace('@H@', '1' if hi else '0')

NOADS = {"404.html","saved.html","checklist.html","contact.html"}  # no AdSense loader on thin utility pages (policy: no ads on screens without publisher content)
def _og(u):
    m = re.match(re.escape(SITE_URL) + r"/img/([^/?]+\.jpg)$", u or "")
    return f"{SITE_URL}/img/og/{m.group(1)}" if m and os.path.exists("img/og/" + m.group(1)) else None

def _place_tshare(body, top):
    # 26 Dec 2026 (owner request): share/save row no longer sits right under the h1; it goes after the hero image and the
    # first text block (first content paragraph, or the yojana facts box), so the first phone screen shows heading, photo, text.
    i = body.find("</h1>") + 5
    win = body[i:i+9000]
    import re as _re
    hero_end = 0
    m = _re.search(r'<div class="nposter">.*?</div>|<img class="nhero"[^>]*>', win, _re.S)
    if m:
        hero_end = m.end()
        c = _re.match(r'\s*<p class="pcr">.*?</p>', win[hero_end:], _re.S)
        if c: hero_end += c.end()
    cand = None
    for m2 in _re.finditer(r'<p(?: class="lead")?>.*?</p>|<div class="facts">.*?</div></div>', win, _re.S):
        if "savebtn" in m2.group(0): continue
        cand = m2.end(); break
    pos = max(hero_end, cand or 0)
    if not cand and not hero_end: pos = 0
    if cand is None and hero_end: pos = hero_end
    return body[:i+pos] + top + body[i+pos:]

def page(lang, path, title, desc, body, base="", ld=None, noindex=False, alt=True, img=None, imgw=1200, imgh=630):
    if len(title) > 70 and " | " in title:
        title = title.rsplit(" | ", 1)[0]
    if len(title) > 70:
        title = title[:68].rsplit(" ", 1)[0].rstrip(",:–-") + "…"
    if len(desc) > 165:
        desc = desc[:160].rsplit(" ", 1)[0].rstrip(",;:–- ") + "…"
    if len(desc) < 60 and not noindex:
        desc = desc.rstrip("।. ") + (" | आशा योजना – सरकारी योजनाओं की सरल और भरोसेमंद जानकारी" if lang=="hi" else " | Asha Yojana – simple, reliable information on government schemes")
    t = T[lang]; pfx = "" if lang=="hi" else "en/"
    if not noindex and (pfx+path) not in SMOD: pdate("page/"+pfx+path, [title, desc, body])  # hub/static pages: date moves only when content changes
    H = lang=="hi"
    mains = [("index.html",'<img class="mi" src="/img/nav-home.svg" width="22" height="22" alt="">',t["home"]),("find.html",'<img class="mi" src="/img/nav-find.svg" width="22" height="22" alt="">',t["findl"]),("guides/index.html",'<img class="mi" src="/img/nav-guides.svg" width="22" height="22" alt="">',"गाइड" if H else "Guides"),("calculators.html",'<img class="mi" src="/img/nav-calc.svg" width="22" height="22" alt="">',"कैलकुलेटर" if H else "Calculators"),("status.html",'<img class="mi" src="/img/nav-status.svg" width="22" height="22" alt="">',"स्टेटस" if H else "Status"),("deadlines.html",'<img class="mi" src="/img/nav-dates.svg" width="22" height="22" alt="">',"अंतिम तारीख़ें" if H else "Deadlines"),("updates.html",'<img class="mi" src="/img/nav-khabar.svg" width="22" height="22" alt="">',"सरकारी अपडेट" if H else "Govt updates"),("weekly.html",'<img class="mi" src="/img/nav-weekly.svg" width="22" height="22" alt="">',"इस हफ़्ते" if H else "This week"),("khabar/index.html",'<img class="mi" src="/img/nav-khabar.svg" width="22" height="22" alt="">',"ताज़ा खबर" if H else "Updates")]
    btm = [("index.html",'<img src="/img/nav-home.svg" width="32" height="32" alt="">',"होम" if H else "Home"),("find.html",'<img src="/img/nav-find.svg" width="32" height="32" alt="">',"खोजक" if H else "Find"),("deadlines.html",'<img src="/img/nav-dates.svg" width="32" height="32" alt="">',"तारीख़ें" if H else "Dates"),("guides/index.html",'<img src="/img/nav-guides.svg" width="32" height="32" alt="">',"गाइड" if H else "Guides"),("calculators.html",'<img src="/img/nav-calc.svg" width="32" height="32" alt="">',"कैलकुलेटर" if H else "Calculators"),("saved.html",'<img src="/img/nav-saved.svg" width="32" height="32" alt="">',"सेव" if H else "Saved")]
    mnav = "".join(f'<a href="{base}{u}"><span>{i}</span> {e(l)}</a>' for u,i,l in mains)
    nav = "".join(f'<a href="{base}category/{k}.html">{v[1]} {e(cname(k,lang))}</a>' for k,v in CATS.items())
    nav = f'<button type="button" class="navall" aria-label="{"सभी श्रेणियाँ" if H else "All categories"}" onclick="var n=this.parentNode;n.classList.toggle(&quot;open&quot;);this.textContent=n.classList.contains(&quot;open&quot;)?&quot;{"बंद करें ▴" if H else "Close ▴"}&quot;:&quot;{"सभी ▾" if H else "All ▾"}&quot;">{"सभी ▾" if H else "All ▾"}</button>' + f'<a class="navst" href="{base}index.html#states">📍 {"राज्य चुनें" if H else "Choose state"} ▾</a>' + nav
    for _d in (ld if isinstance(ld, list) else [ld] if ld else []):
        if isinstance(_d, dict) and isinstance(_d.get("image"), list) and _d["image"]:
            _o = _og(_d["image"][0])
            if _o and _o not in _d["image"]: _d["image"] = [_o] + _d["image"]
    if not ld and not noindex and path not in ("index.html", "404.html"):
        # generic schema for hubs, categories, calculators and static pages (31 Dec 2026): WebPage/CollectionPage/WebApplication + breadcrumb
        _u = f"{SITE_URL}/{pfx}{path}"
        _ty = "WebApplication" if (path.endswith("-calculator.html") or path == "find.html") else "CollectionPage" if path.startswith(("state/", "category/")) or path in ("guides/index.html", "khabar/index.html", "calculators.html", "deadlines.html", "updates.html", "weekly.html") else "WebPage"
        _pd = PD.get("page/" + pfx + path, {})
        _main = {"@context": "https://schema.org", "@type": _ty, "name": title, "description": desc, "url": _u, "inLanguage": lang,
                 "isPartOf": {"@type": "WebSite", "name": SITE_NAME_EN if lang == "en" else SITE_NAME, "url": SITE_URL + "/" + pfx}, "publisher": PUBLISHER}
        if _ty == "WebApplication": _main.update({"applicationCategory": "FinanceApplication" if "calculator" in path else "UtilitiesApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}})
        if _pd.get("pub"): _main["datePublished"] = _pd["pub"]
        if _pd.get("mod"): _main["dateModified"] = _pd["mod"]
        ld = [_main, {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": t["home"], "item": SITE_URL + "/" + pfx}, {"@type": "ListItem", "position": 2, "name": title.rsplit(" | ", 1)[0], "item": _u}]}]
    ldj = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    url = f"{SITE_URL}/{pfx}{path}"
    sw = f"{base}en/{path}" if lang=="hi" else f"{base}../{path}"
    hre = ""
    if alt and not PH:
        hre = f'<link rel="alternate" hreflang="hi" href="{SITE_URL}/{path}"><link rel="alternate" hreflang="en" href="{SITE_URL}/en/{path}"><link rel="alternate" hreflang="x-default" href="{SITE_URL}/{path}">'
    ol = "en" if lang=="hi" else "hi"
    swlink = f'<a class="lang" href="{sw}" hreflang="{ol}" lang="{ol}" title="{e(t["otherlbl"])}">🌐 {t["other"]}</a>' if alt else ""
    canon = "" if (PH or noindex) else f'<link rel="canonical" href="{url}">'
    robots = '<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">'
    imgurl = img or f"{SITE_URL}/og-image.png"
    # 26 Dec 2026: 16:9 copy (img/og/, tools/og_images.py) is the share image when it exists; JSON-LD lists it first
    _ogu = _og(imgurl)
    if _ogu: imgurl, imgw, imgh = _ogu, 1200, 675
    css = (f"{base}style.css" if lang=="hi" else f"{base}../style.css") + "?v=" + CSSV
    sn = e(t["site"])
    statelinks = "".join(f'<a href="{base}state/{k}.html">{e(sname(k,lang))}</a>' for k in STATES)
    catlinks = "".join(f'<a href="{base}category/{k}.html">{e(cname(k,lang))}</a>' for k in CATS)
    share = ""
    if not noindex:
        from urllib.parse import quote
        H_ = lang=="hi"
        msg = quote(f"{title}\n{url}")
        u_ = quote(url); tt_ = quote(title)
        bub = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 20.5l1.7-5.4A8.4 8.4 0 1 1 21 11.5z"/></svg>'
        share = (f'<section class="share" aria-label="share"><b>📤 {"इसे शेयर करें" if H_ else "Share this page"}</b><div class="sbtns">'
          f'<a class="sb wa" href="https://wa.me/?text={msg}" target="_blank" rel="noopener nofollow"><img src="/img/logo-whatsapp.png" width="22" height="22" alt=""> WhatsApp</a>'
          f'<a class="sb tg" href="https://t.me/share/url?url={u_}&text={tt_}" target="_blank" rel="noopener nofollow"><img src="/img/logo-telegram.png" width="22" height="22" alt=""> Telegram</a>'
          f'<a class="sb fb" href="https://www.facebook.com/sharer/sharer.php?u={u_}" target="_blank" rel="noopener nofollow"><img src="/img/logo-facebook.png" width="22" height="22" alt=""> Facebook</a>'
          f'<a class="sb xx" href="https://twitter.com/intent/tweet?url={u_}&text={tt_}" target="_blank" rel="noopener nofollow"><img src="/img/logo-x-white.png" width="20" height="20" alt=""> X</a>'
          f'<button class="sb cp2" type="button" data-u="{e(url)}" data-t="{e(title)}">🔗 {"लिंक कॉपी" if H_ else "Copy link"}</button></div>'
          '<script>document.querySelectorAll(".cp2").forEach(function(b){b.addEventListener("click",function(){var u=b.dataset.u;if(navigator.share){navigator.share({title:b.dataset.t,url:u}).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(u).then(function(){var o=b.innerHTML;b.textContent="✅ OK";setTimeout(function(){b.innerHTML=o},1500)})}})})</script></section>')
    if share and path != "index.html" and "</h1>" in body:
        ic = lambda f,n,w=22: f'<img src="/img/{f}" width="{w}" height="{w}" alt="{n}">'
        top = (f'<div class="tshare"><button class="tlab cp2" type="button" data-u="{e(url)}" data-t="{e(title)}" aria-label="Share">📤 {"शेयर करें:" if H_ else "Share:"}</button>'
          f'<a class="ti wa" href="https://wa.me/?text={msg}" target="_blank" rel="noopener nofollow" aria-label="WhatsApp" title="WhatsApp">{ic("logo-whatsapp.png","WhatsApp")}</a>'
          f'<a class="ti tg" href="https://t.me/share/url?url={u_}&text={tt_}" target="_blank" rel="noopener nofollow" aria-label="Telegram" title="Telegram">{ic("logo-telegram.png","Telegram")}</a>'
          f'<a class="ti fb" href="https://www.facebook.com/sharer/sharer.php?u={u_}" target="_blank" rel="noopener nofollow" aria-label="Facebook" title="Facebook">{ic("logo-facebook.png","Facebook")}</a>'
          f'<a class="ti xx" href="https://twitter.com/intent/tweet?url={u_}&text={tt_}" target="_blank" rel="noopener nofollow" aria-label="X" title="X">{ic("logo-x-white.png","X",18)}</a>'
          f'<button class="ti cp2" type="button" data-u="{e(url)}" data-t="{e(title)}" aria-label="Copy link" title="Copy link">🔗</button></div>')
        body = _place_tshare(body, top)
        share = share.replace("</script></section>", "</script></section>")
    h = f"""<!doctype html><html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
{canon}{hre}{robots}<link rel="alternate" type="application/rss+xml" title="{sn}" href="{SITE_URL}/{pfx}feed.xml">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="article"><meta property="og:locale" content="{t['loc']}"><meta property="og:site_name" content="{sn}"><meta property="og:image" content="{imgurl}"><meta property="og:image:width" content="{imgw}"><meta property="og:image:height" content="{imgh}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{imgurl}">
<meta name="theme-color" content="#0f5a4a">
<meta name="msvalidate.01" content="E396DD12CB7E02BFB4486E78FD592C97" />
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;600;700;800&family=Noto+Sans:wght@400;600;700;800&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;600;700;800&family=Noto+Sans:wght@400;600;700;800&display=swap"></noscript><link rel="icon" href="/img/favicon-48.png" type="image/png" sizes="48x48"><link rel="icon" href="/img/icon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<style>{CSS}</style>{ldj}{GA_SNIPPET}{CLARITY}{ONESIGNAL}{"" if path in NOADS else adscript()}</head><body>
<header class="hd"><div class="w hdr"><a class="logo" href="{base}index.html"><span class="lg"><img src="/img/logo-icon.png" width="42" height="42" alt=""></span><span class="lt">{sn}<small>{"सरकारी योजनाएँ, आसान भाषा में" if lang=="hi" else "Government schemes, made simple"}</small></span></a>
<nav class="mnav">{mnav}</nav>{swlink}</div>
<nav class="w nav">{nav}</nav></header>
<main class="w">{body}{share}</main>
<footer class="ft"><div class="w"><div class="fcta"><div><b>{"रोज़ नई योजनाओं की खबर चाहिए?" if lang=="hi" else "Want daily scheme updates?"}</b><span>{"हमारे WhatsApp चैनल या Facebook पेज से जुड़ें, मुफ़्त" if lang=="hi" else "Join our WhatsApp channel or Facebook page, free"}</span></div><div class="wbtns"><a class="btn wabtn" href="{WA_URL}" target="_blank" rel="noopener"><img src="/img/logo-whatsapp-white.png" width="22" height="22" alt="" > WhatsApp</a>{fbbtn(lang, True)}</div></div>
<div class="fgrid"><div><b class="fb"><img src="/img/logo-icon.png" width="30" height="30" alt="" style="vertical-align:-8px;margin-right:8px">{sn}</b><p>{t['tagline']}</p><p class="fd"><i>{t['ded']}</i></p><p class="fsoc"><a href="{base}khabar/index.html">📰 {"खबर" if lang=="hi" else "Updates"}</a><a href="{FB_URL}" target="_blank" rel="noopener">👍 Facebook</a><a href="{SITE_URL}/{pfx}feed.xml">📡 RSS</a><a href="#" id="pushbtn">🔔 {"नई खबर की सूचना" if lang=="hi" else "Get alerts"}</a></p></div>
<div><b>{t['info']}</b><a href="{base}about.html">{t['aboutl']}</a><a href="{base}author.html">{"लेखक / संपादक" if lang=="hi" else "Author / editor"}</a><a href="{base}contact.html">{t['contactl']}</a><a href="{base}privacy-policy.html">{t['privl']}</a><a href="{base}disclaimer.html">{t['disl']}</a><a href="{base}terms.html">{t['termsl']}</a></div>
<div><b>{"उपयोगी टूल" if lang=="hi" else "Tools"}</b><a href="{base}find.html">🔎 {t["findl"]}</a><a href="{base}calculators.html">🧮 {"कैलकुलेटर" if lang=="hi" else "Calculators"}</a><a href="{base}guides/index.html">📘 {"गाइड" if lang=="hi" else "Guides"}</a><a href="{base}status.html">📋 {"स्टेटस जाँचें" if lang=="hi" else "Check status"}</a><a href="{base}checklist.html">📝 {"दस्तावेज़ चेकलिस्ट" if lang=="hi" else "Document checklist"}</a><a href="{base}kist.html">💰 {"किस्त ट्रैकर" if lang=="hi" else "Instalment tracker"}</a><a href="{base}portals.html">🌐 {"आधिकारिक पोर्टल" if lang=="hi" else "Official portals"}</a><a href="{base}glossary.html">🔤 {"Full Form / मतलब" if lang=="hi" else "Full forms"}</a><a href="{base}how-we-verify.html">🔍 {"हम कैसे जाँचते हैं" if lang=="hi" else "How we verify"}</a></div>
<div><b>{t['catl']}</b>{catlinks}</div></div>
<div class="fstates"><b>{t['statel']}</b><div>{statelinks}</div></div>
<p class="fnote">ℹ️ {"यह एक स्वतंत्र जानकारी वेबसाइट है, सरकारी वेबसाइट नहीं। आवेदन हमेशा आधिकारिक पोर्टल पर ही करें।" if lang=="hi" else "This is an independent information website, not a government site. Always apply on the official portal."}</p>
<p class="cp">© {datetime.date.today().year} {sn} · {t['copy']}</p></div></footer>
<nav class="btm" aria-label="{'मुख्य मेन्यू' if H else 'Main menu'}">{"".join(f'<a href="{base}{u}"><span>{i}</span>{e(l)}</a>' for u,i,l in btm)}</nav>
{HDRJS}
</body></html>"""
    full = os.path.join(OUT, pfx+path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    h = _perf_tune(h, path)
    open(full, "w", encoding="utf-8").write(h)

def _perf_tune(h, path):
    # first listing-card image is usually the LCP: do not lazy-load it
    h = re.sub(r'(<img class="nimg"[^>]*?) loading="lazy"', r'\1 fetchpriority="high"', h, count=1)
    # article hero: prioritise it and offer a 600px version for phones
    def _hero(m):
        tag = m.group(0)
        src = re.search(r'src="(/img/([^"/]+\.jpg))"', tag)
        if not src or "srcset" in tag: return tag
        tn = "/img/t/" + src.group(2)
        extra = ' fetchpriority="high"'
        if os.path.exists(OUT + tn):
            extra += f' srcset="{tn} 600w, {src.group(1)} 1200w" sizes="(max-width:760px) 100vw, 760px"'
        return tag.replace("<img class=\"nhero\"", "<img class=\"nhero\"" + extra, 1)
    h = re.sub(r'<img class="nhero"[^>]*>', _hero, h, count=1)
    # listing pages: cards sit directly under the h1, so use h2 to keep heading order
    if path in ("khabar/index.html", "guides/index.html"):
        h = h.replace("<h3>", "<h2>").replace("</h3>", "</h2>")
    # on-page images: use the WebP copy when it exists (meta og:image and JSON-LD keep the JPG)
    def _wp(m):
        u = m.group(1)
        return m.group(0).replace(u, u[:-4]+".webp") if os.path.exists(OUT+u[:-4]+".webp") else m.group(0)
    def _wimg(m):
        return re.sub(r'(/img/[^"\s,]+\.jpg)', _wp, m.group(0))
    h = re.sub(r'<img\b[^>]*>', _wimg, h)
    h = re.sub(r'<source\b[^>]*>', _wimg, h)
    return h

def card(y, base, lang):
    v = view(y, lang); t = T[lang]
    return f'<a class="card" href="{base}yojana/{y["slug"]}.html">{caticon(y)}<span class="tg">{e(v["tag"])}</span><h3>{e(v["name"])}</h3><p>{e(v["short"])}</p><span class="more">{t["more"]}</span></a>'

URLS = []
def build(lang):
    t = T[lang]; pfx = "" if lang=="hi" else "en/"; SN = t["site"]
    def reg(p, mod=None):
        URLS.append(pfx+p)
        if mod: SMOD[pfx+p] = mod
    ul = lambda a: "<ul>"+"".join(f"<li>{e(i)}</li>" for i in a)+"</ul>"
    ol = lambda a: "<ol class='steps'>"+"".join(f"<li>{e(i)}</li>" for i in a)+"</ol>"
    def ncard(n, base):
        d = n[lang]
        return f'<a class="card ncard" href="{base}khabar/{n["slug"]}.html"><img class="nimg" src="{_timg("news-"+n["slug"]+"-"+lang+".jpg")}" alt="" width="600" height="315" loading="lazy"><span class="tg">{n["icon"]} {_fd(n["date"], lang)}</span><h3>{e(d["title"])}</h3><p>{e(d["summary"])}</p><span class="more">{t["more"]}</span></a>'
    def gcard(g, base):
        d = g[lang]
        gimg = f'<img class="nimg" src="{_timg("guide-"+g["slug"]+"-"+lang+".jpg")}" alt="" width="600" height="315" loading="lazy">' if _hasimg(g['slug']) else ""
        return f'<a class="card" href="{base}guides/{g["slug"]}.html">{gimg}{gicon(g)}<h3>{e(d["title"])}</h3><p>{e(d["desc"])}</p><span class="more">{t["more"]}</span></a>'
    # ---------- Yojana pages ----------
    for y0 in Y:
        y = view(y0, lang)
        def _fv(k, v):
            h = e(v)
            if k in ("हेल्पलाइन", "Helpline") and "पुष्टि नहीं" not in v and "not verified" not in v:
                h = re.sub(r"\d[\d\-]{3,}\d", lambda m: f'<a href="tel:{m.group(0).replace("-", "")}">{m.group(0)}</a>', h, count=1)
            return h
        facts = "".join(f"<div><span>{e(k)}</span><b>{_fv(k, v)}</b></div>" for k,v in y["facts"])
        faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in y["faq"])
        ex = data9.EXTRA.get(y0["slug"]); xsec = ""; xtool = ""
        if ex and ex.get(lang):
            xs = ex[lang]
            xsec = f'<h2>{t["statush"]}</h2>{ol(xs["status"])}<h2>{t["issuesh"]}</h2>{ul(xs["issues"])}'
            y = dict(y); y["faq"] = list(y["faq"]) + [(t["statush"], " ".join(f"{i+1}. {x}" for i,x in enumerate(xs["status"])))]
            faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in y["faq"])
        xbk = ""
        gl = [g for g in guides.GUIDES if y0["slug"] in g["rel"]]
        xgd = f'<p class="note" style="margin-top:12px">📘 {"उपयोगी गाइड" if lang=="hi" else "Helpful guides"}: ' + " · ".join(f'<a href="../guides/{g["slug"]}.html">{e(g[lang]["title"])}</a>' for g in gl) + (" · " if gl else "") + f'<a href="../guides/index.html">{"सभी गाइड" if lang=="hi" else "All guides"}</a> · <a href="../status.html">{"सभी योजनाओं का स्टेटस" if lang=="hi" else "Status check hub"}</a> · <a href="../checklist.html">{"📝 चेकलिस्ट प्रिंट करें" if lang=="hi" else "📝 Print checklist"}</a></p><p class="note">🔍 <a href="../how-we-verify.html">{"हम जानकारी कैसे जाँचते हैं" if lang=="hi" else "How we verify"}</a> · <a href="mailto:{CONTACT_EMAIL}?subject={y0["slug"]}">{"✉️ गलती बताएँ" if lang=="hi" else "✉️ Report a mistake"}</a></p>'
        if any(b in y["url"] for b in BKHOSTS):
            xbk = f'<p class="note" style="margin-top:12px">{t["bk"]} <a href="https://www.myscheme.gov.in/" target="_blank" rel="noopener nofollow">myScheme.gov.in ↗</a></p>'
        for cc in calcs2.CALCS:
            if cc["scheme"] == y0["slug"]:
                xtool += f'<p style="margin-top:12px"><a class="btn" href="../{cc["slug"]}.html">{cc["icon"]} {e(cc[lang]["h1"])}</a></p>'
        if ex and ex.get("tool"): xtool += f'<p style="margin-top:12px"><a class="btn" href="../ssy-calculator.html">{t["calcgo"]}</a></p>'
        _o = [x for x in Y if x["slug"]!=y0["slug"]]
        _same_state = [x for x in _o if y0.get("state") and x.get("state")==y0.get("state")]
        _same_cat = [x for x in _o if x["cat"]==y0["cat"] and x not in _same_state]
        _rest = [x for x in _o if x not in _same_state and x not in _same_cat]
        rel = (_same_state[:3] + _same_cat[:6] + _rest)[:6]
        hl = f'<p class="hl">📞 {e(y["helpline"])}</p>' if y["helpline"] else ""
        st = y0.get("state")
        where = f'📍 {e(sname(st,lang))}' if st else f'🏛️ {t["central"]}'
        crumb = f'<a href="../index.html">{t["home"]}</a> › ' + (f'<a href="../state/{st}.html">{e(sname(st,lang))}</a> › ' if st else '') + f'<a href="../category/{y0["cat"]}.html">{e(cname(y0["cat"],lang))}</a> › {e(y["tag"])}'
        relcards = "".join(card(x,"../",lang) for x in rel)
        body = f"""<nav class="bc">{crumb}</nav>
<article><h1>{e(y["name"])}</h1>
{_phero(y0["slug"], "", lang, y["name"])}<p class="meta">{y0["icon"]} {where} · {e(y["ministry"])} · {t["lastchk"]}: {data_daily.VERIFIED.get(y0["slug"],{}).get(lang, UPD[lang])}{_byline(lang, "../")}</p>
{_latest(y0["slug"], lang)}<div class="facts">{facts}</div>{_savebtn(y0["slug"], lang)}<script>document.querySelectorAll(".facts div").forEach(function(d){{d.style.cursor="pointer";d.addEventListener("click",function(){{var h=document.querySelector("article h2");if(h)h.scrollIntoView({{behavior:"smooth",block:"start"}})}})}})</script>
{_note(y["note"], lang, data_daily.SRCLINKS.get(y0["slug"]))}
<nav class="jump">{"".join(f'<a href="#{i}">{l}</a>' for i,l in _jump(lang))}</nav>
{adslot(t)}
<h2>{t["what"]}</h2><p>{e(y["about"])}</p>
<h2>{t["ben"]}</h2>{ul(y["benefits"])}
<h2 id="elig">{t["elig"]}</h2>{ul(y["elig"])}
{_echeck(y["elig"], lang)}
<h2>{t["notelig"]}</h2>{ul(y["notelig"])}
<h2 id="docs">{t["docs"]}</h2>{ul(y["docs"])}
<h2 id="apply">{t["steps"]}</h2>{ol(y["steps"])}
{xsec}<a class="btn" href="{y["url"]}" target="_blank" rel="noopener nofollow">{e(y["linklabel"])} ↗</a>{hl}{xtool}{xbk}{xgd}
{adslot(t)}
<h2 id="faq">{t["faq"]}</h2>{faq}
{_askq(lang)}
<div class="warn">{t["warn"]}</div>
</article>
{wabox(lang)}
<h2>{t["also"]}</h2><div class="grid">{relcards}</div>{SAVEJS}"""
        _ypub = pdate("yojana/"+y0["slug"])["pub"]; _ymod = max(_ypub, data_daily.VERIFIED.get(y0["slug"],{}).get("iso",_ypub))
        ld = [{"@context":"https://schema.org","@type":"Article","headline":y["name"],"description":y["short"],"inLanguage":t["lang"],"datePublished":_ypub,"dateModified":_ymod,"image":[f'{SITE_URL}/img/{y0["slug"]}-{lang}.jpg'],"mainEntityOfPage":f'{SITE_URL}/{pfx}yojana/{y0["slug"]}.html',"author":_person(lang),"publisher":{"@type":"Organization","name":SN}},
              {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":t["home"],"item":SITE_URL+"/"+pfx},{"@type":"ListItem","position":2,"name":cname(y0["cat"],lang),"item":f'{SITE_URL}/{pfx}category/{y0["cat"]}.html'},{"@type":"ListItem","position":3,"name":y["name"]}]},
              {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in y["faq"]]}]
        p = f"yojana/{y0['slug']}.html"; reg(p, _ymod)
        page(lang, p, f'{SEO_TITLES.get(y0["slug"], {}).get(lang) or (y["name"] + t["ttl"])} | {SN}', y["short"], body, "../", ld, img=f'{SITE_URL}/img/{y0["slug"]}-{lang}.jpg')

    # ---------- Category pages ----------
    for k,(nm0,ic,ds0) in CATS.items():
        items = [y for y in Y if y["cat"]==k]
        nm, ds = cname(k,lang), cdesc(k,lang)
        cards = "".join(card(y,"../",lang) for y in items)
        body = f'<nav class="bc"><a href="../index.html">{t["home"]}</a> › {e(nm)}</nav><div class="cathero" style="background:linear-gradient(145deg,{CATICON[k][0]},{CATICON[k][1]})"><h1>{ic} {e(nm)}</h1><p class="lead">{e(ds)}</p></div>{adslot(t)}<div class="grid">{cards}</div>'
        p = f"category/{k}.html"; reg(p)
        page(lang, p, f"{nm}{t['cattl']} | {SN}", ds, body, "../")

    # ---------- State pages ----------
    _SPFX = {"westbengal": ("west-bengal", "westbengal"), "tamilnadu": ("tamil-nadu", "tamilnadu"), "ap": ("ap", "andhra"), "jk": ("jk", "jammu")}
    def _statextra(k, items, lang):
        """27 Dec 2026 (AdSense low-value fix): state hub gets an at-a-glance table built only from facts already on
        each scheme page (first fact, audience, official site), plus this state's news, upcoming dates and guides."""
        hi = lang == "hi"; ss = {y["slug"] for y in items}
        rows = ""
        for y in items:
            v = view(y, lang); f0 = (v.get("facts") or [("", "")])[0]
            aud = ", ".join(tags.AUD[a][0 if hi else 1].split(" ", 1)[-1] for a in tags.TAGS.get(y["slug"], "").split() if a in tags.AUD)
            dom = re.sub(r"^https?://(www\.)?", "", v["url"]).split("/")[0] if v.get("url") else ""
            rows += (f'<tr><td><a href="../yojana/{y["slug"]}.html">{e(v["name"])}</a></td><td>{e(f0[0])}: {e(f0[1])}</td>'
                     f'<td>{e(aud) or "–"}</td><td>{e(dom) or "–"}</td></tr>')
        th = ("योजना", "मुख्य बात", "किसके लिए", "आधिकारिक साइट") if hi else ("Scheme", "Key fact", "For whom", "Official site")
        top = (f'<h2>{"एक नज़र में" if hi else "At a glance"}</h2><p>' + (f"{sname(k,lang)} की हर योजना की एक मुख्य बात, ये किसके लिए है और आधिकारिक साइट। पूरी पात्रता, दस्तावेज़ और आवेदन का तरीका योजना के पेज पर है।" if hi else f"One key fact for each {sname(k,lang)} scheme, who it is for and its official site. Full eligibility, documents and steps are on each scheme page.")
               + f'</p><div class="stw"><table class="stbl"><tr>' + "".join(f"<th>{x}</th>" for x in th) + f'</tr>{rows}</table></div>')
        pf = _SPFX.get(k, (k,))
        nl = sorted([n for n in news.NEWS if n["slug"] not in prune.NOINDEX and (n.get("related") in ss or any(n["slug"].startswith(x + "-") for x in pf))], key=lambda n: n["date"], reverse=True)[:6]
        nls = {n["slug"] for n in nl}
        dl = sorted([d for d in __import__("deadlines").DEADLINES if d["date"] >= TODAY and (d.get("related") in ss or d.get("news") in nls or any(d.get("news", "").startswith(x + "-") for x in pf))], key=lambda d: d["date"])[:6]
        gl = [g for g in guides.GUIDES if ss & set(g.get("rel", []))][:4]
        bot = ""
        if dl:
            bot += f'<h2>⏰ {"आने वाली अंतिम तारीख़ें" if hi else "Upcoming last dates"}</h2><ul>' + "".join(f'<li><b>{_fd(d["date"], lang)}</b> – <a href="../khabar/{d["news"]}.html">{e(d[lang][0])}</a></li>' for d in dl) + '</ul>'
        if nl:
            bot += f'<h2>📰 {sname(k,lang)}{" की ताज़ा खबरें" if hi else ": latest updates"}</h2><ul>' + "".join(f'<li>{_fd(n["date"], lang)} – <a href="../khabar/{n["slug"]}.html">{e(n[lang]["title"])}</a></li>' for n in nl) + '</ul>'
        if gl:
            bot += f'<h2>📘 {"इन योजनाओं से जुड़े गाइड" if hi else "Guides for these schemes"}</h2><ul>' + "".join(f'<li><a href="../guides/{g["slug"]}.html">{e(g[lang]["title"])}</a></li>' for g in gl) + '</ul>'
        return top, bot
    for k in STATES:
        items = [y for y in Y if y.get("state")==k]
        nm = sname(k,lang)
        h1 = f"{nm} की सरकारी योजनाएँ" if lang=="hi" else f"Government schemes of {nm}"
        cards = "".join(card(y,"../",lang) for y in items)
        _cats = {}
        for y in items: _cats[y["cat"]] = _cats.get(y["cat"],0)+1
        _cl = ", ".join(f"{cname(c,lang)} ({n})" for c,n in sorted(_cats.items(), key=lambda x:-x[1]))
        _nm = [view(y,lang)["name"] for y in items[:6]]
        if lang=="hi":
            intro = f"<p>इस पेज पर {nm} की {len(items)} योजनाएँ सूचीबद्ध हैं। श्रेणियाँ: {e(_cl)}। शुरुआत के लिए: {e('; '.join(_nm))}।</p><p>हर योजना के पेज पर पात्रता, ज़रूरी दस्तावेज़, आवेदन का तरीका और सवाल-जवाब हैं, और जहाँ मिला वहाँ आधिकारिक पोर्टल का लिंक। जो जानकारी हम आधिकारिक स्रोत से पढ़ नहीं सके, उसे पेज पर साफ़ लिखा गया है। आवेदन से पहले संबंधित विभाग या पोर्टल पर नियम और तारीख़ ज़रूर जाँच लें।</p>"
        else:
            intro = f"<p>This page lists {len(items)} schemes of {nm}. Categories: {e(_cl)}. To start with: {e('; '.join(_nm))}.</p><p>Each scheme page covers eligibility, documents, how to apply and FAQs, with the official portal link where we found one. Whatever we could not read from an official source is stated plainly on the page. Check rules and dates with the department or portal before applying.</p>"
        _sx = _statextra(k, items, lang)  # 27 Dec 2026: data-driven at-a-glance table, state news, dates, guides
        body = f'<nav class="bc"><a href="../index.html">{t["home"]}</a> › {e(nm)}</nav><h1>📍 {e(h1)}</h1><p class="lead">{t["statenote"]}</p>{intro}{_sx[0]}{adslot(t)}<div class="grid">{cards}</div>{_sx[1]}<p style="margin-top:18px"><a class="btn" href="../index.html#central">{t["seecentral"]}</a></p>'
        p = f"state/{k}.html"
        _thin = len(items) < 3  # 27 Dec 2026: hubs with 1-2 schemes are thin lists -> noindex until the state has 3+ schemes
        if not _thin: reg(p)
        desc = (f"{nm} की पेंशन, बेटियों, किसान, स्वास्थ्य और रोज़गार से जुड़ी सरकारी योजनाओं की सरल जानकारी।" if lang=="hi" else f"Simple information on {nm} government schemes for pension, girls, farmers, health and jobs.")
        _sog = f"img/og/state-{k}-{lang}.jpg"  # 26 Dec 2026: own 16:9 share card per state (tools/og_images.py)
        page(lang, p, f"{h1} | {SN}", desc, body, "../", noindex=_thin, **({"img": f"{SITE_URL}/{_sog}", "imgw": 1200, "imgh": 675} if os.path.exists(_sog) else {}))

    # ---------- Home ----------
    chips = "".join(f'<a class="chip" href="category/{k}.html">{v[1]} {e(cname(k,lang))}</a>' for k,v in CATS.items())
    central = [y for y in Y if not y.get("state")]
    SCODE = {"up":"UP","bihar":"BR","mp":"MP","rajasthan":"RJ","maharashtra":"MH","gujarat":"GJ","delhi":"DL","haryana":"HR","karnataka":"KA","westbengal":"WB","tamilnadu":"TN","ap":"AP","arunachal":"AR","assam":"AS","chhattisgarh":"CG","goa":"GA","himachal":"HP","jharkhand":"JH","kerala":"KL","manipur":"MN","meghalaya":"ML","mizoram":"MZ","nagaland":"NL","odisha":"OD","punjab":"PB","sikkim":"SK","telangana":"TS","tripura":"TR","uttarakhand":"UK","jk":"JK"}
    schips = "".join(f'<a class="card statecard" href="state/{k}.html"><span class="sbd sc{n%5}" aria-hidden="true">{SCODE.get(k,k[:2].upper())}</span><span class="st"><h3>{e(sname(k,lang))}</h3><p>{_cn(sum(1 for y in Y if y.get("state")==k), lang, t)}</p></span><span class="ch" aria-hidden="true">›</span></a>' for n,k in enumerate(STATES))
    ccards = "".join(card(y,"",lang) for y in central)
    toolcards = (f'<a class="card" href="find.html">{ticon("find","🔎")}<h3>{t["findl"]}</h3><p>{t["findp"]}</p><span class="more">{t["more"]}</span></a>'
                 f'<a class="card" href="ssy-calculator.html">{ticon("ssy","👧")}<h3>{"सुकन्या समृद्धि कैलकुलेटर" if lang=="hi" else "Sukanya Samriddhi calculator"}</h3><p>{"जमा रकम पर परिपक्वता राशि का हिसाब" if lang=="hi" else "See the maturity amount on your deposits"}</p><span class="more">{t["more"]}</span></a>'
                 + "".join(f'<a class="card" href="{cc["slug"]}.html">{ticon(cc["slug"],cc["icon"])}<h3>{e(cc[lang]["h1"])}</h3><p>{e(cc[lang]["desc"])}</p><span class="more">{t["more"]}</span></a>' for cc in calcs2.CALCS))
    sj = []
    for y0 in Y:
        v = view(y0, lang); st = y0.get("state")
        sj.append({"t":v["name"],"s":v["short"],"u":f'yojana/{y0["slug"]}.html',"k":v["tag"]+" "+y0["slug"]+" "+(sname(st,"hi")+" "+sname(st,"en") if st else "")})
    sjson = json.dumps(sj, ensure_ascii=False)
    # --- top block: today's big story + next deadlines ---
    import datetime as _d2, deadlines as _dl2
    _nn = sorted(news.NEWS, key=lambda n: n["date"], reverse=True)
    _hn = _nn[0]; _hd = _hn[lang]
    _mo = {"hi":["जनवरी","फ़रवरी","मार्च","अप्रैल","मई","जून","जुलाई","अगस्त","सितंबर","अक्टूबर","नवंबर","दिसंबर"],"en":["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]}[lang]
    _t0 = _d2.date.today(); _hdt = _d2.date.fromisoformat(_hn["date"])
    _tag = f'{_hn["icon"]} ' + ("आज की बड़ी खबर" if lang=="hi" else "Top story") + f' · {_hdt.day} {_mo[_hdt.month-1]} {_hdt.year}'
    _dr = ""
    for _x in [x for x in sorted(_dl2.DEADLINES, key=lambda x: x["date"]) if _d2.date.fromisoformat(x["date"]) >= _t0][:3]:
        _dd = _d2.date.fromisoformat(_x["date"]); _lf = (_dd - _t0).days
        _lb = (f"{_lf} दिन बचे" if lang=="hi" else f"{_lf} days left") if _lf > 0 else ("आज आख़िरी दिन" if lang=="hi" else "Last day today")
        _dr += f'<a href="khabar/{_x["news"]}.html"><b>{_dd.day}<small>{_mo[_dd.month-1]}</small></b><span>{e(_x[lang][0])}</span><em class="dlleft" data-d="{_x["date"]}">{_lb}</em></a>'
    _used = {_hn["slug"]} | {x["news"] for x in [x for x in sorted(_dl2.DEADLINES, key=lambda x: x["date"]) if _d2.date.fromisoformat(x["date"]) >= _t0][:3]}
    _tnfp = ""  # Home: the banner (hi and en) is the priority image
    topnews = (f'<section class="topnews"><a class="tn-hero" href="khabar/{_hn["slug"]}.html"><img src="/img/news-{_hn["slug"]}-{lang}.jpg" alt="" width="1200" height="630"{_tnfp}>'
               f'<div class="tn-t"><span class="tn-tag">{_tag}</span><h2>{e(_hd["title"])}</h2></div></a>'
               + (f'<aside class="tn-dl"><h3>⏰ {"अगली अंतिम तारीख़ें" if lang=="hi" else "Next deadlines"}</h3>{_dr}<a class="tn-all" href="deadlines.html">{"सभी तारीख़ें देखें →" if lang=="hi" else "See all deadlines →"}</a></aside>' if _dr else "")
               + '</section><script>document.querySelectorAll(".tn-dl .dlleft").forEach(function(s){var n=Math.round((Date.parse(s.dataset.d+"T00:00:00Z")-Date.parse(new Date(Date.now()+19800000).toISOString().slice(0,10)+"T00:00:00Z"))/864e5);if(n<0){s.closest("a").style.display="none";return}'
               + 's.textContent=n>0?(n+(document.documentElement.lang=="hi"?" दिन बचे":" days left")):(document.documentElement.lang=="hi"?"आज आख़िरी दिन":"Last day today")})</script>')
    # --- recently re-verified scheme pages (31 Dec 2026, owner OK): internal links to the 12 newest VERIFIED pages ---
    _rv = []
    for _y in Y:
        _vv = data_daily.VERIFIED.get(_y["slug"])
        if _vv and _vv.get("iso"): _rv.append((_vv["iso"], _y["slug"], _vv.get(lang, "")))
    _rv.sort(reverse=True)
    _rvh = ""
    if _rv:
        _rvh = (f'<h2>🔄 {"हाल में दोबारा जाँची गई योजनाएँ" if lang=="hi" else "Recently re-verified schemes"}</h2><p class="lead">{"इन पेजों की जानकारी हाल में सरकारी या भरोसेमंद स्रोतों से दोबारा जाँची गई।" if lang=="hi" else "The facts on these pages were recently re-checked against official or reputable sources."}</p><div class="chips">'
                + "".join(f'<a href="yojana/{s}.html">{e(view(next(x for x in Y if x["slug"]==s), lang)["name"])} <small>· {e(d)}</small></a>' for _i, s, d in _rv[:12]) + '</div>')
    # Home banner: Hindi home uses home-banner-v2 (also its share image); English home uses home-banner-en (owner request 23 Dec 2026).
    _hb, _hbalt = ("home-banner-v2", "आशा योजना – हर सरकारी योजना की सही जानकारी") if lang=="hi" else ("home-banner-en", "Asha Yojana – Right information on every government scheme: a woman holding a phone in a green field at sunrise")
    hbanner = (f'<picture class="hbanner"><source type="image/webp" srcset="/img/{_hb}-800.webp 800w, /img/{_hb}.webp 1600w" sizes="(max-width:1040px) 100vw, 1008px">'
               f'<img src="/img/{_hb}.jpg" width="1600" height="738" alt="{_hbalt}" loading="eager" fetchpriority="high" decoding="async"></picture>'
               f'<p class="pcr hbcap">{"प्रतीकात्मक तस्वीर" if lang=="hi" else "Representative image"}</p>')
    body = hbanner + f"""<section class="hero"><p style="margin:0 0 4px;font-size:15px;opacity:.9">{t["dedtop"]}</p><h1>{t["h1"]}</h1>
<p>{t["hp"]}</p>
<p style="margin:0 0 10px"><a class="btn" href="find.html">{t["findgo"]}</a> <a class="btn btn2" href="calculators.html">{t["calcall"]}</a> <a class="btn btn2" href="deadlines.html">⏰ {"अंतिम तारीख़ें" if lang=="hi" else "Deadlines"}</a> <a class="btn btn2" href="kist.html">💰 {"किस्त ट्रैकर" if lang=="hi" else "Instalment tracker"}</a></p><input id="q" class="search" type="search" placeholder="{t["ph"]}" autocomplete="off"><div id="res" class="grid"></div></section>
<div id="all">
{topnews}
<p><a class="btn" href="updates.html">📣 {"आज के सरकारी अपडेट" if lang=="hi" else "Government updates today"} →</a></p>
<h2>📰 {"ताज़ा खबर" if lang=="hi" else "Latest updates"}</h2><div class="grid">{"".join(ncard(n,"") for n in [n for n in sorted(news.NEWS,key=lambda n:n["date"],reverse=True) if n["slug"] not in _used][:3])}</div><p><a class="btn" href="khabar/index.html">{"सभी खबरें" if lang=="hi" else "All updates"} →</a></p>
{wabox(lang)}
<h2>📘 {"उपयोगी गाइड" if lang=="hi" else "Helpful guides"}</h2><div class="grid">{"".join(gcard(g,"") for g in guides.GUIDES[-6:][::-1])}</div><p><a class="btn" href="guides/index.html">{"सभी गाइड" if lang=="hi" else "All guides"} →</a> <a class="btn" href="status.html">{"📋 स्टेटस जाँचें" if lang=="hi" else "📋 Check status"}</a></p>
{_rvh}
<h2>🧮 {"उपयोगी टूल" if lang=="hi" else "Handy tools"}</h2><div class="grid">{toolcards}</div>
{adslot(t)}
<h2 id="central">{t["central_h"]}</h2><div class="grid">{ccards}</div>
<h2 id="states">{t["statesh"]}</h2><p class="lead">{t["statesub"]}</p><div class="grid sgrid">{schips}</div>
<div class="chips">{chips}</div></div>
{wabox(lang)}<section class="trust"><h2>{t["how"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in t["howl"])}</ul></section>
<script>const D={sjson};const q=document.getElementById('q'),r=document.getElementById('res'),a=document.getElementById('all');
q.addEventListener('input',()=>{{const v=q.value.trim().toLowerCase();if(!v){{r.innerHTML='';a.style.display='';return}}
const m=D.filter(d=>(d.t+' '+d.s+' '+d.k).toLowerCase().includes(v));a.style.display='none';
r.innerHTML=m.length?m.map(d=>'<a class="card" href="'+d.u+'"><h3>'+d.t+'</h3><p>'+d.s+'</p><span class="more">{t["more"]}</span></a>').join(''):'<p>{t["nores"]}</p>'}});</script>"""
    ld = {"@context":"https://schema.org","@type":"WebSite","name":SN,"url":SITE_URL+"/"+pfx,"inLanguage":t["lang"]}
    reg("index.html")
    page(lang, "index.html", f"{SN}{t['homettl']}", t["homedesc"], body, "", ld, **({"img": SITE_URL+"/img/home-banner-v2.jpg", "imgw": 1600, "imgh": 738} if lang=="hi" else {}))

    # ---------- Scheme finder / eligibility checker (27 Dec 2026: rules from elig.py) ----------
    import elig as _el
    H_ = lang == "hi"
    opts = f'<option value="">{"राज्य चुनें (नहीं चुना तो सिर्फ़ केंद्र की योजनाएँ)" if H_ else "Choose state (none = central schemes only)"}</option>' + "".join(f'<option value="{k}">{e(sname(k,lang))}</option>' for k in STATES)
    _FL = {"hi": dict(
        h="कौन सी योजना मेरे लिए? पात्रता जाँच", lead="अपनी कुछ बातें चुनें। हम आपकी उम्र, आय, काम, वर्ग और परिवार की स्थिति को हर योजना की पात्रता से मिलाकर बताएँगे कि कौन सी योजनाएँ आपके काम की हो सकती हैं, और क्यों।",
        st="आपका राज्य", age="आपकी उम्र (साल)", g="आप हैं", gf="महिला", gm="पुरुष", go="अन्य / ट्रांसजेंडर", inc="परिवार की सालाना आय", occ="आपका मुख्य काम", cat="वर्ग",
        incs=["पता नहीं / नहीं बताना","₹1 लाख तक","₹1 से 2.5 लाख","₹2.5 से 5 लाख","₹5 से 8 लाख","₹8 लाख से ज़्यादा"],
        occs=[("","पता नहीं / कुछ और"),("farmer","किसान / खेती"),("student","छात्र / छात्रा"),("business","अपना कारोबार / स्वरोज़गार / कारोबार शुरू करना है"),("worker","मज़दूर / असंगठित क्षेत्र / रेहड़ी"),("salaried","नौकरी (वेतन)"),("unemployed","बेरोज़गार युवा"),("home","गृहिणी / घर का काम")],
        cats=[("","नहीं बताना"),("general","सामान्य"),("obc","OBC"),("sc","SC"),("st","ST")],
        x="इनमें से जो लागू हो, टिक करें", xs=[("bpl","BPL / गरीबी रेखा या अंत्योदय राशन कार्ड"),("disability","दिव्यांग (परिवार में या खुद)"),("widow","विधवा / एकल / बेसहारा महिला"),("girl_child","घर में बेटी (18 साल से कम)"),("girl_young","घर में छोटी बेटी (10 साल से कम)"),("pregnant","गर्भवती / नई माँ"),("studentk","परिवार में स्कूल-कॉलेज का छात्र"),("minority","अल्पसंख्यक समुदाय")],
        btn="योजनाएँ दिखाएँ", r1="आपके लिए सबसे मेल खाती योजनाएँ", r1n="इनकी जो शर्तें हमें पता हैं, वो आपकी भरी जानकारी से मेल खाती हैं।",
        r2="शायद आपके काम की – एक-दो बात जाँच लें", r2n="इनकी कोई शर्त आपने नहीं भरी या हमें साफ़ नहीं मिली (? वाली), या अभी सिर्फ़ आय-सीमा मेल खाई है। योजना पेज पर बाकी शर्तें पढ़ लें।",
        r3="सबके लिए खुली या ज़्यादातर लोगों पर लागू योजनाएँ", none="कोई योजना पूरी तरह मेल नहीं खाई। उम्र या आय की जगह 'पता नहीं' चुनकर फिर देखें।",
        agebad="उम्र 0 से 110 के बीच भरें। गलत उम्र को हमने खाली माना है।",
        note="यह सिर्फ़ एक अनुमान है, पात्रता की पक्की गारंटी नहीं। नियम हर योजना के पेज से लिए गए हैं; आवेदन से पहले आधिकारिक पोर्टल पर पुष्टि करें। आपकी भरी जानकारी कहीं भेजी या सहेजी नहीं जाती, सब आपके फ़ोन में ही जाँचा जाता है।",
        fit="आप जैसे लोगों के लिए बनी", ry="उम्र", rg="सिर्फ़ महिलाएँ", rm="सिर्फ़ पुरुष", ri="आय सीमा", ro="काम", rc="वर्ग", ok="✓", q="?", lakh="लाख", more="पूरी जानकारी →", cnt="योजनाएँ",
        occn={"farmer":"किसान","student":"छात्र","business":"कारोबार","worker":"मज़दूर/असंगठित","salaried":"नौकरी","unemployed":"बेरोज़गार"},
        catn={"sc":"SC","st":"ST","obc":"OBC","ews":"EWS","minority":"अल्पसंख्यक","general":"सामान्य"},
        needn={"bpl":"BPL/राशन कार्ड","disability":"दिव्यांग","widow":"विधवा/एकल महिला","girl_child":"बेटी के लिए","girl_young":"छोटी बेटी (10 साल से कम)","girl_q":"बेटी (जन्म की कट-ऑफ़ तारीख़ योजना पेज पर)","pregnant":"गर्भवती/नई माँ","senior":"60+ बुज़ुर्ग"}),
      "en": dict(
        h="Which scheme is for me? Eligibility check", lead="Pick a few details about yourself. We match your age, income, work, category and family situation with each scheme's eligibility and show which schemes may suit you, and why.",
        st="Your state", age="Your age (years)", g="You are", gf="Woman", gm="Man", go="Other / transgender", inc="Family yearly income", occ="Your main work", cat="Category",
        incs=["Don't know / skip","Up to ₹1 lakh","₹1 to 2.5 lakh","₹2.5 to 5 lakh","₹5 to 8 lakh","Above ₹8 lakh"],
        occs=[("","Don't know / other"),("farmer","Farmer / farming"),("student","Student"),("business","Own business / self-employed / want to start one"),("worker","Labourer / unorganised / street vendor"),("salaried","Salaried job"),("unemployed","Unemployed youth"),("home","Homemaker")],
        cats=[("","Prefer not to say"),("general","General"),("obc","OBC"),("sc","SC"),("st","ST")],
        x="Tick whatever applies", xs=[("bpl","BPL / poverty-line or Antyodaya ration card"),("disability","Disability (self or family)"),("widow","Widow / single / destitute woman"),("girl_child","Daughter under 18 at home"),("girl_young","Young daughter under 10 at home"),("pregnant","Pregnant / new mother"),("studentk","School or college student in the family"),("minority","Minority community")],
        btn="Show schemes", r1="Best matches for you", r1n="Every condition we know for these matches what you filled in.",
        r2="May suit you: check one or two points", r2n="One of their conditions was left blank by you or is unclear to us (marked ?), or only the income limit matched so far. Read the rest of the conditions on the scheme page.",
        r3="Open to all or to most people", none="No scheme matched fully. Try 'Don't know' for age or income and look again.",
        agebad="Enter an age between 0 and 110. We treated the age you typed as blank.",
        note="This is only an estimate, not a guarantee of eligibility. Rules come from each scheme page; confirm on the official portal before applying. What you fill in is not sent or saved anywhere; it is checked on your phone only.",
        fit="Made for people like you", ry="Age", rg="Women only", rm="Men only", ri="Income limit", ro="Work", rc="Category", ok="✓", q="?", lakh="lakh", more="Full details →", cnt="schemes",
        occn={"farmer":"farmer","student":"student","business":"business","worker":"unorganised worker","salaried":"salaried","unemployed":"unemployed"},
        catn={"sc":"SC","st":"ST","obc":"OBC","ews":"EWS","minority":"minority","general":"General"},
        needn={"bpl":"BPL/ration card","disability":"disability","widow":"widow/single woman","girl_child":"for a daughter","girl_young":"young daughter (under 10)","girl_q":"daughter (birth cut-off date is on the scheme page)","pregnant":"pregnant/new mother","senior":"60+ senior"})}
    L_ = _FL[lang]
    fj = json.dumps([dict(t=view(y0,lang)["name"], s=view(y0,lang)["short"], u=f'yojana/{y0["slug"]}.html', st=y0.get("state") or "",
                          c=sname(y0["state"],lang) if y0.get("state") else t["central"], a=tags.TAGS.get(y0["slug"], "").split(), **_el.ELIG.get(y0["slug"], {}))
                     for y0 in Y if not _el.ELIG.get(y0["slug"], {}).get("closed")], ensure_ascii=False)
    _sel = lambda i, items: f'<select id="{i}" class="search">' + "".join(f'<option value="{v}">{e(n)}</option>' for v, n in items) + '</select>'
    fbody = (f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(t["findl"])}</nav><h1><img class="h1i" src="/img/nav-find.svg" width="40" height="40" alt=""> {e(L_["h"])}</h1><p class="lead">{e(L_["lead"])}</p>'
      f'<form class="finder elf" onsubmit="return false"><label><b>{L_["st"]}</b><select id="fs" class="search">{opts}</select></label>'
      f'<div class="elrow"><label><b>{L_["age"]}</b><input id="fa" class="search" type="number" min="0" max="110" inputmode="numeric" placeholder="35"></label>'
      f'<label><b>{L_["g"]}</b>' + _sel("fg", [("", "–"), ("f", L_["gf"]), ("m", L_["gm"]), ("o", L_["go"])]) + '</label></div>'
      f'<div class="elrow"><label><b>{L_["inc"]}</b>' + _sel("fi", list(enumerate(L_["incs"]))) + '</label>'
      f'<label><b>{L_["cat"]}</b>' + _sel("fc", L_["cats"]) + '</label></div>'
      f'<label><b>{L_["occ"]}</b>' + _sel("fo", L_["occs"]) + '</label>'
      f'<p><b>{L_["x"]}</b></p><div class="auds">' + "".join(f'<label class="aud"><input type="checkbox" value="{k}"> {e(v)}</label>' for k, v in L_["xs"]) + '</div>'
      f'<button id="fb" class="btn" type="button">{L_["btn"]}</button></form>'
      f'<p class="note">⚠️ {L_["note"]}</p><div id="fr"></div>'
      '<script>(function(){const F=' + fj + ',L=' + json.dumps({k: L_[k] for k in ("r1","r1n","r2","r2n","r3","none","ry","rg","rm","ri","ro","rc","lakh","more","cnt","fit","occn","catn","needn","agebad")}, ensure_ascii=False) + ';'
      r'''const B=[[null,null],[0,100000],[100000,250000],[250000,500000],[500000,800000],[800001,1e12]];
const $=i=>document.getElementById(i);const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[c]);
const lk=n=>"₹"+(n>=100000?(Math.round(n/10000)/10)+" "+L.lakh:n.toLocaleString("en-IN"));
function run(){let st=$("fs").value,ag=$("fa").value===""?null:+$("fa").value,bad=0,g=$("fg").value,ib=B[+$("fi").value],oc=$("fo").value,ca=$("fc").value;
if(ag!=null&&(isNaN(ag)||ag<0||ag>110)){ag=null;bad=1}
const X=new Set([...document.querySelectorAll(".elf .aud input:checked")].map(x=>x.value));
const out=[[],[],[]];const viaKid0=oc!=="student"&&X.has("studentk");
const SOFT={w:()=>g==="f",d:()=>X.has("girl_child")||X.has("girl_young"),f:()=>oc==="farmer",e:()=>ag!=null&&ag>=60,s:()=>oc==="student"||X.has("studentk"),b:()=>oc==="business"||oc==="unemployed",g:()=>X.has("bpl"),wid:()=>X.has("widow"),dis:()=>X.has("disability")};
for(const d of F){if(d.st&&d.st!==st)continue;let fail=false,unk=0,spec=0,im=0;const R=[];
 const add=(ok,txt,w)=>{if(ok===false)fail=true;else if(ok===null)unk++;else if(w===0)im=1;else spec++;R.push((ok===null?"? ":"✓ ")+txt)};
 if(d.age&&(d.age[0]!=null||d.age[1]!=null)){const txt=L.ry+" "+(d.age[0]??"")+(d.age[1]!=null?"–"+d.age[1]:"+");
   const viaKid=d.occ&&d.occ.includes("student")&&viaKid0;
   if(!viaKid)add(ag==null||(d.agq&&ag>=d.agq[0]&&ag<=d.agq[1])?null:!((d.age[0]!=null&&ag<d.age[0])||(d.age[1]!=null&&ag>d.age[1])),txt)}
 const vk=d.occ&&d.occ.includes("student")&&viaKid0;
 if(d.g==="f")add(vk||g===""?null:g==="f"?true:g==="o"?(d.tg?true:null):false,L.rg);
 if(d.g==="m")add(vk||g===""?null:g==="f"?false:true,L.rm);
 if(d.inc){add(ib[0]==null?null:ib[0]>d.inc?false:ib[0]===d.inc?null:ib[1]<=d.inc?true:null,L.ri+" "+lk(d.inc),0)}
 if(d.occ&&d.occ.length){let ok=d.occ.includes(oc)||(d.occ.includes("student")&&X.has("studentk"));add(ok?true:(oc===""?null:false),L.ro+": "+d.occ.map(o=>L.occn[o]||o).join("/"))}
 if(d.caste&&d.caste.length){let ok=d.caste.includes(ca)||(d.caste.includes("minority")&&X.has("minority"));
   let maybe=d.caste.includes("ews")&&ca==="general";add(ok?true:(ca===""||maybe)?null:false,L.rc+": "+d.caste.map(c=>L.catn[c]||c).join("/"))}
 if(d.alt&&d.alt.length){const rs=d.alt.map(a=>a.g==="f"?(g===""?null:g==="f"?true:g==="o"?null:false):a.g==="m"?(g===""?null:g==="f"?false:true):(ca===""?null:a.caste.includes(ca)?true:(a.caste.includes("minority")&&X.has("minority"))?true:false));
   add(rs.includes(true)?true:rs.includes(null)?null:false,d.alt.map(a=>a.g==="f"?L.rg:a.g==="m"?L.rm:L.rc+": "+a.caste.map(c=>L.catn[c]||c).join("/")).join(" / "))}
 for(const n of (d.need||[])){if(n==="senior"){if(!d.age)add(ag==null?null:ag>=60,L.needn.senior);continue}if(n==="girl_q"){add(X.has("girl_child")||X.has("girl_young")?null:false,L.needn[n]);continue}if(n==="girl_young"){add(X.has("girl_young")?true:X.has("girl_child")?null:false,L.needn[n]);continue}add(n==="girl_child"?(X.has(n)||X.has("girl_young")):X.has(n),L.needn[n]||n)}
 if(fail)continue;if((d.a||[]).some(a=>SOFT[a]&&SOFT[a]())){spec++;R.unshift("✓ "+L.fit)}
 out[spec===0?(unk||im?1:2):(unk?1:0)].push([spec,d,R])}
const card=([s,d,R])=>'<a class="card" href="'+d.u+'"><span class="tg">'+esc(d.c)+'</span><h3>'+esc(d.t)+'</h3><p>'+esc(d.s)+'</p>'+(R.length?'<p class="elwhy">'+R.map(esc).join(" · ")+'</p>':'')+'<span class="more">'+L.more+'</span></a>';
const sec=(arr,h,n,open)=>{arr.sort((a,b)=>(b[1].st?1:0)-(a[1].st?1:0)||b[0]-a[0]);return arr.length?(open?'<h2>'+h+' ('+arr.length+')</h2>'+(n?'<p>'+n+'</p>':'')+'<div class="grid">'+arr.map(card).join("")+'</div>':'<details class="elmore"><summary>'+h+' ('+arr.length+')</summary><div class="grid">'+arr.map(card).join("")+'</div></details>'):""};
let h=sec(out[0],L.r1,L.r1n,1)+sec(out[1],L.r2,L.r2n,1)+sec(out[2],L.r3,"",0);
if(bad)h='<p class="note">⚠️ '+L.agebad+'</p>'+h;
if(!out[0].length&&!out[1].length)h='<p class="note">'+L.none+'</p>'+h;
$("fr").innerHTML=h;$("fr").scrollIntoView({behavior:"smooth",block:"start"})}
$("fb").addEventListener("click",run)})();</script>''')
    reg("find.html")
    page(lang, "find.html", f'{L_["h"]} | {SN}', L_["lead"], fbody, "")


    # ---------- SSY calculator ----------
    C = CALC[lang]
    cb = (f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(t["calcl"])}</nav><h1><img class="h1i" src="/img/nav-calc.svg" width="40" height="40" alt=""> {e(C["h1"])}</h1><p class="lead">{C["lead"]}</p>'
      f'<div class="finder"><p><label><b>{C["amt"]}</b><br><input id="am" class="search" type="number" min="0" value="1000" style="max-width:240px"></label></p>'
      f'<p><label><b>{C["fr"]}</b><br><select id="fq" class="search" style="max-width:240px"><option value="m">{C["pm"]}</option><option value="y">{C["py"]}</option></select></label></p>'
      f'<p><label><b>{C["rt"]}</b><br><input id="rt" class="search" type="number" step="0.1" min="0" value="8.2" style="max-width:240px"></label><br><small>{C["rtn"]}</small></p>'
      f'<button id="go" class="btn" type="button">{C["btn"]}</button></div><div id="out"></div>'
      f'<p class="note">⚠️ {C["note"]}</p>{adslot(t)}<h2>{C["rh"]}</h2>{ul(C["rules"])}'
      f'<p><a class="btn" href="yojana/sukanya-samriddhi-yojana.html">{C["see"]}</a></p>'
      '<script>const L='+json.dumps(C["js"],ensure_ascii=False)+';const $=i=>document.getElementById(i);'
      'const fm=n=>"₹"+Math.round(n).toLocaleString("en-IN");'
      '$("go").addEventListener("click",()=>{let a=+$("am").value,m=$("fq").value,r=+$("rt").value/100,o=$("out");'
      'const max=m==="m"?12500:150000;if(!(a>=250)){o.innerHTML="<p class=note>"+L.min+"</p>";return}if(a>max){o.innerHTML="<p class=note>"+L.max+" "+fm(max)+"</p>";return}'
      'let bal=0,dep=0,rows="";for(let y=1;y<=21;y++){let it=0,d=0;if(y<=15){if(m==="m"){for(let i=0;i<12;i++)it+=(bal+a*(i+1))*r/12;d=a*12}else{it=(bal+a)*r;d=a}}else it=bal*r;'
      'dep+=d;bal+=d+it;rows+="<tr><td>"+y+"</td><td>"+fm(d)+"</td><td>"+fm(it)+"</td><td>"+fm(bal)+"</td></tr>"}'
      'o.innerHTML="<div class=facts><div><span>"+L.mat+"</span><b>"+fm(bal)+"</b></div><div><span>"+L.dep+"</span><b>"+fm(dep)+"</b></div><div><span>"+L.int+"</span><b>"+fm(bal-dep)+"</b></div></div>'
      '<details><summary>"+L.tab+"</summary><div style=\'overflow-x:auto\'><table class=ssyt><tr><th>"+L.yr+"</th><th>"+L.d+"</th><th>"+L.i+"</th><th>"+L.b+"</th></tr>"+rows+"</table></div></details>"});</script>')
    reg("ssy-calculator.html")
    page(lang, "ssy-calculator.html", f'{C["h1"]} | {SN}', C["desc"], cb, "")


    # ---------- more calculators + hub ----------
    for cc in calcs2.CALCS:
        D = cc[lang]; fl = []
        for i, f in enumerate(cc["fields"]):
            lab = D["labels"][i]
            if f["kind"] == "num":
                inp = f'<input id="{f["id"]}" class="search" type="number" min="{f["mn"]}" step="{f["step"] or 1}" value="{f["val"]}" style="max-width:240px">'
            else:
                inp = f'<select id="{f["id"]}" class="search" style="max-width:420px">' + "".join(f'<option value="{k}">{e(vv)}</option>' for k, vv in D["opts"][i-sum(1 for g in cc["fields"][:i] if g["kind"]=="num")]) + '</select>'
            hint = (D.get("hint") or [None]*9)[i] if f["kind"]=="num" else None
            fl.append(f'<p><label><b>{e(lab)}</b><br>{inp}</label>' + (f'<br><small>{e(hint)}</small>' if hint else '') + '</p>')
        ids = json.dumps([[f["id"], f["kind"]] for f in cc["fields"]])
        body = (f'<nav class="bc"><a href="index.html">{t["home"]}</a> › <a href="calculators.html">{e(calcs2.HUB[lang]["crumb"])}</a> › {e(D["h1"])}</nav><h1><span class="h1t">{ticon(cc["slug"],cc["icon"])}</span> {e(D["h1"])}</h1><p class="lead">{e(D["lead"])}</p>'
          f'<div class="finder">{"".join(fl)}<button id="go" class="btn" type="button">{e(D["btn"])}</button></div><div id="out"></div>'
          f'<p class="note">⚠️ {e(D["note"])}</p>{adslot(t)}<h2>{e(D["rh"])}</h2>{ul(D["rules"])}'
          f'<p><a class="btn" href="yojana/{cc["scheme"]}.html">{e(D["see"])}</a></p>'
          '<script>const L=' + json.dumps(D["js"], ensure_ascii=False) + ';const IDS=' + ids + ';const $=i=>document.getElementById(i);'
          'const fm=n=>"₹"+Math.round(n).toLocaleString("en-IN");'
          'function f(v){' + cc["js"] + '}'
          '$("go").addEventListener("click",()=>{const v={};IDS.forEach(p=>{v[p[0]]=p[1]=="num"?+$(p[0]).value:$(p[0]).value});$("out").innerHTML=f(v)});</script>')
        reg(cc["slug"] + ".html")
        page(lang, cc["slug"] + ".html", f'{D["h1"]} | {SN}', D["desc"], body, "")
    H = calcs2.HUB[lang]
    cards = f'<a class="card" href="ssy-calculator.html">{ticon("ssy","👧")}<h3>{e(CALC[lang]["h1"])}</h3><p>{e(H["ssy"])}</p><span class="more">{t["more"]}</span></a>'
    for cc in calcs2.CALCS:
        D = cc[lang]
        cards += f'<a class="card" href="{cc["slug"]}.html">{ticon(cc["slug"],cc["icon"])}<h3>{e(D["h1"])}</h3><p>{e(D["desc"])}</p><span class="more">{t["more"]}</span></a>'
    hb = f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(H["crumb"])}</nav><h1><img class="h1i" src="/img/nav-calc.svg" width="40" height="40" alt=""> {e(H["h1"])}</h1><p class="lead">{e(H["lead"])}</p><div class="grid">{cards}</div>{adslot(t)}'
    reg("calculators.html")
    page(lang, "calculators.html", f'{H["h1"]} | {SN}', H["desc"], hb, "")

    # ---------- Taaza Khabar (news updates) ----------
    NS = sorted(news.NEWS, key=lambda n: n["date"], reverse=True)
    ntitle = "ताज़ा खबर" if lang=="hi" else "Latest Updates"
    nsub = "सरकारी योजनाओं की ताज़ा, जाँची हुई खबरें" if lang=="hi" else "Fresh, checked news on government schemes"
    srcl = "स्रोत" if lang=="hi" else "Sources"
    relh = "योजना का पूरा पन्ना" if lang=="hi" else "Full scheme page"
    pubh = "प्रकाशित" if lang=="hi" else "Published"
    def _nextsteps(n, lang, NS):
        hi = lang=="hi"
        gl = [g for g in guides.GUIDES if n.get("related") and n["related"] in g["rel"]][:2]
        if not gl: gl = [g for g in guides.GUIDES if g["slug"] in ("dbt-payment-not-received-pfms-status-guide","bank-kyc-update-guide")][:2]
        i = NS.index(n); oth = [x for x in (NS[i+1:i+3] + NS[max(0,i-1):i]) if x is not n][:3]
        li = "".join(f'<li>📘 <a href="../guides/{g["slug"]}.html">{e(g[lang]["title"])}</a></li>' for g in gl)
        li += f'<li>📋 <a href="../status.html">{"स्टेटस कैसे जाँचें" if hi else "How to check status"}</a></li><li>⏰ <a href="../deadlines.html">{"अंतिम तारीख़ें" if hi else "Upcoming deadlines"}</a></li>'
        li += "".join(f'<li>📰 <a href="{x["slug"]}.html">{e(x[lang]["title"])}</a></li>' for x in oth)
        return f'<h2>{"आगे क्या करें" if hi else "What to do next"}</h2><ul>{li}</ul>'
    _MON = {m: i+1 for i, m in enumerate(["january","february","march","april","may","june","july","august","september","october","november","december"])}
    def _nexp(n, lang):
        # audit fix 23 Dec 2026: say plainly when the last date reported in a post has passed
        import deadlines as _dlx
        dl = [x["date"] for x in _dlx.DEADLINES if x.get("news") == n["slug"]]
        m = re.search(r"last-date-(\d{1,2})-([a-z]+)-(\d{4})", n["slug"])
        if not dl and m and m.group(2) in _MON: dl = [f"{m.group(3)}-{_MON[m.group(2)]:02d}-{int(m.group(1)):02d}"]
        if not dl or max(dl) >= TODAY: return ""
        dd = _fd(max(dl), lang)
        if lang == "hi":
            return f'<div class="warn" role="note">⏳ <b>ध्यान दें:</b> इस खबर में बताई गई आख़िरी तारीख़ ({dd}) निकल चुकी है। तारीख़ बढ़ी हो या नया मौका खुला हो, तो आधिकारिक पोर्टल पर पक्का करें। आने वाली तारीख़ें: <a href="../deadlines.html">अंतिम तारीख़ें</a>।</div>'
        return f'<div class="warn" role="note">⏳ <b>Note:</b> the last date reported in this post ({dd}) has passed. Check the official portal in case it was extended or a new round has opened. Upcoming dates: <a href="../deadlines.html">Deadlines</a>.</div>'
    def _nposter(slug, lang, title):
        # owner poster (26 Dec 2026): img/poster-news-<slug>-<lang>.jpg (1200x1600, text in that language) shown whole as the article hero; cards/og keep the wide crop
        if os.path.exists(f"img/poster-news-{slug}-{lang}.jpg"):
            return f'<div class="nposter"><img class="nhero" src="/img/poster-news-{slug}-{lang}.jpg" alt="{e(title)}" width="1200" height="1600"></div>'
        return f'<img class="nhero" src="/img/news-{slug}-{lang}.jpg" alt="{e(title)}" width="1200" height="630">'
    for n in NS:
        d = n[lang]; ry = next((x for x in Y if x["slug"]==n["related"]), None) if n.get("related") else None
        srcs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{e(nm)}</a></li>' for nm,u in n["src"])
        nb = (f'<nav class="bc"><a href="../index.html">{t["home"]}</a> › <a href="index.html">{ntitle}</a></nav><article><p class="meta">{n["icon"]} {pubh}: {_fd(n["date"], lang)}{_byline(lang, "../")}</p><h1>{e(d["title"])}</h1>{_nexp(n, lang)}{_nposter(n["slug"], lang, d["title"])}'
              + _pcredit(n["slug"], lang)
              + "".join(f"<p>{e(x)}</p>" for x in d["body"])  # 26 Dec 2026: WhatsApp/Facebook box moved after the article
              + (f'<p><a class="btn" href="../yojana/{n["related"]}.html">{n["icon"]} {relh}: {e(view(ry,lang)["name"])}</a></p>' if ry else (lambda g: f'<p><a class="btn" href="../guides/{g["slug"]}.html">📘 {"पूरा गाइड" if lang=="hi" else "Full guide"}: {e(g[lang]["title"])}</a></p>')(next(g for g in guides.GUIDES if g["slug"]==n["relguide"]))) + _nextsteps(n, lang, NS) + f'<h2>{srcl}</h2><ul>{srcs}</ul><div class="warn">{t["warn"]}</div></article>' + wabox(lang))
        iu = f'{SITE_URL}/img/news-{n["slug"]}-{lang}.jpg'
        nld = {"@context":"https://schema.org","@type":"NewsArticle","headline":d["title"],"description":d["summary"],"inLanguage":t["lang"],"datePublished":n["date"]+"T06:00:00+05:30","dateModified":n["date"]+"T06:00:00+05:30","image":[iu],"mainEntityOfPage":f'{SITE_URL}/{pfx}khabar/{n["slug"]}.html',"author":_person(lang),"publisher":PUBLISHER}
        p = f'khabar/{n["slug"]}.html'
        if n["slug"] in prune.NOINDEX:  # old thin post: kept for old links, out of sitemap and search
            page(lang, p, f'{d["title"]} | {SN}', d["summary"], nb, "../", nld, img=iu, noindex=True)
            continue
        reg(p, n["date"])
        page(lang, p, f'{d["title"]} | {SN}', d["summary"], nb, "../", nld, img=iu)
    p = "khabar/index.html"; reg(p)
    page(lang, p, f"{ntitle} | {SN}", nsub, f'<nav class="bc"><a href="../index.html">{t["home"]}</a> › {ntitle}</nav><h1>📰 {ntitle}</h1><p class="lead">{nsub}</p><div class="grid">{"".join(ncard(n,"../") for n in NS)}</div>{wabox(lang)}', "../")
    items = "".join(f'<item><title>{e(n[lang]["title"])}</title><link>{SITE_URL}/{pfx}khabar/{n["slug"]}.html</link><guid>{SITE_URL}/{pfx}khabar/{n["slug"]}.html</guid><pubDate>{datetime.datetime.strptime(n["date"],"%Y-%m-%d").strftime("%a, %d %b %Y 06:00:00 +0000")}</pubDate><description>{e(n[lang]["summary"])}</description></item>' for n in [n for n in NS if n["slug"] not in prune.NOINDEX][:30])
    os.makedirs(OUT+"/"+pfx, exist_ok=True)
    open(f"{OUT}/{pfx}feed.xml","w",encoding="utf-8").write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{e(SN)} – {ntitle}</title><link>{SITE_URL}/{pfx}khabar/index.html</link><description>{e(nsub)}</description><language>{t["lang"]}</language>{items}</channel></rss>')

    # ---------- Guides + status hub ----------
    def _moreg(g, lang):
        gs = guides.GUIDES; i = gs.index(g)
        oth = [gs[(i+k) % len(gs)] for k in (1, 2, 3, 5)]
        ttl = "और उपयोगी गाइड" if lang=="hi" else "More helpful guides"
        return f'<h2>{ttl}</h2><ul>' + "".join(f'<li><a href="{x["slug"]}.html">{e(x[lang]["title"])}</a></li>' for x in oth) + '</ul>'
    gt = "उपयोगी गाइड" if lang=="hi" else "Helpful Guides"
    gsub = "दस्तावेज़, e-KYC और आवेदन से जुड़े आसान स्टेप-बाय-स्टेप गाइड" if lang=="hi" else "Easy step-by-step guides on documents, e-KYC and applications"
    stp, dcp, tpp = ("स्टेप-दर-स्टेप","ज़रूरी दस्तावेज़","ध्यान रखें") if lang=="hi" else ("Step by step","Documents needed","Keep in mind")
    ofl = "आधिकारिक/स्रोत लिंक" if lang=="hi" else "Official / source links"
    for g in guides.GUIDES:
        d = g[lang]
        srcs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{e(nm)}</a></li>' for nm,u in g["src"])
        rl = "".join(f'<a class="btn" href="../yojana/{r}.html">{e(view(next(x for x in Y if x["slug"]==r),lang)["name"])}</a> ' for r in g["rel"])
        gb = (f'<nav class="bc"><a href="../index.html">{t["home"]}</a> › <a href="index.html">{gt}</a></nav><article><h1><span class="h1t">{gicon(g)}</span> {e(d["title"])}</h1><p class="meta">📘 {"गाइड" if lang=="hi" else "Guide"}{_byline(lang, "../")}</p><p class="lead">{e(d["intro"])}</p>' + _phero(g["slug"], "guide-", lang, d["title"]) + ''
              f'<h2>{stp}</h2>{ol(d["steps"])}' + (f'<h2>{dcp}</h2>{ul(d["docs"])}' if d["docs"] else "") + f'<h2>{tpp}</h2>{ul(d["tips"])}'
              + (f'<p>{rl}</p>' if rl else "") + _moreg(g, lang) + f'<h2>{ofl}</h2><ul>{srcs}</ul><div class="warn">{t["warn"]}</div></article>' + wabox(lang))
        giu = f'{SITE_URL}/img/guide-{g["slug"]}-{lang}.jpg'
        _gd = pdate("guides/"+g["slug"], {k: g.get(k) for k in ("hi", "en", "src", "rel", "icon")})
        gld = [{"@context":"https://schema.org","@type":"HowTo","name":d["title"],"description":d["desc"],"inLanguage":t["lang"],"image":[giu],"step":[{"@type":"HowToStep","position":i+1,"text":x} for i,x in enumerate(d["steps"])]},
               {"@context":"https://schema.org","@type":"Article","headline":d["title"],"description":d["desc"],"inLanguage":t["lang"],"datePublished":_gd["pub"],"dateModified":_gd["mod"],"image":[giu],"mainEntityOfPage":f'{SITE_URL}/{pfx}guides/{g["slug"]}.html',"author":_person(lang),"publisher":PUBLISHER}]
        p = f'guides/{g["slug"]}.html'; reg(p, _gd["mod"])
        page(lang, p, f'{d["title"]} | {SN}', d["desc"], gb, "../", gld, img=giu)
    p = "guides/index.html"; reg(p)
    page(lang, p, f"{gt} | {SN}", gsub, f'<nav class="bc"><a href="../index.html">{t["home"]}</a> › {gt}</nav><h1><img class="h1i" src="/img/nav-guides.svg" width="40" height="40" alt=""> {gt}</h1><p class="lead">{gsub}</p><div class="grid">{"".join(gcard(g,"../") for g in guides.GUIDES)}</div><p><a class="btn" href="../status.html">📋 {"स्टेटस जाँचें" if lang=="hi" else "Check scheme status"}</a></p>{wabox(lang)}', "../")
    sh = "योजना का स्टेटस कैसे जाँचें – एक जगह" if lang=="hi" else "How to Check Scheme Status – All in One Place"
    ssub = "जिन योजनाओं की स्टेटस/पेमेंट जाँच के स्टेप हमने जाँचकर जोड़े हैं, उनकी सूची" if lang=="hi" else "Schemes for which we have added checked status/payment steps"
    sc = ""
    for y0 in Y:
        ex = data9.EXTRA.get(y0["slug"])
        if not (ex and ex.get(lang)): continue
        yv = view(y0, lang); first = ex[lang]["status"][0]
        wh = sname(y0["state"],lang) if y0.get("state") else t["central"]
        sc += f'<a class="card" href="yojana/{y0["slug"]}.html">{caticon(y0)}<span class="tg">{e(wh)}</span><h3>{e(yv["name"])}</h3><p>{e(first)}</p><span class="more">{t["more"]}</span></a>'
    p = "status.html"; reg(p)
    page(lang, p, f"{sh} | {SN}", ssub, f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(sh)}</nav><h1>📋 {e(sh)}</h1><p class="lead">{ssub}</p><div class="grid">{sc}</div><p><a class="btn" href="guides/aadhaar-bank-dbt-seeding.html">📘 {e(guides.GUIDES[0][lang]["title"])}</a></p>{wabox(lang)}', "")

    # ---------- Saved schemes (browser-only, no login) ----------
    svh = "मेरी सेव की हुई योजनाएँ" if lang=="hi" else "My saved schemes"
    svsub = "आपने जो योजनाएँ सेव की हैं वे सिर्फ़ इसी फ़ोन/ब्राउज़र में रहती हैं। लॉगिन की ज़रूरत नहीं।" if lang=="hi" else "Schemes you save stay only in this phone/browser. No login needed."
    svd = json.dumps({y0["slug"]: {"t": view(y0, lang)["name"], "s": view(y0, lang)["short"]} for y0 in Y}, ensure_ascii=False)
    svbody = (f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(svh)}</nav><h1><img class="h1i" src="/img/nav-saved.svg" width="40" height="40" alt=""> {e(svh)}</h1><p class="lead">{svsub}</p><p id="svcnt" class="note" style="display:none;font-weight:700"></p><div id="svlist" class="grid"></div>'
              f'<p id="svempty" class="note" style="display:none">{"अभी कुछ सेव नहीं है। किसी योजना के पेज पर “बाद के लिए सेव करें” दबाएँ।" if lang=="hi" else "Nothing saved yet. Tap “Save for later” on any scheme page."}</p>'
              f'<script>(function(){{var D={svd},K="ay_saved",a=[];try{{a=JSON.parse(localStorage.getItem(K)||"[]")}}catch(e){{}}'
              f'var h="",n=0;a.forEach(function(s){{var d=D[s];if(!d)return;n++;var u=\'yojana/\'+s+\'.html\';h+=\'<a class="card" href="\'+u+\'"><h3>\'+d.t+\'</h3><p>\'+d.s+\'</p><span class="more">{t["more"]}</span></a>\'}});'
              f'document.getElementById("svlist").innerHTML=h;if(!n)document.getElementById("svempty").style.display="block";else{{var c=document.getElementById("svcnt");c.textContent=({json.dumps("आपने "+"{n}"+" योजनाएँ सेव की हैं। इनके जैसी योजनाओं की अंतिम तारीख़ और बदलाव की खबर WhatsApp पर पाएँ।",ensure_ascii=False) if lang=="hi" else json.dumps("You saved {n} scheme(s). Get deadline and rule-change news for schemes like these on WhatsApp.")}).replace("{{n}}",n);c.style.display="block"}}}})()</script>{wabox(lang)}')
    p = "saved.html"
    page(lang, p, f"{svh} | {SN}", svsub, svbody, "", noindex=True)

    # ---------- Daily government updates (trial from 3 Dec 2026) ----------
    import datetime as _du, updates as _up
    uh = "आज के सरकारी अपडेट" if lang=="hi" else "Government Updates Today"
    usub = "केंद्र और राज्य के वे बदलाव जिनका आम लोगों पर सीधा असर है: क्या हुआ, आपके लिए क्या मतलब, और स्रोत। पिछले 14 दिन।" if lang=="hi" else "Central and state changes that directly affect ordinary people: what happened, what it means for you, and the source. Last 14 days."
    ucat = {"paisa":("💰 पैसा-बैंक","💰 Money and banking"),"documents":("🪪 दस्तावेज़","🪪 Documents"),"seva":("📶 सेवाएँ","📶 Services"),"deadline":("⏰ अंतिम तारीख़","⏰ Deadline"),"kisan":("🌾 किसान","🌾 Farmers"),"pension":("👴 पेंशन","👴 Pension")}
    li = 0 if lang=="hi" else 1
    cut = (_du.date.today() - _du.timedelta(days=14)).isoformat()
    ub = ""; last = None
    for it in sorted(_up.ITEMS, key=lambda x: x["date"], reverse=True):
        if it["date"] < cut: continue
        if it["date"] != last: ub += f'<h2>{_fd(it["date"], lang)}</h2>'; last = it["date"]
        h, w, m = it[lang]
        srcs = " · ".join(f'<a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(n)}</a>' for n,u in it["src"])
        ub += (f'<article style="margin:0 0 18px"><p class="meta">{ucat[it["cat"]][li]}</p><h3>{e(h)}</h3><p>{e(w)}</p>'
               f'<p><b>{"आपके लिए:" if lang=="hi" else "For you:"}</b> {e(m)}</p><p class="meta">{"स्रोत" if lang=="hi" else "Sources"}: {srcs}</p></article>')
    if not ub: ub = f'<p>{"अभी कोई नया अपडेट नहीं है।" if lang=="hi" else "No new updates right now."}</p>'
    unote = "ये छोटे सार समाचार रिपोर्टों और जहाँ मिले वहाँ सरकारी पन्नों पर आधारित हैं। कोई क़दम उठाने से पहले आधिकारिक विभाग से पक्का करें। यह सरकारी वेबसाइट नहीं है।" if lang=="hi" else "These short summaries are based on news reports and, where available, official pages. Confirm with the official department before acting. This is not a government website."
    p = "updates.html"; reg(p)
    page(lang, p, f"{uh} | {SN}", usub, f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(uh)}</nav><h1>📣 {e(uh)}</h1><p class="lead">{usub}</p><p class="note">{unote}</p>{ub}<p><a class="btn" href="khabar/index.html">📰 {"ताज़ा खबर" if lang=="hi" else "Latest news"}</a> <a class="btn" href="deadlines.html">⏰ {"अंतिम तारीख़ें" if lang=="hi" else "Deadlines"}</a></p>{wabox(lang)}', "")

    # ---------- Weekly digest ----------
    import datetime as _dt
    wk = "इस हफ़्ते क्या नया" if lang=="hi" else "What's new this week"
    wsub = "पिछले 7 दिनों की जाँची हुई खबरें और आने वाली अंतिम तारीख़ें, एक जगह।" if lang=="hi" else "Verified news from the last 7 days and the upcoming deadlines, in one place."
    _td = _dt.date.today()
    wn = [n for n in sorted(news.NEWS, key=lambda n: n["date"], reverse=True) if (_td - _dt.date.fromisoformat(n["date"])).days <= 7]
    wn = wn or sorted(news.NEWS, key=lambda n: n["date"], reverse=True)[:6]
    import deadlines as _dl
    up = [d for d in sorted(_dl.DEADLINES, key=lambda d: d["date"]) if 0 <= (_dt.date.fromisoformat(d["date"]) - _td).days <= 21]
    uph = "".join(f'<li><b>{_dt.date.fromisoformat(d["date"]).day}/{_dt.date.fromisoformat(d["date"]).month}</b> – <a href="khabar/{d["news"]}.html">{e(d[lang][0])}</a></li>' for d in up)
    wbody = (f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(wk)}</nav><h1>🗞️ {e(wk)}</h1><p class="lead">{wsub}</p>'
             + (f'<h2>⏰ {"अगले 3 हफ़्ते की अंतिम तारीख़ें" if lang=="hi" else "Deadlines in the next 3 weeks"}</h2><ul>{uph}</ul><p><a class="btn" href="deadlines.html">{"सभी तारीख़ें" if lang=="hi" else "All deadlines"}</a></p>' if up else "")
             + f'<h2>📰 {"ताज़ा खबरें" if lang=="hi" else "Latest news"}</h2><div class="grid">{"".join(ncard(n,"") for n in wn)}</div>{wabox(lang)}')
    p = "weekly.html"; reg(p)
    page(lang, p, f"{wk} | {SN}", wsub, wbody, "")

    # ---------- Upcoming deadlines ----------
    import deadlines
    today = datetime.date.today()
    dh = "आने वाली अंतिम तारीख़ें" if lang=="hi" else "Upcoming Deadlines"
    dsub = "खबरों में छपी योजनाओं की अंतिम तारीख़ें, एक जगह। तारीख़ बदल सकती है, आवेदन से पहले आधिकारिक पोर्टल से पक्का करें।" if lang=="hi" else "Last dates reported in our news posts, in one place. Dates can change; confirm on the official portal before applying."
    dm = {"hi":["जनवरी","फ़रवरी","मार्च","अप्रैल","मई","जून","जुलाई","अगस्त","सितंबर","अक्टूबर","नवंबर","दिसंबर"],"en":["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]}[lang]
    rows = ""; shown = 0
    for d in sorted(deadlines.DEADLINES, key=lambda x: x["date"]):
        dd = datetime.date.fromisoformat(d["date"])
        if dd < today: continue
        shown += 1; ti, no = d[lang]; left = (dd - today).days
        lbl = (f"{left} दिन बचे" if lang=="hi" else f"{left} days left") if left > 0 else ("आज आख़िरी दिन" if lang=="hi" else "Last day today")
        rows += (f'<div class="card dl"><div class="dld"><b>{dd.day}</b><span>{dm[dd.month-1]} {dd.year}</span></div><div><h3>{e(ti)}</h3><p>{e(no)}</p>'
                 f'<p class="dlm"><span class="dlleft" data-d="{d["date"]}">{lbl}</span> · <a href="khabar/{d["news"]}.html">{"पूरी खबर" if lang=="hi" else "Full story"}</a>' + (f' · <a href="yojana/{d["related"]}.html">{"योजना पेज" if lang=="hi" else "Scheme page"}</a>' if d["related"] else "") + '</p></div></div>')
    if not shown: rows = f'<p>{"अभी कोई पक्की तारीख़ दर्ज नहीं है। रोज़ की खबरों में नई तारीख़ें जुड़ती हैं।" if lang=="hi" else "No confirmed dates listed right now. New dates are added with the daily news."}</p>'
    js = ("<script>document.querySelectorAll('.dlleft').forEach(function(s){var n=Math.round((Date.parse(s.dataset.d+'T00:00:00Z')-Date.parse(new Date(Date.now()+19800000).toISOString().slice(0,10)+'T00:00:00Z'))/864e5);"
          "if(n<0){s.closest('.dl').style.display='none';return}"
          "s.textContent=n>0?(n+(document.documentElement.lang=='hi'?' दिन बचे':' days left')):(document.documentElement.lang=='hi'?'आज आख़िरी दिन':'Last day today')})</script>")
    p = "deadlines.html"; reg(p)
    page(lang, p, f"{dh} | {SN}", dsub, f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(dh)}</nav><h1><img class="h1i" src="/img/nav-dates.svg" width="40" height="40" alt=""> {e(dh)}</h1><p class="lead">{dsub}</p><div class="dlist">{rows}</div>{js}<p><a class="btn" href="khabar/index.html">📰 {"सभी खबरें" if lang=="hi" else "All news"}</a></p>{wabox(lang)}', "")

    # ---------- Trust page + checklist ----------
    H = lang=="hi"
    vh = "हम जानकारी कैसे जाँचते हैं" if H else "How We Verify Information"
    vd = "Asha Yojana पर हर योजना की जानकारी कैसे जुटाई, जाँची और अपडेट की जाती है।" if H else "How information on every Asha Yojana page is gathered, checked and updated."
    vsec = ([("हम क्या करते हैं",["हर योजना के लिए पहले आधिकारिक पोर्टल, मंत्रालय/विभाग के पेज और PIB जैसे सरकारी स्रोत देखे जाते हैं।","जहाँ सरकारी साइट खुल नहीं पाती, वहाँ कम से कम दो भरोसेमंद स्रोत (जैसे Vikaspedia, myScheme, बड़े अख़बार) मिलाए जाते हैं।","हर पेज पर 'आख़िरी जाँच' की तारीख लिखी होती है और रकम, तारीख या नियम बदलने पर पेज अपडेट किया जाता है।","हम खबरें और जानकारी अपने शब्दों में लिखते हैं, किसी साइट की नकल नहीं करते।"]),
      ("जो पक्का नहीं होता, उसका क्या",["जो बात हम पक्की नहीं कर पाते, उसे 'रिपोर्टों के अनुसार' लिखकर बताते हैं या छोड़ देते हैं।","हेल्पलाइन नंबर, रकम और आख़िरी तारीख हम अंदाज़े से नहीं लिखते।","आवेदन से पहले आधिकारिक पोर्टल पर पुष्टि करने की सलाह हर पेज पर दी जाती है।"]),
      ("हमारी पहचान",["Asha Yojana एक स्वतंत्र जानकारी वेबसाइट है, सरकारी वेबसाइट या किसी विभाग का हिस्सा नहीं।","हम आवेदन के लिए कोई फीस नहीं लेते और न ही आपसे आधार, OTP या बैंक की जानकारी माँगते हैं।","साइट पर Google के विज्ञापन दिख सकते हैं; इनसे साइट का खर्च निकलता है और इससे जानकारी पर कोई असर नहीं पड़ता।"]),
      ("गलती दिखे तो",["किसी भी पेज पर गलत या पुरानी जानकारी दिखे तो हमें बताइए। हम जाँचकर जल्दी सुधारते हैं।"])]
      if H else
      [("What we do",["For every scheme we first look at the official portal, the ministry/department page and government sources such as PIB.","Where an official site does not open, we cross-check at least two reliable sources (such as Vikaspedia, myScheme, major newspapers).","Every page shows a 'Last checked' date, and pages are updated when amounts, dates or rules change.","We write news and information in our own words and do not copy other sites."]),
      ("What we cannot confirm",["Anything we cannot confirm is written as 'as per reports' or left out.","We do not guess helpline numbers, amounts or last dates.","Every page advises you to confirm on the official portal before applying."]),
      ("Who we are",["Asha Yojana is an independent information website, not a government site or part of any department.","We do not charge any fee for applications and never ask for your Aadhaar, OTP or bank details.","Google ads may appear on the site; they pay for running it and do not affect the information."]),
      ("If you spot a mistake",["If any page has wrong or outdated information, tell us. We check and fix it quickly."])])
    vb = "".join(f"<h2>{e(a)}</h2><ul>{''.join(f'<li>{e(x)}</li>' for x in b)}</ul>" for a,b in vsec)
    rep = f'mailto:{CONTACT_EMAIL}?subject=' + ("गलती बताएँ" if H else "Report a mistake")
    if FORM_URL: vb += f'<p><a class="btn" href="{FORM_URL}" target="_blank" rel="noopener">✉️ {"गलती बताएँ" if H else "Report a mistake"}</a></p>'
    else: vb += f'<p><a class="btn" href="{rep}">✉️ {"गलती बताएँ" if H else "Report a mistake"}</a> <a class="btn" href="{_gm("गलती बताएँ" if H else "Report a mistake")}" target="_blank" rel="noopener">Gmail</a></p>'
    p = "how-we-verify.html"; reg(p)
    page(lang, p, f"{vh} | {SN}", vd, f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(vh)}</nav><article class="static"><h1>🔍 {e(vh)}</h1><p class="lead">{vd}</p>{vb}</article>{wabox(lang)}', "")
    ck_t = "दस्तावेज़ चेकलिस्ट (प्रिंट/शेयर)" if H else "Document Checklist (print / share)"
    ck_d = "अपनी योजना चुनें और ज़रूरी दस्तावेज़ व आवेदन के स्टेप एक पेज पर पाएँ, प्रिंट करें या WhatsApp पर भेजें।" if H else "Pick your scheme and get the documents and application steps on one page. Print it or send it on WhatsApp."
    ckd = [{"n":view(y0,lang)["name"],"s":y0["slug"],"g":(sname(y0["state"],lang) if y0.get("state") else t["central"]),"d":view(y0,lang)["docs"],"st":view(y0,lang)["steps"]} for y0 in Y]
    ckd.sort(key=lambda x:(x["g"],x["n"]))
    L_ = dict(pick="— योजना चुनें —",docs="ज़रूरी दस्तावेज़",steps="आवेदन के स्टेप",pr="🖨️ प्रिंट करें",wa="WhatsApp पर भेजें",full="पूरी जानकारी पढ़ें",site="ashayojana.com") if H else dict(pick="— Choose a scheme —",docs="Documents needed",steps="Application steps",pr="🖨️ Print",wa="Send on WhatsApp",full="Read full details",site="ashayojana.com")
    ckb = (f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(ck_t)}</nav><h1>📝 {e(ck_t)}</h1><p class="lead">{ck_d}</p>'
      f'<select id="cs" class="search" style="max-width:520px"></select><div id="cr" style="margin-top:14px"></div>'
      f'<p class="note">⚠️ {t["warn"]}</p>'
      '<script>const C='+json.dumps(ckd,ensure_ascii=False)+',L='+json.dumps(L_,ensure_ascii=False)+',P="yojana/";'
      'const cs=document.getElementById("cs"),cr=document.getElementById("cr");let g="",h=\'<option value="">\'+L.pick+"</option>";'
      'C.forEach((c,i)=>{if(c.g!==g){if(g)h+="</optgroup>";h+=\'<optgroup label="\'+c.g+\'">\';g=c.g}h+=\'<option value="\'+i+\'">\'+c.n+"</option>"});cs.innerHTML=h+"</optgroup>";'
      'function esc(x){return x.replace(/&/g,"&amp;").replace(/</g,"&lt;")}'
      'function show(){const v=cs.value;if(v===""){cr.innerHTML="";return}const c=C[v];'
      'const t=c.n+"\\n\\n"+L.docs+":\\n"+c.d.map(x=>"☐ "+x).join("\\n")+"\\n\\n"+L.steps+":\\n"+c.st.map((x,i)=>(i+1)+". "+x).join("\\n")+"\\n\\n"+location.origin+(location.pathname.indexOf("/en/")===0?"/en/":"/")+P+c.s+".html";'
      'cr.innerHTML=\'<div class="ckp"><h2>\'+esc(c.n)+"</h2><h3>"+L.docs+"</h3><ul class=ckl>"+c.d.map(x=>"<li>☐ "+esc(x)+"</li>").join("")+"</ul><h3>"+L.steps+"</h3><ol>"+c.st.map(x=>"<li>"+esc(x)+"</li>").join("")+\'</ol><p class="ckf">\'+L.site+"</p></div>"'
      '+\'<p class="noprint"><button class="btn" onclick="window.print()">\'+L.pr+\'</button> <a class="btn" target="_blank" rel="noopener" href="https://wa.me/?text=\'+encodeURIComponent(t)+\'">\'+L.wa+\'</a> <a class="btn" href="\'+P+c.s+\'.html">\'+L.full+" →</a></p>"}'
      'cs.addEventListener("change",show)</script>')
    p = "checklist.html"; reg(p)
    page(lang, p, f"{ck_t} | {SN}", ck_d, ckb, "")

    # ---------- Hubs: kist tracker, official portals, glossary (hubs.py) ----------
    import hubs
    H = lang=="hi"
    for _p, _hi, _en, _ic, _fn in (
        ("kist.html", "किस्त ट्रैकर: ताज़ा और अगली किस्त", "Instalment Tracker: Latest and Next Instalment", "💰", lambda: hubs.kist_body(lang, t, e, Y, view)),
        ("portals.html", "सरकारी योजनाओं के आधिकारिक पोर्टल", "Official Portals of Government Schemes", "🌐", lambda: hubs.portals_body(lang, t, e, Y, view, sname, STATES)),
        ("glossary.html", "योजनाओं के छोटे नामों का मतलब (Full Form)", "Scheme Abbreviations: Full Forms and Meanings", "🔤", lambda: hubs.glossary_body(lang, t, e, Y, view))):
        _ti = _hi if H else _en; _lead, _bd = _fn()
        reg(_p)
        page(lang, _p, f"{_ti} | {SN}", _lead, f'<nav class="bc"><a href="index.html">{t["home"]}</a> › {e(_ti)}</nav><h1>{_ic} {e(_ti)}</h1><p class="lead">{e(_lead)}</p>{_bd}{adslot(t)}{wabox(lang)}', "")

    # ---------- Static pages ----------
    mod = static_hi if lang=="hi" else static_en
    for k,(tt,b) in mod.get(SN, UPD[lang], CONTACT_EMAIL, e).items():
        reg(f"{k}.html")
        page(lang, f"{k}.html", f"{tt} | {SN}", f"{tt} – {SN}", f'<article class="static">{b}</article>', "")

build("hi"); build("en")
page("hi", "404.html", f"पेज नहीं मिला | {SITE_NAME}", "पेज नहीं मिला", '<article class="static"><h1>पेज नहीं मिला 🙏</h1><p>यह पेज मौजूद नहीं है। <a href="index.html">होम पेज</a> पर जाएँ।</p><p>Page not found. Go to the <a href="en/index.html">English home page</a>.</p></article>', noindex=True, alt=False)

# ---------- merged khabar posts -> redirect pages (prune.py, 27 Dec 2026) ----------
for _slug, _tgt in prune.MERGED.items():
    for _pf in ("", "en/"):
        _to = f"{SITE_URL}/{_pf}{_tgt}"
        _fp = os.path.join(OUT, _pf + "khabar", _slug + ".html"); os.makedirs(os.path.dirname(_fp), exist_ok=True)
        open(_fp, "w", encoding="utf-8").write(
            f'<!doctype html><html lang="{"en" if _pf else "hi"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<link rel="canonical" href="{_to}"><meta http-equiv="refresh" content="0; url={_to}">'
            f'<title>{"Moved" if _pf else "यह खबर अब यहाँ है"} | {SITE_NAME_EN if _pf else SITE_NAME}</title><script>location.replace("{_to}")</script></head>'
            f'<body><p><a href="{_to}">{"This update has moved here" if _pf else "यह खबर अब यहाँ है"}</a></p></body></html>')

# ---------- short share links (shortlinks.py) ----------
import shortlinks, re as _re
for _ch, (_src, _med) in shortlinks.CHANNELS.items():
    for _code, _path in shortlinks.LINKS.items():
        _ms = re.match(r"(en/)?khabar/([^/]+)\.html$", _path or "")
        if _ms and _ms.group(2) in prune.MERGED: _path = (_ms.group(1) or "") + prune.MERGED[_ms.group(2)]  # follow merges
        _page = open(os.path.join(OUT, _path or "index.html"), encoding="utf-8").read()
        _og = "".join(_re.findall(r'<meta (?:property="og:(?:title|description|image|image:width|image:height|image:type|type|site_name)"|name="twitter:card")[^>]*>', _page))
        _title = _re.search(r"<title>.*?</title>", _page, _re.S).group(0)
        _to = f"{SITE_URL}/{_path}?utm_source={_src}&utm_medium={_med}&utm_campaign=daily"
        _short = f"{SITE_URL}/{_ch}/{_code + '/' if _code else ''}"
        _d = os.path.join(OUT, _ch, _code); os.makedirs(_d, exist_ok=True)
        open(os.path.join(_d, "index.html"), "w", encoding="utf-8").write(
            f'<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="robots" content="noindex">{_title}<meta property="og:url" content="{_short}">{_og}'
            f'<script>location.replace("{_to}")</script></head><body><p><a href="{_to.replace("&", "&amp;")}">आगे बढ़ें / Continue</a></p></body></html>')

# ---------- sitemap, robots, ads.txt ----------
if not PH:
    def alts(u):
        hi, en_ = (u[3:], u) if u.startswith("en/") else (u, "en/"+u)
        return f'<xhtml:link rel="alternate" hreflang="hi" href="{SITE_URL}/{hi}"/><xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/{en_}"/>'
    open(OUT+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'+"".join(f"<url><loc>{SITE_URL}/{u}</loc><lastmod>{SMOD.get(u) or PD.get("page/"+u, {}).get("mod", TODAY)}</lastmod>{alts(u)}</url>" for u in URLS)+"</urlset>")
open(OUT+"/robots.txt","w").write("User-agent: *\nAllow: /\n"+("" if PH else f"Sitemap: {SITE_URL}/sitemap.xml\n"))
if ADSENSE_PUB: open(OUT+"/ads.txt","w").write(f"google.com, {ADSENSE_PUB.replace('ca-','')}, DIRECT, f08c47fec0942fa0\n")
open(OUT+"/.nojekyll","w").write("")
if not PH: open(OUT+"/CNAME","w").write(SITE_URL.replace("https://",""))
json.dump(PD, open("pagedates.json", "w", encoding="utf-8"), indent=0, sort_keys=True, ensure_ascii=False)
print("built", len(URLS), "pages")

# ---------- image cache-busting (owner request 26 Dec 2026) ----------
# every /img/ URL in the HTML gets ?v=<content hash>, so a replaced photo (same file name) shows at once instead of a cached old copy
_IMGV = {}
def _imgv(m):
    u = m.group(1); rel = u.split("/img/", 1)[1]
    fp = os.path.join(OUT, "img", rel)
    if fp not in _IMGV:
        _IMGV[fp] = hashlib.md5(open(fp, "rb").read()).hexdigest()[:8] if os.path.isfile(fp) else ""
    return u + ("?v=" + _IMGV[fp] if _IMGV[fp] else "")
_IMGRE = _re.compile(r'((?:https://ashayojana\.com)?/img/[A-Za-z0-9_./%-]+\.(?:jpg|jpeg|webp|png|svg|gif))(?![?\w.])')
_nv = 0
for _dp, _dn, _fn in os.walk(OUT):
    for _f in _fn:
        if not _f.endswith(".html"): continue
        _fp2 = os.path.join(_dp, _f); _h = open(_fp2, encoding="utf-8").read(); _h2 = _IMGRE.sub(_imgv, _h)
        if _h2 != _h: open(_fp2, "w", encoding="utf-8").write(_h2); _nv += 1
print("img versions:", _nv, "pages")

# GitHub runs schedules only from the default branch (main), so ship the workflow inside site/ too
shutil.copytree(".github", "site/.github", dirs_exist_ok=True)
