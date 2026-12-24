# Shared 5-page recipe for local service businesses (built on engine.py).
# A site's build.py defines a config dict C and calls build(C, __file__).
import os
import engine as E
from engine import btn, ARROW

I = {
 'shield': '<path d="M12 2l8 4v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10V6z"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'hand': '<path d="M7 11V5a2 2 0 0 1 4 0v5M11 10V4a2 2 0 0 1 4 0v6M15 10V6a2 2 0 0 1 4 0v8a7 7 0 0 1-7 7h-1a7 7 0 0 1-6-3.4L2.6 13a2 2 0 0 1 3.4-2z"/>',
 'mountain': '<path d="M3 20l6-11 4 6 3-4 5 9z"/>',
 'pin': '<path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 'tree': '<path d="M12 22v-6M7 16h10l-5-7 4 0-4-7-4 7h4z"/>',
 'truck': '<path d="M2 7h11v9H2zM13 10h5l3 3v3h-8z"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 'star': '<path d="M12 2l3 6.5 7 .9-5.1 4.8 1.3 7L12 17.8 5.8 21.2l1.3-7L2 9.4l7-.9z"/>',
}

CSS = '''
.light{color:#3d3a33}.light .lead{color:#5d584e}
.mono{border-radius:12px}
.stars{color:var(--acc);letter-spacing:3px;font-size:20px}
.tip{display:grid;grid-template-columns:auto 1fr;gap:24px;align-items:start;background:var(--ink2);border:1px solid rgba(255,255,255,.07);border-radius:var(--r);padding:34px}
.tip .ic{width:58px;height:58px;border-radius:16px;background:var(--acc);display:grid;place-items:center}.tip .ic svg{width:28px;height:28px;stroke:var(--on-acc);fill:none;stroke-width:2}
.tip h3{font-size:26px;margin-bottom:10px}.tip p{color:#c9c3b8}
@media (max-width:560px){.tip{grid-template-columns:1fr;padding:26px}}
.sig{overflow:hidden;background:linear-gradient(180deg,var(--ink) 0%,var(--ink2) 100%)}
.sig-grid{display:grid;grid-template-columns:1.2fr 1fr;gap:60px;align-items:center}
@media (max-width:900px){.sig-grid{grid-template-columns:1fr;gap:36px}}
.sig-card{background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08);border-radius:var(--r);padding:26px}
.sig-card svg{width:100%;height:auto;display:block}
.sig input[type=range]{width:100%;accent-color:var(--acc);margin-top:18px}
.sig .readout{display:flex;justify-content:space-between;gap:16px;margin-top:14px;font-family:Manrope;font-weight:800;color:#fff;font-size:20px}
.sig .readout small{display:block;font-family:Inter;font-weight:500;font-size:12px;color:var(--muted);letter-spacing:.08em;text-transform:uppercase}
.seg{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.seg button{font:600 14px Inter;padding:11px 18px;border-radius:999px;border:1px solid rgba(255,255,255,.18);background:transparent;color:#e8e3d8;cursor:pointer;transition:.25s}
.seg button.on,.seg button:hover{background:var(--acc);color:var(--on-acc);border-color:var(--acc)}
.calc-out{margin-top:26px;padding:24px;border-radius:16px;background:rgba(var(--acc-rgb),.12);border:1px solid rgba(var(--acc-rgb),.4)}
.calc-out b{font-family:Manrope;font-size:46px;color:var(--acc);line-height:1}
.calc-out p{color:#c9c3b8;margin-top:8px;font-size:15px}
.sig label.lab{display:block;margin-top:22px;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.hire{display:grid;grid-template-columns:1fr auto;gap:30px;align-items:center;border-radius:var(--r);padding:38px;background:linear-gradient(120deg,rgba(var(--acc-rgb),.18),rgba(255,255,255,.02));border:1px solid rgba(var(--acc-rgb),.45)}
.hire h3{font-size:30px}.hire p{color:#c9c3b8;margin-top:10px}
@media (max-width:700px){.hire{grid-template-columns:1fr;padding:28px}}
.motto{font-family:Manrope;font-weight:800;font-size:clamp(30px,5vw,64px);line-height:1.05;color:#fff;letter-spacing:-.02em}
.motto span{color:var(--acc)}
.cut .roots path{stroke:#c98f4e;stroke-width:5;fill:none;stroke-linecap:round}
'''


def head_row(eyebrow, h2, link=None, link_label='', dark=False, lead=''):
    l = f'<a href="{link}" class="btn {"btn-ghost" if dark else "btn-dark"} magnetic">{link_label} {ARROW}</a>' if link else ''
    ld = f'<p class="lead" style="margin-top:16px">{lead}</p>' if lead else ''
    return f'''<div style="display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap"><div><span class="eyebrow">{eyebrow}</span>
<h2 class="words" style="margin-top:18px;max-width:780px">{h2}</h2>{ld}</div>{l}</div>'''


def build(C, here_file):
    here = os.path.dirname(os.path.abspath(here_file))
    out = os.path.join(here, 'live')
    S = C['site']
    S['css'] = C['palette'] + CSS + C.get('css', '')
    S['js'] = C.get('js', '')
    E.setup(S, out)
    TT, TB = E.div('top'), E.div('bot')
    PHONE, TEL = S.get('phone'), S.get('tel')
    callb = f'<a href="tel:{TEL}" class="btn btn-ghost magnetic">Call {PHONE}</a>' if PHONE else ''
    MQ = E.marquee(C['marquee'])
    REV = C.get('reviews', [])
    name = S['name']
    ill = C.get('ill_note', f'Photos marked as illustrations are free stock placeholders until {C["short"]}’s own job photos are added.')
    rev_sec = (f'<section class="pad">{E.voices(REV, "What customers say")}<p class="src-note dark" style="text-align:center;margin-top:20px">{C.get("rev_note", "")}</p></section>' if REV else '')
    H = C['hero']
    # ---------- HOME
    it = C['intro']
    facts = ''.join(f'<div><b{" data-count=" + chr(34) + str(v) + chr(34) if c else ""}>{v}</b><small>{s}</small></div>' for v, s, c in it['facts'])
    home = cine_home(C, S, H, REV, callb) if not S.get('legacy') else E.hero(H['slides'], H['eyebrow'], H['h1'], H['lead'], btn(S['cta_label'], quote=True) + callb, H['badges'], H.get('extra', '')) + MQ + f'''
<section class="light pad" style="margin-top:-20px">{TT}<div class="wrap split">
<div class="rv"><span class="eyebrow">{it['eyebrow']}</span>
<h2 class="words" style="margin-top:18px">{it['h2']}</h2>
<p class="quote-big">{it['quote']}</p>
<p class="lead">{it['lead']}</p>
{('<div class="facts">' + facts + '</div>') if facts else ''}
<div style="margin-top:36px"><a href="about.html" class="btn btn-dark magnetic">About {C['short']} {ARROW}</a></div></div>
<div class="stack-img"><figure class="a img-rv"><img src="assets/{it['img_a'][0]}" alt="{it['img_a'][1]}"></figure>
<figure class="b img-rv" style="transition-delay:.25s"><img src="assets/{it['img_b'][0]}" alt="{it['img_b'][1]}"></figure>
<div class="tag rv"><b>{it['tag'][0]}</b>{it['tag'][1]}</div></div>
</div>{TB}</section>
{C['signature']}
<section class="pad" style="background:var(--ink2)"><div class="wrap">
{head_row('What we do', C['serv_h2'], 'services.html', 'All services', dark=True)}
{E.cards(C['cards'], C.get('card_cols', 4))}</div></section>
<section class="light pad">{TT}<div class="wrap">
{head_row('Our work', C['work_h2'], 'our-work.html', 'See our work', lead=C['work_lead'])}
{E.mosaic(C['mosaic'])}
<p class="src-note">{ill}</p></div></section>
<section class="light pad" style="padding-top:0"><div class="wrap">
<span class="eyebrow">How it works</span><h2 class="words" style="margin-top:18px">{C['steps_h2']}</h2>
{E.steps(C['steps'])}
</div>{TB}</section>
{rev_sec}
{C.get('home_extra', '')}
<section class="light pad">{TT}<div class="wrap area">
<div class="rv"><span class="eyebrow">Where we are</span><h2 class="words" style="margin-top:18px">{C['area_h2']}</h2>
<p class="lead" style="margin-top:18px">{C['area_lead']}</p>
{E.info_list(C['area_info'])}</div>
{E.map_embed(C['map_q'], 'Map of ' + name)}
</div></section>
{E.cta(C['cta_img'], C['cta'][0], C['cta'][1], C['cta'][2], btn(S['cta_label'], quote=True) + callb)}
'''
    E.page('index.html', f'{name} — {C["town"]}', C['desc'], home)
    # ---------- SERVICES
    sv = E.phero(C['svc_hero'][0], 'Services', 'Our services', C['svc_hero'][1], C['svc_hero'][2]) + MQ + f'''
<section class="light pad">{TT}<div class="wrap">{E.svc_blocks(C['svc'], S['cta_label'])}
<p class="src-note">{C['svc_note']}</p></div>{TB}</section>
<section class="pad"><div class="wrap"><span class="eyebrow">Why {C['short']}</span><h2 class="words" style="margin-top:18px">{C['why_h2']}</h2>
{E.values(C['why'])}</div></section>
{E.cta(C['cta_img2'], C.get('est', 'Free estimate'), 'Tell us about <span class="accent">the job.</span>', 'We’ll get back to you with a clear price.', btn(S['cta_label'], quote=True) + callb)}'''
    E.page('services.html', f'Services — {name}', C['desc'], sv)
    # ---------- OUR WORK
    gal = E.phero(C['gal_hero'][0], 'Our Work', 'Our work', C['gal_hero'][1], C['gal_hero'][2]) + f'''
<section class="light pad">{TT}<div class="wrap">
{E.gallery(C['gallery'], C['gal_filters'], C['gal_note'])}</div>{TB}</section>
{('<section class="pad">' + E.voices(REV, 'What customers say') + '</section>') if REV else C.get('gal_extra', '')}
{E.cta(C['cta_img'], 'Your job next?', 'Let’s get it <span class="accent">done right.</span>', C['cta'][2], btn(S['cta_label'], quote=True))}'''
    E.page('our-work.html', f'Our Work — {name}', C['desc'], gal)
    # ---------- ABOUT
    A = C['about']
    afacts = ''.join(f'<div><b>{v}</b><small>{s}</small></div>' for v, s in A['facts'])
    paras = ''.join(f'<p class="lead" style="margin-top:{20 if i == 0 else 16}px">{p}</p>' for i, p in enumerate(A['paras']))
    ab = E.phero(A['hero'][0], 'About', 'About us', A['hero'][1], A['hero'][2]) + MQ + f'''
<section class="light pad">{TT}<div class="wrap split">
<div class="stack-img"><figure class="a img-rv"><img src="assets/{A['img_a'][0]}" alt="{A['img_a'][1]}"></figure><figure class="b img-rv" style="transition-delay:.25s"><img src="assets/{A['img_b'][0]}" alt="{A['img_b'][1]}"></figure></div>
<div class="rv"><span class="eyebrow">Who we are</span><h2 class="words" style="margin-top:18px">{A['h2']}</h2>
{paras}
<div class="facts">{afacts}</div></div>
</div>{TB}</section>
<section class="pad"><div class="wrap"><span class="eyebrow">What we stand for</span><h2 class="words" style="margin-top:18px;max-width:800px">{A['values_h2']}</h2>
{E.values(A['values'])}</div></section>
{A.get('extra', '')}
{('<section class="pad" style="padding-top:0">' + E.voices(REV, 'What customers say') + '</section>') if REV else ''}
{E.cta(C['cta_img2'], 'Work with us', C['cta'][1], C.get('work_with', 'Call or send a request for a free estimate.'), btn(S['cta_label'], quote=True) + callb)}'''
    E.page('about.html', f'About — {name}', C['desc'], ab)
    # ---------- CONTACT
    ct = E.phero(C['ct_hero'], 'Contact', 'Contact', 'Let’s talk about <span class="accent">your job.</span>', 'Call or send a request and we’ll get back to you.', 'has-cards') + f'''
<section class="light pad" style="padding-top:0"><div class="wrap">
{E.contact_cards(C['ccards'])}
<div class="form-wrap" style="margin-top:100px">
<div class="rv"><span class="eyebrow">{C.get('est', 'Free estimate')}</span><h2 class="words" style="margin-top:18px">Tell us about <span class="accent">the job.</span></h2>
<p class="lead" style="margin-top:18px">{C['ct_lead']}</p>
{E.info_list(C['area_info'])}
<a href="#" class="btn btn-dark magnetic" data-quote style="margin-top:26px">Open the form {ARROW}</a></div>
<div class="rv contact-inline">{E.form('c')}</div></div>
<div style="margin-top:90px">{E.map_embed(C['map_q'], 'Map')}</div>
</div>{TB}</section>
{E.cta(C['cta_img'], C['cta'][0], C['cta'][1], C['cta'][2], btn(S['cta_label'], quote=True))}'''
    E.page('contact.html', f'Contact — {name}', C['desc'], ct)
    print('built', out)


def cine_home(C, S, H, REV, callb):
    """Cinematic default home: hero -> statement -> signature -> services -> image break -> work -> process -> review -> area -> closing."""
    it = C['intro']
    hero = E.hero(H['slides'], H['eyebrow'], H['h1'], H['lead'], btn(S['cta_label'], quote=True) + callb, H['badges'], H.get('extra', ''),
                  video=H.get('video'), poster=H.get('poster'), side=H.get('side', ''))
    st = C.get('statement') or (it['eyebrow'], it['quote'], ())
    statement = E.statement(*st)
    sh = C.get('serv_head', ('What we do', C['serv_h2'], ''))
    services = f'''<section class="svc-sec light pad"><div class="wrap"><div class="svc-head"><div><span class="eyebrow">{sh[0]}</span><h2 class="words" style="margin-top:20px">{sh[1]}</h2></div>
<p class="lead rv">{sh[2]}</p></div>{E.svc_list(C['cards'])}
<div class="row-ctas rv">{btn(S['cta_label'], quote=True)}<a href="services.html" class="btn btn-line magnetic">{C.get('serv_more', 'All services')} {ARROW}</a></div></div></section>'''
    bl = C.get('bleed')
    bleed = E.bleed(*bl) if bl else ''
    wk = C.get('work') or [(m[0], m[2]) for m in C['mosaic'][:4]]
    wh = C.get('work_head', ('Our work', C['work_h2'], C.get('work_lead', '')))
    work = f'''<section class="pad work-sec"><div class="wrap"><div class="svc-head" style="margin-bottom:0"><div><span class="eyebrow">{wh[0]}</span><h2 class="words" style="margin-top:20px">{wh[1]}</h2></div>
<p class="lead rv">{wh[2]}</p></div>{E.work(wk)}
<div style="margin-top:60px" class="rv"><a href="our-work.html" class="btn btn-ghost magnetic">{C.get('work_more', 'See our work')} {ARROW}</a></div></div></section>'''
    steps = f'''<section class="light pad" style="padding-top:40px"><div class="wrap"><span class="eyebrow">How it works</span><h2 class="words" style="margin-top:20px;max-width:900px">{C['steps_h2']}</h2>
{E.steps(C['steps'])}
<div class="row-ctas rv" style="margin-top:64px"><a href="#" class="btn btn-dark magnetic" data-quote>{S['cta_label']} {ARROW}</a>{('<a href="tel:' + S['tel'] + '" class="btn btn-line magnetic">Call ' + S['phone'] + '</a>') if S.get('phone') else ''}</div></div></section>'''
    rev = (f'<section class="pad" style="background:var(--ink2)">{E.voices(REV, C.get("rev_label", "In their words"))}</section>' if REV else '')
    area = f'''<section class="light pad"><div class="wrap area">
<div class="rv"><span class="eyebrow">Service area</span><h2 class="words" style="margin-top:20px">{C['area_h2']}</h2>
<p class="lead" style="margin-top:22px">{C['area_lead']}</p>
{E.info_list(C['area_info'])}</div>
{E.map_embed(C['map_q'], 'Map of ' + S['name'])}
</div></section>'''
    cl = C.get('closing') or (C['cta_img'], C['cta'][1], C['cta'][2])
    closing = E.closing(cl[0], cl[1], cl[2], btn(S['cta_label'], quote=True), C.get('phone_label', 'Or call the office'))
    return hero + statement + C['signature'] + services + bleed + work + steps + rev + C.get('home_extra', '') + area + closing


def cutaway(eyebrow, h2, lead, items, acc='#f2b01e', roots=False):
    """Septic cross-section signature (uses engine .cut JS/CSS). items: (key, title, text); keys among house, tank, baffle, field, roots."""
    rt = '''<g class="part roots" data-k="roots"><path d="M650 150c-10 40-40 80-70 115"/><path d="M650 150c20 50 40 90 30 135"/><path d="M650 150c-40 30-100 50-150 75"/><path d="M650 150c40 30 90 60 110 120"/>
<path d="M650 70v82" style="stroke-width:14px"/><circle cx="650" cy="60" r="44" fill="#56633a" stroke="none"/><circle cx="620" cy="75" r="28" fill="#6b7a45" stroke="none"/></g>''' if roots else ''
    lis = ''.join(f'<li data-k="{k}"{" class=" + chr(34) + "hot" + chr(34) if i == 0 else ""}><h4>{t}</h4><p>{p}</p></li>' for i, (k, t, p) in enumerate(items))
    return f'''<section class="cut-sec pad"><div class="wrap cut-grid">
<div class="cut rv"><svg viewBox="0 0 800 470" role="img" aria-label="Cross-section of a septic system">
<defs><pattern id="soil" width="18" height="18" patternUnits="userSpaceOnUse"><rect width="18" height="18" fill="#3a2c1e"/><circle cx="4" cy="5" r="1.3" fill="#53412c"/><circle cx="13" cy="12" r="1.1" fill="#4a3926"/></pattern>
<pattern id="grav" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#6b6760"/><circle cx="4" cy="4" r="3" fill="#8d877d"/><circle cx="11" cy="10" r="2.6" fill="#a19a8e"/></pattern></defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1a15"/><stop offset="1" stop-color="#2a251d"/></linearGradient><rect x="0" y="0" width="800" height="470" fill="url(#sky)"/>
<g class="part" data-k="soil"><rect x="0" y="150" width="800" height="320" fill="url(#soil)"/><path d="M0 150h800" stroke="#55663a" stroke-width="8"/></g>
<g class="part" data-k="house"><path d="M40 150V80l75-50 75 50v70z" fill="#2c2922" stroke="{acc}" stroke-width="3"/><rect x="95" y="105" width="38" height="45" fill="#1b1914" stroke="{acc}" stroke-width="2"/><path d="M150 140v60h120" fill="none" stroke="#c9c2b4" stroke-width="10" stroke-linecap="round"/></g>
<g class="part" data-k="tank"><rect x="270" y="170" width="230" height="140" rx="18" fill="#8f8a80" stroke="#d6d0c4" stroke-width="3"/><rect x="282" y="190" width="206" height="108" rx="10" fill="#2f4a5a"/><rect x="300" y="150" width="34" height="22" fill="#6b7a45"/><rect x="430" y="150" width="34" height="22" fill="#6b7a45"/><path d="M282 214h206" stroke="#4f7286" stroke-width="2" stroke-dasharray="6 6"/><rect x="282" y="270" width="135" height="28" fill="#4b3b2a" opacity=".85"/></g>
<g class="part" data-k="baffle"><rect x="412" y="182" width="10" height="100" fill="{acc}"/><path d="M488 205h40v40" fill="none" stroke="#c9c2b4" stroke-width="10"/></g>
<g class="part" data-k="field"><rect x="540" y="250" width="240" height="70" fill="url(#grav)" stroke="#a19a8e"/><path d="M528 245v20h252M560 285h220" fill="none" stroke="#e8e2d6" stroke-width="7" stroke-dasharray="14 6"/></g>
{rt}
<path class="flow" d="M150 200v0h120M300 230h170M500 220h28v40h250" fill="none" stroke="#5fb6ff" stroke-width="4" opacity=".8"/>
<text x="115" y="22" fill="#efe9de" font-family="Inter" font-size="17" font-weight="700" letter-spacing="2.5" text-anchor="middle">HOUSE</text><text x="385" y="340" fill="#efe9de" font-family="Inter" font-size="17" font-weight="700" letter-spacing="2.5" text-anchor="middle">SEPTIC TANK</text><text x="660" y="345" fill="#efe9de" font-family="Inter" font-size="17" font-weight="700" letter-spacing="2.5" text-anchor="middle">DRAIN FIELD</text>
</svg></div>
<div><span class="eyebrow">{eyebrow}</span>
<h2 class="words" style="margin-top:18px">{h2}</h2>
<p class="lead" style="margin-top:18px">{lead}</p>
<ul class="cut-list">{lis}</ul></div></div></section>'''
