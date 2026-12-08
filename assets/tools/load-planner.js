/* Vertex Freight truck load planner. Plans pallets and items on a truck or trailer floor.
   Plan coordinates are millimetres: x runs from the front (headboard) to the rear, y across the deck. */
(function () {
  'use strict';
  var root = document.getElementById('load-planner');
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var SVGNS = 'http://www.w3.org/2000/svg';
  var STORE = 'vf-load-plan-v1';
  var MAX_ITEMS = 150;
  var SNAP = 80; // mm

  var TRUCKS = [
    { id: 'rigid10', name: 'Rigid truck, 10 pallets', decks: [['Truck body', 6400, 2450]] },
    { id: 'rigid12', name: 'Rigid truck, 12 pallets', decks: [['Truck body', 7400, 2450]] },
    { id: 'rigid14', name: 'Rigid truck, 14 pallets', decks: [['Truck body', 8500, 2450]] },
    { id: 'semi45', name: 'Semi-trailer, 45 ft (22 pallets)', decks: [['Trailer', 13700, 2480]] },
    { id: 'semi48', name: 'Semi-trailer, 48 ft (24 pallets)', decks: [['Trailer', 14600, 2480]] },
    { id: 'bdouble', name: 'B-double, 34 pallets (12 + 22)', decks: [['Lead trailer (A)', 7700, 2480], ['Rear trailer (B)', 13400, 2480]] },
    { id: 'custom', name: 'Custom size', decks: [['Deck', 12000, 2400]] }
  ];
  var TYPES = { aus: [1200, 1200, 'Australian pallet'], ausbase: [1165, 1165, 'Australian pallet base'], euro: [1200, 800, 'Euro pallet'] };
  var FILLS = [['#CFE0F5', '#5882B6'], ['#D3EDDD', '#3E8C63'], ['#F8E2C2', '#B57A22'], ['#E2D9F3', '#7559B0'],
               ['#F5D5D3', '#B5524B'], ['#D8E2EC', '#5C6F86'], ['#F2ECC0', '#8F8227'], ['#CBEAED', '#2F8790']];

  var el = {
    truck: $('lp-truck'), dims: $('lp-dims'), payload: $('lp-payload'), add: $('lp-add'), type: $('lp-type'),
    l: $('lp-l'), w: $('lp-w'), kg: $('lp-kg'), qty: $('lp-qty'), ref: $('lp-ref'), addErr: $('lp-add-err'),
    items: $('lp-items'), itemsEmpty: $('lp-items-empty'), clearItems: $('lp-clear-items'), auto: $('lp-auto'),
    unload: $('lp-unload'), order: $('lp-order'), stats: $('lp-stats'), stage: $('lp-stage'), svg: $('lp-svg'),
    selected: $('lp-selected'), tray: $('lp-tray'), trayList: $('lp-tray-list'), share: $('lp-share'),
    print: $('lp-print'), quote: $('lp-quote'), msg: $('lp-msg'), printList: $('lp-print-list')
  };
  var quoteBase = el.quote.getAttribute('href');

  // ---------------------------------------------------------------- state
  var S = { truck: 'rigid14', decks: [], payload: null, items: [], order: false };
  var sel = -1;          // selected item index
  var view = null;       // layout of the last render
  var colorKeys = [];

  function truckById(id) { for (var i = 0; i < TRUCKS.length; i++) if (TRUCKS[i].id === id) return TRUCKS[i]; return TRUCKS[0]; }
  function setTruck(id) {
    S.truck = truckById(id).id;
    S.decks = truckById(id).decks.map(function (d) { return { name: d[0], L: d[1], W: d[2] }; });
  }
  function foot(it) { return it.rot ? { a: it.w, b: it.l } : { a: it.l, b: it.w }; } // a: along the length, b: across

  // ---------------------------------------------------------------- packing (MaxRects)
  function packOnce(order, heur) {
    var bins = S.decks.map(function (d) { return { L: d.L, W: d.W, free: [{ x: 0, y: 0, a: d.L, b: d.W }] }; });
    var res = {};
    order.forEach(function (idx) {
      var it = S.items[idx];
      for (var di = 0; di < bins.length; di++) {
        var best = findPos(bins[di], it, heur);
        if (best) { place(bins[di], best); res[idx] = { deck: di, x: best.x, y: best.y, rot: best.rot }; return; }
      }
    });
    return res;
  }
  function findPos(bin, it, heur) {
    var best = null;
    [false, true].forEach(function (rot) {
      var a = rot ? it.w : it.l, b = rot ? it.l : it.w;
      if (rot && it.w === it.l) return;
      bin.free.forEach(function (f) {
        if (a <= f.a + 0.5 && b <= f.b + 0.5) {
          var s1, s2;
          if (heur === 'bl') { s1 = f.x + a; s2 = f.y + b; }
          else { var la = f.a - a, lb = f.b - b; s1 = Math.min(la, lb); s2 = f.x; }
          if (!best || s1 < best.s1 - 0.5 || (Math.abs(s1 - best.s1) <= 0.5 && s2 < best.s2)) best = { x: f.x, y: f.y, a: a, b: b, rot: rot, s1: s1, s2: s2 };
        }
      });
    });
    return best;
  }
  function place(bin, r) {
    var out = [];
    bin.free.forEach(function (f) {
      if (r.x >= f.x + f.a || r.x + r.a <= f.x || r.y >= f.y + f.b || r.y + r.b <= f.y) { out.push(f); return; }
      if (r.x > f.x) out.push({ x: f.x, y: f.y, a: r.x - f.x, b: f.b });
      if (r.x + r.a < f.x + f.a) out.push({ x: r.x + r.a, y: f.y, a: f.x + f.a - r.x - r.a, b: f.b });
      if (r.y > f.y) out.push({ x: f.x, y: f.y, a: f.a, b: r.y - f.y });
      if (r.y + r.b < f.y + f.b) out.push({ x: f.x, y: r.y + r.b, a: f.a, b: f.y + f.b - r.y - r.b });
    });
    bin.free = out.filter(function (f, i) {
      if (f.a < 1 || f.b < 1) return false;
      for (var j = 0; j < out.length; j++) {
        if (j === i) continue;
        var g = out[j];
        if (f.x >= g.x && f.y >= g.y && f.x + f.a <= g.x + g.a && f.y + f.b <= g.y + g.b && (j < i || !(g.x >= f.x && g.y >= f.y && g.x + g.a <= f.x + f.a && g.y + g.b <= f.y + f.b))) return false;
      }
      return true;
    });
  }
  function autoArrange() {
    var idx = S.items.map(function (_, i) { return i; });
    var area = function (i) { return S.items[i].l * S.items[i].w; };
    var longest = function (i) { return Math.max(S.items[i].l, S.items[i].w); };
    var orders = [
      idx.slice().sort(function (p, q) { return area(q) - area(p) || p - q; }),
      idx.slice().sort(function (p, q) { return longest(q) - longest(p) || area(q) - area(p) || p - q; }),
      idx.slice().sort(function (p, q) { return Math.min(S.items[q].l, S.items[q].w) - Math.min(S.items[p].l, S.items[p].w) || p - q; }),
      idx.slice()
    ];
    var best = null, bestScore = null;
    orders.forEach(function (o) {
      ['bl', 'bssf'].forEach(function (h) {
        var r = packOnce(o, h);
        var placed = Object.keys(r);
        var placedArea = 0, used = 0;
        placed.forEach(function (k) {
          var it = S.items[k], p = r[k];
          placedArea += it.l * it.w;
          used += (p.rot ? it.w : it.l) + p.x + p.deck * 100000;
        });
        var score = [placed.length, placedArea, -used];
        if (!bestScore || score[0] > bestScore[0] || (score[0] === bestScore[0] && (score[1] > bestScore[1] || (score[1] === bestScore[1] && score[2] > bestScore[2])))) { best = r; bestScore = score; }
      });
    });
    S.items.forEach(function (it, i) {
      var p = best[i];
      if (p) { it.deck = p.deck; it.x = Math.round(p.x); it.y = Math.round(p.y); it.rot = p.rot; }
      else { it.deck = -1; }
    });
  }
  function placeOne(i) {
    var it = S.items[i];
    var bins = S.decks.map(function (d) { return { L: d.L, W: d.W, free: [{ x: 0, y: 0, a: d.L, b: d.W }] }; });
    S.items.forEach(function (o, j) {
      if (j === i || o.deck < 0) return;
      var f = foot(o);
      place(bins[o.deck], { x: o.x, y: o.y, a: f.a, b: f.b });
    });
    for (var di = 0; di < bins.length; di++) {
      var p = findPos(bins[di], it, 'bl');
      if (p) { it.deck = di; it.x = Math.round(p.x); it.y = Math.round(p.y); it.rot = p.rot; return true; }
    }
    return false;
  }

  // ---------------------------------------------------------------- checks
  function problems() {
    var bad = {};
    S.items.forEach(function (it, i) {
      if (it.deck < 0) return;
      var d = S.decks[it.deck], f = foot(it);
      if (!d || it.x < -0.5 || it.y < -0.5 || it.x + f.a > d.L + 0.5 || it.y + f.b > d.W + 0.5) bad[i] = 'outside';
      S.items.forEach(function (o, j) {
        if (j <= i || o.deck !== it.deck) return;
        var g = foot(o);
        if (it.x + f.a - 1 > o.x && o.x + g.a - 1 > it.x && it.y + f.b - 1 > o.y && o.y + g.b - 1 > it.y) { bad[i] = bad[i] || 'overlap'; bad[j] = bad[j] || 'overlap'; }
      });
    });
    return bad;
  }
  function loadOrder() {
    return S.items.map(function (it, i) { return i; }).filter(function (i) { return S.items[i].deck >= 0; })
      .sort(function (p, q) { var a = S.items[p], b = S.items[q]; return a.deck - b.deck || a.x - b.x || a.y - b.y; });
  }

  // ---------------------------------------------------------------- formatting
  function m(mm) { return (mm / 1000).toLocaleString('en-AU', { minimumFractionDigits: 1, maximumFractionDigits: 2 }); }
  function kgs(v) { return Math.round(v).toLocaleString('en-AU') + ' kg'; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function color(it) {
    var key = Math.min(it.l, it.w) + 'x' + Math.max(it.l, it.w);
    var k = colorKeys.indexOf(key);
    if (k < 0) { colorKeys.push(key); k = colorKeys.length - 1; }
    return FILLS[k % FILLS.length];
  }
  function itemLabel(i) {
    var it = S.items[i];
    return 'Item ' + (i + 1) + (it.ref ? ', ' + it.ref : '') + ', ' + it.l + ' by ' + it.w + ' mm' + (it.kg ? ', ' + kgs(it.kg) : '') +
      (it.deck >= 0 ? ', ' + m(it.x) + ' m from the front of the ' + S.decks[it.deck].name.toLowerCase() : ', not on the truck');
  }

  // ---------------------------------------------------------------- render: truck controls
  function renderTruck() {
    if (!el.truck.options.length) {
      TRUCKS.forEach(function (t) { var o = document.createElement('option'); o.value = t.id; o.textContent = t.name; el.truck.appendChild(o); });
    }
    el.truck.value = S.truck;
    el.dims.innerHTML = S.decks.map(function (d, i) {
      return '<fieldset class="lp-deck"><legend>' + esc(d.name) + ' inside size</legend><div class="tf-pair">' +
        '<div class="tf"><label for="lp-dl' + i + '">Length</label><div class="tf-in"><input id="lp-dl' + i + '" data-deck="' + i + '" data-k="L" type="number" inputmode="numeric" min="1000" max="30000" step="10" value="' + d.L + '"><span class="tf-unit">mm</span></div></div>' +
        '<div class="tf"><label for="lp-dw' + i + '">Width</label><div class="tf-in"><input id="lp-dw' + i + '" data-deck="' + i + '" data-k="W" type="number" inputmode="numeric" min="1000" max="3500" step="10" value="' + d.W + '"><span class="tf-unit">mm</span></div></div>' +
        '</div></fieldset>';
    }).join('');
    el.payload.value = S.payload || '';
  }

  // ---------------------------------------------------------------- render: item list
  function renderItems() {
    el.itemsEmpty.hidden = S.items.length > 0;
    el.clearItems.hidden = !S.items.length;
    var bad = problems();
    el.items.innerHTML = S.items.map(function (it, i) {
      var c = color(it);
      var state = it.deck < 0 ? '<span class="lp-flag off">Not on the truck</span>' : (bad[i] ? '<span class="lp-flag bad">' + (bad[i] === 'overlap' ? 'Overlaps' : 'Outside') + '</span>' : '');
      return '<li class="lp-item-row' + (i === sel ? ' is-sel' : '') + '" data-i="' + i + '">' +
        '<button class="lp-num" type="button" data-act="select" style="background:' + c[0] + ';border-color:' + c[1] + '" aria-label="Select item ' + (i + 1) + ' on the plan">' + (i + 1) + '</button>' +
        '<div class="lp-row-fields">' +
        '<input class="lp-in-ref" data-k="ref" type="text" maxlength="40" value="' + esc(it.ref || '') + '" placeholder="Reference" aria-label="Item ' + (i + 1) + ' reference">' +
        '<span class="lp-row-dims"><input data-k="l" type="number" inputmode="numeric" min="50" step="1" value="' + it.l + '" aria-label="Item ' + (i + 1) + ' length in mm"><span>x</span>' +
        '<input data-k="w" type="number" inputmode="numeric" min="50" step="1" value="' + it.w + '" aria-label="Item ' + (i + 1) + ' width in mm"><span>mm</span></span>' +
        '<span class="lp-row-kg"><input data-k="kg" type="number" inputmode="numeric" min="0" step="1" value="' + (it.kg || '') + '" placeholder="0" aria-label="Item ' + (i + 1) + ' weight in kg"><span>kg</span></span>' +
        state + '</div>' +
        '<div class="lp-row-btns"><button type="button" data-act="copy" aria-label="Copy item ' + (i + 1) + '" title="Copy">+1</button>' +
        '<button type="button" data-act="del" aria-label="Remove item ' + (i + 1) + '" title="Remove">&times;</button></div></li>';
    }).join('');
  }

  // ---------------------------------------------------------------- render: plan
  function layout() {
    var width = Math.max(280, el.stage.clientWidth || 600);
    var vertical = width < 640;
    var n = S.decks.length;
    var maxL = Math.max.apply(null, S.decks.map(function (d) { return d.L; }));
    var sumW = S.decks.reduce(function (t, d) { return t + d.W; }, 0);
    var v = { vertical: vertical, width: width, decks: [] };
    if (!vertical) {
      var padL = 30, padR = 12, labelH = 30, gapH = 46, tickH = 24;
      v.s = (width - padL - padR) / maxL;
      var y = labelH;
      S.decks.forEach(function (d) {
        v.decks.push({ X: padL, Y: y, w: d.L * v.s, h: d.W * v.s });
        y += d.W * v.s + tickH + gapH;
      });
      v.height = y - gapH + 4;
    } else {
      var padT = 40, padB = 10, gapW = 22, side = 26;
      v.s = Math.min((width - side * 2 - gapW * (n - 1)) / sumW, 0.11);
      var used = sumW * v.s + gapW * (n - 1);
      var x = Math.max(side, (width - used) / 2);
      S.decks.forEach(function (d) {
        v.decks.push({ X: x, Y: padT, w: d.W * v.s, h: d.L * v.s });
        x += d.W * v.s + gapW;
      });
      v.height = padT + maxL * v.s + padB + 20;
    }
    return v;
  }
  function toScreen(deck, x, y) {
    var D = view.decks[deck];
    return view.vertical ? { X: D.X + y * view.s, Y: D.Y + x * view.s } : { X: D.X + x * view.s, Y: D.Y + y * view.s };
  }
  function node(name, attrs, text) {
    var n = document.createElementNS(SVGNS, name);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (text != null) n.textContent = text;
    return n;
  }
  function renderPlan() {
    view = layout();
    var svg = el.svg;
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    svg.setAttribute('viewBox', '0 0 ' + view.width + ' ' + view.height);
    svg.setAttribute('width', view.width);
    svg.setAttribute('height', view.height);
    var defs = node('defs', {});
    var pat = node('pattern', { id: 'lp-hatch', width: 8, height: 8, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)' });
    pat.appendChild(node('rect', { width: 8, height: 8, fill: '#FBE3E1' }));
    pat.appendChild(node('line', { x1: 0, y1: 0, x2: 0, y2: 8, stroke: '#D9534F', 'stroke-width': 3 }));
    defs.appendChild(pat);
    svg.appendChild(defs);

    S.decks.forEach(function (d, di) {
      var D = view.decks[di];
      var g = node('g', { class: 'lp-deck-g' });
      g.appendChild(node('rect', { x: D.X, y: D.Y, width: D.w, height: D.h, rx: 3, class: 'lp-floor' }));
      // metre lines
      for (var mm = 1000; mm < d.L; mm += 1000) {
        var a = toScreen(di, mm, 0), b = toScreen(di, mm, d.W);
        g.appendChild(node('line', { x1: a.X, y1: a.Y, x2: b.X, y2: b.Y, class: 'lp-gl' + (mm % 5000 === 0 ? ' major' : '') }));
        if (mm % (view.s * 1000 < 34 ? 2000 : 1000) === 0) {
          var t = view.vertical ? toScreen(di, mm, 0) : toScreen(di, mm, d.W);
          g.appendChild(node('text', view.vertical ? { x: t.X - 5, y: t.Y + 4, class: 'lp-tick', 'text-anchor': 'end' } : { x: t.X, y: t.Y + 15, class: 'lp-tick', 'text-anchor': 'middle' }, (mm / 1000) + ' m'));
        }
      }
      // headboard (front edge)
      if (view.vertical) g.appendChild(node('rect', { x: D.X - 2, y: D.Y - 7, width: D.w + 4, height: 7, rx: 2, class: 'lp-head' }));
      else g.appendChild(node('rect', { x: D.X - 7, y: D.Y - 2, width: 7, height: D.h + 4, rx: 2, class: 'lp-head' }));
      var label = d.name + '  ' + m(d.L) + ' x ' + m(d.W) + ' m';
      if (view.vertical) {
        g.appendChild(node('text', { x: D.X + D.w / 2, y: D.Y - 24, class: 'lp-deck-label', 'text-anchor': 'middle' }, S.decks.length > 1 ? d.name.replace(/ trailer/, '') : 'Front'));
        g.appendChild(node('text', { x: D.X + D.w / 2, y: D.Y - 12, class: 'lp-tick', 'text-anchor': 'middle' }, m(d.W) + ' m wide'));
      } else {
        g.appendChild(node('text', { x: D.X - 7, y: D.Y - 9, class: 'lp-deck-label' }, 'Front'));
        g.appendChild(node('text', { x: D.X + 36, y: D.Y - 9, class: 'lp-deck-sub' }, label));
      }
      svg.appendChild(g);
    });

    var bad = problems();
    var order = loadOrder();
    S.items.forEach(function (it, i) {
      if (it.deck < 0 || !S.decks[it.deck]) return;
      var f = foot(it);
      var p = toScreen(it.deck, it.x, it.y);
      var w = (view.vertical ? f.b : f.a) * view.s, h = (view.vertical ? f.a : f.b) * view.s;
      var c = color(it);
      var g = node('g', { class: 'lp-item' + (i === sel ? ' is-sel' : '') + (bad[i] ? ' is-bad' : ''), 'data-i': i, tabindex: 0, role: 'button', 'aria-label': itemLabel(i) + (bad[i] ? '. Overlaps another item' : ''), transform: 'translate(' + p.X + ' ' + p.Y + ')' });
      g.appendChild(node('rect', { x: 1, y: 1, width: Math.max(2, w - 2), height: Math.max(2, h - 2), rx: 3, fill: bad[i] ? 'url(#lp-hatch)' : c[0], stroke: bad[i] ? '#C0392B' : c[1], class: 'lp-box' }));
      var fs = Math.max(10, Math.min(22, Math.min(w, h) * 0.34));
      var hasRef = it.ref && h > 34 && w > 38;
      g.appendChild(node('text', { x: w / 2, y: h / 2 + (hasRef ? -2 : fs * 0.35), class: 'lp-n', 'text-anchor': 'middle', style: 'font-size:' + fs + 'px' }, String(i + 1)));
      if (hasRef) {
        var max = Math.max(3, Math.floor((w - 8) / 6.2));
        var ref = it.ref.length > max ? it.ref.slice(0, max - 1) + '…' : it.ref;
        g.appendChild(node('text', { x: w / 2, y: h / 2 + 13, class: 'lp-ref', 'text-anchor': 'middle' }, ref));
      }
      if (S.order) {
        var k = order.indexOf(i) + 1;
        g.appendChild(node('circle', { cx: 11, cy: 11, r: 9, class: 'lp-ord' }));
        g.appendChild(node('text', { x: 11, y: 14.5, class: 'lp-ord-t', 'text-anchor': 'middle' }, String(k)));
      }
      el.svg.appendChild(g);
    });
  }

  // ---------------------------------------------------------------- render: stats, tray, selection
  function renderStats() {
    var on = S.items.filter(function (it) { return it.deck >= 0; });
    var floor = S.decks.reduce(function (t, d) { return t + d.L * d.W; }, 0);
    var area = on.reduce(function (t, it) { return t + it.l * it.w; }, 0);
    var weight = S.items.reduce(function (t, it) { return t + (it.kg || 0); }, 0);
    var onWeight = on.reduce(function (t, it) { return t + (it.kg || 0); }, 0);
    var bad = problems(), nBad = Object.keys(bad).length;
    var lens = S.decks.map(function (d, di) {
      var mx = 0;
      on.forEach(function (it) { if (it.deck === di) mx = Math.max(mx, it.x + foot(it).a); });
      return mx;
    });
    var off = S.items.length - on.length;
    var status, cls;
    if (!S.items.length) { status = 'Add items to start planning'; cls = ''; }
    else if (nBad) { status = nBad + ' item' + (nBad > 1 ? 's' : '') + ' overlap. Move them apart or use Auto-arrange'; cls = 'bad'; }
    else if (off) { status = off + ' item' + (off > 1 ? 's' : '') + ' not on the truck'; cls = 'warn'; }
    else if (S.payload && onWeight > S.payload) { status = 'Everything fits on the floor, but it is over the payload limit'; cls = 'bad'; }
    else { status = 'Everything fits'; cls = 'ok'; }
    var lenTxt = S.decks.length > 1 ? lens.map(function (l, i) { return m(l) + ' of ' + m(S.decks[i].L); }).join(' and ') + ' m' : m(lens[0]) + ' of ' + m(S.decks[0].L) + ' m';
    var wTxt = kgs(onWeight) + (S.payload ? ' of ' + kgs(S.payload) : '');
    el.stats.innerHTML = '<p class="lp-status ' + cls + '">' + esc(status) + '</p><dl>' +
      '<div><dt>On the truck</dt><dd>' + on.length + ' of ' + S.items.length + '</dd></div>' +
      '<div><dt>Floor used</dt><dd>' + (floor ? Math.round(area / floor * 100) : 0) + '%</dd></div>' +
      '<div><dt>Load length</dt><dd>' + lenTxt + '</dd></div>' +
      '<div' + (S.payload && onWeight > S.payload ? ' class="over"' : '') + '><dt>Weight</dt><dd>' + wTxt + '</dd></div></dl>' +
      (weight > onWeight ? '<p class="small">Plus ' + kgs(weight - onWeight) + ' in items not on the truck.</p>' : '');
    // tray
    var offIdx = S.items.map(function (_, i) { return i; }).filter(function (i) { return S.items[i].deck < 0; });
    el.tray.hidden = !offIdx.length;
    el.trayList.innerHTML = offIdx.map(function (i) {
      var it = S.items[i], c = color(it);
      return '<li><button type="button" data-i="' + i + '" style="border-color:' + c[1] + '"><b style="background:' + c[0] + '">' + (i + 1) + '</b>' + esc(it.ref || (it.l + ' x ' + it.w)) + '</button></li>';
    }).join('');
    // selection
    if (sel >= 0 && S.items[sel]) {
      var it = S.items[sel];
      el.selected.hidden = false;
      el.selected.innerHTML = '<p><strong>Item ' + (sel + 1) + '</strong>' + (it.ref ? ' ' + esc(it.ref) : '') + '<span>' + (it.rot ? it.w + ' x ' + it.l : it.l + ' x ' + it.w) + ' mm' +
        (it.kg ? ', ' + kgs(it.kg) : '') + (it.deck >= 0 ? ', ' + m(it.x) + ' m from the front' + (S.decks.length > 1 ? ' of the ' + esc(S.decks[it.deck].name.toLowerCase()) : '') : ', not on the truck') + '</span></p>' +
        '<div class="lp-sel-btns">' + (it.deck >= 0 ? '<button class="btn btn-line btn-sm" type="button" data-act="rot">Rotate</button><button class="btn btn-line btn-sm" type="button" data-act="off">Take off truck</button>' : '<button class="btn btn-line btn-sm" type="button" data-act="on">Place on truck</button>') +
        '<button class="btn btn-line btn-sm" type="button" data-act="done">Done</button></div>';
    } else {
      el.selected.hidden = true;
      el.selected.innerHTML = '';
    }
    el.quote.setAttribute('href', quoteHref());
  }
  function renderAll() { renderTruck(); renderItems(); renderPlan(); renderStats(); save(); }
  function refresh() { renderItems(); renderPlan(); renderStats(); save(); }

  // ---------------------------------------------------------------- persistence and sharing
  function pack() {
    var t = truckById(S.truck);
    var custom = S.decks.some(function (d, i) { return !t.decks[i] || t.decks[i][1] !== d.L || t.decks[i][2] !== d.W; });
    return { v: 1, t: S.truck, d: custom ? S.decks.map(function (d) { return [d.L, d.W]; }) : 0, p: S.payload || 0, o: S.order ? 1 : 0,
      i: S.items.map(function (it) { return [it.l, it.w, it.kg || 0, it.ref || '', it.deck, Math.round(it.x || 0), Math.round(it.y || 0), it.rot ? 1 : 0]; }) };
  }
  function unpack(o) {
    if (!o || o.v !== 1 || !Array.isArray(o.i)) return false;
    setTruck(o.t);
    if (Array.isArray(o.d)) o.d.forEach(function (d, i) { if (S.decks[i]) { S.decks[i].L = clampNum(d[0], 1000, 30000, S.decks[i].L); S.decks[i].W = clampNum(d[1], 1000, 3500, S.decks[i].W); } });
    S.payload = o.p > 0 ? o.p : null;
    S.order = !!o.o;
    S.items = o.i.slice(0, MAX_ITEMS).map(function (a) {
      return { l: clampNum(a[0], 50, 30000, 1165), w: clampNum(a[1], 50, 30000, 1165), kg: clampNum(a[2], 0, 100000, 0), ref: String(a[3] || '').slice(0, 40),
        deck: (a[4] >= 0 && a[4] < S.decks.length) ? a[4] : -1, x: +a[5] || 0, y: +a[6] || 0, rot: !!a[7] };
    });
    return true;
  }
  function clampNum(v, lo, hi, dflt) { v = +v; return isFinite(v) ? Math.min(hi, Math.max(lo, v)) : dflt; }
  function encode(o) { return btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function decode(s) { try { s = s.replace(/-/g, '+').replace(/_/g, '/'); return JSON.parse(decodeURIComponent(escape(atob(s)))); } catch (e) { return null; } }
  function shareUrl() { return location.href.split('#')[0] + '#plan=' + encode(pack()); }
  function save() { try { localStorage.setItem(STORE, JSON.stringify(pack())); } catch (e) { /* storage unavailable */ } }
  function load() {
    var h = location.hash.match(/plan=([A-Za-z0-9_-]+)/);
    if (h && unpack(decode(h[1]))) return 'link';
    try { if (unpack(JSON.parse(localStorage.getItem(STORE)))) return 'saved'; } catch (e) { /* ignore */ }
    return '';
  }
  function example() {
    setTruck('rigid14');
    S.payload = null; S.order = false; S.items = [];
    for (var i = 0; i < 8; i++) S.items.push({ l: 1200, w: 1200, kg: 450, ref: i < 4 ? 'Store A' : 'Store B', deck: -1, x: 0, y: 0, rot: false });
    for (var j = 0; j < 4; j++) S.items.push({ l: 1200, w: 800, kg: 300, ref: 'Store C', deck: -1, x: 0, y: 0, rot: false });
    autoArrange();
  }
  function summary() {
    var on = S.items.filter(function (it) { return it.deck >= 0; }).length;
    var weight = S.items.reduce(function (t, it) { return t + (it.kg || 0); }, 0);
    var lines = ['Load plan: ' + truckById(S.truck).name + ', ' + S.items.length + ' items (' + on + ' on the truck), ' + kgs(weight) + '.'];
    S.items.slice(0, 15).forEach(function (it, i) { lines.push('#' + (i + 1) + (it.ref ? ' ' + it.ref : '') + ': ' + it.l + ' x ' + it.w + ' mm' + (it.kg ? ', ' + kgs(it.kg) : '')); });
    if (S.items.length > 15) lines.push('...and ' + (S.items.length - 15) + ' more (see the plan link).');
    return lines.join('\n');
  }
  function quoteHref() {
    var combo = /^rigid/.test(S.truck) ? 'Rigid truck' : /^semi/.test(S.truck) ? 'Single semi-trailer' : S.truck === 'bdouble' ? 'B-double' : '';
    var weight = S.items.reduce(function (t, it) { return t + (it.kg || 0); }, 0);
    var q = 'vf_freight=' + encodeURIComponent(summary() + '\nPlan: ' + shareUrl()) + (weight ? '&vf_weight=' + encodeURIComponent(kgs(weight) + ', ' + S.items.length + ' items') : '') + (combo ? '&vf_combo=' + encodeURIComponent(combo) : '');
    return quoteBase.split('#')[0].split('?')[0] + '?' + q + '#quote';
  }
  function say(t) { el.msg.textContent = t; clearTimeout(say.t); say.t = setTimeout(function () { el.msg.textContent = ''; }, 5000); }

  // ---------------------------------------------------------------- actions
  function select(i, focus) {
    sel = (i === sel && !focus) ? -1 : i;
    refresh();
    if (focus && sel >= 0) {
      var g = el.svg.querySelector('.lp-item[data-i="' + sel + '"]');
      if (g) { g.focus({ preventScroll: true }); el.stage.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }
    }
  }
  function rotate(i) {
    var it = S.items[i];
    if (it.deck < 0) return;
    var d = S.decks[it.deck];
    it.rot = !it.rot;
    var f = foot(it);
    if (f.a > d.L || f.b > d.W) { it.rot = !it.rot; say('Item ' + (i + 1) + ' is too big to turn that way on this deck.'); return; }
    it.x = Math.min(it.x, d.L - f.a); it.y = Math.min(it.y, d.W - f.b);
    refresh(); refocus(i);
  }
  function takeOff(i) { S.items[i].deck = -1; refresh(); }
  function putOn(i) {
    if (!placeOne(i)) { say('There is no free space big enough for item ' + (i + 1) + '. Move other items or try Auto-arrange.'); return; }
    refresh();
  }
  function move(i, dx, dy) {
    var it = S.items[i], d = S.decks[it.deck], f = foot(it);
    it.x = Math.max(0, Math.min(d.L - f.a, it.x + dx));
    it.y = Math.max(0, Math.min(d.W - f.b, it.y + dy));
    refresh(); refocus(i);
  }
  function refocus(i) { var g = el.svg.querySelector('.lp-item[data-i="' + i + '"]'); if (g) g.focus({ preventScroll: true }); }

  // ---------------------------------------------------------------- drag on the plan
  var drag = null, lastTap = { i: -1, t: 0 };
  function svgPoint(e) {
    var r = el.svg.getBoundingClientRect();
    return { X: (e.clientX - r.left) * (view.width / r.width), Y: (e.clientY - r.top) * (view.height / r.height) };
  }
  function deckAt(P) {
    var best = -1, bestD = Infinity;
    view.decks.forEach(function (D, di) {
      var dx = Math.max(D.X - P.X, 0, P.X - D.X - D.w), dy = Math.max(D.Y - P.Y, 0, P.Y - D.Y - D.h);
      var dist = Math.hypot(dx, dy);
      if (dist < bestD) { bestD = dist; best = di; }
    });
    return best;
  }
  el.svg.addEventListener('pointerdown', function (e) {
    var g = e.target.closest('.lp-item');
    if (!g) { if (sel >= 0) { sel = -1; refresh(); } return; }
    var i = +g.getAttribute('data-i');
    var P = svgPoint(e), it = S.items[i];
    var p0 = toScreen(it.deck, it.x, it.y);
    drag = { i: i, g: g, start: P, off: { X: P.X - p0.X, Y: P.Y - p0.Y }, moved: false, id: e.pointerId };
    el.svg.setPointerCapture(e.pointerId);
    e.preventDefault();
  });
  el.svg.addEventListener('pointermove', function (e) {
    if (!drag || e.pointerId !== drag.id) return;
    var P = svgPoint(e);
    if (!drag.moved && Math.hypot(P.X - drag.start.X, P.Y - drag.start.Y) < 5) return;
    if (!drag.moved) { drag.moved = true; drag.g.classList.add('is-drag'); el.svg.appendChild(drag.g); }
    var it = S.items[drag.i];
    var di = deckAt(P);
    var D = view.decks[di], d = S.decks[di], f = foot(it);
    if (f.a > d.L || f.b > d.W) di = it.deck, D = view.decks[di], d = S.decks[di];
    var topLeft = { X: P.X - drag.off.X, Y: P.Y - drag.off.Y };
    var x = view.vertical ? (topLeft.Y - D.Y) / view.s : (topLeft.X - D.X) / view.s;
    var y = view.vertical ? (topLeft.X - D.X) / view.s : (topLeft.Y - D.Y) / view.s;
    x = Math.max(0, Math.min(d.L - f.a, x));
    y = Math.max(0, Math.min(d.W - f.b, y));
    // snap to deck edges and to other items' edges
    var xs = [0, d.L - f.a], ys = [0, d.W - f.b];
    S.items.forEach(function (o, j) {
      if (j === drag.i || o.deck !== di) return;
      var g2 = foot(o);
      xs.push(o.x + g2.a, o.x - f.a, o.x); ys.push(o.y + g2.b, o.y - f.b, o.y);
    });
    var snap = function (v, arr, lim) { var b = v, bd = SNAP; arr.forEach(function (c) { if (c >= 0 && c <= lim && Math.abs(c - v) < bd) { bd = Math.abs(c - v); b = c; } }); return b; };
    x = snap(x, xs, d.L - f.a); y = snap(y, ys, d.W - f.b);
    it.deck = di; it.x = Math.round(x); it.y = Math.round(y);
    var p = toScreen(di, it.x, it.y);
    drag.g.setAttribute('transform', 'translate(' + p.X + ' ' + p.Y + ')');
  });
  function endDrag(e) {
    if (!drag || (e && e.pointerId !== drag.id)) return;
    var i = drag.i, moved = drag.moved;
    drag = null;
    if (moved) { sel = i; refresh(); refocus(i); return; }
    var now = Date.now();
    if (lastTap.i === i && now - lastTap.t < 320) { lastTap.i = -1; sel = i; rotate(i); return; }
    lastTap = { i: i, t: now };
    select(i);
    refocus(i);
  }
  el.svg.addEventListener('pointerup', endDrag);
  el.svg.addEventListener('pointercancel', endDrag);
  el.svg.addEventListener('keydown', function (e) {
    var g = e.target.closest('.lp-item');
    if (!g) return;
    var i = +g.getAttribute('data-i'), step = e.shiftKey ? 250 : 50;
    var k = e.key;
    var map = view.vertical ? { ArrowUp: [-step, 0], ArrowDown: [step, 0], ArrowLeft: [0, -step], ArrowRight: [0, step] }
                            : { ArrowLeft: [-step, 0], ArrowRight: [step, 0], ArrowUp: [0, -step], ArrowDown: [0, step] };
    if (map[k]) { e.preventDefault(); sel = i; move(i, map[k][0], map[k][1]); }
    else if (k === 'r' || k === 'R') { e.preventDefault(); sel = i; rotate(i); }
    else if (k === 'Delete' || k === 'Backspace') { e.preventDefault(); sel = -1; takeOff(i); }
    else if (k === 'Enter' || k === ' ') { e.preventDefault(); select(i); refocus(i); }
    else if (k === 'Escape') { sel = -1; refresh(); }
  });

  // ---------------------------------------------------------------- form events
  el.truck.addEventListener('change', function () {
    setTruck(el.truck.value);
    autoArrange();
    renderAll();
    say('Truck changed. Items were re-arranged to suit.');
  });
  el.dims.addEventListener('change', function (e) {
    var t = e.target, di = +t.getAttribute('data-deck'), k = t.getAttribute('data-k');
    if (!S.decks[di]) return;
    var v = clampNum(t.value, 1000, k === 'L' ? 30000 : 3500, S.decks[di][k]);
    S.decks[di][k] = Math.round(v);
    autoArrange();
    renderAll();
  });
  el.payload.addEventListener('input', function () { var v = +el.payload.value; S.payload = v > 0 ? v : null; renderStats(); save(); });
  el.type.addEventListener('change', function () {
    var t = TYPES[el.type.value];
    if (t) { el.l.value = t[0]; el.w.value = t[1]; }
    if (el.type.value === 'custom') el.l.focus();
  });
  el.add.addEventListener('submit', function (e) {
    e.preventDefault();
    var l = Math.round(+el.l.value), w = Math.round(+el.w.value), kg = Math.max(0, +el.kg.value || 0), qty = Math.round(+el.qty.value || 1);
    var ref = el.ref.value.trim().slice(0, 40);
    if (!(l >= 50 && w >= 50)) { el.addErr.textContent = 'Enter a length and width of at least 50 mm.'; return; }
    if (!(qty >= 1)) qty = 1;
    if (S.items.length + qty > MAX_ITEMS) { el.addErr.textContent = 'You can plan up to ' + MAX_ITEMS + ' items at a time.'; return; }
    el.addErr.textContent = '';
    var start = S.items.length, missed = 0;
    for (var q = 0; q < qty; q++) {
      S.items.push({ l: l, w: w, kg: kg, ref: ref, deck: -1, x: 0, y: 0, rot: false });
      if (!placeOne(S.items.length - 1)) missed++;
    }
    refresh();
    say(qty === 1 ? 'Added item ' + (start + 1) + (missed ? ', but there is no free space for it yet.' : '.') :
      'Added items ' + (start + 1) + ' to ' + (start + qty) + (missed ? '. ' + missed + ' did not fit in the free space; try Auto-arrange.' : '.'));
    el.ref.value = '';
  });
  el.items.addEventListener('change', function (e) {
    var li = e.target.closest('.lp-item-row'); if (!li) return;
    var i = +li.getAttribute('data-i'), k = e.target.getAttribute('data-k'), it = S.items[i];
    if (!k) return;
    if (k === 'ref') it.ref = e.target.value.trim().slice(0, 40);
    else if (k === 'kg') it.kg = Math.max(0, +e.target.value || 0);
    else {
      var v = Math.round(+e.target.value);
      if (!(v >= 50)) { e.target.value = it[k]; return; }
      it[k] = v;
      if (it.deck >= 0) {
        var d = S.decks[it.deck], f = foot(it);
        if (f.a > d.L || f.b > d.W) { it.deck = -1; say('Item ' + (i + 1) + ' is now too big for the deck, so it was taken off.'); }
        else { it.x = Math.min(it.x, d.L - f.a); it.y = Math.min(it.y, d.W - f.b); }
      }
    }
    refresh();
  });
  el.items.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-act]'); if (!b) return;
    var i = +b.closest('.lp-item-row').getAttribute('data-i'), act = b.getAttribute('data-act');
    if (act === 'select') { if (S.items[i].deck < 0) { sel = i; refresh(); } else select(i, true); }
    else if (act === 'del') { S.items.splice(i, 1); if (sel === i) sel = -1; else if (sel > i) sel--; refresh(); }
    else if (act === 'copy') {
      if (S.items.length >= MAX_ITEMS) { say('You can plan up to ' + MAX_ITEMS + ' items at a time.'); return; }
      var c = JSON.parse(JSON.stringify(S.items[i])); c.deck = -1;
      S.items.splice(i + 1, 0, c);
      if (sel > i) sel++;
      placeOne(i + 1);
      refresh();
      say('Copied item ' + (i + 1) + ' as item ' + (i + 2) + '. Items after it were renumbered.');
    }
  });
  el.clearItems.addEventListener('click', function () {
    if (!S.items.length || !window.confirm('Remove all ' + S.items.length + ' items from the list?')) return;
    S.items = []; sel = -1; refresh();
  });
  el.auto.addEventListener('click', function () {
    if (!S.items.length) { say('Add some items first.'); return; }
    autoArrange(); refresh();
    var off = S.items.filter(function (it) { return it.deck < 0; }).length;
    say(off ? off + ' item' + (off > 1 ? 's' : '') + ' could not fit. Try a bigger truck or rotate items.' : 'All items arranged from the front.');
  });
  el.unload.addEventListener('click', function () { S.items.forEach(function (it) { it.deck = -1; }); sel = -1; refresh(); });
  el.order.addEventListener('change', function () { S.order = el.order.checked; renderPlan(); save(); });
  el.trayList.addEventListener('click', function (e) { var b = e.target.closest('button[data-i]'); if (b) putOn(+b.getAttribute('data-i')); });
  el.selected.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-act]'); if (!b || sel < 0) return;
    var act = b.getAttribute('data-act');
    if (act === 'rot') rotate(sel);
    else if (act === 'off') { var i = sel; sel = -1; takeOff(i); }
    else if (act === 'on') putOn(sel);
    else { sel = -1; refresh(); }
  });
  el.share.addEventListener('click', function () {
    var url = shareUrl();
    history.replaceState(null, '', url);
    var ok = function () { say('Link copied. Anyone with the link can open this plan.'); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(ok, function () { window.prompt('Copy this link:', url); });
    else window.prompt('Copy this link:', url);
  });
  el.print.addEventListener('click', function () {
    var order = loadOrder();
    var weight = S.items.reduce(function (t, it) { return t + (it.kg || 0); }, 0);
    var rows = S.items.map(function (it, i) {
      var pos = it.deck >= 0 ? (S.decks.length > 1 ? esc(S.decks[it.deck].name) + ', ' : '') + m(it.x) + ' m from front' : 'Not on the truck';
      return '<tr><td>' + (i + 1) + '</td><td>' + esc(it.ref || '') + '</td><td>' + it.l + ' x ' + it.w + (it.rot ? ' (turned)' : '') + '</td><td>' + (it.kg ? kgs(it.kg) : '') + '</td><td>' + pos + '</td><td>' + (it.deck >= 0 ? order.indexOf(i) + 1 : '') + '</td></tr>';
    }).join('');
    var when = new Date().toLocaleString('en-AU', { day: 'numeric', month: 'long', year: 'numeric', hour: 'numeric', minute: '2-digit' });
    el.printList.innerHTML = '<div class="lp-print-title"><h2>Load plan</h2><p>' + esc(truckById(S.truck).name) + ', ' + S.decks.map(function (d) { return esc(d.name) + ' ' + m(d.L) + ' x ' + m(d.W) + ' m'; }).join(' and ') +
      '<br>' + S.items.length + ' items, ' + kgs(weight) + '. ' + esc(el.stats.querySelector('.lp-status').textContent) + '.<br>Printed ' + esc(when) + '</p></div>' +
      '<table><thead><tr><th>Item</th><th>Reference</th><th>Size (mm)</th><th>Weight</th><th>Position</th><th>Load order</th></tr></thead><tbody>' + rows + '</tbody></table>' +
      '<p class="lp-print-foot"><strong>Need a truck for this load?</strong> Vertex Freight runs rigids, semi-trailers and B-doubles from Newcastle, 24/7. Call 0448 305 167 or visit vertexfreight.com.au.<br>' +
      'Made with the free truck load planner at vertexfreight.com.au/truck-load-planner. A planning guide only: it does not check stacking, axle weights or load restraint.</p>';
    document.body.classList.add('lp-printing');
    window.print();
    setTimeout(function () { document.body.classList.remove('lp-printing'); }, 500);
  });
  window.addEventListener('afterprint', function () { document.body.classList.remove('lp-printing'); });
  var rt;
  window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { renderPlan(); }, 120); });

  // ---------------------------------------------------------------- start
  var from = load();
  if (!from) example();
  el.order.checked = S.order;
  renderAll();
  if (from === 'link') say('Loaded the shared plan.');
  else if (!from) say('This is an example load. Change the truck, edit the items or remove them all to start your own.');
})();
