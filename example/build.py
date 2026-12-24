"""Example site: a fictional plumbing company. Run `python example/build.py` -> example/live/.
Everything here is made up: name, phone (555 range), address and copy. Images are generated placeholders."""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from b7kit import build, I

PHONE = '(212) 555-0199'; TEL = '+12125550199'
ADDR = '100 Example Street, Springfield'
SITE = dict(
 lang='en', name='Example Plumbing Co', brand_b='Example Plumbing', brand_small='Springfield', mono='EP',
 logo=None, favicon='ph_tools.jpg', phone=PHONE, tel=TEL, email='hello@example.com', address=ADDR,
 nav=[('index.html', 'Home'), ('services.html', 'Services'), ('our-work.html', 'Our Work'), ('about.html', 'About'), ('contact.html', 'Contact')],
 cta_label='Book a Plumber', drawer_label='Call us',
 footer_blurb='Leaks, drains, water heaters and bathroom refits. A fictional company used to demo the engine.',
 footer_links_title='Services', footer_links=[('services.html#leaks', 'Leak repair'), ('services.html#drains', 'Drain cleaning'), ('services.html#heaters', 'Water heaters'), ('services.html#baths', 'Bathrooms')],
 footer_big='EXAMPLE', modal_h='Book a plumber', modal_sub='Tell us what is going on and where.',
 form_fields=[('text', 'n', 'Name'), ('tel', 'p', 'Phone'), ('email', 'e', 'Email'),
              ('select', 's', 'What do you need?', ['Leak repair', 'Blocked drain', 'Water heater', 'Bathroom refit', 'Something else']),
              ('textarea', 'm', 'Tell us about the job', 'What is going on, and where?')],
 form_alt=f'In the meantime, call <a href="tel:{TEL}" style="color:var(--acc)">{PHONE}</a>.',
 v=1, divider='wave', send_label='Send my request', credit='Built with cinematic-site-engine')
PAL = ''':root{--ink:#0b1220;--ink2:#111a2b;--ink3:#18233a;--paper:#eef2f6;--paper2:#dde4ec;--acc:#2fa4e7;--acc-d:#1a6fa3;--acc2:#7cc8f2;--on-acc:#03121d;--acc-rgb:47,164,231;--txt:#d5dde8;--muted:#8a97aa;--mapbg:url(assets/ph_pipes.jpg)}'''
SIG = '''<section class="sig pad"><div class="wrap sig-grid">
<div class="sig-card rv"><span class="eyebrow">Leak cost estimator</span>
<label class="lab">Drips per minute</label><div class="seg" id="dpm"><button data-v="10">10</button><button data-v="30" class="on">30</button><button data-v="60">60</button><button data-v="120">120</button></div>
<div class="calc-out"><small style="color:var(--muted);letter-spacing:.08em;text-transform:uppercase;font-size:12px">Water wasted per year</small><br><b id="lit">1,000</b> <span style="font:700 22px Manrope;color:#fff">litres</span>
<p>Rough guide: about 0.25 ml per drip. Small leaks add up, so get them fixed early.</p></div></div>
<div class="rv"><span class="eyebrow">Interactive signature block</span>
<h2 class="words" style="margin-top:18px">A dripping tap <span class="accent">adds up.</span></h2>
<p class="lead" style="margin-top:18px">Every site gets one small interactive piece tied to the trade. This one turns drips into litres.</p>
<div style="margin-top:30px"><a href="#" class="btn btn-acc magnetic" data-quote>Fix my leak</a></div></div>
</div></section>'''
JS = '''(function(){var g=document.getElementById('dpm'),o=document.getElementById('lit');if(!g)return;
function up(){var v=+g.querySelector('.on').dataset.v;o.textContent=Math.round(v*60*24*365*0.25/1000).toLocaleString()}
g.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;g.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b)});up()});up();})();'''
C = dict(site=SITE, palette=PAL, js=JS, short='Example Plumbing', town='Springfield', est='Free quote',
 desc='Example Plumbing Co: a fictional plumber used to demo cinematic-site-engine.',
 marquee=['Leak Repair', 'Drain Cleaning', 'Water Heaters', 'Bathrooms', 'Emergency Call-outs', 'Springfield'],
 hero=dict(slides=['ph_hero.jpg', 'ph_pipes.jpg', 'ph_van.jpg'], eyebrow='Plumbing · Drains · Heating — Springfield',
   h1='Pipes, drains <span class="accent">and hot water.</span>',
   lead='Leaks fixed, drains cleared and water heaters installed, with a clear price before any work starts.',
   badges=['Leak repair', 'Drain cleaning', 'Water heaters']),
 intro=dict(eyebrow='Example Plumbing', h2='One crew for <span class="accent">the whole job.</span>',
   quote='Leaks, drains, heaters and bathrooms. One call.',
   lead='This text is placeholder copy. Replace it with the real story of the business.',
   facts=[('4', 'services, one crew', True), ('24/7', 'emergency line', False)],
   img_a=('ph_tools.jpg', 'Placeholder'), img_b=('ph_pipes.jpg', 'Placeholder'), tag=('Springfield', 'Example Street')),
 signature=SIG,
 serv_h2='Plumbing work <span class="accent">done properly.</span>',
 cards=[('services.html#leaks', 'Leak repair', 'ph_pipes.jpg', 'Taps, pipes and hidden leaks found and fixed.'),
        ('services.html#drains', 'Drain cleaning', 'ph_tools.jpg', 'Blocked sinks, toilets and outside drains.'),
        ('services.html#heaters', 'Water heaters', 'ph_heater.jpg', 'Repairs, replacements and new installs.'),
        ('services.html#baths', 'Bathrooms', 'ph_bath.jpg', 'Full refits and small upgrades.')],
 work_h2='Recent <span class="accent">jobs.</span>', work_lead='Placeholder gallery: real job photos go here.',
 mosaic=[('ph_bath.jpg', 'Placeholder', 'Bathroom'), ('ph_kitchen.jpg', 'Placeholder', 'Kitchen'), ('ph_heater.jpg', 'Placeholder', 'Heater'), ('ph_van.jpg', 'Placeholder', 'Call-out'), ('ph_pipes.jpg', 'Placeholder', 'Pipes')],
 steps_h2='Simple, honest, <span class="accent">on time.</span>',
 steps=[('Call or send a request', 'Tell us what is going on.'), ('We take a look', 'We find the cause, not just the symptom.'), ('A clear quote', 'A price before work starts.'), ('Job done', 'Fixed and cleaned up.')],
 area_h2='Springfield <span class="accent">and around.</span>', area_lead='A fictional service area for the demo.',
 area_info=[('Phone', f'<a href="tel:{TEL}">{PHONE}</a>'), ('Address', ADDR)],
 map_q='Springfield', cta_img='ph_hero.jpg', cta_img2='ph_van.jpg',
 cta=('Leak, clog or cold shower?', 'Let’s get it <span class="accent">fixed.</span>', 'Plumbing done right, with a clear price.'),
 svc_hero=('ph_pipes.jpg', 'Plumbing <span class="accent">services.</span>', 'Everything from a dripping tap to a new bathroom.'),
 svc=[('leaks', 'Leak repair', 'ph_pipes.jpg', 'Find it, fix it.', 'Placeholder description of the service.', ['Taps and pipes', 'Hidden leaks']),
      ('drains', 'Drain cleaning', 'ph_tools.jpg', 'Flowing again.', 'Placeholder description of the service.', ['Sinks and toilets', 'Outside drains']),
      ('heaters', 'Water heaters', 'ph_heater.jpg', 'Hot water back.', 'Placeholder description of the service.', ['Repairs', 'New installs']),
      ('baths', 'Bathrooms', 'ph_bath.jpg', 'Refits.', 'Placeholder description of the service.', ['Full refits', 'Small upgrades'])],
 svc_note='Demo content. Images are generated placeholders.',
 why_h2='Why <span class="accent">us.</span>',
 why=[(I['clock'], 'On time', 'We show up when we say.'), (I['pin'], 'Local', 'Based in town.'), (I['shield'], 'Clear pricing', 'A price before work starts.')],
 gal_hero=('ph_van.jpg', 'The work, <span class="accent">in pictures.</span>', 'Placeholder gallery.'),
 gallery=[('ph_bath.jpg', 'inside', 'Bathroom', 1), ('ph_kitchen.jpg', 'inside', 'Kitchen', 1), ('ph_heater.jpg', 'inside', 'Heater', 1), ('ph_pipes.jpg', 'outside', 'Pipes', 1),
          ('ph_van.jpg', 'outside', 'Van', 1), ('ph_tools.jpg', 'outside', 'Tools', 1)],
 gal_filters=[('inside', 'Inside'), ('outside', 'Outside')],
 gal_note='All images are generated placeholders.',
 about=dict(hero=('ph_team.jpg', 'A small crew, <span class="accent">doing it right.</span>', 'Placeholder about page.'),
   img_a=('ph_team.jpg', 'Placeholder'), img_b=('ph_tools.jpg', 'Placeholder'),
   h2='Plumbers <span class="accent">you can call back.</span>',
   paras=['Example Plumbing Co does not exist. It shows how an about page reads.', 'Replace with the real story.'],
   facts=[('10+', 'years'), ('4', 'services')],
   values_h2='Good work, <span class="accent">fair prices.</span>',
   values=[(I['clock'], 'Showing up', 'Leaks can’t wait.'), (I['shield'], 'Clean finish', 'We tidy up.'), (I['hand'], 'Straight talk', 'Clear prices.')]),
 ct_hero='ph_van.jpg', ct_lead='A few lines is all we need.',
 ccards=[('Phone', PHONE, 'tel:' + TEL), ('Email', 'hello@example.com', 'mailto:hello@example.com'), ('Address', ADDR, None), ('Area', 'Springfield', None)],
)
build(C, __file__)
dst = os.path.join(HERE, 'live', 'assets')
os.makedirs(dst, exist_ok=True)
for f in os.listdir(os.path.join(HERE, 'assets')):
    shutil.copy(os.path.join(HERE, 'assets', f), dst)
