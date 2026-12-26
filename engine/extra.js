/* ===== engine extras JS ===== */
(function(){
  var fine = matchMedia('(pointer:fine)').matches, reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;

  // mouse-depth parallax on heroes
  if (fine && !reduce) document.querySelectorAll('[data-depth]').forEach(function(sec){
    var layer = sec.querySelector('.slides,.bg'), txt = sec.querySelector('.wrap');
    sec.addEventListener('mousemove', function(e){
      var r = sec.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      if (layer) layer.style.translate = (x * -22) + 'px ' + (y * -14) + 'px';
      if (txt) txt.style.translate = (x * 10) + 'px ' + (y * 6) + 'px';
    });
    sec.addEventListener('mouseleave', function(){ if (layer) layer.style.translate = ''; if (txt) txt.style.translate = ''; });
  });

  // review slider: auto-advances every 6.5s, holds while hovered or focused (WCAG 2.2.2),
  // never auto-advances under prefers-reduced-motion, stops for good once a dot is used
  document.querySelectorAll('.voice').forEach(function(v){
    var s = v.querySelectorAll('.v-slide'), d = v.querySelectorAll('.v-dots button'), i = 0, tm = null, manual = false, hold = 0;
    if (s.length < 2) return;
    function go(n){ s[i].classList.remove('on'); d[i] && d[i].classList.remove('on'); i = n % s.length; s[i].classList.add('on'); d[i] && d[i].classList.add('on'); d.forEach(function(b, k){ b.setAttribute('aria-current', k === i ? 'true' : 'false'); }); }
    function stop(){ clearInterval(tm); tm = null; }
    function start(){ stop(); if (!reduce && !manual && !hold) tm = setInterval(function(){ if (!document.hidden) go(i + 1); }, 6500); }
    d.forEach(function(b, n){ b.addEventListener('click', function(){ manual = true; stop(); go(n); }); });
    v.addEventListener('mouseenter', function(){ hold |= 1; stop(); });
    v.addEventListener('mouseleave', function(){ hold &= ~1; start(); });
    v.addEventListener('focusin', function(){ hold |= 2; stop(); });
    v.addEventListener('focusout', function(e){ if (!v.contains(e.relatedTarget)){ hold &= ~2; start(); } });
    go(0); start();
  });

  // thermostat
  var th = document.querySelector('.thermo-sec');
  if (th){
    var rng = th.querySelector('.thermo-range'), deg = th.querySelector('.deg span'), knob = th.querySelector('.knob'), mode = th.querySelector('.mode'), ms = th.querySelectorAll('.modes .m');
    function upd(){
      var v = +rng.value, p = (v - 10) / 20;
      deg.textContent = v;
      knob.style.setProperty('--rot', (-140 + p * 280) + 'deg');
      var k = v <= 17 ? 'cool' : (v <= 20 ? 'water' : 'heat');
      ms.forEach(function(m){ m.classList.toggle('on', m.dataset.k === k); });
      var on = th.querySelector('.modes .m.on h4'); if (on) mode.textContent = on.textContent;
      var r = Math.round(25 + p * (245 - 25)), g = Math.round(118 + p * (124 - 118)), b = Math.round(210 + p * (0 - 210));
      th.style.setProperty('--t-rgb', r + ',' + g + ',' + b);
    }
    rng.addEventListener('input', upd); upd();
    ms.forEach(function(m){ m.addEventListener('click', function(){ rng.value = m.dataset.v; upd(); }); });
    if (!reduce){ var auto = setInterval(function(){ var v = +rng.value + 1; if (v > 26) v = 14; rng.value = v; upd(); }, 1400); rng.addEventListener('pointerdown', function(){ clearInterval(auto); }); ms.forEach(function(m){ m.addEventListener('click', function(){ clearInterval(auto); }); }); }
  }

  // viewfinder
  var vf = document.querySelector('.vf');
  if (vf){
    var imgs = vf.querySelectorAll('img'), film = document.querySelectorAll('.film button'), fl = vf.querySelector('.flash'), cnt = vf.querySelector('.cnt'), cur = 0;
    function show(n){ imgs[cur].classList.remove('on'); if (film[cur]) film[cur].classList.remove('on'); cur = (n + imgs.length) % imgs.length; imgs[cur].classList.add('on'); if (film[cur]) film[cur].classList.add('on'); if (cnt) cnt.textContent = (cur + 1) + ' / ' + imgs.length; }
    function snap(){ vf.classList.add('focusing'); vf.classList.remove('locked'); setTimeout(function(){ vf.classList.remove('focusing'); vf.classList.add('locked'); fl.classList.remove('go'); void fl.offsetWidth; fl.classList.add('go'); show(cur + 1); }, 380); }
    vf.addEventListener('mousemove', function(e){ var r = vf.getBoundingClientRect(); vf.style.setProperty('--fx', ((e.clientX - r.left) / r.width * 100) + '%'); vf.style.setProperty('--fy', ((e.clientY - r.top) / r.height * 100) + '%'); });
    vf.addEventListener('click', snap);
    var sb = document.querySelector('.shutter .snap'); if (sb) sb.addEventListener('click', snap);
    film.forEach(function(b, n){ b.addEventListener('click', function(){ show(n); }); });
    if (!reduce) setInterval(function(){ if (!document.hidden) snap(); }, 5200);
  }

  // snow globe
  var gl = document.querySelector('.globe');
  if (gl){
    var cv = gl.querySelector('canvas'), ctx = cv.getContext('2d'), dome = gl.querySelector('.dome'), W, H, flakes = [], shake = 0;
    function size(){ var r = cv.getBoundingClientRect(); W = cv.width = r.width * 2; H = cv.height = r.height * 2; }
    size(); addEventListener('resize', size);
    for (var i = 0; i < 140; i++) flakes.push({x: Math.random(), y: Math.random(), r: Math.random() * 3 + 1.2, s: Math.random() * .0016 + .0006, w: Math.random() * 6});
    function tick(){
      ctx.clearRect(0, 0, W, H); ctx.fillStyle = 'rgba(255,255,255,.9)';
      flakes.forEach(function(f){ f.y += f.s * (1 + shake * 6); f.x += Math.sin(f.w += .02) * .0009 * (1 + shake * 8); if (f.y > 1) { f.y = -.02; f.x = Math.random(); } ctx.beginPath(); ctx.arc(f.x * W, f.y * H, f.r * 2, 0, 6.3); ctx.fill(); });
      shake *= .97; if (!reduce) requestAnimationFrame(tick);
    }
    tick();
    function shakeIt(){ shake = 1; flakes.forEach(function(f){ f.y = Math.random(); }); dome.animate([{transform:'rotate(0)'},{transform:'rotate(-5deg)'},{transform:'rotate(4deg)'},{transform:'rotate(-2deg)'},{transform:'rotate(0)'}], {duration: 700}); }
    gl.addEventListener('click', shakeIt);
    if (fine && !reduce) gl.addEventListener('mousemove', function(e){ var r = gl.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5; dome.style.transform = 'perspective(800px) rotateY(' + x * 14 + 'deg) rotateX(' + -y * 14 + 'deg)'; shake = Math.min(1, shake + .02); });
    gl.addEventListener('mouseleave', function(){ dome.style.transform = ''; });
  }

  // weekly order clock (timezone-aware)
  var wk = document.querySelector('.week');
  if (wk){
    var tz = wk.dataset.tz || undefined, now = new Date(), name = new Intl.DateTimeFormat('en-US', {weekday: 'short', timeZone: tz}).format(now);
    var order = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'], idx = order.indexOf(name);
    var days = wk.querySelectorAll('.d'); if (days[idx]) days[idx].classList.add('today');
    var st = document.querySelector('.week-status .txt');
    if (st){ var toDead = (3 - idx + 7) % 7, toDel = (6 - idx + 7) % 7;
      st.textContent = toDead === 0 ? st.dataset.today : (idx > 3 && idx < 6 ? st.dataset.next.replace('{n}', toDead) : st.dataset.left.replace('{n}', toDead).replace('{s}', toDead === 1 ? '' : 's'));
      if (idx === 6) st.textContent = st.dataset.sunday; }
  }

  // septic cutaway
  var cut = document.querySelector('.cut');
  if (cut){
    var lis = document.querySelectorAll('.cut-list li');
    function hot(k){ cut.classList.add('hov'); cut.querySelectorAll('.part').forEach(function(p){ p.classList.toggle('hot', p.dataset.k === k); }); lis.forEach(function(l){ l.classList.toggle('hot', l.dataset.k === k); }); }
    lis.forEach(function(l){ l.addEventListener('mouseenter', function(){ hot(l.dataset.k); }); l.addEventListener('click', function(){ hot(l.dataset.k); }); });
    cut.querySelectorAll('.part').forEach(function(p){ p.addEventListener('mouseenter', function(){ hot(p.dataset.k); }); });
    cut.addEventListener('mouseleave', function(){ cut.classList.remove('hov'); });
    var ks = Array.prototype.map.call(lis, function(l){ return l.dataset.k; }), ci = 0;
    if (!reduce) var ct = setInterval(function(){ if (!document.hidden) hot(ks[ci++ % ks.length]); }, 2400);
    lis.forEach(function(l){ l.addEventListener('click', function(){ clearInterval(ct); }); });
  }

  // live "Open now" badge: <span class="badge open-now" data-tz="America/New_York" data-hours='{"Mon":[8,19],...}' data-open="Open now · until {c}" data-closed="Closed · opens {d} {o}"><i></i><b></b></span>
  document.querySelectorAll('.open-now').forEach(function(el){
    try {
      var hrs = JSON.parse(el.dataset.hours), tz = el.dataset.tz, now = new Date();
      var parts = new Intl.DateTimeFormat('en-US', {weekday: 'short', hour: 'numeric', minute: 'numeric', hour12: false, timeZone: tz}).formatToParts(now);
      var g = function(t){ var p = parts.find(function(x){ return x.type === t; }); return p ? p.value : ''; };
      var day = g('weekday'), h = (+g('hour') % 24) + (+g('minute')) / 60, order = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];
      var fmt = function(x){ var hh = Math.floor(x), ap = hh >= 12 ? 'pm' : 'am', h12 = hh % 12 || 12, m = Math.round((x - hh) * 60); return h12 + (m ? ':' + (m < 10 ? '0' : '') + m : '') + ap; };
      var t = hrs[day], b = el.querySelector('b');
      if (t && h >= t[0] && h < t[1]) { el.classList.add('is-open'); b.textContent = el.dataset.open.replace('{c}', fmt(t[1])); }
      else {
        var i = order.indexOf(day), nd = null, k;
        for (k = 0; k < 8; k++) { var dd = order[(i + k) % 7], tt = hrs[dd]; if (tt && (k > 0 || h < tt[0])) { nd = [k === 0 ? (el.dataset.today || 'today') : (k === 1 ? (el.dataset.tomorrow || 'tomorrow') : dd), tt[0]]; break; } }
        el.classList.add('is-closed'); b.textContent = nd ? el.dataset.closed.replace('{d}', nd[0]).replace('{o}', fmt(nd[1])) : 'Closed';
      }
    } catch (e) {}
  });
})();
