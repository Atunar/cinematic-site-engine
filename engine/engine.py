# Cinematic static-site engine: a small Python design system that renders multi-page business sites.
# A site's build.py imports this, calls setup(SITE) and then page()/section helpers.
import os, shutil, json
from html import escape
HERE = os.path.dirname(os.path.abspath(__file__))
S = {}
OUT = None
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
FBI = '<svg viewBox="0 0 24 24"><path d="M14 8V6.2c0-.8.2-1.2 1.3-1.2H17V2h-2.6C11.6 2 10.6 3.4 10.6 5.8V8H8.5v3h2.1v11H14V11h2.6l.4-3z"/></svg>'
IGI = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="#fff"/></svg>'
PH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>'

T = {
 'en': {'home': 'Home', 'nav': 'Navigation', 'contact': 'Contact', 'call': 'Call', 'close': 'Close', 'menu': 'Menu', 'scroll': 'Scroll', 'filter': 'Filter', 'all': 'All', 'send': 'Send my request', 'thanks': 'Thank you, that\'s received.', 'preview_form': 'This is a preview: the form doesn\'t send anything yet.', 'by': 'Built with cinematic-site-engine', 'follow': 'Follow', 'reviews': 'Reviews', 'show_review': 'Show review {n} of {total}', 'photo': 'Photo'},
 'fr': {'home': 'Accueil', 'nav': 'Navigation', 'contact': 'Contact', 'call': 'Appeler', 'close': 'Fermer', 'menu': 'Menu', 'scroll': 'Défiler', 'filter': 'Filtrer', 'all': 'Tout', 'send': 'Envoyer ma demande', 'thanks': 'Merci, c\'est bien reçu.', 'preview_form': 'Ceci est un aperçu : le formulaire n\'envoie encore rien.', 'by': 'Built with cinematic-site-engine', 'follow': 'Suivre', 'reviews': 'Avis', 'show_review': 'Afficher l\'avis {n} sur {total}', 'photo': 'Photo'},
 'es': {'home': 'Inicio', 'nav': 'Navegación', 'contact': 'Contacto', 'call': 'Llamar', 'close': 'Cerrar', 'menu': 'Menú', 'scroll': 'Desplazar', 'filter': 'Filtrar', 'all': 'Todo', 'send': 'Enviar solicitud', 'thanks': 'Gracias, recibido.', 'preview_form': 'Esta es una vista previa: el formulario no envía nada aún.', 'by': 'Built with cinematic-site-engine', 'follow': 'Seguir', 'reviews': 'Reseñas', 'show_review': 'Mostrar reseña {n} de {total}', 'photo': 'Foto'},
}


def t(k):
    return T[S['lang']][k]


def setup(site, out):
    global OUT
    S.clear(); S.update(site)
    OUT = out
    os.makedirs(OUT, exist_ok=True)
    css = open(os.path.join(HERE, 'base.css')).read() + '\n' + open(os.path.join(HERE, 'extra.css')).read() + '\n' + open(os.path.join(HERE, 'cinema.css')).read() + '\n' + site.get('css', '')
    open(os.path.join(OUT, 'style.css'), 'w').write(css)
    js = open(os.path.join(HERE, 'base.js')).read() + '\n' + open(os.path.join(HERE, 'extra.js')).read() + '\n' + open(os.path.join(HERE, 'cinema.js')).read() + '\n' + site.get('js', '')
    open(os.path.join(OUT, 'main.js'), 'w').write(js)


def brand(foot=False):
    logo = S.get('logo')
    mark = f'<img src="assets/{logo}" alt="{S["name"]}">' if logo else f'<span class="mono">{S["mono"]}</span>'
    return f'<a class="brand" href="index.html">{mark}<span><b>{S["brand_b"]}</b><small>{S["brand_small"]}</small></span></a>'


def field(idp, f):
    kind, key, label = f[0], f[1], f[2]
    full = ' class="full"' if (len(f) > 4 and f[4]) or kind in ('select', 'textarea') else ''
    if kind == 'select':
        opts = ''.join(f'<option>{o}</option>' for o in f[3])
        inner = f'<select id="{idp}{key}">{opts}</select>'
    elif kind == 'textarea':
        inner = f'<textarea id="{idp}{key}" placeholder="{f[3]}"></textarea>'
    else:
        ac = {'n': 'name', 'p': 'tel', 'e': 'email'}.get(key, 'off')
        inner = f'<input id="{idp}{key}" type="{kind}" autocomplete="{ac}"' + (f' placeholder="{f[3]}"' if len(f) > 3 and f[3] else '') + '>'
    return f'<div{full}><label for="{idp}{key}">{label}</label>{inner}</div>'


def form(idp):
    fields = ''.join(field(idp, f) for f in S['form_fields'])
    alt = S.get('form_alt', '')
    return f'''<div class="form-host"><form class="quote" novalidate>{fields}
<div class="full"><button class="btn btn-dark magnetic" type="submit">{S.get('send_label', t('send'))} {ARROW}</button></div>
</form><div class="thanks"><h3>{t('thanks')}</h3><p>{t('preview_form')} {alt}</p></div></div>'''


def socials():
    out = ''
    if S.get('fb'):
        out += f'<a class="fb" href="{S["fb"]}" target="_blank" rel="noopener" aria-label="Facebook">{FBI}</a>'
    if S.get('ig'):
        out += f'<a class="fb" href="{S["ig"]}" target="_blank" rel="noopener" aria-label="Instagram">{IGI}</a>'
    return out


def page(fn, title, desc, body):
    nav = S['nav']
    links = ''.join(f'<li><a href="{h}"{" class=\\\"active\\\"" if h == fn else ""}>{tx}</a></li>' for h, tx in nav)
    dlinks = ''.join(f'<a href="{h}">{tx}</a>' for h, tx in nav)
    tel = f'<a class="tel" href="tel:{S["tel"]}">{PH}<span>{S["phone"]}</span></a>' if S.get('phone') else ''
    dinfo = f'{S["drawer_label"]}<br><a href="tel:{S["tel"]}">{S["phone"]}</a>' if S.get('phone') else f'{S["drawer_label"]}<br><a href="mailto:{S["email"]}">{S["email"]}</a>'
    fcontact = ''
    if S.get('phone'):
        fcontact += f'<li><a href="tel:{S["tel"]}">{S["phone"]}</a></li>'
    if S.get('email'):
        fcontact += f'<li><a href="mailto:{S["email"]}" style="word-break:break-all">{S["email"]}</a></li>'
    if S.get('address'):
        fcontact += f'<li>{S["address"]}</li>'
    if S.get('hours'):
        fcontact += f'<li>{S["hours"]}</li>'
    if S.get('fb'):
        fcontact += f'<li><a href="{S["fb"]}" target="_blank" rel="noopener">Facebook</a></li>'
    if S.get('ig'):
        fcontact += f'<li><a href="{S["ig"]}" target="_blank" rel="noopener">Instagram</a></li>'
    fserv = ''.join(f'<li><a href="{h}">{tx}</a></li>' for h, tx in S['footer_links'])
    html = f'''<!doctype html><html lang="{S['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="icon" href="assets/{S.get('favicon', S.get('logo') or 'favicon.png')}"><link rel="stylesheet" href="style.css?v={S.get('v', 1)}"></head><body class="{S.get('body_cls', '')}{' legacy' if S.get('legacy') else ''}">
<div id="progress"></div><div class="grain" aria-hidden="true"></div>
<header class="site"><div class="wrap nav">
{brand()}
<ul class="menu">{links}</ul>
<div class="nav-cta">{tel}{socials()}
<a href="#" class="btn btn-acc btn-sm magnetic" data-quote>{S['cta_label']}</a>
<button type="button" class="burger" aria-label="{t('menu')}" aria-expanded="false" aria-controls="drawer"><span></span><span></span><span></span></button></div>
</div></header>
<nav class="drawer" id="drawer" aria-label="{t('menu')}">{dlinks}<a href="#" data-quote style="color:var(--acc)">{S['cta_label']}</a><div class="d-info">{dinfo}</div></nav>
<main>{body}</main>
<footer class="site"><div class="wrap">
<div class="f-grid">
<div>{brand(True)}
<p style="margin-top:20px;max-width:320px">{S['footer_blurb']}</p></div>
<div><h5>{t('nav')}</h5><ul>{links}</ul></div>
<div><h5>{S['footer_links_title']}</h5><ul>{fserv}</ul></div>
<div><h5>{t('contact')}</h5><ul>{fcontact}</ul></div>
</div>
<div class="f-big">{S['footer_big']}</div>
<div class="f-bot"><span>© <span class="yr"></span> {S['name']}</span><span>{S.get('credit', t('by'))}</span></div>
</div></footer>
<div class="modal" id="quote-modal" role="dialog" aria-modal="true" aria-label="{S['cta_label']}"><div class="box"><button type="button" class="x" aria-label="{t('close')}">×</button>
<h3>{S['modal_h']}</h3><p class="sub">{S['modal_sub']}</p>{form('m')}</div></div>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="{t('photo')}"><button type="button" aria-label="{t('close')}">×</button><img alt=""></div>
<script src="main.js?v={S.get('v', 1)}"></script></body></html>'''
    open(os.path.join(OUT, fn), 'w').write(html)
    dup_check(fn, body)


def dup_check(fn, body):
    """Warn when the same photo is shown more than once on a page (lightbox hrefs don't count)."""
    import re, collections
    uses = re.findall(r'(?:src="|url\()assets/([^"\)\s]+\.(?:jpe?g|png|webp))', body)
    c = collections.Counter(uses)
    d = {k: v for k, v in c.items() if v > 1}
    if d:
        print(f'WARNING {fn}: repeated photos {d}')


def tear(pos, color='var(--ink)'):
    if not S.get('legacy'):
        return ''
    if pos == 'top':
        return f'<svg class="tear-top" viewBox="0 0 1440 40" preserveAspectRatio="none"><path fill="{color}" d="M0 0h1440v14l-40 9-55-12-70 15-48-8-62 13-80-11-44 7-66-10-50 14-77-9-58 8-60-12-48 10-73-6-52 11-66-12-45 9-70-8-54 13-62-10-43 6-66-11-52 12-60-7-48 9-54-12-40 6V0z"/></svg>'
    return f'<svg class="tear-bot" viewBox="0 0 1440 40" preserveAspectRatio="none"><path fill="{color}" d="M0 40h1440V22l-50-10-62 12-48-8-70 13-55-11-80 9-44-6-66 12-50-14-77 10-58-8-60 13-48-11-73 8-52-12-66 11-45-8-70 10-54-13-62 9-43-6-66 12-52-11-60 9-48-10-54 12-40-7v18z"/></svg>'


def wave(pos, color='var(--ink)'):
    if not S.get('legacy'):
        return ''
    if pos == 'top':
        return f'<svg class="tear-top" viewBox="0 0 1440 40" preserveAspectRatio="none"><path fill="{color}" d="M0 0h1440v18c-120 14-240 20-360 12S840 6 720 10 480 34 360 34 120 22 0 14z"/></svg>'
    return f'<svg class="tear-bot" viewBox="0 0 1440 40" preserveAspectRatio="none"><path fill="{color}" d="M0 40h1440V22c-120-14-240-20-360-12S840 34 720 30 480 6 360 6 120 18 0 26z"/></svg>'


def div(pos):
    return wave(pos) if S.get('divider') == 'wave' else tear(pos)


def hero(slides, eyebrow, h1, lead, ctas, badges, extra='', video=None, poster=None, side=''):
    """Full-viewport cinematic hero. video: mp4 in assets (muted loop, poster on phones); slides: Ken Burns fallback."""
    if S.get('legacy'):
        sl = ''.join(f'<div style="background-image:url(assets/{s})"></div>' for s in slides[:3])
        bd = ''.join(f'<span class="badge"><i></i>{b}</span>' for b in badges)
        return f'''<section class="hero" data-depth><div class="slides">{sl}</div>
<div class="wrap"><span class="eyebrow">{eyebrow}</span>
<h1 class="words">{h1}</h1>
<p class="lead">{lead}</p>
<div class="ctas">{ctas}</div>
<div class="badges">{bd}</div>{extra}
</div><div class="scroll-cue">{t('scroll')}</div></section>'''
    video = video or S.get('hero_video')
    poster = poster or S.get('hero_poster') or (slides[0] if slides else '')
    sl = ''.join(f'<div style="background-image:url(assets/{s})"></div>' for s in slides[:3])
    wb = video.rsplit('.', 1)[0] + '.webm' if video else ''
    webm = f'<source src="assets/{wb}" type="video/webm">' if video and os.path.exists(os.path.join(OUT, 'assets', wb)) or (video and os.path.exists(os.path.join(os.path.dirname(OUT), 'assets', wb))) else ''
    vid = f'<video autoplay muted loop playsinline preload="metadata" poster="assets/{poster}" aria-hidden="true">{webm}<source src="assets/{video}" type="video/mp4"></video>' if video else ''
    meta = ''.join(f'<span>{b}</span>' for b in badges)
    return f'''<section class="hero cine{'' if video else ' no-video'}"><div class="h-media">{vid}<div class="slides">{sl}</div></div>
<div class="h-tone"></div><div class="h-grade"></div><div class="h-vig"></div>
<div class="wrap"><span class="kicker">{eyebrow}</span>
<h1 class="words">{h1}</h1>
<p class="lead">{lead}</p>
<div class="ctas">{ctas}</div>
<div class="h-meta"><div class="h-chips">{extra}{meta}</div>{('<div class="h-side">' + side + '</div>') if side else ''}</div>
</div></section>'''


def statement(label, text, foot=(), aside=''):
    """Large editorial statement. foot: (title, text) x3"""
    f = ''.join(f'<div class="rv" style="transition-delay:{i*.1}s"><h4>{h}</h4><p>{p}</p></div>' for i, (h, p) in enumerate(foot))
    return f'''<section class="light statement"><div class="wrap"><div class="st-grid"><div class="st-side rv"><span class="st-lab">{label}</span>{('<p class="st-aside">' + aside + '</p>') if aside else ''}</div>
<p class="st-text words">{text}</p></div>{('<div class="st-foot">' + f + '</div>') if f else ''}</div></section>'''


def bleed(img, h2, cap=''):
    return f'''<section class="bleed"><div class="b-img" style="background-image:url(assets/{img})"></div>
<div class="wrap"><h2 class="words">{h2}</h2>{('<p class="b-cap rv">' + cap + '</p>') if cap else ''}</div></section>'''


def svc_list(items):
    """items: (href, title, img, desc)"""
    return '<div class="svc-list">' + ''.join(f'''<div class="svc-row rv"><span class="n">0{i+1}</span><h3>{tt}</h3><p>{d}</p>
<div class="s-img"><img src="assets/{img}" alt="{tt}" loading="lazy"></div><a class="go" href="{h}" aria-label="{tt}"></a></div>''' for i, (h, tt, img, d) in enumerate(items)) + '</div>'


def work(items):
    """items: up to 4 (img, caption)"""
    return '<div class="work">' + ''.join(f'<figure class="w{i+1} img-rv"><img src="assets/{im}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure>' for i, (im, cap) in enumerate(items[:4])) + '</div>'


def closing(img, h2, lead, buttons, phone_label=''):
    ph = f'<a class="c-phone" href="tel:{S["tel"]}"><small>{phone_label}</small>{S["phone"]}</a>' if S.get('phone') and phone_label else ''
    return f'''<section class="closing"><div class="c-img" style="background-image:url(assets/{img})"></div><div class="wrap">
<h2 class="words">{h2}</h2><p class="lead rv">{lead}</p><div class="ctas rv">{buttons}</div>{ph}</div></section>'''


def btn(label, href='#', kind='acc', quote=False, ext=False):
    q = ' data-quote' if quote else ''
    e = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a href="{href}" class="btn btn-{kind} magnetic"{q}{e}>{label} {ARROW}</a>'


def marquee(words):
    if not S.get('legacy'):
        return ''
    mq = ''.join(f'<span>{w}</span>' for w in words) * 2
    return f'<div class="marquee" aria-hidden="true"><div class="track">{mq}</div></div>'


def phero(img, crumb, eyebrow, h1, lead, cls=''):
    return f'''<section class="phero {cls}" data-depth><div class="bg" style="background-image:url(assets/{img})"></div><div class="wrap">
<div class="crumb"><a href="index.html">{t('home')}</a> &nbsp;/&nbsp; {crumb}</div><span class="eyebrow">{eyebrow}</span>
<h1 class="words" style="margin-top:18px">{h1}</h1><p class="lead">{lead}</p></div></section>'''


def cta(bgimg, eyebrow, h2, lead, buttons):
    if not S.get('legacy'):
        return f'''<section class="closing"><div class="c-img" style="background-image:url(assets/{bgimg})"></div><div class="wrap">
<span class="eyebrow" style="display:block;margin-bottom:24px">{eyebrow}</span><h2 class="words">{h2}</h2><p class="lead rv">{lead}</p><div class="ctas rv">{buttons}</div></div></section>'''
    return f'''<section class="cta-band"><div class="bg" style="background-image:url(assets/{bgimg})" data-speed="0.12"></div><div class="wrap">
<span class="eyebrow">{eyebrow}</span><h2 class="words">{h2}</h2>
<p class="lead" style="margin:0 auto">{lead}</p>
<div class="ctas">{buttons}</div></div></section>'''


def cards(items, cols=4):
    """items: (href, title, img, desc)"""
    c = ''.join(f'''<a class="card rv" data-tilt href="{h}" style="transition-delay:{i*.08}s"><img src="assets/{img}" alt="{tt}" loading="lazy"><span class="glare"></span>
<span class="arrow"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>
<div class="c-body"><span class="num">0{i+1}</span><h3>{tt}</h3><p>{d}</p></div></a>''' for i, (h, tt, img, d) in enumerate(items))
    return f'<div class="cards cols{cols}">{c}</div>'


def mosaic(items):
    """items: up to 5 (img, alt, caption)"""
    return '<div class="mosaic">' + ''.join(f'<a class="m{i+1} img-rv" href="assets/{im}" data-lb style="transition-delay:{i*.08}s"><img src="assets/{im}" alt="{alt}" loading="lazy"><span class="cap">{cap}</span></a>' for i, (im, alt, cap) in enumerate(items[:5])) + '</div>'


def steps(items):
    return '<div class="steps">' + ''.join(f'<div class="step rv" style="transition-delay:{i*.08}s"><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(items)) + '</div>'


def values(items):
    """items: (svgpath, title, text)"""
    return '<div class="values">' + ''.join(f'<div class="value rv" data-tilt style="transition-delay:{i*.08}s"><span class="glare"></span><div class="ic"><svg viewBox="0 0 24 24">{ic}</svg></div><h3>{h}</h3><p>{p}</p></div>' for i, (ic, h, p) in enumerate(items)) + '</div>'


def voices(items, eyebrow, light=False):
    """items: (quote, who, src). Slider if >1."""
    slides = ''.join(f'<div class="v-slide{" on" if i == 0 else ""}"><blockquote>“{q}”</blockquote><cite><b>{w}</b> — {s}</cite></div>' for i, (q, w, s) in enumerate(items))
    n = len(items)
    # dots get a spoken label in the site's language ("Show review 2 of 3") instead of a bare number,
    # and type="button" so a slider placed inside a <form> never submits it
    dots = ''.join(f'<button type="button" class="{"on" if i == 0 else ""}" aria-label="{escape(t("show_review").format(n=i+1, total=n))}" aria-current="{"true" if i == 0 else "false"}"></button>' for i in range(n)) if n > 1 else ''
    group = f' role="group" aria-label="{escape(t("reviews"))}"' if dots else ''
    return f'<div class="wrap voice rv{" vlight" if light else ""}"><span class="eyebrow">{eyebrow}</span><div class="v-track">{slides}</div><div class="v-dots"{group}>{dots}</div></div>'


def svc_blocks(items, quote_label):
    """items: (id, eyebrow, img, h, p, checks)"""
    return ''.join(f'''<div class="svc{' rev' if i % 2 else ''}" id="{k}"><div class="svc-img img-rv"><img src="assets/{img}" alt="{eb}" loading="lazy"></div>
<div class="rv"><span class="eyebrow">0{i+1} — {eb}</span><h2>{h}</h2><p class="lead">{p}</p><ul class="checks">{''.join(f'<li>{c}</li>' for c in cl)}</ul>
<div style="margin-top:30px"><a href="#" class="btn btn-dark magnetic" data-quote>{quote_label} {ARROW}</a></div></div></div>''' for i, (k, eb, img, h, p, cl) in enumerate(items))


def gallery(items, filters, note):
    """items: (img, cat, label, is_placeholder)"""
    gi = ''.join(f'<a href="assets/{f}" data-lb data-cat="{c}" class="rv"><img src="assets/{f}" alt="{l}" loading="lazy"><span class="lbl{" ph" if ph else ""}">{l}</span></a>' for f, c, l, ph in items)
    fb = f'<button class="on" data-f="all">{t("all")}</button>' + ''.join(f'<button data-f="{k}">{v}</button>' for k, v in filters)
    return f'<span class="eyebrow">{t("filter")}</span><div class="filters">{fb}</div><div class="g-grid">{gi}</div><p class="src-note">{note}</p>'


def contact_cards(items):
    """items: (label, value_html, href or None)"""
    out = ''
    for i, (lab, val, href) in enumerate(items):
        tag = 'a' if href else 'div'
        h = f' href="{href}"' + (' target="_blank" rel="noopener"' if href and href.startswith('http') else '') if href else ''
        out += f'<{tag} class="c-card rv"{h} style="transition-delay:{i*.06}s"><small>{lab}</small><b>{val}</b></{tag}>'
    return f'<div class="c-cards n{len(items)}">{out}</div>'


def info_list(items):
    return '<ul class="info-list">' + ''.join(f'<li><b>{k}</b><span>{v}</span></li>' for k, v in items) + '</ul>'


def map_embed(q, title):
    return f'<div class="map img-rv"><iframe title="{title}" loading="lazy" src="https://www.google.com/maps?q={q}&amp;z=11&amp;output=embed"></iframe></div>'