#!/usr/bin/env python3
"""Evaluate the formulas in the costing workbook (no Excel needed) and print the results."""
import os, re, sys
import openpyxl

BASE = os.path.dirname(os.path.abspath(__file__))
wb = openpyxl.load_workbook(os.path.join(BASE, "out", "sea-moss-gel-costing.xlsx"))
cache = {}
busy = set()

REF = re.compile(r"(?:'([^']+)'|([A-Za-z_][A-Za-z0-9_ ]*))?!?\$?([A-Z]{1,2})\$?(\d+)")
LOCAL = re.compile(r"(?<![A-Za-z0-9_!'\"])\$?([A-Z]{1,2})\$?(\d+)(?![\dA-Za-z(])")

def cell(sheet, col, row):
    key = (sheet, f"{col}{row}")
    if key in cache:
        return cache[key]
    if key in busy:
        raise RuntimeError(f"cycle at {key}")
    v = wb[sheet][f"{col}{row}"].value
    if isinstance(v, str) and v.startswith("="):
        busy.add(key)
        v = evalb(v[1:], sheet)
        busy.discard(key)
    cache[key] = v
    return v

def evalb(expr, sheet):
    def rng(m):
        s1, s2, c1, r1, c2, r2 = m.groups()
        sh = s1 or s2 or sheet
        tot = 0.0
        for r in range(int(r1), int(r2) + 1):
            for c in range(openpyxl.utils.column_index_from_string(c1), openpyxl.utils.column_index_from_string(c2) + 1):
                v = cell(sh, openpyxl.utils.get_column_letter(c), r)
                if isinstance(v, (int, float)):
                    tot += v
        return repr(tot)
    e = re.sub(r"SUM\(([^)]*)\)",
               lambda m: str(sum(float(evalb(p.strip(), sheet) or 0)
                                 for part in [m.group(1)]
                                 for p in [part])), expr) if False else expr
    # expand SUM(a:b) or SUM(a,b)
    def do_sum(m):
        args = m.group(1).split(",")
        tot = 0.0
        for a in args:
            r = re.fullmatch(r"(?:'([^']+)'|([A-Za-z_][A-Za-z0-9_ ]*))?!?\$?([A-Z]{1,2})\$?(\d+):\$?([A-Z]{1,2})\$?(\d+)", a.strip())
            if not r:
                tot += float(evalb(a.strip(), sheet) or 0); continue
            s1, s2, c1, r1, c2, r2 = r.groups()
            sh = s1 or s2 or sheet
            for rr in range(int(r1), int(r2) + 1):
                for cc in range(openpyxl.utils.column_index_from_string(c1), openpyxl.utils.column_index_from_string(c2) + 1):
                    v = cell(sh, openpyxl.utils.get_column_letter(cc), rr)
                    if isinstance(v, (int, float)):
                        tot += v
        return repr(tot)
    while "SUM(" in e:
        e = re.sub(r"SUM\(([^()]*)\)", do_sum, e)
    # ROUND / ROUNDDOWN
    while "ROUNDDOWN(" in e:
        m = re.search(r"ROUNDDOWN\(([^(),]*),([^()]*)\)", e)
        if not m: break
        import math
        val = float(evalb(m.group(1), sheet)); n = int(float(evalb(m.group(2), sheet)))
        e = e[:m.start()] + repr(math.floor(val * 10**n) / 10**n) + e[m.end():]
    while "ROUND(" in e:
        m = re.search(r"ROUND\(([^(),]*(?:\([^()]*\)[^(),]*)*),([^()]*)\)", e)
        if not m: break
        val = evalb(m.group(1), sheet); n = int(float(evalb(m.group(2), sheet)))
        e = e[:m.start()] + repr(round(float(val), n)) + e[m.end():]
    # IF(cond, a, b) — only comparison form
    while "IF(" in e:
        m = re.search(r"IF\(([^,()]+)(<=|>=|<>|=|<|>)([^,()]+),([^,()]+),([^,()]+)\)", e)
        if not m: break
        l = float(evalb(m.group(1), sheet) or 0); op = m.group(2); r = float(evalb(m.group(3), sheet) or 0)
        ok = {"<=": l<=r, ">=": l>=r, "<>": l!=r, "=": l==r, "<": l<r, ">": l>r}[op]
        e = e[:m.start()] + "(" + (m.group(4) if ok else m.group(5)) + ")" + e[m.end():]
    # cross-sheet refs
    def xref(m):
        s1, s2, c, r = m.groups()
        sh = s1 or s2 or sheet
        v = cell(sh, c, r)
        return f"({v!r})" if isinstance(v, str) else f"({v if v is not None else 0})"
    e = re.sub(r"(?:'([^']+)'|([A-Za-z_][A-Za-z0-9_ ]*))!\$?([A-Z]{1,2})\$?(\d+)", xref, e)
    # local refs
    def lref(m):
        v = cell(sheet, m.group(1), m.group(2))
        return f"({v if v is not None else 0!r})"
    e = re.sub(r"(?<![A-Za-z0-9_!'])\$?([A-Z]{1,2})\$?(\d+)(?![\dA-Za-z(])", lref, e)
    e = e.replace("^", "**")
    return eval(e, {"__builtins__": {}}, {})

bad = []
for ws in wb.worksheets:
    print("=====", ws.title)
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value, str) and c.value.startswith("="):
                try:
                    v = cell(ws.title, c.column_letter, c.row)
                    print(f"{c.coordinate:>5}  {c.value[:58]:<58} => {v if isinstance(v,str) else round(v,4) if v is not None else None}")
                except Exception as ex:
                    bad.append((ws.title, c.coordinate, c.value, str(ex)))
print("\nERRORS:", len(bad))
for b in bad:
    print(b)
sys.exit(1 if bad else 0)
