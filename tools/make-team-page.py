# Regenerate: python3 tools/make-team-page.py
# Builds team.html, the rider sizes page (glovesgalore.net/team/?team=<key>).
# Each rider adds their own name, design and size. The coordinator opens the same page
# with &list=<list key> and sees the live list, the totals per design and size, and can
# remove wrong entries. Entries go to the Apps Script in google-apps-script/Code.gs
# (form "team-riders"), which keeps one Google Sheet tab per team.
# Team data (logo, designs, sizes, roles) lives in orders.js under "riders".
# Navbar + footer + head assets are copied from connect.html so the page always matches the site.
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent

connect = (SITE / "connect.html").read_text(encoding="utf-8")
nav = re.search(r"    <!-- Navbar -->.*?    <!-- /Navbar -->\n", connect, re.S).group(0)
footer = re.search(r"    <!-- Contact Footer -->.*?</footer>\n", connect, re.S).group(0)
head_assets = re.search(r"    <!-- Fonts -->.*?<link rel=\"stylesheet\" href=\"styles.css\">\n", connect, re.S).group(0)

HTML = """<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Team Glove Sizes | Gloves Galore</title>
    <meta name="description" content="Add your glove design and size to your team's order with Gloves Galore.">
    <meta name="robots" content="noindex, nofollow">
    <meta name="theme-color" content="#0D0D0D">
    <link rel="icon" type="image/png" href="/favicon-96x96.png" sizes="96x96" />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <link rel="shortcut icon" href="/favicon.ico" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <link rel="manifest" href="/site.webmanifest" />
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
__HEAD__</head>

<body class="order-page team-page">
__NAV__
    <header class="order-hero">
        <div class="order-lockup">
            <img src="assets/logo.png" alt="Gloves Galore" class="order-lockup-gg" width="881" height="268">
            <span class="order-lockup-line" aria-hidden="true"></span>
            <img id="teamLogo" alt="" class="order-lockup-team" hidden>
        </div>
        <h1 class="order-hero-label" id="teamLabel">Team glove sizes</h1>
    </header>

    <main class="order">
        <!-- shown when the link has no valid ?team= -->
        <section class="order-missing" id="teamMissing" hidden>
            <h2>This link isn't active</h2>
            <p>Please use the link your team sent you, or reach us on <a href="https://wa.me/923141632509" target="_blank" rel="noopener noreferrer">WhatsApp</a> or <a href="mailto:connect@glovesgalore.net">connect@glovesgalore.net</a>.</p>
        </section>

        <div class="order-flow" id="teamFlow" hidden>
            <section class="order-product">
                <div class="order-media">
                    <div class="order-main-shot"><img id="teamMainImg" alt=""></div>
                    <div class="order-thumbs" id="teamThumbs"></div>
                </div>

                <div class="order-details">
                    <h2 class="order-name" id="teamName"></h2>

                    <form id="teamForm" class="order-form team-form" novalidate>
                        <input type="hidden" name="design">

                        <div class="team-step" id="teamDesignStep" hidden>
                            <span class="team-step-label" id="teamDesignLabel">Pick your glove</span>
                            <div class="team-designs" id="teamDesigns" role="radiogroup" aria-label="Glove"></div>
                        </div>

                        <div class="team-step">
                            <div class="order-sizes-head">
                                <span>Size</span>
                                <div class="order-toggles">
                                    <button type="button" class="order-toggle" aria-expanded="false" aria-controls="teamGuide">Size guide</button>
                                </div>
                            </div>
                            <div class="order-panel" id="teamGuide" hidden>
                                <img src="assets/orders/size-guide.png" alt="Glove size guide: hand width and length for youth and adult sizes" width="1200" height="985" loading="lazy">
                            </div>
                            <div class="team-sizes" id="teamSizes" role="radiogroup" aria-label="Size"></div>
                        </div>

                        <div class="order-fields team-fields">
                            <label class="order-field-wide">Rider's name
                                <input type="text" name="name" autocomplete="off" maxlength="60" required>
                            </label>
                            <fieldset class="team-roles order-field-wide" id="teamRoles" hidden>
                                <legend>I'm ordering for</legend>
                                <div class="team-role-options" id="teamRoleOptions"></div>
                            </fieldset>
                            <label class="order-field-wide">Note <span class="order-optional">(optional)</span>
                                <input type="text" name="note" maxlength="200">
                            </label>
                        </div>

                        <p class="team-pick" id="teamPick" aria-live="polite"></p>
                        <button type="submit" class="btn-primary order-submit">Add my pair</button>
                    </form>

                    <div class="order-done team-done" id="teamDone" hidden>
                        <h3>You're on the list</h3>
                        <div class="team-done-pair"><img id="teamDoneImg" alt=""><p id="teamDoneText"></p></div>
                        <p>Picked the wrong size? Send it again with the same name. Your newest one is the one that counts.</p>
                        <button type="button" class="btn-primary order-submit" id="teamAgain">Add another rider</button>
                    </div>
                </div>
            </section>

            <!-- coordinator view: only with &list=<key> -->
            <section class="team-list" id="teamList" hidden>
                <div class="team-list-head">
                    <h2 class="order-checkout-title">Team list</h2>
                    <div class="team-list-actions">
                        <button type="button" class="order-toggle" id="teamRefresh">Refresh</button>
                        <button type="button" class="order-toggle" id="teamCsv">Download CSV</button>
                    </div>
                </div>
                <div class="team-share">
                    <span class="team-step-label">Send this link to your riders</span>
                    <div class="team-share-row">
                        <input type="text" id="teamRiderLink" readonly aria-label="Link for your riders">
                        <button type="button" class="btn-primary" id="teamCopy">Copy link</button>
                    </div>
                    <p class="team-share-note">Each rider opens it, picks a glove and a size and adds their name. They show up in the list below.</p>
                </div>
                <p class="team-list-status" id="teamListStatus" aria-live="polite">Loading the list...</p>

                <dl class="order-summary team-list-sum" id="teamListSum"></dl>

                <h3 class="team-sub">Pairs per glove and size</h3>
                <div class="team-table-wrap"><table class="team-table" id="teamTotals"></table></div>

                <h3 class="team-sub">Everyone on the list</h3>
                <div class="team-table-wrap"><table class="team-table" id="teamEntries"></table></div>

                <button type="button" class="btn-primary team-add-self" id="teamAddSelf">Add a rider yourself</button>
            </section>
        </div>
    </main>

__FOOTER__
    <!-- GSAP Core & ScrollTrigger -->
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
    <!-- Lenis Smooth Scroll -->
    <script src="https://unpkg.com/lenis@1.1.18/dist/lenis.min.js"></script>
    <!-- Custom JS -->
    <script src="app.js"></script>
    <script src="orders.js"></script>
    <script src="forms.js"></script>
    <script>
__SCRIPT__
    </script>
</body>

</html>
"""

SCRIPT = r"""
    (function () {
        const params = new URLSearchParams(location.search);
        const key = params.get("team") || "";
        const listKey = params.get("list") || "";
        const team = (window.GG_ORDERS || {})[key];
        const $ = (id) => document.getElementById(id);
        if (!team || !team.riders) { $("teamMissing").hidden = false; return; }

        // same Apps Script as every other form; on this computer a local test server can stand in
        const local = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
        // (&mock on localhost = tools/team-mock-server.py on port 8791)
        const ENDPOINT = (local && (localStorage.getItem("ggTeamEndpoint") || (params.has("mock") && "http://localhost:8791/exec"))) || window.GG_FORMS_ENDPOINT;
        const openedAt = Date.now();
        const esc = (s) => String(s == null ? "" : s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

        $("teamFlow").hidden = false;
        document.title = team.team + " Glove Sizes | Gloves Galore";
        if (team.logo) {
            const logo = $("teamLogo");
            logo.src = "/" + team.logo;
            logo.alt = team.team;
            logo.hidden = false;
        }
        $("teamName").textContent = team.team;

        const form = $("teamForm");
        const designs = team.designs || [{ name: "", images: team.images }];
        // picture of a design in the picker, the done screen and the list: "pick" if set, else its first image
        const pickSrc = (d) => d.pick || d.images[0].src;
        let active = 0;

        // gallery: big image + thumbnails of the chosen design
        const main = $("teamMainImg");
        const show = (i) => {
            const img = designs[active].images[i];
            main.src = "/" + img.src;
            main.alt = team.team + " glove, " + img.label;
            [...$("teamThumbs").children].forEach((b, j) => b.setAttribute("aria-current", i === j ? "true" : "false"));
        };
        const gallery = () => {
            const imgs = designs[active].images;
            $("teamThumbs").innerHTML = imgs.length < 2 ? "" : imgs.map((img, i) =>
                `<button type="button" data-i="${i}" aria-label="Show ${esc(img.label)}"><img src="/${esc(img.src)}" alt="" loading="lazy"></button>`
            ).join("");
            show(0);
        };
        $("teamThumbs").addEventListener("click", (e) => {
            const b = e.target.closest("button[data-i]");
            if (b) show(Number(b.dataset.i));
        });

        // design choice: the gloves themselves as pictures (riders don't know our design numbers);
        // the list still stores the design name for the coordinator and for us. With one design it is chosen already.
        // the first glove starts picked, so the page never opens with nothing chosen
        form.elements.design.value = designs[0].name;
        if (designs.length > 1) {
            $("teamDesignStep").hidden = false;
            // pickLabel / pickWide: the choice is something other than the glove (e.g. the strap), shown as wide pictures
            if (team.pickLabel) $("teamDesignLabel").textContent = team.pickLabel;
            if (team.pickWide) $("teamDesigns").classList.add("team-designs-wide");
            $("teamDesigns").innerHTML = designs.map((d, i) =>
                `<button type="button" class="team-design" role="radio" data-d="${i}" aria-checked="${i === 0}" aria-label="${team.pickLabel ? esc(d.name) : "Glove " + (i + 1)}"><img src="/${esc(pickSrc(d))}" alt=""></button>`
            ).join("");
            $("teamDesigns").addEventListener("click", (e) => {
                const b = e.target.closest("button[data-d]");
                if (!b) return;
                active = Number(b.dataset.d);
                form.elements.design.value = designs[active].name;
                [...$("teamDesigns").children].forEach((x) => {
                    const on = x === b;
                    x.setAttribute("aria-checked", String(on));
                });
                gallery();
                status("");
            });
        }
        gallery();

        // sizes as buttons (radio inputs underneath)
        $("teamSizes").innerHTML = team.sizes.map((s, i) =>
            `<label class="team-size"><input type="radio" name="size" value="${esc(s)}" ${i ? "" : "required"}><span>${esc(s)}</span></label>`
        ).join("");

        // Rider / Coach
        const roles = team.riders.roles || [];
        if (roles.length) {
            $("teamRoles").hidden = false;
            $("teamRoleOptions").innerHTML = roles.map((r, i) =>
                `<label class="team-size"><input type="radio" name="role" value="${esc(r)}" ${i ? "" : "checked"}><span>${esc(r)}</span></label>`
            ).join("");
        }

        // size guide toggle
        document.querySelectorAll(".order-toggle[aria-controls]").forEach((btn) => btn.addEventListener("click", () => {
            const open = btn.getAttribute("aria-expanded") !== "true";
            btn.setAttribute("aria-expanded", String(open));
            $(btn.getAttribute("aria-controls")).hidden = !open;
        }));

        const status = (msg, kind) => {
            $("teamPick").textContent = msg;
            $("teamPick").dataset.kind = kind || "";
        };

        // Apps Script answers a POST with redirects that hide the real reply, so a 2xx counts
        // as saved and only an explicit success:false is an error (same rule as forms.js)
        const post = async (data) => {
            if (!ENDPOINT) throw new Error("not-configured");
            const res = await fetch(ENDPOINT, {
                method: "POST",
                body: JSON.stringify({ form: "team-riders", team: key, subject: "Team sizes: " + team.team, // removing needs the coordinator key, so the 2.5 s spam timer must not swallow a quick click
                    _elapsed: data.action === "remove" ? 60000 : Date.now() - openedAt, ...data }),
            });
            if (!res.ok) throw new Error("HTTP " + res.status);
            const json = await res.json().catch(() => null);
            if (json && json.success === false) throw new Error(json.message || "send-failed");
        };

        form.addEventListener("submit", async (e) => {
            e.preventDefault();
            if (!form.elements.design.value) {
                status("Please pick your glove first.", "error");
                $("teamDesigns").scrollIntoView({ behavior: "smooth", block: "center" });
                return;
            }
            if (!form.reportValidity()) return;
            const data = Object.fromEntries(new FormData(form).entries());
            if (listKey) data.key = listKey;
            const btn = form.querySelector('[type="submit"]');
            btn.disabled = true;
            btn.textContent = "Adding...";
            try {
                await post(data);
                form.hidden = true;
                $("teamDoneImg").src = "/" + pickSrc(designs[active]);
                $("teamDoneImg").classList.toggle("wide", !!team.pickWide);
                $("teamDoneText").innerHTML = `<strong>${esc(data.name)}</strong><br>Size ${esc(data.size)}`;
                $("teamDone").hidden = false;
                // the form is gone, so bring the confirmation into view instead of leaving the page scrolled down
                const top = $("teamName").getBoundingClientRect().top + window.scrollY - (document.querySelector(".navbar")?.offsetHeight || 90) - 24;
                window.scrollTo({ top: Math.max(top, 0), behavior: "smooth" });
                if (listKey) setTimeout(load, 1500);
            } catch (err) {
                console.warn("Team size not sent:", err);
                status("Sorry, that didn't go through. Please try again, or message us on WhatsApp +92 314 1632509.", "error");
            } finally {
                btn.disabled = false;
                btn.textContent = "Add my pair";
            }
        });

        $("teamAgain").addEventListener("click", () => {
            form.elements.name.value = "";
            form.elements.note.value = "";
            form.querySelectorAll('input[name="size"]').forEach((r) => { r.checked = false; });
            status("");
            $("teamDone").hidden = true;
            form.hidden = false;
            form.elements.name.focus();
        });

        if (!listKey) return;

        /* ---------- coordinator view ---------- */
        // the list comes first; the rider form waits behind "Add a rider yourself"
        const product = document.querySelector("#teamFlow .order-product");
        $("teamFlow").insertBefore($("teamList"), product);
        product.hidden = true;
        $("teamList").hidden = false;
        $("teamAddSelf").addEventListener("click", () => {
            product.hidden = false;
            $("teamAddSelf").hidden = true;
            const top = product.getBoundingClientRect().top + window.scrollY - (document.querySelector(".navbar")?.offsetHeight || 90) - 24;
            window.scrollTo({ top: Math.max(top, 0), behavior: "smooth" });
        });
        $("teamLabel").textContent = "Team glove sizes: coordinator list";
        let rows = [];

        // newest entry per name counts; older ones with the same name are shown as replaced
        const settle = (entries) => {
            const sorted = [...entries].sort((a, b) => new Date(a.date) - new Date(b.date));
            const latest = {};
            sorted.forEach((r) => { latest[String(r.name).trim().toLowerCase()] = r.id; });
            return sorted.map((r) => ({ ...r, replaced: latest[String(r.name).trim().toLowerCase()] !== r.id }));
        };

        const render = () => {
            const live = rows.filter((r) => !r.replaced);
            const count = (fn) => live.filter(fn).length;
            const plural = (w) => /(ch|sh|s|x)$/i.test(w) ? w + "es" : w + "s";
            const roleSum = roles.map((r) => `<div><dt>${esc(plural(r))}</dt><dd>${count((x) => x.role === r)}</dd></div>`).join("");
            $("teamListSum").innerHTML = `<div class="order-summary-total"><dt>Total pairs</dt><dd>${live.length}</dd></div>` + (roles.length > 1 ? roleSum : "");

            const names = designs.map((d) => d.name);
            // gloves shown as small pictures, not by our design numbers
            const pic = (name, cls) => {
                const d = designs.find((x) => x.name === name);
                if (!d) return esc(name);
                const img = `<img class="${cls}" src="/${esc(pickSrc(d))}" alt="${esc(name)}" title="${esc(name)}">`;
                // when the choice is one part of the glove (pickLabel, e.g. the strap), the picture alone is a part, so the name goes with it
                return team.pickLabel ? img + `<span class="team-pic-name">${esc(name)}</span>` : img;
            };
            const sizes = team.sizes;
            const cell = (d, s) => count((x) => x.design === d && x.size === s);
            $("teamTotals").innerHTML =
                `<thead><tr><th>Size</th>${names.map((d) => `<th class="team-th-pic">${pic(d, "team-pic-head")}</th>`).join("")}<th>All</th></tr></thead><tbody>` +
                sizes.map((s) => `<tr><td>${esc(s)}</td>${names.map((d) => `<td>${cell(d, s) || ""}</td>`).join("")}<td>${count((x) => x.size === s) || ""}</td></tr>`).join("") +
                `</tbody><tfoot><tr><td>Total</td>${names.map((d) => `<td>${count((x) => x.design === d)}</td>`).join("")}<td>${live.length}</td></tr></tfoot>`;

            $("teamEntries").innerHTML = rows.length ? `<thead><tr><th>Name</th>${roles.length ? "<th>Role</th>" : ""}<th>Glove</th><th>Size</th><th>Note</th><th>Added</th><th></th></tr></thead><tbody>` +
                [...rows].reverse().map((r) => `<tr${r.replaced ? ' class="team-replaced"' : ""}>
                    <td>${esc(r.name)}${r.replaced ? ' <span class="team-tag">replaced</span>' : ""}</td>${roles.length ? `<td>${esc(r.role)}</td>` : ""}
                    <td>${pic(r.design, "team-pic-row")}</td><td>${esc(r.size)}</td><td>${esc(r.note)}</td>
                    <td>${new Date(r.date).toLocaleDateString(undefined, { month: "short", day: "numeric" })}</td>
                    <td><button type="button" class="team-remove" data-id="${esc(r.id)}" aria-label="Remove ${esc(r.name)}">Remove</button></td></tr>`).join("") + "</tbody>"
                : `<tbody><tr><td>Nobody has added a pair yet. Send your riders the rider link.</td></tr></tbody>`;
        };

        async function load() {
            $("teamListStatus").textContent = "Loading the list...";
            try {
                const res = await fetch(`${ENDPOINT}?team=${encodeURIComponent(key)}&list=${encodeURIComponent(listKey)}&t=${Date.now()}`);
                const json = await res.json();
                if (!json.ok) throw new Error(json.error || "list");
                rows = settle(json.entries || []);
                render();
                $("teamListStatus").textContent = "Updated " + new Date().toLocaleTimeString([], { hour: "numeric", minute: "2-digit" });
            } catch (err) {
                console.warn("List not loaded:", err);
                $("teamListStatus").textContent = err.message === "key"
                    ? "This list link isn't right. Please use the link we emailed you."
                    : "The list couldn't load right now. Press Refresh in a minute.";
            }
        }

        $("teamEntries").addEventListener("click", async (e) => {
            const b = e.target.closest(".team-remove");
            if (!b) return;
            const row = rows.find((r) => r.id === b.dataset.id);
            if (!row || !confirm(`Remove ${row.name} (${row.design}, ${row.size}) from the list?`)) return;
            b.disabled = true;
            try {
                await post({ action: "remove", key: listKey, id: row.id });
                setTimeout(load, 1200);
            } catch (err) {
                b.disabled = false;
                $("teamListStatus").textContent = "That entry couldn't be removed. Please try again.";
            }
        });

        $("teamRefresh").addEventListener("click", load);

        const riderLink = `${location.origin}${location.pathname}?team=${encodeURIComponent(key)}${local && params.has("mock") ? "&mock" : ""}`;
        $("teamRiderLink").value = riderLink;
        $("teamRiderLink").addEventListener("focus", (e) => e.target.select());
        $("teamCopy").addEventListener("click", async () => {
            try { await navigator.clipboard.writeText(riderLink); }
            catch (err) { $("teamRiderLink").select(); document.execCommand("copy"); }
            $("teamCopy").textContent = "Copied";
            setTimeout(() => { $("teamCopy").textContent = "Copy link"; }, 2000);
        });

        $("teamCsv").addEventListener("click", () => {
            // quoted, and a leading = + - @ made harmless so Excel never runs a name as a formula
            const q = (v) => {
                let t = String(v == null ? "" : v);
                if (/^[=+\-@\t\r]/.test(t)) t = "'" + t;
                return `"${t.replace(/"/g, '""')}"`;
            };
            const live = rows.filter((r) => !r.replaced);
            const lines = [["Name", "Role", "Design", "Size", "Note", "Added"]].concat(
                live.map((r) => [r.name, r.role, r.design, r.size, r.note, new Date(r.date).toLocaleString()]));
            const blob = new Blob([lines.map((l) => l.map(q).join(",")).join("\r\n")], { type: "text/csv" });
            const a = document.createElement("a");
            a.href = URL.createObjectURL(blob);
            a.download = `${key}-glove-sizes.csv`;
            a.click();
            URL.revokeObjectURL(a.href);
        });

        load();
    })();
"""

page = (HTML.replace("__HEAD__", head_assets).replace("__NAV__", nav)
        .replace("__FOOTER__", footer).replace("__SCRIPT__", SCRIPT.strip("\n")))
(SITE / "team.html").write_text(page, encoding="utf-8")
print("team.html written,", len(page), "chars")
