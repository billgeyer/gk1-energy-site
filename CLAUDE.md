# GK1 Energy Site

Static marketing site for GK1 Energy LLC. Bill Geyer is an energy advisor
with GK1 Energy (not owner or founder) — public brand leads with GK1
Energy as of 2026-12-06 (see `../heat-pump-direct-mail/docs/decisions.md`
2026-12-06 entry; that project owns this cross-project decision). This
reverses the prior "Bill Geyer is the public brand" rule but does **not**
touch the separate, deliberate "independent" positioning language used
site-wide (independent of any one installer — see this file's own
`docs/decisions.md`, e.g. the 2026-07-31 "Independent Energy Advisor"
entry); that trust signal is untouched and still applies. Site still
covers solar, battery storage, heat pumps. Four hand-coded HTML pages
(`index.html`, `business-solar.html`, `privacy-policy.html`, `hello.html`),
plus a static vCard (`bill-geyer.vcf`), no build step, no framework.
Generators were deliberately dropped as a residential offering — see
`docs/decisions.md`; don't reintroduce the term without a deliberate
positioning decision.

**GK1 Energy is now a registered LLC (as of 2026-11-28)**: legal entity name
is "GK1 Energy LLC," registered office / agent address is 221 Main Street,
Suite N, Nashua, NH 03060. Footer copyright lines (`index.html`,
`business-solar.html`, `heatpump.html`, `privacy-policy.html`) say
"GK1 Energy LLC"; `privacy-policy.html`'s intro and Contact section carry the
full legal name and registered-office address. Brand-facing mentions (page
titles, hero/nav copy, `bill-geyer.vcf` ORG field, hero photo captions) were
deliberately left as plain "GK1 Energy" — those are branding, not legal
references, and weren't changed. The registered address was deliberately
**not** added to the visible site footer or `bill-geyer.vcf` (Bill's call) —
it only appears in the privacy policy's legal/contact language.

Primary service area is **New England & Long Island's East End**
(added 2026-07-31 — Bill has family/sphere-of-influence ties around
Southold; scope covers PSEG Long Island's territory specifically, not New
York State generally). Site-wide "service area" copy (meta descriptions,
hero eyebrow, footer) reflects this on both `index.html` and
`business-solar.html`.

Mental model: the site is designed as an extension of Bill's business card —
most visitors will already know who he is before they land here. It's not
optimized for cold organic search traffic.

Full rationale/decision history (why sections were merged, sourcing trails for
every state incentive figure, the OG-image gotcha, etc.) lives in
`docs/decisions.md` — read that on demand when a task needs the *why*, not
every session. This file is the always-loaded current-state summary.

**State as of 2026-07-29, ~10:00 AM ET**: both pages are live on gk1.energy
and match this repo exactly, lead form tested end-to-end and working, no
open bugs. If picking this up in a later session, check git log for
anything committed after this point before trusting the section-by-section
descriptions below at face value — they were accurate as of this tie-off,
not guaranteed to stay that way.

**2026-07-31 update, deployed and tested**: added the New York (East End
of Long Island) incentive tile to `index.html`'s Financing section,
updated service-area copy site-wide, built `hello.html` + `bill-geyer.vcf`
for phone-based networking QR handoffs, added a Long Island entry to Rate
News, alphabetized both the Financing and Rate News state tiles
(CT/ME/MA/NH/NY order), converted Rate News's "evidence" list from one
long bulleted blob into individual per-state tiles, renamed that
section's header to "region by region" (its Long Island tile isn't a
state), and clarified the Discovery step defaults to in-person. Bill
uploaded `index.html`, `business-solar.html`, `hello.html`, and
`bill-geyer.vcf` via cPanel File Manager and confirmed everything works
live as of this note.

## Pages

- `index.html` — residential site, root (`gk1.energy/`). Sections top to
  bottom: hero → How This Works (+ Recheck trust strip) → Rate News
  (evidence now individual per-state tiles, alphabetical: CT / Long Island
  / ME / MA / NH — converted 2026-07-31 from a single tile with one long
  bulleted list, easier to add/update one state at a time now) → What I
  Offer (Solar / Battery Backup / Heating & Cooling tiles) → The Process
  (4 steps, converted to the same details/summary tile pattern as the rest
  of the site 2026-07-28, was a static 4-column grid before) → Background
  & Credentials (3 tiles: Inverter & Battery Manufacturer Rep, Utility-Scale
  & Community Solar, Recheck verification) → Financing (4 methods +
  state-by-state incentives, alphabetical: CT/ME/MA/NH/NY — NY added
  2026-07-31, scoped specifically to PSEG Long Island's territory, sourced
  from tax.ny.gov, NYSERDA's Long Island dashboard, and PSEG LI's own
  rebate/net-metering pages) → Get in touch (`#leadForm`). 7 `<section>`
  blocks plus the hero header. **State tile ordering convention**: both
  the Financing and Rate News state tiles are alphabetical by state name
  — keep new state additions sorted in, don't append to the end.
- `business-solar.html` — Business Solar site for local business owners.
  Primarily owner-occupied buildings, but as of 2026-07-29 the "Who This Is
  For" copy also acknowledges landlords with commercial tenants as
  potentially viable, depending on lease structure, not a hard exclusion
  anymore. Sections: hero (headshot + hero-grid layout added 2026-07-29,
  matches index.html's pattern exactly, same CSS copied verbatim) → How
  This Works (incl. a paragraph on why commercial engineering/financing/tax treatment differs
  from residential, not just "bigger") → Who This Is For (3-question
  owner-occupied/roof/bill test) → System Types (System Types / Battery
  Storage tiles) → What It Actually Delivers (Cost Savings / Sustainability
  & ESG / Tax Incentives tiles, pure benefits, no product tiles mixed in) →
  The Process (5 tiles, same details/summary pattern as index.html:
  Discovery / Proposal / Letter of Intent and Deposit / Site survey &
  engineering / Installation & turn-on — LOI step added 2026-07-29) → Get
  in touch. CTAs route to `index.html`'s shared contact form via
  `?interest=commercial#contact`. System Types and What It Delivers used to
  be one combined section; split 2026-07-29 because mixing product tiles
  (System Types, Battery Storage) with benefit tiles (Cost Savings, ESG,
  Tax Incentives) under one heading read as incoherent.
- Almost every major section on both pages ends with a short contextual
  "Let's talk it through →" line linking to the contact form. When adding a
  new section, add one of these too, phrased for that section's topic. Use
  `&nbsp;→` (not a plain space) before the arrow so it can't wrap onto its
  own line.
- `images/` — headshot (hero photo on both pages as of 2026-07-29;
  previously index.html only), `gk1-icon-transparent.svg` /
  `gk1-icon-navy-bg.svg` (business-card logo mark, favicon + nav icon on
  both pages), `gk1-og-image.png` (OG/Twitter share image — see
  `docs/decisions.md` before regenerating). Keep images compressed
  (<500KB) before adding.
- When a positioning/scope change lands (e.g. the landlord-inclusion
  change above), check the `<meta property="og:description">` /
  `<meta name="twitter:description">` tags too — they're easy to miss
  since they're invisible in normal browsing, only surface in social
  previews and search results, and drifted stale once already
  (business-solar.html said "owner-occupied buildings" for a day after
  the copy itself had already broadened to include landlords).
- `privacy-policy.html` — linked from both footers. Matches actual current
  practice (Zoho CRM + Cal.com as the only data processors, no analytics/SMS
  automation claimed). **Keep accurate as practices change.**
- `hello.html` (added 2026-07-31) — minimal networking landing page, the
  destination for a QR code Bill shows from his phone in person. Shows an
  always-visible contact card (name, title, phone, email, plus a
  business-card-style tagline: "Solar · Battery Backup · Heat Pumps ·
  Residential · Commercial") above the buttons, so someone can see what
  they're saving before they tap "Save to my contacts" — added after Bill
  found relying on the OS to show a native vCard preview was too
  inconsistent across browsers to be the only review step, then extended
  same-day so the card reads as a mini version of Bill's physical business
  card rather than just name/phone/email. Two buttons: download
  `bill-geyer.vcf`, or go to `index.html#contact`. No nav, no footer,
  deliberately not part of the normal site navigation
  and not linked from `index.html`/`business-solar.html` — reached only via
  direct URL/QR code. Reads `?ref=` from its own URL and appends it to the
  consultation link (`index.html?ref=...#contact`) so referral tracking
  survives the hop; falls back to no param if absent. Physical print
  materials (business cards, door hangers, flyers) use a **separate** QR
  code pointing directly at `gk1.energy`, not `/hello.html` — `hello.html`
  is the phone-based networking tool only.
  - **Not resolvable at a clean `/hello` path** — this is a static site with
    no rewrite rules in the repo's `.htaccess` (see Hosting section — it
    only sets cache headers, added 2026-08-22), so it's only reachable at
    `gk1.energy/hello.html` unless Bill has configured URL rewriting on the
    cPanel side (unconfirmed as of 2026-07-31). Generate QR codes against
    the `.html` URL unless/until that's verified.
- `heatpump.html` (added 2026-10-09, **live as of 2026-12-07**) - landing page for the North Essex County heat pump direct-mail campaign (project: `../heat-pump-direct-mail/`). `noindex`. Hero + free Heating Cost Check-Up + Mass Save / HEAT Loan / utility-rate tiles with source links + sources list. Every claim comes from `../heat-pump-direct-mail/docs/claims-register.md` (official sources only, no installer names, no NEHPA, no dollar figures for utility rates); re-check the register before each mailing and keep this page in sync. Has its own short form (`#leadForm`: name, phone, optional email, best time, optional text consent, reCAPTCHA) posting to the same Zoho Web-to-Lead and tokens as `index.html`, with State fixed to MA and `?ref=` carried into `LEADCF3`; regenerating the Zoho embed means re-merging both pages. A valid `hp-` ref code also logs scan/form events to Supabase. Reachable at `gk1.energy/heatpump.html` (no clean URL; static site).
- `bill-geyer.vcf` (added 2026-07-31) — vCard 3.0, downloads from
  `hello.html`. Real phone/email (already public in the site footer), plus
  `URL:https://gk1.energy/index.html#contact` so a tap on the saved
  contact's website field drops them straight into the lead form, not just
  the homepage (deliberate — this vCard is handed out after an in-person
  conversation, so skipping to the form is the shorter path for someone
  who's already decided to follow up). No EV charging mention (dropped as
  an offering, same as generators — see conventions above).

Naming convention: `index.html` stays at the root (deliberate, for
SEO/bookmarks). New sub-pages use plain description-based slugs (e.g.
`business-solar.html`), not `bill-geyer-*`-style filenames.

## Active conventions

- Positioning: independent advisor, not installer — "my installation
  partner handles..." not "I handle...". Never imply Bill designs/installs.
- **"Independent Energy Advisor" as a literal title phrase appears once**:
  the hero lede on both `index.html` and `business-solar.html` ("I'm Bill
  Geyer, an independent Energy Advisor..."). Every other mention of his
  title — hero photo caption/alt text, meta descriptions, `hello.html`'s
  contact card, `bill-geyer.vcf` — just says "Energy Advisor" (trimmed
  2026-07-31, see `docs/decisions.md`). This doesn't change the
  independent-advisor positioning above, just how often the literal
  phrase repeats.
- Financing copy stays general/educational — never cite a specific lender's
  rates/FICO minimums as Bill's own offer.
- Battery framing intentionally differs between pages (residential =
  "Battery Backup"/resilience, business = "Battery Storage"/peak shaving) —
  not an inconsistency, don't unify it.
- "Heating & Cooling" is the section label, "heat pump(s)" is the product
  term — never "mini-split" or "HVAC" in visible copy (HVAC is fine in
  Zoho-generated JS text and code comments).
- "Commercial" is reserved for citing actual legal/tax-code terms — GK1's
  own copy always says "business solar," never "commercial solar."
- **No em dashes in visible reader-facing copy, site-wide** (Bill's
  explicit call). Internal code comments are exempt. Title tags/footer
  separators use `·`.
- Do not pull content from the "Helio Solar Finance Training Guide" PDF
  into the public site — see `docs/decisions.md` for why.

## Hosting & deployment (Spaceship / cPanel)

- Host: Spaceship, cPanel account `adomzbmfbe`.
- **Real document root for gk1.energy is the `gk1.energy` folder**
  (`/home/adomzbmfbe/gk1.energy/`), not `public_html` (unrelated/unused).
- Sitejet Builder in cPanel is a dead end — not what serves the live domain.
- LiteSpeed Cache (`lscache`) is active — a purge or short wait may be
  needed after uploading before the live site reflects a change. **This is
  separate from browser caching** — see the `.htaccess` bullet below for a
  case where LiteSpeed's own cache had nothing to purge but a visitor's
  phone still served a stale page.
- **`.htaccess` (added 2026-08-22)**: sets `Cache-Control: no-cache,
  must-revalidate` on `.html`/`.vcf` files so browsers always check back
  with the server instead of silently reusing an old cached copy after a
  deploy — this is what fixed a real bug where Bill's own Android Chrome
  kept showing the pre-update lead-form confirmation text on a page it had
  visited before, even though the server had the new version and
  LiteSpeed's cache manager showed nothing to purge. Images get a 30-day
  cache since they change rarely. **`.htaccess` is a hidden file** — Bill
  needs "Show Hidden Files" enabled in cPanel File Manager to see and
  upload it; it won't show in a normal directory listing.
- **Deploys are manual**: edit locally → commit → when Bill says a change
  is ready, upload the changed file(s) via cPanel File Manager into the
  `gk1.energy` folder. No CI/CD yet (deliberately deferred while Bill is
  still reworking content).
- git remote: `https://github.com/billgeyer/gk1-energy-site.git`. Pushing
  to GitHub does **not** touch the live site.
- **Commit and push after essentially every change** — Bill's only copy of
  this work lives on one laptop, git push is the off-machine backup.
- **2026-10-14 deploy:** Bill uploaded the new `index.html` (reCAPTCHA v2 +
  spam guard + regenerated Zoho embed) and confirmed the lead form,
  alert, and visitor confirmation work live.
- **2026-12-07 deploy (via the `spaceship-shared-hosting-server59` MCP
  server, not cPanel File Manager):** swept every page for the "GK1
  Energy" → "GK1 Energy LLC" legal-wording gap. Fixed and uploaded
  `index.html` (consent checkbox + a footer that had drifted from an
  already-approved-but-never-deployed local commit) and `business-solar.html`
  (same stale-footer gap). Re-synced `privacy-policy.html`, which was
  uploaded live significantly behind local (old phone number, "Last
  updated: July 2026", no LLC/registered-office language) — now matches
  the current local content (new phone, full LLC legal language). Also
  uploaded the already-pending `heatpump.html`. Checked `hello.html` and
  `bill-geyer.vcf`; both already matched, no changes needed. Verified
  live via `http_probe`'s `Last-Modified` headers, all dated 2026-12-07.
- **2026-12-29 deploy (MCP):** SMS consent changes (commit 76c8e24) to
  `index.html`, `heatpump.html`, `privacy-policy.html`; live file hashes
  matched the repo. Test submits from both forms with the consent box
  unchecked passed the same day.
- **Live site was current as of 2026-12-07.** All files through that date
  were confirmed live and matching the repo (see the 2026-12-07 deploy
  note above for what changed). See the earlier 2026-08-22 note below for
  the history before that.
  **This will go stale again the moment new changes are committed without
  a corresponding upload** — deploys are still manual (either cPanel File
  Manager or, as of 2026-12-07, direct file access via the
  `spaceship-shared-hosting-server59` MCP server), and git push alone
  does not touch the live site. Don't assume gk1.energy reflects the
  current repo state in a future session without checking — verify via
  `http_probe`/`fs_read` or ask Bill whether the latest changes have
  actually been uploaded yet.
- **2026-08-22 state (historical):** all files through that date (phone
  number change, "Independent Energy Advisor" trim, service-area
  rewording, the business-solar space question, the lead-form success
  panel, and `.htaccess`) were uploaded via cPanel File Manager and
  confirmed working live, including a real Android-phone caching issue
  that came up after the success-panel deploy and was traced and fixed
  (see `docs/decisions.md`, ".htaccess" section, for the full story).

## Contact info

- Footer phone: `(781) 414-5551` (iPlum, changed 2026-07-31, was a Google
  Voice number before), `tel:+17814145551`.
- Email: `bill@gk1.energy`.
- Same phone/email are in `bill-geyer.vcf` — keep in sync if either changes.

## Lead capture & scheduling architecture

- **CRM**: Zoho CRM, direct **Web-to-Lead** integration (n8n deliberately
  rejected as overkill for current volume). `#leadForm` in `index.html`
  POSTs directly to Zoho. Field details/history: `docs/decisions.md`.
- **Cal.com — implemented**: `https://cal.com/bill-geyer-ragr8q/15min`, a
  separate dedicated GK1 account (not Bill's personal one), wired into
  `index.html`'s "Get in touch" section above the form. One event type: a
  phone/Google Meet "touchpoint" call, Bill calls the attendee. Evenings/
  weekends only. The in-person first appointment is scheduled manually by
  Bill after the call, not self-service bookable.
- **Zoho Web-to-Lead — done, live, and tested.** Bill generated and
  regenerated the Zoho Web-to-Lead form twice (most recently 2026-07-29,
  to match the trimmed 4-item tech-interest picklist); `#leadForm` was
  diffed and kept current against each export (security tokens, analytics
  rid/tw, field names/values — see `docs/decisions.md` "Lead form history"
  for the diff details). Bill submitted a real test lead through the live
  form on 2026-07-29 and confirmed it worked end-to-end. Fully closed out,
  not a backlog item anymore.
- **Spam defenses — live as of 2026-10-14.** (1) **reCAPTCHA v2** on the
  Zoho web form, checked server-side by Zoho (the real fix; bots POST
  straight to Zoho and skip the page). Site key is in `index.html`; secret
  key only in Zoho settings. (2) Client-side guard in its own script after
  the `?submitted=true` handler: honeypot `gk1_hp`, <3s submit block, link
  block, 10-digit phone check. **Regenerating the Zoho embed changes the
  security tokens and wipes the CAPTCHA/guard wiring: re-merge, don't
  overwrite.** **`Referral Code = zzz` is NOT a bot tell** (Zoho defaults
  every blank Referral Code to `zzz`; real leads carry it). Real tells:
  State = `Select`, links, random-string names. Details:
  `docs/decisions.md` "Lead form spam guard" and "reCAPTCHA v2".
- **Post-submit success state — added and verified live 2026-08-22.** On
  `?submitted=true` (Zoho's redirect after a successful POST), the form's
  `.contact-panel` is hidden and replaced with `#formSuccess`, a
  confirmation panel that's `.scrollIntoView()`'d so it's immediately
  visible regardless of where the `#contact` hash landed. Includes a
  low-key Cal.com link ("If you'd rather not wait, grab a 15-minute slot
  yourself") mirroring the same offer shown above the form. Replaces the
  old `#formMsg` approach, which sat below the fold at the bottom of the
  form and was easy to miss. Shipped alongside a repo-root `.htaccess`
  (see Hosting section) after Bill's Android phone initially kept showing
  the old confirmation text due to browser-side caching predating that
  file; a one-time cache clear on his phone confirmed the fix works.
  Fully closed out. See `docs/decisions.md` for the full story.
- **Backlog: Cal.com bookings aren't captured as Zoho Leads** — no native
  connector yet. Options to check in order: Zoho Flow, Zapier/Make,
  Cal.com webhooks. Not yet researched.
- **Acknowledgement email — built 2026-10-14**, as the web form's own
  "Acknowledge Visitor" setting (template "GK1 Energy Website Visitor
  Confirmation", from/reply-to bill@gk1.energy), not a Workflow Rule. The
  Leads module has no Workflow Rules. `gk1.energy` is authenticated in Zoho
  (DKIM TXT `225626606._domainkey` + SPF include `one.zoho.com`, DNS at
  **Spaceship**, not cPanel). Before that the confirmation went to spam from
  `viazohocrm.com`. Inbox filter for the alerts and the DNS details are in
  `docs/decisions.md` "Visitor confirmation email + domain authentication".

## Open checklist (priority order)

1. Add hero tagline line: "Solar · Battery Backup · Heat Pumps" /
   "Residential · Commercial" (not yet added to the site). Originally
   confirmed wording included "Generators" — dropped from this suggestion
   since generators were later removed as a residential offering entirely;
   don't reintroduce without a deliberate call.
2. *(Optional)* basic analytics — currently none.
3. Reminder for Bill (not a site task): once copy is finalized, sync his
   bio across the site, Recheck profile, and Cal.com profile.
4. Backlog: Google Business Profile (prioritize this — service-area
   business, no home address shown) + Facebook Business Page. LinkedIn
   explicitly ruled out — Bill wants GK1 kept low-profile relative to his
   W-2 employer, Ampt.
5. Cal.com→Zoho Lead sync (see above).
6. Referral-partner tracking infrastructure — **built 2026-07-31**:
   `?ref=` passthrough (`hello.html` → `index.html` → hidden `LEADCF3`
   field) works end-to-end, plus `hello.html`/`bill-geyer.vcf` as the
   phone-based networking QR destination. Ref code naming convention
   (`soi-[name]`, `dh-[town]`, `flyer-[event]-[yr]`, `biz-[name]`,
   `tp-[name]`, `camp-[channel]-[month-yr]`) is documented in
   `docs/decisions.md`. **QR code generation: use QR Code Monkey (or
   similar), not Claude Code** — decided 2026-07-31. A QR code just
   encodes a URL, there's no session history that makes generating the
   image itself better done here; QR Code Monkey gets Bill logo
   embedding, brand colors, and fast self-serve generation for new ref
   codes without waiting on a Claude Code session. Claude Code stays
   useful for deciding the URL/ref-code itself and keeping the convention
   documented, not for producing the QR image. **Still backlog**: Bill
   hasn't generated/printed any actual QR codes yet, and the cPanel
   `/hello` clean-URL question (see `hello.html` bullet above) is
   unresolved. Coordinate referral-code conventions with the separate
   Zoho CRM referral-commissions object
   design (see "Other context" below) before rolling this out to any
   partner.

**Zoho Web-to-Lead is done** (see above) — no longer an open item.

Bill is planning a broader round of content rewrites across both pages —
don't push anything live without confirming first.

## Other context

- A future solar estimator page (roof type + bill → calculation) was
  discussed and confirmed as a good idea but deliberately deferred — needs
  real backend logic, don't stub it in unprompted.
- **Separate, unrelated CRM build-out — not tracked in this repo.** Bill's
  Zoho CRM object design (Contact/Property/Lead fields, referral
  commissions) lives as its own handoff docs in Google Drive:
  `My Drive (bill@gk1.energy)\02_AREAS\Marketing_Brand\GK1-CRM-Decision-Handoff_*.md`.
  Pointer only — only relevant here if a task explicitly touches the
  CRM/lead-data side rather than the website itself.

## Adding to this file

Keep this file to current state + active conventions + pointers. When a
task produces new rationale, history, or a "here's why we chose X over Y"
writeup, put it in `docs/decisions.md`, not here — that keeps this file
cheap to load every session.
