/* Home hero: 7,000 gold motes that gather into the trust's emblem, dissolve into a starfield,
   then re-form as book → mosque → drop → crescent as the visitor scrolls through the causes.
   Shapes are pre-baked in shapes.js (window.YQ_SHAPES). Three.js is loaded as an ES module via dynamic import. */
(function () {
  'use strict';
  var host = document.getElementById('stage');
  if (!host || !window.YQ_SHAPES) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var THREE_URL = 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js';

  function decode(b64) {
    var bin = atob(b64), n = bin.length / 4, out = new Float32Array(n * 3);
    for (var i = 0; i < n; i++) {
      var o = i * 4;
      var x = (bin.charCodeAt(o) | (bin.charCodeAt(o + 1) << 8)) / 65535 * 2 - 1;
      var y = (bin.charCodeAt(o + 2) | (bin.charCodeAt(o + 3) << 8)) / 65535 * 2 - 1;
      out[i * 3] = x; out[i * 3 + 1] = y; out[i * 3 + 2] = 0;
    }
    return out;
  }

  var VERT = [
    'attribute vec3 aS0; attribute vec3 aS1; attribute vec3 aS2; attribute vec3 aS3; attribute vec3 aS4;',
    'attribute vec3 aRand; attribute float aSeed;',
    'uniform float uTime; uniform float uStage; uniform float uMix; uniform float uSize; uniform float uPR;',
    'varying float vAlpha; varying float vTint;',
    'vec3 shapeAt(float i){ if(i<0.5) return aS0; if(i<1.5) return aS1; if(i<2.5) return aS2; if(i<3.5) return aS3; return aS4; }',
    'void main(){',
    '  float base = floor(uStage); float f = uStage - base;',
    '  float lo = aSeed * 0.45; float k = smoothstep(lo, lo + 0.55, f);',
    '  vec3 a = shapeAt(base); vec3 b = shapeAt(min(base + 1.0, 4.0));',
    '  vec3 p = mix(a, b, k);',
    '  float morph = sin(3.14159 * k);',
    '  float t = uTime;',
    '  vec3 swirl = vec3(sin(t*0.6 + aSeed*31.0 + p.y*2.6), cos(t*0.5 + aSeed*17.0 + p.x*2.4), sin(t*0.4 + aSeed*9.0)) ;',
    '  p += swirl * (0.006 + 0.22 * morph);',
    '  p.z += (aSeed - 0.5) * (0.18 + 0.5 * morph) + sin(t*0.8 + aSeed*40.0) * 0.015;',
    '  float m = smoothstep(0.0, 1.0, clamp(uMix * 1.25 - aSeed * 0.25, 0.0, 1.0));',
    '  vec3 drift = aRand + vec3(sin(t*0.07 + aSeed*6.0), cos(t*0.05 + aSeed*4.0), 0.0) * 0.35;',
    '  p = mix(drift, p, m);',
    '  vec4 mv = modelViewMatrix * vec4(p, 1.0);',
    '  gl_Position = projectionMatrix * mv;',
    '  float tw = 0.65 + 0.35 * sin(t * (1.2 + aSeed * 2.0) + aSeed * 50.0);',
    '  gl_PointSize = uSize * uPR * (0.55 + aSeed * 0.9) * (6.0 / -mv.z) * mix(0.7, 1.0, m);',
    '  vAlpha = tw * mix(0.35, 1.0, m);',
    '  vTint = aSeed;',
    '}'
  ].join('\n');

  var FRAG = [
    'precision mediump float; varying float vAlpha; varying float vTint; uniform float uFade;',
    'void main(){',
    '  vec2 c = gl_PointCoord - 0.5; float d = length(c);',
    '  float a = smoothstep(0.5, 0.0, d); a = pow(a, 1.7);',
    '  vec3 gold = vec3(0.851, 0.698, 0.416); vec3 parch = vec3(0.98, 0.93, 0.82); vec3 deep = vec3(0.70, 0.54, 0.27);',
    '  vec3 col = vTint > 0.82 ? parch : mix(deep, gold, vTint * 1.2);',
    '  gl_FragColor = vec4(col * 1.15, min(1.0, a * vAlpha * uFade * 1.35));',
    '}'
  ].join('\n');

  import(THREE_URL).then(function (THREE) { init(THREE); }).catch(function () { document.body.classList.add('no-stage'); });

  function init(THREE) {
    var S = window.YQ_SHAPES, keys = ['logo', 'book', 'mosque', 'drop', 'crescent'];
    var N = S.n;
    var renderer;
    try { renderer = new THREE.WebGLRenderer({ antialias: false, alpha: true, powerPreference: 'high-performance' }); }
    catch (e) { document.body.classList.add('no-stage'); return; }
    var PR = Math.min(window.devicePixelRatio || 1, 2);
    renderer.setPixelRatio(PR);
    renderer.setClearColor(0x000000, 0);
    host.appendChild(renderer.domElement);

    var scene = new THREE.Scene();
    var camera = new THREE.PerspectiveCamera(35, 1, 0.1, 100);
    camera.position.set(0, 0, 6);

    var geo = new THREE.BufferGeometry();
    keys.forEach(function (k, i) { geo.setAttribute('aS' + i, new THREE.BufferAttribute(decode(S[k]), 3)); });
    var rand = new Float32Array(N * 3), seed = new Float32Array(N), pos = new Float32Array(N * 3);
    for (var i = 0; i < N; i++) {
      var u = Math.random(), v = Math.random(), th = 2 * Math.PI * u, ph = Math.acos(2 * v - 1), r = 2.2 + Math.pow(Math.random(), .6) * 4.2;
      rand[i * 3] = r * Math.sin(ph) * Math.cos(th) * 1.6;
      rand[i * 3 + 1] = r * Math.sin(ph) * Math.sin(th);
      rand[i * 3 + 2] = r * Math.cos(ph) - 1.5;
      seed[i] = Math.random();
    }
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('aRand', new THREE.BufferAttribute(rand, 3));
    geo.setAttribute('aSeed', new THREE.BufferAttribute(seed, 1));
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 20);

    var uni = {
      uTime: { value: 0 }, uStage: { value: 0 }, uMix: { value: reduce ? 1 : 0 }, uSize: { value: 2.3 }, uPR: { value: PR }, uFade: { value: 1 }
    };
    var mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: uni, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
    var points = new THREE.Points(geo, mat);
    var group = new THREE.Group();
    group.add(points); scene.add(group);

    // layout: shape sits in the right half on desktop, top-centre on phones
    var layout = { x: 0, y: 0, s: 1 };
    function resize() {
      var w = window.innerWidth, h = window.innerHeight;
      renderer.setSize(w, h, false);
      camera.aspect = w / h; camera.updateProjectionMatrix();
      var visH = 2 * Math.tan((camera.fov * Math.PI / 180) / 2) * camera.position.z, visW = visH * camera.aspect;
      if (w >= 900) { layout.s = Math.min(visH * 0.34, visW * 0.2); layout.x = visW * 0.24 * (document.documentElement.dir === 'rtl' ? -1 : 1); layout.y = -visH * 0.01; uni.uSize.value = 4.6; }
      else { var cy = Math.min(190, h * 0.24), half = Math.min(118, h * 0.15, w * 0.3); layout.s = half / h * visH; layout.x = 0; layout.y = (h / 2 - cy) / h * visH; uni.uSize.value = 3.4; }
      group.scale.setScalar(layout.s);
      group.position.set(layout.x, layout.y, 0);
    }
    resize(); window.addEventListener('resize', resize);

    var mouse = { x: 0, y: 0, tx: 0, ty: 0 };
    if (window.matchMedia('(hover: hover)').matches && !reduce) {
      window.addEventListener('pointermove', function (e) { mouse.tx = e.clientX / window.innerWidth * 2 - 1; mouse.ty = e.clientY / window.innerHeight * 2 - 1; }, { passive: true });
    }

    var running = true, last = performance.now(), t = 0;
    var intro = { v: reduce ? 1 : 0 }, scatter = { a: 0, b: 0, v: 0 };
    function frame(now) {
      if (!running) return;
      var dt = Math.min(0.05, (now - last) / 1000); last = now; t += dt;
      uni.uTime.value = t;
      var target = Math.min(1, scatter.a) * (1 - Math.min(1, scatter.b));
      scatter.v += (target - scatter.v) * Math.min(1, dt * 3.5);
      uni.uMix.value = intro.v * (1 - scatter.v);
      mouse.x += (mouse.tx - mouse.x) * 0.06; mouse.y += (mouse.ty - mouse.y) * 0.06;
      group.rotation.y = mouse.x * 0.32 + Math.sin(t * 0.25) * 0.1;
      group.rotation.x = mouse.y * 0.18 + Math.sin(t * 0.2) * 0.04;
      renderer.render(scene, camera);
      requestAnimationFrame(frame);
    }
    function play() { if (running) return; running = true; last = performance.now(); requestAnimationFrame(frame); }
    function pause() { running = false; }
    document.addEventListener('visibilitychange', function () { document.hidden ? pause() : play(); });

    requestAnimationFrame(function () { host.classList.add('is-ready'); document.body.classList.add('has-stage'); });
    if (reduce) { renderer.render(scene, camera); running = false; }
    else requestAnimationFrame(frame);

    // ---------- choreography ----------
    var gsap = window.gsap, ST = window.ScrollTrigger;
    if (!gsap || !ST) { intro.v = 1; return; }
    gsap.registerPlugin(ST);
    if (!reduce) gsap.to(intro, { v: 1, duration: 3.2, ease: 'expo.out', delay: 0.2 });

    var setStage = function (n) {
      if (reduce) { uni.uStage.value = n; renderer.render(scene, camera); return; }
      gsap.to(uni.uStage, { value: n, duration: 1.6, ease: 'power3.inOut', overwrite: true });
    };

    // dissolve into a starfield while the statement is read, re-gather for the causes.
    // Scroll writes targets; the render loop eases toward them, so it never fights the intro tween.
    var statement = document.querySelector('.ifta') || document.querySelector('.statement');
    var causes = document.querySelector('.causes');
    if (statement && causes && !reduce) {
      var isIfta = statement.classList.contains('ifta');
      ST.create({ trigger: statement, start: isIfta ? 'top bottom' : 'top 90%', end: isIfta ? 'top 30%' : 'center 45%', onUpdate: function (s) { scatter.a = s.progress; } });
      ST.create({ trigger: causes, start: 'top 55%', end: 'top -5%', onUpdate: function (s) { scatter.b = s.progress; } });
    }
    var rail = document.querySelector('.progress-rail');
    var railLinks = rail ? Array.prototype.slice.call(rail.querySelectorAll('a')) : [];
    if (causes) {
      Array.prototype.forEach.call(causes.querySelectorAll('[data-stage]'), function (panel, idx) {
        var n = +panel.getAttribute('data-stage');
        ST.create({ trigger: panel, start: 'top 55%', end: 'bottom 55%',
          onToggle: function (self) {
            if (!self.isActive) return;
            setStage(n);
            railLinks.forEach(function (a, j) { a.classList.toggle('is-active', j === idx); });
          } });
      });
      ST.create({ trigger: causes, start: 'top 60%', end: 'bottom 40%',
        onToggle: function (self) { if (rail) rail.classList.toggle('is-on', self.isActive); } });
      ST.create({ trigger: causes, start: 'bottom 70%', end: 'bottom 10%', scrub: true,
        onUpdate: function (self) { uni.uFade.value = 1 - self.progress; if (reduce) renderer.render(scene, camera); },
        onLeave: function () { pause(); host.style.visibility = 'hidden'; },
        onEnterBack: function () { host.style.visibility = ''; if (!reduce) play(); } });
    }
    // back at the top: emblem again
    var hero = document.querySelector('.hero');
    if (hero) ST.create({ trigger: hero, start: 'top top', end: 'bottom 40%', onEnterBack: function () { setStage(0); } });
  }
})();
