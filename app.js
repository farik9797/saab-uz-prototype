// Прототип сайта SAAB: шапка, появление блоков, разборка компрессора, подбор, заявка, фильтры, увеличение фото, формы.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const num = (v) => (v === '' || v == null ? null : parseFloat(String(v).replace(',', '.')));
  const plural = (n, a, b, c) => (n % 10 === 1 && n % 100 !== 11 ? a : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20) ? b : c);
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // header: mobile menu + compact on scroll
  const nav = $('[data-nav]'), menuBtn = $('[data-menu]');
  menuBtn?.addEventListener('click', () => menuBtn.setAttribute('aria-expanded', String(nav.classList.toggle('is-open'))));
  const compact = () => nav?.classList.toggle('is-compact', scrollY > 40);
  addEventListener('scroll', compact, { passive: true }); compact();

  // reveal on scroll + process line
  const io = 'IntersectionObserver' in window ? new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -10% 0px' }) : null;
  $$('.reveal, [data-steps]').forEach((el) => (io ? io.observe(el) : el.classList.add('is-in')));

  // count up numbers once visible
  $$('[data-count]').forEach((el) => {
    if (still || !io) return;
    const end = +el.dataset.count;
    new IntersectionObserver(([e], o) => {
      if (!e.isIntersecting) return; o.disconnect();
      const t0 = performance.now();
      const tick = (t) => { const k = Math.min(1, (t - t0) / 900); el.textContent = Math.round(end * (1 - (1 - k) ** 3)); if (k < 1) requestAnimationFrame(tick); };
      requestAnimationFrame(tick);
    }).observe(el);
  });

  // hero object: small parallax on pointer move
  const obj = $('[data-parallax]');
  if (obj && !still && matchMedia('(pointer: fine)').matches) {
    addEventListener('pointermove', (e) => {
      const x = (e.clientX / innerWidth - 0.5) * 14, y = (e.clientY / innerHeight - 0.5) * 14;
      obj.style.transform = `translate(${x}px, ${y}px)`;
    }, { passive: true });
  }

  // hero slider: crossfade backgrounds, the shown slide's video loads and plays; no autoplay or video under reduced motion
  const slides = $$('.hero3__slide'), dots = $$('.hero3__dot'), slideLabel = $('[data-slide-label]');
  if (slides.length) {
    let cur = 0, timer = 0;
    const go = (n) => {
      cur = (n + slides.length) % slides.length;
      slides.forEach((sl, i) => {
        sl.classList.toggle('is-on', i === cur);
        const v = $('video', sl);
        if (!v) return;
        if (i !== cur || still) { v.pause(); return; }
        v.currentTime = 0;
        if (!v.src) v.src = v.dataset.src;
        v.play().catch(() => {});
      });
      dots.forEach((d, i) => d.setAttribute('aria-pressed', String(i === cur)));
      slideLabel.textContent = dots[cur].getAttribute('aria-label').replace(/^Слайд \d+: /, '');
      if (!still) { clearTimeout(timer); timer = setTimeout(() => go(cur + 1), 7000); }
    };
    dots.forEach((d, i) => d.addEventListener('click', () => go(i)));
    go(0);
  }

  // exploded view: scroll scrubs the video from assembled to disassembled, then part hotspots appear
  const xv = $('[data-xv]');
  if (xv) {
    const v = $('video', xv), spots = $$('[data-part]', xv);
    const title = $('[data-c3d-title]'), desc = $('[data-c3d-desc]');
    const show = (b) => { spots.forEach((s) => s.setAttribute('aria-pressed', String(s === b))); title.textContent = b.dataset.title; desc.textContent = b.dataset.desc; };
    spots.forEach((b) => ['mouseenter', 'focus', 'click'].forEach((ev) => b.addEventListener(ev, () => show(b))));
    let p = 0, raf = 0;
    const seek = () => { raf = 0; if (!v.duration) return; if (v.seeking) { raf = requestAnimationFrame(seek); return; } v.currentTime = p * (v.duration - 0.05); };
    const onScroll = () => {
      const r = xv.getBoundingClientRect();
      // 0 when the block enters at the bottom, 1 once its top reaches ~15% of the screen
      p = Math.min(1, Math.max(0, (innerHeight - r.top) / (innerHeight * 0.85)));
      xv.classList.toggle('is-open', p > 0.9 && !!v.duration);
      if (!raf) raf = requestAnimationFrame(seek);
    };
    if (still) { p = 1; xv.classList.add('is-open'); v.addEventListener('loadedmetadata', seek); }
    else { addEventListener('scroll', onScroll, { passive: true }); v.addEventListener('loadedmetadata', onScroll); }
    // whole file as a blob: seeking then works on any host, Range support or not
    const load = () => fetch(v.dataset.src).then((r) => r.blob()).then((b) => { v.src = URL.createObjectURL(b); }).catch(() => {});
    if ('IntersectionObserver' in window) new IntersectionObserver(([en], o) => { if (en.isIntersecting) { o.disconnect(); load(); } }, { rootMargin: '600px' }).observe(xv);
    else load();
  }

  // solution picker: open the catalog filtered by the chosen category
  $('[data-pick]')?.addEventListener('submit', (ev) => {
    ev.preventDefault();
    const cat = new FormData(ev.target).get('cat');
    location.href = 'catalog.html' + (cat ? '?cat=' + encodeURIComponent(cat) : '');
  });

  // request list (localStorage, shared across pages)
  const KEY = 'saab-spec';
  const read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } };
  const write = (s) => { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch {} };
  const renderSpec = () => {
    const spec = read(), ids = Object.keys(spec), n = ids.reduce((a, k) => a + spec[k], 0);
    $('[data-specbar]')?.classList.toggle('is-on', n > 0);
    $$('[data-spec-count]').forEach((el) => (el.textContent = n));
    $$('[data-spec-word]').forEach((el) => (el.textContent = plural(n, 'позиция', 'позиции', 'позиций')));
    $$('[data-add]').forEach((b) => { if (spec[b.dataset.add]) b.textContent = `В заявке: ${spec[b.dataset.add]}`; });
    $$('[data-spec-summary]').forEach((p) => {
      p.hidden = !n;
      p.textContent = n ? 'К заявке приложено: ' + ids.map((k) => `${(window.SAAB_MODELS || {})[k] || k} × ${spec[k]}`).join(', ') + '.' : '';
    });
  };
  document.addEventListener('click', (ev) => {
    const add = ev.target.closest('[data-add]');
    if (add) { const s = read(); s[add.dataset.add] = (s[add.dataset.add] || 0) + 1; write(s); renderSpec(); }
    if (ev.target.closest('[data-spec-clear]')) { write({}); location.reload(); }
  });
  renderSpec();

  // catalog: filters, sort, "show more"
  const filters = $('[data-filters]');
  if (filters) {
    const grid = $('[data-cards]'), found = $('[data-found]'), empty = $('[data-empty]'), more = $('[data-more]'), sort = $('[data-sort]');
    const cards = $$('.card', grid), order = cards.slice(), step = +grid.dataset.page || 12;
    let limit = step;
    const params = new URLSearchParams(location.search);
    if (params.get('cat')) $$('input[type=checkbox][name="cat"]', filters).forEach((c) => (c.checked = c.value === params.get('cat')));
    const run = () => {
      const f = new FormData(filters), cats = f.getAll('cat').filter(Boolean), s = (f.get('s') || '').trim().toLowerCase();
      const ranges = $$('[data-key]', filters).map((i) => [i.dataset.key, i.dataset.op, num(i.value)]).filter((r) => r[2] != null);
      const ok = (el) => (!cats.length || cats.includes(el.dataset.cat)) && (!s || el.textContent.toLowerCase().includes(s))
        && ranges.every(([k, op, v]) => { const x = +el.dataset[k]; return op === 'min' ? x >= v : op === 'max' ? x <= v : x === v; });
      const by = sort?.value;
      const list = by ? cards.slice().sort((a, b) => by === 'name' ? a.dataset.name.localeCompare(b.dataset.name, 'ru', { numeric: true }) : (by === 'p-asc' ? 1 : -1) * (a.dataset.p - b.dataset.p)) : order;
      list.forEach((c) => grid.append(c));
      let n = 0;
      list.forEach((c) => { const hit = ok(c); c.classList.toggle('is-hidden', !hit); if (hit) n++; c.classList.toggle('is-paged', hit && n > limit); if (hit && n <= limit) c.classList.add('is-in'); });
      found.innerHTML = `Найдено <span class="measure">${n}</span> ${plural(n, 'товар', 'товара', 'товаров')}`;
      empty.hidden = n > 0;
      more.hidden = n <= limit;
    };
    filters.addEventListener('input', () => { limit = step; run(); });
    filters.addEventListener('reset', () => setTimeout(() => { limit = step; run(); }));
    filters.addEventListener('submit', (e) => e.preventDefault());
    sort?.addEventListener('change', run);
    more.addEventListener('click', () => { limit += step; run(); });
    run();
  }

  // zoom the product photo
  const dlg = $('[data-zoom]');
  $$('[data-zoom-src]').forEach((b) => b.addEventListener('click', () => {
    if (!dlg?.showModal) return;
    const im = $('img', dlg) || dlg.insertBefore(new Image(), dlg.firstChild);
    im.src = b.dataset.zoomSrc; im.alt = $('img', b).alt; dlg.showModal();
  }));

  // lead popup: every "#lead" link opens it; without <dialog> support the link still scrolls to the page form
  const modal = $('[data-modal]');
  if (modal?.showModal) {
    const model = $('[data-modal-model]', modal), modelIn = $('[data-modal-model-input]', modal);
    document.addEventListener('click', (ev) => {
      const a = ev.target.closest('a[href="#lead"]');
      if (!a) return;
      ev.preventDefault();
      const title = a.dataset.title || a.textContent.trim();
      $('[data-modal-title]', modal).textContent = title;
      $('[data-modal-topic]', modal).value = title;
      model.hidden = !a.dataset.model;
      model.textContent = a.dataset.model ? `Модель: ${a.dataset.model}` : '';
      modelIn.value = a.dataset.model || '';
      $('.form__help', modal).textContent = '';
      renderSpec();
      modal.showModal();
    });
    $('[data-modal-close]', modal).addEventListener('click', () => modal.close());
    modal.addEventListener('click', (ev) => { if (ev.target === modal) modal.close(); }); // click on the backdrop
  }

  // floating contact button: opens phone / Telegram / WhatsApp; Esc or a click outside closes it
  const fab = $('[data-fab]'), fabBtn = $('[data-fab-btn]');
  if (fab) {
    const setFab = (open) => { fab.classList.toggle('is-open', open); fabBtn.setAttribute('aria-expanded', String(open)); };
    fabBtn.addEventListener('click', () => setFab(!fab.classList.contains('is-open')));
    document.addEventListener('click', (ev) => { if (!fab.contains(ev.target)) setFab(false); });
    document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && fab.classList.contains('is-open')) { setFab(false); fabBtn.focus(); } });
  }

  // forms that post nowhere yet
  $$('form[data-endpoint]').forEach((form) => {
    const help = $('.form__help', form);
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const req = $$('[required]', form), bad = req.find((i) => !i.checkValidity());
      req.forEach((i) => i.toggleAttribute('aria-invalid', !i.checkValidity()));
      if (bad) { help.textContent = bad.type === 'checkbox' ? 'Отметьте согласие на обработку данных.' : 'Заполните имя и телефон, чтобы мы могли связаться.'; bad.focus(); return; }
      help.textContent = 'Прототип: заявка никуда не отправлена, форма ещё не подключена.';
    });
  });
})();
