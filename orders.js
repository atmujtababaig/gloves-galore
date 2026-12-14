/* ============================================================
   TEAM ORDER LINKS
   ------------------------------------------------------------
   One entry per team that has approved its design. The team gets
   the link  glovesgalore.net/order/?team=<key>  (key = the name
   on the left, e.g. black-mountain).

   tiers: price per pair by total pairs in the order. The highest
          "min" the order reaches wins.
   designs (optional): several designs in one order, each with its own
          images; the team picks sizes per design. Without it, "images"
          is the one design. pick (optional): the picture riders tap to
          choose that design (and the one shown in the list), when the
          first image alone doesn't tell the designs apart, e.g. two straps.
   pickLabel / pickWide (optional, rider page): when the designs differ only
          in one part (e.g. the strap), the step title ("Pick your strap")
          and wide picker pictures instead of the glove-shaped ones.
   extras (optional): fixed charges added to the total, e.g. sample
          shipping still owed.
   payInFull (optional): the whole total is due up front instead of
          the 50% advance.
   payMethods (optional): which of "Bank transfer", "Wise", "PayPal"
          to offer; with one, it is already picked.
   customer (optional): details we already know, filled into the form
          and still editable: name, email, phone, ship_to.
          NOTE: this file is public (site + GitHub). Never put a client's
          email, phone or home address here; leave customer out instead.
   riders (optional): turns on the rider page  glovesgalore.net/team/?team=<key>
          where each rider adds their own name, design and size, and the
          coordinator watches the list on  /team/?team=<key>&list=<list key>
          (list key: run showListKeys in the Apps Script editor, or ask Claude).
          Open the coordinator link once BEFORE sending the rider link: that
          creates the team's tab in the sheet, and riders can't create tabs.
          roles = the choices shown, e.g. ["Rider", "Coach"].
   Image paths start with assets/ (no leading slash) so the build
   picks them up and compresses them.
   ============================================================ */
window.GG_ORDERS = {
    "beaumont": {
        team: "Beaumont MTB",
        logo: "assets/orders/beaumont/logo.png",
        // team picked Design 2 + Design 6 with Palm 1 (Dec 2026).
        // Cuff strap colour not picked yet, so no strap image until they choose.
        designs: [
            { name: "Design 2", images: [
                { src: "assets/orders/beaumont/design-2.jpg", label: "Design 2, back of hand" },
                { src: "assets/orders/beaumont/palm.jpg", label: "Palm" },
            ] },
            { name: "Design 6", images: [
                { src: "assets/orders/beaumont/design-6.jpg", label: "Design 6, back of hand" },
                { src: "assets/orders/beaumont/palm.jpg", label: "Palm" },
            ] },
        ],
        sizes: ["Youth XS", "Youth S", "Youth M", "Youth L / Adult XS", "Adult S", "Adult M", "Adult L", "Adult XL"],
        // quoted 27 Nov 2026: $16 a pair, $14 from 31 pairs
        tiers: [
            { min: 1, price: 16 },
            { min: 31, price: 14 },
        ],
        // rider page on, without a Rider/Coach choice
        riders: {},
    },
    "ybor-tomcats": {
        team: "Ybor Tomcats",
        logo: "assets/orders/ybor-tomcats/logo.png",
        // team confirmed Design 5 (triangles) + Palm 2 (zigzag) (Nov 2026).
        // Same glove, two straps: black with gold/yellow lettering (their pick, 17 Nov)
        // or black with blue lettering (as on the samples). Each rider picks one.
        pickLabel: "Pick your strap",
        pickWide: true,
        designs: [
            { name: "Glove with gold/yellow strap", pick: "assets/orders/ybor-tomcats/strap-pick-gold.jpg", images: [
                { src: "assets/orders/ybor-tomcats/design.jpg", label: "Back of hand" },
                { src: "assets/orders/ybor-tomcats/palm.jpg", label: "Palm" },
                { src: "assets/orders/ybor-tomcats/strap-gold.jpg", label: "Cuff strap, gold/yellow lettering", wide: true },
            ] },
            { name: "Glove with blue strap", pick: "assets/orders/ybor-tomcats/strap-pick-blue.jpg", images: [
                { src: "assets/orders/ybor-tomcats/design.jpg", label: "Back of hand" },
                { src: "assets/orders/ybor-tomcats/palm.jpg", label: "Palm" },
                { src: "assets/orders/ybor-tomcats/strap-blue.jpg", label: "Cuff strap, blue lettering", wide: true },
            ] },
        ],
        sizes: ["Youth XS", "Youth S", "Youth M", "Youth L / Adult XS", "Adult S", "Adult M", "Adult L", "Adult XL"],
        // shipping is charged on top, not included
        tiers: [
            { min: 1, price: 18 },
            { min: 21, price: 16 },
            { min: 31, price: 14 },
        ],
        // rider page on, without a Rider/Coach choice
        riders: {},
    },
    "black-mountain": {
        team: "Black Mountain Composite",
        logo: "assets/orders/black-mountain/logo.png",
        images: [
            { src: "assets/orders/black-mountain/back.jpg", label: "Back of hand" },
            { src: "assets/orders/black-mountain/palm.jpg", label: "Palm" },
            { src: "assets/orders/black-mountain/strap.jpg", label: "Cuff strap, left and right", wide: true },
        ],
        sizes: ["Youth S", "Youth M", "Youth L", "Adult S", "Adult M", "Adult L", "Adult XL"],
        tiers: [
            { min: 1, price: 18 },
            { min: 21, price: 16 },
            { min: 31, price: 14 },
        ],
    },
    "green-dragons": {
        team: "Green Dragons",
        logo: "assets/orders/green-dragons/logo.png",
        designs: [
            { name: "Volt Lime", images: [{ src: "assets/orders/green-dragons/volt-1.jpg", label: "Volt Lime, back of hand" }] },
            { name: "Volt Flame", images: [{ src: "assets/orders/green-dragons/volt-2.jpg", label: "Volt Flame, back of hand" }] },
            { name: "Venom", images: [{ src: "assets/orders/green-dragons/venom-2.jpg", label: "Venom, back of hand" }] },
        ],
        sizes: ["Youth XS", "Youth S", "Youth M", "Youth L / Adult XS", "Adult S", "Adult M", "Adult L", "Adult XL"],
        tiers: [{ min: 1, price: 12 }],
        payInFull: true,
        payMethods: ["PayPal"],
        payFee: { label: "PayPal fee", rate: 0.041, fixed: 0.30 },
        sizesOnly: true,
    },
};

// Payment terms shared by every order link
window.GG_ORDER_TERMS = {
    depositShare: 0.5,       // part paid before production starts
    payInFullBelow: 300,     // orders under this (USD) are paid in full upfront
};
