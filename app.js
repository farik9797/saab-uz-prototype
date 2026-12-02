// Прототип сайта представительства Saab: меню, фильтры каталога, формы.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const plural = (n, a, b, c) => (n % 10 === 1 && n % 100 !== 11 ? a : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20) ? b : c);

  // mobile menu
  const nav = $('[data-nav]'), menuBtn = $('[data-menu]');
  menuBtn?.addEventListener('click', () => {
    const open = nav.classList.toggle('is-open');
    menuBtn.setAttribute('aria-expanded', String(open));
  });

  // catalog filters
  const filters = $('[data-filters]');
  if (filters) {
    const cards = $$('[data-cards] .card'), found = $('[data-found]'), empty = $('[data-empty]');
    const params = new URLSearchParams(location.search);
    if (params.get('cat')) $$('input[name="cat"]', filters).forEach((c) => (c.checked = c.value === params.get('cat')));
    const run = () => {
      const f = new FormData(filters), cats = f.getAll('cat'), s = (f.get('s') || '').trim().toLowerCase();
      const test = (el) => (!cats.length || cats.includes(el.dataset.cat)) && (!s || el.textContent.toLowerCase().includes(s));
      let n = 0;
      cards.forEach((c) => { const ok = test(c); c.classList.toggle('is-hidden', !ok); if (ok) n++; });
      found.innerHTML = `Найдено <span class="measure">${n}</span> ${plural(n, 'продукт', 'продукта', 'продуктов')}`;
      empty.hidden = n > 0;
    };
    filters.addEventListener('input', run);
    filters.addEventListener('reset', () => setTimeout(run));
    filters.addEventListener('submit', (e) => e.preventDefault());
    run();
  }

  // forms that post nowhere yet
  $$('form[data-endpoint]').forEach((form) => {
    const help = $('.form__help', form);
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const bad = $$('[required]', form).find((i) => !i.checkValidity());
      $$('[required]', form).forEach((i) => i.toggleAttribute('aria-invalid', !i.checkValidity()));
      if (bad) { help.textContent = bad.type === 'checkbox' ? 'Отметьте согласие на обработку данных.' : 'Заполните организацию, имя, телефон и e-mail.'; bad.focus(); return; }
      help.textContent = 'Прототип: обращение никуда не отправлено, форма ещё не подключена.';
    });
  });
})();
