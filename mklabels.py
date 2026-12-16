#!/usr/bin/env python3
"""Sea Moss Gel label artwork (print-ready PDF, 3 mm bleed).

Usage: /usr/bin/python3 mklabels.py [--brand "ISLAND MOSS"] [--fbo "Name, Address"]
Edit BRAND / FBO / SPECIES / addresses here, then re-run for both sizes.
"""
import argparse, os
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

BASE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(BASE, "fonts")
pdfmetrics.registerFont(TTFont("Serif", os.path.join(F, "DMSerifDisplay-Regular.ttf")))
pdfmetrics.registerFont(TTFont("SerifIt", os.path.join(F, "DMSerifDisplay-Italic.ttf")))
for w in ("Light", "Regular", "Medium", "SemiBold", "Bold"):
    pdfmetrics.registerFont(TTFont("B-" + w, os.path.join(F, f"Barlow-{w}.ttf")))

DEEP   = HexColor("#123B2F")
CREAM  = HexColor("#F6F1E6")
GOLD   = HexColor("#B98F45")
SEA    = HexColor("#8FB39A")
INK    = HexColor("#17332A")

# ---- product defaults (change here) ----
BREW = dict(
    species="Gracilaria spp. (gold sea moss)",
    moss_pct=30,          # rehydrated sea moss, QUID
    origin="Jamaica",
)

def tracked(c, x, y, text, font, size, tracking, color):
    """Letter-spaced text; returns end x."""
    c.setFillColor(color); c.setFont(font, size)
    for ch in text:
        c.drawString(x, y, ch)
        x += c.stringWidth(ch, font, size) + tracking
    return x

def frond(c, x, y, h, color, lw=0.45, alpha=1.0, flip=1):
    """Simple vector sargassum frond: a curved stem with leaf blobs."""
    c.saveState()
    c.setStrokeColor(color); c.setFillColor(color)
    c.setLineWidth(lw); c.setStrokeAlpha(alpha); c.setFillAlpha(alpha)
    p = c.beginPath()
    p.moveTo(x, y)
    p.curveTo(x + 6 * mm * flip, y + h * 0.3, x - 5 * mm * flip, y + h * 0.65, x + 2 * mm * flip, y + h)
    c.drawPath(p, stroke=1, fill=0)
    n = 7
    for i in range(1, n + 1):
        t = i / (n + 1)
        px = x + (-3 * mm) * flip * (1 - abs(2 * t - 1))
        py = y + h * t
        s = (1.0 - 0.35 * t)
        c.ellipse(px - 1.3 * mm * s, py, px + 1.3 * mm * s, py + 4.2 * mm * s, stroke=0, fill=1)
        c.ellipse(px - 3.0 * mm * s, py + 1.6 * mm * s, px - 0.6 * mm * s, py + 5.0 * mm * s, stroke=0, fill=1)
    c.restoreState()

def wrap(c, text, x, y_mm, maxw_pt, font, size, leading_mm, color, X=None):
    """y_mm in trim-mm; returns next y in trim-mm."""
    c.setFillColor(color); c.setFont(font, size)
    words = text.split(); line = ""
    y = y_mm
    for w in words:
        t = (line + " " + w).strip()
        if c.stringWidth(t, font, size) <= maxw_pt:
            line = t
        else:
            c.drawString(x, X(y), line); y -= leading_mm; line = w
    if line:
        c.drawString(x, X(y), line); y -= leading_mm
    return y

def make(size_g, width_mm, height_mm, brand, fbo, outpath):
    bleed = 3
    W, H = (width_mm + 2 * bleed) * mm, (height_mm + 2 * bleed) * mm
    c = canvas.Canvas(outpath, pagesize=(W, H))
    c.setTitle(f"Sea Moss Gel label {size_g} g")
    # background (full bleed)
    c.setFillColor(CREAM); c.rect(0, 0, W, H, stroke=0, fill=1)

    def X(v): return (bleed + v) * mm   # trim coords -> page
    split = width_mm * 0.50

    # faint fronds in the front zone
    frond(c, X(split - 14), X(8), 46 * mm, SEA, lw=0.5, alpha=0.55)
    frond(c, X(split - 24), X(2), 58 * mm, SEA, lw=0.5, alpha=0.35, flip=-1)
    frond(c, X(split - 5), X(0), 38 * mm, SEA, lw=0.5, alpha=0.30, flip=-1)

    # ---------- front ----------
    fx = bleed + 8
    tracked(c, X(fx), X(height_mm - 11), brand.upper(), "B-SemiBold", 7.5, 2.1, DEEP)
    c.setFillColor(GOLD); c.rect(X(fx), X(height_mm - 14), 12 * mm, 0.55 * mm, stroke=0, fill=1)

    c.setFillColor(DEEP)
    c.setFont("Serif", 33)
    c.drawString(X(fx), X(30), "Sea Moss")
    c.setFont("SerifIt", 33)
    c.drawString(X(fx), X(18), "Gel")

    c.setFillColor(DEEP); c.setFont("B-Medium", 5.6)
    tracked(c, X(fx), X(11.5), "COLD-BLENDED  ·  SMALL BATCH  ·  NO ADDITIVES", "B-Medium", 5.6, 0.55, DEEP)

    # bottom green band on the front half
    c.setFillColor(DEEP); c.rect(X(0), X(0), split * mm, 9.2 * mm, stroke=0, fill=1)
    c.setFillColor(CREAM); c.setFont("B-SemiBold", 10.5)
    c.drawString(X(fx), X(3.2), f"{size_g} g")
    c.setFont("B-Regular", 6.2); c.setFillColor(CREAM)
    c.drawRightString(X(split - 7), X(3.6), "KEEP REFRIGERATED")

    # ---------- back ----------
    bx = bleed + split + 6
    y = bleed + height_mm - 7.5
    bw = width_mm - split - 6 - 5   # text width in mm
    lh = 2.45

    cx = X(bx)
    c.setFillColor(DEEP); c.setFont("B-SemiBold", 6.2)
    tracked(c, cx, X(y), "SEA MOSS GEL", "B-SemiBold", 6.2, 0.9, DEEP)
    y -= 3.6

    body = [
        ("B-SemiBold", f"Ingredients: Water, rehydrated sea moss ({BREW['species']}) {BREW['moss_pct']}%."),
        ("B-Regular", f"Gold sea moss harvested in {BREW['origin']}, rehydrated and cold-blended in the UK."),
        ("B-SemiBold", "Storage: keep refrigerated 0–5 °C. Once opened, use within 5 days."),
        ("B-SemiBold", "Freezing: freeze by the date on the lid at −18 °C, in portions. Use within 3 months "
                       "of freezing. Thaw in the fridge and use within 5 days. Do not refreeze."),
        ("B-SemiBold", "Best before: see lid (dd/mm/yyyy).  Batch: see lid."),
        ("B-Regular", "Use: 1–2 tbsp a day in smoothies, juices or straight from the spoon."),
        ("B-SemiBold", "Contains iodine. Do not exceed 2 tbsp a day. Not recommended for children, "
                       "nor for anyone who is pregnant or breastfeeding, or has a thyroid condition. "
                      "If you take medication, ask your doctor first."),
        ("B-Regular", f"Net weight {size_g} g.  Made in the UK.  Packed by: {fbo}"),
    ]
    for font, txt in body:
        y = wrap(c, txt, cx, y, bw * mm, font, 5.15, lh, INK, X)
        y -= 1.1

    # footer line
    c.setFillColor(SEA); c.rect(cx, X(9.4), bw * mm, 0.25 * mm, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont("B-Regular", 4.9)
    c.drawString(cx, X(6.2), "Glass jar and lid: recycle.  Label: check local rules.")
    c.setFillColor(GOLD); c.setFont("B-SemiBold", 5.0)
    c.drawRightString(X(bleed + width_mm - 6), X(2.4), "A little sea, every day.")

    # crop marks (outside trim)
    c.setStrokeColor(HexColor("#000000")); c.setLineWidth(0.25)
    for xx in (bleed, bleed + width_mm):
        c.line(X(xx) if False else xx * mm, H, xx * mm, H + 2 * mm)
        c.line(xx * mm, 0, xx * mm, -2 * mm)
    c.showPage(); c.save()

    # bleed guide note on page edge
    print("wrote", outpath, f"{width_mm+2*bleed}x{height_mm+2*bleed} mm incl. 3 mm bleed")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--brand", default="ISLAND MOSS")
    ap.add_argument("--fbo", default="ISLAND MOSS · 12 Example Road, London, E1 6AN")
    ap.add_argument("--moss-pct", type=int, default=30)
    ap.add_argument("--species", default="Gracilaria spp.")
    ap.add_argument("--out", default=os.path.join(BASE, "labels"))
    a = ap.parse_args()
    BREW["moss_pct"] = a.moss_pct
    BREW["species"] = a.species
    os.makedirs(a.out, exist_ok=True)
    make(250, 200, 65, a.brand, a.fbo, os.path.join(a.out, "sea-moss-gel-label-250g.pdf"))
    make(500, 250, 72, a.brand, a.fbo, os.path.join(a.out, "sea-moss-gel-label-500g.pdf"))
