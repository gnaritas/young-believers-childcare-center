# DEPLOY — Young Believers Child Care Center (Holdrege, NE)

Card: t_4902fd7c (websites board) · Built 2026-12-11 · BUILD COMPLETE, PITCH PARKED (pre-open + photos gate)

## What this is
Template v2 multi-page demo for a PRE-OPEN licensed child care center.
Shop opens Friday 2026-12-18 (ribbon cutting + open house, Thrive Childcare Building,
1418 Broadway, Holdrege — centralnebraskatoday.com/2026-12-11/431095/).
License address of record: 110 14th Avenue, Holdrege, NE 68949 (stepuptoquality.ne.gov).
Owner email (published, state directory): youngbelieverschildcare@gmail.com.

## Deploy facts
- Railway: dedicated project young-believers-childcare-center c20a5fcd-6aa7-4a43-b130-5680c0800382
  service 9718b8a5-4208-4282-aa33-a2f81c3c2b64, ws "Ramon Leon's Projects", env production.
- Origin: https://young-believers-childcare-center-demo.up.railway.app (domain 05364ab4-d960-4b19-9ed1-f689a90c8906)
- Repo: github.com/gnaritas/young-believers-childcare-center (public), commit 1a2edb3, branch main.
- railpack.json node pin present (provider node, `node server.js`) — staticfile trap avoided.
- BREVO_API_KEY set service-level (xkeysib… from ~/.hermes/secrets/brevo_smtp_key.txt line 2).
- Final deploy after var-set: 5e8f3750 SUCCESS (redeploy), first 6e769397 REMOVING.

## Site shape (11 pages, zero JS)
index, services, infant-care, toddler-care, preschool, school-age-care, about, contact,
privacy, thanks, 404 + sitemap.xml + robots.txt + style.css + favicon.svg + og.png + pixel.gif.
JSON-LD: ChildCare on home (NAP+geo), BreadcrumbList on privacy. noindex on every page + X-Robots-Tag.
Facts-only: hours/ages/staff/capacity/license/director from stepuptoquality.ne.gov listing;
ribbon-cutting block from centralnebraskatoday.com article; directory boilerplate marked [DIR].
No invented prices/menu/phone beyond the published (402) 405-5254.

## Acceptance receipts (2026-12-11)
- _verify.py: 11 pages, fail: [] warn: [] (post-fix: twitter meta, skip-link, stylesheet link,
  privacy JSON-LD, sitemap index URL, hero wrap div, .css MIME typo).
- 200-walk: all pages 200 correct content-types, /healthz 200, 404 route 404, og.png 30KB.
- Funnel proofs on FINAL container: OPEN pixel 200 image/gif 43B; canonical OPEN/CLICK/CONTACT
  lines logged (bare console.log shape); X-Robots-Tag: noindex, nofollow on every response.
- Form relay: POST /contact → 303 /thanks ×2 (tokens ycform-1211a/-1211c), no MAILERR;
  mailbox read-back INBOX uids 4273+4276 on jarvis@onsmalltalk.com with body tokens present.
  NOTE: subjects are RFC2047 Q-encoded with em dash (=E2=80=94, spaces as _) — plain-text
  IMAP searches for the shop-name phrase miss them; search body tokens or ycform tokens.
- Render sweep: render_sweep.py PASS, 11 pages × 2 viewports = 22 shots, overflow 0,
  console errors 0 (only the expected 404 resource note), map iframe present on /contact.
- Vision battery: 5 calls (desktop sheet, mobile sheets a/b, index desktop, contact desktop)
  — all VERDICT: CLEAN. Shots mirrored at shots/ (durable).
- Photos-first harvest: shop_photos.py → NOMATCH (best: Trinity Child Care Center, the card's
  warned-about auto-correct twin; city_hit=False). Pre-open shop, NO own GBP listing yet →
  legitimately zero own photos. PITCH HOLD per ruling 2026-12-03 A; revisit after 12-18 open.

## Bookkeeping
- lane.db: deploys row + services row upserted via sites_agency_state.py; export + verify
  5× IDENTICAL rc=0 (189 slugs deploy_state).
- shop_tz seeded: America/Chicago (source: 110 14th Avenue, Holdrege NE — central-NE = Central).
- pitch_registry.jsonl: 0 rows for this business (youngbeliev* scan) — never-pitch-twice clean.

## Pitch state — PARKED
Pre-open: pitch window is AFTER the 2026-12-18 opening AND the photos gate (≥3 own photos).
Card parked scheduled SCHEDULED_UNTIL=2026-12-19T07:30:00-06:00 (Sat morning CT, in-window).
Wake contract:
1. Re-run shop_photos.py; if ≥3 own photos → inject gallery (shop_photos_inject.py), vision-check
   signage, then send v7 pitch "Website demo for Young Believers Child Care Center"
   (founder bundle $249+$39 31-day trial; registry re-check first; tz gate fail-closed).
2. Zero own photos → HOLD: gallery card owner-sourced (needs_input) OR press/ribbon-event photos
   (Platform 3 Furniture precedent: county ribbon-event photos counted) — pitch parks +7d.
3. Owner launched own site (youngbelieverschildcare.com placeholder flips to real content)
   → HAS-SITE kill, registry type=has_site.
4. Copy note: banner says "Grand opening — Friday, December 18, 2026"; post-open pitch may want
   an "Now open" refresh — one consolidated revision round is inside the founder terms.

## Teardown bar (if killed pre-pitch)
railway service delete 9718b8a5-4208-4282-aa33-a2f81c3c2b64 (project delete c20a5fcd if no
other services), gh repo delete gnaritas/young-believers-childcare-center --yes,
rm -rf sites/young-believers-childcare-center + /Users/rleon/sites copy, lane.db delete deploy +
delete service, export, ledger NO + teardown reason.
