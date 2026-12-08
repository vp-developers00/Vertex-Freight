"""Build the static preview site and the WordPress theme from content.py."""
import json, os, re, shutil, html
from content import SITE, PAGES, SERVICES, NAV, REDIRECTS, cta_band
from svg import icon, chevrons_bg
from tools import TOOLS

TOOL_RE = re.compile(r'\{\{TOOL:([a-z-]+)\}\}')

ROOT = '/home/claude/vf'
ASSETS = f'{ROOT}/assets'
STATIC = f'{ROOT}/static'
THEME = f'{ROOT}/wp/vertex-freight'
D = SITE['domain']
P, T, E = SITE['phone'], SITE['tel'], SITE['email']
FONTS = 'https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&family=Barlow+Semi+Condensed:wght@600;700&display=swap'
SERVICE_SLUGS = [s[0] for s in SERVICES]
BYSLUG = {p['slug']: p for p in PAGES}


def clean_url(slug, base=D):
    return base + '/' + (slug + '/' if slug else '')


def strip_tags(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s))


# ------------------------------------------------------------- link resolvers
def res_static(text):
    return re.sub(r'\[\[([a-z0-9-]*)\]\]', lambda m: (m.group(1) + '.html') if m.group(1) else 'index.html', text)


def res_wpcontent(text):
    return re.sub(r'\[\[([a-z0-9-]*)\]\]', lambda m: '{{vf:%s}}' % m.group(1), text)


def res_php(text):
    return re.sub(r'\[\[([a-z0-9-]*)\]\]', lambda m: "<?php echo esc_url( vf_url( '%s' ) ); ?>" % m.group(1), text)


# ------------------------------------------------------------- chrome (header/footer)
def header_html(target, cur_slug=None):
    """target: 'static' or 'php'. Returns markup with [[slug]] tokens and {ASSET} placeholder."""
    def cur(slug, kids=()):
        if target == 'php':
            if kids:
                return "<?php vf_current( '%s', array( %s ) ); ?>" % (slug, ', '.join("'%s'" % k for k in kids))
            return "<?php vf_current( '%s' ); ?>" % slug
        return ' aria-current="page"' if (cur_slug == slug or cur_slug in kids) else ''
    items = []
    for slug, label, children in NAV:
        if children:
            kids = [s for s, _ in children if s != slug]
            sub = ''.join(f'<li><a href="[[{s}]]"{cur(s)}>{l}</a></li>' for s, l in children)
            items.append(f'<li class="has-sub"><a href="[[{slug}]]"{cur(slug, kids)}>{label}</a>'
                         f'<button class="sub-toggle" type="button" aria-expanded="false" aria-label="Show {label.lower()} pages">{icon("down")}</button>'
                         f'<ul class="sub">{sub}</ul></li>')
        else:
            items.append(f'<li><a href="[[{slug}]]"{cur(slug)}>{label}</a></li>')
    return (f'<a class="skip" href="#main">Skip to content</a>'
            f'<div class="topbar"><div class="wrap"><span class="tb-left">{icon("clock")}Open 24 hours, 7 days. Based in Newcastle, NSW.</span>'
            f'<span class="tb-right"><a href="tel:{T}">{icon("phone")}{P}</a><a href="mailto:{E}">{icon("mail")}{E}</a></span></div></div>'
            f'<header class="site-header"><div class="wrap hdr">'
            f'<a class="brand" href="[[]]" aria-label="Vertex Freight home"><img src="{{ASSET}}/vertex-freight-logo.png" width="720" height="264" alt="Vertex Freight, Your Freight Partner"></a>'
            f'<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">{icon("menu")}<span>Menu</span></button>'
            f'<a class="hdr-call" href="tel:{T}" aria-label="Call {P}">{icon("phone")}</a>'
            f'<nav id="site-nav" class="site-nav" aria-label="Main"><ul>{"".join(items)}</ul>'
            f'<a class="btn btn-primary btn-sm" href="[[contact]]">Get a quote</a></nav>'
            f'</div></header>')


def footer_html(year):
    svc = ''.join(f'<li><a href="[[{s}]]">{l}</a></li>' for s, l, _, _ in SERVICES)
    comp = ''.join(f'<li><a href="[[{s}]]">{l}</a></li>' for s, l in [
        ('about', 'About us'), ('careers', 'Careers'), ('news', 'News'), ('tools', 'Free tools'), ('fleet', 'Our fleet'), ('safety-compliance', 'Safety and compliance'),
        ('areas-we-serve', 'Areas we serve'), ('faq', 'FAQs'), ('contact', 'Contact'), ('privacy-policy', 'Privacy policy')])
    return (f'<footer class="site-footer"><div class="wrap ft-grid">'
            f'<div class="ft-brand"><img src="{{ASSET}}/vertex-freight-logo-white.png" width="720" height="264" alt="Vertex Freight">'
            f'<p>Contract transport, local delivery, linehaul and interstate freight from Newcastle, NSW. Open 24/7.</p></div>'
            f'<div><h2>Services</h2><ul>{svc}</ul></div>'
            f'<div><h2>Company</h2><ul>{comp}</ul></div>'
            f'<div><h2>Contact</h2><ul class="ft-contact">'
            f'<li>{icon("phone")}<a href="tel:{T}">{P}</a></li><li>{icon("mail")}<a href="mailto:{E}">{E}</a></li>'
            f'<li>{icon("pin")}<span>Newcastle, NSW</span></li><li>{icon("clock")}<span>Open 24 hours, 7 days</span></li>'
            f'<li>{icon("linkedin")}<a href="{SITE["linkedin"]}" rel="noopener" target="_blank">Follow us on LinkedIn</a></li></ul>'
            f'<a class="btn btn-primary" href="[[contact]]">Get a quote</a></div></div>'
            f'<div class="wrap ft-base"><p>&copy; {year} {SITE["legal"]}. ABN {SITE["abn"]}.</p><p>{SITE["tagline"]}</p></div></footer>'
            f'<div class="mobile-cta"><a class="btn btn-line" href="tel:{T}">{icon("phone")}Call now</a><a class="btn btn-primary" href="[[contact]]">Get a quote</a></div>')


# ------------------------------------------------------------- quote form
# Kept in step with VF_TRAILER_OPTIONS in wp/functions.php. Wording never says whether Vertex owns trailers.
TRAILER_OPTIONS = ['Not sure yet', 'Vertex Freight to supply the trailer', 'I will supply the trailer', 'No trailer needed (rigid truck)']

def quote_form(target):
    opts = '<option value="">Choose a service</option>' + ''.join(f'<option>{l}</option>' for _, l, _, _ in SERVICES) + '<option>Something else</option>'
    combos = ''.join(f'<option>{c}</option>' for c in ['Not sure', 'Rigid truck (10 to 14 pallets)', 'Single semi-trailer', 'B-double'])
    trailers = ''.join(f'<option>{c}</option>' for c in TRAILER_OPTIONS)
    if target == 'static':
        open_tag = f'<form class="quote-form" data-mailto="{E}" novalidate>'
        hidden = ''
        msg = '<p class="form-msg" role="status" aria-live="polite"></p>'
    else:
        open_tag = '<form class="quote-form" method="post" action="%%ACTION%%">'
        hidden = '<input type="hidden" name="action" value="vf_quote"><input type="hidden" name="vf_ts" value="%%TS%%"><input type="hidden" name="vf_js" value="">'
        msg = '%%MSG%%'
    f = lambda id_, label, inp, full=False: f'<div class="field{" field-full" if full else ""}"><label for="{id_}">{label}</label>{inp}</div>'
    return (open_tag + hidden + msg
            + f('q-name', 'Your name *', '<input id="q-name" name="name" type="text" autocomplete="name" required maxlength="120">')
            + f('q-company', 'Company', '<input id="q-company" name="company" type="text" autocomplete="organization" maxlength="160">')
            + f('q-phone', 'Phone *', '<input id="q-phone" name="phone" type="tel" autocomplete="tel" required maxlength="40">')
            + f('q-email', 'Email *', '<input id="q-email" name="email" type="email" autocomplete="email" required maxlength="160">')
            + f('q-service', 'Service needed', f'<select id="q-service" name="service">{opts}</select>', True)
            + f('q-combo', 'Combination', f'<select id="q-combo" name="combination">{combos}</select>')
            + f('q-trailer', 'Who supplies the trailer?', f'<select id="q-trailer" name="trailer">{trailers}</select>')
            + f('q-pickup', 'Pickup location', '<input id="q-pickup" name="pickup" type="text" placeholder="Suburb or site" maxlength="200">')
            + f('q-delivery', 'Delivery location', '<input id="q-delivery" name="delivery" type="text" placeholder="Suburb or site" maxlength="200">')
            + f('q-date', 'Preferred date', '<input id="q-date" name="date" type="date">')
            + f('q-weight', 'Approx. weight', '<input id="q-weight" name="weight" type="text" placeholder="e.g. 18 t or 20 pallets" maxlength="80">')
            + f('q-freight', 'What are you moving?', '<textarea id="q-freight" name="freight" placeholder="Freight type, dimensions, loading method, site requirements" maxlength="3000"></textarea>', True)
            + '<div class="hp" aria-hidden="true"><label for="q-website">Leave this empty</label><input id="q-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>'
            + '<div class="field-full"><button class="btn btn-primary" type="submit">Send quote request</button></div></form>')



# ------------------------------------------------------------- driver application form
# Kept in step with VF_DRIVER_TRUCKS and VF_DRIVER_WORK in wp/functions.php.
DRIVER_TRUCKS = ['Prime movers', 'Rigid trucks', 'Both prime movers and rigid trucks', 'Still building my experience']
DRIVER_WORK = ['Full time', 'Part time', 'Casual', 'Open to any']

def driver_form(target):
    trucks = '<option value="">Choose one</option>' + ''.join(f'<option>{c}</option>' for c in DRIVER_TRUCKS)
    work = '<option value="">Choose one</option>' + ''.join(f'<option>{c}</option>' for c in DRIVER_WORK)
    if target == 'static':
        open_tag = f'<form class="quote-form driver-form" data-mailto="{E}" data-kind="driver" novalidate>'
        hidden = ''
        msg = '<p class="form-msg" role="status" aria-live="polite"></p>'
        resume = ''  # the static preview opens an email app, which can't carry a file
    else:
        open_tag = '<form class="quote-form driver-form" method="post" action="%%ACTION%%" enctype="multipart/form-data">'
        hidden = ('<input type="hidden" name="action" value="vf_driver"><input type="hidden" name="vf_ts" value="%%TS%%"><input type="hidden" name="vf_js" value="">'
                  '<input type="hidden" name="MAX_FILE_SIZE" value="5242880">')
        msg = '%%MSG%%'
        resume = ('<div class="field field-full"><label for="d-resume">Resume (optional)</label>'
                  '<input id="d-resume" name="resume" type="file" accept=".pdf,.docx,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document" aria-describedby="d-resume-hint">'
                  '<p class="field-hint" id="d-resume-hint">PDF or Word (.docx) file, up to 5 MB.</p></div>')
    f = lambda id_, label, inp, full=False: f'<div class="field{" field-full" if full else ""}"><label for="{id_}">{label}</label>{inp}</div>'
    return (open_tag + hidden + msg
            + f('d-name', 'Your name *', '<input id="d-name" name="name" type="text" autocomplete="name" required maxlength="120">')
            + f('d-suburb', 'Suburb you live in *', '<input id="d-suburb" name="suburb" type="text" autocomplete="address-level2" required maxlength="120" placeholder="e.g. Maitland">')
            + f('d-phone', 'Phone *', '<input id="d-phone" name="phone" type="tel" autocomplete="tel" required maxlength="40">')
            + f('d-email', 'Email *', '<input id="d-email" name="email" type="email" autocomplete="email" required maxlength="160">')
            + f('d-trucks', 'Trucks you have driven', f'<select id="d-trucks" name="trucks">{trucks}</select>')
            + f('d-work', 'Work you are after', f'<select id="d-work" name="work">{work}</select>')
            + f('d-start', 'When could you start?', '<input id="d-start" name="start" type="text" maxlength="120" placeholder="e.g. Straight away, or in 2 weeks">')
            + f('d-shifts', 'Days and shifts you can work', '<input id="d-shifts" name="shifts" type="text" maxlength="160" placeholder="e.g. Any, nights, weekdays only">')
            + f('d-experience', 'Your driving experience *', '<textarea id="d-experience" name="experience" required maxlength="3000" placeholder="How long you have been driving trucks, the work you have done (local, linehaul, interstate) and the areas and routes you know"></textarea>', True)
            + resume
            + '<div class="field field-full field-check"><input id="d-consent" name="consent" type="checkbox" value="yes" required>'
              '<label for="d-consent">I agree to Vertex Freight using these details to assess my application, as set out in our <a href="[[privacy-policy]]">privacy policy</a>. *</label></div>'
            + '<div class="hp" aria-hidden="true"><label for="d-website">Leave this empty</label><input id="d-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>'
            + '<div class="field-full"><button class="btn btn-primary" type="submit">Send application</button></div></form>')

# ------------------------------------------------------------- schema
def page_nodes(p, base):
    url = clean_url(p['slug'], base)
    nodes = [{'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': p['seo_title'], 'description': p['desc'],
              'inLanguage': 'en-AU', 'isPartOf': {'@id': base + '/#website'}, 'about': {'@id': base + '/#business'}}]
    if p['slug']:
        crumbs = [('Home', clean_url('', base))]
        if p.get('parent'):
            crumbs.append((BYSLUG[p['parent']]['label'], clean_url(p['parent'], base)))
        crumbs.append((p['label'], url))
        nodes.append({'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs)]})
        nodes[0]['breadcrumb'] = {'@id': url + '#breadcrumb'}
    if p.get('service'):
        nodes.append({'@type': 'Service', '@id': url + '#service', 'name': p['label'], 'serviceType': p['service_type'],
                      'description': p['desc'], 'url': url, 'provider': {'@id': base + '/#business'},
                      'areaServed': [{'@type': 'Country', 'name': 'Australia'}, {'@type': 'State', 'name': 'New South Wales'},
                                     {'@type': 'City', 'name': 'Newcastle'}]})
    if p.get('tool'):
        nodes.append({'@type': 'WebApplication', '@id': url + '#app', 'name': p['label'], 'url': url, 'description': p['desc'],
                      'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any web browser', 'browserRequirements': 'Requires JavaScript',
                      'isAccessibleForFree': True, 'inLanguage': 'en-AU',
                      'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'AUD'},
                      'provider': {'@id': base + '/#business'}, 'publisher': {'@id': base + '/#business'}})
    if p['faqs']:
        nodes.append({'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
            {'@type': 'Question', 'name': strip_tags(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in p['faqs']]})
    return nodes


def site_nodes(base, logo, image):
    return [
        {'@type': ['LocalBusiness', 'Organization'], '@id': base + '/#business', 'name': SITE['name'], 'legalName': SITE['legal'],
         'url': base + '/', 'logo': logo, 'image': image, 'telephone': T, 'email': E, 'slogan': SITE['tagline'],
         'description': 'Newcastle NSW transport company specialising in contract transport: local delivery in Newcastle and Sydney, linehaul, interstate and point-to-point freight, 24/7.',
         'address': {'@type': 'PostalAddress', 'addressLocality': 'Newcastle', 'addressRegion': 'NSW', 'addressCountry': 'AU'},
         'areaServed': [{'@type': 'Country', 'name': 'Australia'}],
         'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
                                        'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
                                        'opens': '00:00', 'closes': '23:59'}],
         'identifier': {'@type': 'PropertyValue', 'propertyID': 'ABN', 'value': SITE['abn'].replace(' ', '')},
         'sameAs': [SITE['linkedin']],
         'knowsAbout': ['Contract logistics', 'Contract transport', 'Local freight delivery', 'Tailgate delivery', 'Linehaul transport', 'Interstate transport', 'Point-to-point transport', 'B-double transport',
                        'Mining equipment transport', 'Machinery transport', 'Generator transport',
                        'Full truckload freight', 'General freight']},
        {'@type': 'WebSite', '@id': base + '/#website', 'url': base + '/', 'name': SITE['name'], 'inLanguage': 'en-AU',
         'publisher': {'@id': base + '/#business'}},
    ]


# ------------------------------------------------------------- static build
def body_html(p):
    return ''.join(p['body'])


def build_static():
    if os.path.exists(STATIC):
        shutil.rmtree(STATIC)
    os.makedirs(f'{STATIC}/assets')
    for f in os.listdir(ASSETS):
        (shutil.copytree if os.path.isdir(f'{ASSETS}/{f}') else shutil.copy)(f'{ASSETS}/{f}', f'{STATIC}/assets/{f}', **({'dirs_exist_ok': True} if os.path.isdir(f'{ASSETS}/{f}') else {}))
    shutil.copy(f'{ROOT}/scripts/style.css', f'{STATIC}/assets/style.css')
    shutil.copy(f'{ROOT}/scripts/site.js', f'{STATIC}/assets/site.js')
    shutil.copytree(f'{ROOT}/scripts/tools', f'{STATIC}/assets/tools', dirs_exist_ok=True)
    graph_site = site_nodes(D, D + '/assets/vertex-freight-logo.png', D + '/assets/og-image.jpg')
    extra = [dict(slug='404', label='Page not found', seo_title='Page not found | Vertex Freight', desc='The page you were looking for could not be found.', faqs=[], noindex=True,
                  body=[f'<section class="page-hero">{chevrons_bg()}<div class="wrap"><h1>We couldn\'t find that page</h1>'
                        f'<p class="lead">The page may have moved. Try one of these instead, or call us on {P}.</p>'
                        f'<div class="btn-row"><a class="btn btn-primary" href="[[]]">Go to the home page</a><a class="btn btn-ghost" href="[[services]]">See our services</a></div></div></section>',
                        cta_band()])]
    for p in PAGES + extra:
        slug = p['slug']
        fname = 'index.html' if slug == '' else f'{slug}.html'
        canon = clean_url(slug) if slug != '404' else None
        graph = {'@context': 'https://schema.org', '@graph': graph_site + (page_nodes(p, D) if slug != '404' else [])}
        head = [
            '<!DOCTYPE html><html lang="en-AU"><head><meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            f'<title>{html.escape(p["seo_title"])}</title>',
            f'<meta name="description" content="{html.escape(p["desc"])}">',
            '<meta name="robots" content="noindex">' if p.get('noindex') else '',
            f'<link rel="canonical" href="{canon}">' if canon else '',
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Vertex Freight"><meta property="og:locale" content="en_AU">',
            f'<meta property="og:title" content="{html.escape(p["seo_title"])}"><meta property="og:description" content="{html.escape(p["desc"])}">',
            f'<meta property="og:url" content="{canon or D + "/"}"><meta property="og:image" content="{D}/assets/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
            '<meta name="twitter:card" content="summary_large_image">',
            '<link rel="icon" href="assets/favicon-32.png" sizes="32x32"><link rel="icon" href="assets/icon-192.png" sizes="192x192"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">',
            '<meta name="theme-color" content="#1F3149">',
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
            f'<link rel="stylesheet" href="{FONTS}"><link rel="stylesheet" href="assets/style.css">',
            '<link rel="artifact-thumbnail" href="assets/og-image.jpg">' if slug == '' else '',
            f'<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script>',
            '</head><body>',
        ]
        main = body_html(p).replace('{{QUOTE_FORM}}', quote_form('static')).replace('{{DRIVER_FORM}}', driver_form('static'))
        tool_ids = TOOL_RE.findall(main)
        main = TOOL_RE.sub(lambda mt: TOOLS[mt.group(1)](), main)
        scripts = ''.join(f'<script src="assets/tools/{t}.js" defer></script>' for t in tool_ids)
        body = (header_html('static', slug) + '<main id="main">' + main
                + '</main>' + footer_html('2026') + '<script src="assets/site.js"></script>' + scripts + '</body></html>')
        out = ''.join(head) + res_static(body).replace('{ASSET}', 'assets')
        open(f'{STATIC}/{fname}', 'w').write(out)
    # sitemap + robots (for static hosting)
    urls = ''.join(f'<url><loc>{clean_url(p["slug"])}</loc><changefreq>monthly</changefreq><priority>{"1.0" if not p["slug"] else ("0.9" if p.get("service") else "0.7")}</priority></url>' for p in PAGES)
    open(f'{STATIC}/sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(f'{STATIC}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n')


# ------------------------------------------------------------- WordPress build
def build_wp():
    if os.path.exists(THEME):
        shutil.rmtree(THEME)
    os.makedirs(f'{THEME}/assets')
    os.makedirs(f'{THEME}/inc/content')
    for f in os.listdir(ASSETS):
        (shutil.copytree if os.path.isdir(f'{ASSETS}/{f}') else shutil.copy)(f'{ASSETS}/{f}', f'{THEME}/assets/{f}')
    shutil.copy(f'{ROOT}/scripts/site.js', f'{THEME}/assets/site.js')
    shutil.copytree(f'{ROOT}/scripts/tools', f'{THEME}/assets/tools')
    os.makedirs(f'{THEME}/inc/tools')
    for tid, fn in TOOLS.items():
        open(f'{THEME}/inc/tools/{tid}.html', 'w').write(res_wpcontent(fn()))
    shutil.copy(f'{ROOT}/scripts/wp/screenshot.png', f'{THEME}/screenshot.png')
    shutil.copy(f'{ROOT}/scripts/wp/README.txt', f'{THEME}/README.txt')
    theme_head = open(f'{ROOT}/scripts/wp/theme-header.txt').read()
    open(f'{THEME}/style.css', 'w').write(theme_head + open(f'{ROOT}/scripts/style.css').read())
    for f in os.listdir(f'{ROOT}/scripts/wp'):
        if f.endswith('.php'):
            shutil.copy(f'{ROOT}/scripts/wp/{f}', f'{THEME}/{f}')
    if os.path.isdir(f'{ROOT}/scripts/wp/inc'):
        for f in os.listdir(f'{ROOT}/scripts/wp/inc'):
            if f.endswith('.php'):
                shutil.copy(f'{ROOT}/scripts/wp/inc/{f}', f'{THEME}/inc/{f}')
    # header.php / footer.php markup generated from the same chrome as the static site
    asset_php = "<?php echo esc_url( get_template_directory_uri() . '/assets' ); ?>"
    hdr = res_php(header_html('php')).replace('{ASSET}', asset_php)
    ftr = res_php(footer_html("<?php echo esc_html( date_i18n( 'Y' ) ); ?>")).replace('{ASSET}', asset_php)
    for name in ('header.php', 'footer.php'):
        src = open(f'{THEME}/{name}').read()
        src = src.replace('%%HEADER_MARKUP%%', hdr).replace('%%FOOTER_MARKUP%%', ftr)
        open(f'{THEME}/{name}', 'w').write(src)
    # quote form template for the shortcode
    form = res_php(quote_form('wp'))
    open(f'{THEME}/inc/quote-form.html', 'w').write(form)
    # driver application form template for its shortcode (links resolved by vf_resolve_tokens)
    open(f'{THEME}/inc/driver-form.html', 'w').write(res_wpcontent(driver_form('wp')))
    # page content + manifest
    manifest = []
    for i, p in enumerate(PAGES):
        blocks = []
        for sec in p['body']:
            sec = sec.replace('{{QUOTE_FORM}}', '[vertex_quote_form]').replace('{{DRIVER_FORM}}', '[vertex_driver_form]')
            sec = TOOL_RE.sub(lambda mt: '[vf_tool id="%s"]' % mt.group(1), sec)
            blocks.append('<!-- wp:html -->\n' + res_wpcontent(sec) + '\n<!-- /wp:html -->')
        fname = (p['slug'] or 'home') + '.html'
        content = '\n\n'.join(blocks)
        assert '[[' not in content, p['slug']
        open(f'{THEME}/inc/content/{fname}', 'w').write(content)
        manifest.append({
            'slug': p['slug'] or 'home', 'front': p['slug'] == '', 'title': 'Home' if not p['slug'] else p['label'],
            'seo_title': p['seo_title'], 'desc': p['desc'], 'file': fname, 'order': i,
            'schema': json.dumps(page_nodes(p, '{{HOME}}'), ensure_ascii=False),
        })
    open(f'{THEME}/inc/pages.json', 'w').write(json.dumps(manifest, ensure_ascii=False, indent=1))
    open(f'{THEME}/inc/redirects.json', 'w').write(json.dumps(REDIRECTS))
    open(f'{THEME}/inc/site-schema.json', 'w').write(json.dumps(site_nodes('{{HOME}}', '{{ASSETS}}/vertex-freight-logo.png', '{{ASSETS}}/og-image.jpg'), ensure_ascii=False))


if __name__ == '__main__':
    build_static()
    build_wp()
    print('built', len(PAGES), 'pages')
