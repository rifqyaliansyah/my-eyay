// Ganti <i data-lucide="..."> menjadi ikon SVG
lucide.createIcons();

// ===== Menu mobile =====
(function () {
  const toggle = document.getElementById('menu-toggle');
  const menu = document.getElementById('mobile-menu');
  if (!toggle || !menu) return;

  const iconOpen = toggle.querySelector('[data-icon-open]');
  const iconClose = toggle.querySelector('[data-icon-close]');

  function setOpen(open) {
    menu.classList.toggle('hidden', !open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Tutup menu' : 'Buka menu');
    iconOpen && iconOpen.classList.toggle('hidden', open);
    iconClose && iconClose.classList.toggle('hidden', !open);
  }

  toggle.addEventListener('click', () => {
    setOpen(toggle.getAttribute('aria-expanded') !== 'true');
  });

  // Tutup saat link di menu diklik
  menu.addEventListener('click', (e) => {
    if (e.target.closest('a')) setOpen(false);
  });

  // Tutup dengan tombol Esc
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
      setOpen(false);
      toggle.focus();
    }
  });

  // Tutup otomatis kalau layar dilebarkan ke ukuran desktop
  window.matchMedia('(min-width: 1024px)').addEventListener('change', (e) => {
    if (e.matches) setOpen(false);
  });
})();

// ===== FAQ accordion =====
(function () {
  document.querySelectorAll('[data-accordion] button[aria-controls]').forEach((btn) => {
    const panel = document.getElementById(btn.getAttribute('aria-controls'));
    const icon = btn.querySelector('[data-faq-icon]');

    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', String(open));
      panel.hidden = !open;
      // Ikon "+" diputar 45° menjadi "×" saat terbuka (seperti di gambar)
      icon && icon.classList.toggle('rotate-45', open);
    });
  });
})();
