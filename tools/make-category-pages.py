# Regenerate: python tools/make-category-pages.py   (edit the text below, then run it)
# Generates one page per glove category + about.html for the Gloves Galore site.
# Navbar, head assets and footer are copied from connect.html so the pages always match the site.
# The product grid on each page is filled in by build.mjs from Sanity (data-products / data-offset;
# data-category shows that category's own gloves first, when Sanity has any).
import html as _html
import json
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
EMAIL = "connect@glovesgalore.net"
WA_LINK = "https://wa.me/923141632509"

connect = (SITE / "connect.html").read_text(encoding="utf-8")
nav = re.search(r"    <!-- Navbar -->.*?    <!-- /Navbar -->\n", connect, re.S).group(0)
footer = re.search(r"    <!-- Contact Footer -->.*?</footer>\n", connect, re.S).group(0)
head_assets = re.search(r"    <!-- Fonts -->.*?<link rel=\"stylesheet\" href=\"styles.css\">\n", connect, re.S).group(0)
preloader = re.search(r"    <!-- Page Preloader -->.*?\n    </div>\n", connect, re.S).group(0)
preloader_script = ""  # the preloader runs on the home page only (first visit per session)

# ── content ───────────────────────────────────────────────────────────────────
# Every category page: hero, lead, build list, product grid, process, small-orders, FAQ, links.
CATS = [
    dict(
        file="mtb-gloves.html",
        process=[
            ("Send the idea", "A tech pack, a sketch, or photos of the glove your riders are already wearing out. Tell us the trail, we work back from there."),
            ("We sample it", "One pair, built the way you described. Samples are free, you pay only the courier."),
            ("Ride it, then tell us", "Palm too thick on the bar, cuff catching the sleeve, grip print in the wrong place? We change it and re-sample."),
            ("Production and packaging", "The approved pair becomes the standard. Every glove is checked against it, then packed in your branded packaging."),
        ],
        small_order_h2="TWENTY PAIRS OR TWO THOUSAND, <span class=\"outline-text\">SAME ANSWER</span>",
        small_order="A trail crew that wants matching gloves, a bike shop testing its first own-brand run, a brand ordering for a season: we quote all three. Small orders matter to us, because the shop that orders fifty pairs this year is the one ordering five hundred the next.",
        nav="MTB",
        name="MTB gloves",
        title_html="CUSTOM MTB<br><span class=\"outline-text\">GLOVES</span>",
        hero_img="assets/mtb.jpg",
        hero_alt="Mountain biker wearing custom Gloves Galore MTB gloves",
        seo_title="Custom MTB Team Gloves with Your Logo | Gloves Galore",
        description="Custom mountain bike gloves for NICA teams, clubs and brands. Your design and logo, youth to adult sizes, free samples and small team orders.",
        subtitle="Mountain bike and cycling gloves built to your design, in your colours, with your brand on them.",
        lead_h2="MOUNTAIN BIKE GLOVES, MADE TO <span class=\"outline-text\">YOUR SPEC</span>",
        lead=[
            "MTB gloves are what we make most. Trail, enduro, downhill, cross-country: the riding style changes what goes into the glove, so we start from how your riders actually use it instead of from a fixed catalogue.",
            "Send us a tech pack, a rough sketch, or even a glove you already like. We turn it into a sample, you wear it and tell us what to change, and only when you are happy do we move to production. Everything ships out of Sialkot with your brand on it, never ours.",
        ],
        specs_h2="WHAT WE CAN BUILD INTO YOUR <span class=\"outline-text\">MTB GLOVE</span>",
        specs=[
            ("Single-layer palm", "Thin synthetic leather or microfibre palm so the rider feels the bar. We can add extra layers or padding on the heel of the hand if your riders ask for it."),
            ("Silicone grip print", "Grip printed on the fingertips or across the palm for brake-lever control in the wet. Pattern and coverage are yours to choose."),
            ("Touchscreen fingers", "Conductive thread or panels on the index finger and thumb so phones and GPS units work without pulling the glove off."),
            ("Breathable back", "Stretch mesh or four-way stretch fabric on the top of the hand, with perforation where hands run hot."),
            ("Slip-on or closure cuff", "Most MTB gloves go slip-on with a pull tab. We can also build a light hook-and-loop cuff if you want adjustment."),
            ("Full or half finger", "The same design can be produced as a full-finger and a half-finger version so your line looks like one family."),
        ],
        process_h2="FROM IDEA TO <span class=\"outline-text\">BOXED STOCK</span>",
        faq=[
            ("Do you make gloves for NICA and school teams?", "Yes. Most of our team orders this year came from school mountain bike teams, many of them in NICA leagues. One order can have youth and adult sizes, and the riders try free samples first. We are not connected to NICA, we just make the gloves."),
            ("Can you copy a glove we already sell?", "Yes. Send us a pair and we will take it apart, match the pattern and materials, and show you a sample before anything else happens. We can also fix whatever you did not like about it."),
            ("Do you print our logo and make the packaging?", "Yes. Logos go on with sublimation, screen print, silicone or embroidery, and we can supply hang tags, polybags and boxes with your branding."),
            ("What about fabric we cannot find?", "We already work with the usual palm, mesh and stretch materials. If your design needs something we do not keep, we source it for you before sampling."),
        ],
    ),
    dict(
        file="bmx-gloves.html",
        process=[
            ("Send the idea", "Your artwork, a sketch, or a glove you already ride. Team kit colours are enough to start."),
            ("We sample it", "We build one pair to your spec, free. The courier is the only thing you pay for."),
            ("Session it, then tell us", "Ride the sample properly before you approve it. Whatever rips, rubs or slips, we fix on the next one."),
            ("Production and packaging", "Approved sample becomes the benchmark, every pair is checked against it, then packed with your branding."),
        ],
        small_order_h2="TEAM RUNS ARE <span class=\"outline-text\">WELCOME</span>",
        small_order="Most suppliers will not answer an email about twenty pairs. We will. Riders, crews and shops get the same sampling, the same checks and the same packaging as a brand ordering for a whole season. The only difference is the number on the invoice.",
        nav="BMX",
        name="BMX gloves",
        title_html="CUSTOM BMX<br><span class=\"outline-text\">GLOVES</span>",
        hero_img="assets/bmx.jpg",
        hero_alt="BMX rider in a skatepark bowl wearing custom Gloves Galore BMX gloves",
        seo_title="Custom BMX Gloves with Your Logo | Gloves Galore",
        description="Custom BMX gloves for race teams, crews, shops and brands. Park, street and race builds in your colours with your logo. Free samples, small runs welcome.",
        subtitle="Park, street and race gloves for brands, shops and teams, built in your colours.",
        lead_h2="BMX GLOVES THAT SURVIVE <span class=\"outline-text\">THE SESSION</span>",
        lead=[
            "BMX is hard on gloves. Bars, pegs, concrete and the odd crash all land on the same two square inches of palm, so we build BMX gloves with the seams and the palm layout that take that abuse, not the ones that look best on a spec sheet.",
            "We make these for brands, for shops putting out their own line, and for teams who just want twenty pairs in their kit colours. The process is the same either way, and it all runs out of Sialkot: sample first, changes, then production.",
        ],
        specs_h2="WHAT WE CAN BUILD INTO YOUR <span class=\"outline-text\">BMX GLOVE</span>",
        specs=[
            ("Reinforced palm", "A second layer or a wear patch where the bar sits, so the palm does not open up after a few weeks of riding."),
            ("Crash-ready seams", "Flatlock or double-stitched seams at the stress points, kept off the inside of the hand so nothing rubs."),
            ("Printed knuckles", "Sublimated graphics, screen print or a raised silicone print across the back of the hand, good for team colours and sponsor logos."),
            ("Team colourways", "One design, several colourways, no extra tooling. Useful when every rider on the team wants their own look."),
            ("Neoprene cuff", "Low-profile slip-on cuff with a pull tab that stays out of the way of a watch or a wrist brace."),
            ("Half-finger option", "The same pattern cut short for street and park riders who want their fingertips free."),
        ],
        process_h2="FROM IDEA TO <span class=\"outline-text\">BOXED STOCK</span>",
        faq=[
            ("We are a team, not a brand. Is that fine?", "Completely. Small runs are welcome, even a single team's worth of gloves. You get the same sampling and the same production line as a brand order."),
            ("Can we put sponsor logos on them?", "Yes, as many as the design can carry. Sublimation prints full-colour logos with no extra cost per colour."),
            ("How do we send our artwork?", "PDF, AI, PSD or PNG, whatever you have. Upload it on the contact page or send it on WhatsApp and we will tell you if anything needs fixing before printing."),
        ],
    ),
    dict(
        file="mx-gloves.html",
        process=[
            ("Send the idea", "Kit artwork, a tech pack, or the glove your team rode last season and wants improved."),
            ("We sample it", "A free sample with your graphics printed on it, so you see the colours on fabric and not on a screen."),
            ("Ride a moto, then tell us", "Knuckle too stiff, cuff fighting the brace, print cracking? Tell us and we rebuild it."),
            ("Production and packaging", "Every pair matched to the approved sample, checked, then packed in your boxes or polybags."),
        ],
        small_order_h2="ONE TEAM IS A <span class=\"outline-text\">REAL ORDER</span>",
        small_order="Race teams, clubs and privateer riders order small and order often. We take those runs seriously, because the glove your riders wear at a national is the best advertising your brand will ever get. Tell us the number you actually need and we quote that number.",
        nav="MX",
        name="MX gloves",
        title_html="MOTOCROSS<br><span class=\"outline-text\">GLOVES</span>",
        hero_img="assets/mx.jpg",
        hero_alt="Motocross rider on a dirt bike wearing custom Gloves Galore MX gloves",
        seo_title="Custom Motocross Gloves with Your Logo | Gloves Galore",
        description="Custom motocross gloves for race teams, dealers and brands: knuckle protection, reinforced palms, your graphics and logo. Free samples, small runs welcome.",
        subtitle="Dirt, dust and full throttle: motocross gloves built around your graphics.",
        lead_h2="MOTOCROSS GLOVES FOR <span class=\"outline-text\">YOUR BRAND</span>",
        lead=[
            "MX gloves have to do two jobs at once: keep the rider's grip on a bike that fights back, and take a hit from roost, a branch or the ground. We build the protection into the pattern rather than gluing it on at the end, so the glove still closes around the grip.",
            "Graphics matter as much as construction in motocross. Sublimation lets us print your full kit design across the back of the hand, so gloves, jersey and pants finally match, printed and stitched here in Sialkot.",
        ],
        specs_h2="WHAT WE CAN BUILD INTO YOUR <span class=\"outline-text\">MX GLOVE</span>",
        specs=[
            ("Knuckle protection", "TPR or moulded knuckle guards, or a lighter padded knuckle if your riders prefer feel over armour."),
            ("Reinforced palm", "Synthetic leather palm with extra layers at the thumb crotch and heel, the two places MX gloves fail first."),
            ("Full-kit graphics", "Sublimated prints that match your jersey and pants, edge to edge, in any number of colours."),
            ("Adjustable cuff", "Hook-and-loop closure or a slip-on cuff, sized to sit under or over a boot-style wrist brace."),
            ("Vented top", "Perforated panels and mesh gussets between the fingers to move heat out on long motos."),
            ("Pre-curved fingers", "Panels cut on a curve so the hand sits closed on the grip instead of fighting the glove."),
        ],
        process_h2="FROM IDEA TO <span class=\"outline-text\">BOXED STOCK</span>",
        faq=[
            ("Can you match our jersey artwork?", "Yes. Send the artwork files you use for the kit and we will lay them onto the glove pattern, then show you a print proof and a sample."),
            ("Do you do youth sizes?", "Yes. Sizes from youth up to XXL, and we can grade a pattern to whatever size chart you already use."),
        ],
    ),
    dict(
        file="gym-gloves.html",
        process=[
            ("Send the idea", "Your logo and the kind of lifting your members do. That is enough for a first sample."),
            ("We sample it", "A free pair in the padding and the size you asked for, so you can put it on a bar before deciding."),
            ("Lift in it, then tell us", "Padding too soft, wrap too tight, glove hard to pull off between sets? We adjust and re-sample."),
            ("Production and packaging", "Production matched to the approved sample, checked pair by pair, then packed retail-ready with your branding."),
        ],
        small_order_h2="ONE GYM IS <span class=\"outline-text\">ENOUGH</span>",
        small_order="You do not need a warehouse to start selling your own gloves. A single gym's stock, a coach's first branded run, a supplement brand testing merch: all of it is a real order here. Start small, see how they sell, then come back for more.",
        nav="Gym",
        name="gym gloves",
        title_html="GYM &amp; LIFTING<br><span class=\"outline-text\">GLOVES</span>",
        hero_img="assets/gym-gloves.png",
        hero_alt="Athlete in a gym wearing custom Gloves Galore weightlifting gloves",
        seo_title="Custom Gym &amp; Lifting Gloves with Your Logo | Gloves Galore",
        description="Custom gym and weightlifting gloves for gyms, coaches and fitness brands: padded palms, wrist wraps, your logo and packaging. Free samples.",
        subtitle="Lifting gloves for gyms, coaches and fitness brands, your logo, your packaging.",
        lead_h2="LIFTING GLOVES FOR GYMS AND <span class=\"outline-text\">FITNESS BRANDS</span>",
        lead=[
            "Gym gloves live or die on the palm. Too thick and the bar feels far away, too thin and the calluses come back. We build the padding around what your members actually lift, and we can make the same design in a padded and an unpadded version.",
            "This is the category where branding pays off fastest: gyms, coaches and supplement brands put their logo on a glove their members wear three times a week. We handle the glove, the print and the packaging, and ship it from Sialkot.",
        ],
        specs_h2="WHAT WE CAN BUILD INTO YOUR <span class=\"outline-text\">GYM GLOVE</span>",
        specs=[
            ("Padded or flat palm", "Foam or gel padding where the bar sits, or a single-layer palm for lifters who want to feel the knurling."),
            ("Wrist wrap", "An integrated wrap that pulls tight over the wrist for pressing, or a plain short cuff if you want a simpler glove."),
            ("Anti-slip palm", "Silicone print or textured synthetic leather so the bar does not roll in a sweaty hand."),
            ("Pull-off tabs", "Finger loops or tabs so the glove comes off between sets without a fight."),
            ("Breathable back", "Mesh top panels and open knuckles to keep hands cool through a session."),
            ("Your branding", "Logo on the cuff, the palm or the wrist wrap, plus branded polybags or boxes for retail shelves."),
        ],
        process_h2="FROM IDEA TO <span class=\"outline-text\">BOXED STOCK</span>",
        faq=[
            ("We are one gym, we do not need thousands of pairs.", "That is fine. We take small orders, including a single gym's stock."),
            ("Can you make them for women's sizes too?", "Yes. We grade patterns from XS upward rather than shrinking a men's glove, which is what usually makes small sizes fit badly."),
            ("Do you supply retail packaging?", "Yes: hang tags, polybags, boxes and barcode labels with your artwork, ready for a shelf."),
        ],
    ),
    dict(
        file="ski-gloves.html",
        process=[
            ("Send the idea", "The warmth level, the price you need to hit, and any glove you want it to feel like."),
            ("We sample it", "A free sample built with the insulation and shell you chose, so you can judge the warmth for yourself."),
            ("Wear it out, then tell us", "Cuff too short over the jacket, liner pulling out with your hand, palm too stiff in the cold? We fix it."),
            ("Production and packaging", "Approved sample sets the standard, every pair checked, then packed in your branded packaging."),
        ],
        small_order_h2="SMALL SEASON RUNS, <span class=\"outline-text\">NO PROBLEM</span>",
        small_order="Snow brands order once a year and cannot afford to be stuck with dead stock. We will run a small first season with you and scale it when the sell-through tells you to, instead of forcing a thousand pairs into your storeroom up front.",
        nav="Ski",
        name="ski gloves",
        title_html="SKI &amp; SNOW<br><span class=\"outline-text\">GLOVES</span>",
        hero_img="assets/skiing-gloves.png",
        hero_alt="Skier on a snowy slope wearing custom Gloves Galore ski gloves",
        seo_title="Custom Ski &amp; Snowboard Gloves with Your Logo | Gloves Galore",
        description="Custom ski and snowboard gloves for clubs, schools and brands: insulation, waterproof membranes, gauntlet cuffs and your branding. Free samples.",
        subtitle="Insulated ski and snowboard gloves, built warm and built to your design.",
        lead_h2="SKI AND SNOWBOARD GLOVES, <span class=\"outline-text\">YOUR WAY</span>",
        lead=[
            "A snow glove is really three gloves in one: the shell, the insulation and the lining. Change any of them and the glove becomes warmer, thinner or cheaper, so we start by asking what your customers ski in and where you want to sit on price.",
            "We build both gloves and mitts, short-cuff and gauntlet, in the same design language so a line looks consistent on a shop wall. All of it is made to order in Sialkot, Pakistan.",
        ],
        specs_h2="WHAT WE CAN BUILD INTO YOUR <span class=\"outline-text\">SNOW GLOVE</span>",
        specs=[
            ("Insulation to your warmth level", "Different weights of synthetic insulation, so you can offer a spring glove and a deep-winter glove from one pattern."),
            ("Waterproof and breathable", "A waterproof insert or coated shell fabric, with taped or sealed seams where the design needs it."),
            ("Gauntlet or short cuff", "A long cuff with a drawcord that goes over the jacket, or a short cuff that tucks under it."),
            ("Leather or synthetic palm", "Goat leather or a synthetic palm with reinforcement where poles, edges and lift bars wear it down."),
            ("Wrist leash and nose wipe", "The small details people judge a snow glove by: leashes, clips to pair the gloves, and a soft wipe panel on the thumb."),
            ("Mitt version", "The same shell and graphics built as a mitt, which is usually the warmest thing on your range."),
        ],
        process_h2="FROM IDEA TO <span class=\"outline-text\">BOXED STOCK</span>",
        faq=[
            ("Can you hit a target price?", "Usually, yes. Tell us the price you need to land on and we will show you which materials and construction get you there, and what you give up."),
            ("Do you make mitts and kids' sizes?", "Yes, both, from the same design so your line stays consistent."),
            ("Can we test a sample before ordering?", "That is exactly how we work. Samples are free, you only pay the courier, and nothing goes into production until you approve one."),
        ],
    ),
]

# Default wording; each category overrides it below so no two pages read the same.
PROCESS = [
    ("Tell us the idea", "A tech pack, a sketch on paper, photos, or a glove you already own. Whatever you have is enough to start."),
    ("We sample it", "We build one pair the way you described it. Samples are free, you pay only the courier."),
    ("You change what you want", "Palm too thick, cuff too short, colour off? We adjust and re-sample until the glove is right."),
    ("Production and packaging", "Approved sample goes into production, every pair is checked, then packed in your branded packaging and shipped."),
]

SMALL_ORDER = (
    "SMALL ORDERS, <span class=\"outline-text\">WELCOME</span>",
    "Most suppliers will not talk to you under a thousand pairs. We will. A single team, a gym, a shop testing its first own-brand glove. We take the small order and we take it seriously, because small orders turn into repeat orders. Tell us how many you actually need and we will quote that number.",
)


def esc(s):
    return _html.escape(str(s), quote=False)


def process_for(cat):
    return cat.get("process", PROCESS)


def hero(cat):
    return f"""    <section class="cat-hero">
        <img class="cat-hero-img" src="{cat['hero_img']}" alt="{esc(cat['hero_alt'])}" fetchpriority="high" decoding="async"{(' style="object-position: ' + cat['hero_pos'] + '"') if cat.get('hero_pos') else ''}>
        <div class="cat-hero-shade" aria-hidden="true"></div>
        <div class="cat-hero-content">
            <span class="connect-eyebrow">{cat.get("eyebrow", "Custom manufacturing")}</span>
            <h1 class="connect-title">{cat['title_html']}</h1>
            <p class="connect-subtitle">{esc(cat['subtitle'])}</p>
            <div class="cat-hero-actions">
                <a class="btn-explore" href="connect.html">{cat.get("cta", "Get a free sample")} <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
                <a class="btn-primary" href="{WA_LINK}" target="_blank" rel="noopener noreferrer">WhatsApp us</a>
            </div>
        </div>
    </section>
"""


def specs_html(items):
    return "\n".join(
        f"""                <li class="cat-spec">
                    <h3>{esc(t)}</h3>
                    <p>{esc(d)}</p>
                </li>"""
        for t, d in items
    )


def process_html(steps=None):
    steps = steps or PROCESS
    return "\n".join(
        f"""                <li class="cat-step">
                    <span class="cat-step-num" aria-hidden="true">{i + 1:02d}</span>
                    <h3>{esc(t)}</h3>
                    <p>{esc(d)}</p>
                </li>"""
        for i, (t, d) in enumerate(steps)
    )


def faq_html(items):
    return "\n".join(
        f"""                <details class="cat-faq-item">
                    <summary><h3>{esc(q)}</h3><span class="cat-faq-icon" aria-hidden="true"></span></summary>
                    <p>{esc(a)}</p>
                </details>"""
        for q, a in items
    )


def links_html(current):
    others = [c for c in CATS if c["file"] != current] if current else CATS
    links = "\n".join(
        f'                <a class="cat-link" href="{c["file"]}">{esc(c["nav"])} gloves</a>' for c in others
    )
    if current != KITS_FILE:
        links += f'\n                <a class="cat-link" href="{KITS_FILE}">Cycling kits</a>'
    if current != TEAM_FILE:
        links += f'\n                <a class="cat-link" href="{TEAM_FILE}">Team gloves</a>'
    if current != SIZE_FILE:
        links += f'\n                <a class="cat-link" href="{SIZE_FILE}">Size guide</a>'
    return links


KITS_FILE = "cycling-kits.html"
TEAM_FILE = "team-gloves.html"
SIZE_FILE = "size-guide.html"


# The plain facts a buyer asks before anything else. Same on every category page.
ORDER_FACTS = [
    ("Order size", "Small orders welcome. One team's worth of gloves is a real order here."),
    ("Sample", "Free, made and shipped within 4 days. You pay only the courier and get the tracking number."),
    ("Design fee", "None. We turn your sketch, tech pack or old glove into the pattern ourselves."),
    ("Materials we use most", "Amara synthetic suede for palms, Lycra for stretch backs and Neoprene for cuffs. Other fabrics are sourced on request."),
    ("Branding", "Sublimation, screen print, silicone print or embroidery, plus your own hang tags, polybags and boxes."),
    ("Production date", "Given with your quote, so you know when the stock is ready."),
]

COMMON_FAQ = [
    ("Do you take small orders?", "Yes. Tell us how many pairs you actually need, one team or a full season of stock, and we quote that number."),
    ("How long does a sample take?", "The sample is made and shipped within 4 days once the design is agreed. It is free, you pay only the courier, and we send you the tracking number."),
    ("How much do custom gloves cost?", "It depends on the glove: the palm material, the print method, the number of colours, any padding or protection, and how many pairs you order. Send us the design and the quantity and we quote that exact glove. There is no design fee."),
]


def faq_items(cat):
    return cat["faq"] + COMMON_FAQ


def faq_json_ld(cat):
    """FAQPage markup: no rich result any more, but it tells Google and AI answers what each FAQ says."""
    qa = ",".join(
        '{"@type":"Question","name":' + json.dumps(q) + ',"acceptedAnswer":{"@type":"Answer","text":' + json.dumps(a) + '}}'
        for q, a in faq_items(cat)
    )
    return '<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' + qa + ']}</script>'


def json_ld(cat):
    """Service + breadcrumb, so Google can tell these pages apart from the home page."""
    name = esc(cat["name"])
    return (
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"Service",'
        f'"serviceType":"Custom {name} manufacturing",'
        f'"name":"Custom {name} manufacturing",'
        f'"description":"{esc(cat["description"])}",'
        '"provider":{"@type":"Organization","name":"Gloves Galore","url":"{{SITE_URL}}/",'
        '"address":{"@type":"PostalAddress","addressLocality":"Sialkot","addressRegion":"Punjab","addressCountry":"PK"}},'
        '"areaServed":"Worldwide",'
        f'"url":"{{{{SITE_URL}}}}/{cat["file"]}"'
        "}</script>\n    "
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        '{"@type":"ListItem","position":1,"name":"Home","item":"{{SITE_URL}}/"},'
        f'{{"@type":"ListItem","position":2,"name":"{esc(cat["nav"])} gloves","item":"{{{{SITE_URL}}}}/{cat["file"]}"}}'
        "]}</script>" + chr(10) + "    "
        + faq_json_ld(cat)
    )


def shell(file, seo_title, description, jsonld, body):
    return f"""<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{seo_title}</title>
    <meta name="description" content="{_html.escape(description, quote=True)}">
    <meta name="theme-color" content="#0D0D0D">
    <link rel="canonical" href="{{{{SITE_URL}}}}/{file}">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Gloves Galore">
    <meta property="og:title" content="{seo_title}">
    <meta property="og:description" content="{_html.escape(description, quote=True)}">
    <meta property="og:url" content="{{{{SITE_URL}}}}/{file}">
    <meta property="og:image" content="{{{{SITE_URL}}}}/assets/og-image.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    {jsonld}
    <!-- favicon package from RealFaviconGenerator (files live in favicon/, build copies them to the site root) -->
    <link rel="icon" type="image/png" href="/favicon-96x96.png" sizes="96x96" />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <link rel="shortcut icon" href="/favicon.ico" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <link rel="manifest" href="/site.webmanifest" />
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{head_assets}{preloader_script}</head>

<body>
{preloader}
{nav}
    <main class="cat-page">
{body}
    </main>

{footer}
    <!-- GSAP Core & ScrollTrigger -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
    <!-- Lenis Smooth Scroll -->
    <script src="https://unpkg.com/lenis@1.1.18/dist/lenis.min.js"></script>
    <!-- Custom Scripts -->
    <script src="app.js"></script>
</body>

</html>
"""


# Real photos from our own workshop (assets/workshop/). key -> (file, width, height, alt, caption)
WORKSHOP = {
    "machines": ("assets/workshop/sewing-machines.webp", 1889, 832,
                 "Two Juki sewing machines on white tables in the Gloves Galore workshop",
                 "Our stitching tables. Every pair is sewn here, by us."),
    "gloves": ("assets/workshop/finished-gloves.webp", 1882, 836,
               "Three finished pairs of Gloves Galore gloves in red, lime and black laid out on a sewing machine table",
               "Finished pairs from our own range, on the table they were stitched at."),
    "packing": ("assets/workshop/packing-table.webp", 1536, 665,
                "Finished black winter gloves stacked on a packing table beside polybagged pairs and a carton",
                "Finished pairs, checked and packed in our workshop."),
}

# Which workshop photo sits under the process steps on each category page.
CAT_PHOTO = {
    "mtb-gloves.html": "gloves",
    "bmx-gloves.html": "gloves",
    "mx-gloves.html": "machines",
    "gym-gloves.html": "machines",
    "ski-gloves.html": "packing",
}


def photo_html(key, wide=False):
    src, w, h, alt, cap = WORKSHOP[key]
    cls = "ws-photo ws-photo--wide" if wide else "ws-photo"
    return f"""            <figure class="{cls}">
                <img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">
                <figcaption>{esc(cap)}</figcaption>
            </figure>"""


def category_page(cat, offset):
    lead = "\n".join(f"                <p>{esc(p)}</p>" for p in cat["lead"])
    body = f"""{hero(cat)}
    <section class="cat-section">
        <div class="cat-shell cat-shell--narrow">
            <h2 class="cat-h2">{cat['lead_h2']}</h2>
            <div class="cat-lead">
{lead}
            </div>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell">
            <h2 class="cat-h2">{cat['specs_h2']}</h2>
            <ul class="cat-specs">
{specs_html(cat['specs'])}
            </ul>
        </div>
    </section>

    <section class="cat-section">
        <div class="cat-shell">
            <h2 class="cat-h2">FROM OUR OWN <span class="outline-text">RANGE</span></h2>
            <p class="cat-note">These are gloves we have already built. Any one of them can be rebuilt in your colours, your materials and your branding, or we can start from a blank sheet.</p>
            <div class="helmet-grid" data-products="4" data-offset="{offset}" data-category="{cat["file"].split("-")[0]}"></div>
            <a class="cat-more" href="index.html#work">See the full range <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell">
            <h2 class="cat-h2">{cat['process_h2']}</h2>
            <ol class="cat-steps">
{process_html(process_for(cat))}
            </ol>
{photo_html(CAT_PHOTO[cat['file']]) if cat['file'] in CAT_PHOTO else ''}
        </div>
    </section>

    <section class="cat-section">
        <div class="cat-shell cat-shell--narrow">
            <h2 class="cat-h2">{cat.get("small_order_h2", SMALL_ORDER[0])}</h2>
            <div class="cat-lead">
                <p>{esc(cat.get("small_order", SMALL_ORDER[1]))}</p>
            </div>
            <ul class="cat-specs cat-specs--facts">
{specs_html(ORDER_FACTS)}
            </ul>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell cat-shell--narrow">
            <h2 class="cat-h2">QUESTIONS WE GET <span class="outline-text">A LOT</span></h2>
            <div class="cat-faq">
{faq_html(faq_items(cat))}
            </div>
        </div>
    </section>

    <section class="cat-section">
        <div class="cat-shell">
            <h2 class="cat-h2">WE ALSO BUILD</h2>
            <div class="cat-links">
{links_html(cat['file'])}
                <a class="cat-link" href="about.html">About us</a>
            </div>
            <div class="cat-cta">
                <div>
                    <h3>Ready to see a sample?</h3>
                    <p>Tell us what you ride, what you sell and how many you need. A real person replies, not a form robot.</p>
                </div>
                <div class="cat-cta-actions">
                    <a class="btn-explore" href="connect.html">Start your order <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
                    <a class="btn-primary" href="mailto:{EMAIL}">Email us</a>
                </div>
            </div>
        </div>
    </section>
"""
    return shell(cat["file"], cat["seo_title"], cat["description"], json_ld(cat), body)


ABOUT_LEAD = [
    "Gloves Galore makes custom gloves for other people's brands, teams and shops. We do not sell a range under our own name. Your logo is the only one on the finished pair.",
    "We are based in Sialkot, Pakistan, where sports gear has been made for over a century. We do the whole glove ourselves: design, patterns, cutting, stitching, printing, checking and packing, so when you ask for a change, it is us making it, not a middleman passing the message on. One thing we do differently from the big names here: we take the small orders too.",
]

ABOUT_BLOCKS = [
    ("What we make", "Gloves for mountain biking, BMX, motocross, the gym and the snow, in full-finger and half-finger versions, for men, women and kids. If a glove can be cut and stitched, we can quote it."),
    ("Who we work with", "Brands putting out a line, bike and gym shops starting their own label, race teams who need twenty matching pairs, and people who have an idea and no way to make it. All of them get the same process."),
    ("How we price", "Materials plus work. Tell us the quantity you actually need and the price you want to land on, and we will tell you honestly what is possible at that number."),
    ("Materials", "The usual palm, mesh and stretch materials we already work with. If your design needs a fabric, insulation or hardware we do not keep, we source it for you before sampling instead of pushing you toward what is easy for us."),
    ("Samples", "Samples are free. You pay the courier, we pay for the glove. Nothing goes into production until you have held the sample and said yes."),
    ("Quality control", "Every pair is checked before it is packed: stitching, print, sizing and the small things that make a customer send a glove back."),
]


def about_page():
    lead = "\n".join(f"                <p>{esc(p)}</p>" for p in ABOUT_LEAD)
    blocks = "\n".join(
        f"""                <li class="cat-spec">
                    <h3>{esc(t)}</h3>
                    <p>{esc(d)}</p>
                </li>"""
        for t, d in ABOUT_BLOCKS
    )
    jsonld = (
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"AboutPage","name":"About Gloves Galore",'
        '"url":"{{SITE_URL}}/about.html",'
        '"mainEntity":{"@type":"Organization","name":"Gloves Galore","url":"{{SITE_URL}}/",'
        '"logo":"{{SITE_URL}}/assets/logo.png",'
        '"description":"Private-label glove manufacturer in Sialkot, Pakistan for MTB, BMX, motocross, gym and ski brands.",'
        '"address":{"@type":"PostalAddress","addressLocality":"Sialkot","addressRegion":"Punjab","addressCountry":"PK"},'
        '"telephone":"+92 314 1632509"}}</script>'
    )
    body = f"""    <section class="cat-hero cat-hero--plain">
        <div class="cat-hero-content">
            <span class="connect-eyebrow">About us</span>
            <h1 class="connect-title">WE MAKE GLOVES<br><span class="outline-text">FOR YOUR BRAND</span></h1>
            <p class="connect-subtitle">Custom gloves built to your design and sold under your name, not ours.</p>
        </div>
    </section>

    <section class="cat-section">
        <div class="cat-shell cat-shell--narrow">
            <div class="cat-lead">
{lead}
            </div>
        </div>
    </section>

    <section class="cat-section">
        <div class="cat-shell">
            <h2 class="cat-h2">INSIDE OUR <span class="outline-text">WORKSHOP</span></h2>
            <div class="ws-grid">
{photo_html("machines", wide=True)}
{photo_html("gloves")}
{photo_html("packing")}
            </div>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell">
            <h2 class="cat-h2">HOW WE <span class="outline-text">WORK</span></h2>
            <ul class="cat-specs">
{blocks}
            </ul>
        </div>
    </section>

    <section class="cat-section">
        <div class="cat-shell">
            <h2 class="cat-h2">FROM IDEA TO <span class="outline-text">BOXED STOCK</span></h2>
            <ol class="cat-steps">
{process_html()}
            </ol>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell">
            <h2 class="cat-h2">WHAT WE BUILD</h2>
            <div class="cat-links">
{links_html(None)}
            </div>
            <div class="cat-cta">
                <div>
                    <h3>Talk to us</h3>
                    <p>WhatsApp, email or the contact form, whichever is easiest.</p>
                </div>
                <div class="cat-cta-actions">
                    <a class="btn-explore" href="connect.html">Start your order <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
                    <a class="btn-primary" href="{WA_LINK}" target="_blank" rel="noopener noreferrer">WhatsApp us</a>
                </div>
            </div>
        </div>
    </section>
"""
    return shell(
        "about.html",
        "About Gloves Galore | Custom Glove Manufacturer in Sialkot",
        "Gloves Galore makes custom gloves in Sialkot, Pakistan for teams, clubs, shops and brands: MTB, BMX, motocross, gym and ski. Free samples, small orders.",
        jsonld,
        body,
    )


# ── cycling kits page ─────────────────────────────────────────────────────────
# Jersey + padded shorts designs (images in assets/kits/, cut out of the approved designs in
# gloves-galore-marketing/jersey/kit-designs/final/). Card shows the jersey, hover shows the shorts.
KITS = [
    ("Slipstream", "kit1"),
    ("Static", "kit3"),
    ("Arrowhead", "kit4"),
    ("Fade", "kit5"),
]

KIT_SPECS = [
    ("Full-length front zip", "The jersey opens all the way down, with a stand collar and raglan sleeves."),
    ("All-over sublimated print", "The design is printed into the fabric edge to edge, so front, back and sleeves carry it without seams breaking the lines."),
    ("Padded shorts", "Cycling shorts with a chamois pad, a wide waistband and grippers on the leg bands."),
    ("Print that matches", "The shorts take the same graphics on the side panels, and the same print can go on your gloves."),
    ("Your colours, your logo", "Any design here can be rebuilt in your team colours with your logo, or we start from your own sketch."),
]

KIT_STEPS = [
    ("Pick a design or send yours", "Start from one of the kits below, a jersey you already wear, or a rough sketch with your colours and logo."),
    ("We lay it out", "You get the jersey, shorts and gloves shown together in your colours before anything is printed."),
    ("Sizes and numbers", "Send us the sizes and how many of each you need, and we quote that exact kit."),
    ("Production", "Once you approve the layout, the kit goes into production with your branding on it."),
]

KIT_FAQ = [
    ("Can the gloves match the jersey?", "Yes. We design the gloves, the jersey and the shorts as one kit, so the same print and colours run across all three."),
    ("Can we use our own design?", "Yes. Send us your artwork, a jersey you like or a sketch, and we lay it out on the jersey and shorts for you to check."),
    ("How much does a kit cost?", "It depends on the pieces, the print and how many you order. Send us the design and the numbers and we quote that exact kit."),
]


def kit_cards():
    cards = []
    for name, key in KITS:
        cards.append(f"""                <article class="hg-item">
                    <svg class="hg-border hg-border--base" viewBox="0 0 407 411" preserveAspectRatio="none" aria-hidden="true"><path class="n-desk" d="M8 1h390.89a7 7 0 0 1 7 7v356.983a7 7 0 0 1-7 7H263.329a23.999 23.999 0 0 0-18.766 9.038l-16.499 20.694A21.999 21.999 0 0 1 210.862 410H8a7 7 0 0 1-7-7V8a7 7 0 0 1 7-7Z"/><path class="n-wide" d="M8 1h390.89a7 7 0 0 1 7 7v356.983a7 7 0 0 1-7 7H150a23.999 23.999 0 0 0-18.766 9.038l-16.499 20.694A21.999 21.999 0 0 1 97.533 410H8a7 7 0 0 1-7-7V8a7 7 0 0 1 7-7Z"/></svg>
                    <svg class="hg-border hg-border--lime" viewBox="0 0 407 411" preserveAspectRatio="none" aria-hidden="true"><path class="n-desk" d="M8 1h390.89a7 7 0 0 1 7 7v356.983a7 7 0 0 1-7 7H263.329a23.999 23.999 0 0 0-18.766 9.038l-16.499 20.694A21.999 21.999 0 0 1 210.862 410H8a7 7 0 0 1-7-7V8a7 7 0 0 1 7-7Z"/><path class="n-wide" d="M8 1h390.89a7 7 0 0 1 7 7v356.983a7 7 0 0 1-7 7H150a23.999 23.999 0 0 0-18.766 9.038l-16.499 20.694A21.999 21.999 0 0 1 97.533 410H8a7 7 0 0 1-7-7V8a7 7 0 0 1 7-7Z"/></svg>
                    <a class="hg-link" href="connect.html" aria-label="Ask about the {esc(name)} cycling kit"></a>
                    <div class="hg-media has-alt">
                        <img src="assets/kits/{key}-jersey.png" alt="{esc(name)} cycling jersey by Gloves Galore" loading="lazy" decoding="async" width="1000" height="1000">
                        <img class="hg-img-alt" src="assets/kits/{key}-shorts.png" alt="{esc(name)} padded cycling shorts by Gloves Galore" loading="lazy" decoding="async" width="1000" height="1000">
                    </div>
                    <a class="hg-label" href="connect.html"><span class="hg-name">{esc(name)}</span><span class="hg-year">2026</span></a>
                </article>""")
    return "\n".join(cards)


def kits_page():
    cat = dict(
        file=KITS_FILE,
        title_html="CYCLING<br><span class=\"outline-text\">KITS</span>",
        hero_img="assets/kits/kits-hero.jpg",
        hero_alt="Mountain biker in a black and lime Gloves Galore jersey, padded shorts and Volt Arrow gloves",
        subtitle="Jerseys and padded shorts in your colours, designed to match your team gloves.",
        cta="Ask for a kit quote",
        hero_pos="60% 12%",
    )
    description = "Custom cycling jerseys and padded shorts with an all-over sublimated print, designed as one kit with your team gloves. Your colours, your logo."
    seo_title = "Custom Cycling Jerseys and Shorts for Teams | Gloves Galore"
    faq_cat = dict(faq=KIT_FAQ)
    qa = ",".join(
        '{"@type":"Question","name":' + json.dumps(q) + ',"acceptedAnswer":{"@type":"Answer","text":' + json.dumps(a) + '}}'
        for q, a in KIT_FAQ
    )
    jsonld = (
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"Service",'
        '"serviceType":"Custom cycling kit manufacturing","name":"Custom cycling jerseys and shorts",'
        f'"description":"{esc(description)}",'
        '"provider":{"@type":"Organization","name":"Gloves Galore","url":"{{SITE_URL}}/"},'
        '"areaServed":"Worldwide",'
        f'"url":"{{{{SITE_URL}}}}/{KITS_FILE}"'
        "}</script>\n    "
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        '{"@type":"ListItem","position":1,"name":"Home","item":"{{SITE_URL}}/"},'
        f'{{"@type":"ListItem","position":2,"name":"Cycling kits","item":"{{{{SITE_URL}}}}/{KITS_FILE}"}}'
        "]}</script>\n    "
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' + qa + ']}</script>'
    )
    body = f"""{hero(cat)}
    <section class="cat-section">
        <div class="cat-shell cat-shell--narrow">
            <h2 class="cat-h2">THE FULL KIT, NOT JUST <span class="outline-text">THE GLOVES</span></h2>
            <div class="cat-lead">
                <p>A team reads as one when the gloves, the jersey and the shorts share the same print. We design all three together, so the lines on the glove carry on across the chest and down the legs.</p>
                <p>Every kit below can be rebuilt in your colours with your logo, or we start from your own sketch.</p>
            </div>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell">
            <h2 class="cat-h2">OUR KIT <span class="outline-text">DESIGNS</span></h2>
            <p class="cat-note">Hover a kit to see its matching shorts.</p>
            <div class="helmet-grid">
{kit_cards()}
            </div>
        </div>
    </section>

    <section class="cat-section">
        <div class="cat-shell">
            <h2 class="cat-h2">WHAT GOES INTO <span class="outline-text">THE KIT</span></h2>
            <ul class="cat-specs">
{specs_html(KIT_SPECS)}
            </ul>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell">
            <h2 class="cat-h2">FROM DESIGN TO <span class="outline-text">TEAM KIT</span></h2>
            <ol class="cat-steps">
{process_html(KIT_STEPS)}
            </ol>
        </div>
    </section>

    <section class="cat-section">
        <div class="cat-shell cat-shell--narrow">
            <h2 class="cat-h2">QUESTIONS WE GET <span class="outline-text">A LOT</span></h2>
            <div class="cat-faq">
{faq_html(KIT_FAQ)}
            </div>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell">
            <h2 class="cat-h2">WE ALSO BUILD</h2>
            <div class="cat-links">
{links_html(KITS_FILE)}
                <a class="cat-link" href="about.html">About us</a>
            </div>
            <div class="cat-cta">
                <div>
                    <h3>Want a kit in your colours?</h3>
                    <p>Tell us your team, your colours and how many riders. A real person replies, not a form robot.</p>
                </div>
                <div class="cat-cta-actions">
                    <a class="btn-explore" href="connect.html">Start your order <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
                    <a class="btn-primary" href="{WA_LINK}" target="_blank" rel="noopener noreferrer">WhatsApp us</a>
                </div>
            </div>
        </div>
    </section>
"""
    return shell(KITS_FILE, seo_title, description, jsonld, body)


# ── team gloves page (NICA, school and club teams) ────────────────────────────
# Written the way Mujtaba writes (plain, first person plural, real details, no slogans).
TEAM_FAQ = [
    ("Are you connected to NICA?", "No. We are an independent glove maker. A lot of the teams we make gloves for race in NICA leagues, but the design on the glove belongs to the team."),
    ("Can a parent or the booster club place the order?", "Yes. Whoever looks after the team gear can order. We send one invoice for the whole team and ship everything to one address."),
    ("How much do team gloves cost?", "It depends on the glove, the print and how many riders you have. Tell us roughly how many pairs you need and we will quote that exact glove."),
]


def team_page():
    cat = dict(
        file=TEAM_FILE,
        title_html="TEAM<br><span class=\"outline-text\">GLOVES</span>",
        hero_img="assets/team/team-hands.jpg",
        hero_alt="A high school mountain biker's hands on the handlebars, wearing yellow Gloves Galore team gloves",
        subtitle="Gloves for school and club mountain bike teams, made with your team's logo and colours.",
        eyebrow="For school and club teams",
        cta="Send us your logo",
    )
    description = "Custom gloves for NICA, school and club mountain bike teams. Your logo and colours, youth and adult sizes in one order, and free samples first."
    seo_title = "Custom MTB Team Gloves for NICA and School Teams | Gloves Galore"
    qa = ",".join(
        '{"@type":"Question","name":' + json.dumps(q) + ',"acceptedAnswer":{"@type":"Answer","text":' + json.dumps(a) + '}}'
        for q, a in TEAM_FAQ
    )
    jsonld = (
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"Service",'
        '"serviceType":"Custom team gloves","name":"Custom MTB team gloves",'
        f'"description":"{esc(description)}",'
        '"provider":{"@type":"Organization","name":"Gloves Galore","url":"{{SITE_URL}}/"},'
        '"areaServed":"US",'
        f'"url":"{{{{SITE_URL}}}}/{TEAM_FILE}"'
        "}</script>\n    "
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        '{"@type":"ListItem","position":1,"name":"Home","item":"{{SITE_URL}}/"},'
        f'{{"@type":"ListItem","position":2,"name":"Team gloves","item":"{{{{SITE_URL}}}}/{TEAM_FILE}"}}'
        "]}</script>\n    "
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' + qa + ']}</script>'
    )
    body = f"""{hero(cat)}
    <section class="cat-section">
        <div class="cat-shell cat-shell--narrow story">
            <p class="story-lead">Most of our orders this year came from school mountain bike teams in the US, a lot of them NICA teams in Texas, California and Florida. Usually the coach, or a parent from the booster club, writes to us, says they want gloves that go with the team kit, and asks how it works. This page answers the questions they ask us, so you know what to expect before you write.</p>

            <h2 class="story-h">What we need from you</h2>
            <p>Your team logo, and a photo of your jersey if you have one. If there is no jersey design yet, just tell us the team colours. That is enough for our designer to start.</p>

            <h2 class="story-h">The design</h2>
            <p>Our designer puts two or three designs on our glove and sends them to you as pictures. You can pick one as it is, or mix them. One California team took the back of one design, the palm of another and the cuff of a third, and that is completely fine. We keep changing it until it looks like your team, and you don't pay anything for the design.</p>

            <h2 class="story-h">Samples before the order</h2>
            <p>Before the team orders anything, we make sample pairs in two or three sizes so the riders can put them on and ride in them. The samples are free. You only pay the courier, and we send you photos and a video of the samples before they leave, so you see exactly what is coming.</p>

            <figure class="story-photo">
                <img src="assets/workshop/finished-gloves.webp" alt="Three finished pairs of Gloves Galore gloves in red, lime and black on a sewing machine table in our workshop" width="1882" height="836" loading="lazy" decoding="async">
                <figcaption>Finished pairs on the table they were stitched at, in our workshop.</figcaption>
            </figure>

            <h2 class="story-h">Sizes</h2>
            <p>The same design is made in youth and adult sizes, from Youth XS to Adult XL, so the smallest rider and the coach wear the same glove. Each rider measures their hand with our <a href="{SIZE_FILE}">size guide</a>, which takes two minutes with a tape measure, and you send us one list for the whole team. If it is easier, we also make an order page for your team where riders or parents can fill in their sizes.</p>

            <h2 class="story-h">Why we don't make single pairs</h2>
            <p>The pattern, the print setup and the cutting take the same work for one pair as they do for a whole team. So one pair would cost far more than it is worth, for you and for us. A team's worth of gloves is a normal order for us, and so is a full season of stock for a club.</p>

            <h2 class="story-h">Timing</h2>
            <p>When you write, tell us the date of your first race. The design, the samples and the shipping all take time, so the earlier you start, the less you have to rush the riders for their sizes. Teams that write to us a couple of months before the season are never in a hurry.</p>

            <h2 class="story-h">Who we are</h2>
            <figure class="story-photo">
                <img src="assets/workshop/sewing-machines.webp" alt="Two sewing machines on white tables in the Gloves Galore workshop" width="1889" height="832" loading="lazy" decoding="async">
                <figcaption>Our stitching tables. Every pair is sewn here.</figcaption>
            </figure>
            <p>We are a small glove workshop in Sialkot, Pakistan, a city that has made sports gear for more than a hundred years. We do every step ourselves, from the pattern and the cutting to the stitching, printing, checking and packing. When you ask for a change, it is the same people making it, and the finished gloves come to you by courier with tracking.</p>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell">
            <h2 class="cat-h2">GLOVES WE HAVE MADE BEFORE</h2>
            <p class="cat-note">Any of these can be redone in your team's colours with your logo.</p>
            <div class="helmet-grid" data-products="8" data-offset="0" data-category="mtb"></div>
        </div>
    </section>

    <section class="cat-section">
        <div class="cat-shell cat-shell--narrow">
            <h2 class="cat-h2">A FEW MORE QUESTIONS</h2>
            <div class="cat-faq">
{faq_html(TEAM_FAQ)}
            </div>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell">
            <div class="cat-cta">
                <div>
                    <h3>Write to us about your team</h3>
                    <p>Send the logo, the colours and roughly how many riders you have. Mujtaba replies himself.</p>
                </div>
                <div class="cat-cta-actions">
                    <a class="btn-explore" href="connect.html">Send your logo <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
                    <a class="btn-primary" href="{WA_LINK}" target="_blank" rel="noopener noreferrer">WhatsApp us</a>
                </div>
            </div>
            <div class="cat-links">
{links_html(TEAM_FILE)}
                <a class="cat-link" href="about.html">About us</a>
            </div>
        </div>
    </section>
"""
    return shell(TEAM_FILE, seo_title, description, jsonld, body)


# ── size guide (same numbers as gloves-galore-marketing/size-guide/size-guide.png) ──
SIZES = [  # size, around the palm (in), hand length (in)
    ("Youth XS", 5.2, 5.6, 5.8, 6.1),
    ("Youth S", 5.6, 6.0, 6.1, 6.3),
    ("Youth M", 6.0, 6.4, 6.3, 6.5),
    ("Youth L / Adult XS", 6.4, 7.0, 6.5, 6.8),
    ("Adult S", 7.0, 8.0, 6.8, 7.0),
    ("Adult M", 8.0, 9.0, 7.0, 7.4),
    ("Adult L", 9.0, 9.75, 7.4, 7.8),
    ("Adult XL", 9.75, 10.5, 7.8, 8.3),
]


def _num(x):
    return f"{x:g}"


def size_rows():
    rows = []
    for name, a1, a2, b1, b2 in SIZES:
        rows.append(f"""                    <tr>
                        <th scope="row">{esc(name)}</th>
                        <td>{_num(a1)} to {_num(a2)} in<span>{a1 * 2.54:.1f} to {a2 * 2.54:.1f} cm</span></td>
                        <td>{_num(b1)} to {_num(b2)} in<span>{b1 * 2.54:.1f} to {b2 * 2.54:.1f} cm</span></td>
                    </tr>""")
    return "\n".join(rows)


def size_guide_page():
    cat = dict(
        file=SIZE_FILE,
        title_html="GLOVE SIZE<br><span class=\"outline-text\">GUIDE</span>",
        hero_img="assets/team/measure-hand.jpg",
        hero_alt="A soft tape measure wrapped around a young rider's palm to find the glove size",
        subtitle="How to measure a rider's hand and find the right glove size, for kids and adults.",
        eyebrow="Before you order",
        cta="Ask us about a size",
    )
    description = "Glove size chart for youth and adult riders, Youth XS to Adult XL, in inches and centimetres, and how to measure a hand with a tape."
    seo_title = "Youth and Adult MTB Glove Size Chart | Gloves Galore"
    jsonld = (
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        '{"@type":"ListItem","position":1,"name":"Home","item":"{{SITE_URL}}/"},'
        f'{{"@type":"ListItem","position":2,"name":"Size guide","item":"{{{{SITE_URL}}}}/{SIZE_FILE}"}}'
        "]}</script>"
    )
    body = f"""{hero(cat)}
    <section class="cat-section">
        <div class="cat-shell cat-shell--narrow story">
            <p class="story-lead">To pick a glove size you only need two numbers: how big the hand is around the palm, and how long it is. Use a soft tape measure, the kind used for sewing. If you only have a ruler, wrap a piece of string around the hand, mark where it meets, and measure the string.</p>

            <figure class="story-photo story-photo--diagram">
                <img src="assets/size-guide/hands.png" alt="Diagram of two hands: A is the measurement around the palm below the knuckles, B is the length from the wrist to the tip of the middle finger" width="1732" height="1380" loading="lazy" decoding="async">
            </figure>

            <h2 class="story-h">A. Around the palm</h2>
            <p>Wrap the tape around the widest part of the palm, just below the knuckles, and leave the thumb out. Keep the hand flat with the fingers together, and don't pull the tape tight.</p>

            <h2 class="story-h">B. Hand length</h2>
            <p>Measure from the crease where the palm meets the wrist to the tip of the middle finger.</p>

            <h2 class="story-h">Which hand?</h2>
            <p>Measure the hand the rider writes with. It is usually a little bigger than the other one.</p>
        </div>
    </section>

    <section class="cat-section cat-section--alt">
        <div class="cat-shell cat-shell--narrow story">
            <h2 class="cat-h2">SIZE CHART</h2>
            <div class="size-table-wrap">
                <table class="size-table">
                    <thead>
                        <tr><th scope="col">Size</th><th scope="col">A. Around the palm</th><th scope="col">B. Hand length</th></tr>
                    </thead>
                    <tbody>
{size_rows()}
                    </tbody>
                </table>
            </div>

            <h2 class="story-h">Between two sizes</h2>
            <p>Take the bigger one. A glove that is a little loose is fine on the bike, but a tight one pinches the fingers on a long ride.</p>

            <h2 class="story-h">Riders who are still growing</h2>
            <p>If a young rider is near the top of a youth size, the next size up will usually last them the whole season.</p>

            <h2 class="story-h">Ordering for a team</h2>
            <p>Ask every rider to measure at home and send you the size, then send us one list with all the names and sizes. We can make the sample pairs in two or three of those sizes first, so the riders can check the fit before the full order. How the rest works is on our <a href="{TEAM_FILE}">team gloves</a> page.</p>
        </div>
    </section>

    <section class="cat-section">
        <div class="cat-shell">
            <div class="cat-cta">
                <div>
                    <h3>Not sure about a size?</h3>
                    <p>Send us the two numbers and we will tell you which size to order.</p>
                </div>
                <div class="cat-cta-actions">
                    <a class="btn-explore" href="connect.html">Ask us <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
                    <a class="btn-primary" href="{WA_LINK}" target="_blank" rel="noopener noreferrer">WhatsApp us</a>
                </div>
            </div>
            <div class="cat-links">
{links_html(SIZE_FILE)}
                <a class="cat-link" href="about.html">About us</a>
            </div>
        </div>
    </section>
"""
    return shell(SIZE_FILE, seo_title, description, jsonld, body)


written = []
(SITE / KITS_FILE).write_text(kits_page(), encoding="utf-8")
written.append(KITS_FILE)
(SITE / TEAM_FILE).write_text(team_page(), encoding="utf-8")
written.append(TEAM_FILE)
(SITE / SIZE_FILE).write_text(size_guide_page(), encoding="utf-8")
written.append(SIZE_FILE)
for i, cat in enumerate(CATS):
    (SITE / cat["file"]).write_text(category_page(cat, (i * 2) % 10), encoding="utf-8")
    written.append(cat["file"])
(SITE / "about.html").write_text(about_page(), encoding="utf-8")
written.append("about.html")
print("wrote " + ", ".join(written))
