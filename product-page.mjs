// One page per glove, built from whatever is in Sanity (build.mjs calls this).
// The copy stays true to what we know: these are our own builds, and every part of
// them can be changed for a client. Nothing here invents specs for a specific glove.
const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]))

const STEPS = [
  ['Tell us what to change', 'Point at this glove and tell us what should be different: colours, palm, print, cuff, sizes.'],
  ['We sample it', 'You get one pair built to that spec, free. The courier is the only thing you pay for.'],
  ['You approve it', 'Wear it, break it if you can, and tell us what to fix. We re-sample until it is right.'],
  ['Production', 'Every pair is checked against your approved sample, then packed in your branded packaging.'],
]

// Sanity "category" → how the glove is named on its page and which category page it belongs to
const CATEGORIES = {
  mtb: {word: 'MTB', inText: 'MTB', page: '/mtb-gloves/', label: 'MTB gloves', service: 'Custom MTB glove manufacturing'},
  bmx: {word: 'BMX', inText: 'BMX', page: '/bmx-gloves/', label: 'BMX gloves', service: 'Custom BMX glove manufacturing'},
  mx: {word: 'MX', inText: 'MX', page: '/mx-gloves/', label: 'MX gloves', service: 'Custom motocross glove manufacturing'},
  gym: {word: 'Gym', inText: 'gym', page: '/gym-gloves/', label: 'Gym gloves', service: 'Custom gym glove manufacturing'},
  ski: {word: 'Ski', inText: 'ski', page: '/ski-gloves/', label: 'Ski gloves', service: 'Custom ski glove manufacturing'},
}
const abs = (src, siteUrl) => (src.startsWith('http') ? src : siteUrl + '/' + src.replace(/^\//, ''))

const FALLBACK = [
  'This is a glove we build ourselves, and it is here to be changed. Colour, palm material, print, cuff and sizing are all open, and your logo is the only one that goes on the finished pair.',
  "Small orders are welcome here. A team's worth of gloves is a real order here, and so is a full season of stock. The first sample is on us and you only pay the courier.",
]

export function productPage({product, others, nav, footer, headAssets, preloader, siteUrl, slug, copy, meta}) {
  const name = product.name
  const cat = CATEGORIES[product.category]
  const fullName = cat ? name + ' ' + cat.word : name // "Glacier Ski", "Stealth Arrow"
  const named = cat ? name + ' ' + cat.inText : name // "Glacier ski", used before "gloves" in running text
  // what buyers search for: the glove type + "custom" + teams/logo, not just the design name
  const title = cat
    ? `${name}: Custom ${cat.word} Gloves with Your Logo | Gloves Galore`
    : `${name}: Custom Riding Gloves for Teams | Gloves Galore`
  const first = (Array.isArray(copy) && copy[0]) || ''
  // the Google snippet: a hand-written line from product-copy.json _meta, else the generic one
  const description = meta || ('Custom ' + named + ' gloves, made to order in your colours with your branding in Sialkot, Pakistan. Small orders welcome and a free first sample.')
  const shots = [product.img, product.hoverImg].filter(Boolean)

  const gallery = shots.map((src, i) => `
                    <div class="product-shot${i === 0 ? ' is-first' : ''}">
                        <img src="${esc(src)}" alt="${esc(named)} gloves by Gloves Galore${i ? (cat ? ', palm side' : ', second angle') : ''}" width="900" height="900" ${i ? 'loading="lazy"' : 'fetchpriority="high"'} decoding="async">
                    </div>`).join('')

  const steps = STEPS.map(([t, d], i) => `
                    <li class="cat-step">
                        <span class="cat-step-num" aria-hidden="true">${String(i + 1).padStart(2, '0')}</span>
                        <h3>${esc(t)}</h3>
                        <p>${esc(d)}</p>
                    </li>`).join('')

  const more = others.map((o) => `
                    <a class="product-more-item" href="/gloves/${o.slug}/">
                        <img src="${esc(o.img)}" alt="${esc(o.name)} gloves by Gloves Galore" loading="lazy" decoding="async" width="900" height="900">
                        <span>${esc(o.name)}</span>
                    </a>`).join('')

  const jsonLd = JSON.stringify({
    '@context': 'https://schema.org',
    // Made-to-order B2B: no public price or reviews, so Product markup is invalid (needs offers/review/aggregateRating).
    '@type': 'Service',
    name: name + ' custom gloves',
    serviceType: cat ? cat.service : 'Custom sports glove manufacturing',
    image: shots.map((s) => abs(s, siteUrl)),
    description,
    url: siteUrl + '/gloves/' + slug + '/',
    areaServed: 'Worldwide',
    provider: {
      '@type': 'Organization',
      name: 'Gloves Galore',
      url: siteUrl + '/',
      address: {'@type': 'PostalAddress', addressLocality: 'Sialkot', addressRegion: 'Punjab', addressCountry: 'PK'},
    },
  })

  const text = (Array.isArray(copy) && copy.length ? copy : FALLBACK)
  const paragraphs = text.map((t) => `                    <p class="product-lead">${esc(t)}</p>`).join('\n')

  const breadcrumb = JSON.stringify({
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      {'@type': 'ListItem', position: 1, name: 'Home', item: siteUrl + '/'},
      cat
        ? {'@type': 'ListItem', position: 2, name: cat.label, item: siteUrl + cat.page}
        : {'@type': 'ListItem', position: 2, name: 'Team gloves', item: siteUrl + '/team-gloves/'},
      {'@type': 'ListItem', position: 3, name: name + (cat ? ' ' + cat.label.toLowerCase() : ' gloves'), item: siteUrl + '/gloves/' + slug + '/'},
    ],
  })

  return `<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>${esc(title)}</title>
    <meta name="description" content="${esc(description)}">
    <meta name="theme-color" content="#0D0D0D">
    <link rel="canonical" href="${siteUrl}/gloves/${slug}/">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Gloves Galore">
    <meta property="og:title" content="${esc(title)}">
    <meta property="og:description" content="${esc(description)}">
    <meta property="og:url" content="${siteUrl}/gloves/${slug}/">
    <meta property="og:image" content="${esc(abs(shots[0], siteUrl))}">
    <meta name="twitter:card" content="summary_large_image">
    <script type="application/ld+json">${jsonLd}</script>
    <script type="application/ld+json">${breadcrumb}</script>
    <!-- favicon package from RealFaviconGenerator (files live in favicon/, build copies them to the site root) -->
    <link rel="icon" type="image/png" href="/favicon-96x96.png" sizes="96x96" />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <link rel="shortcut icon" href="/favicon.ico" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <link rel="manifest" href="/site.webmanifest" />
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
${headAssets}
</head>

<body>
${preloader}
${nav}
    <main class="cat-page">
        <section class="product-hero">
            <div class="product-hero-inner">
                <div class="product-gallery">${gallery}
                </div>
                <div class="product-intro">
                    <p class="product-breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> ${cat ? `<a href="${cat.page}">${esc(cat.label)}</a>` : '<a href="/team-gloves/">Team gloves</a>'}</p>
                    <h1 class="glove-title">${esc(name)}</h1>
                    <p class="product-tag">${cat ? 'Our own ' + esc(cat.inText) + ' glove' : 'Our own build'}${product.year ? ' · ' + esc(product.year) : ''}</p>
${paragraphs}
                    <div class="cat-hero-actions product-actions">
                        <a class="btn-explore" href="/connect/">Get this in your colours <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
                    </div>
                    <p class="product-hint">Click the photo to open it big and zoom in.</p>
                </div>
            </div>
        </section>

        <section class="cat-section">
            <div class="cat-shell">
                <h2 class="cat-h2">HOW ORDERING <span class="outline-text">WORKS</span></h2>
                <ol class="cat-steps">${steps}
                </ol>
            </div>
        </section>

        <section class="cat-section cat-section--alt">
            <div class="cat-shell cat-shell--narrow">
                <h2 class="cat-h2">ORDERING FOR <span class="outline-text">A TEAM?</span></h2>
                <div class="cat-lead">
                    <p>Every rider can have their own size in the same design, from Youth XS to Adult XL. Riders measure their hands with our <a href="/size-guide/">size guide</a> and you send us one list. Free samples come first, so the fit is checked before we make the order.</p>
                    <p>We also make jerseys, shorts and bibs to go with the gloves. How a team order works, step by step, is on our <a href="/team-gloves/">team gloves</a> page.</p>
                </div>
            </div>
        </section>

        <section class="cat-section">
            <div class="cat-shell">
                <h2 class="cat-h2">MORE FROM OUR <span class="outline-text">RANGE</span></h2>
                <div class="product-more">${more}
                </div>
                <div class="cat-links">
                    <a class="cat-link" href="/mtb-gloves/">MTB gloves</a>
                    <a class="cat-link" href="/bmx-gloves/">BMX gloves</a>
                    <a class="cat-link" href="/mx-gloves/">MX gloves</a>
                    <a class="cat-link" href="/gym-gloves/">Gym gloves</a>
                    <a class="cat-link" href="/ski-gloves/">Ski gloves</a>
                    <a class="cat-link" href="/cycling-kits/">Cycling kits</a>
                    <a class="cat-link" href="/team-gloves/">Team gloves</a>
                    <a class="cat-link" href="/size-guide/">Size guide</a>
                </div>
                <div class="cat-cta">
                    <div>
                        <h3>Want this pair with your logo?</h3>
                        <p>Tell us the colours and the quantity. A real person replies, and the first sample is on us.</p>
                    </div>
                    <div class="cat-cta-actions">
                        <a class="btn-explore" href="/connect/">Start your order <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
                        <a class="btn-primary" href="mailto:connect@glovesgalore.net">Email us</a>
                    </div>
                </div>
            </div>
        </section>
    </main>

${footer}
    <!-- GSAP Core & ScrollTrigger -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
    <!-- Lenis Smooth Scroll -->
    <script src="https://unpkg.com/lenis@1.1.18/dist/lenis.min.js"></script>
    <!-- Custom Scripts -->
    <script src="app.js"></script>
</body>

</html>
`
}
