/* Vertex Freight fuel levy calculator. Two methods: fuel use (litres per km against the rate per km)
   and fuel share (percentage of the rate). No dependencies. */
(function () {
  var root = document.getElementById('fuel-levy-tool');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var f = {
    base: $('fl-base'), now: $('fl-now'), kmpl: $('fl-kmpl'), basis: $('fl-basis'), hr: $('fl-hr'), hours: $('fl-hours'),
    shiftkm: $('fl-shiftkm'), perkm: $('fl-perkm'), share: $('fl-share'), rate: $('fl-rate'), net: $('fl-net'), ftc: $('fl-ftc'),
    km: $('fl-km'), use: $('fl-use'), step: $('fl-step')
  };
  var out = { levy: $('fl-levy'), dollars: $('fl-dollars'), change: $('fl-change'), extra: $('fl-extra'), formula: $('fl-formula'),
    eq: $('fl-eqshare'), trip: $('fl-trip'), kmplNote: $('fl-kmpl-note'), tbody: $('fl-table-body') };
  var methods = root.querySelectorAll('input[name="fl-method"]');
  var netBox = root.querySelector('.tf-net');
  var tripRow = root.querySelector('.out-trip');
  var table = $('fl-table'), tableBtn = $('fl-table-btn');
  var defaults = {};
  Object.keys(f).forEach(function (k) { defaults[k] = f[k].type === 'checkbox' ? f[k].checked : f[k].value; });

  function method() { for (var i = 0; i < methods.length; i++) if (methods[i].checked) return methods[i].value; return 'use'; }
  function n(el) { var v = parseFloat(el.value); return isFinite(v) ? v : NaN; }
  function fmt(v, d) { return v.toLocaleString('en-AU', { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function money(v) { return (v < 0 ? '-$' : '$') + fmt(Math.abs(v), 2); }
  function show(sel, on) { Array.prototype.forEach.call(root.querySelectorAll(sel), function (el) { el.hidden = !on; }); }

  // Levy in percent for a given current price, or null if the inputs are incomplete.
  function model() {
    var m = method(), base = n(f.base), net = f.net.checked;
    if (!(base > 0)) return { err: 'Enter the base fuel price.' };
    if (m === 'use') {
      var kmpl = n(f.kmpl);
      if (!(kmpl > 0)) return { err: 'Enter your truck\'s fuel use in km per litre.' };
      var perKm, rateTxt;
      if (f.basis.value === 'hour') {
        var hr = n(f.hr), hours = n(f.hours), skm = n(f.shiftkm);
        if (!(hr > 0) || !(hours > 0) || !(skm > 0)) return { err: 'Enter the hourly rate, shift hours and shift km.' };
        perKm = hr * hours / skm;
        rateTxt = money(hr) + ' × ' + fmt(hours, hours % 1 ? 1 : 0) + ' h ÷ ' + fmt(skm, 0) + ' km = ' + money(perKm) + '/km';
      } else {
        perKm = n(f.perkm);
        if (!(perKm > 0)) return { err: 'Enter your rate per km.' };
        rateTxt = '';
      }
      var lpk = 1 / kmpl, gst = net ? 1.1 : 1;
      return {
        m: m, base: base, perKm: perKm, lpk: lpk, rateTxt: rateTxt, gst: gst,
        levy: function (price) { return ((price - base) / gst) * lpk / 100 / perKm * 100; },
        eqShare: (base / gst) * lpk / 100 / perKm * 100
      };
    }
    var share = n(f.share), ftc = net ? Math.max(0, n(f.ftc) || 0) : 0;
    if (!(share >= 0)) return { err: 'Enter the fuel share of your rate.' };
    var adj = function (p) { return net ? p / 1.1 - ftc : p; };
    if (!(adj(base) > 0)) return { err: 'The base price must be higher than the fuel tax credit.' };
    return { m: m, base: base, share: share, adj: adj, levy: function (price) { return (adj(price) - adj(base)) / adj(base) * share; } };
  }

  function calc() {
    var m = method();
    show('[data-method="use"]', m === 'use');
    show('[data-method="share"]', m === 'share');
    show('.out-use', m === 'use');
    show('[data-basis="hour"]', f.basis.value === 'hour');
    show('[data-basis="km"]', f.basis.value === 'km');
    netBox.hidden = !f.net.checked;
    var kmpl = n(f.kmpl);
    out.kmplNote.textContent = kmpl > 0 ? 'That is ' + fmt(100 / kmpl, 1) + ' L/100 km, or ' + fmt(1 / kmpl, 3) + ' L per km.' : '';

    var md = model(), now = n(f.now);
    if (md.err || !(now >= 0)) {
      out.levy.textContent = '–';
      out.dollars.textContent = md.err || 'Enter the current fuel price.';
      out.change.textContent = out.extra.textContent = out.formula.textContent = out.eq.textContent = '';
      tripRow.hidden = true; renderTable(null); return;
    }
    var levy = md.levy(now);
    out.levy.textContent = fmt(levy, 1) + '%';
    out.levy.classList.toggle('neg', levy < 0);
    var diff = now - md.base;
    out.change.textContent = (diff >= 0 ? '+' : '') + fmt(diff, 1) + ' c/L (' + (diff >= 0 ? '+' : '') + fmt(diff / md.base * 100, 1) + '%)';

    if (md.m === 'use') {
      var extraKm = (diff / md.gst) * md.lpk / 100;   // dollars per km
      out.extra.textContent = money(extraKm) + ' per km' + (f.basis.value === 'hour' ? ', or ' + money(extraKm * n(f.shiftkm)) + ' on a ' + fmt(n(f.shiftkm), 0) + ' km shift' : '') + (md.gst > 1 ? ' (ex GST)' : '');
      var cents = (diff / md.gst) * md.lpk;
      out.formula.textContent = (md.rateTxt ? 'Rate: ' + md.rateTxt + '. ' : '') +
        'Extra fuel: ' + fmt(diff, 1) + ' c/L' + (md.gst > 1 ? ' ÷ 1.1' : '') + ' ÷ ' + fmt(n(f.kmpl), 1) + ' km/L = ' + fmt(cents, 1) + ' c/km. ' +
        'Levy: ' + fmt(cents, 1) + ' c/km ÷ ' + fmt(md.perKm * 100, 0) + ' c/km = ' + fmt(levy, 1) + '%';
      out.eq.textContent = fmt(md.eqShare, 1) + '%';
      if (f.basis.value === 'hour') {
        var shift = n(f.hr) * n(f.hours);
        out.dollars.textContent = levy >= 0 ? 'Add ' + fmt(levy, 1) + '% to each invoice. On a ' + money(shift) + ' shift, that is ' + money(shift * levy / 100) + '.'
          : 'Fuel is below your base price. If your agreement applies a negative levy, take ' + fmt(-levy, 1) + '% off.';
      } else {
        out.dollars.textContent = levy >= 0 ? 'Add ' + fmt(levy, 1) + '% to each invoice. On 100 km at ' + money(md.perKm) + '/km, that is ' + money(md.perKm * levy) + '.'
          : 'Fuel is below your base price. If your agreement applies a negative levy, take ' + fmt(-levy, 1) + '% off.';
      }
      tripRow.hidden = true;
    } else {
      var rate = n(f.rate);
      if (rate > 0) {
        var add = rate * levy / 100;
        out.dollars.textContent = levy >= 0 ? 'On a ' + money(rate) + ' charge, add ' + money(add) + ', for ' + money(rate + add) + ' in total.'
          : 'Fuel is below your base price. If your agreement applies a negative levy, take ' + money(-add) + ' off a ' + money(rate) + ' charge.';
      } else { out.dollars.textContent = ''; }
      var b = md.adj(md.base), c = md.adj(now);
      out.formula.textContent = '(' + fmt(c, 1) + ' − ' + fmt(b, 1) + ') ÷ ' + fmt(b, 1) + ' × ' + fmt(md.share, 0) + '% = ' + fmt(levy, 1) + '%' + (f.net.checked ? ' (net prices)' : '');
      var km = n(f.km), use = n(f.use);
      if (km > 0 && use > 0) {
        var litres = km * use / 100, extra = litres * (c - b) / 100;
        tripRow.hidden = false;
        out.trip.textContent = fmt(litres, 0) + ' L of fuel. ' + (extra >= 0 ? 'Extra fuel cost against the base price: ' : 'Fuel saving against the base price: ') +
          money(Math.abs(extra)) + ', or ' + money(Math.abs(extra) / km) + ' per km.';
      } else { tripRow.hidden = true; }
    }
    renderTable(md);
  }

  function bands(md) {
    var step = +f.step.value || 10, now = n(f.now);
    var lo = Math.floor(Math.min(md.base, now >= 0 ? now : md.base) / step) * step;
    var hi = Math.max(md.base, now >= 0 ? now : md.base) + step * (step === 5 ? 12 : 6);
    var rows = [];
    for (var p = lo; p < hi && rows.length < 60; p += step) rows.push({ from: p, to: p + step - 0.1, levy: md.levy(p + step / 2), cur: now >= p && now < p + step });
    return rows;
  }
  function basisText(md) {
    if (md.m === 'use') return 'Worked out with the fuel use method: base price ' + fmt(md.base, 1) + ' c/L, truck fuel use ' + fmt(n(f.kmpl), 1) + ' km/L, rate ' + money(md.perKm) + ' per km' + (md.gst > 1 ? ', prices ex GST' : '') + '.';
    return 'Worked out with the fuel share method: base price ' + fmt(md.base, 1) + ' c/L, fuel share ' + fmt(md.share, 0) + '% of the rate' + (f.net.checked ? ', net of GST and fuel tax credits' : '') + '.';
  }
  function renderTable(md) {
    if (table.hidden) return;
    var basis = $('fl-table-basis');
    if (!md || md.err) { basis.textContent = ''; out.tbody.innerHTML = '<tr><td colspan="2">Fill in the calculator to make a table.</td></tr>'; return; }
    basis.textContent = basisText(md);
    out.tbody.innerHTML = bands(md).map(function (r) {
      return '<tr' + (r.cur ? ' class="is-cur"' : '') + '><td>' + fmt(r.from, 1) + ' to ' + fmt(r.to, 1) + (r.cur ? ' <span>this week</span>' : '') + '</td><td>' + fmt(r.levy, 1) + '%</td></tr>';
    }).join('');
  }
  function copyText(text, btn) {
    var done = function () { var t = btn.textContent; btn.textContent = 'Copied'; setTimeout(function () { btn.textContent = t; }, 1600); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { window.prompt('Copy:', text); });
    else window.prompt('Copy:', text);
  }

  Object.keys(f).forEach(function (k) { f[k].addEventListener('input', calc); f[k].addEventListener('change', calc); });
  Array.prototype.forEach.call(methods, function (r) { r.addEventListener('change', calc); });
  tableBtn.addEventListener('click', function () {
    table.hidden = !table.hidden;
    tableBtn.setAttribute('aria-expanded', table.hidden ? 'false' : 'true');
    tableBtn.textContent = table.hidden ? 'Make a levy table' : 'Hide levy table';
    calc();
    if (!table.hidden) table.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  });
  $('fl-table-copy').addEventListener('click', function () {
    var md = model(); if (md.err) return;
    var lines = ['Fuel price (c/L)\tFuel levy'];
    bands(md).forEach(function (r) { lines.push(fmt(r.from, 1) + ' to ' + fmt(r.to, 1) + '\t' + fmt(r.levy, 1) + '%'); });
    copyText(lines.join('\n'), this);
  });
  $('fl-table-print').addEventListener('click', function () {
    document.body.classList.add('fl-printing');
    window.print();
    setTimeout(function () { document.body.classList.remove('fl-printing'); }, 500);
  });
  window.addEventListener('afterprint', function () { document.body.classList.remove('fl-printing'); });
  $('fl-reset').addEventListener('click', function () {
    Object.keys(f).forEach(function (k) { if (f[k].type === 'checkbox') f[k].checked = defaults[k]; else f[k].value = defaults[k]; });
    methods[0].checked = true;
    calc();
  });
  $('fl-copy').addEventListener('click', function () {
    var text = 'Fuel levy: ' + out.levy.textContent + '\n' + out.formula.textContent + '\n' + out.dollars.textContent +
      '\nWorked out with the Vertex Freight fuel levy calculator: ' + location.href.split('#')[0];
    copyText(text, this);
  });
  calc();
})();
