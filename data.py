"""Данные прототипа SAAB.
Компрессоры, осушители, ресиверы: со старого сайта saabcompressor.uz (выгрузка 03.12.2026, бренд SAAB Air Compressor).
Насосы: SHIMGE с shimge-uzbekistan.uz (сайт той же компании). ТТХ сверить с паспортами перед запуском.
"""

CONTACT = dict(
    phones=[("+998 97 425 55 45", "+998974255545"), ("+998 95 146 54 24", "+998951465424")],
    whatsapp="https://wa.me/998974255545",
    telegram=("@SAAB_COMPRESSOR", "https://t.me/SAAB_COMPRESSOR"),
    instagram=("saab_kompressor", "https://www.instagram.com/saab_kompressor/"),
    address="Ташкент, Карасарайская улица, 322Д",
    hours="С понедельника по пятницу, с 9:00 до 17:00",
    map="https://maps.google.com/maps?q=%D0%A2%D0%B0%D1%88%D0%BA%D0%B5%D0%BD%D1%82%2C%20%D0%9A%D0%B0%D1%80%D0%B0%D1%81%D0%B0%D1%80%D0%B0%D0%B9%D1%81%D0%BA%D0%B0%D1%8F%20322%D0%94&output=embed",
)

# 16 категорий клиента в 5 направлениях. img: концепт-изображения из SAAB_assets_for_layout, до замены на фото клиента.
GROUPS = [
    ("air", "Компрессорное оборудование", [
        ("screw", "Винтовые компрессоры", "Для непрерывной работы цехов и линий: от 7,5 до 75 кВт.", "cat-screw.webp"),
        ("piston", "Поршневые компрессоры", "Для мастерских, автосервисов и малых производств, в том числе безмасляные.", "cat-piston.webp"),
        ("dryer", "Осушители", "Рефрижераторные осушители: сухой воздух для пневматики и покраски.", "cat-dryer.webp"),
        ("filter", "Магистральные фильтры", "Очистка сжатого воздуха от масла, влаги и частиц.", "cat-filter.webp"),
        ("receiver", "Ресиверы", "Запас воздуха и сглаживание пульсаций, от 300 до 1500 л.", "cat-receiver.webp"),
    ]),
    ("pumps", "Насосное оборудование", [
        ("centrifugal", "Центробежные насосы", "Перекачка чистой воды для водоснабжения и полива.", "cat-centrifugal.webp"),
        ("borehole", "Скважинные насосы", "Водозабор из скважин на 4, 6 и 8 дюймов.", "cat-borehole.webp"),
        ("submersible", "Погружные насосы", "Дренаж, откачка и канализация.", "cat-submersible.webp"),
        ("vertical", "Вертикальные насосы", "Многоступенчатые насосы для повышения давления.", "cat-vertical.webp"),
    ]),
    ("power", "Электроснабжение", [
        ("generator", "Генераторы", "Резервное и автономное питание объектов.", "cat-generator.webp"),
        ("stabilizer", "Стабилизаторы", "Защита оборудования от скачков напряжения.", "cat-stabilizer.webp"),
    ]),
    ("warehouse", "Складская техника", [
        ("stacker", "Штабелеры", "Подъём и складирование паллет на стеллажи.", "cat-stacker.webp"),
        ("pallet", "Рохли", "Гидравлические тележки для перемещения паллет.", "cat-pallet.webp"),
    ]),
    ("garden", "Садовая и строительная техника", [
        ("tractor", "Дизельные тракторы", "Для фермерских хозяйств и стройплощадок.", "cat-tractor.webp"),
        ("mower", "Газонокосилки", "Уход за газонами и территориями.", "cat-mower.webp"),
        ("motopump", "Мотопомпы", "Перекачка воды без электросети.", "cat-motopump.webp"),
    ]),
]
CATS = {k: dict(name=n, desc=d, img=i, group=g) for g, _, cs in GROUPS for k, n, d, i in cs}

SCREW = """DFB 10A 7.5 10 1000 10
DFB 15A 11 15 1400 10
DFB 20A 15 20 2100 10
DFB 25A 18.5 25 2600 10
DFB 30A 22 30 3000 10
DFB 40A 30 40 4500 10
DFB 50A 37 50 5600 10
DFB 60A 45 60 6300 10
DFB 75A 55 75 8500 10
DFB 100A 75 100 11000 10
OPV 10A 7.5 10 1000 10
OPV 15A 11 15 1400 10
OPV 20A 15 20 2100 10
OPV 25A 18.5 25 2600 10
OPV 30A 22 30 3000 10
OPV 40A 30 40 4500 10
OPV 50A 37 50 5600 10
OPV 60A 45 60 6300 10
OPV 75A 55 75 8500 10
OPV 100A 75 100 11000 10
DAV 11 11 15 1005 15
DAV 15 15 20 1520 15
DAV 22 22 30 2400 15"""

# model | кВт | л/мин | бар | ресивер, л | безмасляный
PISTON = """SGBM 20|1.1|158|8|20|
SGBM 24|1.5|198|8|24|
SGBM 40|1.1|158|8|40|
SGBM 50|1.8|213|8|50|
SG 2051|1.5|170|8|100|
SGJ 2051|1.5|170|8|100|
SG 2055|1.5|200|8|100|
SG 2065|2.2|250|8|100|
SGJ 1070-T|2.2|200|12.5|100|
SG 2070B|2.2|300|8|100|
SG 2070D|2.2|300|8|200|
SGJ 2070|2.2|300|8|100|
SG 3065|3|360|8|150|
SG 3065|3|360|8|200|
SG 1090T|4|600|12.5|150|
SG 2090|4|600|8|150|
SG 2090|4|600|8|200|
SG 3080|5.5|670|8|200|
SG 3090|7.5|900|8|250|
SG 2090T|7.5|750|12.5|250|
SGJ 2090T|7.5|750|12.5|250|
SG 3095|7.5|1000|8|300|
SG 3105|11|1500|8|500|
SGJ 2100-T|11|1200|12.5|300|
SG 3120|15|2000|8|500|
SGW 550-9L|0.55|53|7|9|1
SGW 750-24|0.75|75|7|24|1
SGW 550*2-50L|1.1|106|7|50|1
SGW 1500-50L|1.5|150|7|50|1
SGW 750*2-70L|1.5|150|7|70|1
SGW 750*3-100L|2.25|225|7|100|1
SGW 1100*3-120L|3.3|330|7|120|1
SGW 1500*3-150L|4.5|450|7|150|1
KCW 1600-24L|1.6|139|7|24|1
KCW 1500M-50L|1.5|150|7|50|1"""

# model | кВт | м³/мин
DRYER = """SG 10NF|0.37|1.6
SG 20NF|0.52|2.6
SG 30NF|0.73|3.8
SG 60NF|1.26|7
SG 80NF|1.87|8.5
SG 100NF|2.43|11
SG 120NF|2.63|13
SG 150NF|2.7|17"""

RECEIVERS = [300, 500, 600, 1000, 1500]

# q м³/ч, h м, p кВт
PUMPS = [
    ("blt16", "SHIMGE BLT 16-8", "vertical", 16, 110, 11, "blt16.webp"),
    ("blt32", "SHIMGE BLT 32-5", "vertical", 32, 75, 15, "blt32.webp"),
    ("blt4", "SHIMGE BLT 4-12", "vertical", 4, 114, 3, "blt4.webp"),
    ("4sgm", "SHIMGE 4SGm 4/18", "borehole", 6, 135, 1.5, "4sgm.jpg"),
    ("200qj", "SHIMGE 200QJ 25-70", "borehole", 25, 70, 7.5, "200qj.webp"),
    ("qdx", "SHIMGE QDX 1.5-32-0.75", "submersible", 5, 33, 0.75, "qdx.jpg"),
    ("wq50", "SHIMGE 50WQ15-15-4", "submersible", 35, 15, 4, "wq.jpg"),
    ("wqd", "SHIMGE WQD 10-10 CUT", "submersible", 16, 14, 0.75, "wq.jpg"),
]


def num(x):
    return float(x)


def fmt(x):
    return f"{x:g}".replace(".", ",")


def products():
    out = []
    for i, line in enumerate(SCREW.splitlines()):
        *name, kw, hp, lpm, bar = line.split()
        name = " ".join(name)
        out.append(dict(id=f"screw-{i}", name=f"Винтовой компрессор SAAB {name}", short=name, cat="screw", img="old-image009.webp",
                        p=num(kw), flow=num(lpm), bar=num(bar),
                        specs=[("Мощность", f"{fmt(num(kw))} кВт"), ("Производительность", f"{int(lpm)} л/мин"), ("Давление", f"{fmt(num(bar))} бар")]))
    for i, line in enumerate(PISTON.splitlines()):
        name, kw, lpm, bar, vol, oilfree = line.split("|")
        kind = "Безмасляный компрессор" if oilfree else "Поршневой компрессор"
        img = "old-image006.webp" if oilfree else "old-photo_2023-09-16_11-25-16.webp"
        out.append(dict(id=f"piston-{i}", name=f"{kind} SAAB {name}, {vol} л", short=f"{name}, {vol} л", cat="piston", img=img,
                        p=num(kw), flow=num(lpm), bar=num(bar),
                        specs=[("Мощность", f"{fmt(num(kw))} кВт"), ("Производительность", f"{lpm} л/мин"), ("Ресивер", f"{vol} л")]))
    for i, line in enumerate(DRYER.splitlines()):
        name, kw, m3 = line.split("|")
        out.append(dict(id=f"dryer-{i}", name=f"Рефрижераторный осушитель SAAB {name}", short=name, cat="dryer", img="old-image013.webp",
                        p=num(kw), flow=num(m3) * 1000, bar=0,
                        specs=[("Мощность", f"{fmt(num(kw))} кВт"), ("Производительность", f"{fmt(num(m3))} м³/мин"), ("Тип", "рефрижераторный")]))
    for v in RECEIVERS:
        out.append(dict(id=f"receiver-{v}", name=f"Ресивер воздушный {v} л", short=f"{v} л", cat="receiver", img="old-image012.webp",
                        p=0, flow=0, bar=0, specs=[("Объём", f"{v} л"), ("Давление", "по запросу"), ("Исполнение", "вертикальный")]))
    for pid, name, cat, q, h, kw, img in PUMPS:
        out.append(dict(id=pid, name=name, short=name.replace("SHIMGE ", ""), cat=cat, img=img, p=kw, flow=q, bar=0,
                        specs=[("Подача", f"{fmt(q)} м³/ч"), ("Напор", f"{fmt(h)} м"), ("Мощность", f"{fmt(kw)} кВт")]))
    return out


PRODUCTS = products()
assert len({p["id"] for p in PRODUCTS}) == len(PRODUCTS)
assert all(p["cat"] in CATS for p in PRODUCTS)
