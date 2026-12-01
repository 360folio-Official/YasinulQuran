# Yaseen ul Quraan Welfare Trust: static site

A plain HTML/CSS/JS rebuild of yasinulquran.com. GSAP (scroll and entrances), Lenis (smooth scroll) and Three.js (the gold particle emblem) all load from CDNs. There is no framework and nothing to install in order to run it.

## Deploy
Upload everything **except `_source/`** to any static host (Hostinger `public_html`, Netlify, Cloudflare Pages, GitHub Pages). That is about 24 MB.
The pages keep the old WordPress URLs (`/about/`, `/donation/`, `/qurbani/`, `/water-projects/` …), so existing links and search results still work.

## Languages
- English pages are in `_source/pages/`; Urdu pages (same file names) are in `_source/pages-ur/` and build to `/ur/...`.
- Partials named `*.ur.html` (header, footer, banks, share, follow, layout) replace their English twin on Urdu pages.
- Every page links to its other-language twin through the EN / اردو switch in the nav and footer, and carries `hreflang` tags.
- Urdu uses Noto Nastaliq Urdu (headings) and Noto Naskh Arabic (body text), with a right-to-left layout.

## Client preview zip
```
python _source/build.py --local
```
This makes links point at `index.html` so the site opens straight from a folder. Zip everything except `_source/` and `.claude/` (see `_source/client-readme.txt` for the note to include). Then run `python _source/build.py` again to restore clean URLs before deploying.

## Edit
- Page content lives in `_source/pages/*.html`. The shared header, footer, bank accounts and icons are in `_source/partials/`.
- After an edit, run `python _source/build.py` to regenerate the `index.html` in each page folder.
- Reports and Gallery are generated from lists. Edit `_source/gen_lists.py`, then run `python _source/gen_lists.py && python _source/build.py`.
- To change the particle shapes, edit `_source/gen_shapes.py` and run `python _source/gen_shapes.py`.

## Preview locally
```
python -m http.server 5510
```
Then open http://localhost:5510.

## Notes
- **Donations:** the site does not take payments. The picker writes a WhatsApp pledge to +92 342 221 1551, and Qurbani bookings go to +92 314 258 8574. A payment gateway (Raast, JazzCash, card) can be added to the `#send` button in `assets/js/donate.js` later.
- **Contact form:** it composes a WhatsApp message or an email; nothing is stored on a server.
- **Urdu:** the layout uses logical CSS properties, so it is ready for right-to-left text. The footer has a disabled اردو switch waiting for translations.
