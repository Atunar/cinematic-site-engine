/* ===== CINEMA LAYER JS ===== */
(function(){
  var fine = matchMedia('(pointer:fine)').matches, reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;
  // hero video: fall back to Ken Burns slides if it can't play; with reduced motion show the still slide instead
  document.querySelectorAll('.hero.cine video').forEach(function(v){
    var hero = v.closest('.hero');
    function fail(){ hero.classList.add('no-video'); }
    if (reduce){ v.removeAttribute('autoplay'); v.pause(); fail(); return; }
    v.addEventListener('error', fail, true);
    var p = v.play && v.play(); if (p && p.catch) p.catch(fail);
  });
  // scroll parallax for hero media, bleeds, closing images
  var layers = [].slice.call(document.querySelectorAll('.hero.cine .h-media,.bleed .b-img,.closing .c-img'));
  var heroIn = document.querySelector('.hero.cine .wrap');
  function par(){
    var vh = innerHeight;
    layers.forEach(function(el){
      var r = el.parentElement.getBoundingClientRect();
      if (r.bottom < -100 || r.top > vh + 100) return;
      var k = el.classList.contains('h-media') ? .18 : .1;
      var off = el.classList.contains('h-media') ? -r.top : (r.top + r.height / 2 - vh / 2);
      el.style.transform = 'translate3d(0,' + (off * k).toFixed(1) + 'px,0)';
    });
    if (heroIn){ var y = scrollY; heroIn.style.opacity = Math.max(0, 1 - y / (vh * .75)).toFixed(3); heroIn.style.transform = 'translate3d(0,' + (y * .12).toFixed(1) + 'px,0)'; }
  }
  if (!reduce){ addEventListener('scroll', par, {passive:true}); par(); }
  // line reveals: observe parent box
  document.querySelectorAll('.ln-wrap').forEach(function(el){
    var o = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ el.classList.add('in'); o.disconnect(); } }); }, {threshold:.2});
    o.observe(el);
  });
  // 3D tilt for service images / work frames (subtle)
  if (fine && !reduce) document.querySelectorAll('.work figure,.svc-row .s-img').forEach(function(c){
    c.style.transition = 'transform .25s ease-out';
    c.addEventListener('mousemove', function(e){ var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5; c.style.transform = 'perspective(1000px) rotateY(' + (x * 5) + 'deg) rotateX(' + (-y * 5) + 'deg)'; });
    c.addEventListener('mouseleave', function(){ c.style.transform = ''; });
  });
})();
