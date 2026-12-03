"""Генератор прототипа каталога компании SAAB (импорт оборудования, Узбекистан).
Запуск: python3 build.py  (пишет index.html, catalog.html, product.html, services.html)
Категории: список клиента от 03.12.2026. Модели с ТТХ: пока только насосы SHIMGE из прежнего проекта,
бренды в ассортименте SAAB уточняются. Контакты, логотип и цвета: [уточнить].
"""
import json
from html import escape as e

TBD = "[уточнить]"
# Контакты и условия: с shimge-uzbekistan.uz, это сайт той же компании SAAB (подтверждено 03.12.2026).
PHONE, PHONE_HREF = "+998 97 743 37 38", "+998977433738"
ADDRESS = "Ташкент, Карасарайская улица"

# 16 категорий клиента, сгруппированы в 5 направлений (группировку подтверждает клиент).
GROUPS = [
    ("pumps", "Насосы", [("centrifugal", "Центробежный насос"), ("borehole", "Скважинный насос"), ("submersible", "Погружной насос"), ("vertical", "Вертикальный насос")]),
    ("air", "Компрессоры и подготовка воздуха", [("screw", "Винтовой компрессор"), ("piston", "Поршневой компрессор"), ("dryer", "Осушитель"), ("filter", "Магистральный фильтр"), ("receiver", "Ресивер")]),
    ("power", "Электропитание", [("generator", "Генератор"), ("stabilizer", "Стабилизатор")]),
    ("warehouse", "Складская техника", [("stacker", "Штабелер"), ("pallet", "Рохля")]),
    ("garden", "Сельхоз и садовая техника", [("tractor", "Дизельный трактор"), ("mower", "Газонокосилка"), ("motopump", "Мотопомпа")]),
]
CATNAME = {k: n for _, _, cs in GROUPS for k, n in cs}
NCATS = len(CATNAME)

# q: м³/ч, h: м, p: кВт. ТТХ из исходника сайта SHIMGE (equipmentData.ts), сверить с паспортами.
MODELS = [
    dict(id="blt16", name="BLT 16-8", full="Вертикальный многоступенчатый насос SHIMGE BLT 16-8", cat="vertical", line="Нержавеющая сталь AISI 304", q=16, h=110, p=11, img="blt16.webp"),
    dict(id="blt32", name="BLT 32-5", full="Вертикальный многоступенчатый насос SHIMGE BLT 32-5", cat="vertical", line="Нержавеющая сталь AISI 304", q=32, h=75, p=15, img="blt32.webp"),
    dict(id="blt4", name="BLT 4-12", full="Вертикальный насос высокого давления SHIMGE BLT 4-12", cat="vertical", line="Высокого давления", q=4, h=114, p=3, img="blt4.webp"),
    dict(id="4sgm", name="4SGm 4/18", full="Скважинный насос SHIMGE 4SGm 4/18", cat="borehole", line="Скважина 4 дюйма", q=6, h=135, p=1.5, img="4sgm.jpg"),
    dict(id="200qj", name="200QJ 25-70", full="Скважинный насос SHIMGE 200QJ 25-70", cat="borehole", line="Скважина 8 дюймов", q=25, h=70, p=7.5, img="200qj.webp"),
    dict(id="qdx", name="QDX 1.5-32-0.75", full="Погружной насос SHIMGE QDX 1.5-32-0.75", cat="submersible", line="С поплавковым выключателем", q=5, h=33, p=0.75, img="qdx.jpg"),
    dict(id="wq50", name="50WQ15-15-4", full="Погружной дренажно-фекальный насос SHIMGE 50WQ15-15-4", cat="submersible", line="Проход частиц до 35 мм", q=35, h=15, p=4, img="wq.jpg"),
    dict(id="wqd", name="WQD 10-10 CUT", full="Погружной фекальный насос SHIMGE WQD 10-10 с ножом", cat="submersible", line="С режущим ножом", q=16, h=14, p=0.75, img="wq.jpg"),
]

NAV = [("catalog.html", "Каталог"), ("index.html#solutions", "Отрасли"), ("services.html", "Услуги"), ("index.html#about", "О компании"), ("index.html#contacts", "Контакты")]


def fmt(x):
    return f"{x:g}".replace(".", ",")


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
    <a class="wordmark brand-name" href="index.html" aria-label="SAAB, на главную">SAAB<small>Оборудование для бизнеса</small></a>
    <nav aria-label="Основное меню"><ul class="nav__links" id="menu">{links}</ul></nav>
    <div class="nav__end">
      <div class="lang"><a href="#" aria-current="true" lang="ru">Рус</a><a href="#" lang="uz">Oʻz</a></div>
      <a class="nav__tel" href="tel:{PHONE_HREF}">{PHONE}</a>
      <a class="btn btn--primary btn--sm" href="#rfq">Запрос КП</a>
      <button class="btn btn--sm nav__menu" type="button" aria-expanded="false" aria-controls="menu" data-menu>Меню</button>
    </div>
  </div>
</header>
<main id="main">
"""


def rfq_section(title="Запросите коммерческое предложение"):
    return f"""
<section class="band" id="rfq" aria-labelledby="rfq-h">
  <div class="container close">
    <div id="contacts">
      <h2 id="rfq-h">{title}</h2>
      <ul class="facts">
        <li><small>Отдел продаж и склад</small><a class="link" href="tel:{PHONE_HREF}">{PHONE}</a></li>
        <li><small>Часы работы</small><span>С понедельника по субботу, <span class="measure">9:00</span> до <span class="measure">18:00</span> по Ташкенту</span></li>
        <li><small>Склад и самовывоз</small><span>{ADDRESS}</span></li>
        <li><small>Telegram</small><a class="link" href="https://t.me/Rustamshimge">@Rustamshimge</a></li>
      </ul>
    </div>
    <form class="form" data-endpoint="" novalidate>
      <p class="form__spec" data-spec-summary hidden></p>
      <div class="field"><label for="f-name">Компания или имя</label><input id="f-name" name="name" autocomplete="organization" required></div>
      <div class="field"><label for="f-tel">Телефон</label><input id="f-tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" placeholder="+998" required></div>
      <div class="field wide"><label for="f-msg">Что нужно</label><textarea id="f-msg" name="message" placeholder="Оборудование, количество или задача: объект, параметры, сроки"></textarea></div>
      <div class="field wide"><label for="f-file">Опросный лист или ТЗ</label><input id="f-file" name="file" type="file" accept=".pdf,.xls,.xlsx,.doc,.docx,.jpg,.png"></div>
      <label class="check wide"><input type="checkbox" name="agree" required> Согласен на обработку персональных данных</label>
      <div class="form__foot"><button class="btn btn--primary" type="submit">Отправить запрос</button><p class="form__help" aria-live="polite"></p></div>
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
      <a class="wordmark brand-name" href="index.html">SAAB<small>Оборудование для бизнеса</small></a>
      <div>
        <p>SAAB: импорт и продажа насосного, компрессорного и промышленного оборудования, складской, строительной и садовой техники в Узбекистане. Склад и отдел продаж: {ADDRESS}, телефон {PHONE}. Доставка во все области.</p>
        <ul class="footer__links">{links}<li><a href="#">Политика конфиденциальности</a></li></ul>
      </div>
    </div>
    <p class="footer__legal">Прототип для согласования структуры и дизайна. Модели насосов взяты для примера; бренды по категориям и логотип уточняются.</p>
  </div>
</footer>
<div class="specbar" data-specbar aria-live="polite">
  <div class="container specbar__in">
    <p>В спецификации <span class="measure" data-spec-count>0</span> <span data-spec-word>позиций</span></p>
    <button class="btn btn--sm" type="button" data-spec-clear>Очистить</button>
    <a class="btn btn--primary btn--sm" href="#rfq">Запросить КП</a>
  </div>
</div>
<script>window.SAAB_MODELS = {json.dumps({m['id']: m['name'] for m in MODELS}, ensure_ascii=False)};</script>
<script src="app.js"></script>
</body>
</html>
"""


def model_rows():
    return "\n".join(f"""<tr data-q="{m['q']}" data-h="{m['h']}" data-p="{m['p']}" data-cat="{m['cat']}">
  <td><div class="model"><figure class="plate thumb"><img src="assets/img/{m['img']}" alt="" loading="lazy" width="56" height="56"></figure><div><a class="brand-name" href="product.html">{e(m['name'])}</a><small>{CATNAME[m['cat']]}</small></div></div></td>
  <td class="measure">{fmt(m['q'])}</td><td class="measure">{fmt(m['h'])}</td><td class="measure">{fmt(m['p'])}</td>
  <td data-needs-js><button class="btn btn--sm" type="button" data-add="{m['id']}" aria-label="Добавить {e(m['name'])} в спецификацию">В спецификацию</button></td>
</tr>""" for m in MODELS)


TABLE_HEAD = '<thead><tr><th scope="col">Модель</th><th scope="col" class="r">Q, м³/ч</th><th scope="col" class="r">H, м</th><th scope="col" class="r">P, кВт</th><th scope="col" data-needs-js><span class="visually-hidden">Действие</span></th></tr></thead>'


def groups_html():
    return "".join(
        f"<li><h3>{g}</h3><p>{', '.join(f'<a class=\"link\" href=\"catalog.html?cat={k}\">{n}</a>' for k, n in cs)}</p></li>"
        for _, g, cs in GROUPS)


def index():
    panels = [
        ("4sgm.jpg", "Сельское хозяйство", "Скважинные и погружные насосы для орошения и водозабора, мотопомпы, дизельные тракторы.", "borehole", "Скважинный насос SHIMGE 4SGm с кабелем и пультом"),
        ("blt16.webp", "Пищевое и мебельное производство", "Вертикальные насосы для водоподготовки, компрессоры, осушители и фильтры для чистого сжатого воздуха.", "vertical", "Вертикальный многоступенчатый насос SHIMGE BLT 16-8"),
        ("wq.jpg", "Строительство", "Погружные насосы для откачки воды, генераторы и стабилизаторы для площадки.", "submersible", "Погружные дренажно-фекальные насосы SHIMGE"),
        ("station2.jpg", "Водоснабжение объектов", "Группы вертикальных насосов для повышения давления в зданиях и на предприятиях.", "vertical", "Насосная установка из трёх вертикальных насосов"),
    ]
    panel_html = "".join(f"""<article class="panel" data-panel="assets/img/{img}" data-alt="{e(alt)}">
  <figure class="plate"><img src="assets/img/{img}" alt="{e(alt)}" loading="lazy"></figure>
  <h3>{t}</h3><p>{d}</p><p><a class="link" href="catalog.html?cat={k}">Оборудование в каталоге</a></p>
</article>""" for img, t, d, k, alt in panels)
    approach = [
        ("Широкий выбор", f"{NCATS} категорий: насосы, компрессоры, подготовка воздуха, генераторы, стабилизаторы, складская и садовая техника."),
        ("Консультация", "Подбираем оборудование под задачу и объект."),
        ("Комплексный подход", "Насос, компрессор, питание и складская техника для одного объекта в одной заявке."),
        ("Доставка и сервис", "Склад в Ташкенте, доставка во все области Узбекистана, гарантия и запчасти."),
    ]
    rows = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in approach)
    return head("SAAB | насосы, компрессоры и промышленное оборудование в Узбекистане", "SAAB: импорт и продажа насосов, компрессоров, генераторов, стабилизаторов, складской и садовой техники. Подбор и консультация, Ташкент.", "index.html") + f"""
<section class="hero" aria-labelledby="hero-h">
  <div class="container hero__grid">
    <div>
      <h1 id="hero-h"><span class="hero__fig"><span class="measure">{NCATS}</span><span>категорий оборудования</span></span>Надёжное оборудование для вашего бизнеса</h1>
      <p class="lead">Насосы, компрессоры и промышленное оборудование для сельского хозяйства, производства и строительства в Узбекистане.</p>
      <div class="actions"><a class="btn btn--primary" href="catalog.html">Открыть каталог</a><a class="btn" href="#rfq">Отправить опросный лист</a></div>
    </div>
    <div class="hero__visual framed ticks">
      <figure class="plate">
        <img src="assets/img/blt16.webp" width="400" height="225" alt="Вертикальный многоступенчатый насос SHIMGE BLT 16-8" fetchpriority="high">
        <figcaption class="strip">
          <div><small>Модель</small><b class="brand-name">BLT 16-8</b></div>
          <div><small>Напор</small><b class="measure">110 м</b></div>
          <div><small>Подача</small><b class="measure">16 м³/ч</b></div>
        </figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="cat-h">
  <div class="container rows-wrap">
    <div><h2 id="cat-h">Каталог</h2><p class="note"><a class="link" href="catalog.html">Весь каталог с фильтрами</a></p></div>
    <ul class="rows">{groups_html()}</ul>
  </div>
</section>

<section class="section--l" id="solutions" aria-labelledby="sol-h">
  <div class="container">
    <div class="head"><h2 id="sol-h">Оборудование по отраслям</h2><p class="lead">Начните с объекта, а не с типа оборудования.</p></div>
    <div class="pinned">
      <div class="pinned__visual framed ticks"><figure class="plate"><img src="assets/img/4sgm.jpg" alt="Скважинный насос SHIMGE 4SGm с кабелем и пультом" data-pinned-img></figure></div>
      <div class="panels">{panel_html}</div>
    </div>
  </div>
</section>

<section class="section" id="select" aria-labelledby="sel-h">
  <div class="container selector">
    <div>
      <h2 id="sel-h">Подбор насоса по напору и расходу</h2>
      <form class="fields" data-selector>
        <div class="field"><label for="s-h">Напор H, м</label><input id="s-h" type="number" min="0" step="1" inputmode="decimal" placeholder="50"></div>
        <div class="field"><label for="s-q">Расход Q, м³/ч</label><input id="s-q" type="number" min="0" step="0.5" inputmode="decimal" placeholder="5"></div>
      </form>
      <p class="result-count" aria-live="polite" data-selector-count>Показаны все {len(MODELS)} моделей с полными ТТХ.</p>
      <p class="note">Подходят модели, у которых номинальные Q и H не ниже заданных. Точный подбор по кривой делает инженер.</p>
    </div>
    <div class="table-wrap"><table class="models" data-models>{TABLE_HEAD}<tbody>{model_rows()}</tbody></table></div>
  </div>
</section>

<section class="section--l" id="about" aria-labelledby="about-h">
  <div class="container rows-wrap">
    <div><h2 id="about-h">О компании SAAB</h2><p class="note">Импорт и продажа оборудования для сельского хозяйства, пищевой промышленности, мебельного производства, строительства и других отраслей.</p></div>
    <ul class="rows">{rows}</ul>
  </div>
</section>
""" + rfq_section() + foot()


def card(m):
    return f"""<li class="card" data-cat="{m['cat']}" data-q="{m['q']}" data-h="{m['h']}" data-p="{m['p']}">
  <figure class="plate"><img src="assets/img/{m['img']}" alt="{e(m['full'])}" loading="lazy"></figure>
  <div class="card__body">
    <h3><a class="brand-name" href="product.html">{e(m['full'])}</a></h3>
    <small>{CATNAME[m['cat']]}</small>
    <dl class="kv"><div><dt>Q, м³/ч</dt><dd>{fmt(m['q'])}</dd></div><div><dt>H, м</dt><dd>{fmt(m['h'])}</dd></div><div><dt>P, кВт</dt><dd>{fmt(m['p'])}</dd></div></dl>
  </div>
  <div class="card__actions"><a class="btn btn--sm" href="#rfq">Запрос КП</a><button class="btn btn--sm" type="button" data-add="{m['id']}" data-needs-js aria-label="Добавить {e(m['name'])} в спецификацию">В спецификацию</button></div>
</li>"""


def catalog():
    def chk(k, n):
        c = sum(1 for m in MODELS if m["cat"] == k)
        return f'<label class="check"><input type="checkbox" name="cat" value="{k}"{"" if c else " disabled"}> {n} <span class="measure">{c}</span></label>'
    sets = "".join(f'<fieldset><legend>{g}</legend>{"".join(chk(k, n) for k, n in cs)}</fieldset>' for _, g, cs in GROUPS)
    return head("Каталог оборудования | SAAB", "Каталог SAAB: насосы, компрессоры, осушители, фильтры, ресиверы, генераторы, стабилизаторы, штабелеры, рохли, тракторы, газонокосилки, мотопомпы.", "catalog.html") + f"""
<div class="page-head"><div class="container">
  <ol class="crumbs"><li><a href="index.html">Главная</a></li><li aria-current="page">Каталог</li></ol>
  <h1>Каталог оборудования SAAB</h1>
  <p class="lead">{NCATS} категорий. В прототипе {len(MODELS)} насосов с полными ТТХ, остальные категории наполним из данных клиента.</p>
</div></div>
<div class="container catalog">
  <form class="filters" data-filters aria-label="Фильтры каталога">
    <div class="field"><label for="c-s">Поиск по модели</label><input id="c-s" name="s" type="search" placeholder="BLT, 4SGm, WQ"></div>
    {sets}
    <div class="field"><label for="c-h">Напор от, м</label><input id="c-h" name="h" type="number" min="0" inputmode="decimal"></div>
    <div class="field"><label for="c-q">Расход от, м³/ч</label><input id="c-q" name="q" type="number" min="0" step="0.5" inputmode="decimal"></div>
    <div class="field"><label for="c-p">Мощность до, кВт</label><input id="c-p" name="p" type="number" min="0" step="0.1" inputmode="decimal"></div>
    <button class="btn btn--sm" type="reset">Сбросить фильтры</button>
  </form>
  <div>
    <div class="toolbar">
      <p aria-live="polite" data-found>Найдено <span class="measure">{len(MODELS)}</span> моделей</p>
      <div class="seg" role="group" aria-label="Вид каталога" data-needs-js><button type="button" aria-pressed="true" data-view="cards">Плитка</button><button type="button" aria-pressed="false" data-view="table">Таблица</button></div>
    </div>
    <h2 class="visually-hidden">Модели</h2>
    <ul class="cards" data-cards>{''.join(card(m) for m in MODELS)}</ul>
    <div class="table-wrap" data-table hidden><table class="models" data-models>{TABLE_HEAD}<tbody>{model_rows()}</tbody></table></div>
    <p class="empty" data-empty hidden>Нет моделей с такими параметрами. Ослабьте фильтр или <a class="link" href="#rfq">отправьте задачу инженеру</a>.</p>
  </div>
</div>
""" + rfq_section("Не нашли модель? Подберём") + foot()


def product():
    m = MODELS[0]
    curve = [(8, 128), (12, 120), (16, 110), (20, 96), (22, 84)]
    W, H, L, B, T, R = 560, 320, 48, 40, 16, 16
    qx = lambda q: L + q / 25 * (W - L - R)
    hy = lambda h: T + (1 - h / 140) * (H - T - B)
    pts = " ".join(f"{qx(q):.1f},{hy(h):.1f}" for q, h in curve)
    grid = "".join(f'<line class="grid" x1="{L}" x2="{W-R}" y1="{hy(v):.1f}" y2="{hy(v):.1f}"/><text x="{L-8}" y="{hy(v)+4:.1f}" text-anchor="end">{v}</text>' for v in (0, 35, 70, 105, 140))
    xt = "".join(f'<text x="{qx(v):.1f}" y="{H-B+20}" text-anchor="middle">{v}</text>' for v in (0, 5, 10, 15, 20, 25))
    dots = "".join(f'<circle class="{"nominal" if q == 16 else "pt"}" cx="{qx(q):.1f}" cy="{hy(h):.1f}" r="{5 if q == 16 else 3.5}"/>' for q, h in curve)
    chart = f"""<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="qh-t qh-d">
<title id="qh-t">Кривая Q-H насоса BLT 16-8</title><desc id="qh-d">Напор падает со 128 м при 8 м³/ч до 84 м при 22 м³/ч; номинальная точка 110 м при 16 м³/ч.</desc>
{grid}{xt}<line class="axis" x1="{L}" x2="{W-R}" y1="{H-B}" y2="{H-B}"/>
<polyline class="curve" points="{pts}"/>{dots}
<text class="lbl" x="{L}" y="{T-2}">H, м</text><text class="lbl" x="{W-R}" y="{H-4}" text-anchor="end">Q, м³/ч</text>
<text x="{qx(16)+10:.1f}" y="{hy(110)-10:.1f}">16 / 110</text>
</svg>"""
    specs = [
        ("Номинальная подача Q", "16 м³/ч"), ("Номинальный напор H", "110 м"), ("Мощность двигателя P2", "11 кВт"),
        ("Электропитание", "380 В, 3 фазы, 50 Гц"), ("Максимальное рабочее давление", "25 бар"),
        ("Температура жидкости", "от −15 до +120 °C"), ("Присоединение", "DN50"), ("Степень защиты", "IP55"),
        ("Класс энергоэффективности", "IE3", True), ("Материал проточной части", "Нержавеющая сталь AISI 304", True),
    ]
    rows = "".join(f'<tr><th scope="row">{s[0]}</th><td{" class=\"text\"" if len(s) > 2 else ""}>{s[1]}</td></tr>' for s in specs)
    related = "".join(card(x) for x in MODELS[1:4])
    return head("SHIMGE BLT 16-8 | вертикальный насос | SAAB", "SHIMGE BLT 16-8: Q 16 м³/ч, H 110 м, 11 кВт, AISI 304. Характеристики, кривая Q-H, запрос КП в SAAB.", "catalog.html") + f"""
<div class="container">
  <ol class="crumbs" style="margin-top: var(--space-xl)"><li><a href="index.html">Главная</a></li><li><a href="catalog.html">Каталог</a></li><li><a href="catalog.html?cat=vertical">Вертикальный насос</a></li><li aria-current="page">BLT 16-8</li></ol>
  <div class="product">
    <div class="framed ticks"><figure class="plate"><img src="assets/img/blt16.webp" width="400" height="225" alt="Вертикальный многоступенчатый насос SHIMGE BLT 16-8"></figure></div>
    <div>
      <h1>SHIMGE BLT 16-8</h1>
      <p class="lead">Вертикальный многоступенчатый насос из AISI 304 для повышения давления, водоподготовки и промышленности.</p>
      <ul class="keys">
        <li>Проточная часть из нержавеющей стали AISI 304</li>
        <li>Двигатель класса IE3, 380 В</li>
        <li>Рабочее давление до 25 бар</li>
      </ul>
      <div class="actions"><a class="btn btn--primary" href="#rfq">Запросить КП</a><button class="btn" type="button" data-add="{m['id']}" data-needs-js>В спецификацию</button></div>
      <p class="note">Цена по запросу.</p>
    </div>
  </div>
</div>

<section class="section" aria-labelledby="fig-h">
  <div class="container">
    <h2 id="fig-h" class="visually-hidden">Рабочая точка</h2>
    <div class="figs">
      <div><b>110<span class="unit"> м</span></b><span>Напор в номинальной точке</span></div>
      <div><b>16<span class="unit"> м³/ч</span></b><span>Подача в номинальной точке</span></div>
      <div><b>11<span class="unit"> кВт</span></b><span>Мощность двигателя</span></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="spec-h">
  <div class="container">
    <div class="head"><h2 id="spec-h">Характеристики</h2><p class="lead">Из паспорта модели; точку на кривой подтвердит инженер.</p></div>
    <div class="spec-grid"><table class="spec"><tbody>{rows}</tbody></table><figure style="margin:0">{chart}</figure></div>
  </div>
</section>

<section class="section" aria-labelledby="doc-h">
  <div class="container">
    <div class="head"><h2 id="doc-h">Документы</h2><p class="lead">Файлы предоставит клиент перед запуском.</p></div>
    <ul class="docs">
      <li><span>Технический паспорт серии BLT</span><span class="measure muted">PDF</span><a class="link" href="#">Скачать</a></li>
      <li><span>Сертификат соответствия</span><span class="measure muted">PDF</span><a class="link" href="#">Скачать</a></li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="rel-h">
  <div class="container">
    <div class="head"><h2 id="rel-h">С этим смотрят</h2><p class="lead">Та же серия и скважинные насосы.</p></div>
    <ul class="related">{related}</ul>
  </div>
</section>
""" + rfq_section("Запросить КП на BLT 16-8") + foot()


def services():
    items = [
        ("Подбор и консультация", "Пришлите опросный лист, схему или параметры: подберём оборудование и пришлём КП."),
        ("Комплексная поставка", "Оборудование из разных категорий для одного объекта в одной заявке и одном договоре."),
        ("Доставка", "Во все области через BTS, Fargo, Express или грузовым транспортом до объекта; груз страхуется в пути."),
        ("Самовывоз", f"Со склада: {ADDRESS}. При наличии модели отгрузка в день обращения."),
        ("Пусконаладка", "Консультации инженеров при монтаже и первом запуске."),
        ("Гарантия и запчасти", "Гарантийное обслуживание и замена, оригинальные запчасти на складе в Ташкенте."),
        ("Документы и оплата", 'Договор с юрлицами и частными клиентами. Безналичный расчёт или карта, ЭСФ через Didox и Soliq с НДС <span class="measure">12 %</span>.'),
    ]
    rows = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in items)
    return head("Услуги | SAAB", "Подбор оборудования, комплексная поставка, доставка по Узбекистану, сервис и запчасти.", "services.html") + f"""
<div class="page-head"><div class="container">
  <ol class="crumbs"><li><a href="index.html">Главная</a></li><li aria-current="page">Услуги</li></ol>
  <h1>Подбор, поставка и сервис</h1>
  <p class="lead">Профессиональная консультация и комплексный подход к каждому клиенту.</p>
</div></div>
<section class="section--s" aria-labelledby="svc-h">
  <div class="container rows-wrap"><div><h2 id="svc-h">Что мы делаем</h2></div><ul class="rows">{rows}</ul></div>
</section>
""" + rfq_section("Заявка на услугу") + foot()


for name, fn in [("index.html", index), ("catalog.html", catalog), ("product.html", product), ("services.html", services)]:
    open(name, "w").write(fn())
    print("wrote", name)
