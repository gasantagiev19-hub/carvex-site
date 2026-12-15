var BRANDS = [
['Li Auto', ['L6','L7','L8','L9','MEGA','i6','i8']],
['Zeekr', ['001','007','007 GT','009','X','7X','Mix','9X']],
['BYD', ['Song Plus','Song Pro','Song L','Seal','Seal 06','Seal U','Han','Tang','Qin Plus','Qin L','Yuan Plus (Atto 3)','Dolphin','Seagull','Sealion 07','Leopard 5']],
['Geely', ['Monjaro','Coolray','Tugella','Atlas','Atlas Pro','Emgrand','Okavango','Preface','Cityray','Galaxy L6','Galaxy L7','Geometry C']],
['Haval', ['Jolion','H6','H6 GT','Dargo','F7','F7x','M6','H5','H9']],
['Chery', ['Tiggo 2 Pro','Tiggo 4 Pro','Tiggo 7 Pro','Tiggo 7 Pro Max','Tiggo 8 Pro','Tiggo 8 Pro Max','Tiggo 9','Arrizo 8']],
['Exeed', ['LX','TXL','VX','RX','Exlantix ES','Exlantix ET']],
['Changan', ['CS35 Plus','CS55 Plus','CS75 Plus','CS85','CS95','UNI-K','UNI-V','UNI-T','Hunter','Eado Plus','Deepal S7','Deepal SL03']],
['Tank', ['300','400','500','700']],
['Jetour', ['Dashing','X70','X70 Plus','X90 Plus','T2','Traveller']],
['Omoda', ['C5','S5','E5']],
['Jaecoo', ['J7','J8']],
['Hongqi', ['H5','H6','H9','HS3','HS5','HQ9','E-HS9','EH7']],
['Voyah', ['Free','Dream','Passion','Courage']],
['Aito', ['M5','M7','M8','M9']],
['Xiaomi', ['SU7','YU7']],
['Xpeng', ['G6','G9','P7','X9','Mona M03']],
['Nio', ['ES6','ES8','ET5','EC6']],
['Denza', ['D9','N7','N9','Z9 GT']],
['Avatr', ['07','11','12']],
['Leapmotor', ['C10','C11','C16','B10']],
['Lynk & Co', ['01','05','06','08','09','900']],
['GAC', ['GS3','GS8','Emkoo','Empow','M8']],
['JAC', ['JS4','JS6','J7','T8 Pro']],
['Kaiyi', ['E5','X3 Pro','X7']],
['Great Wall', ['Poer','Wingle 7']],
['Livan', ['X3 Pro','X6 Pro']],
['Другая марка', []]
];
var CATS = [
{ id: 'body', name: 'Кузов', items: ['Передний бампер','Задний бампер','Решётка радиатора','Капот','Крыло переднее левое','Крыло переднее правое','Дверь передняя левая','Дверь передняя правая','Дверь задняя левая','Дверь задняя правая','Крышка багажника','Зеркало левое','Зеркало правое','Усилитель бампера','Передняя панель (телевизор)','Радиатор охлаждения','Подкрылок','Порог','Молдинги и накладки','Лобовое стекло'] },
{ id: 'optics', name: 'Оптика', items: ['Фара левая','Фара правая','Фонарь задний левый','Фонарь задний правый','Фонарь на крышке багажника','Светодиодная полоса','ПТФ левая','ПТФ правая','Повторитель поворота','Модуль / блок фары'] },
{ id: 'chassis', name: 'Ходовая', items: ['Рычаг передний нижний','Рычаг передний верхний','Рычаг задний','Амортизатор передний','Амортизатор задний','Пневмостойка','Пружина','Ступица с подшипником','Шаровая опора','Стойка стабилизатора','Сайлентблоки','Рулевая тяга','Рулевой наконечник','Привод (ШРУС)','Тормозные диски','Тормозные колодки'] }
];

var WA = '77067363780';
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var S = { tab: 'body', sel: {}, more: {} };
  var brand = $('pfBrand'), model = $('pfModel'), year = $('pfYear');
  if (!brand) return;
  BRANDS.forEach(function (b) { brand.add(new Option(b[0], b[0])); });
  for (var y = 2026; y >= 2012; y--) year.add(new Option(String(y), String(y)));

  function models() { var e = BRANDS.find(function (b) { return b[0] === brand.value; }); return e ? e[1].concat(e[1].length ? ['Другая модель'] : []) : []; }
  function fillModels() {
    var ms = models();
    model.innerHTML = '';
    model.add(new Option(brand.value ? (ms.length ? 'Выбрать' : 'Укажите ниже') : '—', ''));
    ms.forEach(function (m) { model.add(new Option(m, m)); });
    model.disabled = !ms.length;
  }
  function keys() { return Object.keys(S.sel).filter(function (k) { return S.sel[k]; }); }
  function needCustom() { return brand.value === 'Другая марка' || model.value === 'Другая модель'; }
  function car() {
    var c = $('pfCustom').value.trim();
    return needCustom() && c ? c : [brand.value, model.value === 'Другая модель' ? '' : model.value].filter(Boolean).join(' ');
  }
  function carLine() { return (car() || 'Не выбран') + (year.value ? ', ' + year.value : ''); }
  function message() {
    var ks = keys(), other = $('pfOther').value.trim(), vin = $('pfVin').value.trim().toUpperCase();
    var lines = ['*Заявка на запчасти — Carvex*', '', '*Авто:* ' + carLine()];
    if (vin) lines.push('*VIN:* ' + vin);
    lines.push('');
    CATS.forEach(function (c) {
      var its = ks.filter(function (k) { return k.indexOf(c.name + ':') === 0; }).map(function (k) { return '— ' + k.split(': ')[1]; });
      if (its.length) lines.push('*' + c.name + ':*\n' + its.join('\n'));
    });
    if (other) lines.push('*Другое:* ' + other);
    var cm = $('pfComment').value.trim(); if (cm) lines.push('', '*Комментарий:* ' + cm);
    var who = [$('pfName').value.trim(), $('pfPhone').value.trim()].filter(Boolean).join(', ');
    if (who) lines.push('', '*Клиент:* ' + who);
    return lines.join('\n');
  }
  function error() {
    if (!car()) return 'Выберите марку и модель автомобиля.';
    if (!keys().length && !$('pfOther').value.trim()) return 'Отметьте хотя бы одну деталь или напишите, что нужно.';
    return '';
  }
  function chip(label, on, onclick) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'pf-chip' + (on ? ' on' : ''); b.setAttribute('aria-pressed', on ? 'true' : 'false');
    b.innerHTML = '<span class="pf-box" aria-hidden="true"></span>';
    b.appendChild(document.createTextNode(label));
    b.onclick = onclick; return b;
  }
  function render() {
    var ks = keys(), other = $('pfOther').value.trim();
    $('pfCustomWrap').hidden = !needCustom();
    var tabs = $('pfTabs'); tabs.innerHTML = '';
    CATS.forEach(function (c) {
      var n = ks.filter(function (k) { return k.indexOf(c.name + ':') === 0; }).length;
      var t = document.createElement('button'); t.type = 'button'; t.setAttribute('role', 'tab');
      t.className = 'pf-tab' + (c.id === S.tab ? ' on' : ''); t.setAttribute('aria-selected', c.id === S.tab ? 'true' : 'false');
      t.textContent = c.name + (n ? ' · ' + n : '');
      t.onclick = function () { S.tab = c.id; render(); };
      tabs.appendChild(t);
    });
    var cat = CATS.find(function (c) { return c.id === S.tab; });
    var chips = $('pfChips'); chips.innerHTML = '';
    var mobile = window.matchMedia('(max-width: 640px)').matches, LIMIT = 8, hiddenN = 0;
    cat.items.forEach(function (it, idx) {
      var k = cat.name + ': ' + it;
      if (mobile && !S.more[cat.id] && idx >= LIMIT && !S.sel[k]) { hiddenN++; return; }
      chips.appendChild(chip(it, !!S.sel[k], function () { S.sel[k] = !S.sel[k]; $('pfError').hidden = true; render(); }));
    });
    if (mobile && cat.items.length > LIMIT) {
      var more = document.createElement('button'); more.type = 'button'; more.className = 'pf-more';
      more.textContent = S.more[cat.id] ? 'Свернуть' : 'Показать ещё ' + hiddenN;
      more.onclick = function () { S.more[cat.id] = !S.more[cat.id]; render(); };
      if (S.more[cat.id] || hiddenN) chips.appendChild(more);
    }
    var list = $('pfSelList'); list.innerHTML = '';
    ks.forEach(function (k) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'pf-sel';
      var label = k.split(': ')[1]; b.textContent = label + ' ×'; b.setAttribute('aria-label', 'Убрать ' + label);
      b.onclick = function () { S.sel[k] = false; render(); };
      list.appendChild(b);
    });
    $('pfNoSel').hidden = !!(ks.length || other);
    Array.prototype.forEach.call(document.querySelectorAll('.pfCount'), function (el) { el.textContent = ks.length + (other ? 1 : 0); });
    $('pfCar').textContent = carLine();
    var href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(message());
    $('pfSend').href = href; $('pfAgain').href = href;
  }
  brand.onchange = function () { fillModels(); $('pfError').hidden = true; render(); };
  ['pfModel', 'pfYear'].forEach(function (id) { $(id).onchange = render; });
  ['pfVin', 'pfCustom', 'pfOther', 'pfName', 'pfPhone', 'pfComment'].forEach(function (id) { $(id).oninput = render; });
  $('pfSend').onclick = function (e) {
    var err = error();
    if (err) { e.preventDefault(); $('pfError').textContent = err; $('pfError').hidden = false; return; }
    $('pfMsg').textContent = message().replace(/\*/g, '');
    $('pfSummary').hidden = true; $('pfSent').hidden = false;
  };
  $('pfReset').onclick = function () {
    S = { tab: 'body', sel: {}, more: {} };
    ['pfVin', 'pfCustom', 'pfOther', 'pfName', 'pfPhone', 'pfComment'].forEach(function (id) { $(id).value = ''; });
    brand.value = ''; year.value = ''; fillModels();
    $('pfSummary').hidden = false; $('pfSent').hidden = true; render();
  };
  var bar = $('pfBar'), req = document.getElementById('request'), sendBtn = $('pfSend');
  if (bar && req && 'IntersectionObserver' in window) {
    var inReq = false, sendVisible = false;
    var upd = function () { bar.hidden = !(inReq && !sendVisible) || !$('pfSent').hidden; };
    new IntersectionObserver(function (e) { inReq = e[0].isIntersecting; upd(); }, { rootMargin: '-30% 0px -30% 0px' }).observe(req);
    new IntersectionObserver(function (e) { sendVisible = e[0].isIntersecting; upd(); }).observe(sendBtn);
    $('pfBarSend').onclick = function () {
      var err = error();
      if (err) { $('pfError').textContent = err; $('pfError').hidden = false; $('pfSummary').scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }
      sendBtn.click(); bar.hidden = true;
    };
  }
  window.addEventListener('resize', function () { render(); });
  var pre = document.body.getAttribute('data-brand');
  if (pre) { brand.value = pre; }
  fillModels(); render();

})();

// Yofer kit form
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var yf = ['yName', 'yPhone', 'yModel', 'yYear', 'yWish'];
  function yHref() {
    var v = function (id) { return $(id).value.trim(); };
    var lines = ['*Заявка на обвес Yofer*', '', '*Авто:* ' + v('yModel') + (v('yYear') ? ', ' + v('yYear') : '')];
    if (v('yWish')) lines.push('*Хочу:* ' + v('yWish'));
    var who = [v('yName'), v('yPhone')].filter(Boolean).join(', ');
    if (who) lines.push('', '*Клиент:* ' + who);
    $('yWa').href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n'));
  }
  yf.forEach(function (id) { var el = $(id); if (el) { el.oninput = yHref; el.onchange = yHref; } });
  if ($('yWa')) yHref();
})();

// Hero slider
(function () {
  var root = document.getElementById('heroSlider'); if (!root) return;
  var slides = root.querySelectorAll('.hs-slide'), dots = root.querySelectorAll('.hs-dot'), i = 0, timer = null;
  function show(n) {
    i = (n + slides.length) % slides.length;
    for (var k = 0; k < slides.length; k++) { slides[k].classList.toggle('on', k === i); dots[k].classList.toggle('on', k === i); dots[k].setAttribute('aria-selected', k === i ? 'true' : 'false'); }
  }
  function start() { stop(); if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) timer = setInterval(function () { show(i + 1); }, 4000); }
  function stop() { if (timer) clearInterval(timer); timer = null; }
  Array.prototype.forEach.call(dots, function (d, k) { d.onclick = function () { show(k); start(); }; });
  root.addEventListener('mouseenter', stop); root.addEventListener('mouseleave', start);
  var x0 = null;
  root.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; stop(); }, { passive: true });
  root.addEventListener('touchend', function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) show(i + (dx < 0 ? 1 : -1)); x0 = null; start(); });
  document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
  start();
})();

// Kit card photo sliders
(function () {
  Array.prototype.forEach.call(document.querySelectorAll('.ks'), function (ks) {
    var track = ks.querySelector('.ks-track'), dots = ks.querySelectorAll('.ks-dot'), count = ks.querySelector('.ks-count');
    var prev = ks.querySelector('.ks-prev'), next = ks.querySelector('.ks-next'), n = dots.length, cur = 0;
    function idx() { return Math.round(track.scrollLeft / Math.max(1, track.clientWidth)); }
    function update() {
      cur = Math.min(n - 1, Math.max(0, idx()));
      for (var k = 0; k < n; k++) dots[k].classList.toggle('on', k === cur);
      if (count) count.textContent = (cur + 1) + ' / ' + n;
      prev.disabled = cur === 0; next.disabled = cur === n - 1;
      var nx = track.children[cur + 1]; if (nx && nx.loading === 'lazy') nx.loading = 'eager';
    }
    function go(i) { track.scrollTo({ left: i * track.clientWidth, behavior: 'smooth' }); }
    prev.onclick = function () { go(cur - 1); };
    next.onclick = function () { go(cur + 1); };
    var t; track.addEventListener('scroll', function () { clearTimeout(t); t = setTimeout(update, 60); }, { passive: true });
    window.addEventListener('resize', function () { track.scrollLeft = cur * track.clientWidth; });
    update();
  });
})();

// Lightbox for kit photos and gallery
(function () {
  var lb = document.getElementById('lb'); if (!lb) return;
  var img = lb.querySelector('.lb-img'), cap = lb.querySelector('.lb-cap'), list = [], i = 0, lastFocus = null;
  function show(n) {
    i = (n + list.length) % list.length;
    var el = list[i]; img.src = el.currentSrc || el.src; img.alt = el.alt;
    cap.textContent = el.alt + (list.length > 1 ? '  ·  ' + (i + 1) + ' / ' + list.length : '');
    lb.querySelector('.lb-prev').hidden = lb.querySelector('.lb-next').hidden = list.length < 2;
  }
  function open(group, n) {
    list = group; lastFocus = document.activeElement; show(n);
    lb.hidden = false; document.documentElement.style.overflow = 'hidden';
    lb.querySelector('.lb-close').focus();
  }
  function close() { lb.hidden = true; img.src = ''; document.documentElement.style.overflow = ''; if (lastFocus) lastFocus.focus(); }
  function bind(container, imgs) {
    imgs.forEach(function (el, n) {
      el.setAttribute('tabindex', '0'); el.setAttribute('role', 'button');
      el.addEventListener('click', function () { open(imgs, n); });
      el.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(imgs, n); } });
    });
  }
  Array.prototype.forEach.call(document.querySelectorAll('.ks-track'), function (t) { bind(t, Array.prototype.slice.call(t.querySelectorAll('img'))); });
  var g = document.querySelector('.gallery'); if (g) bind(g, Array.prototype.slice.call(g.querySelectorAll('img')));
  lb.querySelector('.lb-close').onclick = close;
  lb.querySelector('.lb-prev').onclick = function (e) { e.stopPropagation(); show(i - 1); };
  lb.querySelector('.lb-next').onclick = function (e) { e.stopPropagation(); show(i + 1); };
  lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
  document.addEventListener('keydown', function (e) {
    if (lb.hidden) return;
    if (e.key === 'Escape') close(); else if (e.key === 'ArrowLeft') show(i - 1); else if (e.key === 'ArrowRight') show(i + 1);
  });
  var x0 = null;
  lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40 && list.length > 1) show(i + (dx < 0 ? 1 : -1)); x0 = null; });
})();
