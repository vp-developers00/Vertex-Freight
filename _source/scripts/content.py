"""All page content for vertexfreight.com.au. Links use [[slug]] tokens ('' = home)."""
from svg import icon, chevrons_bg, truck_svg, combo_svg, map_svg, nsw_map_svg, nsw_map_controls

SITE = {
    'name': 'Vertex Freight',
    'legal': 'Vertex Freight Pty Ltd',
    'abn': '21 689 570 367',
    'phone': '0470 388 214',
    'tel': '+61470388214',
    'email': 'info@vertexfreight.com.au',
    'domain': 'https://vertexfreight.com.au',
    'tagline': 'Your Freight Partner',
    'linkedin': 'https://www.linkedin.com/company/vertexfreight/',
}
P, T, E = SITE['phone'], SITE['tel'], SITE['email']

SERVICES = [  # slug, nav label, one-line summary, icon
    ('contract-logistics', 'Contract logistics', 'Experienced contract transport for transport and logistics companies, built into your supply chain.', 'handshake'),
    ('local-delivery', 'Local delivery', 'General freight delivery around Newcastle and Sydney in rigid tautliners, with tailgate delivery and hand unloading.', 'pin'),
    ('linehaul-transport', 'Linehaul transport', 'Long-distance freight between Newcastle and Australia\'s capital cities, run on schedule, day and night.', 'route'),
    ('interstate-transport', 'Interstate transport', 'Direct interstate freight to QLD, VIC, SA, WA and the NT, with no depot handling along the way.', 'truck'),
    ('point-to-point-transport', 'Point-to-point and full loads', 'One truck, one load, straight from pickup to delivery anywhere in Australia.', 'pallet'),
    ('mining-equipment-transport', 'Mining equipment transport', 'Specialised mining components and equipment delivered to Hunter Valley sites and mines nationwide.', 'mine'),
    ('machinery-generator-transport', 'Machinery and generator transport', 'Non-wheeled machinery, generators and industrial equipment, planned and secured properly.', 'bolt'),
    ('general-freight', 'General freight', 'Palletised, crated and packaged freight for business and industry, moved safely and on time.', 'box'),
]
SVC = {s[0]: s for s in SERVICES}

# top-level slug, label, children [(slug, label)] or None
NAV = [
    ('about', 'About', [('about', 'About us'), ('careers', 'Careers'), ('news', 'News')]),
    ('services', 'Services', [(s, l) for s, l, _, _ in SERVICES]),
    ('fleet', 'Our fleet', None),
    ('safety-compliance', 'Safety and compliance', None),
    ('areas-we-serve', 'Areas we serve', None),
    ('tools', 'Tools', [('tools', 'All free tools'), ('truck-load-planner', 'Truck load planner'), ('fuel-levy-calculator', 'Fuel levy calculator')]),
    ('contact', 'Contact', None),
]


# ---------------------------------------------------------------- helpers
def btns(dark=True):
    return (f'<div class="btn-row"><a class="btn btn-primary" href="[[contact]]">Get a quote</a>'
            f'<a class="btn {"btn-ghost" if dark else "btn-line"}" href="tel:{T}">{icon("phone")}Call {P}</a></div>')


def crumbs_html(trail):
    items = ['<li><a href="[[]]">Home</a></li>']
    for label, slug in trail[:-1]:
        items.append(f'<li><a href="[[{slug}]]">{label}</a></li>')
    items.append(f'<li aria-current="page">{trail[-1][0]}</li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


def page_hero(h1, lead, trail, extra='', buttons=None):
    return (f'<section class="page-hero">{chevrons_bg()}<div class="wrap">{crumbs_html(trail)}'
            f'<h1>{h1}</h1><p class="lead">{lead}</p>{btns() if buttons is None else buttons}{extra}</div></section>')


def checklist(items, cls='checks'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def points(items, cols=''):
    """items: (icon, title, text)"""
    return (f'<div class="points {cols}">' + ''.join(
        f'<div class="point">{icon(ic)}<h3>{t}</h3><p>{d}</p></div>' for ic, t, d in items) + '</div>')


def faq_html(faqs, heading='Common questions', h='h2'):
    qs = ''.join(f'<details class="faq"><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in faqs)
    return f'<div class="faqs"><{h}>{heading}</{h}>{qs}</div>'


OTHER = {'fleet': ('Our fleet', 'layers'), 'safety-compliance': ('Safety and compliance', 'shield'),
         'areas-we-serve': ('Areas we serve', 'pin'), 'about': ('About Vertex Freight', 'driver'),
         'faq': ('FAQs', 'chat'), 'contact': ('Contact and quotes', 'phone'), 'services': ('All services', 'truck'),
         'careers': ('Careers', 'card'), 'tools': ('Free tools', 'gauge'),
         'truck-load-planner': ('Truck load planner', 'plan'), 'fuel-levy-calculator': ('Fuel levy calculator', 'pump')}


def label_of(slug):
    return SVC[slug][1] if slug in SVC else OTHER[slug][0]


def related(slugs, heading='Related services'):
    li = ''.join(f'<li><a href="[[{s}]]">{icon(SVC[s][3] if s in SVC else OTHER[s][1])}<span>{label_of(s)}</span></a></li>' for s in slugs)
    return f'<div class="related"><h2>{heading}</h2><ul>{li}</ul></div>'


def cta_band(title='Where\'s your freight headed?',
             text=f'Tell us what you\'re moving and where, and we\'ll take it from there. Call {P} any time, day or night.'):
    return (f'<section class="cta-band">{chevrons_bg()}<div class="wrap"><div><h2>{title}</h2><p>{text}</p></div>'
            f'<div class="btn-row"><a class="btn btn-primary" href="[[contact]]">Get a quote</a>'
            f'<a class="btn btn-ghost" href="tel:{T}">{icon("phone")}{P}</a></div></div></section>')


def aside(current=None):
    cur = ' aria-current="page"'
    others = ''.join(f'<li><a href="[[{s}]]"{cur if s == current else ""}>{l}</a></li>' for s, l, _, _ in SERVICES)
    return (f'<aside class="side"><div class="side-card"><h2>Talk to our team</h2>'
            f'<p>We answer 24 hours a day, 7 days a week. Tell us what you\'re moving and where it needs to go.</p>'
            f'<a class="side-phone" href="tel:{T}">{icon("phone")}{P}</a>'
            f'<a class="side-mail" href="mailto:{E}">{icon("mail")}{E}</a>'
            f'<a class="btn btn-primary btn-block" href="[[contact]]">Get a quote</a></div>'
            f'<nav class="side-nav" aria-label="Our services"><h2>Our services</h2><ul>{others}</ul></nav></aside>')


def two_col(main, current=None):
    return f'<section class="band"><div class="wrap cols"><div class="prose">{main}</div>{aside(current)}</div></section>'


def combo_rows():
    rows = [
        ('rigid', 'Medium and heavy rigid tautliners', 'Up to 12.5 m', '10 to 14 pallet spaces',
         'Our local delivery trucks for Newcastle and Sydney, with tailgate delivery for sites without a forklift or dock.'),
        ('semi', 'Single semi-trailer', 'Up to 19 m', 'About 22 pallet spaces',
         'General access across Australia, for full loads, machinery, mining equipment and linehaul.'),
        ('bdouble', 'B-double', 'Up to 26 m', 'About 34 pallet spaces',
         'Runs on the approved B-double network, carrying more freight per trip on linehaul and interstate lanes.'),
    ]
    out = []
    for k, name, length, pal, text in rows:
        meta = f'<ul class="combo-meta"><li>{length}</li><li>{pal}</li></ul>'
        out.append(f'<div class="combo-row"><div class="combo-fig">{combo_svg(k)}</div>'
                   f'<div class="combo-text"><h3>{name}</h3>{meta}<p>{text}</p></div></div>')
    return '<div class="combos">' + ''.join(out) + '</div>'


FREIGHT = [
    ('box', 'General freight', 'Palletised, crated and packaged goods for business and industry.'),
    ('mine', 'Specialised mining equipment', 'Components, parts and consumables for mine sites and workshops.'),
    ('pallet', 'Full loads', 'One truck, one customer, straight from pickup to delivery.'),
    ('gear', 'Non-wheeled machinery', 'Industrial and processing machinery lifted on by crane or forklift.'),
    ('bolt', 'Generators', 'Skid-mounted and containerised generators and power equipment.'),
    ('wrench', 'Non-wheeled equipment', 'Compressors, pumps, tanks, fabricated steel and plant items.'),
]


def freight_grid():
    return '<div class="freight">' + ''.join(
        f'<div class="freight-item">{icon(i)}<div><h3>{t}</h3><p>{d}</p></div></div>' for i, t, d in FREIGHT) + '</div>'


INDUSTRIES = [
    ('handshake', 'Transport and logistics', 'Contract local delivery, linehaul and interstate runs.'),
    ('mine', 'Mining and resources', 'Components and equipment to and from site.'),
    ('hardhat', 'Construction and infrastructure', 'Steel, materials and non-wheeled plant.'),
    ('gear', 'Manufacturing and industry', 'Machinery, raw materials and finished goods.'),
    ('bolt', 'Energy and power', 'Generators, transformers and electrical equipment.'),
]


def industries():
    return '<ul class="sectors">' + ''.join(
        f'<li>{icon(i)}<div><strong>{t}</strong><span>{d}</span></div></li>' for i, t, d in INDUSTRIES) + '</ul>'


WHY = [
    ('handshake', 'Experienced in contract transport', 'We understand how transport and logistics companies operate, and we build our trucks, drivers and processes into your supply chain.'),
    ('shield', 'Safety comes first', 'Every run is planned around the Heavy Vehicle National Law and Chain of Responsibility, so drivers, freight and the public get home safe.'),
    ('layers', 'The right truck for the job', 'From 10-pallet rigid tautliners with tailgates to B-doubles, we match the truck to the freight and the delivery site.'),
    ('driver', 'Professional drivers', 'Experienced, licensed drivers who know their routes, your procedures and how to look after your customers.'),
    ('clock', 'Open around the clock', 'We run 24/7, so early starts, overnight linehaul and tight delivery windows are part of a normal day for us.'),
    ('tag', 'Competitive, honest rates', 'Clear pricing agreed upfront, with no surprises on the invoice.'),
]

# ---------------------------------------------------------------- pages
PAGES = []


def page(**kw):
    kw.setdefault('faqs', [])
    kw.setdefault('service', False)
    kw.setdefault('parent', None)
    PAGES.append(kw)


# ---- HOME
home_faqs = [
    ('What does Vertex Freight do?', 'Vertex Freight is a Newcastle-based transport company specialising in contract transport. We handle local general freight delivery around Newcastle and Sydney, linehaul and interstate runs for transport and logistics companies, and we move full loads, mining equipment, machinery and generators for businesses Australia-wide.'),
    ('What trucks do you run?', 'Medium and heavy rigid tautliners carrying 10 to 14 pallets for local delivery, plus prime movers running single semi-trailers and B-doubles for linehaul and interstate work. All are driven by experienced drivers licensed for the truck they drive.'),
    ('Are you available after hours?', f'Yes. We operate 24 hours a day, 7 days a week, including nights, weekends and urgent loads. Call {P} any time.'),
]
page(slug='', label='Home', file='home',
     seo_title='Contract Transport & Logistics Newcastle NSW | Vertex Freight',
     desc='Newcastle transport partner for contract logistics, local delivery in Newcastle and Sydney, linehaul and interstate freight. Rigids, semis and B-doubles, 24/7.',
     faqs=home_faqs,
     body=[
f'''<section class="hero">{chevrons_bg()}<div class="wrap hero-grid"><div class="hero-copy">
<h1>Contract transport, built around your supply chain</h1>
<p class="lead">Vertex Freight is a Newcastle transport partner with the experience to handle your contract transport needs and fit our services seamlessly into your supply chain. Local delivery across Newcastle and Sydney, linehaul and interstate runs, 24 hours a day.</p>
{btns()}</div></div><div class="hero-scene"><div class="road"></div>{truck_svg()}</div></section>''',
f'''<section class="facts"><div class="wrap"><ul>
<li>{icon('clock')}<div><strong>Open 24/7</strong><span>Nights, weekends and early starts</span></div></li>
<li>{icon('layers')}<div><strong>Rigids to B-doubles</strong><span>10 to 14 pallet rigids, semis and B-doubles</span></div></li>
<li>{icon('card')}<div><strong>Licensed professionals</strong><span>Experienced heavy vehicle drivers</span></div></li>
<li>{icon('route')}<div><strong>Newcastle, Sydney, Australia</strong><span>Local delivery, linehaul and interstate</span></div></li>
</ul></div></section>''',
f'''<section class="band"><div class="wrap intro-grid"><div>
<h2>Your freight partner, from the Hunter to the nation</h2>
<p class="intro-lead">Vertex Freight is a Newcastle-based transport company built on one promise: your freight arrives safely, on time and in full.</p>
<p>Our strength is contract transport. We have the experience to manage the work transport and logistics companies rely on every day, from local general freight delivery around Newcastle and Sydney to overnight linehaul, and to build our trucks, drivers and processes into their supply chain.</p>
<p>We also move freight directly for businesses in mining, construction, manufacturing and energy, with experienced drivers, well-maintained trucks and a team that picks up the phone at any hour.</p>
<p>We\'re growing fast, with a clear ambition: to become the emerging transport company of the decade.</p>
<a class="text-link" href="[[about]]">Read our story</a></div>
<div class="sectors-wrap"><h3>Industries we serve</h3>{industries()}</div></div></section>''',
'<section class="band band-tint"><div class="wrap"><div class="section-head"><h2>Our services</h2>'
'<p>Contract transport, local delivery and specialised freight for transport companies and businesses, run 24/7 from Newcastle.</p></div><ul class="svc-list">'
+ ''.join(f'<li><a href="[[{s}]]">{icon(ic)}<span class="svc-name">{l}</span><span class="svc-text">{d}</span></a></li>' for s, l, d, ic in SERVICES)
+ '</ul></div></section>',
f'''<section class="band"><div class="wrap"><div class="section-head"><h2>Why partner with Vertex Freight?</h2>
<p>Transport companies and shippers choose a carrier for one reason: they need to know the freight will get there. Here\'s how we make sure it does.</p></div>
{points(WHY, 'points-3')}</div></section>''',
f'''<section class="band band-tint"><div class="wrap"><div class="section-head"><h2>Our fleet</h2>
<p>From 10 to 14 pallet rigid tautliners for local delivery to semi-trailers and B-doubles for linehaul and interstate. Shown here to the same scale.</p></div>
{combo_rows()}<div class="btn-row center-row"><a class="btn btn-line" href="[[fleet]]">See our fleet</a></div></div></section>''',
f'''<section class="band band-deep"><div class="wrap map-grid"><div class="map-fig">{map_svg()}</div><div class="map-copy">
<h2>Based in Newcastle. Delivering Australia-wide.</h2>
<p>Newcastle puts us on the M1 Pacific Motorway, the New England Highway and the Hunter Expressway, minutes from the Hunter Valley mines and the Port of Newcastle. We run local delivery in Newcastle and Sydney, and linehaul and interstate freight to every mainland state.</p>
{checklist(['Local delivery across Newcastle, Lake Macquarie, Maitland and Port Stephens', 'Local delivery across Sydney', 'Hunter Valley and Upper Hunter mine sites', 'Regional runs to Dubbo, Coffs Harbour, Singleton and the Central Coast', 'Linehaul to Brisbane, Melbourne, Adelaide and Perth', 'Trips can start from Newcastle, the Central Coast, Singleton or Sydney'], 'checks checks-light')}
<a class="btn btn-primary" href="[[areas-we-serve]]">See all areas we serve</a></div></div></section>''',
f'''<section class="band"><div class="wrap"><div class="section-head"><h2>How it works</h2></div>
<ol class="steps">
<li><h3>Tell us about your freight</h3><p>Call, email or send the quote form with pickup, delivery, freight details and timing.</p></li>
<li><h3>We plan the job</h3><p>We match the combination and driver, and check route access for the load.</p></li>
<li><h3>You approve the quote</h3><p>A clear rate and schedule, agreed before the truck moves.</p></li>
<li><h3>We deliver</h3><p>Your freight is collected, moved and delivered, with updates along the way.</p></li>
</ol></div></section>''',
cta_band(),
])

# ---- ABOUT
page(slug='about', label='About us', file='about',
     seo_title='About Us | Newcastle Transport Company | Vertex Freight',
     desc='Vertex Freight is a Newcastle NSW transport company providing linehaul, interstate and contract logistics. Our story, vision, mission and values.',
     body=[
page_hero('About Vertex Freight', 'A Newcastle transport company driven by safety, reliability and genuine care for every load we carry.', [('About us', 'about')]),
two_col(f'''<h2>Our story</h2>
<p>Vertex Freight was founded in Newcastle, New South Wales, by people who know Hunter transport from the inside. We\'d seen what transport companies and shippers want most from a carrier: trucks that turn up on time, drivers who take pride in the job, and someone who answers the phone when it matters. We built Vertex Freight to deliver exactly that.</p>
<p>Today our focus is <a href="[[contract-logistics]]">contract transport</a>. We handle <a href="[[local-delivery]]">local general freight delivery</a> around Newcastle and Sydney, plus <a href="[[linehaul-transport]]">linehaul</a> and <a href="[[interstate-transport]]">interstate</a> runs, as a delivery partner for transport and logistics companies, fitting our service into the way they already work. We also move freight directly for businesses in mining, construction, manufacturing and energy.</p>
<div class="statement"><h2>Our vision</h2><p>To become the emerging transport company of the decade: the name Australian businesses think of first when freight has to move safely, on time and in full.</p></div>
<h2>Our mission</h2>
<p>To treat every load as if it were our own, with safe practices, well-maintained equipment, experienced drivers and honest communication from the first call to the final delivery.</p>
<h2>Our values</h2>
{points([
 ('shield', 'Safety', 'Our people, our customers\' freight and every other road user come first. No schedule is worth a shortcut.'),
 ('clock', 'Reliability', 'We turn up when we say we will, and if anything changes, you hear it from us first.'),
 ('handshake', 'Integrity', 'Straight talk, honest pricing and doing what we said we\'d do.'),
 ('chat', 'Customer focus', 'We take the time to understand your business, and shape our service around it.'),
])}
<h2>Why partner with us</h2>
{checklist(['A Newcastle team that\'s available 24 hours a day, 7 days a week', 'Experience handling contract transport for transport and logistics companies', 'A fleet from 10-pallet rigid tautliners to B-doubles', 'Experienced, fully licensed heavy vehicle drivers', 'Preventative maintenance and daily pre-start checks', 'Operations run to the Heavy Vehicle National Law and Chain of Responsibility', 'Competitive rates, agreed upfront'])}
<h2>Why "Vertex"</h2>
<p>A vertex is the point where lines meet. That\'s the role we play in your supply chain: the point where your freight, our trucks and the road come together. It\'s why our promise is simple: <strong>Your Freight Partner</strong>.</p>'''),
cta_band('Let\'s move your freight', f'Call {P}, email {E} or send a quote request. We answer 24/7.'),
])

# ---- CAREERS
page(slug='careers', label='Careers', file='careers', parent='about',
     seo_title='Truck Driver Jobs Newcastle | Careers | Vertex Freight',
     desc='Experienced truck driver in Newcastle or the Hunter? Apply online to drive prime movers or rigid trucks on local, linehaul and interstate work with Vertex Freight.',
     body=[
page_hero('Careers at Vertex Freight', 'We\'re building a team of professional drivers who take pride in safe, reliable work. If that sounds like you, apply online in a few minutes.',
          [('About us', 'about'), ('Careers', 'careers')],
          buttons=f'<div class="btn-row"><a class="btn btn-primary" href="#apply">Apply online</a><a class="btn btn-ghost" href="tel:{T}">{icon("phone")}Call {P}</a></div>'),
two_col(f'''<h2>Drive with Vertex Freight</h2>
<p>We run local delivery in Newcastle and Sydney, plus linehaul, interstate and point-to-point work, in prime movers and rigid trucks. As we grow, we\'re always keen to hear from experienced drivers who share our standards for safety and professionalism.</p>
<h2>What we look for</h2>
{checklist(['A current heavy vehicle licence for the truck you would drive', 'Experience in local delivery or linehaul work', 'A good driving history', 'A solid understanding of fatigue rules, work diaries and load restraint', 'A professional, reliable attitude and pride in your work'])}
<h2>What you can expect from us</h2>
{points([
 ('wrench', 'Well-maintained equipment', 'Prime movers serviced on schedule and checked before every shift.'),
 ('moon', 'Respect for your hours', 'Trips planned within legal work and rest limits, with realistic schedules.'),
 ('chat', 'Straight communication', 'You\'ll deal with people who understand the job and back their drivers.'),
 ('route', 'Room to grow', 'A growing Newcastle company with plenty of opportunity ahead.'),
])}
{related(['about', 'safety-compliance', 'fleet', 'contact'], 'Learn more about us')}'''),
f'''<section class="band band-tint"><div class="wrap cols contact-cols"><div class="form-wrap" id="apply"><h2>Apply to drive with us</h2>
<p>Fields marked * are required. Tell us about the driving you have done and the work you are after, and attach your resume if you have one ready.</p>{{{{DRIVER_FORM}}}}</div>
<aside class="side"><div class="side-card"><h2>What happens next</h2>
<ol class="steps-list">
<li>We read every application ourselves.</li>
<li>If your experience suits the work we have, we\'ll call you for a chat.</li>
<li>We\'ll ask to see your licence and driving record before you start.</li>
</ol>
<p>Rather talk first? Call <a href="tel:{T}">{P}</a> or email <a href="mailto:{E}?subject=Driver%20application">{E}</a>.</p></div></aside></div></section>''',
cta_band('Ready to drive with us?', f'Apply online above, email {E} or call {P}.'),
])

# ---- SERVICES HUB
page(slug='services', label='Services', file='services',
     seo_title='Transport Services Newcastle NSW | Vertex Freight',
     desc='Linehaul, interstate, contract logistics, point-to-point, mining equipment, machinery, generator and general freight transport from Newcastle NSW.',
     body=[
page_hero('Our transport services', 'Contract transport, local delivery, linehaul and specialised freight for transport companies and businesses, run 24 hours a day from Newcastle.', [('Services', 'services')]),
'<section class="band"><div class="wrap"><div class="svc-cards">' + ''.join(
f'<article class="svc-card">{icon(ic)}<h2><a href="[[{s}]]">{l}</a></h2><p>{d}</p><a class="text-link" href="[[{s}]]" aria-label="Learn more about {l.lower()}">Learn more</a></article>'
for s, l, d, ic in SERVICES)
+ '</div></div></section>',
f'''<section class="band band-tint"><div class="wrap"><div class="section-head"><h2>The right truck for every job</h2>
<p>Rigid tautliner, single semi-trailer or B-double: we match the truck to your freight, the route and the delivery site.</p></div>{combo_rows()}
<div class="btn-row center-row"><a class="btn btn-line" href="[[fleet]]">See our fleet</a></div></div></section>''',
f'''<section class="band"><div class="wrap"><div class="section-head"><h2>Freight we carry</h2><p>Not sure if your load suits us? Send the weight, dimensions and a photo, and we\'ll tell you straight away.</p></div>{freight_grid()}</div></section>''',
cta_band(),
])

# ---- LINEHAUL
lh_faqs = [
    ('What is linehaul transport?', 'Linehaul is the long-distance leg of the supply chain: freight moved between cities, depots and ports, usually on scheduled runs and often overnight.'),
    ('Do you run overnight linehaul?', f'Yes. We operate 24/7, including overnight and weekend linehaul. Call {P} to discuss your schedule.'),
    ('Which combinations do you use for linehaul?', 'Single semi-trailers and B-doubles, matched to your volume and route. B-doubles are the most popular choice for high-volume east coast linehaul.'),
]
page(slug='linehaul-transport', label='Linehaul transport', file='linehaul-transport', parent='services', service=True,
     service_type='Linehaul transport',
     seo_title='Linehaul Transport Newcastle NSW | Vertex Freight',
     desc='Linehaul transport from Newcastle to Sydney, Brisbane, Melbourne, Adelaide and Perth. Semi-trailer and B-double linehaul with experienced drivers, 24/7.',
     faqs=lh_faqs,
     body=[
page_hero('Linehaul transport', 'Long-distance freight between Newcastle and Australia\'s capital cities, run safely and on schedule by experienced drivers, day and night.',
          [('Services', 'services'), ('Linehaul transport', 'linehaul-transport')]),
two_col(f'''<h2>Linehaul you can set your schedule by</h2>
<p>Linehaul is the backbone of every supply chain. When a linehaul truck runs late, everything after it runs late too. That\'s why we treat every departure time as a promise.</p>
<p>From Newcastle we run linehaul up and down the east coast and across to Adelaide and Perth, in single semi-trailers and B-doubles matched to your volume. Express and general freight, scheduled runs or short-notice loads: we keep it moving.</p>
<h2>Our linehaul services</h2>
{checklist(['Scheduled nightly and weekly linehaul runs', 'Express and short-notice linehaul', 'Depot-to-depot linehaul for transport and logistics companies', 'B-double linehaul for high pallet volumes', 'Contract linehaul for transport and logistics companies', 'Backloading into Newcastle and the Hunter'])}
<h2>Key linehaul lanes</h2>
<div class="route-grid">
<div><h3>Newcastle to Sydney</h3><p>Along the M1 Pacific Motorway, servicing the Central Coast and Western Sydney.</p></div>
<div><h3>Newcastle to Brisbane</h3><p>Via the Pacific Motorway or the New England Highway.</p></div>
<div><h3>Newcastle to Melbourne</h3><p>Via the Hume or the Newell, with regional Victoria on the way.</p></div>
<div><h3>Newcastle to Adelaide and Perth</h3><p>Long-haul runs west, planned around fatigue rules and route access.</p></div>
</div>
<h2>Why choose Vertex for linehaul</h2>
{points([
 ('clock', 'On-time departures', 'Truck and driver ready at the dock when your freight is.'),
 ('moon', 'Fatigue managed properly', 'Trips planned within legal hours, with rest built in.'),
 ('wrench', 'A reliable fleet', 'Preventative servicing and pre-start checks before every shift.'),
 ('chat', 'Updates you can count on', 'If there\'s a delay, you\'ll hear it from us early.'),
])}
{faq_html(lh_faqs)}
{related(['interstate-transport', 'contract-logistics', 'point-to-point-transport', 'areas-we-serve'])}''', 'linehaul-transport'),
cta_band('Planning a linehaul run?', f'Send us the lane, volume and schedule, or call {P}. We\'re available 24/7.'),
])

# ---- INTERSTATE
is_faqs = [
    ('How long does interstate freight take from Newcastle?', 'It depends on distance, fatigue rules and route access. A full load from Newcastle to Brisbane or Melbourne is usually delivered the next day, while Perth takes several days. We confirm timing in your quote.'),
    ('Do you take backloads into NSW?', 'Yes. We carry freight back into Newcastle and NSW from interstate, so ask us about backload rates.'),
    ('Can you deliver to mine sites interstate?', 'Yes. We deliver mining equipment and components to sites in Queensland and other states.'),
]
page(slug='interstate-transport', label='Interstate transport', file='interstate-transport', parent='services', service=True,
     service_type='Interstate freight transport',
     seo_title='Interstate Transport from Newcastle NSW | Vertex Freight',
     desc='Interstate transport from Newcastle to QLD, VIC, SA, WA and the NT. General freight, full loads, mining equipment and machinery moved direct, 24/7.',
     faqs=is_faqs,
     body=[
page_hero('Interstate transport', 'Direct interstate freight from Newcastle and the Hunter to every mainland state, without unnecessary handling along the way.',
          [('Services', 'services'), ('Interstate transport', 'interstate-transport')]),
two_col(f'''<h2>Straight from pickup to delivery</h2>
<p>Every extra handling point is another chance for delay or damage. Our interstate full loads travel direct from your pickup to the delivery address on the same truck, with no cross-docking through depots on the way.</p>
<p>We plan each trip around driver fatigue rules, route access for the combination and your delivery window, then keep you updated until the freight is signed for.</p>
<h2>Where we go</h2>
<div class="route-grid">
<div><h3>Queensland</h3><p>Brisbane, the Gold Coast, Toowoomba and the Bowen Basin.</p></div>
<div><h3>Victoria</h3><p>Melbourne and regional Victoria.</p></div>
<div><h3>South Australia</h3><p>Adelaide and regional SA.</p></div>
<div><h3>Western Australia</h3><p>Perth and regional WA, across the Nullarbor.</p></div>
<div><h3>Northern Territory</h3><p>Darwin and Alice Springs, by arrangement.</p></div>
<div><h3>ACT</h3><p>Canberra and the surrounding region.</p></div>
</div>
<p>Heading back into NSW? Ask about <strong>backloads</strong> from interstate.</p>
<h2>What we carry interstate</h2>
{checklist(['<a href="[[general-freight]]">General freight</a>: palletised, crated and packaged', '<a href="[[point-to-point-transport]]">Full loads</a> on a dedicated truck', '<a href="[[mining-equipment-transport]]">Specialised mining equipment</a> and components', '<a href="[[machinery-generator-transport]]">Non-wheeled machinery and generators</a>', 'Non-wheeled plant and industrial equipment'])}
<h2>Planning an interstate job</h2>
<p>For a fast, accurate quote, send us:</p>
{checklist(['Pickup and delivery addresses', 'What the freight is, its weight and dimensions (photos help)', 'How it will be loaded and unloaded: forklift, crane or dock', 'Pickup date and delivery window', 'Site requirements such as inductions, bookings or PPE'])}
{faq_html(is_faqs)}
{related(['linehaul-transport', 'point-to-point-transport', 'mining-equipment-transport', 'areas-we-serve'])}''', 'interstate-transport'),
cta_band('Moving freight interstate?', f'Get a direct, no-handling quote. Call {P} or send the details, 24/7.'),
])

# ---- CONTRACT LOGISTICS
cl_faqs = [
    ('What is contract logistics?', 'Contract logistics means a transport partner runs part of your transport operation for you over the long term. You keep control of the freight and the customer relationship; we provide the trucks, drivers and processes to run the work reliably.'),
    ('What contract work do you take on?', 'Local general freight delivery around Newcastle and Sydney in rigid tautliners, plus linehaul and interstate runs with single semi-trailers and B-doubles.'),
    ('Can your prime movers pull our trailers?', 'Yes. On linehaul contracts our prime movers can couple to your single semi-trailers and B-double sets, so they slot straight into your depot routines.'),
    ('Will you complete our subcontractor onboarding?', 'Yes. We complete your onboarding, inductions and Chain of Responsibility documentation, and take part in your audits.'),
]
page(slug='contract-logistics', label='Contract logistics', file='contract-logistics', parent='services', service=True,
     service_type='Contract logistics and contract transport',
     seo_title='Contract Logistics & Contract Transport NSW | Vertex Freight',
     desc='Experienced contract transport for logistics companies: local delivery in Newcastle and Sydney, linehaul and interstate runs, built into your supply chain.',
     faqs=cl_faqs,
     body=[
page_hero('Contract logistics', 'We have the experience to handle your contract transport needs and fit our services into your supply chain, so your freight keeps moving and your customers stay happy.',
          [('Services', 'services'), ('Contract logistics', 'contract-logistics')]),
two_col(f'''<h2>Built into your supply chain</h2>
<p>Transport and logistics companies don\'t need another carrier to manage. They need a partner who understands how their operation runs and slots straight into it. That\'s what we do.</p>
<p>Vertex Freight has experience handling contract transport for transport and logistics companies: local general freight delivery around Newcastle and Sydney, and linehaul and interstate runs. We learn your depots, your customers, your paperwork and your delivery windows, then deliver as an extension of your own team. You keep control of the freight and the customer relationship. We bring the trucks, the drivers and the reliability.</p>
<h2>Contract services we provide</h2>
{points([
 ('pin', 'Local delivery', 'General freight delivery around Newcastle and Sydney in 10 to 14 pallet rigid tautliners, with tailgate delivery and on-site hand unloading.*'),
 ('route', 'Linehaul', 'Scheduled and overnight linehaul in single semi-trailers and B-doubles.'),
 ('truck', 'Interstate runs', 'Direct interstate freight to every mainland state.'),
 ('calendar', 'Dedicated trucks and drivers', 'The same truck and driver on your work, day after day.'),
])}
<p class="small">*Hand unloading is available where each individual item on the pallet weighs 25 kg or less.</p>
<h2>How we fit into your operation</h2>
<ol class="steps steps-tight">
<li><h3>Understand your needs</h3><p>Volumes, areas, delivery windows and customer requirements.</p></li>
<li><h3>Match trucks and drivers</h3><p>The right trucks, and drivers suited to your work.</p></li>
<li><h3>Onboard to your systems</h3><p>Your inductions, procedures, paperwork and CoR records.</p></li>
<li><h3>Deliver and review</h3><p>Reliable daily service, with regular check-ins to keep it on track.</p></li>
</ol>
<h2>What our partners get</h2>
{checklist(['Experience in contract delivery, linehaul and interstate work', 'Drivers who follow your procedures and represent your business well', 'Consistent trucks and familiar drivers who know your customers', 'Servicing, registration and maintenance of our trucks handled by us', 'Fatigue, hours and work diary management', 'Daily pre-start checks and defect reporting', 'Subcontractor onboarding and Chain of Responsibility documentation', 'A 24/7 contact for dispatch and changes'])}
<h2>Built for long-term partnerships</h2>
<p>We commit trucks and drivers to the partners we work with over the long term. That consistency is what makes a contract work: the same people, the same standards and a service that gets better the longer we run it.</p>
{faq_html(cl_faqs)}
{related(['local-delivery', 'linehaul-transport', 'interstate-transport', 'fleet'])}''', 'contract-logistics'),
cta_band('Looking for a contract transport partner?', f'Tell us about your volumes, areas and start date. Call {P} or send a request, 24/7.'),
])

# ---- LOCAL DELIVERY
ld_faqs = [
    ('Which areas do you cover for local delivery?', 'Newcastle, Lake Macquarie, Maitland, Cessnock, Port Stephens and the Hunter, plus metropolitan Sydney.'),
    ('Do you offer tailgate delivery?', 'Yes. Our rigid tautliners are available with tailgates, so pallets can be lowered to the ground where there is no forklift or loading dock.'),
    ('Can your drivers hand unload?', 'Yes. Our drivers can hand unload on site where each individual item on the pallet weighs 25 kg or less.'),
    ('Who do you deliver for?', 'We work as a local delivery partner for transport and logistics companies on ongoing contracts, delivering to businesses, building sites and homes on their behalf.'),
]
page(slug='local-delivery', label='Local delivery', file='local-delivery', parent='services', service=True,
     service_type='Local general freight delivery',
     seo_title='Local Freight Delivery Newcastle & Sydney | Vertex Freight',
     desc='Local general freight delivery partner in Newcastle and Sydney: 10 to 14 pallet rigid tautliners, tailgate delivery and on-site hand unloading, on ongoing contracts.',
     faqs=ld_faqs,
     body=[
page_hero('Local delivery in Newcastle and Sydney', 'A dependable local delivery partner for transport and logistics companies, with rigid tautliners, tailgate delivery and on-site hand unloading.',
          [('Services', 'services'), ('Local delivery', 'local-delivery')]),
two_col(f'''<h2>Your local delivery partner</h2>
<p>We deliver general freight around Newcastle, the Hunter and Sydney on behalf of transport and logistics companies. Our drivers know the local streets, sites and customers, and deliver to businesses, building sites and homes as an extension of your team.</p>
<p>Local delivery is where your customers meet your service face to face. We make sure that impression is a good one: on time, careful with the freight and professional at every drop.</p>
<h2>Medium and heavy rigid tautliners</h2>
{checklist(['10 to 14 pallet tautliners, sized for metro and suburban deliveries', 'Curtain sides for fast forklift loading at your depot', 'Access to sites, streets and loading zones a semi-trailer can\'t reach', 'Experienced drivers who know the local area'])}
<h2>Tailgate delivery</h2>
<p>Not every delivery point has a forklift or a dock. Our rigid trucks are available with hydraulic tailgates that lower pallets safely from the tray to the ground, so the freight gets delivered without the receiver needing any equipment.</p>
<h2>On-site hand unloading*</h2>
<p>Where the receiver needs it, our drivers hand unload freight on site and place it where it\'s needed, saving your customer time and effort.</p>
<p class="small">*Hand unloading is available where each individual item on the pallet weighs 25 kg or less.</p>
<h2>Areas we cover</h2>
<div class="route-grid">
<div><h3>Newcastle and the Hunter</h3><p>Newcastle, Lake Macquarie, Maitland, Cessnock, Port Stephens and the Hunter Valley.</p></div>
<div><h3>Sydney</h3><p>Local delivery across metropolitan Sydney.</p></div>
</div>
<h2>Dedicated to ongoing partnerships</h2>
<p>Our rigid fleet is committed to long-term delivery partnerships. That means consistent trucks and familiar drivers on your work, people who know your customers, their sites and how they like their freight delivered.</p>
{faq_html(ld_faqs)}
{related(['contract-logistics', 'general-freight', 'fleet', 'areas-we-serve'])}''', 'local-delivery'),
cta_band('Need a local delivery partner?', f'Tell us your volumes and delivery areas. Call {P} or send a request, 24/7.'),
])

# ---- POINT TO POINT
pp_faqs = [
    ('Is a full load more expensive than shared freight?', 'Per trip, yes, because the whole truck is yours. For larger consignments it\'s often better value per pallet, and the time saved and reduced handling usually outweigh the difference.'),
    ('Can you move urgent loads?', f'We work 24/7 and can often move urgent loads at short notice. Call {P} for the fastest answer.'),
    ('What do you need to quote?', 'Pickup and delivery locations, what the freight is, weight, dimensions or pallet count, how it will be loaded, and timing.'),
]
page(slug='point-to-point-transport', label='Point-to-point and full loads', file='point-to-point-transport', parent='services', service=True,
     service_type='Point-to-point and full truckload (FTL) transport',
     seo_title='Point-to-Point & Full Load Transport NSW | Vertex Freight',
     desc='Dedicated point-to-point and full load (FTL) transport from Newcastle NSW. One truck, one load, straight from pickup to delivery anywhere in Australia, 24/7.',
     faqs=pp_faqs,
     body=[
page_hero('Point-to-point and full load transport', 'One truck, one load, straight from A to B. When freight is urgent, valuable or simply big, a dedicated truck is the fastest and safest way to move it.',
          [('Services', 'services'), ('Point-to-point and full loads', 'point-to-point-transport')]),
two_col(f'''<h2>Your freight, and only your freight</h2>
<p>With a full truckload (FTL), the truck carries your freight only. There\'s no waiting for other customers\' freight, no detours for other drops and no transfers between trucks. It\'s faster, more predictable and gentler on your goods.</p>
<p>We pick up from your door, site or yard and deliver directly to the destination you choose, whether that\'s across the Hunter or across the country.</p>
<h2>When point-to-point makes sense</h2>
{checklist(['Your freight fills most of a semi-trailer or B-double', 'It\'s high-value, fragile or awkward and shouldn\'t be handled twice', 'You have a fixed delivery window or site booking', 'It\'s urgent and needs to leave today or tonight', 'It\'s going to a mine, construction site or remote location'])}
<h2>The right combination for the load</h2>
<div class="scroll"><table class="lanes"><thead><tr><th>Combination</th><th>Best for</th><th class="num">Pallet spaces</th></tr></thead><tbody>
<tr><td>Single semi-trailer</td><td>Most full loads, machinery and site deliveries</td><td class="num">About 22</td></tr>
<tr><td>B-double</td><td>High-volume freight on the B-double network</td><td class="num">About 34</td></tr>
</tbody></table></div>
<h2>Why book with Vertex Freight</h2>
{points([
 ('truck', 'One truck, start to finish', 'No cross-docking and no transfers, so less risk of damage or loss.'),
 ('clock', 'Available 24/7', 'Early starts, overnight runs and weekend deliveries.'),
 ('lock', 'Secured properly', 'Every load restrained to the national Load Restraint Guide.'),
 ('tag', 'One clear price', 'A single agreed rate for the whole job.'),
])}
{faq_html(pp_faqs)}
{related(['interstate-transport', 'general-freight', 'machinery-generator-transport', 'linehaul-transport'])}''', 'point-to-point-transport'),
cta_band('Have a load ready to go?', f'Book a dedicated truck. Call {P} or request a quote, 24/7.'),
])

# ---- MINING
mn_faqs = [
    ('What mining equipment do you carry?', 'Non-wheeled mining equipment and components that are lifted on and off by crane or forklift, including rebuilt components, wear parts, pumps, conveyor parts, steel and site supplies.'),
    ('Can you collect components for repair and return them after rebuild?', 'Yes. We collect from site, deliver to workshops in Newcastle or elsewhere, and take the components back to site after the rebuild.'),
    ('Are your drivers site-ready?', 'Our drivers complete site inductions and follow each site\'s PPE, traffic management and communication rules. Let us know your site\'s requirements when you book.'),
]
page(slug='mining-equipment-transport', label='Mining equipment transport', file='mining-equipment-transport', parent='services', service=True,
     service_type='Mining equipment transport',
     seo_title='Mining Equipment Transport Hunter Valley | Vertex Freight',
     desc='Specialised mining equipment transport from Newcastle and the Hunter Valley to mine sites across NSW, QLD and Australia. Site-ready drivers, 24/7.',
     faqs=mn_faqs,
     body=[
page_hero('Mining equipment transport', 'Specialised mining components and equipment delivered to sites across the Hunter Valley and Australia by drivers who know the rules on site.',
          [('Services', 'services'), ('Mining equipment transport', 'mining-equipment-transport')]),
two_col(f'''<h2>Keeping the Hunter\'s mines moving</h2>
<p>Newcastle is the service centre for one of Australia\'s biggest mining regions. When a component is sitting on a truck, a machine is sitting idle, so mine sites, workshops and suppliers need a carrier that delivers on time, every time.</p>
<p>Vertex Freight moves specialised mining equipment from Newcastle-region workshops and suppliers to sites across NSW, Queensland\'s Bowen Basin and beyond, and brings components back for repair and rebuild.</p>
<h2>Mining equipment we transport</h2>
{checklist(['Rebuilt components: engines, transmissions, final drives and pumps', 'Wear parts, ground engaging tools and buckets', 'Skid-mounted generators and compressors', 'Conveyor components, idlers and pulleys', 'Pipe, steel and fabricated structures', 'Site consumables and full loads of supplies'])}
<h2>Site-ready drivers</h2>
<p>Our drivers complete site inductions, wear the required PPE, follow site traffic management plans and communicate with site personnel on approach and in loading zones. Tell us your site\'s requirements when you book and we\'ll plan around them.</p>
<h2>Mining regions we serve</h2>
<div class="route-grid">
<div><h3>Hunter Valley</h3><p>Singleton, Muswellbrook, Denman and the Upper Hunter.</p></div>
<div><h3>Gunnedah Basin</h3><p>Gunnedah, Boggabri and Narrabri.</p></div>
<div><h3>Central West NSW</h3><p>Mudgee, Orange, Parkes and Cobar.</p></div>
<div><h3>Queensland</h3><p>The Bowen and Surat Basins, Moranbah, Emerald and Mackay.</p></div>
</div>
<h2>Planned and secured for heavy loads</h2>
<p>Mining equipment is heavy, dense and often irregular in shape. Every load is planned against the mass and dimension limits for the combination and route, restrained to the national Load Restraint Guide, and checked again during the trip.</p>
{faq_html(mn_faqs)}
{related(['machinery-generator-transport', 'point-to-point-transport', 'interstate-transport', 'safety-compliance'])}''', 'mining-equipment-transport'),
cta_band('Equipment waiting to go to site?', f'Call {P} or send the component details and site location. We\'re available 24/7.'),
])

# ---- MACHINERY & GENERATORS
mg_faqs = [
    ('What machinery do you transport?', 'Non-wheeled machinery and equipment that is lifted on and off by crane or forklift, including generators, compressors, pumps, industrial machinery and fabricated steel.'),
    ('Can you coordinate with our crane provider?', 'Yes. Tell us who is supplying the crane and we\'ll coordinate arrival times so the truck and crane are on site together.'),
    ('What do you need for a quote?', 'Weight, length, width and height, a photo if possible, pickup and delivery addresses, and the loading equipment available at each end.'),
]
page(slug='machinery-generator-transport', label='Machinery and generator transport', file='machinery-generator-transport', parent='services', service=True,
     service_type='Machinery and generator transport',
     seo_title='Machinery & Generator Transport NSW | Vertex Freight',
     desc='Non-wheeled machinery, generator and industrial equipment transport from Newcastle NSW to anywhere in Australia, by experienced drivers.',
     faqs=mg_faqs,
     body=[
page_hero('Machinery and generator transport', 'Non-wheeled machinery, generators and industrial equipment moved safely from Newcastle to anywhere in Australia.',
          [('Services', 'services'), ('Machinery and generator transport', 'machinery-generator-transport')]),
two_col(f'''<h2>Heavy, valuable and awkward, handled properly</h2>
<p>Machinery and generators don\'t behave like palletised freight. They\'re heavy, often top-heavy or unevenly weighted, and frequently worth more than the truck carrying them. We plan each load around its weight, footprint and centre of gravity, then secure it to the national Load Restraint Guide with chains, straps, dunnage and edge protection.</p>
<h2>Equipment we transport</h2>
{checklist(['Diesel generators and power generation sets, skid-mounted or containerised', 'Industrial machinery for factories, workshops and processing plants', 'Compressors, pumps and pump skids', 'Transformers, switchboards and electrical equipment', 'Fabricated steel, tanks and structures', 'Non-wheeled agricultural and processing equipment'])}
<h2>Loading and unloading</h2>
<p>Most non-wheeled machinery is lifted on and off with a crane or forklift. Tell us what\'s available at pickup and delivery and we\'ll plan the combination and timing to suit. If a crane is booked, we\'ll coordinate arrival times with your crane provider.</p>
<h2>Generators for sites, projects and backup power</h2>
<p>From standby generators for hospitals, data centres and commercial buildings to prime power for remote sites and construction projects, we move generators safely and on time to fit your installation schedule.</p>
{faq_html(mg_faqs)}
{related(['mining-equipment-transport', 'point-to-point-transport', 'interstate-transport', 'fleet'])}''', 'machinery-generator-transport'),
cta_band('Machinery or a generator to move?', f'Send the specs and a photo, or call {P}. We answer 24/7.'),
])

# ---- GENERAL FREIGHT
gf_faqs = [
    ('What counts as general freight?', 'Everyday dry goods that don\'t need special handling: palletised stock, boxed and crated goods, building materials, industrial supplies and raw materials.'),
    ('Can you collect from our site or factory?', 'Yes. We pick up from factories, depots, yards and building sites, and deliver to the address you nominate.'),
    ('Do you move general freight interstate?', 'Yes. We move general freight from Newcastle to Sydney, Brisbane, Melbourne, Adelaide, Perth and other centres.'),
]
page(slug='general-freight', label='General freight', file='general-freight', parent='services', service=True,
     service_type='General freight transport',
     seo_title='General Freight Transport Newcastle NSW | Vertex Freight',
     desc='General freight transport from Newcastle NSW: palletised, crated and packaged freight moved by semi-trailer and B-double on linehaul, interstate and full-load runs.',
     faqs=gf_faqs,
     body=[
page_hero('General freight transport', 'Palletised, crated and packaged freight moved reliably from Newcastle across NSW and interstate.',
          [('Services', 'services'), ('General freight', 'general-freight')]),
two_col(f'''<h2>The freight that keeps business running</h2>
<p>General freight covers the everyday goods every business depends on: building products, packaged goods, stock, raw materials, industrial supplies and more. It may be everyday freight, but it still needs to arrive on time and in perfect condition.</p>
<p>We deliver general freight locally around Newcastle and Sydney for our transport partners, move it on linehaul and interstate runs, and carry full loads for businesses, using rigid tautliners, single semi-trailers and B-doubles to suit the volume.</p>
<h2>General freight we carry</h2>
{checklist(['Palletised goods', 'Crated and boxed freight', 'Building and construction materials', 'Steel, pipe and long lengths', 'Industrial and manufacturing supplies', 'Raw materials and packaged products'])}
<h2>For businesses and transport companies</h2>
<p>Transport and logistics companies use our <a href="[[contract-logistics]]">contract logistics</a> service for <a href="[[local-delivery]]">local delivery</a> rounds and <a href="[[linehaul-transport]]">linehaul</a>. Businesses can book us for a <a href="[[point-to-point-transport]]">full load</a> or an <a href="[[interstate-transport]]">interstate run</a>.</p>
<h2>What you can expect</h2>
{points([
 ('clock', 'Pickups when you need them', 'We operate 24/7, including early starts and late finishes.'),
 ('lock', 'Freight secured properly', 'Every load restrained to the Load Restraint Guide.'),
 ('chat', 'Clear updates', 'You\'ll know when your freight is collected and delivered.'),
 ('tag', 'Competitive rates', 'Agreed before the truck moves.'),
])}
{faq_html(gf_faqs)}
{related(['local-delivery', 'contract-logistics', 'linehaul-transport', 'point-to-point-transport'])}''', 'general-freight'),
cta_band('General freight to move?', f'Get a quote today. Call {P} or send the details, 24/7.'),
])

# ---- FLEET
fleet_faqs = [
    ('Do your rigid trucks have tailgates?', 'Yes. Our rigid tautliners are available with tailgates for deliveries where there is no forklift or loading dock.'),
    ('Can you provide vehicle details for our contract or site?', 'Yes. If your contract or site needs specific vehicle details, ask us and we\'ll send them through.'),
]
page(slug='fleet', label='Our fleet', file='fleet',
     seo_title='Our Fleet | Rigid Trucks, Semis & B-Doubles | Vertex Freight',
     desc='Vertex Freight runs 10 to 14 pallet rigid tautliners with tailgates, single semi-trailers and B-doubles, all maintained to a high standard.',
     faqs=fleet_faqs,
     body=[
page_hero('Our fleet', 'From 10-pallet rigid tautliners for local delivery to B-doubles for linehaul, we run the right truck for every job.', [('Our fleet', 'fleet')]),
f'''<section class="band"><div class="wrap"><div class="section-head"><h2>The right truck for every job</h2>
<p>Drawn to the same scale, so you can see how each truck compares.</p></div>{combo_rows()}
<div class="scroll"><table class="lanes spec"><thead><tr><th>Truck</th><th>Maximum length</th><th>Pallet spaces</th><th>Best for</th></tr></thead><tbody>
<tr><td>Medium and heavy rigid tautliner</td><td>12.5 m</td><td>10 to 14</td><td>Local delivery in Newcastle and Sydney</td></tr>
<tr><td>Single semi-trailer</td><td>19 m</td><td>About 22</td><td>Full loads, machinery, mining equipment</td></tr>
<tr><td>B-double</td><td>26 m</td><td>About 34</td><td>High-volume linehaul and interstate</td></tr>
</tbody></table></div>
<p class="note">Mass limits depend on axle configuration and the mass scheme (GML, CML or HML). We set up every truck to suit the load and the route.</p></div></section>''',
two_col(f'''<h2>Rigid trucks for local delivery</h2>
<p>Our medium and heavy rigid tautliners carry 10 to 14 pallets and are built for metro streets, shopping centres, building sites and business parks where a semi-trailer can\'t go. With curtain sides for easy forklift loading and tailgates for sites without a forklift or dock, they are the backbone of our <a href="[[local-delivery]]">local delivery</a> service around Newcastle and Sydney.</p>
<h2>Prime movers for linehaul and interstate</h2>
<p>Our prime movers run single semi-trailers and B-doubles on linehaul, interstate and heavy equipment work. They\'re speed limited as the law requires, checked before every shift and maintained to a high standard.</p>
<h2>Our maintenance principles</h2>
{checklist(['Preventative servicing on a fixed schedule, not just when something breaks', 'Daily pre-start checks by the driver before every shift', 'Defects reported and repaired promptly, before the truck goes back out', 'Brakes, tyres, lights, tailgates and couplings inspected as part of every service', 'Service records kept for every truck'])}
<p>Preventative maintenance means fewer breakdowns, fewer delays and freight that arrives when we said it would.</p>
<h2>Professional drivers</h2>
<p>Every Vertex Freight driver is licensed for the truck they drive. Our drivers know their delivery areas, follow your procedures and understand fatigue management, load restraint and site safety.</p>
{faq_html(fleet_faqs)}
{related(['local-delivery', 'contract-logistics', 'linehaul-transport', 'safety-compliance'], 'Read next')}'''),
cta_band(),
])

# ---- SAFETY
page(slug='safety-compliance', label='Safety and compliance', file='safety-compliance',
     seo_title='Heavy Vehicle Safety & Compliance | Vertex Freight',
     desc='How Vertex Freight manages HVNL and Chain of Responsibility compliance: fatigue, speed, mass, dimension, load restraint and maintenance.',
     body=[
page_hero('Safety and compliance', 'Safety isn\'t a department at Vertex Freight. It\'s how every run is planned, driven and delivered.', [('Safety and compliance', 'safety-compliance')]),
two_col(f'''<h2>Our standards</h2>
<p>Vertex Freight operates under the Heavy Vehicle National Law (HVNL) and the requirements of the National Heavy Vehicle Regulator (NHVR). We take our primary duty seriously: to ensure, so far as reasonably practicable, that every transport activity we carry out is safe for our drivers, our customers and the public.</p>
<h2>Chain of Responsibility</h2>
<p>Under Chain of Responsibility (CoR), everyone in the supply chain shares responsibility for safety, from consignors and loaders to schedulers and receivers. We work with our customers to make sure schedules, loading instructions and delivery windows never push a driver to speed, skip rest or overload a truck.</p>
<h2>How we manage the main risks</h2>
{points([
 ('moon', 'Fatigue', 'Drivers work within legal work and rest hours, keep work diaries where required, and trips are planned with realistic breaks.'),
 ('gauge', 'Speed', 'Trips are scheduled on realistic transit times, and our prime movers are speed limited as the law requires.'),
 ('scale', 'Mass and dimension', 'Loads are planned against the legal limits for the combination and the route.'),
 ('lock', 'Load restraint', 'Freight is restrained to the national Load Restraint Guide and checked during the trip.'),
 ('wrench', 'Vehicle maintenance', 'Preventative servicing, daily pre-start checks and prompt repair of any defect.'),
 ('ban', 'Fit for duty', 'Every driver starts every shift fit for work, with zero tolerance for alcohol and drugs.'),
 ('hardhat', 'Site safety', 'Inductions, PPE and site rules followed at every pickup and delivery.'),
 ('card', 'Driver competency', 'Licences checked for the right class, and every driver inducted to our procedures.'),
])}
<h2>Working with our partners</h2>
<p>If you engage Vertex Freight as a contract carrier, we\'ll complete your subcontractor onboarding, provide the documents you need for your Chain of Responsibility records and take part in your audits. If you\'re shipping freight with us, tell us about your loading and site requirements and we\'ll plan the job around them.</p>
<p>Questions about our safety systems? Email <a href="mailto:{E}">{E}</a> or call <a href="tel:{T}">{P}</a>.</p>
{related(['fleet', 'contract-logistics', 'mining-equipment-transport', 'careers'], 'Read next')}'''),
cta_band('Safe, compliant transport, 24/7', f'Call {P} or request a quote.'),
])

# ---- AREAS WE SERVE
sa_faqs = [
    ('Do you service my area?', 'We\'re based in Newcastle and work right across NSW and interstate. If you\'re not sure, send us the pickup and delivery locations and we\'ll confirm.'),
    ('Can you pick up from outside Newcastle?', 'Yes. We pick up and deliver anywhere on our routes, including Sydney, regional NSW and interstate.'),
    ('Can a trip start somewhere other than Newcastle?', 'Yes. Our trucks are based in Newcastle, and trips can also start from the Central Coast, Singleton or Sydney.'),
    ('Do you deliver to Dubbo and Coffs Harbour?', 'Yes. We deliver from Newcastle to Dubbo, Coffs Harbour, Singleton and the Central Coast, along with the rest of regional NSW on our routes.'),
    ('Do you service the Port of Newcastle and Kooragang?', 'Yes. We service the Port of Newcastle precinct and the industrial areas around Kooragang, Mayfield and Carrington.'),
]
page(slug='areas-we-serve', label='Areas we serve', file='areas-we-serve',
     seo_title='Areas We Serve: Newcastle, Hunter & Australia | Vertex Freight',
     desc='Trucks based in Newcastle NSW, with trips starting from Newcastle, the Central Coast, Singleton or Sydney. Delivering across NSW and interstate.',
     faqs=sa_faqs,
     body=[
page_hero('Areas we serve', 'Our trucks are based in Newcastle, NSW, and trips can start from Newcastle, the Central Coast, Singleton or Sydney. We deliver across the Hunter, the state and the country.', [('Areas we serve', 'areas-we-serve')]),
f'''<section class="band band-deep"><div class="wrap map-grid"><div class="map-fig">{map_svg()}</div><div class="map-copy">
<h2>From the Hunter to every mainland state</h2>
<p>Our Newcastle base sits where the M1 Pacific Motorway, the New England Highway and the Hunter Expressway meet, with direct routes north to Queensland, south to Sydney and Melbourne, and west to the Hunter Valley and inland NSW.</p>
{checklist(['Open 24 hours, 7 days', 'Local delivery across Newcastle and Sydney', 'Linehaul, interstate and point-to-point runs Australia-wide'], 'checks checks-light')}</div></div></section>''',
f'''<section class="band band-tint"><div class="wrap map-grid map-grid-nsw"><div class="map-copy">
<h2>Four places to start a trip</h2>
<p>Our trucks are based in Newcastle. To give you a wider service, trips can also start from the Central Coast, Singleton or Sydney, and from any of the four we deliver to every area on this page.</p>
{checklist(['Start a trip from Newcastle, the Central Coast, Singleton or Sydney', 'Deliver from any start point to the Hunter, the Central Coast, Sydney and regional NSW', 'Interstate runs to Queensland, Victoria, South Australia, Western Australia and the NT'])}
<p class="small">Use the buttons above the map to see the trips from each start point. The small dots near Newcastle are Maitland, Cessnock, Lake Macquarie, Port Stephens, Denman and Wyong.</p>
<a class="btn btn-primary" href="[[contact]]">Get a quote</a></div><div class="map-fig">{nsw_map_controls()}{nsw_map_svg()}</div></div></section>''',
two_col(f'''<h2>Newcastle and the Hunter</h2>
<p>Our home ground for <a href="[[local-delivery]]">local delivery</a>: Newcastle, Lake Macquarie, Maitland, Cessnock and Port Stephens, including the industrial areas of Beresfield, Thornton, Tomago, Kooragang, Mayfield and Cardiff, and the Port of Newcastle. In the Hunter Valley we serve Singleton, Muswellbrook, Denman and Upper Hunter mine sites.</p>
<h2>Sydney and the Central Coast</h2>
<p>We provide local general freight delivery across Sydney, and run freight between Newcastle and Sydney on the M1 Pacific Motorway, serving the Central Coast (Gosford, Wyong and Somersby) and the industrial areas of Western and South West Sydney. Trips can start from Sydney or the Central Coast as well as Newcastle.</p>
<h2>Regional NSW</h2>
<div class="route-grid">
<div><h3>North Coast and New England</h3><p>Port Macquarie, Coffs Harbour, Tamworth and Armidale.</p></div>
<div><h3>North West</h3><p>Gunnedah, Narrabri and Moree.</p></div>
<div><h3>Central West</h3><p>Dubbo, Orange, Mudgee and Parkes.</p></div>
<div><h3>Southern NSW</h3><p>Wagga Wagga, Goulburn and Albury.</p></div>
</div>
<h2>Interstate</h2>
<div class="route-grid">
<div><h3>Queensland</h3><p>Brisbane, Gold Coast, Toowoomba and the Bowen Basin.</p></div>
<div><h3>Victoria</h3><p>Melbourne and regional Victoria.</p></div>
<div><h3>South Australia</h3><p>Adelaide and regional SA.</p></div>
<div><h3>Western Australia</h3><p>Perth and regional WA.</p></div>
<div><h3>ACT</h3><p>Canberra and the surrounding region.</p></div>
<div><h3>Northern Territory</h3><p>Darwin and Alice Springs, by arrangement.</p></div>
</div>
<p>See <a href="[[linehaul-transport]]">linehaul transport</a> and <a href="[[interstate-transport]]">interstate transport</a> for how we run these lanes.</p>
{faq_html(sa_faqs)}'''),
cta_band('Freight moving to or from Newcastle?', f'Call {P} or send the pickup and delivery details. We\'re available 24/7.'),
])

# ---- FAQ
faq_groups = [
    ('About Vertex Freight', [
        ('Where is Vertex Freight based?', 'We\'re based in Newcastle, New South Wales, and run freight across NSW and to every mainland state.'),
        ('Are you available 24/7?', f'Yes. We operate 24 hours a day, 7 days a week. Call {P} any time.'),
        home_faqs[0],
    ]),
    ('Services', [
        cl_faqs[0], ld_faqs[1], ld_faqs[2], lh_faqs[0], is_faqs[0], is_faqs[1],
    ]),
    ('Fleet and freight', [
        home_faqs[1], fleet_faqs[0], fleet_faqs[1],
        ('What freight do you carry?', 'General freight, full loads, specialised mining equipment, non-wheeled machinery, generators and non-wheeled equipment.'),
    ]),
    ('Quotes and booking', [
        ('How do I get a quote?', f'Call {P}, email {E} or use the quote form on our contact page. Include pickup and delivery locations, freight details, weight and dimensions, and timing.'),
        ('How are your rates calculated?', 'Rates depend on distance or hours, the combination required, loading and unloading time, and any tolls or permits. We agree the rate with you before the job starts.'),
        ('How much notice do you need?', 'The more notice the better, but we work 24/7 and can often help at short notice. Call us to check availability.'),
    ]),
    ('Safety and compliance', [
        ('How do you manage driver fatigue?', 'Drivers work within legal work and rest hours, keep work diaries where required, and trips are planned with realistic rest breaks.'),
        ('Do you follow Chain of Responsibility?', 'Yes. We operate under the Heavy Vehicle National Law and work with our customers to make sure schedules and loading never compromise safety.'),
    ]),
]
all_faqs = [qa for _, g in faq_groups for qa in g]
page(slug='faq', label='FAQs', file='faq',
     seo_title='FAQs: Contract Transport & Local Delivery | Vertex Freight',
     desc='Answers about Vertex Freight: contract transport, local delivery, tailgate and hand unloading, linehaul, interstate freight, quotes and safety.',
     faqs=all_faqs,
     body=[
page_hero('Frequently asked questions', 'Quick answers about our services, fleet, quotes and safety.', [('FAQs', 'faq')]),
two_col(''.join(faq_html(g, t) for t, g in faq_groups)
        + f'<h2>Still have a question?</h2><p>Call <a href="tel:{T}">{P}</a> or email <a href="mailto:{E}">{E}</a>. We\'re available 24/7.</p>'),
cta_band(),
])

# ---- CONTACT
page(slug='contact', label='Contact', file='contact',
     seo_title='Contact Vertex Freight | Get a Transport Quote | Newcastle NSW',
     desc=f'Get a quote for contract transport, local delivery, linehaul or interstate freight. Call {P} or email {E}, 24/7.',
     body=[
page_hero('Talk to our team', f'Call {P} any time, email {E}, or send your job details below and we\'ll come back to you with a clear quote.', [('Contact', 'contact')],
          buttons=f'<div class="btn-row"><a class="btn btn-primary" href="#quote">Fill in the quote form</a><a class="btn btn-ghost" href="tel:{T}">{icon("phone")}Call {P}</a></div>'),
f'''<section class="band"><div class="wrap cols contact-cols"><div class="form-wrap" id="quote"><h2>Request a quote</h2>
<p>Fields marked * are required. The more detail you give us, the faster we can quote.</p>{{{{QUOTE_FORM}}}}</div>
<aside class="side"><div class="side-card"><h2>Contact details</h2>
<ul class="contact-list">
<li>{icon('phone')}<div><strong>Phone</strong><a href="tel:{T}">{P}</a></div></li>
<li>{icon('mail')}<div><strong>Email</strong><a href="mailto:{E}">{E}</a></div></li>
<li>{icon('pin')}<div><strong>Base</strong><span>Newcastle, NSW</span></div></li>
<li>{icon('clock')}<div><strong>Hours</strong><span>Open 24 hours, 7 days</span></div></li>
</ul><p class="small">{SITE['legal']}<br>ABN {SITE['abn']}</p></div>
<div class="side-card side-card-plain"><h2>For the fastest quote</h2>
{checklist(['Pickup and delivery locations', 'What the freight is', 'Weight and dimensions', 'Loading and unloading method', 'Dates and delivery window'])}</div></aside></div></section>''',
])

# ---- FREE TOOLS
TOOL_CARDS = [
    ('truck-load-planner', 'plan', 'Truck load planner',
     'Choose a rigid, semi-trailer or B-double, add your pallets or freight, and see what fits, the best layout and the order to load it. Number and label every item.',
     'Open the load planner'),
    ('fuel-levy-calculator', 'pump', 'Fuel levy calculator',
     'Work out a fuel levy from your base and current diesel prices and the fuel share of your rate, with optional GST and fuel tax credit adjustments.',
     'Open the fuel levy calculator'),
]

page(slug='tools', label='Free tools', file='tools',
     seo_title='Free Transport and Freight Tools | Vertex Freight',
     desc='Free tools for freight and transport in Australia: plan pallets on a truck with the load planner and work out fuel levies. No sign-up, works on your phone.',
     body=[
page_hero('Free tools for freight and transport', 'Practical tools built by a Newcastle transport team and free for anyone to use. No sign-up, nothing to install, and they work on your phone.', [('Free tools', 'tools')],
          buttons='<div class="btn-row"><a class="btn btn-primary" href="[[truck-load-planner]]">Truck load planner</a><a class="btn btn-ghost" href="[[fuel-levy-calculator]]">Fuel levy calculator</a></div>'),
'<section class="band"><div class="wrap"><div class="svc-cards tool-cards">' + ''.join(
    f'<article class="svc-card">{icon(ic)}<h2><a href="[[{s}]]">{t}</a></h2><p>{d}</p><a class="text-link" href="[[{s}]]">{cta}</a></article>'
    for s, ic, t, d, cta in TOOL_CARDS) + '</div></div></section>',
two_col('''<h2>Why we built them</h2>
<p>Planning a load or checking a fuel levy shouldn't need a spreadsheet or a paid subscription. We use these calculations every day, so we've made them free for transport companies, dispatchers and businesses that ship goods.</p>
<p>Everything you enter stays in your own browser. We only see a plan if you choose to send it to us with a quote request.</p>
<h2>Need a truck for the load?</h2>
<p>Once you know what you're moving, we can move it. Vertex Freight runs <a href="[[local-delivery]]">local delivery</a> in Newcastle and Sydney, <a href="[[linehaul-transport]]">linehaul</a>, <a href="[[interstate-transport]]">interstate</a> and <a href="[[point-to-point-transport]]">full loads</a>, 24 hours a day.</p>'''),
cta_band(),
])

planner_faqs = [
    ('How many pallets fit on a semi-trailer?', 'A 45 ft (13.7 m) semi-trailer takes 22 Australian standard pallets, two across and 11 deep, even allowing 1.2 x 1.2 m for each loaded pallet. A 48 ft (14.6 m) trailer takes 24. Inside measurements vary, so enter your own trailer size in the planner for an exact answer.'),
    ('How many pallets fit on a B-double?', 'About 34 Australian standard pallets on a common set-up, with 12 on the lead trailer and 22 on the rear trailer. Trailer lengths vary, so enter your own sizes for an exact answer.'),
    ('What size is an Australian standard pallet?', 'The base of an Australian standard pallet is 1165 x 1165 mm. Once freight is loaded and wrapped, it usually takes up about 1.2 x 1.2 m, so the planner allows 1200 x 1200 mm per pallet by default. Two fit side by side across a standard trailer. A Euro pallet is 1200 x 800 mm.'),
    ('Does the planner check axle weights or stacking?', 'No. It plans floor space and total weight only. Axle loads depend on where the weight sits and on your truck, so use the plan as a guide and always follow the NHVR Load Restraint Guide and your truck\'s limits.'),
    ('Is my plan saved or shared with Vertex Freight?', 'Your plan is saved in your own browser so it is still there when you come back. We only see it if you send it to us with a quote request.'),
]

page(slug='truck-load-planner', label='Truck load planner', file='truck-load-planner', parent='tools', tool=True,
     seo_title='Truck Load Planner and Pallet Calculator | Vertex Freight',
     desc='Free truck load planner for Australian pallets and freight. Pick a rigid, semi or B-double, add your items, and see what fits and the order to load it.',
     faqs=planner_faqs,
     body=[
page_hero('Truck load planner', 'See what fits before the truck arrives. Choose a rigid, semi-trailer or B-double, add your pallets or freight, and the planner shows the best layout and the order to load it. Free, with no sign-up.', [('Free tools', 'tools'), ('Truck load planner', 'truck-load-planner')], buttons=''),
'<section class="band tool-band"><div class="wrap">{{TOOL:load-planner}}</div></section>',
two_col(f'''<h2>How to use the load planner</h2>
<ol class="steps-list">
<li><strong>Choose the truck.</strong> Pick a rigid, semi-trailer or B-double, or enter the inside length and width of your own truck body or trailer.</li>
<li><strong>Add your items.</strong> Choose Australian pallets, Euro pallets or a custom size, enter the weight and how many, and add a reference such as an order number or customer.</li>
<li><strong>Auto-arrange.</strong> The planner packs everything from the front of the deck and tells you if anything won't fit.</li>
<li><strong>Adjust by hand.</strong> Drag items to move them, double-tap or use Rotate to turn them, and turn on loading order to see which item goes on first.</li>
<li><strong>Share or print.</strong> Copy a link to the plan, print a branded load sheet or save it as a PDF, or send it to us with a quote request.</li>
</ol>
<h2>Truck sizes and pallet spaces</h2>
<div class="scroll"><table class="lanes spec"><thead><tr><th>Truck</th><th>Inside length used</th><th>Australian pallets</th></tr></thead><tbody>
<tr><td>Rigid truck, 10 pallets</td><td>6.4 m</td><td>10</td></tr>
<tr><td>Rigid truck, 12 pallets</td><td>7.4 m</td><td>12</td></tr>
<tr><td>Rigid truck, 14 pallets</td><td>8.5 m</td><td>14</td></tr>
<tr><td>Semi-trailer, 45 ft</td><td>13.7 m</td><td>22</td></tr>
<tr><td>Semi-trailer, 48 ft</td><td>14.6 m</td><td>24</td></tr>
<tr><td>B-double</td><td>7.7 m + 13.4 m</td><td>34 (12 + 22)</td></tr>
</tbody></table></div>
<p class="note">Pallet counts allow 1.2 x 1.2 m for each loaded Australian pallet. These are the typical sizes the planner starts with. Inside measurements vary between body builders, so measure your own truck for an exact plan.</p>
<h2>Australian and Euro pallets</h2>
<p>In Australia, a standard pallet is planned as a 1.2 x 1.2 m space. The timber base itself is 1165 x 1165 mm, but loaded and wrapped freight usually takes up the full 1.2 m, so the planner uses 1200 x 1200 mm by default. If your freight sits neatly inside the pallet, choose the base-only size instead. Two Australian pallets sit side by side across a standard trailer.</p><p>The Euro pallet is 1200 x 800 mm. Loaded with the long side along the trailer, three fit across. Turned the other way, two fit across. The planner tries both ways when it arranges a load.</p>
<h2>Tips for planning a load</h2>
{checklist(['Use the reference field to group items by customer or drop, so the plan matches the delivery run.', 'Plan multi-drop loads so the first delivery is the easiest to reach when the truck arrives.', 'Keep heavy items low and spread the weight along the deck rather than bunching it at one end.', 'Leave room for gates, straps and other load restraint equipment.', 'Check the total weight against your truck\'s payload, not just the floor space.'])}
<h2>What the planner doesn't do</h2>
<p>It works on floor space and total weight. It doesn't check stacking height, axle weights or load restraint, which depend on your truck and the freight. Use the plan as a guide and follow the NHVR <a href="https://www.nhvr.gov.au/load-restraint-guide">Load Restraint Guide</a>.</p>
{faq_html(planner_faqs)}
{related(['point-to-point-transport', 'local-delivery', 'fleet', 'contact'], 'Need a truck for it?')}'''),
cta_band('Got a load to move?', f'Send us your plan with a quote request, or call {P}. We run rigids, semi-trailers and B-doubles from Newcastle, 24/7.'),
])

levy_faqs = [
    ('How is a fuel levy calculated?', 'There are two common ways. The fuel use method works out how much extra fuel costs per km (the price rise multiplied by the litres your truck uses per km) and divides it by your rate per km. The fuel share method takes the percentage rise in the fuel price and multiplies it by the share of your rate that is fuel. Both give the same answer when the fuel share matches your real fuel costs.'),
    ('Which method should I use?', 'If you know roughly how many km per litre your truck does and what you charge per hour or per km, use the fuel use method. It needs no guesswork about fuel share and is the easiest place to start. If your agreement already sets a fuel share, use the fuel share method.'),
    ('What fuel price should I use?', 'Use one published source for both the base and the current price so they compare fairly. Many businesses use the Australian Institute of Petroleum\'s terminal gate prices, which are published for each capital city.'),
    ('What is a fuel levy table?', 'A list of fuel price bands with the levy for each one. Each week you check the fuel price, find its band and apply that levy to your invoices, so nobody has to recalculate. The calculator can make one for you to copy into Excel or print.'),
    ('Should the calculation include GST and fuel tax credits?', 'If you are registered for GST and claim fuel tax credits, your real fuel cost is lower than the pump price. The net fuel cost option takes these out before working out the levy. Check how your agreement defines it.'),
    ('How often should a fuel levy be reviewed?', 'Weekly or monthly reviews track the market most closely. Whatever you choose, agree the price source, the base price and the review timing in writing.'),
]

page(slug='fuel-levy-calculator', label='Fuel levy calculator', file='fuel-levy-calculator', parent='tools', tool=True,
     seo_title='Fuel Levy Calculator for Freight and Transport | Vertex Freight',
     desc='Free fuel levy calculator for Australian freight. Use your truck\'s fuel use and rate, or the fuel share of your rate, and make a weekly fuel levy table.',
     faqs=levy_faqs,
     body=[
page_hero('Fuel levy calculator', 'Work out a fair fuel levy in seconds from your truck\'s fuel use and your rate, or from the fuel share of your rate. Then make a weekly levy table to use on every invoice. Free, with no sign-up.', [('Free tools', 'tools'), ('Fuel levy calculator', 'fuel-levy-calculator')], buttons=''),
'<section class="band tool-band"><div class="wrap">{{TOOL:fuel-levy}}</div></section>',
two_col(f'''<h2>Two ways to work out a fuel levy</h2>
<p>A fuel levy passes changes in the fuel price through to the freight rate without renegotiating the whole rate. The calculator offers two methods.</p>
<h3>Fuel use method (easiest)</h3>
<p>This works from what your truck actually burns. Work out the extra fuel cost per km, then compare it with what you earn per km:</p>
<p class="formula">Extra fuel cost per km = price rise ÷ km per litre<br>Fuel levy % = extra fuel cost per km ÷ rate per km</p>
<p>For example, a truck doing 3.7 km per litre, charged at $90 an hour over an 8-hour, 160 km shift, earns $4.50 per km. If diesel rises from 180.0 to 229.8 c/L, the extra fuel cost is 49.8 ÷ 3.7 = 13.5 cents per km, and the levy is 13.5 ÷ 450 = 3.0%. If you charge per km, enter that rate directly.</p>
<h3>Fuel share method</h3>
<p class="formula">Fuel levy % = (current price − base price) ÷ base price × fuel share of the rate</p>
<p>With the same prices and fuel making up 30% of the rate, the levy is (229.8 − 180.0) ÷ 180.0 × 30% = 8.3%. On a $1,000 charge, that adds $83.00.</p>
<p>The two methods agree when the fuel share is right. In the fuel use example, fuel is only about 10.8% of the rate at the base price, which is why its levy is lower. The calculator shows that figure, so you can check any fuel share you have been quoted.</p>
<h2>Make a weekly levy table</h2>
<p>Once your figures are in, choose <strong>Make a levy table</strong>. You get fuel price bands, every 5 or 10 c/L, with the levy for each. Each week, check the fuel price, find its band and put that levy on every invoice. Copy the table into Excel or print it to share with your customers.</p>
<h2>Which fuel price to use</h2>
<p>Use one published source for both prices so they compare fairly. Many businesses use the Australian Institute of Petroleum\'s <a href="https://aip.com.au/pricing/terminal-gate-prices/">terminal gate prices</a>. For where prices sit now, see our <a href="[[news]]">transport news and updates</a>.</p>
<h2>GST and fuel tax credits</h2>
<p>If your business is registered for GST and claims fuel tax credits, the real cost of fuel is less than the price at the bowser. Tick the net fuel cost option to take these out. With the fuel use method only GST changes the answer, because the credit is the same at both prices. The credit rate for diesel used in heavy vehicles on public roads has been 21.3 cents a litre since 3 August 2026. Rates change, so check the current rate on the <a href="https://www.ato.gov.au/businesses-and-organisations/income-deductions-and-concessions/incentives-and-concessions/fuel-schemes/fuel-tax-credits-business/rates-business">ATO website</a>. This is general information, not tax advice.</p>
<h2>Reviewing your levy</h2>
{checklist(['Agree the price source, base price and method in writing.', 'Review on a set day each week or month.', 'Apply the levy both ways, so it comes down when prices fall.', 'Show the levy as a separate line on invoices.'])}
{faq_html(levy_faqs)}
{related(['contract-logistics', 'linehaul-transport', 'interstate-transport', 'contact'], 'Related services')}'''),
cta_band('Looking for a transport partner?', f'Contract transport, local delivery, linehaul and interstate freight from Newcastle, with clear rates. Call {P}, 24/7.'),
])

# ---- PRIVACY
page(slug='privacy-policy', label='Privacy policy', file='privacy-policy',
     seo_title='Privacy Policy | Vertex Freight',
     desc='How Vertex Freight Pty Ltd collects, uses and protects personal information provided through vertexfreight.com.au.',
     body=[
page_hero('Privacy policy', 'How we collect, use and protect your personal information.', [('Privacy policy', 'privacy-policy')], buttons=''),
f'''<section class="band"><div class="wrap narrow prose">
<p class="small">Last updated: December 2026</p>
<p>{SITE['legal']} (ABN {SITE['abn']}) ("Vertex Freight", "we", "us") respects your privacy. This policy explains how we handle personal information in line with the Australian Privacy Principles.</p>
<h2>What we collect</h2>
<p>When you contact us, apply for a role or request a quote, we collect the details you provide, such as your name, company, phone number, email address, and information about your freight, pickup and delivery locations.</p>
<h2>How we use it</h2>
<p>We use your information to respond to enquiries, prepare quotes, arrange and carry out transport services, assess job applications, send invoices and keep records we are required to keep by law. We do not sell your personal information.</p>
<h2>Who we share it with</h2>
<p>We share information only where needed to provide our services, for example with drivers, contractors, receivers at your delivery site, or our accountants and IT providers, or where the law requires it.</p>
<h2>Website data</h2>
<p>Our website may use cookies and analytics tools to understand how visitors use the site. This information does not identify you personally. You can disable cookies in your browser settings.</p>
<h2>Security</h2>
<p>We take reasonable steps to protect personal information from misuse, loss and unauthorised access.</p>
<h2>Access and correction</h2>
<p>You can ask to access or correct the personal information we hold about you by contacting us.</p>
<h2>Contact</h2>
<p>For privacy questions or complaints, email <a href="mailto:{E}">{E}</a> or call <a href="tel:{T}">{P}</a>. If you\'re not satisfied with our response, you can contact the Office of the Australian Information Commissioner at oaic.gov.au.</p>
</div></section>''',
])

# old theme slugs -> new (used for WordPress redirects)
REDIRECTS = {'prime-mover-hire': 'contract-logistics', 'interstate-freight': 'interstate-transport',
             'full-load-transport': 'point-to-point-transport', 'service-areas': 'areas-we-serve'}
