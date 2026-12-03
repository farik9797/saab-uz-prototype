// Прототип сайта SAAB: шапка, появление блоков, 3D-компрессор, подбор, заявка, фильтры, увеличение фото, формы.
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

  // 3D compressor: module loads when the block nears the screen; without WebGL the photo and part buttons stay
  const c3d = $('[data-c3d]');
  const gl = (() => { try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch { return false; } })();
  if (c3d) {
    const title = $('[data-c3d-title]'), desc = $('[data-c3d-desc]');
    const show = (k) => { const b = $(`[data-part="${k}"]`, c3d); if (b) { title.textContent = b.dataset.title; desc.textContent = b.dataset.desc; } };
    c3d.addEventListener('c3d:part', (ev) => show(ev.detail));
    $$('[data-part]', c3d).forEach((b) => b.addEventListener('click', () => show(b.dataset.part)));
    if (gl && 'IntersectionObserver' in window) {
      new IntersectionObserver(([en], o) => {
        if (!en.isIntersecting) return; o.disconnect();
        import('./' + c3d.dataset.c3d).then((m) => {
          const api = m.init(c3d, { reduce: still });
          // parts fly apart while the block scrolls up to the middle of the screen
          const onScroll = () => { const r = c3d.getBoundingClientRect(); api.progress((innerHeight - r.top) / (innerHeight * 0.75) - 0.25); };
          addEventListener('scroll', onScroll, { passive: true }); onScroll();
        }).catch((err) => console.warn('3D не загрузился', err));
      }, { rootMargin: '300px' }).observe(c3d);
    }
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
