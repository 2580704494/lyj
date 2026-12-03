#!/usr/bin/env python3
"""Recalculate a five-state excerpt of PPI Appendix Table 1; stdlib only."""
import csv
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
YEARS = [2008, 2013, 2014, 2015, 2016, 2017, 2018, 2021]
STATES = ["Alabama", "Alaska", "Arizona", "Arkansas", "California"]
SOURCE = "https://www.prisonpolicy.org/phones/appendices2022_1.html"
data = {}
with (ROOT / "五州逐次调查_转录.csv").open(encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        assert row["source_url"] == SOURCE and row["scope"] == "state_prison_in_state_15min"
        k = (row["state"], int(row["year"]))
        assert k not in data, "duplicate observation"
        assert row["status"] in ("missing", "observed")
        assert (row["rate_15min_usd"] == "") == (row["status"] == "missing")
        data[k] = None if row["status"] == "missing" else float(row["rate_15min_usd"])
assert set(data) == {(s, y) for s in STATES for y in YEARS}
assert len(data) == 40 and sum(v is None for v in data.values()) == 1
assert data[("Arkansas", 2013)] is None

with (ROOT / "五州首末调查对比_生成.csv").open("w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["state", "rate_2008_usd", "rate_2021_usd", "change_usd", "observed_n"])
    for s in STATES:
        a, b = data[(s, 2008)], data[(s, 2021)]
        writer.writerow([s, f"{a:.2f}", f"{b:.2f}", f"{b - a:.2f}",
                         sum(data[(s, y)] is not None for y in YEARS)])

# Equal spacing follows SURVEY ORDER, not elapsed calendar-year distance.
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="950" height="920" viewBox="0 0 950 920">',
       '<rect width="950" height="920" fill="#fffdf8"/>',
       '<text x="40" y="40" font-size="24" fill="#182f3b">State prison in-state phone rates (selected five states)</text>',
       '<text x="40" y="65" font-size="15" fill="#425562">15-minute calls, USD · PPI survey years (not annual observations)</text>']
for j, s in enumerate(STATES):
    top = 88 + j * 162
    x0, dx = 230, 85
    baseline = top + 115
    svg.extend([
        f'<text x="40" y="{top+33}" font-size="19" fill="#182f3b">{escape(s)}</text>',
        f'<line x1="{x0}" y1="{baseline}" x2="{x0+dx*7}" y2="{baseline}" stroke="#aab9be"/>',
        f'<line x1="{x0}" y1="{baseline-96}" x2="{x0+dx*7}" y2="{baseline-96}" stroke="#e2e7e8"/>',
        f'<text x="194" y="{baseline-91}" font-size="12">8</text>',
        f'<text x="194" y="{baseline+4}" font-size="12">0</text>'])
    # Each observed point has a visible dot; never interpolate across missing.
    segment = []
    def flush():
        if len(segment) > 1:
            svg.append('<polyline points="' + " ".join(segment) +
                       '" fill="none" stroke="#137f79" stroke-width="3"/>')
        segment.clear()
    for i, y in enumerate(YEARS):
        v = data[(s, y)]
        x = x0 + i * dx
        svg.append(f'<text x="{x-16}" y="{baseline+19}" font-size="12" fill="#384c57">{y}</text>')
        if v is None:
            flush()
            svg.append(f'<text x="{x-15}" y="{top+73}" font-size="12" fill="#a84349">N/A</text>')
        else:
            cy = baseline - v / 8 * 96
            segment.append(f"{x},{cy:.2f}")
            svg.append(f'<circle cx="{x}" cy="{cy:.2f}" r="4" fill="#137f79"/>')
            if y in (2008, 2021):
                svg.append(f'<text x="{x-14}" y="{cy-9:.2f}" font-size="12" fill="#182f3b">{v:.2f}</text>')
    flush()
svg.append(f'<text x="40" y="906" font-size="11" fill="#425562">Source: {escape(SOURCE)}; gaps = missing observations; same 0–8 USD scale across panels.</text>')
svg.append("</svg>")
(ROOT / "五州调查节点小多图_生成.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
print("Validated 40 rows, 39 observed, 1 missing; wrote summary CSV and SVG.")
