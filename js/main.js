// Nav toggle
(function () {
  var toggle = document.getElementById('nav-toggle');
  var nav = document.getElementById('main-nav');
  if (!toggle || !nav) return;
  toggle.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  nav.querySelectorAll('a').forEach(function (a) {
    a.addEventListener('click', function () {
      nav.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    });
  });
})();

// Gallery lightbox
(function () {
  var items = document.querySelectorAll('.gallery-item');
  var lightbox = document.getElementById('lightbox');
  if (!items.length || !lightbox) return;
  var img = document.getElementById('lightbox-img');
  var caption = document.getElementById('lightbox-caption');
  var closeBtn = document.getElementById('lightbox-close');

  function open(src, cap) {
    img.src = src;
    img.alt = cap || '';
    caption.textContent = cap || '';
    lightbox.hidden = false;
    document.body.style.overflow = 'hidden';
  }
  function close() {
    lightbox.hidden = true;
    img.src = '';
    document.body.style.overflow = '';
  }
  items.forEach(function (item) {
    item.addEventListener('click', function () {
      open(item.getAttribute('data-src'), item.getAttribute('data-caption'));
    });
  });
  closeBtn.addEventListener('click', close);
  lightbox.addEventListener('click', function (e) {
    if (e.target === lightbox) close();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !lightbox.hidden) close();
  });
})();

// Booking form -> Netlify Forms AJAX submit + modal confirmation
(function () {
  var form = document.getElementById('booking-form');
  var modal = document.getElementById('form-modal');
  if (!form || !modal) return;
  var title = document.getElementById('form-modal-title');
  var message = document.getElementById('form-modal-message');
  var closeBtn = document.getElementById('form-modal-close');
  var okBtn = document.getElementById('form-modal-ok');

  function encode(data) {
    return Object.keys(data)
      .map(function (k) { return encodeURIComponent(k) + '=' + encodeURIComponent(data[k]); })
      .join('&');
  }
  function showModal(success) {
    title.textContent = success ? 'Request Sent' : 'Something Went Wrong';
    message.textContent = success
      ? "Thank you — our team will contact you shortly to confirm your appointment."
      : 'Please try again, or reach us directly via WhatsApp.';
    title.style.color = success ? '' : '#C0392B';
    modal.hidden = false;
  }
  function hideModal() { modal.hidden = true; }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var data = {};
    new FormData(form).forEach(function (v, k) { data[k] = v; });
    fetch('/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: encode(data),
    })
      .then(function () { showModal(true); form.reset(); })
      .catch(function () { showModal(false); });
  });
  closeBtn.addEventListener('click', hideModal);
  okBtn.addEventListener('click', hideModal);
  modal.addEventListener('click', function (e) { if (e.target === modal) hideModal(); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !modal.hidden) hideModal();
  });
})();
