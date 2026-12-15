# -*- coding: utf-8 -*-
"""Генерирует страницы /zapchasti-<марка>/, /obvesy-yofer/, sitemap.xml.
Общие блоки (шапка, форма подбора, «Как заказать», контакты, подвал) берутся
из index.html по меткам <!--NAME-->...<!--/NAME-->. Запуск: python3 tools/build.py
"""
import json, os, re, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://carvex-yofer.kz'
INDEX = None
H2 = 'margin: 0; font-family: Unbounded, sans-serif; font-size: 34px; line-height: 1.15'
EYE = 'font-size: 14px; letter-spacing: 0.12em; text-transform: uppercase; color: #ea3737; font-weight: 700'
WA = 'https://wa.me/77067363780'


def update_index():
    global INDEX
    p = os.path.join(ROOT, 'index.html')
    t = open(p, encoding='utf-8').read()
    grid = ''.join(f'<a class="brand-tile" href="/zapchasti-{b["slug"]}/"><b>{b["name"]}</b><span>{b["alt"].split(",")[0]}</span></a>' for b in BRANDS)
    foot = ''.join(f'<a href="/zapchasti-{b["slug"]}/">Запчасти {b["name"]}</a>' for b in BRANDS) + '<a href="/obvesy-yofer/">Обвесы Yofer</a>'
    t = re.sub(r'<!--BRANDGRID-->.*?<!--/BRANDGRID-->', '<!--BRANDGRID-->' + grid + '<!--/BRANDGRID-->', t, flags=re.S)
    t = re.sub(r'<!--FOOTLINKS-->.*?<!--/FOOTLINKS-->', '<!--FOOTLINKS-->' + foot + '<!--/FOOTLINKS-->', t, flags=re.S)
    open(p, 'w', encoding='utf-8').write(t)
    INDEX = t


def block(name):
    m = re.search(r'<!--%s-->(.*?)<!--/%s-->' % (name, name), INDEX, re.S)
    return m.group(1)



CATS = {
    'Кузов': ['передний бампер', 'задний бампер', 'решётка радиатора', 'капот', 'крылья', 'двери', 'крышка багажника', 'подкрылки', 'усилитель бампера', 'зеркала'],
    'Оптика': ['фары', 'задние фонари', 'светодиодная полоса (монобровь)', 'противотуманные фары', 'стёкла фар', 'повторители'],
    'Ходовая': ['рычаги', 'амортизаторы', 'пневмостойки', 'пружины', 'ступицы', 'шаровые опоры', 'стойки стабилизатора', 'сайлентблоки', 'рулевые тяги'],
}
POP = ['Передний бампер', 'Фара', 'Капот', 'Задний фонарь', 'Крыло переднее', 'Задний бампер', 'Решётка радиатора', 'Амортизатор', 'Рычаг передний']

BRANDS = [
    dict(slug='li-auto', name='Li Auto', alt='LiXiang, Лисян, Ли Авто', data='Li Auto',
         models=[('L6', 'кроссовер'), ('L7', 'пятиместный кроссовер'), ('L8', 'шестиместный кроссовер'), ('L9', 'флагманский кроссовер'), ('MEGA', 'минивэн'), ('i6', 'электрокроссовер'), ('i8', 'электрокроссовер')],
         intro='Li Auto (LiXiang, «Лисян») — одни из самых популярных гибридных кроссоверов в Казахстане. Привозим новые кузовные детали, оптику и ходовую для Li L6, L7, L8 и L9: бамперы, крылья, капоты, фары, задние фонари и светодиодную «монобровь», пневмостойки и рычаги.',
         extra=('Есть ли обвесы на Li Auto?', 'Да, на Li Auto L9 ставим обвесы Yofer в сборе. Смотрите <a href="/obvesy-yofer/">обвесы Yofer</a>.')),
    dict(slug='zeekr', name='Zeekr', alt='Зикр, Зекр', data='Zeekr',
         models=[('001', 'лифтбек, 2021–2023 и с 2024 года'), ('007', 'седан'), ('007 GT', 'универсал'), ('009', 'минивэн'), ('X', 'компактный кроссовер'), ('7X', 'кроссовер'), ('Mix', 'минивэн'), ('9X', 'кроссовер')],
         intro='Новые запчасти для Zeekr 001, 007, 009, X и 7X под заказ: бамперы, крышки багажника, капоты, фары и задние фонари, рычаги и амортизаторы. Для Zeekr 001 учитываем поколение — 2021–2023 и с 2024 года, поэтому лучше подбирать по VIN.',
         extra=('Есть ли обвесы на Zeekr?', 'Да, на Zeekr 001 и Zeekr X ставим обвесы Yofer в сборе. Смотрите <a href="/obvesy-yofer/">обвесы Yofer</a>.')),
    dict(slug='byd', name='BYD', alt='Бид, Би-Уай-Ди', data='BYD',
         models=[('Song Plus', 'кроссовер'), ('Song L', 'кроссовер'), ('Han', 'седан'), ('Tang', 'кроссовер'), ('Seal', 'седан'), ('Qin Plus', 'седан'), ('Qin L', 'седан'), ('Yuan Plus (Atto 3)', 'кроссовер'), ('Dolphin', 'хэтчбек'), ('Seagull', 'хэтчбек'), ('Sealion 07', 'кроссовер'), ('Leopard 5', 'внедорожник')],
         intro='Запчасти BYD под заказ: кузов, оптика и ходовая для Song Plus, Han, Tang, Seal, Qin Plus, Yuan Plus и Dolphin — гибридов и электромобилей. Подбираем по VIN, чтобы деталь подошла под рестайлинг и комплектацию.',
         extra=('Подходят ли детали от китайской версии BYD?', 'Для многих моделей китайские и экспортные версии отличаются бамперами и оптикой. Поэтому подбираем по VIN — пришлите его в заявке.')),
    dict(slug='geely', name='Geely', alt='Джили', data='Geely',
         models=[('Monjaro', 'кроссовер'), ('Coolray', 'кроссовер'), ('Tugella', 'кроссовер-купе'), ('Atlas', 'кроссовер'), ('Atlas Pro', 'кроссовер'), ('Emgrand', 'седан'), ('Okavango', 'кроссовер'), ('Preface', 'седан'), ('Cityray', 'кроссовер'), ('Galaxy L7', 'гибрид')],
         intro='Новые запчасти Geely в Алматы под заказ: бамперы, капоты, крылья, фары и фонари, рычаги и амортизаторы для Monjaro, Coolray, Tugella, Atlas, Emgrand, Okavango и Preface.',
         extra=None),
    dict(slug='haval', name='Haval', alt='Хавал, Хавейл', data='Haval',
         models=[('Jolion', 'кроссовер'), ('H6', 'кроссовер'), ('H6 GT', 'кроссовер-купе'), ('Dargo', 'кроссовер'), ('F7', 'кроссовер'), ('F7x', 'кроссовер-купе'), ('M6', 'кроссовер'), ('H5', 'внедорожник'), ('H9', 'внедорожник')],
         intro='Запчасти Haval под заказ: кузовные детали, оптика и ходовая для Jolion, H6, Dargo, F7, M6, H5 и H9. Подберём по VIN с учётом года и рестайлинга.',
         extra=None),
    dict(slug='chery', name='Chery', alt='Чери', data='Chery',
         models=[('Tiggo 2 Pro', 'кроссовер'), ('Tiggo 4 Pro', 'кроссовер'), ('Tiggo 7 Pro', 'кроссовер'), ('Tiggo 7 Pro Max', 'кроссовер'), ('Tiggo 8 Pro', 'кроссовер'), ('Tiggo 8 Pro Max', 'кроссовер'), ('Tiggo 9', 'кроссовер'), ('Arrizo 8', 'седан')],
         intro='Новые запчасти Chery для всей линейки Tiggo и Arrizo: бамперы, решётки, капоты, крылья, фары, фонари и детали подвески — под заказ с подбором по VIN.',
         extra=None),
    dict(slug='changan', name='Changan', alt='Чанган', data='Changan',
         models=[('CS35 Plus', 'кроссовер'), ('CS55 Plus', 'кроссовер'), ('CS75 Plus', 'кроссовер'), ('CS85', 'кроссовер-купе'), ('CS95', 'кроссовер'), ('UNI-K', 'кроссовер'), ('UNI-V', 'лифтбек'), ('UNI-T', 'кроссовер'), ('Hunter', 'пикап'), ('Eado Plus', 'седан')],
         intro='Запчасти Changan под заказ: кузов, оптика и ходовая для CS35 Plus, CS55 Plus, CS75 Plus, UNI-K, UNI-V, UNI-T, Hunter и Eado.',
         extra=None),
    dict(slug='exeed', name='Exeed', alt='Эксид', data='Exeed',
         models=[('LX', 'кроссовер'), ('TXL', 'кроссовер'), ('VX', 'кроссовер'), ('RX', 'кроссовер'), ('Exlantix ES', 'седан'), ('Exlantix ET', 'кроссовер')],
         intro='Новые запчасти Exeed LX, TXL, VX и RX: бамперы, капоты, крылья, фары и фонари, детали подвески. Подбор по VIN, доставка по Казахстану.',
         extra=None),
    dict(slug='tank', name='Tank', alt='Танк', data='Tank',
         models=[('300', 'рамный внедорожник'), ('400', 'внедорожник'), ('500', 'внедорожник'), ('700', 'внедорожник')],
         intro='Запчасти Tank 300, 400, 500 и 700: бамперы, решётки, фары, фонари, рычаги, амортизаторы и другие детали ходовой для рамных внедорожников — под заказ.',
         extra=None),
    dict(slug='jetour', name='Jetour', alt='Джетур', data='Jetour',
         models=[('Dashing', 'кроссовер'), ('X70', 'кроссовер'), ('X70 Plus', 'кроссовер'), ('X90 Plus', 'кроссовер'), ('T2', 'внедорожник'), ('Traveller', 'внедорожник')],
         intro='Новые запчасти Jetour под заказ: кузов, оптика и ходовая для Dashing, X70, X90 Plus, T2 и Traveller.',
         extra=None),
    dict(slug='hongqi', name='Hongqi', alt='Хунцы, Хончи', data='Hongqi',
         models=[('H5', 'седан'), ('H6', 'седан'), ('H9', 'седан'), ('HS3', 'кроссовер'), ('HS5', 'кроссовер'), ('HQ9', 'минивэн'), ('E-HS9', 'электрокроссовер'), ('EH7', 'электроседан')],
         intro='Запчасти Hongqi под заказ: бамперы, капоты, фары, фонари и детали подвески для H5, H9, HS5, E-HS9 и других моделей. Подбираем по VIN.',
         extra=None),
    dict(slug='omoda-jaecoo', name='Omoda / Jaecoo', alt='Омода, Джейку', data='Omoda',
         models=[('Omoda C5', 'кроссовер'), ('Omoda S5', 'седан'), ('Omoda E5', 'электрокроссовер'), ('Jaecoo J7', 'кроссовер'), ('Jaecoo J8', 'кроссовер')],
         intro='Новые запчасти Omoda C5, S5, E5 и Jaecoo J7, J8: кузовные детали, оптика и ходовая под заказ с подбором по VIN.',
         extra=None),
    dict(slug='voyah', name='Voyah', alt='Воя, Вояж', data='Voyah',
         models=[('Free', 'кроссовер'), ('Dream', 'минивэн'), ('Passion', 'седан'), ('Courage', 'кроссовер')],
         intro='Новые запчасти Voyah Free, Dream, Passion и Courage под заказ: бамперы, капоты, крылья, фары и фонари, детали подвески. Подбор по VIN, доставка по Казахстану.',
         extra=None),
    dict(slug='aito', name='Aito', alt='Аито, Seres', data='Aito',
         models=[('M5', 'кроссовер'), ('M7', 'кроссовер'), ('M8', 'кроссовер'), ('M9', 'кроссовер')],
         intro='Запчасти Aito M5, M7, M8 и M9 под заказ: кузовные детали, оптика и ходовая. Подбираем по VIN с учётом года и комплектации.',
         extra=None),
    dict(slug='xiaomi', name='Xiaomi', alt='Сяоми', data='Xiaomi',
         models=[('SU7', 'седан'), ('YU7', 'кроссовер')],
         intro='Новые запчасти Xiaomi SU7 и YU7: бамперы, капот, крылья, фары, фонари, рычаги и амортизаторы — под заказ с подбором по VIN.',
         extra=None),
    dict(slug='xpeng', name='Xpeng', alt='Сяопэн', data='Xpeng',
         models=[('G6', 'кроссовер'), ('G9', 'кроссовер'), ('P7', 'седан'), ('X9', 'минивэн'), ('Mona M03', 'седан')],
         intro='Запчасти Xpeng G6, G9, P7, X9 и Mona M03 под заказ: кузов, оптика и ходовая для электромобилей Xpeng.',
         extra=None),
    dict(slug='nio', name='Nio', alt='Нио', data='Nio',
         models=[('ES6', 'кроссовер'), ('ES8', 'кроссовер'), ('ET5', 'седан'), ('EC6', 'кроссовер-купе')],
         intro='Новые запчасти Nio ES6, ES8, ET5 и EC6: бамперы, капоты, фары, фонари и детали подвески под заказ.',
         extra=None),
    dict(slug='denza', name='Denza', alt='Денза', data='Denza',
         models=[('D9', 'минивэн'), ('N7', 'кроссовер'), ('N9', 'кроссовер'), ('Z9 GT', 'универсал')],
         intro='Запчасти Denza D9, N7, N9 и Z9 GT под заказ: кузовные детали, оптика и ходовая. Подбор по VIN.',
         extra=None),
    dict(slug='avatr', name='Avatr', alt='Аватр', data='Avatr',
         models=[('07', 'кроссовер'), ('11', 'кроссовер'), ('12', 'лифтбек')],
         intro='Новые запчасти Avatr 07, 11 и 12: бамперы, крылья, фары, фонари, рычаги и амортизаторы — под заказ.',
         extra=None),
    dict(slug='leapmotor', name='Leapmotor', alt='Липмотор', data='Leapmotor',
         models=[('C10', 'кроссовер'), ('C11', 'кроссовер'), ('C16', 'кроссовер'), ('B10', 'кроссовер')],
         intro='Запчасти Leapmotor C10, C11, C16 и B10 под заказ: кузов, оптика и ходовая с подбором по VIN.',
         extra=None),
    dict(slug='lynk-co', name='Lynk & Co', alt='Линк энд Ко', data='Lynk & Co',
         models=[('01', 'кроссовер'), ('05', 'кроссовер-купе'), ('06', 'кроссовер'), ('08', 'кроссовер'), ('09', 'кроссовер'), ('900', 'кроссовер')],
         intro='Новые запчасти Lynk & Co 01, 05, 06, 08 и 09: бамперы, капоты, фары, фонари и детали подвески под заказ.',
         extra=None),
    dict(slug='gac', name='GAC', alt='ГАК, Trumpchi', data='GAC',
         models=[('GS3', 'кроссовер'), ('GS8', 'кроссовер'), ('Emkoo', 'кроссовер'), ('Empow', 'седан'), ('M8', 'минивэн')],
         intro='Запчасти GAC GS3, GS8, Emkoo, Empow и M8 под заказ: кузовные детали, оптика и ходовая.',
         extra=None),
    dict(slug='jac', name='JAC', alt='Джак', data='JAC',
         models=[('JS4', 'кроссовер'), ('JS6', 'кроссовер'), ('J7', 'лифтбек'), ('T8 Pro', 'пикап')],
         intro='Новые запчасти JAC JS4, JS6, J7 и T8 Pro: бамперы, фары, фонари, рычаги и амортизаторы под заказ.',
         extra=None),
    dict(slug='kaiyi', name='Kaiyi', alt='Кайи', data='Kaiyi',
         models=[('E5', 'седан'), ('X3 Pro', 'кроссовер'), ('X7', 'кроссовер')],
         intro='Запчасти Kaiyi E5, X3 Pro и X7 под заказ: кузов, оптика и ходовая с подбором по VIN.',
         extra=None),
    dict(slug='great-wall', name='Great Wall', alt='Грейт Волл', data='Great Wall',
         models=[('Poer', 'пикап'), ('Wingle 7', 'пикап')],
         intro='Новые запчасти Great Wall Poer и Wingle 7: бамперы, решётки, фары, фонари и детали подвески пикапов — под заказ.',
         extra=None),
    dict(slug='livan', name='Livan', alt='Ливан', data='Livan',
         models=[('X3 Pro', 'кроссовер'), ('X6 Pro', 'кроссовер')],
         intro='Запчасти Livan X3 Pro и X6 Pro под заказ: кузовные детали, оптика и ходовая.',
         extra=None),
]
BRANDS.sort(key=lambda b: b['name'].lower())

update_index()
HEADER = block('HEADER')
REQUEST = block('REQUEST')
ORDER = block('ORDER')
CONTACTS = block('CONTACTS')
KITS = block('KITS')
FOOTER = INDEX[INDEX.index('<!--FOOTER-->') + len('<!--FOOTER-->'):INDEX.index('</body>')]
HEAD_COMMON = INDEX[INDEX.index('<meta name="theme-color"'):INDEX.index('</head>')]


def head(title, desc, path, image, ld):
    return f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="geo.region" content="KZ-75">
<meta name="geo.placename" content="Алматы">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_KZ">
<meta property="og:site_name" content="Carvex / Yofer">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/img/{image}.jpg">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{HEAD_COMMON}</head>'''


def faq(items, title):
    q = ''.join(f'<details class="faq-item"><summary>{a}</summary><p>{b}</p></details>' for a, b in items)
    return f'''<section id="faq" style="max-width: 1240px; margin: 0 auto; padding: 96px 32px">
<div style="display: flex; flex-wrap: wrap; gap: 40px">
<div style="flex: 1 1 300px; min-width: 0; display: flex; flex-direction: column; gap: 14px"><div style="{EYE}">FAQ</div><h2 style="{H2}">{title}</h2><p style="margin: 0; color: #A3A7AE">Не нашли ответ? Напишите в <a href="{WA}" target="_blank" rel="noopener">WhatsApp</a>.</p></div>
<div style="flex: 2 1 560px; min-width: 0; display: flex; flex-direction: column">{q}</div>
</div>
</section>'''


def strip_tags(t):
    return re.sub(r'<[^>]+>', '', t)


def ld_page(path, name, items, crumbs):
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": SITE + path, "url": SITE + path, "name": name, "inLanguage": "ru-KZ",
         "isPartOf": {"@id": SITE + "/#site"}, "about": {"@id": SITE + "/#store"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(b)}} for a, b in items]},
    ]}


def crumbs_html(c):
    parts = []
    for i, (n, u) in enumerate(c):
        parts.append(f'<span aria-current="page">{n}</span>' if i == len(c) - 1 else f'<a href="{u}">{n}</a><span aria-hidden="true">/</span>')
    return '<nav class="crumbs" aria-label="Навигация">' + ''.join(parts) + '</nav>'


def hero(crumbs, eyebrow, h1, lead, photo, btn2):
    bg = ''
    if photo:
        bg = (f'<img src="/img/{photo}.webp" alt="" aria-hidden="true" fetchpriority="high" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 55%">'
              '<div style="position: absolute; inset: 0; background: linear-gradient(90deg, rgba(13,14,16,0.96) 0%, rgba(13,14,16,0.86) 55%, rgba(13,14,16,0.6) 100%)"></div>')
    return f'''<section id="top" class="page-hero">{bg}
<div class="page-sec" style="position: relative; max-width: 1240px; margin: 0 auto; padding: 32px 32px 72px; display: flex; flex-direction: column; gap: 22px">
{crumbs_html(crumbs)}
<div style="{EYE}; padding-top: 24px">{eyebrow}</div>
<h1 style="margin: 0; font-family: Unbounded, sans-serif; font-weight: 700; font-size: 46px; line-height: 1.1; letter-spacing: -0.01em; max-width: 900px">{h1}</h1>
<p style="margin: 0; font-size: 19px; color: #A3A7AE; max-width: 720px">{lead}</p>
<div style="display: flex; flex-wrap: wrap; gap: 12px; padding-top: 8px">
<a href="#request" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 26px; border-radius: 12px; background: #ea3737; color: #0D0E10; font-weight: 700; text-decoration: none">Подобрать запчасть</a>
{btn2}
</div>
</div>
</section>'''


WA_BTN = f'<a href="{WA}" target="_blank" rel="noopener" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 26px; border-radius: 12px; border: 1px solid #3A3E45; color: #F2F2F0; font-weight: 700; text-decoration: none">Написать в WhatsApp</a>'


def sec(inner, extra_style=''):
    return f'<section class="page-sec" style="max-width: 1240px; margin: 0 auto; padding: 72px 32px 24px; display: flex; flex-direction: column; gap: 28px{extra_style}">{inner}</section>'


def page(body_attr, head_html, main):
    return (head_html + f'\n<body{body_attr}>\n<div style="background: #0D0E10; color: #F2F2F0; font-family: Manrope, system-ui, sans-serif; font-size: 17px; line-height: 1.55; min-width: 0">\n'
            + HEADER + '\n<main>\n' + main + '\n</main>\n' + FOOTER + '</body>\n</html>\n')


def brand_page(b):
    n = b['name']
    full = lambda m: m if n.startswith('Omoda') else f'{n} {m}'
    path = f'/zapchasti-{b["slug"]}/'
    title = f'Запчасти {n} в Алматы — кузов, оптика, ходовая | Carvex'
    mlist = ', '.join(m for m, _ in b['models'][:6])
    desc = f'Новые запчасти {n} ({b["alt"]}) под заказ: бамперы, капоты, фары, фонари, рычаги, амортизаторы для {mlist}. Подбор по VIN, 10–20 дней, доставка по Казахстану. Алматы.'
    crumbs = [('Главная', '/'), (f'Запчасти {n}', path)]
    items = [
        (f'Какие запчасти {n} можно заказать?', f'Новые кузовные детали, оптику и ходовую для всех моделей {n}: {", ".join(m for m, _ in b["models"])}. Бамперы, капоты, крылья, двери, фары, фонари, рычаги, амортизаторы и другое.'),
        (f'Как подобрать запчасть на {n}?', 'Пришлите VIN-код — по нему подберём точную деталь под ваш год и комплектацию. Можно заполнить форму подбора на этой странице, заявка откроется в WhatsApp.'),
        (f'Сколько ждать запчасти {n}?', 'Обычно 10–20 дней — привозим под заказ. Оплата — 100% предоплата по договору.'),
        ('Доставляете по Казахстану?', 'Да. Мы в Алматы (ул. Ашимова, 1/5) и отправляем заказы по всему Казахстану.'),
    ]
    if b['extra']:
        items.append(b['extra'])
    cards = ''.join(
        f'<div class="model-card"><h3>{full(m)}</h3><p>{t}</p><p>Бамперы, капот, крылья, фары, фонари, подвеска</p></div>'
        for m, t in b['models'])
    cats = ''.join(
        f'<div style="flex: 1 1 300px; min-width: 0; border: 1px solid #2A2D33; border-radius: 16px; padding: 22px; display: flex; flex-direction: column; gap: 14px"><h3 style="margin: 0; font-size: 20px">{c} {n}</h3><ul class="cat-list">' + ''.join(f'<li>{i}</li>' for i in items_) + '</ul></div>'
        for c, items_ in CATS.items())
    ms = [m for m, _ in b['models']]
    pops = ''.join(f'<li>{POP[k % len(POP)]} {full(ms[k % len(ms)])}</li>' for k in range(9))
    other = ''.join(f'<a class="brand-tile" href="/zapchasti-{o["slug"]}/"><b>{o["name"]}</b><span>{o["alt"].split(",")[0]}</span></a>' for o in BRANDS if o is not b)
    yofer = ''
    if b['slug'] in ('li-auto', 'zeekr'):
        yofer = f' <a href="/obvesy-yofer/">Также ставим обвесы Yofer на {n} →</a>'
    main = '\n'.join([
        hero(crumbs, f'{b["alt"]} · Алматы', f'Запчасти {n} в Алматы', b['intro'] + yofer, b.get('photo'), WA_BTN),
        sec(f'<h2 style="{H2}">Модели {n}, на которые привозим запчасти</h2><div class="model-grid">{cards}</div><p style="margin: 0; color: #A3A7AE">Нет вашей модели в списке? Всё равно пишите — подберём по VIN.</p>'),
        sec(f'<h2 style="{H2}">Что привозим для {n}</h2><div style="display: flex; flex-wrap: wrap; gap: 16px">{cats}</div>'
            f'<div style="display: flex; flex-direction: column; gap: 12px"><h3 style="margin: 0; font-size: 18px; color: #C9CCD1">Частые запросы</h3><ul class="cat-list">{pops}</ul></div>'),
        REQUEST,
        ORDER,
        faq(items, f'Вопросы о запчастях {n}'),
        sec(f'<h2 style="{H2}">Запчасти для других китайских марок</h2><div class="brand-grid">{other}</div>', '; padding-bottom: 72px'),
        CONTACTS,
    ])
    img = b.get('photo') or 'camry70-34'
    html = page(f' data-brand="{b["data"]}"', head(title, desc, path, img, ld_page(path, title, items, crumbs)), main)
    return path, html


def yofer_page():
    path = '/obvesy-yofer/'
    title = 'Обвесы Yofer в Алматы — Toyota Camry 70/80, Li Auto, Zeekr | Carvex'
    desc = 'Обвесы Yofer в сборе для Toyota Camry 70, 75, 80, Li Auto L6, L7, L8, L9, Zeekr 001 и Zeekr X. Полный комплект с крепежом, точная посадка. Алматы, ул. Ашимова, 1/5, доставка по Казахстану.'
    crumbs = [('Главная', '/'), ('Обвесы Yofer', path)]
    items = [
        ('Можно купить отдельный элемент обвеса?', 'Нет, обвесы Yofer продаём только полным комплектом под конкретную модель — так гарантируется точная посадка.'),
        ('На какие машины есть обвесы Yofer?', 'Toyota Camry 70, 75, TRD и 80, Li Auto L6, L7, L8 и L9, Zeekr X и Zeekr 001 (2021–2023 и 2024–2025).'),
        ('Сколько стоит обвес Yofer?', 'Цена зависит от модели и состава комплекта — уточняйте в WhatsApp, назовём итоговую стоимость.'),
        ('Что входит в комплект?', 'Состав отличается у разных моделей. Пришлите модель и год — пришлём состав комплекта и фото.'),
        ('Сколько ждать и как оплатить?', 'Обычно 10–20 дней, 100% предоплата по договору. Доставка по Алматы и всему Казахстану.'),
        ('Можно ли с покраской и установкой?', 'Напишите пожелания в заявке — цвет, покраску, установку — и мы обсудим варианты.'),
    ]
    models = [('Toyota Camry 70', 'XV70, 2017–2024'), ('Toyota Camry 75', 'рестайлинг XV70'), ('Toyota Camry TRD', 'в стиле TRD'), ('Toyota Camry 80', 'XV80, с 2024 года'),
              ('Li Auto L6', ''), ('Li Auto L7', ''), ('Li Auto L8', ''), ('Li Auto L9', ''),
              ('Zeekr X', ''), ('Zeekr 001', '2021–2023'), ('Zeekr 001', '2024–2025')]
    cards = ''.join(f'<div class="model-card"><h3>{m}</h3><p>{t or "комплект в сборе"}</p></div>' for m, t in models)
    kits = KITS.replace('padding: 96px 32px 48px; display: flex; flex-direction: column; gap: 40px; border-top: 1px solid #24272C', 'padding: 72px 32px 48px; display: flex; flex-direction: column; gap: 40px')
    kits = kits.replace(' <a href="/obvesy-yofer/">Все обвесы Yofer →</a>', '')
    kits = kits.replace('Обвесы Yofer в сборе</h2>', 'Комплекты с фото</h2>')
    kits = re.sub(r'<p style="margin: 0; color: #A3A7AE">Второе наше направление — обвесы Yofer для Toyota Camry 70 и 80, Li Auto и Zeekr\. ', '<p style="margin: 0; color: #A3A7AE">', kits)
    contacts = CONTACTS.replace('Контакты и заявка на обвес Yofer</h2>', 'Заявка на обвес Yofer</h2>')
    btn = '<a href="#contacts" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 26px; border-radius: 12px; border: 1px solid #3A3E45; color: #F2F2F0; font-weight: 700; text-decoration: none">Узнать цену</a>'
    h = hero(crumbs, 'Yofer · комплекты в сборе · Алматы', 'Обвесы Yofer для Toyota Camry, Li Auto и Zeekr',
             'Полные комплекты обвесов Yofer под конкретную модель — с точной посадкой и всем крепежом. Camry 70 и 80, Li Auto L9, Zeekr 001 и Zeekr X — в наших работах, другие модели привозим под заказ.', 'camry70-side', btn)
    h = h.replace('href="#request" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 26px; border-radius: 12px; background: #ea3737; color: #0D0E10; font-weight: 700; text-decoration: none">Подобрать запчасть', 'href="#kits" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 26px; border-radius: 12px; background: #ea3737; color: #0D0E10; font-weight: 700; text-decoration: none">Смотреть комплекты')
    main = '\n'.join([
        h, kits,
        sec(f'<h2 style="{H2}">На какие машины есть обвесы Yofer</h2><div class="model-grid">{cards}</div>'),
        ORDER.replace('Пишете марку, модель, год или VIN и что нужно', 'Пишете модель и год машины'),
        faq(items, 'Вопросы об обвесах Yofer'),
        sec(f'<h2 style="{H2}">Нужны запчасти?</h2><p style="margin: 0; color: #A3A7AE; max-width: 720px">Кроме обвесов, привозим новые кузовные детали, оптику и ходовую для всех китайских марок. <a href="/#request">Подобрать запчасть по VIN →</a></p>', '; padding-bottom: 72px'),
        contacts,
    ])
    return path, page('', head(title, desc, path, 'camry70-34', ld_page(path, title, items, crumbs)), main)


def main():
    pages = [brand_page(b) for b in BRANDS] + [yofer_page()]
    for path, html in pages:
        d = os.path.join(ROOT, path.strip('/'))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
    today = datetime.date.today().isoformat()
    urls = [('/', '1.0')] + [(p, '0.9' if p.startswith('/zapchasti') else '0.8') for p, _ in pages]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod><priority>{p}</priority></url>\n' for u, p in urls) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)
    ll = open(os.path.join(ROOT, 'llms.txt'), encoding='utf-8').read()
    lst = ''.join(f'- [Запчасти {b["name"]}]({SITE}/zapchasti-{b["slug"]}/)\n' for b in BRANDS)
    ll = re.sub(r'(?s)(## Запчасти \(Carvex\)\n.*?\n\n).*?(\n## Обвесы Yofer)', lambda m: m.group(1) + lst + m.group(2), ll)
    open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write(ll)
    print('pages:', len(pages))


if __name__ == '__main__':
    main()
