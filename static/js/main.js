/* ═══════════════════════════════════════════════
   CHA KOBO – main.js
   ═══════════════════════════════════════════════ */

document.addEventListener('DOMContentLoaded', function () {

  /* ── 1. NAVBAR SCROLL ── */
  const nav = document.querySelector('.navbar-ck');
  window.addEventListener('scroll', () => {
    if (nav) nav.classList.toggle('scrolled', window.scrollY > 50);
  }, { passive: true });

  /* ── 2. HERO SLIDER ── */
  const slides = document.querySelectorAll('.hero-slide');
  const dots   = document.querySelectorAll('.hero-dot');
  const prevBtn = document.querySelector('.hero-prev');
  const nextBtn = document.querySelector('.hero-next');

  if (slides.length) {
    let current = 0;
    function goTo(n) {
      slides[current].classList.remove('active');
      dots[current]?.classList.remove('active');
      current = (n + slides.length) % slides.length;
      slides[current].classList.add('active');
      dots[current]?.classList.add('active');
    }
    dots.forEach((d, i) => d.addEventListener('click', () => goTo(i)));
    nextBtn?.addEventListener('click', () => goTo(current + 1));
    prevBtn?.addEventListener('click', () => goTo(current - 1));
    setInterval(() => goTo(current + 1), 5000);
    slides[0].classList.add('active');
    dots[0]?.classList.add('active');
  }

  /* ── 3. SCROLL FADE-IN ── */
  const fadeTargets = document.querySelectorAll(
    '.menu-card, .product-card, .news-card, ' +
    '.section-title, .section-label, .story-point, ' +
    '.about-preview .col-lg-6, ' +
    '.cta-banner h2, .cta-banner p'
  );

  if ('IntersectionObserver' in window) {
    // Đặt trạng thái ẩn ban đầu
    fadeTargets.forEach((el, i) => {
      el.style.opacity = '0';
      el.style.transform = 'translateY(30px)';
      el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
      el.style.transitionDelay = (i % 4) * 0.1 + 's';
    });

    const fadeObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.style.opacity = '1';
          entry.target.style.transform = 'translateY(0)';
          fadeObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });

    fadeTargets.forEach(el => fadeObserver.observe(el));
  }

  /* ── 4. PARALLAX HERO ── */
  const heroImgs = document.querySelectorAll('.hero-slide img');
  if (heroImgs.length) {
    window.addEventListener('scroll', () => {
      const y = window.scrollY;
      heroImgs.forEach(img => {
        img.style.transform = `translateY(${y * 0.3}px)`;
      });
    }, { passive: true });
  }

  /* ── 5. COUNTER ANIMATION ── */
  const counters = document.querySelectorAll('[data-count]');
  if (counters.length && 'IntersectionObserver' in window) {
    function animCount(el) {
      const target  = +el.dataset.count;
      const suffix  = el.dataset.suffix || '';
      const dur     = 1600;
      const tick    = 16;
      const inc     = target / (dur / tick);
      let cur = 0;
      const timer = setInterval(() => {
        cur += inc;
        if (cur >= target) { cur = target; clearInterval(timer); }
        el.textContent = Math.floor(cur).toLocaleString('vi') + suffix;
      }, tick);
    }
    const cntObserver = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) { animCount(e.target); cntObserver.unobserve(e.target); }
      });
    }, { threshold: 0.5 });
    counters.forEach(el => cntObserver.observe(el));
  }

  /* ── 6. PAGE TRANSITION ── */
  const overlay = document.getElementById('ck-page-overlay');
  if (overlay) {
    // Fade out overlay khi page đã load → hiện nội dung
    overlay.style.opacity = '0';
    overlay.style.pointerEvents = 'none';

    // Intercept link clicks → fade out trước khi chuyển trang
    document.querySelectorAll('a[href]').forEach(link => {
      const href = link.getAttribute('href');
      if (
        href &&
        !href.startsWith('#') &&
        !href.startsWith('http') &&
        !href.startsWith('mailto') &&
        !href.startsWith('javascript') &&
        !link.target
      ) {
        link.addEventListener('click', function (e) {
          e.preventDefault();
          const dest = this.href;
          overlay.style.transition = 'opacity 0.35s ease';
          overlay.style.opacity = '1';
          overlay.style.pointerEvents = 'all';
          setTimeout(() => { window.location.href = dest; }, 360);
        });
      }
    });
  }

});
