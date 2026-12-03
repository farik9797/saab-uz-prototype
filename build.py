"""Генератор прототипа сайта SAAB по ТЗ клиента (03.12.2026).
Запуск: python3 build.py  (пишет index, catalog, category, product, about, service)
Данные: data.py. Иконки: assets/icons (Lucide, Simple Icons), вставляются в HTML при сборке.
Видео и 3D-моделей от клиента пока нет: в их местах фото и пометки.
"""
import json
import re
from html import escape as e
from pathlib import Path

from data import CONTACT, GROUPS, CATS, PRODUCTS

TBD = "[уточнить]"
PH1, PH1H = CONTACT["phones"][0]
NAV = [("index.html", "Главная"), ("catalog.html", "Каталог"), ("about.html", "О компании"), ("service.html", "Сервис"), ("service.html#delivery", "Доставка и оплата"), ("index.html#contacts", "Контакты")]
COUNT = {k: sum(1 for p in PRODUCTS if p["cat"] == k) for k in CATS}
BYID = {p["id"]: p for p in PRODUCTS}
BRAND_ICONS = ("whatsapp", "telegram", "instagram")


def icon(name, cls="ico"):
    svg = Path(f"assets/icons/{name}.svg").read_text()
    svg = re.sub(r"<!--.*?-->\s*", "", svg, flags=re.S)
    svg = re.sub(r"<title>.*?</title>", "", svg)
    if name in BRAND_ICONS:
        svg = re.sub(r'\s(width|height|fill)="[^"]*"', "", svg)
    svg = re.sub(r'\sclass="[^"]*"', "", svg, count=1)
    extra = ' fill="currentColor"' if name in BRAND_ICONS else ""
    return svg.replace("<svg", f'<svg class="{cls}" aria-hidden="true" focusable="false"{extra}', 1)


def img_or_ph(img, alt, cls="plate"):
    if img:
        return f'<figure class="{cls}"><img src="assets/img/{img}" alt="{e(alt)}" loading="lazy"></figure>'
    return f'<figure class="ph {cls}"><figcaption><b>{e(alt)}</b>Фото от клиента</figcaption></figure>'


def head(title, desc, current):
    links = []
    for h, t in NAV:
        cur = ' aria-current="page"' if h == current else ""
        if h == "catalog.html":
            mega = "".join(
                f'<li><a href="category.html?cat={k}">{img_or_ph(c["img"], c["name"], "mega__img")}<span>{c["name"]}</span></a></li>'
                for k, c in CATS.items())
            links.append(f'<li class="has-mega"><a href="{h}"{cur}>{t}</a><div class="mega"><ul class="mega__grid">{mega}</ul></div></li>')
        else:
            links.append(f'<li><a href="{h}"{cur}>{t}</a></li>')
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
<a class="skip" href="#main">К содержанию</a>
<header class="nav" data-nav>
  <div class="container nav__in">
    <a class="nav__logo" href="index.html"><img src="assets/img/saab-logo.png" width="692" height="190" alt="SAAB, на главную"></a>
    <nav aria-label="Основное меню"><ul class="nav__links" id="menu">{''.join(links)}</ul></nav>
    <div class="nav__end">
      <a class="nav__tel" href="tel:{PH1H}">{icon("phone")}<span>{PH1}</span></a>
      <a class="nav__wa" href="{CONTACT['whatsapp']}" aria-label="Написать в WhatsApp">{icon("whatsapp")}</a>
      <a class="btn btn--primary btn--sm nav__cta" href="#lead">Заказать звонок</a>
      <button class="btn btn--sm nav__menu" type="button" aria-expanded="false" aria-controls="menu" data-menu>Меню</button>
    </div>
  </div>
</header>
<main id="main">
"""


def cat_options():
    return "".join(f'<optgroup label="{g}">' + "".join(f"<option>{n}</option>" for k, n, *_ in cs) + "</optgroup>" for _, g, cs in GROUPS)


def lead_section(title="Получите коммерческое предложение", note="Ответим в рабочее время и пришлём предложение с ценами и сроками."):
    return f"""
<section class="band" id="lead" aria-labelledby="lead-h">
  <div class="container close">
    <div>
      <h2 id="lead-h">{title}</h2>
      <p class="lead muted-lead">{note}</p>
      <p class="form__spec" data-spec-summary hidden></p>
    </div>
    <form class="form" data-endpoint="" novalidate>
      <div class="field"><label for="f-name">Имя</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="f-org">Название компании</label><input id="f-org" name="company" autocomplete="organization"></div>
      <div class="field"><label for="f-tel">Телефон</label><input id="f-tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" placeholder="+998" required></div>
      <div class="field"><label for="f-mail">Email</label><input id="f-mail" name="email" type="email" autocomplete="email"></div>
      <div class="field wide"><label for="f-cat">Интересующая категория</label><select id="f-cat" name="category"><option value="">Выберите категорию</option>{cat_options()}</select></div>
      <div class="field wide"><label for="f-msg">Комментарий</label><textarea id="f-msg" name="message" placeholder="Модель, количество или задача: объект, параметры, сроки"></textarea></div>
      <div class="field wide"><label for="f-file">Техническое задание или спецификация</label><input id="f-file" name="file" type="file" accept=".pdf,.xls,.xlsx,.doc,.docx,.jpg,.png"></div>
      <label class="check wide"><input type="checkbox" name="agree" required> Согласен на обработку персональных данных</label>
      <div class="form__foot"><button class="btn btn--primary" type="submit">Отправить заявку</button><p class="form__help" aria-live="polite"></p></div>
    </form>
  </div>
</section>
"""


def contacts_section():
    phones = "".join(f'<a class="link" href="tel:{h}">{p}</a><br>' for p, h in CONTACT["phones"])
    return f"""
<section class="section" id="contacts" aria-labelledby="ct-h">
  <div class="container contacts">
    <div>
      <h2 id="ct-h">Контакты</h2>
      <ul class="facts">
        <li><small>Адрес склада и офиса</small><span>{CONTACT['address']}</span></li>
        <li><small>Телефоны</small><span>{phones}</span></li>
        <li><small>Email</small><span>{TBD}</span></li>
        <li><small>График работы</small><span>{CONTACT['hours']}</span></li>
      </ul>
      <div class="socials">
        <a class="btn btn--sm" href="{CONTACT['whatsapp']}">{icon("whatsapp")} WhatsApp</a>
        <a class="btn btn--sm" href="{CONTACT['telegram'][1]}">{icon("telegram")} Telegram</a>
        <a class="btn btn--sm" href="{CONTACT['instagram'][1]}">{icon("instagram")} Instagram</a>
      </div>
    </div>
    <div class="map"><iframe title="Карта: {e(CONTACT['address'])}" src="{CONTACT['map']}" loading="lazy" referrerpolicy="no-referrer"></iframe></div>
  </div>
</section>
"""


def foot():
    items = list(CATS.items())
    cats = "".join(f'<li><a href="category.html?cat={k}">{c["name"]}</a></li>' for k, c in items[:8])
    cats2 = "".join(f'<li><a href="category.html?cat={k}">{c["name"]}</a></li>' for k, c in items[8:])
    pages = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV[1:])
    return f"""</main>
<footer class="footer">
  <div class="container">
    <div class="footer__grid">
      <div>
        <img src="assets/img/saab-logo.png" width="692" height="190" alt="SAAB">
        <p>Импорт и продажа насосного, компрессорного и промышленного оборудования, складской, строительной и садовой техники.</p>
        <p><a class="link" href="tel:{PH1H}">{PH1}</a><br>{CONTACT['address']}<br>{CONTACT['hours']}</p>
        <div class="socials socials--plain">
          <a href="{CONTACT['whatsapp']}" aria-label="WhatsApp">{icon("whatsapp")}</a>
          <a href="{CONTACT['telegram'][1]}" aria-label="Telegram">{icon("telegram")}</a>
          <a href="{CONTACT['instagram'][1]}" aria-label="Instagram">{icon("instagram")}</a>
        </div>
      </div>
      <nav aria-label="Каталог"><h3 class="footer__h">Каталог</h3><ul class="footer__list">{cats}</ul></nav>
      <nav aria-label="Каталог, продолжение"><h3 class="footer__h">Ещё категории</h3><ul class="footer__list">{cats2}</ul></nav>
      <nav aria-label="Разделы"><h3 class="footer__h">Разделы</h3><ul class="footer__list">{pages}<li><a href="#">Политика конфиденциальности</a></li></ul></nav>
    </div>
    <p class="footer__legal">ООО «Аква Стрим», бренд компрессоров <span class="brand-name">SAAB</span>. Прототип для согласования структуры и дизайна, данные с прежних сайтов компании.</p>
  </div>
</footer>
<div class="specbar" data-specbar aria-live="polite">
  <div class="container specbar__in">
    <p>В заявке <span class="measure" data-spec-count>0</span> <span data-spec-word>позиций</span></p>
    <button class="btn btn--sm" type="button" data-spec-clear>Очистить</button>
    <a class="btn btn--primary btn--sm" href="#lead">Получить предложение</a>
  </div>
</div>
<dialog class="zoom" data-zoom><form method="dialog"><button class="btn btn--sm" type="submit">Закрыть</button></form></dialog>
<script>window.SAAB_MODELS = {json.dumps({p['id']: p['short'] for p in PRODUCTS}, ensure_ascii=False)};</script>
<script src="app.js"></script>
</body>
</html>
"""


def card(p):
    kv = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["specs"])
    return f"""<li class="card reveal" data-cat="{p['cat']}" data-p="{p['p']}" data-flow="{p['flow']}" data-bar="{p['bar']}" data-name="{e(p['short'])}">
  <figure class="plate"><img src="assets/img/{p['img']}" alt="{e(p['name'])}" loading="lazy"></figure>
  <div class="card__body">
    <small>{CATS[p['cat']]['name']}</small>
    <h3><a class="card__title brand-name" href="product.html">{e(p["name"]).replace(" SAAB", "")}</a></h3>
    <dl class="kv">{kv}</dl>
    <p class="price">Цена по запросу</p>
  </div>
  <div class="card__actions"><a class="btn btn--sm" href="product.html">Подробнее</a><button class="btn btn--sm btn--primary" type="button" data-add="{p['id']}" aria-label="Получить предложение на {e(p['short'])}">Получить предложение</button></div>
</li>"""


def cat_tile(k, c, i):
    n = COUNT[k]
    count = f'<span class="measure">{n}</span> моделей в прототипе' if n else "Товары добавит клиент"
    return f"""<li class="tile reveal" style="--i:{i % 4}"><a href="category.html?cat={k}">
  {img_or_ph(c['img'], c['name'], 'tile__img')}
  <div class="tile__body"><h3>{c['name']}</h3><p>{c['desc']}</p><span class="tile__n">{count}</span></div>
</a></li>"""


def index():
    tiles = "".join(cat_tile(k, c, i) for i, (k, c) in enumerate(CATS.items()))
    popular = "".join(card(BYID[i]) for i in ("screw-4", "screw-20", "piston-9", "piston-29", "dryer-3", "receiver-500", "blt16", "4sgm"))
    adv = [("package", "Широкий ассортимент", "16 категорий: компрессоры, насосы, электроснабжение, складская и садовая техника."),
           ("handshake", "Надёжные поставщики", "Компрессоры под собственным брендом и насосы проверенных производителей."),
           ("headset", "Профессиональная консультация", "Отвечаем на вопросы по подбору, монтажу и эксплуатации."),
           ("sliders-horizontal", "Подбор под задачу", "Считаем расход, давление и мощность под ваш объект."),
           ("shield-check", "Гарантия и сервис", "Гарантийное обслуживание, ТО и ремонт компрессоров."),
           ("layers", "Комплексное решение", "Компрессор, осушитель, фильтры, ресивер и питание в одной заявке.")]
    adv_html = "".join(f'<li class="adv reveal" style="--i:{i % 3}">{icon(ic)}<h3>{t}</h3><p>{d}</p></li>' for i, (ic, t, d) in enumerate(adv))
    inds = [("Промышленное производство", "Сжатый воздух для пневмоинструмента, линий и станков.", "old-image009.webp"),
            ("Сельское хозяйство", "Скважинные насосы для полива, мотопомпы, тракторы.", "4sgm.jpg"),
            ("Строительство", "Компрессоры для пневмоинструмента, дренажные насосы, генераторы.", None),
            ("Пищевая промышленность", "Безмасляные компрессоры и чистый сухой воздух для упаковки и розлива.", "old-image016.webp"),
            ("Мебельное производство", "Компрессоры и осушители для покрасочных камер и пневмостеплеров.", None),
            ("Складская логистика", "Штабелеры и рохли для работы с паллетами.", None),
            ("Инженерные системы", "Насосы повышения давления и водоснабжения зданий.", "station2.jpg")]
    ind_html = "".join(f'<li class="ind reveal" style="--i:{i % 4}">{img_or_ph(img, t, "ind__img")}<h3>{t}</h3><p>{d}</p></li>' for i, (t, d, img) in enumerate(inds))
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="dir-{k}" id="tab-{k}" data-tab>{g}</button>' for i, (k, g, _) in enumerate(GROUPS))
    panes = "".join(
        f'<div class="dirpane" role="tabpanel" id="dir-{k}" aria-labelledby="tab-{k}"{"" if i == 0 else " hidden"}><ul class="dirlist">'
        + "".join(f'<li><a href="category.html?cat={ck}">{cn}</a><span>{cd}</span></li>' for ck, cn, cd, _ in cs)
        + '</ul><a class="btn btn--primary" href="#lead">Обратиться к специалисту</a></div>'
        for i, (k, g, cs) in enumerate(GROUPS))
    steps = [("inbox", "Получаем заявку", "По телефону, в мессенджере или через форму на сайте."),
             ("search", "Подбираем оборудование", "Уточняем задачу и параметры объекта."),
             ("file-check", "Согласовываем предложение", "Модели, цены, сроки и условия оплаты."),
             ("truck", "Организуем поставку", "Отгрузка со склада и доставка до объекта.")]
    steps_html = "".join(f'<li>{icon(ic)}<h3><span class="step__n measure">0{i + 1}</span> {t}</h3><p>{d}</p></li>' for i, (ic, t, d) in enumerate(steps))
    parts = [("Компрессорный блок", "Цилиндры с воздушными фильтрами на головке", 28, 18),
             ("Ограждение ремённой передачи", "Защита шкивов, ремня и вентилятора охлаждения", 62, 32),
             ("Блок давления", "Манометр, краны и выход сжатого воздуха", 23, 42),
             ("Ресивер", "Горизонтальный бак: запас воздуха и сглаживание пульсаций", 55, 62),
             ("Колёсная база", "Перемещение по цеху без подъёмной техники", 36, 84)]
    callouts = "".join(f'<li class="callout" style="--x:{x}%;--y:{y}%" data-step="{i}"><span class="measure">0{i + 1}</span></li>' for i, (t, d, x, y) in enumerate(parts))
    steps_txt = "".join(f'<li class="anat__step" data-step="{i}"><h3><span class="measure">0{i + 1}</span> {t}</h3><p>{d}</p></li>' for i, (t, d, *_) in enumerate(parts))
    return head("SAAB | компрессоры, насосы и промышленное оборудование в Ташкенте", "SAAB: винтовые и поршневые компрессоры, осушители, фильтры, ресиверы, насосы, генераторы, стабилизаторы, складская и садовая техника. Подбор, поставка, сервис.", "index.html") + f"""
<section class="hero2" aria-labelledby="hero-h">
  <div class="container hero2__grid">
    <div class="hero2__text">
      <h1 id="hero-h">Надёжное оборудование для вашего бизнеса</h1>
      <p class="lead">С 2013 года поставляем насосное, компрессорное и промышленное оборудование для производства, строительства и сельского хозяйства.</p>
      <div class="actions"><a class="btn btn--primary" href="catalog.html">Перейти в каталог</a><a class="btn" href="#lead">Получить консультацию</a></div>
    </div>
    <figure class="hero2__obj" data-parallax>
      <img src="assets/img/old-photo_2023-09-16_11-25-16.webp" width="1200" height="1200" alt="Поршневой компрессор SAAB с горизонтальным ресивером на колёсной базе" fetchpriority="high">
    </figure>
  </div>
  <p class="container hero2__note">Здесь встанет зацикленное видео производства с отдельной мобильной версией: исходники от клиента.</p>
</section>

<section class="section" id="categories" aria-labelledby="cat-h">
  <div class="container">
    <div class="head"><h2 id="cat-h">Оборудование для любых производственных задач</h2><p class="lead">16 категорий в пяти направлениях. Фото для пустых карточек пришлёт клиент.</p></div>
    <ul class="tiles">{tiles}</ul>
  </div>
</section>

<section class="section anat" aria-labelledby="anat-h" data-anat>
  <div class="container anat__grid">
    <div class="anat__sticky">
      <figure class="anat__fig">
        <img src="assets/img/old-photo_2023-09-16_11-25-16.webp" width="1200" height="1200" alt="Поршневой компрессор SAAB, номерами отмечены основные узлы" loading="lazy">
        <ol class="callouts" aria-hidden="true">{callouts}</ol>
      </figure>
    </div>
    <div>
      <h2 id="anat-h">Из чего состоит компрессор</h2>
      <p class="lead">Прокручивайте: узлы подсвечиваются по очереди. В рабочей версии здесь будет 3D-модель, которая раскрывается на детали и вращается мышью.</p>
      <ol class="anat__steps">{steps_txt}</ol>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="pop-h">
  <div class="container">
    <div class="head"><h2 id="pop-h">Популярное оборудование SAAB</h2><p class="lead"><a class="link" href="catalog.html">Весь каталог</a></p></div>
    <ul class="cards cards--4">{popular}</ul>
  </div>
</section>

<section class="section--l" id="about" aria-labelledby="about-h">
  <div class="container about">
    <div>
      <h2 id="about-h">SAAB: надёжное оборудование для вашего бизнеса</h2>
      <p class="lead">Компания SAAB специализируется на импорте и продаже насосного, компрессорного и промышленного оборудования для сельского хозяйства, пищевой промышленности, мебельного производства, строительства и других отраслей.</p>
      <p class="muted-lead">Мы предлагаем широкий ассортимент современного оборудования, профессиональную консультацию и комплексный подход к каждому клиенту.</p>
      <p><a class="link" href="about.html">Подробнее о компании</a></p>
    </div>
    <div>
      <dl class="stats">
        <div class="reveal"><dt>Год основания</dt><dd class="measure">2013</dd></div>
        <div class="reveal"><dt>Свой бренд компрессоров</dt><dd class="measure">2020</dd></div>
        <div class="reveal"><dt>Довольных клиентов</dt><dd class="measure"><span data-count="700">700</span>+</dd></div>
        <div class="reveal"><dt>Категорий оборудования</dt><dd class="measure"><span data-count="16">16</span></dd></div>
      </dl>
      <p class="note">Цифры с прежнего сайта; клиент подтверждает перед запуском. Фото склада и команды: от клиента.</p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="adv-h">
  <div class="container">
    <div class="head"><h2 id="adv-h">Почему выбирают SAAB</h2></div>
    <ul class="advs">{adv_html}</ul>
  </div>
</section>

<section class="section" aria-labelledby="ind-h">
  <div class="container">
    <div class="head"><h2 id="ind-h">Решения для различных отраслей</h2><p class="lead">Фото реальных объектов заказчиков добавим по материалам клиента.</p></div>
    <ul class="inds">{ind_html}</ul>
  </div>
</section>

<section class="section" aria-labelledby="vid-h">
  <div class="container">
    <h2 id="vid-h" class="visually-hidden">Видео о компании</h2>
    <figure class="video">
      <img src="assets/img/old-image009.webp" alt="" loading="lazy">
      <figcaption>
        <button class="video__play" type="button" disabled>{icon("play")}<span class="visually-hidden">Смотреть видео</span></button>
        <b>Видео о компании</b>
        <span>Склад, демонстрация компрессоров, погрузка. Снимает клиент, ролик встанет сюда с полноэкранным просмотром.</span>
      </figcaption>
    </figure>
  </div>
</section>

<section class="section" id="pick" aria-labelledby="pick-h">
  <div class="container pick">
    <div>
      <h2 id="pick-h">Подберём оборудование под ваши задачи</h2>
      <p class="lead">Выберите направление: покажем категории и свяжем со специалистом.</p>
    </div>
    <div>
      <div class="tabs" role="tablist" aria-label="Направления">{tabs}</div>
      {panes}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="how-h">
  <div class="container">
    <div class="head"><h2 id="how-h">Как мы работаем</h2></div>
    <ol class="steps" data-steps>{steps_html}</ol>
  </div>
</section>

<section class="section" aria-labelledby="srv-h">
  <div class="container service-teaser">
    <figure class="plate"><img src="assets/img/old-photo_2023-09-27_12-52-44.webp" alt="Фильтры и расходники для компрессоров" loading="lazy"></figure>
    <div>
      <h2 id="srv-h">Техническая поддержка и обслуживание</h2>
      <ul class="checks">
        <li>{icon("headset")}Консультации по эксплуатации</li>
        <li>{icon("sliders-horizontal")}Помощь в подборе</li>
        <li>{icon("shield-check")}Гарантийное обслуживание</li>
        <li>{icon("wrench")}ТО и ревизия винтовых блоков</li>
      </ul>
      <p><a class="btn" href="service.html">Подробнее о сервисе</a></p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="br-h">
  <div class="container">
    <div class="head"><h2 id="br-h">Бренды</h2><p class="lead">Только бренды, с которыми работает компания. Полный список и логотипы даст клиент.</p></div>
    <ul class="brands"><li><img src="assets/img/saab-logo.png" width="692" height="190" alt="SAAB Air Compressor"></li><li><span class="brand-name">SHIMGE</span></li></ul>
  </div>
</section>
""" + lead_section() + contacts_section() + foot()


def catalog():
    side = "".join(
        f'<fieldset><legend>{g}</legend>' + "".join(
            f'<label class="check"><input type="checkbox" name="cat" value="{k}"{"" if COUNT[k] else " disabled"}> {n} <span class="measure">{COUNT[k]}</span></label>'
            for k, n, *_ in cs) + "</fieldset>" for _, g, cs in GROUPS)
    tiles = "".join(cat_tile(k, c, i) for i, (k, c) in enumerate(CATS.items()))
    return head("Каталог оборудования | SAAB", "Каталог SAAB: компрессоры, осушители, фильтры, ресиверы, насосы, генераторы, стабилизаторы, складская и садовая техника.", "catalog.html") + f"""
<div class="page-head"><div class="container">
  <ol class="crumbs"><li><a href="index.html">Главная</a></li><li aria-current="page">Каталог</li></ol>
  <h1>Каталог оборудования</h1>
  <p class="lead">16 категорий, {len(PRODUCTS)} моделей с характеристиками в прототипе.</p>
</div></div>
<section class="section--s" aria-labelledby="tiles-h">
  <div class="container"><h2 id="tiles-h" class="visually-hidden">Категории</h2><ul class="tiles tiles--compact">{tiles}</ul></div>
</section>
<div class="container catalog" id="all">
  <form class="filters" data-filters aria-label="Фильтры каталога">
    <div class="field"><label for="c-s">Поиск по товарам</label><input id="c-s" name="s" type="search" placeholder="DFB 30A, SG 2070, BLT"></div>
    {side}
    <div class="field"><label for="c-p1">Мощность от, кВт</label><input id="c-p1" type="number" min="0" step="0.5" inputmode="decimal" data-key="p" data-op="min"></div>
    <div class="field"><label for="c-p2">Мощность до, кВт</label><input id="c-p2" type="number" min="0" step="0.5" inputmode="decimal" data-key="p" data-op="max"></div>
    <button class="btn btn--sm" type="reset">Сбросить фильтры</button>
  </form>
  <div>
    <div class="toolbar">
      <p aria-live="polite" data-found>Найдено <span class="measure">{len(PRODUCTS)}</span> товаров</p>
      <div class="field field--inline"><label for="c-sort">Сортировка</label><select id="c-sort" data-sort><option value="">По категориям</option><option value="name">По названию</option><option value="p-asc">Мощность по возрастанию</option><option value="p-desc">Мощность по убыванию</option></select></div>
    </div>
    <h2 class="visually-hidden">Товары</h2>
    <ul class="cards" data-cards data-page="12">{''.join(card(p) for p in PRODUCTS)}</ul>
    <p class="more"><button class="btn" type="button" data-more>Показать ещё</button></p>
    <p class="empty" data-empty hidden>Ничего не найдено. Ослабьте фильтр или <a class="link" href="#lead">отправьте задачу специалисту</a>.</p>
  </div>
</div>
""" + lead_section("Не нашли нужное? Подберём") + foot()


def category():
    k = "screw"
    c = CATS[k]
    items = [p for p in PRODUCTS if p["cat"] == k]
    faq = [("Чем винтовой компрессор лучше поршневого?", "Винтовой рассчитан на непрерывную работу и большой расход воздуха, работает тише и равномернее. Поршневой дешевле и подходит для периодической нагрузки."),
           ("Как выбрать производительность?", "Сложите расход всех потребителей сжатого воздуха и добавьте запас на утечки и рост. Точный расчёт сделает специалист по списку оборудования."),
           ("Нужен ли осушитель и ресивер?", "Для покраски, пищевого производства и точной пневматики нужен сухой чистый воздух: осушитель и магистральные фильтры. Ресивер сглаживает пульсации и снижает число пусков."),
           ("Как часто нужно ТО?", "Периодичность зависит от наработки в моточасах и условий работы. График ТО и ревизию винтового блока проводит сервисная служба.")]
    faq_html = "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    return head("Винтовые компрессоры | купить в Ташкенте | SAAB", "Винтовые компрессоры SAAB от 7,5 до 75 кВт, производительность от 1000 до 11000 л/мин, 10 и 15 бар. Подбор, поставка, сервис в Узбекистане.", "catalog.html") + f"""
<div class="page-head"><div class="container">
  <ol class="crumbs"><li><a href="index.html">Главная</a></li><li><a href="catalog.html">Каталог</a></li><li aria-current="page">{c['name']}</li></ol>
  <div class="cat-banner">
    <div>
      <h1>{c['name']}</h1>
      <p class="lead">Серии DFB, OPV и DAV для непрерывной подачи сжатого воздуха на производстве: мощность от 7,5 до 75 кВт, давление 10 или 15 бар.</p>
      <p class="note">Страница-шаблон: так же будут устроены все 16 категорий.</p>
    </div>
    <figure class="plate"><img src="assets/img/{c['img']}" width="494" height="436" alt="Винтовой компрессор SAAB в шумозащитном корпусе" fetchpriority="high"></figure>
  </div>
</div></div>
<div class="container catalog">
  <form class="filters" data-filters aria-label="Фильтры категории">
    <input type="hidden" name="cat" value="{k}">
    <div class="field"><label for="k-s">Поиск по модели</label><input id="k-s" name="s" type="search" placeholder="DFB, OPV, DAV"></div>
    <div class="field"><label for="k-p1">Мощность от, кВт</label><input id="k-p1" type="number" min="0" step="0.5" inputmode="decimal" data-key="p" data-op="min"></div>
    <div class="field"><label for="k-p2">Мощность до, кВт</label><input id="k-p2" type="number" min="0" step="0.5" inputmode="decimal" data-key="p" data-op="max"></div>
    <div class="field"><label for="k-f">Производительность от, л/мин</label><input id="k-f" type="number" min="0" step="100" inputmode="numeric" data-key="flow" data-op="min"></div>
    <div class="field"><label for="k-b">Давление</label><select id="k-b" data-key="bar" data-op="eq"><option value="">Любое</option><option value="10">10 бар</option><option value="15">15 бар</option></select></div>
    <button class="btn btn--sm" type="reset">Сбросить</button>
  </form>
  <div>
    <div class="toolbar">
      <p aria-live="polite" data-found>Найдено <span class="measure">{len(items)}</span> товаров</p>
      <div class="field field--inline"><label for="k-sort">Сортировка</label><select id="k-sort" data-sort><option value="">По серии</option><option value="p-asc">Мощность по возрастанию</option><option value="p-desc">Мощность по убыванию</option></select></div>
    </div>
    <h2 class="visually-hidden">Модели</h2>
    <ul class="cards" data-cards data-page="9">{''.join(card(p) for p in items)}</ul>
    <p class="more"><button class="btn" type="button" data-more>Показать ещё</button></p>
    <p class="empty" data-empty hidden>Нет моделей с такими параметрами. <a class="link" href="#lead">Подберём под задачу</a>.</p>
  </div>
</div>
<section class="section" aria-labelledby="pros-h">
  <div class="container rows-wrap">
    <div><h2 id="pros-h">Преимущества винтовых компрессоров</h2></div>
    <ul class="rows">
      <li><h3>Непрерывная работа</h3><p>Рассчитаны на долгую нагрузку без перерывов, в отличие от поршневых.</p></li>
      <li><h3>Ровный поток воздуха</h3><p>Нет пульсаций, давление в сети стабильнее.</p></li>
      <li><h3>Тише и компактнее</h3><p>Агрегат в шумозащитном корпусе можно ставить ближе к цеху.</p></li>
    </ul>
  </div>
</section>
<section class="section" aria-labelledby="use-h">
  <div class="container rows-wrap">
    <div><h2 id="use-h">Где применяются</h2></div>
    <ul class="rows">
      <li><h3>Производство</h3><p>Пневмоинструмент, линии упаковки и розлива, станки.</p></li>
      <li><h3>Мебельные и покрасочные цеха</h3><p>Вместе с осушителем и фильтрами дают чистый сухой воздух.</p></li>
      <li><h3>Автосервисы и шиномонтаж</h3><p>Где работает несколько постов одновременно.</p></li>
    </ul>
  </div>
</section>
<section class="section" aria-labelledby="faq-h">
  <div class="container rows-wrap"><div><h2 id="faq-h">Частые вопросы</h2></div><div>{faq_html}</div></div>
</section>
""" + lead_section("Консультация по подбору компрессора") + foot()


def product():
    p = BYID["screw-4"]
    related = "".join(card(BYID[i]) for i in ("screw-3", "screw-5", "dryer-3", "receiver-1000"))
    spec_rows = [("Модель", "DFB 30A"), ("Тип", "винтовой"), ("Мощность двигателя", "22 кВт"), ("Мощность, л. с.", "30"),
                 ("Производительность", "3000 л/мин"), ("Рабочее давление", "10 бар"), ("Электропитание", TBD), ("Габариты и масса", TBD), ("Уровень шума", TBD)]
    rows = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in spec_rows)
    kv = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["specs"])
    return head("Винтовой компрессор SAAB DFB 30A, 22 кВт | SAAB", "Винтовой компрессор SAAB DFB 30A: 22 кВт, 3000 л/мин, 10 бар. Характеристики, документы, запрос коммерческого предложения.", "catalog.html") + f"""
<div class="container">
  <ol class="crumbs" style="margin-top: var(--space-xl)"><li><a href="index.html">Главная</a></li><li><a href="catalog.html">Каталог</a></li><li><a href="category.html">Винтовые компрессоры</a></li><li aria-current="page">DFB 30A</li></ol>
  <div class="product">
    <div>
      <button class="gallery__main" type="button" data-zoom-src="assets/img/{p['img']}" aria-label="Увеличить фото">
        <figure class="plate"><img src="assets/img/{p['img']}" width="494" height="436" alt="Винтовой компрессор SAAB DFB 30A" fetchpriority="high"></figure>
        <span class="gallery__zoom">{icon("zoom-in")}</span>
      </button>
      <p class="note">Галерея и просмотр 360° появятся, когда клиент пришлёт фото модели с разных сторон.</p>
    </div>
    <div>
      <h1>Винтовой компрессор <span class="brand-name">SAAB</span> DFB 30A</h1>
      <p class="lead">Для цехов и производственных линий с постоянным расходом сжатого воздуха.</p>
      <dl class="kv kv--big">{kv}</dl>
      <p class="price price--big">Цена по запросу</p>
      <p class="note">Наличие: {TBD}</p>
      <div class="actions"><a class="btn btn--primary" href="#lead">Запросить предложение</a><button class="btn" type="button" data-add="{p['id']}">Добавить в заявку</button></div>
    </div>
  </div>
</div>
<section class="section" aria-labelledby="spec-h">
  <div class="container spec-grid">
    <div><h2 id="spec-h">Характеристики</h2><p class="note">С прежнего сайта; остальное из паспорта модели.</p></div>
    <table class="spec"><tbody>{rows}</tbody></table>
  </div>
</section>
<section class="section" aria-labelledby="desc-h">
  <div class="container rows-wrap">
    <div><h2 id="desc-h">Описание и применение</h2></div>
    <ul class="rows">
      <li><h3>Описание</h3><p>Полное описание модели клиент даст по паспорту производителя {TBD}</p></li>
      <li><h3>Где применяется</h3><p>Производственные цеха, линии упаковки, мебельные и покрасочные участки, автосервисы с несколькими постами.</p></li>
      <li><h3>С чем ставят</h3><p>Осушитель, магистральные фильтры и ресивер на 500 или 1000 л.</p></li>
    </ul>
  </div>
</section>
<section class="section" aria-labelledby="doc-h">
  <div class="container">
    <div class="head"><h2 id="doc-h">Документация</h2><p class="lead">Файлы предоставит клиент.</p></div>
    <ul class="docs"><li><span>Паспорт серии DFB</span><span class="measure muted">PDF</span><a class="link" href="#">Скачать</a></li><li><span>Схема подключения</span><span class="measure muted">PDF</span><a class="link" href="#">Скачать</a></li></ul>
  </div>
</section>
<section class="section" aria-labelledby="rel-h">
  <div class="container">
    <div class="head"><h2 id="rel-h">Похожие товары и комплектация</h2></div>
    <ul class="cards cards--4">{related}</ul>
  </div>
</section>
""" + lead_section("Запросить предложение на DFB 30A") + foot()


def about():
    dirs = "".join(f"<li><h3>{g}</h3><p>{', '.join(n for _, n, *_ in cs)}.</p></li>" for _, g, cs in GROUPS)
    return head("О компании SAAB | ООО «Аква Стрим»", "SAAB: импорт и продажа насосного, компрессорного и промышленного оборудования в Узбекистане с 2013 года. Собственный бренд компрессоров с 2020 года.", "about.html") + f"""
<div class="page-head"><div class="container">
  <ol class="crumbs"><li><a href="index.html">Главная</a></li><li aria-current="page">О компании</li></ol>
  <h1>О компании SAAB</h1>
  <p class="lead">Импорт и продажа насосного, компрессорного и промышленного оборудования для сельского хозяйства, пищевой промышленности, мебельного производства, строительства и других отраслей.</p>
</div></div>
<section class="section--s" aria-labelledby="hist-h">
  <div class="container rows-wrap">
    <div><h2 id="hist-h">История</h2></div>
    <ol class="timeline">
      <li><span class="measure">2013</span><h3>Основание компании</h3><p>Поставки воздушных компрессоров, насосного оборудования, водяных фильтров, генераторов и сварочного оборудования.</p></li>
      <li><span class="measure">2020</span><h3>Собственный бренд компрессоров</h3><p>Поршневые, винтовые и малошумные безмасляные компрессоры под брендом SAAB, контроль качества на производстве.</p></li>
      <li><span class="measure">2026</span><h3>Комплексный поставщик</h3><p>16 категорий: компрессоры и подготовка воздуха, насосы, электроснабжение, складская, садовая и строительная техника.</p></li>
    </ol>
  </div>
</section>
<section class="section" aria-labelledby="dir-h">
  <div class="container rows-wrap"><div><h2 id="dir-h">Направления и ассортимент</h2><p class="note"><a class="link" href="catalog.html">Перейти в каталог</a></p></div><ul class="rows">{dirs}</ul></div>
</section>
<section class="section" aria-labelledby="ph-h">
  <div class="container">
    <div class="head"><h2 id="ph-h">Склад и команда</h2><p class="lead">Реальные фото склада, оборудования и сотрудников: от клиента.</p></div>
    <ul class="gallery3">
      <li>{img_or_ph(None, "Склад в Ташкенте")}</li><li>{img_or_ph(None, "Команда SAAB")}</li><li>{img_or_ph("old-photo_2023-09-27_12-52-45.webp", "Фильтры и расходники на складе")}</li>
    </ul>
  </div>
</section>
<section class="section" aria-labelledby="geo-h">
  <div class="container rows-wrap"><div><h2 id="geo-h">География работы</h2></div><ul class="rows"><li><h3>Узбекистан</h3><p>Склад в Ташкенте, доставка в регионы. Список областей и сроки {TBD}</p></li></ul></div>
</section>
""" + lead_section("Свяжитесь с нами") + contacts_section() + foot()


def service():
    why = ["Бесперебойная работа компрессорного оборудования", "Максимальная эффективность работы", "Ниже эксплуатационные затраты", "Дольше срок службы"]
    risks = ["Поломка компрессора и остановка производства", "Внеплановый аварийный ремонт", "Непредсказуемые сроки и стоимость работ", "Короче срок службы, выше расход электроэнергии"]
    kinds = [("headset", "Консультации", "По подбору, монтажу и эксплуатации оборудования."),
             ("sliders-horizontal", "Помощь в подборе", "Расчёт расхода, давления и комплектации линии сжатого воздуха."),
             ("shield-check", "Гарантийное обслуживание", "Ремонт и замена по гарантии."),
             ("wrench", "ТО и ревизия винтовых блоков", "Блок изнашивается от наработки, качества масла и фильтров, перегрузок и температуры. Ревизия возвращает производительность."),
             ("package", "Расходники и запчасти", "Воздушные, масляные и сепараторные фильтры, масла, ремни.")]
    kinds_html = "".join(f'<li class="adv reveal" style="--i:{i % 3}">{icon(ic)}<h3>{t}</h3><p>{d}</p></li>' for i, (ic, t, d) in enumerate(kinds))
    return head("Сервис компрессоров | SAAB", "Сервис и ТО компрессоров SAAB: консультации, подбор, гарантийное обслуживание, ревизия винтовых блоков, расходники. Доставка и оплата.", "service.html") + f"""
<div class="page-head"><div class="container">
  <ol class="crumbs"><li><a href="index.html">Главная</a></li><li aria-current="page">Сервис</li></ol>
  <h1>Сервис и техническая поддержка</h1>
  <p class="lead">Регулярное обслуживание держит компрессор в работе и снижает затраты на эксплуатацию.</p>
</div></div>
<section class="section--s" aria-labelledby="why-h">
  <div class="container twocol">
    <div><h2 id="why-h">Зачем нужен сервис</h2><ul class="checks">{''.join(f'<li>{icon("shield-check")}{t}</li>' for t in why)}</ul></div>
    <div><h2>Без сервиса</h2><ul class="checks checks--warn">{''.join(f'<li>{icon("wrench")}{t}</li>' for t in risks)}</ul></div>
  </div>
</section>
<section class="section" aria-labelledby="kinds-h">
  <div class="container"><div class="head"><h2 id="kinds-h">Виды услуг</h2><p class="lead">Перечень подтверждает клиент: только фактически оказываемые услуги.</p></div><ul class="advs">{kinds_html}</ul></div>
</section>
<section class="section" aria-labelledby="proc-h">
  <div class="container"><div class="head"><h2 id="proc-h">Как обратиться</h2></div>
    <ol class="steps" data-steps>
      <li>{icon("phone")}<h3><span class="step__n measure">01</span> Звонок или заявка</h3><p>Модель, наработка и что случилось.</p></li>
      <li>{icon("search")}<h3><span class="step__n measure">02</span> Диагностика</h3><p>Специалист оценивает состояние оборудования.</p></li>
      <li>{icon("file-check")}<h3><span class="step__n measure">03</span> Смета</h3><p>Работы, запчасти и сроки.</p></li>
      <li>{icon("wrench")}<h3><span class="step__n measure">04</span> Работы</h3><p>ТО, ремонт или ревизия.</p></li>
    </ol>
  </div>
</section>
<section class="section" aria-labelledby="sp-h">
  <div class="container"><div class="head"><h2 id="sp-h">Специалисты</h2><p class="lead">Фото сервисной команды и работ: от клиента.</p></div>
    <ul class="gallery3"><li>{img_or_ph(None, "Сервисный инженер")}</li><li>{img_or_ph("old-photo_2023-09-27_12-52-46.webp", "Сепараторный фильтр для винтового компрессора")}</li><li>{img_or_ph("old-image010.webp", "Запчасти компрессорных головок")}</li></ul>
  </div>
</section>
<section class="section" id="delivery" aria-labelledby="del-h">
  <div class="container rows-wrap">
    <div><h2 id="del-h">Доставка и оплата</h2><p class="note">Условия с shimge-uzbekistan.uz, клиент подтверждает для SAAB.</p></div>
    <ul class="rows">
      <li><h3>Самовывоз</h3><p>Со склада: {CONTACT['address']}.</p></li>
      <li><h3>Доставка</h3><p>Во все области через BTS, Fargo, Express или грузовым транспортом до объекта.</p></li>
      <li><h3>Оплата</h3><p>Безналичный расчёт или карта. ЭСФ через Didox и Soliq с НДС <span class="measure">12 %</span>.</p></li>
    </ul>
  </div>
</section>
""" + lead_section("Заявка на сервис", "Опишите оборудование и проблему, перезвоним и согласуем выезд.") + foot()


for name, fn in [("index.html", index), ("catalog.html", catalog), ("category.html", category), ("product.html", product), ("about.html", about), ("service.html", service)]:
    open(name, "w").write(fn())
    print("wrote", name)
