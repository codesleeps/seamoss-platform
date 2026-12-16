#!/usr/bin/env python3
"""One-page trial-batch record sheet (tick boxes + blanks), shared by the
playbook appendix and the standalone printable PDF."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (Paragraph, Spacer, Table, TableStyle,
                                Flowable, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

BASE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(BASE, "fonts")
pdfmetrics.registerFont(TTFont("Serif", os.path.join(F, "DMSerifDisplay-Regular.ttf")))
for w in ("Regular", "Medium", "SemiBold", "Bold"):
    pdfmetrics.registerFont(TTFont("B-" + w, os.path.join(F, f"Barlow-{w}.ttf")))

DEEP = HexColor("#123B2F"); CREAM = HexColor("#F6F1E6"); GOLD = HexColor("#B98F45")
INK = HexColor("#17332A"); RULE = HexColor("#B9B2A0"); MUTED = HexColor("#4A6B5C")

USABLE = A4[0] - 36 * mm

TITLE = ParagraphStyle("TITLE", fontName="Serif", fontSize=19, leading=21, textColor=DEEP,
                       spaceAfter=1)
SUBT = ParagraphStyle("SUBT", fontName="B-Regular", fontSize=8.2, leading=10.5,
                      textColor=MUTED, spaceAfter=2)
SEC = ParagraphStyle("SEC", fontName="B-SemiBold", fontSize=10.2, leading=12.5,
                     textColor=DEEP, spaceBefore=4.0, spaceAfter=2.5)
LAB = ParagraphStyle("LAB", fontName="B-Regular", fontSize=7.8, leading=9.4, textColor=INK)
HINT = ParagraphStyle("HINT", fontName="B-Regular", fontSize=7.2, leading=9.2,
                      textColor=HexColor("#7A7566"))
TICK = ParagraphStyle("TICK", fontName="B-Regular", fontSize=7.8, leading=9.6, textColor=INK)
BIG = ParagraphStyle("BIG", fontName="B-Regular", fontSize=8.6, leading=11, textColor=INK)
SMALL = ParagraphStyle("SMALL", fontName="B-Regular", fontSize=7.2, leading=9.4, textColor=MUTED)


class Tick(Flowable):
    """An empty square to be ticked in pen."""
    def __init__(self, size=8.5):
        Flowable.__init__(self)
        self.width = self.height = size

    def draw(self):
        c = self.canv
        c.saveState()
        c.setLineWidth(0.55)
        c.setStrokeColor(INK)
        c.rect(0, 0, self.width, self.height, stroke=1, fill=0)
        c.restoreState()


def _style():
    return [("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]


def fields(rows, widths=None):
    """rows: list of [label, '', label, ''] — the '' cells get a write-on rule."""
    widths = widths or [52 * mm, 35 * mm, 52 * mm, 35 * mm]
    data = []
    for r in rows:
        data.append([Paragraph(c, LAB) if c else "" for c in r])
    t = Table(data, colWidths=widths, hAlign="LEFT")
    cmds = _style() + [("BOTTOMPADDING", (0, 0), (-1, -1), 7.5)]
    for j in range(1, len(widths), 2):
        cmds.append(("LINEBELOW", (j, 0), (j, -1), 0.45, RULE))
    t.setStyle(TableStyle(cmds))
    return t


def fullrow(rows, widths=None):
    """Full-width comment lines: [label, ''] with the rule across the space."""
    widths = widths or [66 * mm, 108 * mm]
    data = [[Paragraph(c, LAB) if c else "" for c in r] for r in rows]
    t = Table(data, colWidths=widths, hAlign="LEFT")
    cmds = _style() + [("BOTTOMPADDING", (0, 0), (-1, -1), 9),
                       ("LINEBELOW", (1, 0), (1, -1), 0.45, RULE)]
    t.setStyle(TableStyle(cmds))
    return t


def ticks(items, cols=2, widths=None):
    n_rows = (len(items) + cols - 1) // cols
    data = []
    for i in range(n_rows):
        row = []
        for c in range(cols):
            k = i * cols + c
            if k < len(items):
                row += [Tick(), Paragraph(items[k], TICK)]
            else:
                row += ["", ""]
        data.append(row)
    tw = 12
    rest = (USABLE - cols * tw) / cols
    widths = widths or [tw, rest] * cols
    t = Table(data, colWidths=widths, hAlign="LEFT")
    cmds = _style() + [("BOTTOMPADDING", (0, 0), (-1, -1), 2.6),
                       ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]
    t.setStyle(TableStyle(cmds))
    return t


def rule_gap(h=1):
    return Spacer(1, h)


def box(par):
    t = Table([[par]], colWidths=[USABLE], hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CREAM),
                           ("LINEBEFORE", (0, 0), (0, -1), 2.2, GOLD),
                           ("LEFTPADDING", (0, 0), (-1, -1), 7),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                           ("TOPPADDING", (0, 0), (-1, -1), 5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t


def flowables():
    S = []
    add = S.append

    add(Paragraph("Trial-batch record sheet — no scales", TITLE))
    add(Paragraph("Sea moss gel · one sheet per trial batch · every amount is in mugs and millilitres; "
                  "1 ml of gel weighs about 1 g, so ml reads as grams · a trial jar is a bench test — never for sale", SUBT))

    add(box(Paragraph(
        "<b>Measuring with no scales.</b> Pick one mug and one jug and use them for every batch. "
        "Water ratio is by volume: same mug of water as drained moss (1:1), thin to 1:1.5 if it will not turn. "
        "Yield is the volume in the jug (or the number of filled jars). A whole bag is a valid batch unit: measure it in mugs, use it entire, and record it as one trial. "
        "If the moss came in a sealed pack with a printed weight, split the pack into equal mugs and count them: "
        "<b>pack grams ÷ mugs = grams per mug</b> — write that in section 1 and you have a working scale.",
        ParagraphStyle("BOX", fontName="B-Regular", fontSize=7.6, leading=9.8, textColor=INK))))

    # 1. Measure and soak
    add(Paragraph("1 &nbsp;Measure and soak &nbsp;<font size=7.5 color=#4A6B5C>one mug of dry moss is the trial unit · "
                  "cold water only, 6–8 h</font>", SEC))
    add(fields([
        ["Date", "", "Batch code", ""],
        ["Moss lot / species", "", "Dry moss — mugs (loosely packed) or 1 bag", ""],
        ["Soak water — mugs cold", "", "Hours soaked", ""],
        ["Pack calibration: g per mug", "", "Drained moss — mugs (approx.)", ""],
    ]))
    add(ticks(["Cold water only — no hot water at any stage",
               "Rinsed in fresh water until no grit",
               "Soaked 6–8 h; moss fully rehydrated, no hard core",
               "Debris / off-colour bits picked out"], cols=2))

    # 2. Blend
    add(Paragraph("2 &nbsp;Blend and measure the yield", SEC))
    add(fields([
        ["Water added for blending — mugs", "", "Blend time (min)", ""],
        ["GEL OUT — gel volume (ml)", "", "Jars filled (250 g / 500 g)", ""],
    ]))
    add(ticks(["Same mug of water as moss volume (1:1)",
               "Thinned to 1:1.5, pours like thick cream",
               "Blended 1–3 min, no grit on the tongue",
               "Volume read off the jug, or counted in filled jars"], cols=2))

    # 3. Jar and set
    add(Paragraph("3 &nbsp;Jar and set", SEC))
    add(fields([
        ["Time into fridge", "", "Fridge temperature (°C)", ""],
        ["Set time (h) — target 2–4 h", "", "Jars set firm (count)", ""],
    ]))
    add(ticks(["Filled to 10 mm below the rim — same fill every jar",
               "Each lid dated (dd/mm/yyyy) and batch-coded",
               "Set firm — holds its shape on a spoon",
               "Jars straight into 0–5 °C after filling"], cols=2))

    # 4. The three numbers
    add(Paragraph("4 &nbsp;The three numbers — the whole point of the trial", SEC))
    add(fields([
        ["Yield: ml of gel per mug of dry moss", "", "Water ratio that gave a set gel", ""],
        ["Held 5 days opened? (yes / no)", "", "1 mug dry \u2248 g (from the pack)", ""],
        ["Gel out from one mug of dry (ml)", "", "10 mugs dry: 250 g jars (count)", ""],
    ]))

    # 5. Taste and freeze test
    add(Paragraph("5 &nbsp;Taste and freeze test", SEC))
    add(fullrow([
        ["Day 1 — texture / salt / souring", ""],
        ["Day 5 — texture / salt / souring", ""],
        ["Day 7 — frozen spoon thawed: weep? stirs back?", ""],
    ]))
    add(ticks(["Sour smell", "Fizzing", "Jar pressure on opening",
               "Mould or grey colour", "Set gel slumped to liquid", "Nothing wrong"], cols=3))

    # 6. Storage checks
    add(Paragraph("6 &nbsp;Storage checks — tick what you actually did", SEC))
    add(ticks([
        "Fridge at 0–5 °C, thermometer checked",
        "Opened jar dated, used within 5 days",
        "Frozen by the lid date at −18 °C or below",
        "Frozen in portions (1–2 tbsp / cube), labelled",
        "Frozen no longer than 3 months",
        "Thawed in the fridge, not on the counter",
        "Thawed portion used within 5 days",
        "Never refrozen",
        "Thawed gel looser — stirred back",
        "Nothing kept past its date",
    ], cols=2))

    # 7. Verdict
    add(Paragraph("7 &nbsp;Verdict", SEC))
    add(ticks(["Repeat this batch as it was", "Change one thing next time", "Stop — not worth making"], cols=3))
    add(fullrow([
        ["Change for the next batch", ""],
        ["Signed / date", ""],
    ], widths=[40 * mm, 134 * mm]))

    add(Paragraph("No scale needed: 1 ml gel ≈ 1 g and a 250 g jar = 250 ml. Cold water only · fridge 0–5 °C · "
                  "5 days once opened · freeze by the lid date at −18 °C for up to 3 months · thaw in the fridge, "
                  "use within 5 days · never refreeze.", SMALL))
    return S


if __name__ == "__main__":
    from reportlab.platypus import SimpleDocTemplate
    out = os.path.join(BASE, "out", "sea-moss-gel-trial-batch-sheet.pdf")
    SimpleDocTemplate(out, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                      topMargin=14 * mm, bottomMargin=12 * mm,
                      title="Sea Moss Gel - trial-batch record sheet").build(flowables())
    print("wrote", out, os.path.getsize(out), "bytes")