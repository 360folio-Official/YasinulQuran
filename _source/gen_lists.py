"""Generate the Reports and Gallery page sources (English and Urdu) from the media inventory.
Run: python _source/gen_lists.py && python _source/build.py
"""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
photos = json.load(open(os.path.join(HERE, "photos.json")))

# (slug, English title, English sub, Urdu title, Urdu sub)
DOCS = [
    (("Progress &amp; activity reports", "What each year's donations delivered, reported by the trust"),
     ("پیش رفت اور سرگرمیوں کی رپورٹس", "ہر سال کے عطیات سے کیا کام ہوا، ٹرسٹ کی رپورٹ"), [
        ("pdf:progress-report-2026", "Progress report 2026", "Waqf Qurbani · PDF, 8 pages", "پیش رفت رپورٹ 2026", "وقف قربانی · پی ڈی ایف، 8 صفحات"),
        ("pdf:progress-report-2025", "Progress report 2025", "Waqf Qurbani · PDF, 10 pages", "پیش رفت رپورٹ 2025", "وقف قربانی · پی ڈی ایف، 10 صفحات"),
    ]),
    (("Audited accounts", "Independent audits by chartered accountants"),
     ("آڈٹ شدہ حسابات", "چارٹرڈ اکاؤنٹنٹس کا آزادانہ آڈٹ"), [
        ("pdf:audit-report-2025-26", "Audit report", "2025–26 · PDF, 6 pages", "آڈٹ رپورٹ", "26-2025 · پی ڈی ایف، 6 صفحات"),
        ("audit-report-2024-25-1-page-0001", "Audit report", "2024–25", "آڈٹ رپورٹ", "25-2024"),
        ("audit-report-2023-24-001", "Audit report", "2023–24", "آڈٹ رپورٹ", "24-2023"),
        ("image-000", "Audit report", "2022–23", "آڈٹ رپورٹ", "23-2022"),
        ("audit-report-2021-2022", "Audit report", "2021–22", "آڈٹ رپورٹ", "22-2021"),
        ("audit-report-2020-2021-01", "Audit report", "2020–21", "آڈٹ رپورٹ", "21-2020"),
        ("audit-report-2019-2020-page-no-01-01", "Audit report", "2019–20 · page 1", "آڈٹ رپورٹ", "20-2019 · صفحہ 1"),
        ("audit-report-2019-2020-page-no-02-01", "Audit report", "2019–20 · page 2", "آڈٹ رپورٹ", "20-2019 · صفحہ 2"),
        ("audit-report-2019-2020-page-no-3-01", "Audit report", "2019–20 · page 3", "آڈٹ رپورٹ", "20-2019 · صفحہ 3"),
        ("budget-yqwt-2024-2025", "Annual budget", "2024–25", "سالانہ بجٹ", "25-2024"),
    ]),
    (("Registration &amp; legal", "Trust deeds, registrations and certifications"),
     ("رجسٹریشن اور قانونی دستاویزات", "ٹرسٹ ڈیڈز، رجسٹریشن اور اسناد"), [
        ("sindh-charity-commission-certificate-1-page-0001", "Sindh Charity Commission", "Certificate", "سندھ چیریٹی کمیشن", "سرٹیفکیٹ"),
        ("certificate", "PCP certificate", "Pakistan Centre for Philanthropy", "پی سی پی سرٹیفکیٹ", "پاکستان سینٹر فار فلانتھراپی"),
        ("certificate-of-trust", "Certificate of Trust", "Registration", "سرٹیفکیٹ آف ٹرسٹ", "رجسٹریشن"),
        ("trust-deed-new", "Trust deed", "Current", "ٹرسٹ ڈیڈ", "موجودہ"),
        ("deed-1-01", "Deed", "Part 1", "ڈیڈ", "حصہ 1"),
        ("deed-2-01", "Deed", "Part 2", "ڈیڈ", "حصہ 2"),
        ("deed-3-01", "Deed", "Part 3", "ڈیڈ", "حصہ 3"),
        ("sanad1-1", "Sanad", "Certificate", "سند", "سرٹیفکیٹ"),
        ("bank-01", "Bank certificate", "Account confirmation", "بینک سرٹیفکیٹ", "اکاؤنٹ کی تصدیق"),
        ("office-deed", "Office deed", "Karachi head office", "دفتر کی ڈیڈ", "مرکزی دفتر کراچی"),
        ("@p63", "Renewal certificate", "Registration renewal", "تجدید سرٹیفکیٹ", "رجسٹریشن کی تجدید"),
    ]),
    (("Tax status", "Non-profit approval under clause 36(c), NTN 6571109"),
     ("ٹیکس کی حیثیت", "شق 36(c) کے تحت غیر منافع بخش منظوری، این ٹی این 6571109"), [
        ("pdf:tax-exemption-2026-27", "Tax exemption", "2026–27 · PDF", "ٹیکس استثنیٰ", "27-2026 · پی ڈی ایف"),
        ("tax-examption-of-2025-26-page-0001", "Tax exemption", "2025–26", "ٹیکس استثنیٰ", "26-2025"),
        ("tax-exemption-2022-2023", "Tax exemption", "2022–23", "ٹیکس استثنیٰ", "23-2022"),
        ("tax-exemption-2021-22", "Tax exemption", "2021–22", "ٹیکس استثنیٰ", "22-2021"),
        ("tax-collector-correspondence6571109-1", "Tax exemption", "2020–21", "ٹیکس استثنیٰ", "21-2020"),
        ("120-order-2021-2022", "Section 120 order", "2021–22", "دفعہ 120 آرڈر", "22-2021"),
        ("120-order-2020-21", "Section 120 order", "2020–21", "دفعہ 120 آرڈر", "21-2020"),
        ("order6571109-01", "Section 120 order", "2019–20", "دفعہ 120 آرڈر", "20-2019"),
        ("pdf:tax-return-2026", "Income tax return", "Tax year 2026 · PDF, 4 pages", "انکم ٹیکس ریٹرن", "ٹیکس سال 2026 · پی ڈی ایف، 4 صفحات"),
        ("tax-return-of-2023-24-order6571109-1-page-0001", "Final tax return", "2023–24", "حتمی ٹیکس ریٹرن", "24-2023"),
        ("tax-return-2024", "Final tax return", "2023–24", "حتمی ٹیکس ریٹرن", "24-2023"),
        ("2024-01-28-15-39-pdfcandy-com", "Final tax return", "2022–23", "حتمی ٹیکس ریٹرن", "23-2022"),
        ("taxpayer-registration-certificate", "Taxpayer registration", "FBR certificate", "ٹیکس دہندہ رجسٹریشن", "ایف بی آر سرٹیفکیٹ"),
    ]),
    (("Endorsements (Tasdeeq)", "Letters of endorsement from scholars and madaris"),
     ("تصدیقات", "علماء اور مدارس کی جانب سے تصدیق نامے"), [
        ("pdf:tasdeeq-mufti-gul-aziz", "Mufti Gul Aziz", "Mufti-e-Azam Chitral · PDF", "مفتی گل عزیز", "مفتیٔ اعظم چترال · پی ڈی ایف"),
        ("pdf:tasdeeq-maulana-faiz-muhammad", "Maulana Faiz Muhammad", "Madrasa Tadrees-ul-Quran wal-Sunnah, Drosh · PDF", "مولانا فیض محمد", "مدرسہ تدریس القرآن والسنۃ، دروش · پی ڈی ایف"),
        ("tadrees-ul-quran-tasdeeq", "Tadrees-ul-Quran", "Tasdeeq", "تدریس القرآن", "تصدیق"),
        ("pdf:tasdeeq-manba-ul-uloom", "Manba-ul-Uloom", "Tasdeeq · PDF", "منبع العلوم", "تصدیق · پی ڈی ایف"),
        ("pdf:tasdeeq-faiz-ul-uloom-kohistan", "Faiz-ul-Uloom, Kohistan", "Tasdeeq · PDF", "فیض العلوم، کوہستان", "تصدیق · پی ڈی ایف"),
        ("pdf:tasdeeq-anwar-al-madinah", "Anwar-al-Madinah", "Tasdeeq · PDF", "انوار المدینہ", "تصدیق · پی ڈی ایف"),
        ("tasdeeq-mufti-gul-aziz-2026", "Mufti Gul Aziz", "Khateeb, Jamia Masjid Maryam · 2026", "مفتی گل عزیز", "خطیب جامع مسجد مریم · 2026"),
        ("tasdeeq-darul-uloom-al-irfan-kesu", "Darul Uloom al-Irfan", "Kesu, Lower Chitral · 2026", "دارالعلوم العرفان", "کیسو، لوئر چترال · 2026"),
        ("pdf:tasdeeq-tadrees-ul-quran-drosh", "Madrasa Tadrees-ul-Quran wal-Sunnah", "Drosh, Chitral · PDF", "مدرسہ تدریس القرآن والسنۃ", "دروش، چترال · پی ڈی ایف"),
        ("pdf:tasdeeq-faiz-ul-uloom-kohistan-2025", "Faiz-ul-Uloom, Kohistan", "Qurbani letter · PDF, 2 pages", "فیض العلوم، کوہستان", "قربانی کا تصدیق نامہ · پی ڈی ایف، 2 صفحات"),
    ]),
]

T = {
    "en": {
        "home": "Home", "prefix": "",
        "rep_meta": "slug: reports/\ntitle: Transparency · Audits, Registration & Tax Exemption · Yaseen ul Quraan Welfare Trust\ndescription: Read every audit report (2019–2025), our Sindh Charity Commission and PCP certificates, trust deeds, tax exemption orders and endorsements. Yaseen ul Quraan Welfare Trust, NTN 6571109.",
        "rep_crumb": "Transparency", "rep_h1": ("Every rupee,", "on the record."),
        "rep_lede": "Founded in 1998 and registered in 2007 to provide free Islamic education and help every citizen of Pakistan. Here is everything we hold: audits, registrations, tax approvals and endorsements, published in full.",
        "rep_aside": ("Documents", "published on this page"), "all": "All", "filter_docs": "Filter documents",
        "brief_eyebrow": "Registration", "brief_h2": ("The trust, ", "in brief."),
        "brief": """        <p><strong>Yaseen ul Quraan Welfare Trust</strong>, Reg. No. 961/2007, re-registered under section 16 of the Sindh Trusts Act 2020 by the Directorate of Industries, Sindh (Karachi) on 9 December 2022, Registration No. KAR/EAST/090/2022.</p>
        <p>Approved as a non-profit organisation under sub-clause (c) of clause (36) of section 2 of the Income Tax Ordinance 2001, read with Rules 212 and 220 of the Income Tax Rules 2002. <strong>NTN 6571109.</strong></p>
        <p>Latest audit (2025–26): <strong>Ammar Junaid &amp; Co., Chartered Accountants</strong>. Tax consultant: Ahmed s/o Hamid Ahmed.</p>
        <p><a class="link-arrow" href="{{root}}about/#trustees">Meet the trustees <svg><use href="#i-arrow"/></svg></a></p>""",
        "gal_meta": "slug: gallery/\ntitle: Gallery · Masajid, Madaris, Qurbani & Tharparkar · Yaseen ul Quraan Welfare Trust\ndescription: Photographs from the field: masajid rising in Chitral, madaris, Waqf Qurbani in Chitral, Dir, Kohistan and Tharparkar and solar water wells in Tharparkar.",
        "gal_crumb": "Gallery", "gal_h1": ("From the field,", "unfiltered."),
        "gal_lede": "Taken by our volunteers and teams on the ground, from 2020 to today.",
        "gal_aside": ("Photographs", "and counting"), "filter_photos": "Filter photos",
        "labels": {"masajid": "Masajid", "madaris": "Madaris &amp; community", "qurbani": "Waqf Qurbani", "thar": "Tharparkar", "recognition": "Recognition"},
        "film": ("Film", "Seen ", "from above."),
        "films": [("Solar well, Tharparkar", "Drone footage"), ("Masjid dome, Chitral", "Drone footage"), ("Before Eid", "Waqf Qurbani")],
    },
    "ur": {
        "home": "سرورق", "prefix": "ur/",
        "rep_meta": "slug: reports/\ntitle: شفافیت · آڈٹ، رجسٹریشن اور ٹیکس استثنیٰ · یٰسین القرآن ویلفیئر ٹرسٹ\ndescription: ہر آڈٹ رپورٹ (2019 تا 2025)، سندھ چیریٹی کمیشن اور پی سی پی سرٹیفکیٹ، ٹرسٹ ڈیڈز، ٹیکس استثنیٰ کے احکامات اور تصدیقات پڑھیں۔ یٰسین القرآن ویلفیئر ٹرسٹ، این ٹی این 6571109۔",
        "rep_crumb": "شفافیت", "rep_h1": ("ہر روپیہ،", "ریکارڈ پر۔"),
        "rep_lede": "1998 میں قائم اور 2007 میں رجسٹرڈ، تاکہ مفت دینی تعلیم دی جائے اور پاکستان کے ہر شہری کی مدد ہو۔ ہمارے پاس موجود ہر دستاویز یہاں مکمل شائع ہے: آڈٹ، رجسٹریشن، ٹیکس منظوری اور تصدیقات۔",
        "rep_aside": ("دستاویزات", "اس صفحے پر شائع"), "all": "تمام", "filter_docs": "دستاویزات کی چھانٹی",
        "brief_eyebrow": "رجسٹریشن", "brief_h2": ("ٹرسٹ، ", "مختصراً۔"),
        "brief": """        <p><strong>یٰسین القرآن ویلفیئر ٹرسٹ</strong>، رجسٹریشن نمبر 961/2007، ڈائریکٹوریٹ آف انڈسٹریز سندھ (کراچی) کی جانب سے 9 دسمبر 2022 کو سندھ ٹرسٹس ایکٹ 2020 کی دفعہ 16 کے تحت دوبارہ رجسٹرڈ، رجسٹریشن نمبر KAR/EAST/090/2022۔</p>
        <p>انکم ٹیکس آرڈیننس 2001 کی دفعہ 2 کی شق (36) کی ذیلی شق (c)، اور انکم ٹیکس رولز 2002 کے قواعد 212 اور 220 کے تحت غیر منافع بخش ادارے کے طور پر منظور شدہ۔ <strong>این ٹی این 6571109۔</strong></p>
        <p>تازہ ترین آڈٹ (26-2025): <strong>عمار جنید اینڈ کمپنی، چارٹرڈ اکاؤنٹنٹس</strong>۔ ٹیکس مشیر: احمد ولد حامد احمد۔</p>
        <p><a class="link-arrow" href="{{root}}ur/about/#trustees">ٹرسٹیز سے ملیں <svg><use href="#i-arrow"/></svg></a></p>""",
        "gal_meta": "slug: gallery/\ntitle: گیلری · مساجد، مدارس، قربانی اور تھرپارکر · یٰسین القرآن ویلفیئر ٹرسٹ\ndescription: میدانِ عمل کی تصاویر: چترال میں اٹھتی مساجد، مدارس، چترال، دیر، کوہستان اور تھرپارکر میں وقف قربانی اور تھرپارکر کے شمسی کنویں۔",
        "gal_crumb": "گیلری", "gal_h1": ("میدانِ عمل سے،", "بغیر کسی آرائش کے۔"),
        "gal_lede": "ہمارے رضاکاروں اور ٹیموں کی کھینچی ہوئی تصاویر، 2020 سے آج تک۔",
        "gal_aside": ("تصاویر", "اور اضافہ جاری ہے"), "filter_photos": "تصاویر کی چھانٹی",
        "labels": {"masajid": "مساجد", "madaris": "مدارس اور برادری", "qurbani": "وقف قربانی", "thar": "تھرپارکر", "recognition": "اعترافات"},
        "film": ("فلم", "اوپر سے ", "ایک نظر۔"),
        "films": [("شمسی کنواں، تھرپارکر", "ڈرون فوٹیج"), ("مسجد کا گنبد، چترال", "ڈرون فوٹیج"), ("عید سے پہلے", "وقف قربانی")],
    },
}


def doc_card(slug, title, sub):
    if slug.startswith("pdf:"):
        s = slug[4:]
        cap = "%s · %s" % (title, sub)
        return ('<a class="doc doc--pdf" href="{{root}}assets/docs/pdf/%s.pdf" target="_blank" rel="noopener" data-reveal>'
                '<img src="{{root}}assets/docs/t/%s.webp" alt="%s" loading="lazy"><span class="badge">PDF</span>'
                '<figcaption>%s<small>%s</small></figcaption></a>' % (s, s, cap, title, sub))
    if slug.startswith("@"):
        full, thumb = "{{root}}assets/photos/%s.webp" % slug[1:], "{{root}}assets/photos/t/%s.webp" % slug[1:]
    else:
        full, thumb = "{{root}}assets/docs/%s.webp" % slug, "{{root}}assets/docs/t/%s.webp" % slug
    cap = "%s · %s" % (title, sub)
    return ('<a class="doc" href="%s" data-lb="docs" data-cap="%s" data-reveal><img src="%s" alt="%s" loading="lazy">'
            '<figcaption>%s<small>%s</small></figcaption></a>' % (full, cap, thumb, cap, title, sub))


def reports(lang):
    t = T[lang]; ur = lang == "ur"
    total = sum(len(g[2]) for g in DOCS)
    parts = ["""<!--
%s
nav: reports
image: assets/docs/t/audit-report-2024-25-1-page-0001.webp
-->
<section class="phero phero--short">
  <div class="phero__media"><img src="{{root}}assets/photos/p18.webp" alt="" fetchpriority="high"></div>
  <div class="container phero__grid">
    <div class="phero__copy" data-intro>
      <ol class="crumbs"><li><a href="{{root}}%s">%s</a></li><li>%s</li></ol>
      <h1 class="display"><span class="line-mask"><span>%s</span></span><span class="line-mask"><span><em>%s</em></span></span></h1>
      <p class="lede" data-intro-fade>%s</p>
    </div>
    <aside class="phero__aside glass" data-intro-fade><span class="eyebrow eyebrow--plain">%s</span><span class="num">%d</span><small>%s</small></aside>
  </div>
</section>
<section class="section sheet">
  <div class="container">
    <div class="chips" data-filter-group="#docgroups" role="group" aria-label="%s" style="margin-bottom:48px">
      <button type="button" data-filter="all" aria-pressed="true">%s</button>""" % (
        t["rep_meta"], t["prefix"], t["home"], t["rep_crumb"], t["rep_h1"][0], t["rep_h1"][1], t["rep_lede"],
        t["rep_aside"][0], total, t["rep_aside"][1], t["filter_docs"], t["all"])]
    for i, (en, urd, _) in enumerate(DOCS):
        parts.append('      <button type="button" data-filter="g%d" aria-pressed="false">%s</button>' % (i, (urd if ur else en)[0]))
    parts.append('    </div>\n    <div id="docgroups">')
    for i, (en, urd, items) in enumerate(DOCS):
        name, desc = urd if ur else en
        parts.append('      <section class="docgroup" data-tags="g%d">' % i)
        parts.append('        <div class="docgroup__head"><h2 class="h3">%s</h2><span class="muted" style="font-size:14px">%s · %d</span></div>' % (name, desc, len(items)))
        parts.append('        <div class="docgrid">' + "".join(doc_card(s, a3, a4) if ur else doc_card(s, a1, a2) for s, a1, a2, a3, a4 in items) + '</div>')
        parts.append('      </section>')
    parts.append("""    </div>
  </div>
</section>
<div class="after-sheet">
  <section class="section">
    <div class="container split">
      <div class="stack"><span class="eyebrow" data-reveal>%s</span><h2 class="h2" data-reveal>%s<em>%s</em></h2></div>
      <div class="prose" data-reveal>
%s
      </div>
    </div>
  </section>
</div>
""" % (t["brief_eyebrow"], t["brief_h2"][0], t["brief_h2"][1], t["brief"]))
    return "\n".join(parts)


CATS = {
    "masajid": [0, 2, 3, 4, 5, 14, 19, 20, 21, 22, 23, 24, 28],
    "madaris": [1, 16, 18, 25, 26, 27, 35],
    "qurbani": [6, 7, 8, 9, 10, 11, 13, 32, 38, 41, 42, 43, 44, 46, 47, 51, 53, 59, 61, 64, 65, 66, 73, 74],
    "recognition": [29, 31, 33, 34, 36, 37],
}


def gallery(lang):
    t = T[lang]; L = t["labels"]
    items = []
    for cat, idx in CATS.items():
        for i in idx:
            key = "p%02d" % i
            f, (w, h) = photos[key]
            items.append((f[:4], key, cat, w, h))
    for n, w, h in (("thar-n1", 1280, 960), ("thar-n2", 1280, 960), ("thar-n3", 1280, 960), ("thar-n4", 1280, 960), ("thar-n5", 720, 1280)):
        items.append(("2025", n, "thar", w, h))
    for key, cat, year, w, h in json.load(open(os.path.join(HERE, "new_photos.json"))):
        items.append((year, key, cat, w, h))
    items.sort(key=lambda x: (x[0], x[1]), reverse=True)
    out = ["""<!--
%s
nav: gallery
image: assets/photos/p02.webp
-->
<section class="phero phero--short">
  <div class="phero__media"><img src="{{root}}assets/photos/p02.webp" alt="" fetchpriority="high"></div>
  <div class="container phero__grid">
    <div class="phero__copy" data-intro>
      <ol class="crumbs"><li><a href="{{root}}%s">%s</a></li><li>%s</li></ol>
      <h1 class="display"><span class="line-mask"><span>%s</span></span><span class="line-mask"><span><em>%s</em></span></span></h1>
      <p class="lede" data-intro-fade>%s</p>
    </div>
    <aside class="phero__aside glass" data-intro-fade><span class="eyebrow eyebrow--plain">%s</span><span class="num">%d</span><small>%s</small></aside>
  </div>
</section>
<section class="section" style="padding-top:56px">
  <div class="container">
    <div class="chips" data-filter-group="#wall" role="group" aria-label="%s" style="margin-bottom:36px">
      <button type="button" data-filter="all" aria-pressed="true">%s</button>""" % (
        t["gal_meta"], t["prefix"], t["home"], t["gal_crumb"], t["gal_h1"][0], t["gal_h1"][1], t["gal_lede"],
        t["gal_aside"][0], len(items), t["gal_aside"][1], t["filter_photos"], t["all"])]
    for k, v in L.items():
        out.append('      <button type="button" data-filter="%s" aria-pressed="false">%s</button>' % (k, v))
    out.append('    </div>\n    <div class="masonry" id="wall">')
    for v in ("thar-v1", "thar-v2", "thar-v3"):
        cap = "%s · %s" % (L["thar"], {"en": "Video", "ur": "ویڈیو"}[lang])
        out.append('      <figure class="mvid" data-tags="thar"><video controls preload="none" playsinline poster="{{root}}assets/video/%s.webp" aria-label="%s" width="640" height="360"><source src="{{root}}assets/video/%s.mp4" type="video/mp4"></video></figure>' % (v, cap, v))
    for year, key, cat, w, h in items:
        cap = "%s · %s" % (L[cat].replace("&amp;", "&"), year)
        tw = 640 if w >= h else int(640 * w / h)
        th = int(tw * h / w)
        out.append('      <figure data-tags="%s"><a href="{{root}}assets/photos/%s.webp" data-lb="wall" data-cap="%s"><img src="{{root}}assets/photos/t/%s.webp" alt="%s" width="%d" height="%d" loading="lazy"></a></figure>'
                   % (cat, key, cap, key, cap, tw, th))
    f = t["films"]
    out.append("""    </div>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="container">
    <div class="reel__head"><div><span class="eyebrow" data-reveal>%s</span><h2 class="h2" data-reveal style="margin-top:18px">%s<em>%s</em></h2></div></div>
    <div class="videos">
      <figure class="vcard" data-reveal style="aspect-ratio:16/10"><video controls preload="none" playsinline poster="{{root}}assets/video/thar-wells.webp"><source src="{{root}}assets/video/thar-wells.mp4" type="video/mp4"></video><figcaption>%s<small>%s</small></figcaption></figure>
      <figure class="vcard" data-reveal style="aspect-ratio:16/10"><video controls preload="none" playsinline poster="{{root}}assets/video/chitral-dome.webp"><source src="{{root}}assets/video/chitral-dome.mp4" type="video/mp4"></video><figcaption>%s<small>%s</small></figcaption></figure>
      <figure class="vcard" data-reveal style="aspect-ratio:16/10"><video controls preload="none" playsinline poster="{{root}}assets/video/qurbani-herd.webp"><source src="{{root}}assets/video/qurbani-herd.mp4" type="video/mp4"></video><figcaption>%s<small>%s</small></figcaption></figure>
    </div>
  </div>
</section>
{{> follow}}
""" % (t["film"][0], t["film"][1], t["film"][2], f[0][0], f[0][1], f[1][0], f[1][1], f[2][0], f[2][1]))
    return "\n".join(out)


for lang, folder in (("en", "pages"), ("ur", "pages-ur")):
    open(os.path.join(HERE, folder, "reports.html"), "w", encoding="utf-8").write(reports(lang))
    open(os.path.join(HERE, folder, "gallery.html"), "w", encoding="utf-8").write(gallery(lang))
print("ok")
