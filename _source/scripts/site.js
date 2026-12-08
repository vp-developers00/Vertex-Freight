(function () {
  var body = document.body;
  var toggle = document.querySelector('.nav-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var open = body.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && body.classList.contains('nav-open')) {
      body.classList.remove('nav-open');
      if (toggle) { toggle.setAttribute('aria-expanded', 'false'); toggle.focus(); }
    }
  });
  Array.prototype.forEach.call(document.querySelectorAll('.sub-toggle'), function (btn) {
    btn.addEventListener('click', function () {
      var li = btn.closest('.has-sub');
      var open = li.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  // Mark the form as filled in by a person (most spam bots never trigger these events).
  Array.prototype.forEach.call(document.querySelectorAll('form.quote-form'), function (fm) {
    var js = fm.querySelector('input[name="vf_js"]');
    if (!js) return;
    var mark = function () { js.value = 'ok'; };
    ['pointerdown', 'keydown', 'input', 'touchstart'].forEach(function (ev) { fm.addEventListener(ev, mark, { passive: true }); });
  });

  // Driver application: check the resume before sending, so a large or unsupported file is caught straight away.
  Array.prototype.forEach.call(document.querySelectorAll('form.driver-form input[type="file"]'), function (inp) {
    inp.addEventListener('change', function () {
      var f = inp.files && inp.files[0], err = '';
      if (f && !/\.(pdf|docx)$/i.test(f.name)) err = 'Please choose a PDF or Word (.docx) file.';
      else if (f && f.size > 5 * 1024 * 1024) err = 'This file is larger than 5 MB. Please choose a smaller file, or send the form without it.';
      inp.setCustomValidity(err);
      if (err) inp.reportValidity();
    });
  });

  // NSW map: highlight the trips from one start point.
  Array.prototype.forEach.call(document.querySelectorAll('.map-chips'), function (group) {
    var map = group.parentNode.querySelector('.nswmap');
    if (!map) return;
    group.addEventListener('click', function (e) {
      var btn = e.target.closest('.map-chip');
      if (!btn) return;
      var base = btn.getAttribute('data-base');
      if (base === 'all') map.removeAttribute('data-active'); else map.setAttribute('data-active', base);
      Array.prototype.forEach.call(group.querySelectorAll('.map-chip'), function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
    });
  });

  // Prefill the quote form when a visitor arrives from one of the free tools.
  var qf = document.querySelector('form.quote-form');

  // A rigid truck has no trailer: answer the trailer question for the visitor, and undo it if they change truck.
  var qc = qf && qf.querySelector('#q-combo'), qt = qf && qf.querySelector('#q-trailer');
  var syncTrailer = function () {
    if (!qc || !qt) return;
    var rigid = qc.value.indexOf('Rigid') === 0, none = 'No trailer needed (rigid truck)';
    if (rigid) qt.value = none;
    else if (qt.value === none) qt.value = 'Not sure yet';
  };
  if (qc && qt) qc.addEventListener('change', syncTrailer);
  if (qf && window.URLSearchParams) {
    var qs = new URLSearchParams(window.location.search);
    var put = function (sel, v) {
      var f = qf.querySelector(sel);
      if (f && v && !f.value) f.value = v.slice(0, f.maxLength > 0 ? f.maxLength : 3000);
    };
    put('#q-freight', qs.get('vf_freight'));
    put('#q-weight', qs.get('vf_weight'));
    var combo = qs.get('vf_combo'), cs = qf.querySelector('#q-combo');
    if (combo && cs) {
      Array.prototype.forEach.call(cs.options, function (o) { if (o.text.indexOf(combo) === 0) cs.value = o.value; });
      syncTrailer();
    }
  }

  // Static preview only: forms with data-mailto open the visitor's email app.
  // The WordPress theme posts the forms to the server and emails them instead.
  Array.prototype.forEach.call(document.querySelectorAll('form.quote-form[data-mailto]'), function (form) {
    var driver = form.getAttribute('data-kind') === 'driver';
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = form.querySelector('.form-msg');
      if (!form.checkValidity()) {
        msg.className = 'form-msg err';
        msg.textContent = driver
          ? 'Please fill in your name, suburb, phone, a valid email address and your driving experience, and tick the consent box.'
          : 'Please fill in your name, phone and a valid email address.';
        var bad = form.querySelector(':invalid');
        if (bad) bad.focus();
        return;
      }
      var d = new FormData(form);
      if (d.get('website')) return;
      var labels = driver
        ? { name: 'Name', suburb: 'Suburb', phone: 'Phone', email: 'Email', trucks: 'Trucks driven', work: 'Work wanted',
          start: 'Can start', shifts: 'Days and shifts', experience: 'Driving experience' }
        : { name: 'Name', company: 'Company', phone: 'Phone', email: 'Email', service: 'Service', combination: 'Combination', trailer: 'Trailer',
          pickup: 'Pickup', delivery: 'Delivery', date: 'Preferred date', weight: 'Approx. weight', freight: 'Freight details' };
      var lines = [];
      Object.keys(labels).forEach(function (k) {
        var v = (d.get(k) || '').toString().trim();
        if (v) lines.push(labels[k] + ': ' + v);
      });
      var subject = driver ? 'Driver application: ' + d.get('name') : 'Quote request: ' + (d.get('service') || 'Transport') + ' (' + d.get('name') + ')';
      msg.className = 'form-msg';
      msg.textContent = 'Your email app should now open with these details ready to send. If it does not, email ' +
        form.getAttribute('data-mailto') + ' or call 0448 305 167.';
      window.location.href = 'mailto:' + form.getAttribute('data-mailto') + '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(lines.join('\n'));
    });
  });
})();
