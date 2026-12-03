/* Vertex Freight fuel levy calculator. No dependencies. */
(function () {
  var root = document.getElementById('fuel-levy-tool');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var f = {
    base: $('fl-base'), now: $('fl-now'), share: $('fl-share'), rate: $('fl-rate'),
    net: $('fl-net'), ftc: $('fl-ftc'), km: $('fl-km'), use: $('fl-use')
  };
  var out = { levy: $('fl-levy'), dollars: $('fl-dollars'), change: $('fl-change'), formula: $('fl-formula'), trip: $('fl-trip') };
  var netBox = root.querySelector('.tf-net');
  var tripRow = root.querySelector('.out-trip');
  var defaults = {};
  Object.keys(f).forEach(function (k) { defaults[k] = f[k].type === 'checkbox' ? f[k].checked : f[k].value; });

  function n(el) { var v = parseFloat(el.value); return isFinite(v) ? v : NaN; }
  function fmt(v, d) { return v.toLocaleString('en-AU', { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function money(v) { return (v < 0 ? '-$' : '$') + fmt(Math.abs(v), 2); }

  function calc() {
    var base = n(f.base), now = n(f.now), share = n(f.share), rate = n(f.rate), net = f.net.checked, ftc = n(f.ftc);
    netBox.hidden = !net;
    if (!(base > 0) || !(now >= 0) || !(share >= 0)) {
      out.levy.textContent = '–';
      out.dollars.textContent = 'Enter a base price, current price and fuel share.';
      out.change.textContent = ''; out.formula.textContent = ''; tripRow.hidden = true;
      return;
    }
    var b = base, c = now, unit = 'c/L';
    if (net) {
      if (!(ftc >= 0)) ftc = 0;
      b = base / 1.1 - ftc; c = now / 1.1 - ftc; unit = 'c/L net';
    }
    if (!(b > 0)) {
      out.levy.textContent = '–';
      out.dollars.textContent = 'The base price must be higher than the fuel tax credit.';
      out.change.textContent = ''; out.formula.textContent = ''; tripRow.hidden = true;
      return;
    }
    var rise = (c - b) / b;
    var levy = rise * share;               // percent
    out.levy.textContent = fmt(levy, 1) + '%';
    out.levy.classList.toggle('neg', levy < 0);
    if (rate > 0) {
      var add = rate * levy / 100;
      out.dollars.textContent = levy >= 0
        ? 'On a ' + money(rate) + ' charge, add ' + money(add) + ', for ' + money(rate + add) + ' in total.'
        : 'Fuel is below your base price. If your agreement applies a negative levy, take ' + money(-add) + ' off a ' + money(rate) + ' charge.';
    } else {
      out.dollars.textContent = '';
    }
    out.change.textContent = (c - b >= 0 ? '+' : '') + fmt(c - b, 1) + ' ' + unit + ' (' + (rise >= 0 ? '+' : '') + fmt(rise * 100, 1) + '%)';
    out.formula.textContent = '(' + fmt(c, 1) + ' − ' + fmt(b, 1) + ') ÷ ' + fmt(b, 1) + ' × ' + fmt(share, 0) + '% = ' + fmt(levy, 1) + '%';
    var km = n(f.km), use = n(f.use);
    if (km > 0 && use > 0) {
      var litres = km * use / 100;
      var extra = litres * (c - b) / 100;  // dollars
      tripRow.hidden = false;
      out.trip.textContent = fmt(litres, 0) + ' L of fuel. ' + (extra >= 0 ? 'Extra fuel cost against the base price: ' : 'Fuel saving against the base price: ') +
        money(Math.abs(extra)) + ', or ' + money(Math.abs(extra) / km) + ' per km.';
    } else {
      tripRow.hidden = true;
    }
  }

  Object.keys(f).forEach(function (k) {
    f[k].addEventListener('input', calc);
    f[k].addEventListener('change', calc);
  });
  $('fl-reset').addEventListener('click', function () {
    Object.keys(f).forEach(function (k) { if (f[k].type === 'checkbox') f[k].checked = defaults[k]; else f[k].value = defaults[k]; });
    calc();
  });
  $('fl-copy').addEventListener('click', function () {
    var text = 'Fuel levy: ' + out.levy.textContent + '\n' + out.formula.textContent + '\n' + out.dollars.textContent +
      '\nCalculated with the Vertex Freight fuel levy calculator: ' + location.href.split('#')[0];
    var btn = this;
    var done = function () { var t = btn.textContent; btn.textContent = 'Copied'; setTimeout(function () { btn.textContent = t; }, 1600); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { window.prompt('Copy the result:', text); });
    else window.prompt('Copy the result:', text);
  });
  calc();
})();
