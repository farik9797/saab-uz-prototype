// Прототип каталога SAAB: меню, спецификация, подбор, фильтры, смена фото в «Решениях», формы.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const num = (v) => (v === '' || v == null ? null : parseFloat(String(v).replace(',', '.')));
  const plural = (n, a, b, c) => (n % 10 === 1 && n % 100 !== 11 ? a : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20) ? b : c);

  // mobile menu
  const nav = $('[data-nav]'), menuBtn = $('[data-menu]');
  menuBtn?.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open');
    menuBtn.setAttribute('aria-expanded', String(open));
  });

  // specification (localStorage, shared across pages)
  const KEY = 'saab-spec';
  const read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } };
  const write = (s) => localStorage.setItem(KEY, JSON.stringify(s));
  const bar = $('[data-specbar]');
  const renderSpec = () => {
    const spec = read(), ids = Object.keys(spec), n = ids.reduce((a, k) => a + spec[k], 0);
    bar?.classList.toggle('is-on', n > 0);
    $$('[data-spec-count]').forEach((el) => (el.textContent = n));
    $$('[data-spec-word]').forEach((el) => (el.textContent = plural(n, 'позиция', 'позиции', 'позиций')));
    $$('[data-add]').forEach((b) => {
      const inSpec = spec[b.dataset.add];
      b.textContent = inSpec ? `В спецификации: ${inSpec}` : 'В спецификацию';
    });
    $$('[data-spec-summary]').forEach((p) => {
      p.hidden = !n;
      p.textContent = n ? 'К запросу приложена спецификация: ' + ids.map((k) => `${(window.SAAB_MODELS || {})[k] || k} × ${spec[k]}`).join(', ') + '.' : '';
    });
  };
  document.addEventListener('click', (ev) => {
    const add = ev.target.closest('[data-add]');
    if (add) { const s = read(); s[add.dataset.add] = (s[add.dataset.add] || 0) + 1; write(s); renderSpec(); }
    if (ev.target.closest('[data-spec-clear]')) { write({}); renderSpec(); }
  });
  renderSpec();

  // H/Q selector on the home page
  const sel = $('[data-selector]');
  if (sel) {
    const [hIn, qIn] = $$('input', sel), count = $('[data-selector-count]'), rows = $$('[data-models] tbody tr');
    const run = () => {
      const h = num(hIn.value), q = num(qIn.value);
      let shown = 0;
      rows.forEach((r) => {
        const ok = (h == null || +r.dataset.h >= h) && (q == null || +r.dataset.q >= q);
        r.classList.toggle('is-hidden', !ok);
        if (ok) shown++;
      });
      count.textContent = h == null && q == null
        ? `Показаны все ${rows.length} моделей с полными ТТХ.`
        : shown ? `Подходит ${shown} ${plural(shown, 'модель', 'модели', 'моделей')}.` : 'Ни одна модель не подходит. Отправьте задачу инженеру: подберём станцию или другую серию.';
    };
    sel.addEventListener('input', run);
    sel.addEventListener('submit', (e) => e.preventDefault());
  }

  // catalog filters + view switch
  const filters = $('[data-filters]');
  if (filters) {
    const cards = $$('[data-cards] .card'), rows = $$('[data-table] tbody tr'), found = $('[data-found]'), empty = $('[data-empty]');
    const params = new URLSearchParams(location.search);
    if (params.get('cat')) $$('input[name="cat"]', filters).forEach((c) => (c.checked = c.value === params.get('cat')));
    const run = () => {
      const f = new FormData(filters), cats = f.getAll('cat'), s = (f.get('s') || '').trim().toLowerCase();
      const h = num(f.get('h')), q = num(f.get('q')), p = num(f.get('p'));
      const test = (el) => (!cats.length || cats.includes(el.dataset.cat))
        && (h == null || +el.dataset.h >= h) && (q == null || +el.dataset.q >= q) && (p == null || +el.dataset.p <= p)
        && (!s || el.textContent.toLowerCase().includes(s));
      let n = 0;
      cards.forEach((c) => { const ok = test(c); c.classList.toggle('is-hidden', !ok); if (ok) n++; });
      rows.forEach((r) => r.classList.toggle('is-hidden', !test(r)));
      found.innerHTML = `Найдено <span class="measure">${n}</span> ${plural(n, 'модель', 'модели', 'моделей')}`;
      empty.hidden = n > 0;
    };
    filters.addEventListener('input', run);
    filters.addEventListener('reset', () => setTimeout(run));
    filters.addEventListener('submit', (e) => e.preventDefault());
    run();
    const grid = $('[data-cards]'), table = $('[data-table]');
    $$('[data-view]').forEach((b) => b.addEventListener('click', () => {
      $$('[data-view]').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      const t = b.dataset.view === 'table';
      grid.hidden = t; table.hidden = !t;
    }));
  }

  // pinned «Решения»: the sticky photo follows the panel in view
  const pinImg = $('[data-pinned-img]');
  if (pinImg && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => es.forEach((e) => {
      if (!e.isIntersecting) return;
      const src = e.target.dataset.panel;
      if (pinImg.getAttribute('src') === src) return;
      pinImg.classList.add('is-swapping');
      setTimeout(() => { pinImg.src = src; pinImg.alt = e.target.dataset.alt; pinImg.classList.remove('is-swapping'); }, 200);
    }), { rootMargin: '-45% 0px -45% 0px' });
    $$('[data-panel]').forEach((p) => io.observe(p));
  }

  // forms that post nowhere yet
  $$('form[data-endpoint]').forEach((form) => {
    const help = $('.form__help', form);
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const bad = $$('[required]', form).find((i) => !i.checkValidity());
      $$('[required]', form).forEach((i) => i.toggleAttribute('aria-invalid', !i.checkValidity()));
      if (bad) { help.textContent = bad.type === 'checkbox' ? 'Отметьте согласие на обработку данных.' : 'Заполните имя и телефон, чтобы инженер мог связаться.'; bad.focus(); return; }
      help.textContent = 'Прототип: заявка никуда не отправлена, форма ещё не подключена.';
    });
  });
})();
