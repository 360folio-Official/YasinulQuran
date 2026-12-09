"""Assemble the static site in English and Urdu.

_source/pages/<name>.html     English pages   → /<slug>/index.html
_source/pages-ur/<name>.html  Urdu pages      → /ur/<slug>/index.html  (same file names as English)
Each page starts with a front-matter comment:
    <!--
    slug: about/            (folder relative to the language root; "" for home)
    title: ...
    description: ...
    nav: about              (key marked aria-current in the nav)
    image: assets/photos/p00.webp
    scripts: hero           (extra page scripts, space separated)
    -->
Placeholders: {{root}} (relative prefix to the site root), {{> partial}} (uses partials/<name>.ur.html for Urdu
when it exists), {{title}} {{description}} {{canonical}} {{image}} {{year}} {{alt}} {{alt_abs}} {{lang}} {{dir}}.

Run:  python _source/build.py            pretty URLs for hosting (links end in "/")
      python _source/build.py --local    links end in "index.html" so the site opens from a folder or zip
"""
import os, re, sys, datetime
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = "https://yasinulquran.com/"
LOCAL = "--local" in sys.argv
LANGS = [("en", "ltr", "pages", ""), ("ur", "rtl", "pages-ur", "ur/")]


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def partial(name, lang):
    p = os.path.join(HERE, "partials", "%s.%s.html" % (name, lang))
    return read(p) if lang != "en" and os.path.exists(p) else read(os.path.join(HERE, "partials", name + ".html"))


def include(text, lang, depth=0):
    if depth > 5:
        return text
    return re.sub(r"\{\{>\s*([\w-]+)\s*\}\}", lambda m: include(partial(m.group(1), lang), lang, depth + 1), text)


def localise_links(html):
    """For file:// previews: point folder links at their index.html."""
    def fix(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|tel:|#|data:|javascript:)", url):
            return m.group(0)
        path, sep, rest = re.match(r"^([^?#]*)([?#]?)(.*)$", url).groups()
        if path == "" or path.endswith("/"):
            path += "index.html"
        elif path in (".", ".."):
            path += "/index.html"
        return '%s="%s%s%s"' % (attr, path, sep, rest)
    return re.sub(r'(href)="([^"]*)"', fix, html)


def build():
    out = []
    pages_en = set(os.listdir(os.path.join(HERE, "pages")))
    for lang, direction, folder, prefix in LANGS:
        src = os.path.join(HERE, folder)
        if not os.path.isdir(src):
            continue
        for name in sorted(os.listdir(src)):
            if not name.endswith(".html"):
                continue
            raw = read(os.path.join(src, name))
            m = re.match(r"\s*<!--(.*?)-->", raw, re.S)
            meta = dict((k.strip(), v.strip()) for k, v in (l.split(":", 1) for l in m.group(1).strip().splitlines() if ":" in l))
            body = raw[m.end():]
            slug = prefix + meta.get("slug", "")
            depth = slug.strip("/").count("/") + 1 if slug.strip("/") else 0
            root = "../" * depth or "./"
            base_slug = meta.get("slug", "")
            alt_slug = base_slug if lang == "ur" else "ur/" + base_slug
            scripts = "".join('<script src="%sassets/js/%s.js" defer></script>\n' % (root, s) for s in meta.get("scripts", "").split())
            page = include(partial("layout", lang).replace("{{content}}", body), lang)
            page = page.replace("{{page_scripts}}", scripts)
            vals = {
                "root": root,
                "title": meta.get("title", ""),
                "description": meta.get("description", ""),
                "canonical": SITE + slug,
                "image": SITE + meta.get("image", "assets/photos/p03.webp"),
                "year": str(datetime.date.today().year),
                "nav": meta.get("nav", ""),
                "bodyclass": meta.get("bodyclass", ""),
                "title_q": quote(meta.get("title", "")),
                "canonical_q": quote(SITE + slug, safe=""),
                "today": datetime.date.today().isoformat(),
                "ifta_wa_en": quote("Assalam o Alaikum. I have a Shariah question for Dar-ul-Ifta Yaseen ul Quraan:"),
                "ifta_wa_ur": quote("السلام علیکم! دارالافتاء یٰسین القرآن سے میرا شرعی سوال یہ ہے:"),
                "ramadan_wa_en": quote("Assalam o Alaikum. I would like admission in the Ramadan Dawra-e-Tafseer-ul-Quran / I'tikaf course at Masjid-e-Ibrahim. Please share the details."),
                "ramadan_wa_ur": quote("السلام علیکم! میں مسجدِ ابراہیم میں رمضان المبارک کے دورۂ تفسیرِ قرآن / اعتکاف کورس میں داخلہ لینا چاہتا/چاہتی ہوں۔ براہِ کرم تفصیلات بتا دیں۔"),
                "job_wa_en": quote("Assalam o Alaikum. I am applying for the Videographer cum Video Editor + Social Media Marketing Expert position. My CV and portfolio are attached."),
                "job_wa_ur": quote("السلام علیکم! میں ویڈیوگرافر و ویڈیو ایڈیٹر + سوشل میڈیا مارکیٹنگ ماہر کی آسامی کے لیے درخواست دے رہا/رہی ہوں۔ میری سی وی اور پورٹ فولیو منسلک ہیں۔"),
                "lang": lang,
                "dir": direction,
                "alt": root + alt_slug,
                "alt_abs": SITE + alt_slug,
                "en_abs": SITE + base_slug,
                "ur_abs": SITE + "ur/" + base_slug,
            }
            for k, v in vals.items():
                page = page.replace("{{%s}}" % k, v)
            key = meta.get("nav", "")
            if key:
                page = page.replace('data-nav="%s"' % key, 'data-nav="%s" aria-current="page"' % key)
            if LOCAL:
                page = localise_links(page)
            dest = os.path.join(ROOT, slug, "index.html")
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8", newline="\n") as f:
                f.write(page)
            out.append(dest)
        if lang == "ur":
            missing = pages_en - set(os.listdir(src))
            if missing:
                print("WARNING: no Urdu version of", ", ".join(sorted(missing)))
    print("%d pages built%s" % (len(out), " (local links)" if LOCAL else ""))


if __name__ == "__main__":
    build()
