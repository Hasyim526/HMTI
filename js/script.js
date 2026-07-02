/* =====================================================
   HMTI WEBSITE - SCRIPT.JS
   - Toggle menu mobile
   - Navbar glass saat discroll
   - Animasi scroll-reveal (dengan efek stagger otomatis)
   - Tombol kembali ke atas
   Catatan: foto pengurus TIDAK bisa diganti dari browser.
   Foto diatur lewat kode: ganti file di assets/photos/ atau
   ubah atribut src pada tag <img> di file HTML terkait.
===================================================== */

document.addEventListener('DOMContentLoaded', () => {
  initMobileMenu();
  markActiveNav();
  initNavbarScroll();
  initScrollReveal();
  initBackToTop();
});

/* ---------- MENU MOBILE ---------- */
function initMobileMenu() {
  const toggle = document.querySelector('.nav-toggle');
  const links = document.querySelector('.nav-links');
  if (!toggle || !links) return;

  toggle.addEventListener('click', () => {
    links.classList.toggle('open');
  });

  links.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => links.classList.remove('open'));
  });
}

/* ---------- TANDAI MENU AKTIF ---------- */
function markActiveNav() {
  const current = window.location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-links a').forEach(link => {
    const href = link.getAttribute('href');
    if (href === current) link.classList.add('active');
  });
}

/* ---------- NAVBAR GLASS SAAT SCROLL ---------- */
function initNavbarScroll() {
  const nav = document.querySelector('.navbar');
  if (!nav) return;
  const toggleClass = () => {
    if (window.scrollY > 40) nav.classList.add('scrolled');
    else nav.classList.remove('scrolled');
  };
  toggleClass();
  window.addEventListener('scroll', toggleClass, { passive: true });
}

/* ---------- ANIMASI MUNCUL SAAT DI-SCROLL (dengan stagger) ---------- */
function initScrollReveal() {
  const targets = document.querySelectorAll(
    '.division-card, .member-card, .section-heading, .page-header .container'
  );
  targets.forEach(el => el.classList.add('reveal'));

  if (!('IntersectionObserver' in window)) {
    targets.forEach(el => el.classList.add('in-view'));
    return;
  }

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('in-view');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.15, rootMargin: '0px 0px -40px 0px' });

  targets.forEach(el => observer.observe(el));
}

/* ---------- TOMBOL KEMBALI KE ATAS ---------- */
function initBackToTop() {
  const btn = document.querySelector('.back-to-top');
  if (!btn) return;

  const toggleVisibility = () => {
    if (window.scrollY > 500) btn.classList.add('show');
    else btn.classList.remove('show');
  };
  toggleVisibility();
  window.addEventListener('scroll', toggleVisibility, { passive: true });

  btn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}
