#!/usr/bin/env python3
"""Sea moss gel costing + batch + iodine model (live formulas)."""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "out", "sea-moss-gel-costing.xlsx")

DEEP = "123B2F"; CREAM = "F6F1E6"; GOLD = "B98F45"
hdr = Font(name="Arial", size=10, bold=True, color="FFFFFF")
bold = Font(name="Arial", size=10, bold=True)
norm = Font(name="Arial", size=10)
small = Font(name="Arial", size=9, color="555555")
note = Font(name="Arial", size=9, italic=True, color="555555")
fill_h = PatternFill("solid", fgColor=DEEP)
fill_in = PatternFill("solid", fgColor="FFF2CC")   # editable
fill_out = PatternFill("solid", fgColor="E8EFE9")  # calculated
thin = Side(style="thin", color="BBBBBB")
box = Border(left=thin, right=thin, top=thin, bottom=thin)

wb = Workbook()

def title(ws, t, sub):
    ws["A1"] = t; ws["A1"].font = Font(name="Arial", size=14, bold=True, color=DEEP)
    ws["A2"] = sub; ws["A2"].font = note

def widths(ws, d):
    for k, v in d.items():
        ws.column_dimensions[k].width = v

# ---------------- 1. Inputs ----------------
ws = wb.active; ws.title = "Inputs"
title(ws, "SEA MOSS GEL — COST INPUTS", "Yellow = edit these to your real quotes/quotes. Grey = calculated. All £ GBP, ex-VAT.")
rows = [
    ("RAW MATERIAL", None, None, None),
    ("Dried sea moss — landed cost", 10.00, "£/kg", "CONFIRM with importer: purchase + freight + duty + clearance"),
    ("Moss per 250 g jar (dry)", 15.0, "g", "Rehydrates ~5x → 75 g moss + 175 g water = 250 g. 30 % QUID"),
    ("Moss per 500 g jar (dry)", 30.0, "g", "Same ratio"),
    ("Water / flavour per jar", 0.06, "£", "Filtered water + optional lime/vanilla"),
    ("PACKAGING", None, None, None),
    ("250 ml glass jar", 0.55, "£", "INDICATIVE — get a 100/500-unit quote; confirm lid is separate"),
    ("Lid", 0.18, "£", "Twist-off, 63 or 66 mm"),
    ("Wrap label (printed)", 0.22, "£", "Digital print ~500 units, 200x65 mm + 3 mm bleed"),
    ("Tamper-evident band", 0.05, "£", "Shrink band / security seal"),
    ("500 ml jar + lid + label + band", 1.24, "£", "Jar 0.72 + lid 0.22 + label 0.26 + band 0.06"),
    ("LABOUR + OVERHEAD", None, None, None),
    ("Labour rate", 12.00, "£/h", "Pay yourself; also the true cost if a helper does it"),
    ("Minutes per jar (soak, blend, jar, label, clean)", 5.0, "min", "Overnight soak is passive time"),
    ("Utilities / fridge per jar", 0.08, "£", "Blending + 3 weeks chilled storage"),
    ("Wastage allowance", 0.04, "%", "Spillage, failed batches, breakage"),
    ("QUALITY + COMPLIANCE", None, None, None),
    ("Lab COA per imported lot (iodine + As, Cd, Pb, Hg + micro)", 180.00, "£", "INDICATIVE — quote 2 UK labs. Per batch of dried moss."),
    ("Kg of dried moss per imported lot", 5.0, "kg", "Drives how far the COA cost spreads"),
    ("Product liability insurance", 240.00, "£/yr", "INDICATIVE — get quote before first sale"),
    ("Jars sold per year (planning)", 1200, "jars", "For spreading fixed yearly costs"),
    ("SALES", None, None, None),
    ("Retail price — 250 g", 11.95, "£", "Market anchors on 'Price ladder' sheet"),
    ("Retail price — 500 g", 20.95, "£", ""),
    ("Payment fee (%)", 0.02, "%", "Stripe/Shopify card fee, ex-20p fixed"),
    ("Payment fixed fee per order", 0.20, "£", ""),
    ("Cold-chain mailer (box, ice pack, fill, tape)", 0.99, "£", "INSULATIVE mailer + ice pack"),
    ("Postage actually paid (Royal Mail 24 Tracked, ~700 g)", 4.19, "£", "CONFIRM price + melt risk by season"),
    ("Postage charged to customer", 3.95, "£", "Flat rate; free over £30"),
    ("Dry goods mailer (no ice)", 0.55, "£", "For ambient stock (dried moss)"),
]
r = 4
for label, val, unit, src in rows:
    if val is None:
        ws.cell(r, 1, label).font = Font(name="Arial", size=9, bold=True, color=GOLD)
        r += 1; continue
    ws.cell(r, 1, label).font = norm
    c = ws.cell(r, 2, val); c.font = bold
    if isinstance(val, float) and val < 1:
        c.number_format = "0.00%"; c.fill = fill_in
    elif isinstance(val, float):
        c.number_format = "0.00"
    ws.cell(r, 3, unit).font = small
    ws.cell(r, 4, src).font = note
    r += 1
widths(ws, {"A": 52, "B": 11, "C": 8, "D": 62})
ws.freeze_panes = "A4"

# named cells (row numbers fixed by the list above)
I = {}
r = 4
for label, val, unit, src in rows:
    if val is not None:
        I[label] = f"Inputs!$B${r}"
    r += 1

# ---------------- 2. Unit economics ----------------
ws2 = wb.create_sheet("Unit economics")
title(ws2, "UNIT ECONOMICS — 250 g vs 500 g", "Built from 'Inputs'. Edit inputs, not this sheet.")
ws2.append([])
ws2.cell(3, 1, "").font = norm
hdrs = ["Cost line", "250 g", "500 g", "Notes"]
for i, h in enumerate(hdrs, 1):
    c = ws2.cell(3, i, h); c.font = hdr; c.fill = fill_h
ws2.cell(4, 1, "PER JAR").font = bold
lines = [
    ("Dried sea moss", f"={I['Moss per 250 g jar (dry)']}/1000*{I['Dried sea moss — landed cost']}",
     f"={I['Moss per 500 g jar (dry)']}/1000*{I['Dried sea moss — landed cost']}", "dry weight × £/kg"),
    ("Water / flavour", f"={I['Water / flavour per jar']}", f"={I['Water / flavour per jar']}*1.4", ""),
    ("Jar", f"={I['250 ml glass jar']}", f"={I['500 ml jar + lid + label + band']}", "500 g line is the bundle"),
    ("Lid", f"={I['Lid']}", "0", "in 500 g bundle"),
    ("Label", f"={I['Wrap label (printed)']}", "0", "in 500 g bundle"),
    ("Tamper band", f"={I['Tamper-evident band']}", "0", "in 500 g bundle"),
    ("Labour", f"={I['Labour rate']}/60*{I['Minutes per jar (soak, blend, jar, label, clean)']}",
     f"={I['Labour rate']}/60*{I['Minutes per jar (soak, blend, jar, label, clean)']}*1.25", "6.25 min for 500 g"),
    ("Utilities", f"={I['Utilities / fridge per jar']}", f"={I['Utilities / fridge per jar']}*1.3", ""),
]
r = 5
for name, a, b, n in lines:
    ws2.cell(r, 1, name).font = norm
    ws2.cell(r, 2, a).number_format = "0.00"
    ws2.cell(r, 3, b).number_format = "0.00"
    ws2.cell(r, 4, n).font = note
    r += 1
sub1 = r
ws2.cell(r, 1, "Sub-total materials + labour").font = bold
ws2.cell(r, 2, f"=SUM(B5:B{r-1})").number_format = "0.00"; ws2.cell(r, 2).font = bold
ws2.cell(r, 3, f"=SUM(C5:C{r-1})").number_format = "0.00"; ws2.cell(r, 3).font = bold
r += 1
ws2.cell(r, 1, "Wastage allowance").font = norm
ws2.cell(r, 2, f"=B{sub1}*{I['Wastage allowance']}").number_format = "0.00"
ws2.cell(r, 3, f"=C{sub1}*{I['Wastage allowance']}").number_format = "0.00"
waste = r; r += 1
ws2.cell(r, 1, "Lab COA share").font = norm
ws2.cell(r, 2, f"={I['Lab COA per imported lot (iodine + As, Cd, Pb, Hg + micro)']}/({I['Kg of dried moss per imported lot']}*1000/{I['Moss per 250 g jar (dry)']})").number_format = "0.00"
ws2.cell(r, 3, f"={I['Lab COA per imported lot (iodine + As, Cd, Pb, Hg + micro)']}/({I['Kg of dried moss per imported lot']}*1000/{I['Moss per 500 g jar (dry)']})").number_format = "0.00"
ws2.cell(r, 4, "spread across jars from one lot").font = note
coa = r; r += 1
ws2.cell(r, 1, "Insurance share").font = norm
ws2.cell(r, 2, f"={I['Product liability insurance']}/{I['Jars sold per year (planning)']}").number_format = "0.00"
ws2.cell(r, 3, f"={I['Product liability insurance']}/{I['Jars sold per year (planning)']}").number_format = "0.00"
ins = r; r += 1
cogs = r
ws2.cell(r, 1, "COGS PER JAR").font = bold
ws2.cell(r, 2, f"=B{sub1}+B{waste}+B{coa}+B{ins}").number_format = "0.00"; ws2.cell(r, 2).font = bold; ws2.cell(r,2).fill = fill_out
ws2.cell(r, 3, f"=C{sub1}+C{waste}+C{coa}+C{ins}").number_format = "0.00"; ws2.cell(r, 3).font = bold; ws2.cell(r,3).fill = fill_out
r += 2

# DTC block
ws2.cell(r, 1, "DIRECT-TO-CONSUMER (own site / social)").font = Font(name="Arial", size=10, bold=True, color=GOLD); r += 1
ws2.cell(r, 1, "Retail price").font = norm
ws2.cell(r, 2, f"={I['Retail price — 250 g']}").number_format = "0.00"
ws2.cell(r, 3, f"={I['Retail price — 500 g']}").number_format = "0.00"
price = r; r += 1
ws2.cell(r, 1, "Less COGS").font = norm
ws2.cell(r, 2, f"=-B{cogs}").number_format = "0.00"; ws2.cell(r, 3, f"=-C{cogs}").number_format = "0.00"; r += 1
ws2.cell(r, 1, "Less payment fees").font = norm
ws2.cell(r, 2, f"=-(B{price}*{I['Payment fee (%)']}+{I['Payment fixed fee per order']})").number_format = "0.00"
ws2.cell(r, 3, f"=-(C{price}*{I['Payment fee (%)']}+{I['Payment fixed fee per order']})").number_format = "0.00"; r += 1
ws2.cell(r, 1, "Less cold-chain pack + postage").font = norm
ws2.cell(r, 2, f"=-({I['Cold-chain mailer (box, ice pack, fill, tape)']}+{I['Postage actually paid (Royal Mail 24 Tracked, ~700 g)']})").number_format = "0.00"
ws2.cell(r, 3, f"=-({I['Cold-chain mailer (box, ice pack, fill, tape)']}+{I['Postage actually paid (Royal Mail 24 Tracked, ~700 g)']})").number_format = "0.00"; r += 1
ws2.cell(r, 1, "Shipping charged to customer").font = norm
ws2.cell(r, 2, f"={I['Postage charged to customer']}").number_format = "0.00"
ws2.cell(r, 3, f"={I['Postage charged to customer']}").number_format = "0.00"; r += 1
ws2.cell(r, 1, "CONTRIBUTION PER ORDER").font = bold
ws2.cell(r, 2, f"=SUM(B{price}:B{r-1})").number_format = "0.00"; ws2.cell(r,2).font = bold; ws2.cell(r,2).fill = fill_out
ws2.cell(r, 3, f"=SUM(C{price}:C{r-1})").number_format = "0.00"; ws2.cell(r,3).font = bold; ws2.cell(r,3).fill = fill_out
contrib = r; r += 1
ws2.cell(r, 1, "Contribution margin %").font = bold
ws2.cell(r, 2, f"=B{contrib}/B{price}").number_format = "0.0%"
ws2.cell(r, 3, f"=C{contrib}/C{price}").number_format = "0.0%"; r += 1
ws2.cell(r, 1, "Break-even orders/month on £300 fixed costs").font = norm
ws2.cell(r, 2, f"=IF(B{contrib}>0,300/B{contrib},0)").number_format = "0.0"
ws2.cell(r, 3, f"=IF(C{contrib}>0,300/C{contrib},0)").number_format = "0.0"; r += 2

# Wholesale block
ws2.cell(r, 1, "WHOLESALE / STOCKIST (25-40 % off RRP)").font = Font(name="Arial", size=10, bold=True, color=GOLD); r += 1
ws2.cell(r, 1, "Wholesale price").font = norm
ws2.cell(r, 2, f"={I['Retail price — 250 g']}*0.6").number_format = "0.00"
ws2.cell(r, 3, f"={I['Retail price — 500 g']}*0.6").number_format = "0.00"
wprice = r; r += 1
ws2.cell(r, 1, "Less COGS + 5 % delivery").font = norm
ws2.cell(r, 2, f"=-B{cogs}*1.05").number_format = "0.00"
ws2.cell(r, 3, f"=-C{cogs}*1.05").number_format = "0.00"; r += 1
ws2.cell(r, 1, "WHOLESALE CONTRIBUTION PER JAR").font = bold
ws2.cell(r, 2, f"=B{wprice}+B{r-1}").number_format = "0.00"; ws2.cell(r,2).font = bold; ws2.cell(r,2).fill = fill_out
ws2.cell(r, 3, f"=C{wprice}+C{r-1}").number_format = "0.00"; ws2.cell(r,3).font = bold; ws2.cell(r,3).fill = fill_out
r += 1
ws2.cell(r, 1, "Wholesale margin %").font = norm
ws2.cell(r, 2, f"=B{r-1}/B{wprice}").number_format = "0.0%"
ws2.cell(r, 3, f"=C{r-1}/C{wprice}").number_format = "0.0%"
widths(ws2, {"A": 52, "B": 13, "C": 13, "D": 26})

# ---------------- 3. Batch planner ----------------
ws3 = wb.create_sheet("Batch planner")
title(ws3, "BATCH PLANNER", "One production session from one lot of dried moss.")
ws3["A4"] = "Dried moss in the lot (kg)"; ws3["B4"] = 1.0; ws3["B4"].fill = fill_in; ws3["B4"].number_format="0.00"
ws3["A5"] = "Jars per kg of dried moss"; ws3["B5"] = "=ROUND(1000/Inputs!B6,0)"
ws3["A6"] = "Jars this batch (250 g)"; ws3["B6"] = "=B4*B5"; ws3["B6"].font = bold; ws3["B6"].fill = fill_out
ws3["A8"] = "Moss cost for batch"; ws3["B8"] = "=B4*Inputs!B5"; ws3["B8"].number_format = "0.00"
ws3["A9"] = "Batch time (hours)"; ws3["B9"] = "=B6*Inputs!B17/60"; ws3["B9"].number_format = "0.0"
ws3["A11"] = "Batch revenue at RRP (DTC)"; ws3["B11"] = "=B6*Inputs!B26"; ws3["B11"].number_format = "£#,##0.00"
ws3["A12"] = "Batch revenue less COGS (before postage, fees)"; ws3["B12"] = "=B11-B6*'Unit economics'!B17"; ws3["B12"].number_format = "£#,##0.00"; ws3["B12"].font = bold
ws3["A13"] = "Batch DTC contribution (after postage + fees)"; ws3["B13"] = "=B6*'Unit economics'!B25"; ws3["B13"].number_format = "£#,##0.00"
ws3["A14"] = "Contribution per hour of work"; ws3["B14"] = "=IF(B9>0,B13/B9,0)"; ws3["B14"].number_format = "£#,##0.00"
ws3["A15"] = "Lots per 5 kg import"; ws3["B15"] = "=Inputs!B22/B4"
ws3["A16"] = "Shelf life unopened (days)"; ws3["B16"] = 21; ws3["B16"].fill = fill_in
ws3["A17"] = "Jars to sell per week to clear a batch before it ages"; ws3["B17"] = "=B6/(B16/7)"; ws3["B17"].number_format = "0.0"
ws3["A19"] = "Read: if B17 is more than you can realistically sell per week, cut the batch size or freeze the surplus (1–2 tbsp portions, ice-cube trays)."
ws3["A21"] = "Frozen shelf life beyond the lid date (days)"; ws3["B21"] = 90; ws3["B21"].fill = fill_in; ws3["B21"].number_format = "0"
ws3["A22"] = "Jars to sell per week with freezing (at 90 days frozen)"; ws3["B22"] = "=B6/((B16+B21)/7)"; ws3["B22"].number_format = "0.0"; ws3["B22"].font = bold
ws3["A24"] = "Freezing pauses bacteria, it does not kill them: freeze by the lid date at −18 °C, portioned; thaw in the fridge; use within 5 days; do not refreeze."
ws3["A19"].font = note; ws3["A24"].font = note
widths(ws3, {"A": 62, "B": 16})

# ---------------- 4. Iodine ----------------
ws4 = wb.create_sheet("Iodine & dose")
title(ws4, "IODINE DOSE CALCULATOR", "Plug in the lab result. EFSA adult upper level = 600 µg/day. Assumes no leaching (conservative).")
ws4["A4"] = "Lab iodine result, dried moss (mg/kg)"; ws4["B4"] = 250; ws4["B4"].fill = fill_in
ws4["A5"] = "Dried moss per 250 g jar (g)"; ws4["B5"] = 15.0; ws4["B5"].fill = fill_in
ws4["A6"] = "Iodine per jar (µg)"; ws4["B6"] = "=B4*B5*1000/1000"; ws4["B6"].number_format = "#,##0"
ws4["A7"] = "Iodine per g of gel (µg)"; ws4["B7"] = "=B6/250"; ws4["B7"].number_format = "0.0"
ws4["A8"] = "Iodine per tbsp (15 g)"; ws4["B8"] = "=B7*15"; ws4["B8"].number_format = "#,##0"
ws4["A9"] = "Iodine per 2 tbsp"; ws4["B9"] = "=B8*2"; ws4["B9"].number_format = "#,##0"
ws4["A10"] = "% of EFSA 600 µg adult UL — 1 tbsp"; ws4["B10"] = "=B8/600"; ws4["B10"].number_format = "0%"
ws4["A11"] = "% of EFSA UL — 2 tbsp"; ws4["B11"] = "=B9/600"; ws4["B11"].number_format = "0%"
ws4["A12"] = "Max tbsp/day that stays under 80 % UL"; ws4["B12"] = "=ROUNDDOWN(480/B8,0)"; ws4["B12"].font = bold
ws4["A14"] = "RULE: if 1 tbsp exceeds 30 % of the UL, the stated daily dose must be cut or the species/ lot rejected."
ws4["A14"].font = bold
ws4["A16"] = "Reference points (mg iodine/kg, published): Chondrus crispus whole thallus ~296 (FSAI/Ireland); "
ws4["A17"] = "Gracilaria / Eucheuma typically lower — 1 g/day under the UL, 2–3 g/day reaches it. Always use YOUR COA value."
ws4["A16"].font = note; ws4["A17"].font = note
widths(ws4, {"A": 54, "B": 16})

# ---------------- 5. Launch costs ----------------
ws5 = wb.create_sheet("Launch costs")
title(ws5, "ONE-OFF / FIRST-YEAR SETUP", "Indicative. Replace with real quotes.")
launch = [
    ("Lab COA, first lot", 180, "iodine + 4 heavy metals + micro"),
    ("Jars + lids, MOQ 100", 73, "100 x 0.73"),
    ("Labels, first print run 500", 110, "digital, both sizes"),
    ("Tamper bands, 500", 25, ""),
    ("First dried moss stock 5 kg", 50, "at input £10/kg"),
    ("Product liability insurance (yr 1)", 240, "quote before selling; some policies exclude food"),
    ("Domain .co.uk (yr)", 8, ""),
    ("Selling platform (yr)", 300, "Shopify Basic ~£25/mo; £0 if you start on Instagram DMs + bank transfer"),
    ("Basic photo/props", 80, "phone camera is fine; consistent background matters more"),
    ("Local authority food business registration", 0, "FREE — required 28 days before trading"),
    ("Iodine test kit / extra COA mid-year", 180, "second lot"),
]
r = 4
for name, cost, n in launch:
    ws5.cell(r, 1, name).font = norm
    ws5.cell(r, 2, cost).number_format = "£#,##0"
    ws5.cell(r, 3, n).font = note
    r += 1
ws5.cell(r, 1, "TOTAL SETUP").font = bold
ws5.cell(r, 2, f"=SUM(B4:B{r-1})").number_format = "£#,##0"; ws5.cell(r,2).font = bold; ws5.cell(r,2).fill = fill_out
ws5.cell(r+2, 1, "Jars at £11.95 needed to recover setup (at DTC contribution)").font = bold
ws5.cell(r+2, 2, f"=B{r}/'Unit economics'!B25").number_format = "0"
widths(ws5, {"A": 52, "B": 14, "C": 60})

# ---------------- 6. Price ladder ----------------
ws6 = wb.create_sheet("Price ladder")
title(ws6, "MARKET ANCHORS (Dec 2026)", "Observed listings. Check them again before pricing — this market moves.")
anch = [
    ("Lattie's Natural Sea Moss Gel 250 g (Holland & Barrett)", 9.99, 250, "£39.96/kg. Ambient, UK-made, Chondrus crispus, mass retail"),
    ("Lattie's 250 g (wholesaler Blukoo)", 12.45, 250, "Ingredients listed: Alkaline Water 66%, Chondrus crispus 34%"),
    ("GOYU Sea Moss Gel 500 g (Holland & Barrett)", 29.99, 500, "£94.91/kg premium"),
    ("Pure Sea Moss UK — Original Gold 500 ml (DTC)", 17.95, 500, "Eucheuma; 7 infusions £16.95; free UK delivery over £30"),
    ("Amazon — golden sea moss gel 500 g", 13.99, 500, "race-to-bottom end"),
    ("Amazon median across 97 sea moss listings", 47.89, 100, "per 100 g — skewed by capsules"),
]
r = 4
for i, h in enumerate(["Listing", "Price", "Size (g)", "£/100 g", "Note"], 1):
    c = ws6.cell(r, i, h); c.font = hdr; c.fill = fill_h
r += 1
for name, p, s, n in anch:
    ws6.cell(r, 1, name).font = norm
    ws6.cell(r, 2, p).number_format = "£#,##0.00"
    ws6.cell(r, 3, s)
    ws6.cell(r, 4, f"=B{r}/C{r}*100").number_format = "£#,##0.00"
    ws6.cell(r, 5, n).font = note
    r += 1
ws6.cell(r+1, 1, "OUR PLAN").font = Font(name="Arial", size=10, bold=True, color=GOLD)
ws6.cell(r+2, 1, "250 g at £11.95 → £4.78/100 g"); ws6.cell(r+3, 1, "500 g at £20.95 → £4.19/100 g")
ws6.cell(r+4, 1, "Position: below the 500 ml DTC leader per 100 g, above the H&B ambient brand. Charge postage; free over £30.").font = note
widths(ws6, {"A": 56, "B": 10, "C": 10, "D": 10, "E": 56})

os.makedirs(os.path.dirname(OUT), exist_ok=True)
wb.save(OUT)
print("wrote", OUT)
