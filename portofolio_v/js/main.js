(function () {
  'use strict';

  /* =============================================
     STATE
     ============================================= */
  let currentLang = localStorage.getItem('floria-lang') || 'id';
  let currentTheme = localStorage.getItem('floria-theme') || null;

  /* =============================================
     THEME SYSTEM
     ============================================= */
  function initTheme() {
    if (currentTheme) {
      document.documentElement.setAttribute('data-theme', currentTheme);
    } else {
      var prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
      document.documentElement.setAttribute('data-theme', prefersDark ? 'dark' : 'light');
    }
  }

  function toggleTheme() {
    var current = document.documentElement.getAttribute('data-theme');
    var next = current === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    localStorage.setItem('floria-theme', next);
  }

  /* =============================================
     LANGUAGE SYSTEM
     ============================================= */
  function t(key) {
    if (!TRANSLATIONS) return key;
    var entry = TRANSLATIONS[key];
    if (!entry) return key;
    return entry[currentLang] || entry.id || key;
  }

  function applyLanguage() {
    document.documentElement.lang = currentLang;

    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var key = el.getAttribute('data-i18n');
      var val = t(key);
      if (val) el.textContent = val;
    });

    document.querySelectorAll('[data-lang-opt]').forEach(function (opt) {
      opt.classList.toggle('active', opt.getAttribute('data-lang-opt') === currentLang);
    });

    renderStats();
    renderProjects();
    renderSkills();
    renderTimeline();
    localStorage.setItem('floria-lang', currentLang);
  }

  /* =============================================
     RENDER: STATS
     ============================================= */
  function renderStats() {
    var grid = document.getElementById('stats-grid');
    if (!grid || !STATS) return;
    var flowerIcons = [
      'images/decorations/tulip-bud.png',
      'images/decorations/single-rose.png',
      'images/decorations/small-white-flowers.png',
      'images/decorations/stats-flower.png'
    ];
    grid.innerHTML = STATS.map(function (s, i) {
      var icon = flowerIcons[i % flowerIcons.length];
      return (
        '<div class="stat reveal">' +
          '<img src="' + icon + '" alt="" class="stat__flower" width="32" height="32" loading="lazy">' +
          '<div class="stat__value">' + s.value + '</div>' +
          '<div class="stat__label">' + s.label[currentLang] + '</div>' +
        '</div>'
      );
    }).join('');
    observeReveal();
  }

  /* =============================================
     RENDER: PROJECTS
     ============================================= */
  function renderProjects() {
    var grid = document.getElementById('projects-grid');
    if (!grid || !PROJECTS) return;

    var layoutClasses = [
      'project-card--featured',
      'project-card--regular',
      'project-card--regular',
      'project-card--wide',
      'project-card--wide'
    ];

    var gradients = [
      'linear-gradient(135deg, #42151B 0%, #70232B 50%, #9A3038 100%)',
      'linear-gradient(135deg, #1C1A1A 0%, #2A2520 50%, #3D3530 100%)',
      'linear-gradient(135deg, #596052 0%, #6B7562 50%, #89917D 100%)',
      'linear-gradient(135deg, #775A4C 0%, #8A6B5A 50%, #A08070 100%)',
      'linear-gradient(135deg, #74262D 0%, #9A3038 50%, #B97878 100%)'
    ];

    var botanicalSymbols = ['❀', '✿', '❁', '✾', '❋'];

    grid.innerHTML = PROJECTS.map(function (p, i) {
      var layoutClass = layoutClasses[i] || 'project-card--regular';
      var gradient = gradients[i % gradients.length];
      var symbol = botanicalSymbols[i % botanicalSymbols.length];

      var imageHtml;
      if (p.image) {
        imageHtml =
          '<img src="' + p.image + '" alt="' + p.title[currentLang] + '" loading="lazy" width="800" height="450"' +
          ' onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'flex\';">' +
          '<div class="project-card__image-fallback" style="display:none;width:100%;height:100%;align-items:center;justify-content:center;background:' + gradient + '">' +
            '<span style="font-size:4rem;opacity:0.12">' + symbol + '</span>' +
          '</div>';
      } else {
        imageHtml = '<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;background:' + gradient + '"><span style="font-size:4rem;opacity:0.12">' + symbol + '</span></div>';
      }

      var hasLink = p.link && p.link.trim() !== '';
      var tag = hasLink ? 'a' : 'article';
      var linkAttr = hasLink ? ' href="' + p.link + '" target="_blank" rel="noopener"' : '';

      return (
        '<' + tag + ' class="project-card ' + layoutClass + ' reveal" style="transition-delay:' + (i * 0.08) + 's"' + linkAttr + '>' +
          '<div class="project-card__image">' +
            imageHtml +
          '</div>' +
          '<div class="project-card__body">' +
            '<span class="project-card__num">' + p.num + '</span>' +
            '<h3 class="project-card__title">' + p.title[currentLang] + '</h3>' +
            '<p class="project-card__desc">' + p.desc[currentLang] + '</p>' +
            '<div class="project-card__meta">' +
              '<div class="project-card__tags">' +
                '<span class="project-card__tag">' + p.category[currentLang] + '</span>' +
                p.tags.map(function (tag) { return '<span class="project-card__tag">' + tag + '</span>'; }).join('') +
              '</div>' +
              '<span class="project-card__year">' + p.year + '</span>' +
            '</div>' +
            (hasLink ?
              '<div class="project-card__link">' +
                '<span>' + t('viewProject') + '</span>' +
                '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>' +
              '</div>'
            : '') +
          '</div>' +
        '</' + tag + '>'
      );
    }).join('');
    observeReveal();
  }

  /* =============================================
     RENDER: SKILLS
     ============================================= */
  function renderSkills() {
    var grid = document.getElementById('skills-grid');
    if (!grid || !SKILLS) return;
    grid.innerHTML = SKILLS.map(function (s, i) {
      return (
        '<div class="skill-tile reveal" style="transition-delay:' + (i * 0.06) + 's">' +
          '<div class="skill-tile__num">' + s.num + '</div>' +
          '<h3 class="skill-tile__title">' + s.title[currentLang] + '</h3>' +
          (s.tool ? '<span class="skill-tile__tool">' + s.tool + '</span>' : '') +
        '</div>'
      );
    }).join('');
    observeReveal();
  }

  /* =============================================
     RENDER: TIMELINE
     ============================================= */
  function renderTimeline() {
    var timeline = document.getElementById('timeline');
    if (!timeline || !EXPERIENCE) return;
    var flowerDecorations = [
      'images/decorations/timeline-flower.png',
      'images/decorations/stats-flower.png',
      'images/decorations/timeline-flower.png',
      'images/decorations/stats-flower.png'
    ];
    timeline.innerHTML = EXPERIENCE.map(function (item, i) {
      var flower = flowerDecorations[i % flowerDecorations.length];
      var desc = item.desc ? '<div class="timeline-item__desc">' + item.desc[currentLang] + '</div>' : '';
      return (
        '<div class="timeline-item reveal" style="transition-delay:' + (i * 0.1) + 's">' +
          '<img src="' + flower + '" alt="" class="timeline-item__flower" width="40" height="40" loading="lazy">' +
          '<div class="timeline-item__dot"></div>' +
          '<div>' +
            '<div class="timeline-item__year">' + item.year + '</div>' +
            '<div class="timeline-item__role">' + item.role[currentLang] + '</div>' +
            '<div class="timeline-item__company">' + item.company[currentLang] + '</div>' +
            desc +
          '</div>' +
        '</div>'
      );
    }).join('');
    observeReveal();
  }

  /* =============================================
     REVEAL OBSERVER
     ============================================= */
  var observer;
  function observeReveal() {
    if (!('IntersectionObserver' in window)) {
      document.querySelectorAll('.reveal').forEach(function (el) {
        el.classList.add('visible');
      });
      return;
    }
    if (observer) observer.disconnect();
    observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08 });
    document.querySelectorAll('.reveal:not(.visible)').forEach(function (el) {
      observer.observe(el);
    });
  }

  /* =============================================
     NAVIGATION
     ============================================= */
  function initNav() {
    var hamburger = document.getElementById('navbar-hamburger');
    var menu = document.getElementById('navbar-menu');

    hamburger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      hamburger.classList.toggle('open', open);
      hamburger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });

    menu.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        menu.classList.remove('open');
        hamburger.classList.remove('open');
        hamburger.setAttribute('aria-expanded', 'false');
      });
    });

    var sections = document.querySelectorAll('main section[id]');
    var navLinks = document.querySelectorAll('.navbar__link');

    window.addEventListener('scroll', function () {
      var pos = window.scrollY + 120;
      var currentId = 'hero';
      sections.forEach(function (sec) {
        if (pos >= sec.offsetTop) currentId = sec.id;
      });
      navLinks.forEach(function (link) {
        link.classList.toggle('active', link.getAttribute('href') === '#' + currentId);
      });
    }, { passive: true });
  }

  /* =============================================
     CONTACT FORM
     ============================================= */
  function initContactForm() {
    var form = document.getElementById('contact-form');
    if (!form) return;
    var status = document.getElementById('contact-status');
    var submit = document.getElementById('contact-submit');

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      status.textContent = '';
      status.className = 'contact-form__status';

      var name = document.getElementById('contact-name').value.trim();
      var email = document.getElementById('contact-email').value.trim();
      var message = document.getElementById('contact-message').value.trim();

      if (!name || !email || !message) {
        status.textContent = 'Semua field wajib diisi.';
        status.classList.add('is-error');
        return;
      }

      submit.disabled = true;
      submit.textContent = 'MENGIRIM...';

      fetch('api/contact.php', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name: name, email: email, message: message })
      })
        .then(function (res) {
          return res.json().then(function (data) {
            return { ok: res.ok, data: data };
          });
        })
        .then(function (result) {
          if (result.ok && result.data && result.data.ok) {
            status.textContent = result.data.message || 'Pesan berhasil dikirim.';
            status.classList.add('is-success');
            form.reset();
          } else {
            var msg = (result.data && result.data.error) || 'Gagal mengirim pesan.';
            status.textContent = msg;
            status.classList.add('is-error');
          }
        })
        .catch(function () {
          status.textContent = 'Tidak dapat terhubung ke server. Coba lagi.';
          status.classList.add('is-error');
        })
        .finally(function () {
          submit.disabled = false;
          submit.textContent = 'KIRIM PESAN';
        });
    });
  }

  /* =============================================
     BOOT
     ============================================= */
  function init() {
    initTheme();
    initNav();
    applyLanguage();
    initContactForm();

    document.getElementById('theme-toggle').addEventListener('click', toggleTheme);

    document.getElementById('lang-toggle').addEventListener('click', function (e) {
      var target = e.target.closest('[data-lang-opt]');
      if (!target) return;
      var lang = target.getAttribute('data-lang-opt');
      if (lang !== currentLang) {
        currentLang = lang;
        applyLanguage();
      }
    });

    document.getElementById('footer-year').textContent = new Date().getFullYear();
    observeReveal();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
