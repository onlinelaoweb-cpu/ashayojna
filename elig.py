# -*- coding: utf-8 -*-
# Eligibility rules for the scheme checker (find.html), 27 Dec 2026 (owner approved AdSense plan).
# Taken ONLY from each scheme page's own eligibility / not-eligible lines; null = condition not stated or unclear -> never used to exclude.
# age: [min, max] years of the person applying (null when a parent applies for a child)  g: "f"/"m" only-women/only-men
# inc: max yearly family income in rupees  occ: any of farmer, student, business, worker, salaried, unemployed
# caste: any of sc, st, obc, ews, minority, general  need: bpl, disability, widow, girl_child, pregnant, senior
# closed: True = not open to new applicants (hidden from results).
# agq: [lo, hi] = ages shown as "?" instead of hidden (unclear edge, e.g. PMMVY 18y7m).
# tg: True = page says transgender persons are covered (g:"f" rules then show a tick for "other/transgender"). alt: [{"g":"f"},{"caste":[..]}] = either/or conditions.
# need girl_q = daughter born on/after a cut-off date (Lek Ladki, Vahali Dikri): any daughter tick gives "?" (age cannot be told). need girl_young = daughter under ~10 (Sukanya, Lek Ladki, Vahali Dikri, JK Ladli Beti); girl_child = any daughter under 18.
# CONVENTION: inc = the ceiling stated on the page (inclusive); a family whose income bucket starts exactly at that number is shown as "?".
# DAILY ROUTINE: when you add a scheme, add its line here from the page's verified eligibility (missing slug = treated as open to all).
null, true, false = None, True, False
ELIG = {
    "pm-kisan-samman-nidhi": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Farmer family owning cultivable land in own name; taxpayers excluded.
    "ayushman-bharat-pmjay": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # SECC/state list based, no income ceiling; everyone 70+ eligible. Several routes.
    "pm-ujjwala-yojana": {"age": [18, null], "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Woman 18+, poor family; categories vary (SECC, SC/ST, AAY, deprivation declaration).
    "sukanya-samriddhi-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["girl_young"]},  # Account for a girl below 10, opened by parent/guardian.
    "pm-surya-ghar-muft-bijli-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Own house with suitable roof and electricity connection; no income limit.
    "pm-mudra-yojana": {"age": [18, null], "g": null, "inc": null, "occ": ["business"], "caste": null, "need": []},  # Non-farm income business; 'generally aged 18 to 65' (hedged upper limit).
    "pm-jan-dhan-yojana": {"age": [10, null], "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Any Indian citizen above 10 years without a basic account.
    "pm-jeevan-jyoti-bima-yojana": {"age": [18, 50], "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Age 18 to 50 with savings account.
    "pm-suraksha-bima-yojana": {"age": [18, 70], "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Age 18 to 70 with savings account.
    "atal-pension-yojana": {"age": [18, 40], "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Age 18 to 40; income taxpayers cannot join.
    "kisan-credit-card": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Owner/tenant farmers, sharecroppers, animal husbandry and fisheries farmers.
    "pm-awas-yojana-gramin": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Selection from SECC list or Awaas+ survey; exclusions listed, no single income cap.
    "pm-awas-yojana-urban-2": {"age": null, "g": null, "inc": 900000, "occ": null, "caste": null, "need": []},  # Income EWS up to 3 lakh, LIG 3-6, MIG 6-9 lakh; no pucca house.
    "pm-vishwakarma-yojana": {"age": [18, null], "g": null, "inc": null, "occ": ["business", "worker"], "caste": null, "need": []},  # Aged 18+, self-employed in one of 18 traditional trades, unorganised sector.
    "pm-svanidhi-yojana": {"age": [18, null], "g": null, "inc": null, "occ": ["business", "worker"], "caste": null, "need": []},  # Aged 18+ urban street vendors with vending certificate/ID.
    "pm-fasal-bima-yojana": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Farmers growing notified crops, owners and tenants/sharecroppers.
    "pm-matru-vandana-yojana": {"age": [19, 54], "agq": [18, 18], "g": "f", "inc": null, "occ": null, "caste": null, "need": ["pregnant"]},  # Pregnant/breastfeeding woman, 18y7m to under 55; one of many categories (no single income cap).
    "e-shram-card": {"age": [16, null], "g": null, "inc": null, "occ": ["worker"], "caste": null, "need": []},  # Unorganised worker aged 16+, not taxpayer, not EPFO/ESIC member.
    "pm-garib-kalyan-anna-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["bpl"]},  # Only PHH and AAY ration card holders under NFSA.
    "up-kanya-sumangala-yojana": {"age": null, "g": null, "inc": 300000, "occ": null, "caste": null, "need": ["girl_child"]},  # UP daughters, family income below 3 lakh; max 2 children per family.
    "up-pension-yojana-sspy": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Separate routes: old age 60+, widow/destitute woman, disability 40%+.
    "up-scholarship": {"age": null, "g": null, "inc": null, "occ": ["student"], "caste": null, "need": []},  # Class 9 to PG students; income limit roughly 2-2.5 lakh by category (sources differ). (income left open: sources disagree)
    "up-samuhik-vivah-yojana": {"age": null, "g": null, "inc": 300000, "occ": null, "caste": null, "need": []},  # Bride's family income up to 3 lakh; bride 18+, groom 21+; parent may apply.
    "up-cm-yuva-yojana": {"age": [21, 40], "g": null, "inc": null, "occ": ["business"], "caste": null, "need": []},  # Aged 21 to 40, class 8 pass plus skill training; business loan.
    "bihar-mahila-rozgar-yojana": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Women of Bihar, one per family, mainly JEEViKA SHG members; other conditions unclear.
    "bihar-kanya-utthan-yojana": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Bihar girl who passed Inter (unmarried) or graduation.
    "bihar-student-credit-card-yojana": {"age": [null, 25], "g": null, "inc": null, "occ": ["student"], "caste": null, "need": []},  # Class 12 pass from Bihar, admitted to higher education, age not above 25.
    "bihar-samajik-suraksha-pension-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Separate routes: elderly 60+, widow, disabled.
    "bihar-125-unit-free-bijli-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # All household electricity consumers of Bihar.
    "bihar-nishchay-swayam-sahayata-bhatta": {"age": [20, 25], "g": null, "inc": null, "occ": ["unemployed"], "caste": null, "need": []},  # Aged 20-25, 12th pass or graduate, not in any job or self-employed.
    "mp-ladli-behna-yojana": {"age": null, "g": "f", "inc": 250000, "occ": null, "caste": null, "need": [], "closed": True},  # Woman, family income up to 2.5 lakh; age hedged ('generally 23-60'); registrations closed.
    "mp-ladli-laxmi-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["girl_child"]},  # Girl born on/after 1 Jan 2006; parents not income tax payers; up to two daughters.
    "mp-mukhyamantri-kisan-kalyan-yojana": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Landholding farmers eligible for PM Kisan.
    "mp-samajik-suraksha-pension-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Separate routes: elderly 60+ destitute, widows 18+, unmarried women 50+, disability 40%+.
    "rajasthan-maa-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Any Jan Aadhaar family; free for NFSA/SECC etc., others pay ₹850.
    "rajasthan-450-gas-cylinder-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["bpl"]},  # Ujjwala beneficiaries, BPL or NFSA families only.
    "rajasthan-palanhar-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Children of orphan/widow/disabled-parent categories; income limit 1.2 lakh 'as reported', orphans may be exempt.
    "rajasthan-rajshri-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["girl_child"]},  # Girl already eligible under Rajshri; not for newborns (see Lado Protsahan).
    "mp-mukhyamantri-kanya-vivah-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["bpl"]},  # Family is BPL verified on BPL portal; bride 18+, groom 21+.
    "mp-mukhyamantri-yuva-udyami-yojana": {"age": [18, 45], "g": null, "inc": 1200000, "occ": ["business"], "caste": null, "need": [], "closed": true},  # Aged 18-45, class 8 pass, family income not above 12 lakh; scheme replaced.
    "rajasthan-social-security-pension": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Separate routes: old age, single woman 18+, disability 40%+; income limits per private guides.
    "rajasthan-shri-annapurna-rasoi-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # No application or card needed; anyone can buy a token.
    "rajasthan-kalibai-bheel-scooty-yojana": {"age": null, "g": "f", "inc": 250000, "occ": ["student"], "caste": null, "need": []},  # Girl in regular UG course; family income up to 2.5 lakh; categories unclear
    "maharashtra-ladki-bahin-yojana": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Woman resident; age 21-65 and 2.5 lakh limit only 'as per Outlook', confirm
    "maharashtra-majhi-kanya-bhagyashree-yojana": {"age": null, "g": null, "inc": 750000, "occ": null, "caste": null, "need": ["girl_child"], "closed": true},  # Closed to new applicants (replaced by Lek Ladki); old income limit 7.5 lakh
    "maharashtra-namo-shetkari-mahasanman-nidhi": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Maharashtra farmers who are PM Kisan beneficiaries
    "maharashtra-mjpjay": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Covers all families since July 2024, any ration card or domicile
    "gujarat-vahali-dikri-yojana": {"age": null, "g": null, "inc": 200000, "occ": null, "caste": null, "need": ["girl_q"]},  # Girl born on/after 2 Aug 2019; couple income 2 lakh or less
    "gujarat-ma-yojana-pmjay": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # BPL/SECC or income limit (private sources) or listed workers: several routes
    "gujarat-kunvarbai-nu-mameru-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": ["sc", "obc", "ews"], "need": []},  # Daughter's marriage, SC/SEBC/EWS families; 6 lakh limit only per private sources
    "delhi-laxmi-yojana": {"age": [21, 60], "g": "f", "inc": 250000, "occ": null, "caste": null, "need": []},  # Women aged 21-60, family income up to 2.5 lakh
    "delhi-lakhpati-bitiya-yojana": {"age": null, "g": null, "inc": 120000, "occ": null, "caste": null, "need": ["girl_child"]},  # Girl born in Delhi; family income not above 1.20 lakh; max two girls
    "delhi-old-age-pension-yojana": {"age": [60, null], "g": null, "inc": 100000, "occ": null, "caste": null, "need": ["senior"]},  # Age 60+; applicant and spouse income below 1 lakh
    "ayushman-vay-vandana-yojana": {"age": [70, null], "g": null, "inc": null, "occ": null, "caste": null, "need": ["senior"]},  # Age 70 or above; no income limit (PIB)
    "pmegp-yojana": {"age": [18, null], "g": null, "inc": null, "occ": ["business"], "caste": null, "need": []},  # Minimum age 18, new projects only, no income limit stated
    "pm-shram-yogi-maandhan-yojana": {"age": [18, 40], "g": null, "inc": 180000, "occ": ["worker"], "caste": null, "need": []},  # Unorganised worker, entry age 18-40, monthly income up to 15,000
    "pm-internship-scheme": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Age 18-25 and income limits only 'as per reports'/single source; rules changing
    "pm-kusum-yojana": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Farmers with clear land title and working well/borewell
    "nps-vatsalya-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Account for children below 18, opened by parent/guardian
    "haryana-lado-lakshmi-yojana": {"age": [23, null], "g": "f", "inc": 180000, "occ": null, "caste": null, "need": []},  # Women 23+; income 1 lakh, 1.80 lakh for new categories/second phase
    "haryana-old-age-samman-allowance": {"age": [60, null], "g": null, "inc": 300000, "occ": null, "caste": null, "need": ["senior"]},  # Age 60+; income with spouse not above 3 lakh
    "karnataka-gruha-lakshmi-yojana": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Woman head of family; BPL condition only in PTI report, not confirmed
    "karnataka-gruha-jyothi-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Any domestic electricity connection, one per Aadhaar
    "karnataka-shakti-yojana": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Free bus travel for women in Karnataka
    "westbengal-annapurna-bhandar-yojana": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Permanent resident woman; age 25-60 only as per news reports; income unclear
    "westbengal-ayushman-bharat-swasthya-sathi": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # PM-JAY families, all 70+, others under state scheme
    "tamilnadu-magalir-urimai-thogai": {"age": [21, null], "g": "f", "inc": 250000, "occ": null, "caste": null, "need": []},  # Woman 21+, family head; family income below 2.5 lakh (old rules)
    "ap-ntr-bharosa-pension": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Several categories (old age, widow, disability); income limit only as per reports
    "ap-annadata-sukhibhava": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # AP farmer family with verified land record; no income limit found
    "arunachal-cmaay": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # APST families, non-APST in 3 districts, state employees: several routes
    "assam-orunodoi": {"age": null, "g": "f", "inc": 200000, "occ": null, "caste": null, "need": []},  # Woman of eligible family; household income below 2 lakh
    "chhattisgarh-mahtari-vandan": {"age": [21, null], "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Married women 21+ (widowed/divorced reportedly included); no income limit stated
    "chhattisgarh-krishak-unnati": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Farmers registered on farmer portal/AgriStack
    "goa-griha-aadhar": {"age": [18, null], "g": "f", "inc": 500000, "occ": null, "caste": null, "need": []},  # Married woman above 18 incl. widows; combined income up to 5 lakh
    "himachal-sukh-samman-nidhi": {"age": [18, 59], "g": "f", "inc": 200000, "occ": null, "caste": null, "need": []},  # Women; age 21-59 (Sep report) or 18-59 (April); income up to 2 lakh
    "jharkhand-maiyan-samman": {"age": [18, 50], "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Women 18-50; family needs Jharkhand ration card (category not clearly BPL)
    "jharkhand-sarvajan-pension": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Several routes: old age, widow/single woman, disability, HIV
    "kerala-welfare-pension": {"age": null, "g": null, "inc": 100000, "occ": null, "caste": null, "need": []},  # Several categories; family income not above 1 lakh
    "manipur-cmht": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # AAY, disability, widows, DC-certified poor, media: several routes
    "meghalaya-mhis": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # All residents except government employees; no income/age limit
    "mizoram-health-care": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # All Mizoram residents eligible in six categories
    "nagaland-cmhis": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Residents not under PM-JAY (GEN) or government employees (EP)
    "odisha-subhadra": {"age": [21, 60], "g": "f", "inc": 250000, "occ": null, "caste": null, "need": []},  # Women 21-60; NFSA/SFSS card or family income up to 2.5 lakh
    "odisha-cm-kisan": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Small/marginal farmers and landless agricultural households
    "punjab-sehat-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Punjab resident families; 'reports mention no income condition'.
    "punjab-free-electricity": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Any domestic PSPCL consumer within 300 units; no income/caste bar.
    "sikkim-social-security-pension": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["bpl"]},  # Several routes (old/widow/disabled) but all need 'BPL household with AAY/PHH card'.
    "telangana-rythu-bharosa": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # 'A Telangana farmer with cultivable land'.
    "telangana-aarogyasri": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # 'Mainly' white ration card; sources on BPL/₹5 lakh conflict, so left open.
    "tripura-social-pension": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Several routes; income ₹1 lakh vs ₹2 lakh per private sites, so null.
    "uttarakhand-atal-ayushman": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Families in scheme database; 'no income condition on any official page'.
    "uttarakhand-nanda-gaura": {"age": null, "g": null, "inc": 72000, "occ": null, "caste": null, "need": ["girl_child"]},  # Girl beneficiary, max two daughters; income up to ₹72,000 a year.
    "telangana-gruha-jyothi": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["bpl"]},  # 'White ration (Food Security) card' required; domestic connection.
    "telangana-mahalakshmi-free-bus": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": [], "tg": True},  # 'Women, girls and transgender persons' of Telangana.
    "telangana-indiramma-indlu": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["bpl"]},  # 'Low-income/economically weaker family', no pucca house; no income figure.
    "kerala-karunya-arogya-suraksha-padhathi": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["bpl"]},  # Families on 'SECC 2011 based list'; ₹3 lakh limit is for KBF, not KASP.
    "assam-nijut-moina-2": {"age": null, "g": "f", "inc": null, "occ": ["student"], "caste": null, "need": []},  # Girl students at govt institutions; 'Income limit (girls): None'.
    "lakhpati-didi-yojana": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # 'Rural woman who is a member of a DAY-NRLM self-help group'.
    "pm-kisan-maandhan-yojana": {"age": [18, 40], "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Small/marginal farmer up to 2 ha, 'age between 18 and 40'.
    "janani-suraksha-yojana": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": ["pregnant"]},  # Pregnant women; BPL/SC/ST only in HPS states, varies by state.
    "ap-deepam-2-free-gas-cylinders": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # AP ration-card family with domestic LPG connection; Aadhaar/e-KYC; name rule unconfirmed.
    "telangana-cheyutha-pension-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Category-based (widow, single woman, disabled, weaver, toddy tapper etc.); income limit and current open categories unconfirmed.
    "goa-dayanand-social-security-scheme": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Several routes; ₹1.5 lakh limit is individual, not family, income.
    "central-stand-up-india": {"age": [18, null], "g": null, "inc": null, "occ": ["business"], "caste": null, "need": [], "alt": [{"g": "f"}, {"caste": ["sc", "st"]}]},  # Women (any category) or SC/ST; new enterprise; 'above 18'.
    "central-ignoaps-old-age-pension": {"age": [60, null], "g": null, "inc": null, "occ": null, "caste": null, "need": ["bpl", "senior"]},  # 'Age 60 or above', 'from a BPL family'.
    "central-national-family-benefit-scheme": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["bpl"]},  # 'Family should be on the approved BPL list'; main earner died.
    "central-nikshay-poshan-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Every notified TB patient; 'no income or caste condition'.
    "himachal-sukh-shiksha": {"age": null, "g": null, "inc": 100000, "occ": null, "caste": null, "need": []},  # Child of widow/divorced/abandoned woman or disabled parent; income ₹1 lakh.
    "central-nmmss-scholarship": {"age": null, "g": null, "inc": 350000, "occ": ["student"], "caste": null, "need": []},  # Govt-school student; 'parental income not above ₹3,50,000'.
    "jk-ladli-beti": {"age": null, "g": null, "inc": 75000, "occ": null, "caste": null, "need": ["girl_young"]},  # Girl born on/after 1 Apr 2015; income 'below ₹75,000'.
    "jk-integrated-social-security-pension": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Several routes (old/widow/divorcee/disabled); rules unclear, so no single need.
    "ap-talliki-vandanam": {"age": null, "g": null, "inc": null, "occ": ["student"], "caste": null, "need": ["bpl"]},  # Child in Class 1-12, 'valid rice card'; income rule not re-confirmed.
    "punjab-mawan-dhiyan-satkar-yojana": {"age": [18, null], "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # 'A woman resident of Punjab aged 18 or above'.
    "delhi-ayushman-bharat-widow-disability-pensioners": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Widow OR disability pensioners (two routes), so no single need.
    "kerala-sthree-suraksha-pension": {"age": [35, 60], "g": "f", "inc": null, "occ": ["unemployed"], "caste": null, "need": ["bpl"], "closed": true},  # Woman 35-60, 'unemployed', AAY/PHH ration card; scheme on hold.
    "himachal-apna-parivar-sukhi-parivar-yojana": {"age": [18, 59], "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # 'Woman aged 18 to 59'; ₹75,000 ceiling only from one report.
    "central-pre-matric-scholarship-disabilities": {"age": null, "g": null, "inc": 250000, "occ": ["student"], "caste": null, "need": ["disability"]},  # Class 9-10, '40% or more disability', income ₹2.5 lakh.
    "karnataka-yuva-nidhi": {"age": null, "g": null, "inc": null, "occ": ["unemployed"], "caste": null, "need": []},  # Graduate/diploma 'still unemployed' 180 days; age limit not settled.
    "tamilnadu-pudhumai-penn": {"age": null, "g": "f", "inc": null, "occ": ["student"], "caste": null, "need": []},  # Govt-school girls in UG/ITI/diploma; boys under separate Tamil Pudhalvan.
    "central-pm-vidyalaxmi": {"age": null, "g": null, "inc": null, "occ": ["student"], "caste": null, "need": []},  # Merit admission to listed institution; ₹8 lakh limit only for subvention.
    "central-post-matric-scholarship-sc": {"age": null, "g": null, "inc": 250000, "occ": ["student"], "caste": ["sc"], "need": []},  # SC student post-Class 10; 'income not above ₹2.5 lakh'.
    "central-pm-poshan": {"age": null, "g": null, "inc": null, "occ": ["student"], "caste": null, "need": []},  # Child in Balvatika-Class 8, govt/aided school; no income limit.
    "central-namo-drone-didi": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # 'A rural women SHG linked to DAY-NRLM'; group, not individual.
    "central-pm-viksit-bharat-rozgar-yojana": {"age": null, "g": null, "inc": null, "occ": ["salaried"], "caste": null, "need": []},  # First EPF job from 1 Aug 2025; ₹1 lakh is monthly wage, not family income.
    "haryana-chirayu-ayushman-bharat": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Any PPP family, premium by income; 70+ go to Vay Vandana.
    "odisha-madhu-babu-pension-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Several routes (60+, widow, disabled, others), so no single need.
    "central-pm-dhan-dhaanya-krishi-yojana": {"age": null, "g": null, "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Farmers in 100 selected districts; underlying scheme rules apply.
    "central-pm-e-drive": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Any buyer of eligible e-2W/e-3W; no personal condition.
    "mizoram-bana-kaih-handholding-scheme": {"age": [18, 60], "g": null, "inc": null, "occ": ["farmer", "worker", "business"], "caste": null, "need": []},  # Age 18-60 for loans; for farmers, labourers, small entrepreneurs with livelihood project
    "central-pm-ajay": {"age": null, "g": null, "inc": null, "occ": null, "caste": ["sc"], "need": []},  # SC persons and SC-majority villages; ₹2.5 lakh only a priority
    "ppf-public-provident-fund": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Any resident Indian adult; guardian for a minor
    "scss-senior-citizen-savings-scheme": {"age": [50, null], "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # 60+, or retired 55-60, or retired defence 50+; several age routes
    "post-office-monthly-income-scheme": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Any Indian citizen adult; guardian for minor
    "nsc-national-savings-certificate": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Any adult, joint up to three; guardian for minor
    "kvp-kisan-vikas-patra": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Any adult Indian citizen; no farmer requirement despite name
    "ap-stree-shakti-free-bus": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": [], "tg": True},  # Girls, women and transgender persons in AP; men excluded
    "tamilnadu-tamil-pudhalvan": {"age": null, "g": "m", "inc": null, "occ": ["student"], "caste": null, "need": []},  # Male (and transgender) Tamil-medium govt-school students in higher education
    "central-divyangjan-swavalamban-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["disability"]},  # 40%+ disability with UDID; age varies by loan type
    "nagaland-cmlis": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Main earner of household, one per household; no other stated limit
    "sikkim-aama-sashaktikaran-yojana": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Permanent resident mothers; age/ration rules only on private portal
    "central-pmvvy-pradhan-mantri-vaya-vandana-yojana": {"age": [60, null], "g": null, "inc": null, "occ": null, "caste": null, "need": ["senior"], "closed": true},  # Entry age 60+; closed to new buyers since March 2023
    "manipur-we-women-empowerment-shg-scheme": {"age": [18, null], "g": "f", "inc": 300000, "occ": null, "caste": null, "need": []},  # SHG woman 18+; family income below ₹3 lakh a year
    "bihar-asha-incentive-hike-payment": {"age": null, "g": "f", "inc": null, "occ": ["worker"], "caste": null, "need": []},  # Only working ASHA/Mamta workers in Bihar
    "central-vb-g-ram-g": {"age": [18, null], "g": null, "inc": null, "occ": ["worker"], "caste": null, "need": []},  # Rural household adults willing to do unskilled manual work; job card
    "goa-cm-scholarship-portal-2026-27": {"age": null, "g": null, "inc": null, "occ": ["student"], "caste": null, "need": []},  # Student scholarships; caste/income rules differ by scheme
    "kerala-priyadarshini-free-bus": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": [], "tg": True},  # Women of all ages and transgender persons; men pay fare
    "maharashtra-mahila-shetkari-praman-patra": {"age": [18, null], "g": "f", "inc": null, "occ": ["farmer"], "caste": null, "need": []},  # Woman 18+ doing farming or allied work; no land needed
    "himachal-sukh-aashray-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": []},  # Orphans/semi-orphans up to 27, plus reported women/elderly routes; unclear
    "goa-laadli-laxmi-scheme": {"age": null, "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # Goa women (married 18-45) or orphan girls; income only private site
    "central-pm-matsya-sampada-yojana": {"age": null, "g": null, "inc": null, "occ": ["farmer", "business"], "caste": null, "need": []},  # Traditional fishers, fish farmers and fisheries entrepreneurs
    "uttarakhand-old-age-pension": {"age": [60, null], "g": null, "inc": 48000, "occ": null, "caste": null, "need": ["senior"]},  # 60+; income up to ₹4,000/month or BPL card
    "chhattisgarh-bhumihin-krishi-majdoor": {"age": null, "g": null, "inc": null, "occ": ["worker"], "caste": null, "need": []},  # Landless agricultural labourer and artisan families; no farm land
    "gujarat-namo-lakshmi-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["girl_child"]},  # Girls in Classes 9-12; ₹6 lakh limit only for some routes
    "central-pm-janman": {"age": null, "g": null, "inc": null, "occ": null, "caste": ["st"], "need": []},  # Only families of 75 listed PVTG tribal communities
    "central-pm-divyangjan-pension": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["bpl", "disability"]},  # BPL household member with 40%+ disability, from birth
    "punjab-ashirwad-scheme": {"age": null, "g": null, "inc": 32790, "occ": null, "caste": null, "need": ["girl_child"]},  # Daughter 18+ marriage; income ≤₹32,790; SC/BC/EWS/Christian or widow's daughter
    "maharashtra-sanjay-gandhi-niradhar-yojana": {"age": [null, 65], "g": null, "inc": 50000, "occ": null, "caste": null, "need": []},  # Several routes; BPL or ≤₹21,000 (disabled ₹50,000); under 65
    "jharkhand-savitribai-phule-kishori-samriddhi-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["girl_child"]},  # Girls in Classes 8-12 at govt/aided schools
    "maharashtra-lek-ladki-yojana": {"age": null, "g": null, "inc": 100000, "occ": null, "caste": null, "need": ["girl_q"]},  # Girl born on/after 1 Apr 2023; yellow/orange card; income ≤₹1 lakh
    "rajasthan-lado-protsahan-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["girl_child"]},  # Girl born in govt/JSY institution to Rajasthan resident mother
    "tamilnadu-cm-elderly-health-insurance": {"age": [70, null], "g": null, "inc": null, "occ": null, "caste": null, "need": ["senior"]},  # Aged 70+ on TN family card; no income ceiling
    "up-cm-kamal-yojana": {"age": [18, 60], "g": "f", "inc": null, "occ": null, "caste": null, "need": []},  # UP woman aged 18-60, one per family; taxpayers excluded
    "central-pm-usp-csss-scholarship": {"age": null, "g": null, "inc": 450000, "occ": ["student"], "caste": null, "need": []},  # College students above 80th percentile; family income up to ₹4.5 lakh
    "central-aicte-pragati-scholarship": {"age": null, "g": "f", "inc": 800000, "occ": ["student"], "caste": null, "need": []},  # Girls in AICTE degree/diploma; family income ≤₹8 lakh
    "central-aicte-saksham-scholarship": {"age": null, "g": null, "inc": 800000, "occ": ["student"], "caste": null, "need": ["disability"]},  # 40%+ disability, AICTE degree/diploma, income within ₹8 lakh
    "central-aicte-swanath-scholarship": {"age": null, "g": null, "inc": 800000, "occ": ["student"], "caste": null, "need": []},  # Orphans/Covid-affected/martyrs' wards in AICTE courses; income ≤₹8 lakh
    "central-pmss-capf-assam-rifles": {"age": null, "g": null, "inc": null, "occ": ["student"], "caste": null, "need": []},  # Wards/widows of CAPF/Assam Rifles personnel in first professional degree
    "himachal-mukhyamantri-kanyadan-yojana": {"age": null, "g": null, "inc": null, "occ": null, "caste": null, "need": ["girl_child"]},  # Daughter's wedding; ₹50,000 limit only 'as per reports', so null
    "central-shreshta-sc-residential-education": {"age": null, "g": null, "inc": 250000, "occ": ["student"], "caste": ["sc"], "need": [], "closed": true},  # SHRESHTA: NETS 2027 window closed 30 Nov 2026
    "central-top-class-education-sc": {"age": null, "g": null, "inc": 800000, "occ": ["student"], "caste": ["sc"], "need": []},  # SC student at notified institute; family income up to ₹8 lakh
    "tamilnadu-free-milch-cow-goat-scheme": {"age": [18, 60], "g": "f", "inc": 250000, "occ": null, "caste": null, "need": []},  # Rural woman 18-60, income ≤₹2.5 lakh; transgender too for cow
}
