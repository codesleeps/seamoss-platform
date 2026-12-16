#!/usr/bin/env python3
"""Sea Moss Gel — production, packing and digital-sales playbook (A4 PDF)."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, KeepTogether, PageBreak)
from trialsheet import flowables as sheet_flowables
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

BASE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(BASE, "fonts")
pdfmetrics.registerFont(TTFont("Serif", os.path.join(F, "DMSerifDisplay-Regular.ttf")))
for w in ("Regular", "Medium", "SemiBold", "Bold"):
    pdfmetrics.registerFont(TTFont("B-" + w, os.path.join(F, f"Barlow-{w}.ttf")))

DEEP = HexColor("#123B2F"); CREAM = HexColor("#F6F1E6"); GOLD = HexColor("#B98F45")
SEA = HexColor("#8FB39A"); INK = HexColor("#17332A")

H1 = ParagraphStyle("H1", fontName="Serif", fontSize=22, leading=25, textColor=DEEP,
                    spaceAfter=2)
SUB = ParagraphStyle("SUB", fontName="B-Regular", fontSize=9.2, leading=12,
                     textColor=HexColor("#4A6B5C"), spaceAfter=8)
H2 = ParagraphStyle("H2", fontName="B-SemiBold", fontSize=11.5, leading=14, textColor=DEEP,
                    spaceBefore=10, spaceAfter=4)
BODY = ParagraphStyle("BODY", fontName="B-Regular", fontSize=8.9, leading=12.2,
                      textColor=INK, alignment=TA_LEFT, spaceAfter=3.5)
BUL = ParagraphStyle("BUL", parent=BODY, leftIndent=9, bulletIndent=1, spaceAfter=2.2)
NOTE = ParagraphStyle("NOTE", parent=BODY, fontSize=8.3, textColor=HexColor("#6B5A32"),
                      backColor=CREAM, borderPadding=5, borderColor=GOLD, borderWidth=0.4,
                      spaceBefore=5, spaceAfter=7)
SMALL = ParagraphStyle("SMALL", fontName="B-Regular", fontSize=7.6, leading=10,
                       textColor=HexColor("#4A6B5C"))

S = []

def h1(t, s):
    S.append(Paragraph(t, H1)); S.append(Paragraph(s, SUB))

def h2(t):
    S.append(Paragraph(t, H2))

def p(t):
    S.append(Paragraph(t, BODY))

def bullet(items):
    for it in items:
        S.append(Paragraph(it, BUL, bulletText="•"))
    S.append(Spacer(1, 2))

def note(t):
    S.append(Paragraph(t, NOTE))

def table(rows, widths, head=True):
    usable = A4[0] - 36 * mm
    fixed = sum(w for w in widths if not isinstance(w, str))
    n_auto = sum(1 for w in widths if isinstance(w, str))
    if n_auto:
        rest = (usable - fixed) / n_auto
        widths = [w if not isinstance(w, str) else rest for w in widths]
    data = [[Paragraph(str(c), ParagraphStyle("c", parent=BODY, fontSize=8.1, leading=10.5,
                                              textColor=DEEP if (head and i == 0) else INK))
             for c in row] for i, row in enumerate(rows)]
    t = Table(data, colWidths=widths, hAlign="LEFT")
    cmds = [("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LINEBELOW", (0, 0), (-1, -1), 0.3, HexColor("#D8D2C2")),
            ("BOX", (0, 0), (-1, -1), 0.5, HexColor("#C9C2AE")),
            ("TOPPADDING", (0, 0), (-1, -1), 3.5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5)]
    if head:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), CREAM)]
    t.setStyle(TableStyle(cmds))
    S.append(t); S.append(Spacer(1, 5))

h1("Sea Moss Gel", "Production, packing and digital-sales playbook  ·  prepared for a UK micro-producer  ·  16 December 2026")

note("Read this first. Three things decide whether this works: the species naming on the label must match what is in the bag, the shelf-life and storage claims must be conservative, and iodine intake must be capped per serving. Everything else here is arithmetic or packaging.")

h2("1. What is being sold")
bullet([
    "<b>Product:</b> cold-blended sea moss gel, two SKUs (250 g and 500 g) in glass jars, chilled, 21-day unopened shelf life.",
    "<b>Buyer:</b> retail customer (direct-to-consumer) or a café/juice bar buying 500 g units at trade price.",
    "<b>Constraint that shapes everything:</b> it is a wet, chilled, perishable food. Digital sales mean shipping a cold product in 24–48 hours, or selling local collect/delivery. Both are covered below.",
])
p("<b>Species.</b> \u201cSea moss\u201d is a trade name for several red seaweeds. True Irish moss is <i>Chondrus crispus</i>; most \u201cgolden sea moss\u201d on the market is <i>Gracilaria</i> or <i>Eucheuma/Kappaphycus</i>. They differ in gel behaviour and iodine level. Ask the importer for the species name and keep the supplier invoice and any batch test on file — the label must say what the jar contains.")
p("<b>No health claims.</b> \u201c92 minerals\u201d, \u201cboosts immunity\u201d, \u201cdetox\u201d and similar are not defensible, not permitted as unsubstantiated claims on food, and are the fastest route to a complaint. Sell on taste, texture and convenience.")

h2("2. Making the gel — repeatable method")
table([
    ["Step", "What", "Detail"],
    ["1", "Soak", "Rinse the dried moss in cold water; soak in clean cold water, 1 part moss to 4 parts water, 4–12 h until fully rehydrated. No hot water at any stage."],
    ["2", "Rinse", "Rinse again in fresh water until grit and sand are gone. Drain."],
    ["3", "Blend", "1 cup soaked moss : 1½ cups cold water (use 2 cups for a thinner gel). Blend until smooth, 1–3 min."],
    ["4", "Decant", "Fill sterile glass jars, leaving 10 mm headspace. Tap down, wipe rim, lid, label with batch + best-before."],
    ["5", "Chill", "0–5 °C immediately. Gels set in 2–4 h."],
], [30, 62, "auto"])
p("<b>Yield:</b> 28 g dried moss makes about 2–3 cups of gel (roughly 3 jars of 250 g). <b>Wastage:</b> model 5% for trim, spills and test jars. <b>Record every batch</b> — date, lot of raw moss, jars in, water added, jars out, best-before — because if there is ever a problem, that record is your defence. The record sheet on the last page measures everything in mugs and millilitres, so a home trial works with no scales: 1 ml of gel ≈ 1 g, a 250 g jar is 250 ml, and the blend step above is already by volume.")

h2("3. Shelf life, storage and the honest claims")
bullet([
    "<b>Unopened, chilled 0–5 °C:</b> 21 days (planning figure in the costing model). Vendor guidance runs 2–4 weeks; food-safety sources are stricter. 21 days is a sensible middle for a fresh, unpreserved gel made in a home kitchen — shorten it if the jar has been out of the fridge.",
    "<b>Once opened:</b> 5 days. Print that on the label; the best-before date still applies.",
    "<b>Freeze (the practical answer to \u201chow do I keep it fresh\u201d):</b> freeze by the best-before date on the lid at \u221218 \u00b0C or below, portioned before freezing (ice-cube trays, or 1\u20132 tbsp moulds). Keeps about 3 months. Thaw in the fridge, use the thawed portion within 5 days, never refreeze. Freezing pauses bacteria; it does not kill them, so a jar that has gone warm or sat out is still a bin job after thawing.",
    "<b>Texture after freezing:</b> gel weeps slightly and is a little looser on thaw. Natural \u2014 stir it back. Quality is the reason for 3 months rather than a hard safety limit, and there is no validated study for this product, so treat it as a working standard.",
    "<b>Discard if:</b> sour smell, fizzing, jar pressure when opened, mould, grey discolouration, slumping from set to liquid.",
])
note("The dates above are a working standard, not a validated shelf-life study. If the plan grows past a few dozen jars a week, get a pH check and a quick microbiology shelf-life test (a UK lab will quote for a single product; budget a few hundred pounds). That is also what a retailer will ask for.")

h2("4. The label — what UK law requires and what is on ours")
p("Prepacked food sold to consumers in the UK must show: the food name; ingredients in descending weight order; net quantity; best-before/use-by date; name and UK address of the business; storage conditions where relevant; and any allergens emphasised. A nutrition declaration is required unless the small-producer exemption applies — it does <b>only</b> for direct supply to the consumer in small quantities. Sell into a shop or wholesaler and you need a nutrition declaration.")
bullet([
    "<b>Food name:</b> SEA MOSS GEL.",
    "<b>Ingredients:</b> Water, rehydrated sea moss (<i>species</i>) 30%. The percentage is required if you highlight an ingredient; keep it and make it match the real ratio.",
    "<b>Net quantity:</b> 250 g / 500 g — in grams, in the same field of view as the name on the front.",
    "<b>Best before + batch:</b> \u201csee lid\u201d, with a real dd/mm/yyyy date and a lot code on the lid of each jar.",
    "<b>Business name + UK address:</b> must be a real, monitored address — a home address is allowed. The PDF currently carries a placeholder; re-run the script with the real one before printing.",
    "<b>Iodine advisory:</b> voluntary but strongly advisable: contains iodine, do not exceed 2 tbsp a day, not recommended for children, pregnancy/breastfeeding, thyroid conditions, ask a doctor if on medication. This wording mirrors the caution in the research brief.",
    "<b>No \u201craw\u201d or \u201cunprocessed\u201d claim</b> — the gel is blended, so the front reads \u201ccold-blended · small batch · no additives\u201d instead.",
], )
table([
    ["Regenerate the labels", "Command"],
    ["250 g + 500 g, real brand and address", "/usr/bin/python3 /root/seamoss/mklabels.py --brand \"Brand Name\" --fbo \"Name, Street, Town, Postcode\" --species \"Gracilaria spp.\" --moss-pct 30"],
], ["auto", "auto"])
p("The script writes print-ready PDFs with 3 mm bleed, crop marks and vector text: <b>labels/sea-moss-gel-label-250g.pdf</b> (206×71 mm incl. bleed) and <b>…-500g.pdf</b> (256×78 mm). Send those straight to a label printer (or print on weatherproof sticker stock at the local print shop) — no artwork file remains to be made.")
p("Check before the first print run: the species name on the label matches the supplier paperwork, the address is real, and the ingredient percentages match your actual recipe (weigh water and moss on the first two batches to confirm 70/30).")

h2("5. Costs, price and margin")
p("The workbook <b>out/sea-moss-gel-costing.xlsx</b> is live — yellow cells are inputs, green cells calculate. Numbers below are what it returns at the current assumptions (moss \u00a310/kg, jar \u00a30.55 + lid \u00a30.18 + label \u00a30.22 + seal \u00a30.05, labour \u00a312/h at 5 min per 250 g jar, 5% wastage, batch COA \u00a3180 split over a 5 kg lot, insurance \u00a3240/yr over 1,200 jars).")
table([
    ["", "250 g", "500 g"],
    ["Cost of goods per jar", "\u00a33.12", "\u00a34.38"],
    ["Retail price (direct)", "\u00a311.95", "\u00a320.95"],
    ["Fee (2% + \u00a30.20) and postage", "\u00a35.62", "\u00a35.80"],
    ["Contribution per jar", "\u00a37.16", "\u00a314.72"],
    ["Contribution margin", "60%", "70%"],
    ["Jars/month to cover \u00a3300 fixed costs", "42", "21"],
    ["Trade price (\u221240% off RRP) and margin", "\u00a37.17 / 54%", "\u00a312.57 / 63%"],
], [110, "auto", "auto"])
p("<b>One 1 kg batch:</b> 67 jars of 250 g; revenue \u00a3800.65 at direct price; contribution \u00a3479.70 after postage and fees; about 5.6 hours of work — roughly \u00a386/hour of contribution. <b>Selling pace:</b> one batch is 67 jars and has a 21-day life, so it needs to sell at ~22 jars a week. That is the real constraint, not the production. <b>Freezing breaks that constraint:</b> freeze batches in 1\u20132 tbsp portions at \u221218 \u00b0C, they keep ~3 months, so one 1 kg batch can be made monthly and thawed as needed instead of being chased out the door in 21 days. The costing sheet\u2019s Batch planner shows the same arithmetic with a frozen life figure.")
p("<b>Market check.</b> UK 250 g sells at \u00a39.99 (Holland & Barrett, own-label) to \u00a312.45; 500 g around \u00a314–\u00a330; the median across listings works out near \u00a348/100 g. At \u00a311.95 for 250 g and \u00a320.95 for 500 g we sit in the middle of the range and are cheaper per 100 g than most branded jars. Do not launch below \u00a39.50 for 250 g — it does not cover cost plus postage.")
p("<b>Start-up money:</b> the workbook's launch sheet totals \u00a31,246 (COA \u00a3180, jars/stock \u00a373, labels \u00a3110, sealer \u00a325, insulated mailers \u00a350, insurance \u00a3240, scale \u00a38, website \u00a3300, photography \u00a380, first moss lot \u00a3180). At \u00a37.16 contribution a jar that is 174 jars to earn it back — about two and a half 1 kg batches sold out.")

h2("6. Selling digitally — the shipping problem first")
p("A chilled gel jar does not survive a standard parcel for 48 hours. Pick one of these and price it honestly:")
bullet([
    "<b>Local (launch route):</b> click-and-collect at a market stall, or same-day local delivery. Zero cold-chain cost, keeps the 21-day window, and you can take payment by card reader. Digital part = an order page with pickup slots (Shopify, Square Online or SumUp all do this for ~\u00a320–\u00a330/month).",
    "<b>Insulated 24 h (national route):</b> glass jar in a sealed food bag, ice pack, double-wall box, Royal Mail Special Delivery or a courier on a next-day service. Add \u00a34–\u00a36 to the product price or charge it at checkout. Ship Monday–Wednesday only, so nothing sits in a depot over a weekend; build in a start-of-week dispatch cut-off.",
    "<b>Frozen gel (longer reach):</b> ship frozen cubes in an insulated mailer; customer decants. Extends the window to 3 months and removes the 21-day pressure. Use the label wording \u201cfreeze by the date on the lid at \u221218 \u00b0C, in portions; use within 3 months of freezing; thaw in the fridge, use within 5 days; do not refreeze\u201d. Still perishable \u2014 never claim it is shelf-stable.",
    "<b>Do not</b> ship uninsulated gel in summer or across a weekend and claim a 21-day date. One heat-damaged jar costs more in refunds and reviews than the margin on five.",
])
p("Shelf-stable (ambient) gel — the kind sold in shops — is made with a lower pH/acid and a validated hot-fill or preservative system. That is a different product and needs formulation work and a shelf-life test before you claim it. Do not call a home-made gel ambient-stable.")

h2("7. The digital set-up, in order")
table([
    ["#", "Do this", "Why / detail"],
    ["1", "Take the supplier paperwork", "species name, batch traceability, any COA. Ask for one test on the next lot — heavy metals + iodine."],
    ["2", "Fix the recipe at 70/30", "Weigh two batches. Confirm the percentages before printing labels."],
    ["3", "Print labels with real brand + address", "mklabels.py — 2 minutes. Order 250 + 500 g together."],
    ["4", "Register the business", "Food business registration with the local council is free and must be done before selling; it is a form, not an inspection. Check whether the home kitchen needs a food-hygiene certificate \u2014 for direct sales to consumers, registration plus a documented HACCP-style plan (temperature log, batch record, cleaning log) is the baseline."],
    ["5", "Set the numbers in the workbook", "Change moss \u00a3/kg and postage to real quotes; the price ladder recomputes. Keep 250 g at \u00a311.95 and 500 g at \u00a320.95 unless cost changes."],
    ["6", "Build the shop", "Shopify / Square Online. Three pages: product, how to keep it, contact. Use the label artwork cropped as the product image until proper photography is done."],
    ["7", "Add the legal pages", "Distance-selling rules: 14-day right to cancel does not apply to perishable food, but you must still state the cooling-off terms, delivery dates, and the FBO name and address on the site."],
    ["8", "Turn on the reviews loop", "A card in every box with a QR to the product page. The 21-day shelf life means repeat buyers are the whole business \u2014 a review and a reminder at day 14 is worth more than the first sale."],
], [18, 118, "auto"])

h2("8. First month, concretely")
bullet([
    "Week 1 — get the supplier's species name and paperwork; run one 1 kg test batch; weigh the jars; photograph it.",
    "Week 2 — register with the council; print labels; set up the shop with local pickup only; price at \u00a311.95/\u00a320.95.",
    "Week 3 — stall or local drop, first sales; count what sells in 21 days. If jars are not moving at 22/week, cut batch size to 500 g.",
    "Week 4 — if local sells out, add insulated 24 h shipping with ice packs, Monday–Wednesday dispatch. Add the frozen option.",
    "Then — order an iodine + heavy-metals test on the lot (the biggest legal risk in a seaweed product), and a shelf-life check once volume justifies it.",
])
note("Two things in this pack are placeholders by design: the brand name and the business name/address on the label, and the species name if the importer says it is not Gracilaria. Change those with the CLI flags; do not print artwork before they are right.")
S.append(Spacer(1, 6))
S.append(Paragraph("Files in this pack: labels/sea-moss-gel-label-250g.pdf · labels/sea-moss-gel-label-500g.pdf · out/sea-moss-gel-costing.xlsx (Inputs, Unit economics, Batch planner, Iodine &amp; dose, Launch costs, Price ladder) · out/sea-moss-gel-trial-batch-sheet.pdf · mklabels.py · mkcosts.py · trialsheet.py", SMALL))

S.append(PageBreak())
S.extend(sheet_flowables())

out = os.path.join(BASE, "out", "sea-moss-gel-playbook.pdf")
doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                        topMargin=16 * mm, bottomMargin=14 * mm,
                        title="Sea Moss Gel - production, packing and digital-sales playbook")
doc.build(S)
print("wrote", out, os.path.getsize(out), "bytes")

# standalone printable copy of the record sheet (one page, print one per batch)
sheet = os.path.join(BASE, "out", "sea-moss-gel-trial-batch-sheet.pdf")
SimpleDocTemplate(sheet, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                  topMargin=14 * mm, bottomMargin=12 * mm,
                  title="Sea Moss Gel - trial-batch record sheet").build(sheet_flowables())
print("wrote", sheet, os.path.getsize(sheet), "bytes")
