# Сайт Carvex / Yofer — carvex-yofer.kz

Статичный сайт: `index.html`, `css/`, `js/`, `img/`.
Хостинг ps.kz (Plesk) забирает файлы из этого репозитория через «Git» в папку `httpdocs`.

## SEO-страницы
Страницы `/zapchasti-<марка>/` и `/obvesy-yofer/` и `sitemap.xml` генерируются скриптом:

    python3 tools/build.py

Общие блоки (шапка, форма подбора, «Как заказать», контакты, подвал) берутся из `index.html`
по меткам `<!--HEADER-->`, `<!--REQUEST-->` и т.д. — после правок в index.html перезапустите скрипт.
