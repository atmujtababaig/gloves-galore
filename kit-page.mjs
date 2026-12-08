// One page per cycling kit (jersey + padded shorts), from kits.json (build.mjs calls this).
// Same layout as a glove page.
const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]))
const abs = (src, siteUrl) => (src.startsWith('http') ? src : siteUrl + '/' + src.replace(/^\//, ''))

const STEPS = [
  ['Tell us what to change', 'Point at this kit and tell us what should be different: colours, print, logo placement, sizes.'],
  ['We lay it out', 'You see the jersey, the shorts and matching gloves in your colours before anything is printed.'],
  ['You approve it', 'We change the layout until it is right, and you can ask for sizing samples.'],
  ['Production', 'The kit is printed and sewn to the layout you approved, then packed and shipped.'],
]

export function kitPage({kit, others, nav, footer, headAssets, preloader, siteUrl}) {
  const product = {name: kit.name, img: `/assets/kits/${kit.key}-jersey.png`, hoverImg: `/assets/kits/${kit.key}-shorts.png`}
  const slug = kit.slug
  const cat = null
  const copy = [
    `${kit.name} is one of our own cycling kits: a full-zip jersey and padded shorts with the same print running across both. It is here to be changed, so the colours, the print and the logos can all be redone for your team.`,
    `Gloves can be made in the same print, so the riders wear one matching kit. Tell us how many riders you have and we will quote the whole kit.`,
  ]
  const meta = `${kit.name} custom cycling kit: full-zip jersey and padded shorts, redone in your team colours with your logo. Matching gloves available.`
  const name = product.name
  const named = name
  const title = `${name} Custom Cycling Kit: Jersey and Shorts for Teams | Gloves Galore`
  const first = (Array.isArray(copy) && copy[0]) || ''
  const description = meta
  const shots = [product.img, product.hoverImg].filter(Boolean)

  const gallery = shots.map((src, i) => `
                    <div class="product-shot${i === 0 ? ' is-first' : ''}">
                        <img src="${esc(src)}" alt="${esc(named)} cycling ${i ? 'shorts' : 'jersey'} by Gloves Galore" width="900" height="900" ${i ? 'loading="lazy"' : 'fetchpriority="high"'} decoding="async">
                    </div>`).join('')

  const steps = STEPS.map(([t, d], i) => `
                    <li class="cat-step">
                        <span class="cat-step-num" aria-hidden="true">${String(i + 1).padStart(2, '0')}</span>
                        <h3>${esc(t)}</h3>
                        <p>${esc(d)}</p>
                    </li>`).join('')

  const more = others.map((o) => `
                    <a class="product-more-item" href="/kits/${o.slug}/">
                        <img src="/assets/kits/${o.key}-jersey.png" alt="${esc(o.name)} cycling jersey by Gloves Galore" loading="lazy" decoding="async" width="900" height="900">
                        <span>${esc(o.name)}</span>
                    </a>`).join('')

  const jsonLd = JSON.stringify({
    '@context': 'https://schema.org',
    // Made-to-order B2B: no public price or reviews, so Product markup is invalid (needs offers/review/aggregateRating).
    '@type': 'Service',
    name: name + ' custom cycling kit',
    serviceType: 'Custom cycling kit manufacturing',
    image: shots.map((s) => abs(s, siteUrl)),
    description,
    url: siteUrl + '/kits/' + slug + '/',
    areaServed: 'Worldwide',
    provider: {
      '@type': 'Organization',
      name: 'Gloves Galore',
      url: siteUrl + '/',
      address: {'@type': 'PostalAddress', addressLocality: 'Sialkot', addressRegion: 'Punjab', addressCountry: 'PK'},
    },
  })

  const text = copy
  const paragraphs = text.map((t) => `                    <p class="product-lead">${esc(t)}</p>`).join('\n')

  const breadcrumb = JSON.stringify({
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: [
      {'@type': 'ListItem', position: 1, name: 'Home', item: siteUrl + '/'},
      {'@type': 'ListItem', position: 2, name: 'Cycling kits', item: siteUrl + '/cycling-kits/'},
      {'@type': 'ListItem', position: 3, name: name + ' cycling kit', item: siteUrl + '/kits/' + slug + '/'},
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
    <link rel="canonical" href="${siteUrl}/kits/${slug}/">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Gloves Galore">
    <meta property="og:title" content="${esc(title)}">
    <meta property="og:description" content="${esc(description)}">
    <meta property="og:url" content="${siteUrl}/kits/${slug}/">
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
                    <p class="product-breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/cycling-kits/">Cycling kits</a></p>
                    <h1 class="glove-title">${esc(name)}</h1>
                    <p class="product-tag">Jersey and padded shorts</p>
${paragraphs}
                    <div class="cat-hero-actions product-actions">
                        <a class="btn-explore" href="/connect/">Get this kit in your colours <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
                    </div>
                    <p class="product-hint">Tap or click the photo to open it big and zoom in.</p>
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
                    <p>Every rider gets their own size in the same design, and the whole team's sizes go on one list. School, NICA and club teams get a special team discount.</p>
                    <p>How a team order works, step by step, is on our <a href="/team-gloves/">team gloves</a> page. If you only want the gloves, see our <a href="/mtb-gloves/">MTB gloves</a>.</p>
                </div>
            </div>
        </section>

        <section class="cat-section">
            <div class="cat-shell">
                <h2 class="cat-h2">MORE CYCLING KITS</h2>
                <div class="product-more">${more}
                </div>
                <div class="cat-cta">
                    <div>
                        <h3>Want this kit with your logo?</h3>
                        <p>Tell us your colours and how many riders you have, and we will lay the kit out for you to check.</p>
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
