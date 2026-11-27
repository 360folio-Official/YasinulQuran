# Yasin-ul-Quran Welfare Trust · "Light gathering into what your gift builds"

## 0. Brief
Static multi-page rebuild of yasinulquran.com (11 pages, same URL slugs) for a Karachi welfare trust (est. 1998,
reg. 2007) funding madaris, masajid, Waqf Qurbani and solar water wells in Chitral, Kalash valley, Kohistan,
Tharparkar and rural Sindh/Balochistan. Visitors: Pakistani donors (Karachi middle class, Zakat payers), overseas
Pakistanis, and sceptics who need proof before giving.
Aesthetic: nocturnal, luminous, sacred, grounded.
Signature: a Three.js field of ~9,000 gold motes that gathers into the trust's own calligraphic logo (drop over an
open Quran), then re-forms on scroll into an open book (Madaris) → mosque (Masajid) → water drop (Water) → crescent
(Qurbani). "Every gift is a point of light; together they build."
Supporting: masked line-rise headlines, Fraunces italic accent words, one glass material, count-up stats, an
Islamic 8-fold geometric line pattern used as a quiet texture, film grain.

## 1. Stack & files
Static HTML/CSS/JS. Build step `python _source/build.py` assembles `_source/pages/*.html` + partials into the slug
folders (`/index.html`, `/about/index.html` …) with correct relative asset prefixes so it works on file:// and any
static host. Libraries (CDN, pinned): gsap@3.12.5 + ScrollTrigger (cdnjs), lenis@1.1.13 (unpkg),
three@0.170.0 (jsdelivr, ES module via dynamic `import()` from a classic script). Particle targets are pre-baked
offline into `assets/js/shapes.js` (no runtime image sampling → no canvas taint on file://). Icons: inline SVG.

## 2. Fonts
| Role | Family | Weights | Used on |
|---|---|---|---|
| Display | Fraunces (opsz, SOFT 50) | 300, 400, 300 italic, 400 italic | H1/H2, numerals, accent words |
| Body/UI | Manrope | 400, 500, 600 | nav, body, buttons, labels (uppercase +0.22em) |
| Arabic | Amiri | 400 | Quranic verse, bismillah |

## 3. Colour tokens
```
--ink:#07100d (page bg, = canvas clear colour)   --ink-2:#0c1915   --ink-3:#132620
--parch:#f3ead7 (fg)   fg steps 100/78/58/38 via rgba   --line: rgba(243,234,215,.12)
--gold:#d9b26a  (accent: primary CTA fill, particles, small glyphs/rules only)   --gold-2:#b38a45
--paper:#f4ede0 / --paper-ink:#13211b (light "sheet" sections: Trust, Donate picker)
selection: rgba(217,178,106,.32)
```

## 4. Pages
1. Home: hero (3D logo) · statement (scroll-lit words) · 4-cause pinned story (3D morph) · impact numbers ·
   proof sheet (audits, registrations) · field photos marquee · verse 2:261 · donate band · footer.
2. About: origin story, vision/mission, supervision + trustees grid, Tharparkar context, about film.
3. Donation: cause → amount → name → WhatsApp pledge; bank accounts with copy-IBAN; Zakat note; tax exemption.
4. Masajid / Madaris / Waqf Qurbani / Water Projects: cinematic photo hero, story, price cards with WhatsApp
   booking, photo grid, verse/hadith, bank strip.
5. Reports: grouped documents (Registration, Audits, Tax) with lightbox viewer.
6. Gallery: filterable masonry + lightbox. 7. Library: Drive embed + open link. 8. Contact: channels, map, message
   composer (WhatsApp / email — no backend).

## 5. Motion
Default ease cubic-bezier(.22,1,.36,1). Entrance: nav 0.1s → eyebrow .25 → H1 lines (masked rise 110%→0, .12
stagger, 1.0s) → sub .7 → CTAs .85; done by 1.6s. Particles: scatter sphere r=9 → logo over 2.6s expo.out.
Scroll: stage morph tweens 1.4s power3.inOut with curl turbulence peaking mid-morph. Reveals y 28px / .9s / .08
stagger, once at 85%. Reduced motion: everything final, particles static at logo, no Lenis.

## 6. Acceptance (home, first viewport desktop)
Ink-green night; gold particle logo floats in the right 50%, breathing slightly and parallaxing to the pointer. Left:
small eyebrow "Since 1998 · Karachi → Chitral → Tharparkar", H1 "Where faith / becomes *water, / walls & wisdom.*"
in Fraunces 300, sub in Manrope 78%, gold "Give now" pill + glass "See the work" pill. Floating glass nav with logo,
5 links, gold Donate pill. Bottom strip: "Audited annually · Sindh Charity Commission · Tax-exempt NTN 6571109".
