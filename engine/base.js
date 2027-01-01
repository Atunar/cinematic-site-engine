(function(){
  var fine = matchMedia('(pointer:fine)').matches;
  var reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;

  // progress bar + header state
  var bar = document.getElementById('progress'), head = document.querySelector('header.site');
  function onScroll(){
    var h = document.documentElement, max = h.scrollHeight - h.clientHeight;
    if (bar) bar.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + '%';
    if (head) head.classList.toggle('scrolled', h.scrollTop > 40);
  }
  addEventListener('scroll', onScroll, {passive:true}); onScroll();

  // overlays (mobile menu, quote dialog, lightbox): focus moves in when one opens, Tab and
  // Shift+Tab stay inside it, Escape closes it, and focus goes back to whatever opened it
  var FOC = 'a[href],button:not([disabled]),input:not([disabled]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"])';
  var layer = null; // {parts: [elements whose focusables form the loop], hide: fn, back: element}
  function focusables(parts){
    var out = [];
    parts.forEach(function(p){
      if (p.matches(FOC)) out.push(p);
      Array.prototype.push.apply(out, p.querySelectorAll(FOC));
    });
    return out.filter(function(el){ return el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden'; });
  }
  function openLayer(parts, hide, first){
    if (layer) closeLayer(false);
    layer = {parts: parts, hide: hide, back: document.activeElement};
    var f = first || focusables(parts)[0];
    if (f) f.focus();
  }
  function closeLayer(restore){
    if (!layer) return;
    var l = layer; layer = null; l.hide();
    if (restore !== false && l.back && l.back.focus && document.body.contains(l.back)) l.back.focus();
  }
  addEventListener('keydown', function(e){
    if (!layer) return;
    if (e.key === 'Escape'){ e.preventDefault(); closeLayer(); return; }
    if (e.key !== 'Tab') return;
    var f = focusables(layer.parts), a = document.activeElement, k = f.indexOf(a);
    if (!f.length){ e.preventDefault(); return; }
    if (e.shiftKey && k <= 0){ e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && (k === -1 || k === f.length - 1)){ e.preventDefault(); f[0].focus(); }
  });

  // burger
  var burger = document.querySelector('.burger'), drawer = document.querySelector('.drawer');
  function hideMenu(){ document.body.classList.remove('menu-open'); if (burger) burger.setAttribute('aria-expanded', 'false'); }
  if (burger) burger.addEventListener('click', function(){
    if (document.body.classList.contains('menu-open')){ closeLayer(); hideMenu(); return; }
    document.body.classList.add('menu-open');
    burger.setAttribute('aria-expanded', 'true');
    if (drawer) openLayer([burger, drawer], hideMenu, drawer.querySelector(FOC));
  });
  document.querySelectorAll('.drawer a').forEach(function(a){a.addEventListener('click',function(){
    // a page link navigates away, so focus stays put; the drawer's quote link hands focus back to
    // the burger first, so closing the quote dialog later doesn't drop focus on a hidden link
    if (layer && layer.hide === hideMenu) closeLayer(a.hasAttribute('data-quote'));
    hideMenu();
  })});

  // word-by-word split
  document.querySelectorAll('.words').forEach(function(el){
    var i = 0;
    (function walk(node){
      Array.prototype.slice.call(node.childNodes).forEach(function(n){
        if (n.nodeType === 3){
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function(t){
            if (!t) return;
            if (/^\s+$/.test(t)){ frag.appendChild(document.createTextNode(' ')); return; }
            var w = document.createElement('span'); w.className = 'w';
            var s = document.createElement('span'); s.textContent = t;
            s.style.transitionDelay = (0.06 * i++) + 's';
            w.appendChild(s); frag.appendChild(w);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1) walk(n);
      });
    })(el);
  });

  // reveal observer
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
  }, {threshold:.18, rootMargin:'0px 0px -6% 0px'});
  document.querySelectorAll('.rv,.img-rv,.words,.layers-sec').forEach(function(el){ io.observe(el); });
  document.querySelectorAll('.hero .words').forEach(function(el){ setTimeout(function(){el.classList.add('in')}, 250); });

  // count-up: data-count="10+" or "24/7" counts the leading number and keeps the rest as written;
  // data-suffix="k" is appended. Values that don't start with a number are left alone.
  var co = new IntersectionObserver(function(es){
    es.forEach(function(e){
      if (!e.isIntersecting) return; co.unobserve(e.target);
      var el = e.target, m = /^(\d+)(.*)$/.exec(String(el.dataset.count).trim());
      if (!m) return;
      var end = parseInt(m[1], 10), tail = m[2] + (el.dataset.suffix || ''), dur = 1600, t0 = null;
      if (reduce){ el.textContent = end + tail; return; }
      function step(t){ if(!t0) t0 = t; var p = Math.min((t - t0) / dur, 1); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))) + tail; if (p < 1) requestAnimationFrame(step); }
      requestAnimationFrame(step);
    });
  }, {threshold:.6});
  document.querySelectorAll('[data-count]').forEach(function(el){ co.observe(el); });

  // 3D tilt with glare
  if (fine && !reduce) document.querySelectorAll('[data-tilt]').forEach(function(c){
    c.addEventListener('mousemove', function(e){
      var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      c.style.transform = 'perspective(900px) rotateY(' + ((x - .5) * 10) + 'deg) rotateX(' + ((.5 - y) * 10) + 'deg)';
      c.style.setProperty('--gx', x * 100 + '%'); c.style.setProperty('--gy', y * 100 + '%');
    });
    c.addEventListener('mouseleave', function(){ c.style.transform = ''; });
  });

  // magnetic buttons
  if (fine && !reduce) document.querySelectorAll('.magnetic').forEach(function(b){
    b.addEventListener('mousemove', function(e){
      var r = b.getBoundingClientRect();
      b.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * .25) + 'px,' + ((e.clientY - r.top - r.height / 2) * .35) + 'px)';
    });
    b.addEventListener('mouseleave', function(){ b.style.transform = ''; });
  });

  // roof layers: hover link + mouse depth
  var stack = document.querySelector('.roof-stack');
  document.querySelectorAll('.layer-list li').forEach(function(li){
    function on(){ document.querySelectorAll('.layer,.layer-list li').forEach(function(x){x.classList.remove('hot')}); li.classList.add('hot'); var l = document.querySelector('.layer[data-l="' + li.dataset.l + '"]'); if (l) l.classList.add('hot'); }
    li.addEventListener('mouseenter', on); li.addEventListener('click', on);
  });
  if (stack && fine && !reduce){
    var sec = document.querySelector('.layers-sec');
    sec.addEventListener('mousemove', function(e){
      var r = sec.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      stack.style.transform = 'rotateX(' + (58 - y * 12) + 'deg) rotateZ(' + (-38 + x * 16) + 'deg)';
    });
  }

  // parallax on [data-speed]
  var par = document.querySelectorAll('[data-speed]');
  if (par.length && !reduce) addEventListener('scroll', function(){
    par.forEach(function(el){ var r = el.getBoundingClientRect(); el.style.transform = 'translateY(' + ((r.top + r.height / 2 - innerHeight / 2) * parseFloat(el.dataset.speed)) + 'px) scale(1.1)'; });
  }, {passive:true});

  // lightbox
  var lb = document.querySelector('.lightbox');
  if (lb){
    var img = lb.querySelector('img'), lbx = lb.querySelector('button'), lbName = lb.getAttribute('aria-label') || '';
    function hideLb(){ lb.classList.remove('open'); }
    document.querySelectorAll('[data-lb]').forEach(function(a){
      a.addEventListener('click', function(e){
        e.preventDefault();
        var th = a.querySelector('img'), alt = a.dataset.alt || (th ? th.alt : '');
        img.src = a.getAttribute('href'); img.alt = alt;
        lb.setAttribute('aria-label', alt || lbName);
        lb.classList.add('open');
        openLayer([lb], hideLb, lbx);
      });
    });
    lb.addEventListener('click', function(e){ if (e.target !== img) closeLayer(); });
  }

  // gallery filters
  document.querySelectorAll('.filters button').forEach(function(b){
    b.addEventListener('click', function(){
      document.querySelectorAll('.filters button').forEach(function(x){x.classList.remove('on')}); b.classList.add('on');
      var f = b.dataset.f;
      document.querySelectorAll('.g-grid a').forEach(function(a){ a.classList.toggle('hide', f !== 'all' && a.dataset.cat.indexOf(f) < 0); });
    });
  });

  // quote modal
  var modal = document.getElementById('quote-modal');
  document.querySelectorAll('[data-quote]').forEach(function(b){
    b.addEventListener('click', function(e){
      e.preventDefault();
      // from the mobile menu: close it first so focus returns to the burger, not a hidden link
      if (document.body.classList.contains('menu-open')){ if (layer && layer.hide === hideMenu) closeLayer(); hideMenu(); }
      if (!modal) return;
      modal.classList.add('open');
      openLayer([modal], function(){ modal.classList.remove('open'); });
    });
  });
  if (modal){
    modal.addEventListener('click', function(e){ if (e.target === modal || e.target.classList.contains('x')) closeLayer(); });
  }

  // forms: no submission, just a thank-you message
  document.querySelectorAll('form.quote').forEach(function(f){
    f.addEventListener('submit', function(e){ e.preventDefault(); f.parentNode.classList.add('sent'); });
  });

  // year
  document.querySelectorAll('.yr').forEach(function(y){ y.textContent = new Date().getFullYear(); });
})();

/* clipped reveal images report no visible area, so watch their parent box instead */
(function(){document.querySelectorAll('.img-rv,.rev,.reveal-img').forEach(function(el){if(!el.parentElement)return;var p=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){el.classList.add('in');p.disconnect()}})},{threshold:0.05});p.observe(el.parentElement)})})();
