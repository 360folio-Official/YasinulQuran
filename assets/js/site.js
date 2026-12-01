/* Yaseen ul Quraan Welfare Trust · shared behaviour (classic script, no build step) */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var hasGsap = function () { return window.gsap && window.ScrollTrigger; };

  /* ---------- toast ---------- */
  var UR = root.lang === 'ur';
  var T = UR ? { copied: ' کاپی ہو گیا', text: 'متن', write: 'پہلے اپنا پیغام لکھیں', salam: 'السلام علیکم! میرا نام ', guest: 'ایک خیر خواہ', from: '، شہر: ', re: 'موضوع: ', subj: 'ویب سائٹ سے پیغام' }
             : { copied: ' copied', text: 'Text', write: 'Please write a message first', salam: 'Assalam o Alaikum, I am ', guest: 'a well-wisher', from: ' from ', re: 'Re: ', subj: 'Message from the website' };
  var toastEl = $('.toast'), toastT;
  function toast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg; toastEl.classList.add('is-on');
    clearTimeout(toastT); toastT = setTimeout(function () { toastEl.classList.remove('is-on'); }, 2200);
  }
  window.YQ = { toast: toast };

  /* ---------- nav ---------- */
  var nav = $('#nav');
  function onScroll() { if (nav) nav.classList.toggle('is-scrolled', window.scrollY > 40); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  var burger = $('.burger'), body = d.body;
  function setMenu(open) {
    body.classList.toggle('menu-open', open);
    if (burger) { burger.setAttribute('aria-expanded', open); burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu'); }
    if (window.__lenis) open ? window.__lenis.stop() : window.__lenis.start();
  }
  if (burger) burger.addEventListener('click', function () { setMenu(!body.classList.contains('menu-open')); });
  $$('.mmenu a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setMenu(false); closeLb(); } });
  window.addEventListener('resize', function () { if (window.innerWidth > 1100) setMenu(false); });

  /* ---------- year ---------- */
  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
  $$('[data-years-since]').forEach(function (el) { el.textContent = new Date().getFullYear() - (+el.getAttribute('data-years-since')); });

  /* ---------- copy ---------- */
  d.addEventListener('click', function (e) {
    var b = e.target.closest('[data-copy]'); if (!b) return;
    var text = b.getAttribute('data-copy');
    var done = function () { toast((b.getAttribute('data-label') || T.text) + T.copied); };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, fallback);
    else fallback();
    function fallback() {
      var t = d.createElement('textarea'); t.value = text; t.style.position = 'fixed'; t.style.opacity = '0'; d.body.appendChild(t); t.select();
      try { d.execCommand('copy'); done(); } catch (err) { toast(text); } d.body.removeChild(t);
    }
  });

  /* ---------- reveal (IntersectionObserver, fail-safe) ---------- */
  var revealEls = $$('[data-reveal]');
  if (reduce || !('IntersectionObserver' in window)) revealEls.forEach(function (el) { el.classList.add('is-revealed'); });
  else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target, sibs = $$('[data-reveal]', el.parentNode).filter(function (s) { return s.parentNode === el.parentNode; });
        var i = Math.max(0, sibs.indexOf(el));
        el.style.transitionDelay = Math.min(i, 6) * 0.08 + 's';
        el.classList.add('is-revealed'); io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.08 });
    revealEls.forEach(function (el) { io.observe(el); });
    setTimeout(function () { revealEls.forEach(function (el) { if (el.getBoundingClientRect().top < window.innerHeight) el.classList.add('is-revealed'); }); }, 2500);
  }

  /* ---------- autoplay videos only when visible ---------- */
  var vids = $$('video[data-autoplay]');
  if ('IntersectionObserver' in window) {
    var vio = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        var v = en.target;
        if (en.isIntersecting && !reduce) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause();
      });
    }, { threshold: 0.15 });
    vids.forEach(function (v) { v.muted = true; vio.observe(v); });
  }
  vids.forEach(function (v) { v.addEventListener('loadeddata', function () { v.style.opacity = 1; }); });

  /* ---------- count-up ---------- */
  function fmt(n, dec) { return n.toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec }); }
  var counters = $$('[data-count]');
  function runCount(el) {
    var to = parseFloat(el.getAttribute('data-count')), dec = +(el.getAttribute('data-dec') || 0), dur = 1800, t0 = null;
    if (reduce) { el.textContent = fmt(to, dec); return; }
    function step(t) {
      if (!t0) t0 = t; var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 4);
      el.textContent = fmt(to * e, dec); if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var cio = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { runCount(en.target); cio.unobserve(en.target); } }); }, { threshold: 0.4 });
    counters.forEach(function (c) { cio.observe(c); });
  } else counters.forEach(runCount);

  /* ---------- bar chart ---------- */
  $$('[data-bars]').forEach(function (chart) {
    var bars = $$('.bar', chart);
    var grow = function () { bars.forEach(function (b, i) { setTimeout(function () { b.classList.add('is-in'); }, reduce ? 0 : i * 60); }); };
    if (!('IntersectionObserver' in window)) return grow();
    var bio = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { grow(); bio.disconnect(); } }, { threshold: 0.3 });
    bio.observe(chart);
  });

  /* ---------- filters ---------- */
  $$('[data-filter-group]').forEach(function (group) {
    var target = $(group.getAttribute('data-filter-group'));
    $$('button', group).forEach(function (btn) {
      btn.addEventListener('click', function () {
        $$('button', group).forEach(function (b) { b.setAttribute('aria-pressed', b === btn); });
        var f = btn.getAttribute('data-filter');
        $$('[data-tags]', target).forEach(function (it) { it.hidden = !(f === 'all' || it.getAttribute('data-tags').split(' ').indexOf(f) > -1); });
        if (window.ScrollTrigger) ScrollTrigger.refresh();
      });
    });
  });

  /* ---------- lightbox ---------- */
  var lb = $('.lb'), lbImg = lb && $('img', lb), lbCap = lb && $('.lb__cap', lb), lbCount = lb && $('.lb__count', lb), lbItems = [], lbI = 0, lastFocus;
  function showLb(i) {
    lbI = (i + lbItems.length) % lbItems.length; var it = lbItems[lbI];
    lbImg.src = it.getAttribute('href'); lbImg.alt = it.getAttribute('data-cap') || '';
    lbCap.textContent = it.getAttribute('data-cap') || ''; lbCount.textContent = (lbI + 1) + ' / ' + lbItems.length;
  }
  function openLb(group, el) {
    lbItems = $$('[data-lb="' + group + '"]').filter(function (a) { return !a.closest('[hidden]'); });
    lastFocus = d.activeElement; lb.hidden = false; requestAnimationFrame(function () { lb.classList.add('is-open'); });
    showLb(lbItems.indexOf(el)); body.style.overflow = 'hidden'; if (window.__lenis) window.__lenis.stop(); $('.lb__close', lb).focus();
  }
  function closeLb() {
    if (!lb || lb.hidden) return; lb.classList.remove('is-open'); body.style.overflow = '';
    if (window.__lenis) window.__lenis.start();
    setTimeout(function () { lb.hidden = true; lbImg.removeAttribute('src'); }, 350); if (lastFocus) lastFocus.focus();
  }
  if (lb) {
    d.addEventListener('click', function (e) {
      var a = e.target.closest('[data-lb]'); if (!a) return; e.preventDefault(); openLb(a.getAttribute('data-lb'), a);
    });
    $('.lb__close', lb).addEventListener('click', closeLb);
    $('.lb__prev', lb).addEventListener('click', function () { showLb(lbI - 1); });
    $('.lb__next', lb).addEventListener('click', function () { showLb(lbI + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lb__stage')) closeLb(); });
    d.addEventListener('keydown', function (e) { if (lb.hidden) return; if (e.key === 'ArrowRight') showLb(lbI + 1); if (e.key === 'ArrowLeft') showLb(lbI - 1); });
    var tx = null;
    lb.addEventListener('touchstart', function (e) { tx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) { if (tx === null) return; var dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 50) showLb(lbI + (dx < 0 ? 1 : -1)); tx = null; });
  }

  /* ---------- contact composer ---------- */
  var form = $('#composer');
  if (form) {
    form.addEventListener('submit', function (e) { e.preventDefault(); });
    $$('[data-send]', form).forEach(function (b) {
      b.addEventListener('click', function () {
        var v = function (n) { return (form.elements[n].value || '').trim(); };
        if (!v('message')) { toast(T.write); form.elements.message.focus(); return; }
        var text = T.salam + (v('name') || T.guest) + (v('city') ? T.from + v('city') : '') + (UR ? '۔' : '.') + '\n\n' + v('message') + (v('subject') ? '\n\n(' + T.re + v('subject') + ')' : '');
        if (b.getAttribute('data-send') === 'wa') window.open('https://wa.me/923422211551?text=' + encodeURIComponent(text), '_blank', 'noopener');
        else location.href = 'mailto:info@yasinulquran.com?subject=' + encodeURIComponent(v('subject') || T.subj) + '&body=' + encodeURIComponent(text);
      });
    });
  }

  /* ---------- motion layer (GSAP) ---------- */
  function motion() {
    if (!hasGsap()) return;
    var gsap = window.gsap, ST = window.ScrollTrigger;
    gsap.registerPlugin(ST);
    gsap.ticker.lagSmoothing(0); // a slow device must never stall the entrance

    if (!reduce && window.Lenis && window.innerWidth > 900) {
      var lenis = new window.Lenis({ duration: 1.15, easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); }, smoothWheel: true });
      window.__lenis = lenis;
      lenis.on('scroll', ST.update);
      gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
      gsap.ticker.lagSmoothing(0);
      $$('a[href^="#"]').forEach(function (a) {
        a.addEventListener('click', function (e) { var id = a.getAttribute('href'); if (id.length > 1 && $(id)) { e.preventDefault(); lenis.scrollTo(id, { offset: -90 }); } });
      });
    }

    if (reduce) { d.dispatchEvent(new CustomEvent('yq:motion', { detail: { gsap: gsap, ST: ST, reduce: true } })); return; }

    // intro choreography: nav, eyebrow, masked lines, rest
    var intro = $('[data-intro]');
    if (intro) {
      var tl = gsap.timeline({ defaults: { ease: 'expo.out' } });
      tl.from('#nav .nav__bar', { y: -24, opacity: 0, duration: 1 }, 0.1)
        .from($$('.eyebrow, .bismillah', intro), { y: 16, opacity: 0, duration: .9, stagger: .08 }, 0.25)
        .from($$('.line-mask > span', intro), { yPercent: 112, duration: 1.15, stagger: .11 }, 0.32)
        .from($$('[data-intro-fade]', intro), { y: 22, opacity: 0, duration: 1, stagger: .1 }, 0.75);
      setTimeout(function () { if (tl.progress() < 1) tl.progress(1); }, 3200); // fail-safe: content always visible
    }

    // inner hero media drift
    $$('.phero__media img, .phero__media video').forEach(function (m) {
      gsap.fromTo(m, { scale: 1.12 }, { scale: 1.02, ease: 'none', scrollTrigger: { trigger: m.closest('.phero'), start: 'top top', end: 'bottom top', scrub: true } });
      gsap.from(m, { opacity: 0, duration: 1.6, ease: 'power2.out' });
    });

    // statement: words light up with scroll
    $$('.statement p').forEach(function (p) {
      var html = p.innerHTML.replace(/(<em>.*?<\/em>)|(\S+)/g, function (m, em, w) {
        if (em) return em.replace(/<em>(.*?)<\/em>/, function (x, inner) { return inner.split(' ').map(function (t) { return '<span class="w hl">' + t + '</span>'; }).join(' '); });
        return '<span class="w">' + w + '</span>';
      });
      p.innerHTML = html;
      gsap.to($$('.w', p), { opacity: 1, stagger: .06, ease: 'none', scrollTrigger: { trigger: p, start: 'top 78%', end: 'bottom 45%', scrub: .6 } });
    });

    // marquee rows linked to scroll
    $$('.reel__row').forEach(function (row) {
      var dir = row.getAttribute('data-dir') === 'rtl' ? -1 : 1;
      var dist = function () { return Math.max(0, row.scrollWidth - window.innerWidth) * .55; };
      gsap.fromTo(row, { x: function () { return dir > 0 ? -dist() : 0; } }, { x: function () { return dir > 0 ? 0 : -dist(); }, ease: 'none',
        scrollTrigger: { trigger: row.parentNode, start: 'top bottom', end: 'bottom top', scrub: .5, invalidateOnRefresh: true } });
    });

    d.dispatchEvent(new CustomEvent('yq:motion', { detail: { gsap: gsap, ST: ST, reduce: false } }));
    window.addEventListener('load', function () { ST.refresh(); });
  }
  if (d.readyState === 'complete') motion(); else window.addEventListener('load', function () { if (!window.__yqMotion) { window.__yqMotion = 1; motion(); } });
  // scripts are deferred: DOM is parsed; run as soon as GSAP is present
  if (hasGsap() && !window.__yqMotion) { window.__yqMotion = 1; motion(); }
})();
