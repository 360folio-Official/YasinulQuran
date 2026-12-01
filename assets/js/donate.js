/* Donation picker: cause → amount → name → WhatsApp pledge. No payment data touches this site.
   Text comes from the English or Urdu table depending on <html lang>. */
(function () {
  'use strict';
  var form = document.getElementById('picker'); if (!form) return;
  var $ = function (s) { return document.querySelector(s); };
  var UR = document.documentElement.lang === 'ur';
  var PRICES = { zakat: 0, teacher: 20000, alim: 30000, student: 9000, masjid: 0, water: 295000, 'sadqa-goat': 17000, 'sadqa-cow': 9999, general: 0 };
  var MONTHLY = { teacher: 1, alim: 1, student: 1 };
  var EN = {
    causes: {
      zakat:        ['Zakat', null, 'Zakat, kept separate and given only to eligible recipients.'],
      teacher:      ['Hifz & Nazira teacher salary', ['month', 'months'], 'Keeps a whole Nazira-e-Quran madrasa open'],
      alim:         ['Dars-e-Nizami teacher salary', ['month', 'months'], 'An Aalim teaching advanced Islamic studies'],
      student:      ['Student sponsorship', ['month', 'months'], 'Lodging, boarding, food and studies for one student'],
      masjid:       ['Masjid construction', null, 'Building and repairing masajid across Pakistan.'],
      water:        ['Solar water well, Tharparkar', ['well', 'wells'], 'A 200-ft bore, pump, solar panels and tank for a village'],
      'sadqa-goat': ['Sadqa goat', ['goat', 'goats'], 'Sacrificed and shared with needy families'],
      'sadqa-cow':  ['Sadqa cow share', ['share', 'shares'], 'One part of a cow, given as Sadaqah'],
      general:      ['General Sadaqah', null, 'Sadaqah, directed where it is needed most.']
    },
    unitPrice: function (u, p) { return u + ' × Rs ' + p; },
    line: function (n, name, desc) { return n + ' × ' + name + '. ' + desc + '.'; },
    monthly: ' Repeating every month.',
    bankZ: 'the MCB Zakat account', bank: 'Meezan or BankIslami',
    msg: function (o) {
      return 'Assalam o Alaikum. I would like to pledge Rs ' + o.total + ' for: ' + o.name + (o.units ? ' (' + o.units + ')' : '') + (o.monthly ? ', monthly' : '') + '.' +
        (o.who ? '\nName: ' + o.who : '') + (o.city ? '\nCity: ' + o.city : '') + (o.behalf ? '\nOn behalf of: ' + o.behalf : '') +
        '\nPlease share the account details and confirm. JazakAllah.';
    },
    noAmount: 'Please choose or enter an amount'
  };
  var URD = {
    causes: {
      zakat:        ['زکوٰۃ', null, 'زکوٰۃ الگ اکاؤنٹ میں رکھی جاتی ہے اور صرف مستحقین پر خرچ ہوتی ہے۔'],
      teacher:      ['حفظ و ناظرہ استاد کی تنخواہ', ['ماہ', 'ماہ'], 'ایک مکمل ناظرۂ قرآن مدرسہ جاری رہتا ہے'],
      alim:         ['درسِ نظامی استاد کی تنخواہ', ['ماہ', 'ماہ'], 'ایک عالم جو اعلیٰ دینی تعلیم دیتے ہیں'],
      student:      ['طالب علم کی کفالت', ['ماہ', 'ماہ'], 'ایک طالب علم کی رہائش، کھانا اور تعلیم'],
      masjid:       ['مسجد کی تعمیر', null, 'پورے پاکستان میں مساجد کی تعمیر و مرمت۔'],
      water:        ['شمسی کنواں، تھرپارکر', ['کنواں', 'کنویں'], 'ایک گاؤں کے لیے 200 فٹ بورنگ، پمپ، سولر پینل اور ٹینک'],
      'sadqa-goat': ['صدقے کا بکرا', ['بکرا', 'بکرے'], 'ذبح کر کے مستحق خاندانوں میں تقسیم'],
      'sadqa-cow':  ['صدقے کی گائے کا حصہ', ['حصہ', 'حصے'], 'گائے کا ایک حصہ، بطور صدقہ'],
      general:      ['عمومی صدقہ', null, 'صدقہ، جہاں سب سے زیادہ ضرورت ہو۔']
    },
    unitPrice: function (u, p) { return u + ' × ' + p + ' روپے'; },
    line: function (n, name, desc) { return n + ' × ' + name + '۔ ' + desc + '۔'; },
    monthly: ' ہر ماہ۔',
    bankZ: 'ایم سی بی زکوٰۃ اکاؤنٹ', bank: 'میزان یا بینک اسلامی',
    msg: function (o) {
      return 'السلام علیکم! میں ' + o.name + (o.units ? ' (' + o.units + ')' : '') + ' کے لیے ' + o.total + ' روپے' + (o.monthly ? ' ماہانہ' : '') + ' دینا چاہتا/چاہتی ہوں۔' +
        (o.who ? '\nنام: ' + o.who : '') + (o.city ? '\nشہر: ' + o.city : '') + (o.behalf ? '\nبطور ایصالِ ثواب: ' + o.behalf : '') +
        '\nبراہِ کرم اکاؤنٹ کی تفصیل بھیج کر تصدیق فرمائیں۔ جزاک اللہ۔';
    },
    noAmount: 'براہِ کرم رقم منتخب کریں یا درج کریں'
  };
  var L = UR ? URD : EN;
  var state = { cause: 'general', units: 1, freq: 'once', amount: 10000 };
  var fmt = function (n) { return n.toLocaleString('en-US'); };

  var q = new URLSearchParams(location.search).get('cause');
  if (q && PRICES.hasOwnProperty(q)) { state.cause = q; var r = document.getElementById('c-' + q); if (r) r.checked = true; }

  function current() {
    var c = L.causes[state.cause], price = PRICES[state.cause];
    return { name: c[0], unit: c[1], desc: c[2], price: price, monthly: !!MONTHLY[state.cause], zakat: state.cause === 'zakat' };
  }
  function render() {
    var c = current(), unitsMode = !!c.price;
    form.querySelector('[data-mode="units"]').hidden = !unitsMode;
    form.querySelector('[data-mode="amount"]').hidden = unitsMode;
    var fb = form.querySelectorAll('[data-freq]');
    fb.forEach(function (b) { b.disabled = !c.monthly; });
    if (!c.monthly) state.freq = 'once';
    fb.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-freq') === state.freq); });
    var unitWord = c.unit ? c.unit[state.units === 1 ? 0 : 1] : '';
    $('#unitLabel').textContent = c.unit ? L.unitPrice(unitWord, fmt(c.price)) : '';
    $('#units').textContent = state.units;
    var total = unitsMode ? c.price * state.units : state.amount;
    $('#total').textContent = fmt(total || 0);
    var line = unitsMode ? L.line(state.units, c.name, c.desc) : c.desc;
    if (state.freq === 'monthly') line += L.monthly;
    $('#sumLine').textContent = line;
    $('#sumBank').textContent = c.zakat ? L.bankZ : L.bank;
    var msg = L.msg({ total: fmt(total || 0), name: c.name, units: unitsMode ? state.units + ' ' + unitWord : '', monthly: state.freq === 'monthly',
      who: form.dname.value.trim(), city: form.dcity.value.trim(), behalf: form.dfor.value.trim() });
    $('#send').href = 'https://wa.me/923422211551?text=' + encodeURIComponent(msg);
  }

  form.addEventListener('change', function (e) {
    if (e.target.name === 'cause') { state.cause = e.target.value; state.units = 1; render(); }
  });
  form.addEventListener('input', function (e) {
    if (e.target.id === 'custom') {
      var v = parseInt(e.target.value.replace(/[^0-9]/g, ''), 10) || 0;
      e.target.value = v ? fmt(v) : '';
      state.amount = v;
      form.querySelectorAll('[data-amt]').forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
    }
    render();
  });
  form.addEventListener('click', function (e) {
    var s = e.target.closest('[data-step]'); if (s) { state.units = Math.max(1, Math.min(99, state.units + (+s.getAttribute('data-step')))); render(); }
    var a = e.target.closest('[data-amt]');
    if (a) { state.amount = +a.getAttribute('data-amt'); form.custom.value = ''; form.querySelectorAll('[data-amt]').forEach(function (b) { b.setAttribute('aria-pressed', b === a); }); render(); }
    var f = e.target.closest('[data-freq]'); if (f && !f.disabled) { state.freq = f.getAttribute('data-freq'); render(); }
  });
  $('#send').addEventListener('click', function (e) {
    var c = current(), total = c.price ? c.price * state.units : state.amount;
    if (!total) { e.preventDefault(); window.YQ && YQ.toast(L.noAmount); form.custom.focus(); }
  });
  render();
})();
