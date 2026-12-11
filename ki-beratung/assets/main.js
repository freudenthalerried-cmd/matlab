(function () {
  var cfg = window.SITE_CONFIG || {};

  // Mobiles Menü
  var btn = document.querySelector('.menu-btn'), nav = document.querySelector('.main-nav');
  if (btn) btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
  });

  // Termin-Button nur zeigen, wenn Link konfiguriert
  document.querySelectorAll('[data-calendly]').forEach(function (el) {
    if (cfg.calendlyUrl) { el.href = cfg.calendlyUrl; el.hidden = false; } else { el.hidden = true; }
  });

  var form = document.querySelector('form.lead-form');
  if (!form) return;

  // Thema aus URL vorauswählen (?thema=email|rechnung|angebot|buero|dsgvo) + Herkunft merken
  var params = new URLSearchParams(location.search);
  var thema = params.get('thema');
  if (thema) {
    var box = form.querySelector('input[name="themen"][value="' + thema + '"]');
    if (box) box.checked = true;
  }
  var src = form.querySelector('input[name="quelle"]');
  if (src) src.value = (thema ? 'Artikel: ' + thema : 'direkt') + ' | Referrer: ' + (document.referrer || '-');

  var msg = form.querySelector('.form-msg');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (form.querySelector('.hp input').value) return; // Spam-Bot
    msg.className = 'form-msg'; msg.textContent = '';

    if (!cfg.formEndpoint || /DEINE-FORM-ID/.test(cfg.formEndpoint)) {
      msg.className = 'form-msg err';
      msg.textContent = 'Formular noch nicht verbunden (assets/config.js → formEndpoint eintragen).';
      return;
    }
    var data = new FormData(form);
    var themen = data.getAll('themen').join(', ');
    data.delete('themen'); data.append('themen', themen);
    data.append('_subject', 'Neue KI-Check-Anfrage: ' + (data.get('firma') || data.get('name')));
    data.append('_template', 'table'); data.append('_captcha', 'false'); data.append('_replyto', data.get('email'));
    data.delete('website');

    var submit = form.querySelector('button[type="submit"]');
    submit.disabled = true; submit.textContent = 'Wird gesendet …';
    fetch(cfg.formEndpoint, { method: 'POST', body: data, headers: { 'Accept': 'application/json' } })
      .then(function (r) {
        if (!r.ok) throw new Error(r.status);
        return r.json().catch(function () { return {}; });
      })
      .then(function (j) {
        if (j && (j.success === false || j.success === 'false')) throw new Error(j.message || 'abgelehnt');
        form.reset();
        msg.className = 'form-msg ok';
        msg.textContent = 'Danke! Ihre Anfrage ist angekommen. Sie hören innerhalb von 24 Stunden (werktags) von mir.';
        if (window.gtag) gtag('event', 'generate_lead');
      })
      .catch(function () {
        msg.className = 'form-msg err';
        msg.textContent = 'Senden fehlgeschlagen. Bitte versuchen Sie es erneut oder rufen Sie an.';
      })
      .finally(function () { submit.disabled = false; submit.textContent = 'Kostenlosen KI-Check anfragen'; });
  });
})();
