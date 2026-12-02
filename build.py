"""Генератор прототипа сайта представительства Saab в Узбекистане.
Запуск: python3 build.py  (пишет index.html, products.html, product.html, support.html)
Фото, логотип, цвета и тексты продуктов придут из Saab Brand Portal; до этого стоят заглушки.
Перечень направлений и продуктов: кандидаты, финал утверждает Saab (ТЗ, раздел 4.1).
"""
from html import escape as e

DIRS = [
    ("atm", "Управление воздушным движением", "Цифровые вышки и системы наземного движения для аэропортов и аэронавигации."),
    ("security", "Гражданская безопасность", "Связь и управление для ситуационных центров и охраны объектов."),
    ("surveillance", "Наблюдение и ПВО", "Радары и комплексы противовоздушной обороны малой и средней дальности."),
    ("land", "Сухопутные системы", "Ручные системы вооружения и маскировка."),
    ("underwater", "Подводные системы", "Телеуправляемые аппараты для осмотра гидротехнических сооружений и водоёмов."),
    ("training", "Обучение и симуляция", "Системы тактической подготовки с имитацией поражения."),
]
DIRNAME = {k: n for k, n, _ in DIRS}

PRODUCTS = [
    dict(id="remote-tower", name="Remote Tower", d="atm", line="Цифровая вышка: управление аэродромом из удалённого центра"),
    dict(id="aerobahn", name="Aerobahn", d="atm", line="Управление наземным движением и загрузкой аэропорта"),
    dict(id="asmgcs", name="A-SMGCS", d="atm", line="Наблюдение и управление движением на лётном поле"),
    dict(id="tacticall", name="TactiCall", d="security", line="Интегрированная связь для диспетчерских и ситуационных центров"),
    dict(id="giraffe-1x", name="Giraffe 1X", d="surveillance", line="Трёхкоординатный радар малой дальности"),
    dict(id="giraffe-4a", name="Giraffe 4A", d="surveillance", line="Многофункциональный радар средней дальности"),
    dict(id="rbs70ng", name="RBS 70 NG", d="surveillance", line="Переносной зенитный ракетный комплекс малой дальности"),
    dict(id="carl-gustaf", name="Carl-Gustaf M4", d="land", line="Многоцелевая ручная система вооружения"),
    dict(id="at4", name="AT4", d="land", line="Одноразовое противотанковое оружие"),
    dict(id="barracuda", name="Barracuda", d="land", line="Мультиспектральная маскировка техники и позиций"),
    dict(id="seaeye", name="Saab Seaeye Falcon", d="underwater", line="Телеуправляемый подводный аппарат для осмотра"),
    dict(id="live-training", name="Live Training", d="training", line="Тактическая подготовка с лазерной имитацией"),
]

TBD = "[уточнить]"
NAV = [("index.html#directions", "Направления"), ("products.html", "Продукты"), ("support.html", "Поддержка"), ("index.html#about", "Представительство"), ("index.html#contact", "Контакты")]


def ph(what, cls="ph"):
    return f'<figure class="{cls}"><figcaption><b>Фото из Saab Brand Portal</b>{e(what)}</figcaption></figure>'


def head(title, desc, current):
    links = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
<a class="skip" href="#main">К содержанию</a>
<header class="nav" data-nav>
  <div class="container nav__in">
    <a class="wordmark brand-name" href="index.html" aria-label="Представительство Saab в Узбекистане, на главную">Saab<small>Узбекистан</small></a>
    <nav aria-label="Основное меню"><ul class="nav__links" id="menu">{links}</ul></nav>
    <div class="nav__end">
      <div class="lang"><a href="#" aria-current="true" lang="ru">Рус</a><a href="#" lang="uz">Oʻz</a><a href="#" lang="en">Eng</a></div>
      <a class="btn btn--primary btn--sm" href="#contact">Обращение</a>
      <button class="btn btn--sm nav__menu" type="button" aria-expanded="false" aria-controls="menu" data-menu>Меню</button>
    </div>
  </div>
</header>
<main id="main">
"""


def contact_section(title="Обращение в представительство", topic=""):
    opts = "".join(f"<option>{n}</option>" for _, n, _ in DIRS)
    sel = f'<option selected>{e(topic)}</option>' if topic else '<option value="">Выберите направление</option>'
    return f"""
<section class="band" id="contact" aria-labelledby="contact-h">
  <div class="container close">
    <div>
      <h2 id="contact-h">{title}</h2>
      <ul class="facts">
        <li><small>Адрес</small><span>Ташкент, {TBD}</span></li>
        <li><small>Телефон</small><span>{TBD}</span></li>
        <li><small>E-mail</small><span>{TBD}</span></li>
        <li><small>Ответ на обращение</small><span>В течение {TBD} рабочих дней</span></li>
      </ul>
    </div>
    <form class="form" data-endpoint="" novalidate>
      <div class="field"><label for="f-org">Организация</label><input id="f-org" name="org" autocomplete="organization" required></div>
      <div class="field"><label for="f-pos">Должность</label><input id="f-pos" name="position" autocomplete="organization-title"></div>
      <div class="field"><label for="f-name">Имя</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="f-tel">Телефон</label><input id="f-tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" placeholder="+998" required></div>
      <div class="field"><label for="f-mail">E-mail</label><input id="f-mail" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-topic">Тема</label><select id="f-topic" name="topic">{sel}{opts}<option>Другое</option></select></div>
      <div class="field wide"><label for="f-msg">Сообщение</label><textarea id="f-msg" name="message" placeholder="Какая задача, для какой организации, удобное время для связи"></textarea></div>
      <p class="note wide">Не прикладывайте и не пересылайте через сайт документы с ограниченным доступом. Менеджер свяжется и предложит защищённый канал.</p>
      <label class="check wide"><input type="checkbox" name="agree" required> Согласен на обработку персональных данных</label>
      <div class="form__foot"><button class="btn btn--primary" type="submit">Отправить обращение</button><p class="form__help" aria-live="polite"></p></div>
    </form>
  </div>
</section>
"""


def foot():
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f"""</main>
<footer class="footer">
  <div class="container">
    <div class="footer__grid">
      <a class="wordmark brand-name" href="index.html">Saab<small>Узбекистан</small></a>
      <div>
        <p>Представительство Saab в Узбекистане. Формулировку статуса, реквизиты и адрес согласует Saab. Сайт компании Saab: <a class="link" href="https://www.saab.com/">saab.com</a>.</p>
        <ul class="footer__links">{links}<li><a href="#">Политика конфиденциальности</a></li><li><a href="#">Правовая информация</a></li></ul>
      </div>
    </div>
    <p class="footer__legal">Закрытый прототип для согласования структуры. Не для публикации. Направления и продукты: кандидаты, перечень утверждает Saab.</p>
  </div>
</footer>
<script src="app.js"></script>
</body>
</html>
"""


def card(p):
    return f"""<li class="card" data-cat="{p['d']}">
  {ph(p['name'])}
  <div class="card__body">
    <small>{DIRNAME[p['d']]}</small>
    <h3><a class="brand-name" href="product.html">{e(p['name'])}</a></h3>
    <p class="muted">{e(p['line'])}</p>
  </div>
</li>"""


def count(k):
    return sum(1 for p in PRODUCTS if p["d"] == k)


def index():
    dirs = "".join(
        f'<li{" class=\"lead-row\"" if i == 0 else ""}><a href="products.html?cat={k}"><span class="name">{n}</span><span class="measure">{count(k)}</span></a></li>'
        for i, (k, n, _) in enumerate(DIRS))
    featured = "".join(card(p) for p in PRODUCTS if p["id"] in ("remote-tower", "giraffe-1x", "seaeye"))
    roles = [
        ("Связь с Saab", "Передаём запросы организаций Узбекистана в профильные подразделения Saab и сопровождаем переписку."),
        ("Встречи и демонстрации", "Организуем презентации, визиты специалистов и участие в выставках."),
        ("Сопровождение проектов", "Помогаем на этапах запроса, согласований и поставки по правилам экспортного контроля."),
        ("Поддержка и обучение", "Координируем сервис и подготовку персонала заказчика вместе с Saab."),
    ]
    rows = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in roles)
    return head("Saab в Узбекистане | представительство", "Представительство Saab в Узбекистане: направления, продукты, поддержка и контакты для организаций.", "") + f"""
<section class="hero" aria-labelledby="hero-h">
  <div class="container hero__grid">
    <div>
      <h1 id="hero-h"><span class="hero__fig"><span class="measure">1937</span><span>год основания Saab</span></span>Saab в Узбекистане</h1>
      <p class="lead">Представительство шведской компании Saab: оборона, гражданская безопасность и управление воздушным движением.</p>
      <div class="actions"><a class="btn btn--primary" href="#directions">Направления</a><a class="btn" href="#contact">Обращение</a></div>
    </div>
    <div class="hero__visual framed ticks">
      <figure class="ph"><figcaption><b>Фото из Saab Brand Portal</b>Главный кадр, выбор за Saab</figcaption>
        <div class="strip">
          <div><small>Основана</small><b class="measure">1937</b></div>
          <div><small>Штаб-квартира</small><b>Стокгольм</b></div>
          <div><small>Представительство</small><b>Ташкент</b></div>
        </div>
      </figure>
    </div>
  </div>
</section>

<section class="section" id="directions" aria-labelledby="dir-h">
  <div class="container">
    <div class="head"><h2 id="dir-h">Направления</h2><p class="lead">Цифра справа: продуктов в каталоге. Перечень утверждает Saab.</p></div>
    <ul class="index">{dirs}</ul>
    <p class="note"><a class="link" href="products.html">Все продукты</a></p>
  </div>
</section>

<section class="section" aria-labelledby="feat-h">
  <div class="container">
    <div class="head"><h2 id="feat-h">Избранные продукты</h2><p class="lead">Подборку на главную выбираем вместе с Saab.</p></div>
    <ul class="related">{featured}</ul>
  </div>
</section>

<section class="section--l" id="about" aria-labelledby="about-h">
  <div class="container rows-wrap">
    <div><h2 id="about-h">Что делает представительство</h2><p class="note">Список уточняет клиент, раздел 5.5 ТЗ.</p></div>
    <ul class="rows">{rows}</ul>
  </div>
</section>
""" + contact_section() + foot()


def products():
    checks = "".join(f'<label class="check"><input type="checkbox" name="cat" value="{k}"> {n} <span class="measure">{count(k)}</span></label>' for k, n, _ in DIRS)
    return head("Продукты Saab | представительство в Узбекистане", "Продукты Saab по направлениям: управление воздушным движением, безопасность, наблюдение, сухопутные и подводные системы, обучение.", "products.html") + f"""
<div class="page-head"><div class="container">
  <ol class="crumbs"><li><a href="index.html">Главная</a></li><li aria-current="page">Продукты</li></ol>
  <h1>Продукты Saab</h1>
  <p class="lead">Только продукты, которые Saab предлагает в Узбекистане.</p>
</div></div>
<div class="container catalog">
  <form class="filters" data-filters aria-label="Фильтры каталога">
    <div class="field"><label for="c-s">Поиск по названию</label><input id="c-s" name="s" type="search" placeholder="Giraffe, Remote Tower"></div>
    <fieldset><legend>Направление</legend>{checks}</fieldset>
    <button class="btn btn--sm" type="reset">Сбросить</button>
  </form>
  <div>
    <div class="toolbar"><p aria-live="polite" data-found>Найдено <span class="measure">{len(PRODUCTS)}</span> продуктов</p></div>
    <h2 class="visually-hidden">Продукты</h2>
    <ul class="cards" data-cards>{''.join(card(p) for p in PRODUCTS)}</ul>
    <p class="empty" data-empty hidden>Ничего не найдено. Сбросьте фильтр или <a class="link" href="#contact">напишите нам</a>.</p>
  </div>
</div>
""" + contact_section("Не нашли нужное? Напишите") + foot()


def product():
    p = next(x for x in PRODUCTS if x["id"] == "giraffe-1x")
    related = "".join(card(x) for x in PRODUCTS if x["id"] in ("giraffe-4a", "rbs70ng", "barracuda"))
    return head("Giraffe 1X | радар Saab | представительство в Узбекистане", "Giraffe 1X: трёхкоординатный радар малой дальности Saab. Описание, документы, обращение в представительство.", "products.html") + f"""
<div class="container">
  <ol class="crumbs" style="margin-top: var(--space-xl)"><li><a href="index.html">Главная</a></li><li><a href="products.html">Продукты</a></li><li><a href="products.html?cat=surveillance">Наблюдение и ПВО</a></li><li aria-current="page">Giraffe 1X</li></ol>
  <div class="product">
    <div class="framed ticks">{ph("Giraffe 1X на позиции")}</div>
    <div>
      <h1 class="brand-name">Giraffe 1X</h1>
      <p class="lead">{e(p['line'])}. Текст карточки: перевод официальной листовки Saab.</p>
      <ul class="keys">
        <li>Особенность 1 из листовки Saab {TBD}</li>
        <li>Особенность 2 из листовки Saab {TBD}</li>
        <li>Особенность 3 из листовки Saab {TBD}</li>
      </ul>
      <div class="actions"><a class="btn btn--primary" href="#contact">Обращение по продукту</a></div>
    </div>
  </div>
</div>

<section class="section" aria-labelledby="use-h">
  <div class="container rows-wrap">
    <div><h2 id="use-h">О продукте</h2></div>
    <ul class="rows">
      <li><h3>Назначение</h3><p>Абзац из материалов Saab {TBD}</p></li>
      <li><h3>Возможности</h3><p>Абзац из материалов Saab {TBD}</p></li>
      <li><h3>Варианты размещения</h3><p>Абзац из материалов Saab {TBD}</p></li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="know-h">
  <div class="container know">
    <h2 id="know-h" class="visually-hidden">Знаете ли вы</h2>
    <b>{TBD}</b>
    <p>Одна цифра из официальных материалов Saab с пояснением. Без цифры от Saab блок не выводится.</p>
  </div>
</section>

<section class="section" aria-labelledby="doc-h">
  <div class="container">
    <div class="head"><h2 id="doc-h">Документы</h2><p class="lead">Публичная листовка. Остальные материалы по запросу через менеджера.</p></div>
    <ul class="docs">
      <li><span>Листовка Giraffe 1X</span><span class="measure muted">PDF</span><a class="link" href="#">Скачать</a></li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="rel-h">
  <div class="container">
    <div class="head"><h2 id="rel-h">Связанные продукты</h2><p class="lead">Из того же направления.</p></div>
    <ul class="related">{related}</ul>
  </div>
</section>
""" + contact_section("Обращение по Giraffe 1X", "Giraffe 1X") + foot()


def support():
    items = [
        ("Консультации", "Помогаем организации сформулировать задачу и выйти на профильных специалистов Saab."),
        ("Демонстрации и визиты", "Презентации продуктов, визиты специалистов Saab, участие в выставках в Узбекистане."),
        ("Сопровождение поставок", "Документы и согласования по правилам экспортного контроля Швеции и Узбекистана."),
        ("Обучение персонала", "Координация курсов Saab для операторов и технических специалистов заказчика."),
        ("Сервис", "Связь заказчика с сервисными службами Saab на всём сроке эксплуатации."),
    ]
    rows = "".join(f"<li><h3>{t}</h3><p>{d} {TBD}</p></li>" for t, d in items)
    return head("Поддержка и обучение | Saab в Узбекистане", "Что делает представительство Saab в Узбекистане: консультации, демонстрации, сопровождение поставок, обучение, сервис.", "support.html") + f"""
<div class="page-head"><div class="container">
  <ol class="crumbs"><li><a href="index.html">Главная</a></li><li aria-current="page">Поддержка и обучение</li></ol>
  <h1>Поддержка и обучение</h1>
  <p class="lead">Чем представительство помогает на месте. Каждый пункт подтверждает клиент.</p>
</div></div>
<section class="section--s" aria-labelledby="sup-h">
  <div class="container rows-wrap"><div><h2 id="sup-h">Что мы делаем</h2></div><ul class="rows">{rows}</ul></div>
</section>
""" + contact_section() + foot()


for name, fn in [("index.html", index), ("products.html", products), ("product.html", product), ("support.html", support)]:
    open(name, "w").write(fn())
    print("wrote", name)
