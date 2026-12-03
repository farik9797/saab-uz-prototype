// Прототип сайта SAAB: шапка, появление блоков, узлы компрессора, вкладки, заявка, фильтры, увеличение фото, формы.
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

  // anatomy: the step in the middle of the screen lights its part
  const anat = $('[data-anat]');
  if (anat && 'IntersectionObserver' in window) {
    const steps = $$('.anat__step', anat), dots = $$('.callout', anat);
    const set = (i) => { anat.dataset.active = i; steps.forEach((s) => s.classList.toggle('is-on', s.dataset.step === i)); dots.forEach((d) => d.classList.toggle('is-on', d.dataset.step === i)); };
    const so = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && set(e.target.dataset.step)), { rootMargin: '-45% 0px -45% 0px' });
    steps.forEach((s) => so.observe(s));
    set('0');
  }

  // direction tabs (arrow keys move between tabs)
  const tabs = $$('[data-tab]');
  const pick = (b) => tabs.forEach((t) => { const on = t === b; t.setAttribute('aria-selected', String(on)); t.tabIndex = on ? 0 : -1; $('#' + t.getAttribute('aria-controls')).hidden = !on; });
  tabs.forEach((b, i) => {
    b.tabIndex = i ? -1 : 0;
    b.addEventListener('click', () => pick(b));
    b.addEventListener('keydown', (e) => {
      const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (d) { const n = tabs[(i + d + tabs.length) % tabs.length]; pick(n); n.focus(); }
    });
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
