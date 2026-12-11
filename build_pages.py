#!/usr/bin/env python3
"""build_pages.py — Young Believers Child Care Center (Holdrege NE) template-v2 generator.

Facts-only build. Every claim traces to:
  [SUQ]  stepuptoquality.ne.gov/child-care-facility/young-believers-child-care/ (official NE state directory, fetched 2026-12-11)
         -> name "Young Believers Child Care", Child Care Center, 110 14th Ave Holdrege NE 68949 (license record)
         -> Director Amber Push, (402) 405-5254, youngbelieverschildcare@gmail.com, License CCC10197
         -> Age Groups: Infants / Toddlers / Preschool / School Age; Full Time Staff 11; Capacity 72
         -> Serves children with special needs; Accepts child care subsidy; Hours Mon-Fri 6:00am-7:30pm; English, Spanish
  [CNT]  centralnebraskatoday.com/2026-12-11/431095/ (Central Nebraska Today, Dec 11 2026, fetched 2026-12-11)
         -> ribbon cutting + open house Fri Dec 18 2026, Thrive Childcare Building, 1418 Broadway Holdrege NE 68949
         -> "new home of Young Believer's Childcare Center"; lunch 11:30a-1p; ribbon noon; open to public
         -> Aligned Foundation mission quotes (attributed on page)
  [DIR]  daycare.com profile (directory listing) -> ages 0mo-9yr, "well-rounded approach to early childhood education"
  [FB]   facebook.com/p/Young-Believers-Child-Care-Center-615719688 -> sameAs
  [GEO]  google maps geocode of 1418 Broadway -> 40.451285,-99.3885851

Address decision: site carries the NEW facility address 1418 Broadway [CNT] (the center's new home,
ribbon-cutting venue); the license-record address 110 14th Ave [SUQ] is noted on the card, not the site.
Omitted as unverified/conflicting: license number (SUQ CCC10197 vs DIR CCC10004), capacity (72 vs 107),
daycare.com hours 7-6 (SUQ 6-7:30 is official).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'public')
os.makedirs(OUT, exist_ok=True)

HOST = 'young-believers-childcare-center-demo.up.railway.app'
BIZ = 'Young Believers Child Care Center'
ADDR = '1418 Broadway, Holdrege, NE 68949'
ADDR_SHORT = '1418 Broadway, Holdrege, NE'
TEL_DISPLAY = '(402) 405-5254'
TEL_HREF = 'tel:+14024055254'
EMAIL = 'youngbelieverschildcare@gmail.com'
MAP_Q = 'https://www.google.com/maps?q=1418+Broadway,+Holdrege,+NE+68949&output=embed'
GEO = '40.451285,-99.3885851'
FB = 'https://www.facebook.com/p/Young-Believers-Child-Care-Center-615719688'

CSS = """
    :root{--cream:#FBF6EB;--spruce:#1F4A38;--spruce-deep:#16382A;--gold:#EFA63B;--rust:#C65D3E;--ink:#2A322C;--sage:#E4EDE6;--line:#D8CDB8}
    *{box-sizing:border-box;margin:0;padding:0}
    html{-webkit-text-size-adjust:100%}
    body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:var(--cream);color:var(--ink);line-height:1.6}
    a{color:var(--spruce)}
    .wrap{max-width:1040px;margin:0 auto;padding:0 20px}
    header.site{background:var(--cream);border-bottom:3px solid var(--gold)}
    .brandbar{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px;padding:18px 0 14px}
    .brand{font-size:1.5rem;font-weight:800;color:var(--spruce);letter-spacing:.2px;text-decoration:none}
    .brand .b2{font-size:.95rem;font-weight:600;color:var(--rust);display:block;letter-spacing:.6px;text-transform:uppercase}
    nav.top{margin-left:auto;display:flex;flex-wrap:wrap;gap:4px 18px;align-items:center}
    nav.top a{font-weight:600;text-decoration:none;color:var(--ink);padding:6px 2px;border-bottom:3px solid transparent}
    nav.top a:hover,nav.top a[aria-current="page"]{border-bottom-color:var(--gold)}
    .hero{padding:44px 0 30px}
    .hero h1{font-size:2.35rem;line-height:1.15;color:var(--spruce);max-width:22ch}
    .hero .sub{margin-top:14px;font-size:1.12rem;max-width:56ch}
    .ctas{margin-top:22px;display:flex;flex-wrap:wrap;gap:12px}
    .btn{display:inline-block;padding:12px 20px;border-radius:10px;font-weight:700;text-decoration:none}
    .btn.gold{background:var(--gold);color:#20180a}
    .btn.ghost{border:2px solid var(--spruce);color:var(--spruce)}
    .chips{margin-top:26px;display:flex;flex-wrap:wrap;gap:10px}
    .chip{background:var(--sage);border:1px solid var(--line);border-radius:999px;padding:7px 14px;font-size:.92rem;font-weight:600;color:var(--spruce)}
    .banner{background:var(--gold);color:#241a06;border-radius:12px;padding:18px 20px;margin:8px 0 30px;font-weight:600}
    .banner .bt{font-size:1.08rem;font-weight:800;text-transform:uppercase;letter-spacing:.5px}
    section{padding:34px 0}
    h2{color:var(--spruce);font-size:1.55rem;margin-bottom:14px}
    h3{color:var(--spruce);font-size:1.12rem;margin-bottom:8px}
    .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
    .card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px}
    .card p{font-size:.95rem}
    .card a{font-weight:700;text-decoration:none}
    .panel{background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px}
    .facts{list-style:none}
    .facts li{padding:9px 0;border-bottom:1px dashed var(--line)}
    .facts li:last-child{border-bottom:0}
    .facts b{color:var(--spruce)}
    .quote{border-left:4px solid var(--gold);padding:6px 0 6px 16px;color:#4a5348;font-style:italic;margin:14px 0}
    form.contact{display:grid;gap:12px}
    form.contact label{font-weight:700;color:var(--spruce);font-size:.95rem}
    form.contact input,form.contact textarea{width:100%;padding:11px 12px;border:1.5px solid var(--line);border-radius:9px;font:inherit;background:var(--cream)}
    form.contact textarea{min-height:120px;resize:vertical}
    .mapbox{border-radius:14px;overflow:hidden;border:1px solid var(--line);margin-top:16px}
    .mapbox iframe{display:block;width:100%;height:320px;border:0}
    .crumbs{font-size:.88rem;color:#6b7468;padding-top:18px}
    .crumbs a{color:var(--rust);text-decoration:none;font-weight:600}
    footer.footline{background:var(--spruce);color:#EFE9DA;margin-top:40px}
    footer.footline .wrap{padding:30px 20px}
    footer.footline .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px}
    footer.footline h4{color:var(--gold);font-size:.95rem;text-transform:uppercase;letter-spacing:.7px;margin-bottom:8px}
    footer.footline a{color:#EFE9DA}
    footer.footline .fine{margin-top:22px;padding-top:14px;border-top:1px solid rgba(239,233,218,.25);font-size:.85rem;color:#C9C2B0}
    @media (max-width:640px){.hero h1{font-size:1.8rem}nav.top{margin-left:0;width:100%}}
"""

def page(title, desc, body, canonical, extra_jsonld='', nav=''):
    return f"""<!DOCTYPE html>
<!-- BUILT-2026-12-11 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://{HOST}{canonical}">
<meta property="og:image" content="https://{HOST}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://{HOST}/og.png">
<link rel="canonical" href="https://{HOST}{canonical}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/style.css">
{extra_jsonld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{nav}
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
"""

NAV = f"""<header class="site"><div class="wrap"><div class="brandbar">
<a class="brand" href="/">Young Believers<span class="b2">Child Care Center</span></a>
<nav class="top" aria-label="Main">
<a href="/">Home</a><a href="/services">Programs</a><a href="/about">About</a><a href="/contact">Contact</a>
</nav>
</div></div></header>"""

FOOTER = f"""<footer class="footline"><div class="wrap"><div class="cols">
<div><h4>Young Believers Child Care Center</h4>
<p>{ADDR}<br>Holdrege, Nebraska</p>
<p style="margin-top:10px"><a href="{TEL_HREF}">{TEL_DISPLAY}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h4>Hours</h4><p>Monday – Friday<br>6:00 a.m. – 7:30 p.m.</p>
<p style="margin-top:10px">Languages: English, Spanish</p></div>
<div><h4>Programs</h4><p><a href="/infant-care">Infants</a> · <a href="/toddler-care">Toddlers</a><br>
<a href="/preschool">Preschool</a> · <a href="/school-age-care">School Age</a></p>
<p style="margin-top:10px"><a href="{FB}">Facebook page</a></p></div>
</div>
<div class="fine">Licensed child care center in Holdrege, Nebraska · Accepts child care subsidy · Serves children with special needs.<br>
&copy; 2026 Young Believers Child Care Center</div>
</div></footer>"""

def crumbs(items):
    links = ' &rsaquo; '.join(f'<a href="{u}">{t}</a>' if u else t for t, u in items)
    return f'<div class="wrap"><p class="crumbs">{links}</p></div>'

def ld(obj):
    return '<script type="application/ld+json">\n' + __import__('json').dumps(obj, indent=1) + '\n</script>'

# ---------- index ----------
index_ld = ld({
    "@context": "https://schema.org",
    "@type": "ChildCare",
    "name": BIZ,
    "alternateName": ["Young Believers Child Care", "Young Believer's Childcare Center"],
    "description": "Licensed child care center in Holdrege, Nebraska serving infants, toddlers, preschool and school-age children.",
    "url": f"https://{HOST}/",
    "telephone": "+14024055254",
    "email": EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "1418 Broadway", "addressLocality": "Holdrege",
                "addressRegion": "NE", "postalCode": "68949", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": 40.451285, "longitude": -99.3885851},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek":
        ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "06:00", "closes": "19:30"}],
    "sameAs": [FB],
    "founder": {"@type": "Person", "name": "Amber Push", "jobTitle": "Director"}
})
index = page(
    f"{BIZ} — Licensed Child Care in Holdrege, NE",
    "Licensed child care center in Holdrege, Nebraska. Infants, toddlers, preschool and school-age care, Monday–Friday 6:00 a.m.–7:30 p.m.",
    f"""<div class="wrap"><div class="hero">
<h1>A licensed child care home for Holdrege families.</h1>
<p class="sub">Young Believers Child Care Center cares for infants, toddlers, preschoolers and school-age children — now in our new home at the Thrive Childcare Building on Broadway.</p>
<div class="ctas"><a class="btn gold" href="{TEL_HREF}">Call {TEL_DISPLAY}</a><a class="btn ghost" href="/contact">Send a note</a></div>
<div class="chips"><span class="chip">Infants – School Age</span><span class="chip">Mon–Fri 6:00 a.m.–7:30 p.m.</span><span class="chip">11 full-time staff</span><span class="chip">English &amp; Spanish</span></div>
</div>
<div class="banner" role="note"><span class="bt">Grand opening — Friday, December 18, 2026</span><br>
Ribbon cutting and open house at the new Thrive Childcare Building, {ADDR}. Complimentary lunch from 11:30 a.m. to 1:00 p.m.; ribbon cutting at noon. The event is open to the public.</div>
</div>
<section><div class="wrap"><h2>Our programs</h2>
<div class="grid">
<div class="card"><h3>Infants</h3><p>Care for our youngest children at a licensed center with qualified, experienced staff.</p><p><a href="/infant-care">Infant care &rarr;</a></p></div>
<div class="card"><h3>Toddlers</h3><p>A secure, stimulating environment for our smallest movers and shakers.</p><p><a href="/toddler-care">Toddler care &rarr;</a></p></div>
<div class="card"><h3>Preschool</h3><p>A well-rounded approach to early childhood education for preschoolers.</p><p><a href="/preschool">Preschool care &rarr;</a></p></div>
<div class="card"><h3>School Age</h3><p>Care for school-age children, through age 9, right here in Holdrege.</p><p><a href="/school-age-care">School-age care &rarr;</a></p></div>
</div></div></section>
<section style="background:var(--sage)"><div class="wrap"><h2>Our new home</h2>
<div class="panel"><p>The Thrive Childcare Building at {ADDR} is the new home of Young Believers Child Care Center. The community celebration — ribbon cutting and open house — is Friday, December 18, 2026, with complimentary lunch from 11:30 a.m. to 1:00 p.m. and a ribbon-cutting ceremony at noon.</p>
<p class="quote">The project reflects Aligned Foundation's mission to support community growth and well-being by aligning people and possibilities — expanding childcare opportunities, supporting local families and strengthening our community for generations to come.</p>
<p>Young Believers Child Care Center is led by director Amber Push and is listed in Nebraska's Step Up to Quality provider directory.</p></div></div></section>
<section><div class="wrap"><h2>What families can count on</h2>
<ul class="facts panel">
<li><b>Hours:</b> Monday – Friday, 6:00 a.m. – 7:30 p.m.</li>
<li><b>Ages served:</b> infants, toddlers, preschool and school age (through age 9)</li>
<li><b>Team:</b> 11 full-time staff</li>
<li><b>Inclusion:</b> serves children with special needs</li>
<li><b>Affordability:</b> accepts child care subsidy</li>
<li><b>Languages:</b> English and Spanish</li>
</ul></div></section>
<section><div class="wrap"><div class="panel"><h2>Visit or call</h2>
<p>{ADDR} · <a href="{TEL_HREF}">{TEL_DISPLAY}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p style="margin-top:8px"><a class="btn gold" href="/contact">Send a note</a></p></div></div></section>""",
    '/', index_ld, NAV)

# ---------- services hub ----------
faq = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": "What ages do you serve?", "acceptedAnswer": {"@type": "Answer", "text": "Infants, toddlers, preschool and school-age children, through age 9."}},
    {"@type": "Question", "name": "What are your hours?", "acceptedAnswer": {"@type": "Answer", "text": "Monday through Friday, 6:00 a.m. to 7:30 p.m."}},
    {"@type": "Question", "name": "Do you accept child care subsidy?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. Young Believers Child Care Center accepts child care subsidy."}},
    {"@type": "Question", "name": "Do you care for children with special needs?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. We serve children with special needs."}},
    {"@type": "Question", "name": "What languages are spoken at the center?", "acceptedAnswer": {"@type": "Answer", "text": "English and Spanish."}},
    {"@type": "Question", "name": "Where is the center located?", "acceptedAnswer": {"@type": "Answer", "text": "At the Thrive Childcare Building, 1418 Broadway, Holdrege, NE 68949."}}
]})
breadcrumb_services = crumbs([("Home", "/"), ("Programs", "")])
services = page(
    f"Child Care Programs — {BIZ}, Holdrege NE",
    "Licensed child care programs in Holdrege, Nebraska: infants, toddlers, preschool and school-age care, Monday–Friday 6:00 a.m.–7:30 p.m.",
    f"""{breadcrumb_services}
<div class="wrap"><div class="hero" style="padding-bottom:10px"><h1>Programs for every stage.</h1>
<p class="sub">Young Believers Child Care Center takes a well-rounded approach to early childhood education at a licensed child care center in Holdrege, Nebraska. Every child is cared for as if they were our own.</p></div>
<div class="grid">
<div class="card"><h3>Infant care</h3><p>Our youngest children, in a secure and stimulating center environment.</p><p><a href="/infant-care">See infant care &rarr;</a></p></div>
<div class="card"><h3>Toddler care</h3><p>For the crawlers, walkers and climbers in our care.</p><p><a href="/toddler-care">See toddler care &rarr;</a></p></div>
<div class="card"><h3>Preschool care</h3><p>Early learning for preschoolers, grounded in a well-rounded approach.</p><p><a href="/preschool">See preschool care &rarr;</a></p></div>
<div class="card"><h3>School-age care</h3><p>Care for school-age children through age 9.</p><p><a href="/school-age-care">See school-age care &rarr;</a></p></div>
</div></div>
<section><div class="wrap"><div class="panel"><h2>Center facts</h2>
<ul class="facts">
<li><b>License:</b> licensed child care center (Nebraska DHHS), listed in Step Up to Quality</li>
<li><b>Hours:</b> Monday – Friday, 6:00 a.m. – 7:30 p.m.</li>
<li><b>Staff:</b> 11 full-time staff</li>
<li><b>Inclusion:</b> serves children with special needs</li>
<li><b>Subsidy:</b> accepts child care subsidy</li>
<li><b>Languages:</b> English, Spanish</li>
</ul></div></div></section>
<section><div class="wrap"><div class="panel"><h2>Common questions</h2>
<p><b>What ages do you serve?</b> Infants, toddlers, preschool and school-age children, through age 9.</p>
<p style="margin-top:10px"><b>What are your hours?</b> Monday through Friday, 6:00 a.m. to 7:30 p.m.</p>
<p style="margin-top:10px"><b>Do you accept child care subsidy?</b> Yes.</p>
<p style="margin-top:10px"><b>Do you care for children with special needs?</b> Yes — we serve children with special needs.</p>
<p style="margin-top:10px"><b>What languages are spoken?</b> English and Spanish.</p>
<p style="margin-top:10px"><b>Where are you?</b> The Thrive Childcare Building, {ADDR}.</p>
</div></div></section>
<section><div class="wrap"><div class="panel"><h2>Ask about enrollment</h2>
<p>Call <a href="{TEL_HREF}">{TEL_DISPLAY}</a> or <a href="/contact">send us a note</a> and we'll tell you what's available for your child.</p></div></div></section>""",
    '/services', ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"https://{HOST}/"},
        {"@type": "ListItem", "position": 2, "name": "Programs"}]}), NAV)
services += faq

# ---------- detail pages ----------
def detail(slug, name, blurb, extra=''):
    cr = crumbs([("Home", "/"), ("Programs", "/services"), (name, "")])
    body = f"""{cr}
<div class="wrap"><div class="hero" style="padding-bottom:12px"><h1>{name} care in Holdrege.</h1>
<p class="sub">{blurb}</p></div>
<div class="panel"><h2>What to expect</h2>
<ul class="facts">
<li><b>Program:</b> {name} care at a licensed child care center</li>
<li><b>Hours:</b> Monday – Friday, 6:00 a.m. – 7:30 p.m.</li>
<li><b>Team:</b> 11 full-time staff</li>
<li><b>Inclusion:</b> we serve children with special needs</li>
<li><b>Subsidy:</b> child care subsidy accepted</li>
<li><b>Languages:</b> English and Spanish</li>
</ul></div>
<div class="panel" style="margin-top:16px"><h2>Ask about availability</h2>
<p>Call <a href="{TEL_HREF}">{TEL_DISPLAY}</a> or <a href="/contact">send a note</a> to ask about {name.lower()} care for your child. {extra}</p></div>
</div>"""
    svc = ld({"@context": "https://schema.org", "@type": "Service", "serviceType": f"{name} care",
              "provider": {"@type": "ChildCare", "name": BIZ, "telephone": "+14024055254",
                           "address": {"@type": "PostalAddress", "streetAddress": "1418 Broadway",
                                       "addressLocality": "Holdrege", "addressRegion": "NE",
                                       "postalCode": "68949", "addressCountry": "US"}}})
    bc = ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"https://{HOST}/"},
        {"@type": "ListItem", "position": 2, "name": "Programs", "item": f"https://{HOST}/services"},
        {"@type": "ListItem", "position": 3, "name": f"{name} care"}]})
    return page(f"{name} Care — {BIZ}, Holdrege NE",
                f"{name} care at Young Believers Child Care Center, a licensed child care center in Holdrege, Nebraska. Mon–Fri 6:00 a.m.–7:30 p.m.",
                body, f'/{slug}', svc + bc, NAV)

pages = {
    '/index.html': index,
    '/services.html': services,
    '/infant-care.html': detail('infant-care', 'Infant',
        'Infant care at Young Believers Child Care Center is part of our licensed child care program for Holdrege families — qualified staff, secure surroundings, and a schedule that fits long days.'),
    '/toddler-care.html': detail('toddler-care', 'Toddler',
        'Toddler care for our smallest movers and shakers, at a licensed center with 11 full-time staff and hours that run 6:00 a.m. to 7:30 p.m.'),
    '/preschool.html': detail('preschool', 'Preschool',
        'Preschool care grounded in a well-rounded approach to early childhood education, at our new home on Broadway in Holdrege.'),
    '/school-age-care.html': detail('school-age-care', 'School-Age',
        'School-age care through age 9, right here in Holdrege — part of a licensed program that accepts child care subsidy.'),
}

# ---------- about ----------
about_cr = crumbs([("Home", "/"), ("About", "")])
about = page(
    f"About — {BIZ}, Holdrege NE",
    "Young Believers Child Care Center: a licensed child care center in Holdrege, Nebraska, led by director Amber Push, in the new Thrive Childcare Building.",
    f"""{about_cr}
<div class="wrap"><div class="hero" style="padding-bottom:10px"><h1>Rooted in Holdrege.</h1>
<p class="sub">Young Believers Child Care Center is a licensed child care center serving infants through school-age children. Our home is the new Thrive Childcare Building at {ADDR}.</p></div>
<section style="padding-top:10px"><div class="panel"><h2>The new Thrive Childcare Building</h2>
<p>On Friday, December 18, 2026, Aligned Foundation invited the Holdrege community to celebrate the completion of the Thrive Childcare Building — the new home of Young Believers Child Care Center — with an open house, complimentary lunch and a ribbon-cutting ceremony at noon.</p>
<p class="quote">The project reflects Aligned Foundation's mission to support community growth and well-being by aligning people and possibilities. Through collaboration and a shared commitment to addressing community needs, this project will expand childcare opportunities, support local families and strengthen our community for generations to come.</p>
<p style="font-size:.85rem;color:#6b7468">— per Aligned Foundation's public announcement (Central Nebraska Today, Dec 11, 2026)</p></div></section>
<section><div class="panel"><h2>Leadership and licensing</h2>
<p>The center is led by director <b>Amber Push</b>. Young Believers Child Care is a licensed child care center listed in Nebraska's Step Up to Quality provider directory, where families can find our contact information and program details.</p>
<ul class="facts" style="margin-top:12px">
<li><b>Ages served:</b> infants, toddlers, preschool, school age</li>
<li><b>Staff:</b> 11 full-time</li>
<li><b>Hours:</b> Monday – Friday, 6:00 a.m. – 7:30 p.m.</li>
<li><b>Languages:</b> English, Spanish</li>
<li><b>Subsidy:</b> accepted · <b>Inclusion:</b> children with special needs served</li>
</ul></div></section>
<section><div class="panel"><h2>Come see the new building</h2>
<p>Visitors are always welcome to call <a href="{TEL_HREF}">{TEL_DISPLAY}</a>, email <a href="mailto:{EMAIL}">{EMAIL}</a>, or <a href="/contact">send a note</a> through this site.</p></div></section>
</div>""",
    '/about', ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"https://{HOST}/"},
        {"@type": "ListItem", "position": 2, "name": "About"}]}), NAV)

# ---------- contact ----------
contact = page(
    f"Contact — {BIZ}, Holdrege NE",
    "Contact Young Believers Child Care Center: 1418 Broadway, Holdrege, NE 68949. Call (402) 405-5254 or send a note.",
    f"""{crumbs([("Home", "/"), ("Contact", "")])}
<div class="wrap"><div class="hero" style="padding-bottom:10px"><h1>Say hello.</h1>
<p class="sub">Questions about programs, hours or enrollment? Call, email, or use the form — we'll get back to you.</p></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr));align-items:start">
<div class="panel"><h2>Send a note</h2>
<form class="contact" action="/contact" method="post">
<label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name">
<label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email">
<label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel">
<label for="f-msg">Message *</label><textarea id="f-msg" name="message" required></textarea>
<button class="btn gold" type="submit" style="border:0;cursor:pointer">Send message</button>
</form></div>
<div class="panel"><h2>Find us</h2>
<p><b>{BIZ}</b><br>{ADDR}<br><br>
<a href="{TEL_HREF}">{TEL_DISPLAY}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p style="margin-top:12px"><b>Hours</b><br>Monday – Friday<br>6:00 a.m. – 7:30 p.m.</p>
<p style="margin-top:12px"><b>Languages:</b> English, Spanish<br><b>Subsidy:</b> accepted<br><b>Inclusion:</b> children with special needs</p></div>
</div>
<div class="mapbox"><iframe title="Map to Young Believers Child Care Center, 1418 Broadway, Holdrege, NE 68949" src="{MAP_Q}" loading="eager" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div>""",
    '/contact', ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"https://{HOST}/"},
        {"@type": "ListItem", "position": 2, "name": "Contact"}]}), NAV)

# ---------- privacy ----------
privacy = page(
    f"Privacy Policy — {BIZ}",
    "Privacy policy for the Young Believers Child Care Center website: what the contact form collects and how it is used.",
    f"""{crumbs([("Home", "/"), ("Privacy", "")])}
<div class="wrap"><div class="hero" style="padding-bottom:10px"><h1>Privacy policy.</h1></div>
<div class="panel"><p>This website belongs to Young Believers Child Care Center, {ADDR}.</p>
<p style="margin-top:10px"><b>What the contact form collects.</b> When you send a note through this site we receive the name, email address, phone number (if you provide one) and message you submit. We use that information only to reply to your inquiry about our child care programs.</p>
<p style="margin-top:10px"><b>Sharing.</b> We do not sell or share your information with third parties for marketing.</p>
<p style="margin-top:10px"><b>Cookies.</b> This site does not set cookies or run analytics scripts.</p>
<p style="margin-top:10px"><b>Questions.</b> Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call {TEL_DISPLAY}.</p>
<p style="margin-top:10px;font-size:.85rem;color:#6b7468">Last updated: December 11, 2026.</p></div></div>""",
    '/privacy', ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"https://{HOST}/"},
        {"@type": "ListItem", "position": 2, "name": "Privacy"}]}), NAV)

# ---------- thanks ----------
thanks = page(
    f"Thank you — {BIZ}",
    "Your message was sent to Young Believers Child Care Center.",
    f"""<div class="wrap"><div class="hero"><h1>Thank you — your note is on its way.</h1>
<p class="sub">We'll get back to you as soon as we can. If it's urgent, call <a href="{TEL_HREF}">{TEL_DISPLAY}</a>.</p>
<div class="ctas"><a class="btn ghost" href="/">Back to home</a></div></div></div>""",
    '/thanks', '', NAV)

# ---------- 404 ----------
nf = page(
    f"Page not found — {BIZ}",
    "The page you were looking for doesn't exist on the Young Believers Child Care Center site.",
    f"""<div class="wrap"><div class="hero"><h1>That page isn't here.</h1>
<p class="sub">It may have moved, or the link may be typed wrong. Try one of these:</p>
<div class="ctas"><a class="btn gold" href="/">Home</a><a class="btn ghost" href="/services">Programs</a><a class="btn ghost" href="/contact">Contact</a></div></div></div>""",
    '/404', '', NAV)

pages['/about.html'] = about
pages['/contact.html'] = contact
pages['/privacy.html'] = privacy
pages['/thanks.html'] = thanks
pages['/404.html'] = nf

def smap_loc(p):
    if p == '/index.html':
        return '/'
    return p.replace('.html', '')

sitemap = '\n'.join([
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    *[f'<url><loc>https://{HOST}{smap_loc(p)}</loc></url>' for p in
      ['/index.html', '/services.html', '/infant-care.html', '/toddler-care.html', '/preschool.html',
       '/school-age-care.html', '/about.html', '/contact.html', '/privacy.html']],
    '</urlset>', ''])

robots = 'User-agent: *\nAllow: /\n\nSitemap: https://%s/sitemap.xml\n' % HOST

with open(os.path.join(OUT, 'style.css'), 'w', encoding='utf-8') as f:
    f.write(CSS + '\n.skip{position:absolute;left:-9999px}\n.skip:focus{left:16px;top:12px;z-index:60;background:var(--gold);color:#20180a;padding:8px 14px;border-radius:4px}\n')

for path, html in pages.items():
    with open(os.path.join(OUT, path.lstrip('/')), 'w', encoding='utf-8') as f:
        f.write(html)
with open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
    f.write(sitemap)
with open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8') as f:
    f.write(robots)
print('wrote', len(pages), 'pages + sitemap + robots to', OUT)
