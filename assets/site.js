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

  // Static preview only: forms with data-mailto open the visitor's email app.
  // The WordPress theme posts the form to the server and emails it instead.
  var form = document.querySelector('form.quote-form[data-mailto]');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = form.querySelector('.form-msg');
      if (!form.checkValidity()) {
        msg.className = 'form-msg err';
        msg.textContent = 'Please fill in your name, phone and a valid email address.';
        var bad = form.querySelector(':invalid');
        if (bad) bad.focus();
        return;
      }
      var d = new FormData(form);
      if (d.get('website')) return;
      var labels = { name: 'Name', company: 'Company', phone: 'Phone', email: 'Email', service: 'Service', combination: 'Combination',
        pickup: 'Pickup', delivery: 'Delivery', date: 'Preferred date', weight: 'Approx. weight', freight: 'Freight details' };
      var lines = [];
      Object.keys(labels).forEach(function (k) {
        var v = (d.get(k) || '').toString().trim();
        if (v) lines.push(labels[k] + ': ' + v);
      });
      var subject = 'Quote request: ' + (d.get('service') || 'Transport') + ' (' + d.get('name') + ')';
      msg.className = 'form-msg';
      msg.textContent = 'Your email app should now open with these details ready to send. If it does not, email ' +
        form.getAttribute('data-mailto') + ' or call 0470 388 214.';
      window.location.href = 'mailto:' + form.getAttribute('data-mailto') + '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(lines.join('\n'));
    });
  }
})();
