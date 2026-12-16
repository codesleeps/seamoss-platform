# Sea Moss Platform (placeholder brand: "Island Moss")

Storefront, label artwork, costing workbook and production playbook for a small
UK sea moss gel business. **Everything branded is a placeholder** — the brand
name, logo, address and prices are stand-ins and must be swapped before launch.

Live demo (noindex, no orders taken):
<https://seamoss.72-61-16-111.sslip.io/>

## What is in here

| Path | What it is |
| --- | --- |
| `site/` | Plain static storefront — `index.html`, `styles.css`, `app.js`, fonts, images. No build step, no dependencies. |
| `mklabels.py` | Generates print-ready label PDFs (3 mm bleed, crop marks, vector text). Placeholder-aware via CLI flags. |
| `mkplaybook.py` | Generates the A4 production / packing / sales playbook PDF (4 pages; page 4 is the trial-batch record sheet). |
| `trialsheet.py` | The one-page trial-batch record sheet (tick boxes, blanks, storage checks) — also written standalone to `out/sea-moss-gel-trial-batch-sheet.pdf`. Run directly to rebuild just the sheet. Written **volume-first** (mugs + ml, 1 ml gel ≈ 1 g) so a home trial needs no scales; pack-weight ÷ mug count gives g per mug if the moss came in a sealed pack. |
| `mkcosts.py` | Generates the costing workbook (inputs, unit economics, batch planner, iodine & dose, launch costs, price ladder). |
| `verify_costs.py` | Evaluates the workbook's formulas without Excel and prints the results. |
| `labels/` | Output: `sea-moss-gel-label-250g.pdf`, `…-500g.pdf`. |
| `out/` | Output: costing workbook, playbook PDF, trial-batch record sheet PDF, preview PNGs. |
| `infra/seamoss.conf` | nginx vhost used for the demo host. |
| `deploy.sh` | Syncs `site/` to the nginx docroot. |

## Current numbers (costing workbook, current assumptions)

- COGS: **£3.12** per 250 g jar, **£4.38** per 500 g jar
- RRP: **£11.95** / **£20.95** → contribution **£7.16** (60%) / **£14.72** (70%)
- 1 kg batch → 67 × 250 g jars → **£480** contribution, ~5.6 h work (~£86/h)
- Breakeven: **42 jars/month** (250 g); start-up **£1,246** → 174 jars to recover
- Trade price at −40%: £7.17 / £12.57

These are model outputs from assumed inputs (moss £10/kg, jar £0.55, lid £0.18,
label £0.22, seal £0.05, labour £12/h, 5% wastage, COA £180 over a 5 kg lot,
insurance £240/yr over 1,200 jars). Check every input cell before quoting them.

**The real constraint is sell-through, not margin:** a 67-jar batch has a 21-day
life, so it needs ~22 jars/week to clear. Chilled jars do not survive a 48 h
parcel — local pickup/delivery first, or insulated next-day with an ice pack
(£4–6, dispatch Mon–Wed).

**Freezing** (the standard way to keep a batch fresh): freeze by the lid date at
−18 °C in 1–2 tbsp portions; keeps ~3 months; thaw in the fridge, use within 5
days, do not refreeze. It pauses bacteria, it does not kill them. Freezing also
lifts the sell-through constraint: the Batch planner sheet takes a "frozen shelf
life beyond the lid date (days)" input (default 90) and recomputes jars/week.
Label, site and playbook all carry the same wording.

## Swapping the placeholders

1. **Brand / address / species** — regenerate labels and site images:

   ```bash
   /usr/bin/python3 mklabels.py --brand "NEW NAME" \
     --fbo "NEW NAME · real address, postcode" \
     --species "Gracilaria spp."      # must match supplier paperwork
   pdftocairo -png -r 220 -singlefile labels/sea-moss-gel-label-250g.pdf site/img/label-250
   pdftocairo -png -r 220 -singlefile labels/sea-moss-gel-label-500g.pdf site/img/label-500
   ```

2. **Logo** — replace `site/img/logo-placeholder.svg` (also the favicon).
3. **Name, prices, product copy** — `site/app.js` (`PRODUCTS`), `site/index.html`.
4. **Order e-mail** — `ORDER_EMAIL` in `site/app.js` (currently `hello@example.com`).
5. **Colours / type** — `:root` tokens in `site/styles.css`; fonts are self-hosted
   in `site/fonts/` (DM Serif Display, Barlow — both SIL OFL).
6. **Demo banner** — remove the `.notice` block in `site/index.html` once the
   name, address and prices are real.

## Deploy

```bash
./deploy.sh          # rsync site/ → /var/www/seamoss (nginx on the VPS)
```

`infra/seamoss.conf` is the vhost: `root /var/www/seamoss`, Let's Encrypt cert,
`X-Robots-Tag: noindex, nofollow, noarchive`, `nosniff`, `Referrer-Policy`.
It serves `/.well-known/acme-challenge/` from `/var/www/html` on port 80, so
`certbot renew` works with the webroot plugin without edits.

## What is NOT built yet

- **No checkout.** The basket is client-side (`localStorage`); "Request this
  order" opens a `mailto:` to a placeholder address. No payment provider, no
  delivery pricing, no stock control.
- **No fulfilment backend**, no order records, no admin view.
- **The storefront has not been checked against FIC 2014 line by line.** The
  label copy carries the FBO address, ingredient declaration, net quantity,
  best-before and batch fields, storage instruction, use guidance and an iodine
  advisory with pregnancy / thyroid / children / medication cautions. Verify
  with the local authority before selling.
- **Iodine content is unknown.** Seaweed iodine varies by ~50×; the EFSA upper
  limit is 600 µg/day (US 1,100 µg). Do not state a dose claim without a
  per-batch lab result. The popular "92 of 102 minerals" claim is fabricated —
  never put it on the site.
- **Legal entity / equity not settled.** The label names a Food Business
  Operator; that is the liable party. Settle ownership in writing first.
