#!/usr/bin/env python3
"""
build_report.py — render an SDLC report from a metrics JSON file.

Output: self-contained HTML (inline SVG charts + an inline Graphviz lineage
diagram) and, if wkhtmltopdf is available, a PDF.

Usage:
    python3 build_report.py --data examples/sample-sprint.json \
        --period 14d --out reports/snapshots --format html,pdf

Periods: 7d | 14d | 30d | 90d | sprints:N | custom:YYYY-MM-DD..YYYY-MM-DD
The period is a label/selector only; this script renders whatever the data
JSON contains. Data extraction (Jira, etc.) is done by the skill/command.
"""
import argparse, json, os, shutil, subprocess, sys, datetime, html

# ---------- palette ----------
C = {"ink": "#1e2327", "muted": "#5b6470", "line": "#d7dce2",
     "accent": "#2f6df6", "good": "#1f9d57", "warn": "#d9a300", "bad": "#d23f3f",
     "band1": "#9fb8ff", "band2": "#5b86f0", "band3": "#274bb5", "bg": "#ffffff"}

def esc(s): return html.escape(str(s))

def status_color(s):
    return {"good": C["good"], "warn": C["warn"], "bad": C["bad"]}.get(s, C["muted"])

# ---------- SVG charts ----------
def bar_chart(series, width=560, height=200, target=None, unit=""):
    """series: list of (label, value). Returns inline SVG bar chart."""
    if not series: return ""
    pad_l, pad_b, pad_t, pad_r = 38, 28, 16, 12
    plot_w, plot_h = width - pad_l - pad_r, height - pad_b - pad_t
    vmax = max([v for _, v in series] + ([target] if target else []) + [1])
    n = len(series); gap = 14
    bw = (plot_w - gap * (n - 1)) / n
    parts = [f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI,Arial,sans-serif">']
    # axis
    parts.append(f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{pad_t+plot_h}" stroke="{C["line"]}"/>')
    parts.append(f'<line x1="{pad_l}" y1="{pad_t+plot_h}" x2="{pad_l+plot_w}" y2="{pad_t+plot_h}" stroke="{C["line"]}"/>')
    if target:
        ty = pad_t + plot_h - (target / vmax) * plot_h
        parts.append(f'<line x1="{pad_l}" y1="{ty:.1f}" x2="{pad_l+plot_w}" y2="{ty:.1f}" stroke="{C["warn"]}" stroke-dasharray="4 3"/>')
        parts.append(f'<text x="{pad_l+plot_w}" y="{ty-3:.1f}" font-size="9" fill="{C["warn"]}" text-anchor="end">target {target}{unit}</text>')
    for i, (lab, v) in enumerate(series):
        x = pad_l + i * (bw + gap)
        bh = (v / vmax) * plot_h
        y = pad_t + plot_h - bh
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" fill="{C["band2"]}"/>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="{y-4:.1f}" font-size="10" fill="{C["ink"]}" text-anchor="middle">{v}</text>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="{pad_t+plot_h+16:.1f}" font-size="10" fill="{C["muted"]}" text-anchor="middle">{esc(lab)}</text>')
    parts.append("</svg>")
    return "".join(parts)

def stacked_seniority(bands, width=560, height=210):
    """bands: list of (sprint_label, {A1-A2:v, A3-A4:v, A5+:v})."""
    if not bands: return ""
    keys = ["A1-A2", "A3-A4", "A5+"]; colors = [C["band1"], C["band2"], C["band3"]]
    pad_l, pad_b, pad_t, pad_r = 38, 28, 30, 12
    plot_w, plot_h = width - pad_l - pad_r, height - pad_b - pad_t
    totals = [sum(d.get(k, 0) for k in keys) for _, d in bands]
    vmax = max(totals + [1]); n = len(bands); gap = 16
    bw = (plot_w - gap * (n - 1)) / n
    p = [f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI,Arial,sans-serif">']
    p.append(f'<line x1="{pad_l}" y1="{pad_t+plot_h}" x2="{pad_l+plot_w}" y2="{pad_t+plot_h}" stroke="{C["line"]}"/>')
    for i, (lab, d) in enumerate(bands):
        x = pad_l + i * (bw + gap); yb = pad_t + plot_h
        for k, col in zip(keys, colors):
            v = d.get(k, 0); seg = (v / vmax) * plot_h
            yb -= seg
            p.append(f'<rect x="{x:.1f}" y="{yb:.1f}" width="{bw:.1f}" height="{seg:.1f}" fill="{col}"/>')
        p.append(f'<text x="{x+bw/2:.1f}" y="{pad_t+plot_h+16:.1f}" font-size="10" fill="{C["muted"]}" text-anchor="middle">{esc(lab)}</text>')
    # legend
    lx = pad_l
    for k, col in zip(keys, colors):
        p.append(f'<rect x="{lx}" y="8" width="10" height="10" fill="{col}"/>')
        p.append(f'<text x="{lx+14}" y="17" font-size="10" fill="{C["ink"]}">{k}</text>'); lx += 70
    p.append("</svg>")
    return "".join(p)

def gauge(pct, label, width=180, height=120, good_below=15):
    pct = max(0, min(100, pct)); cx, cy, r = width/2, height-18, 64
    import math
    a = math.pi * (1 - pct/100)
    x2, y2 = cx + r*math.cos(a), cy - r*math.sin(a)
    col = C["good"] if pct <= good_below else (C["warn"] if pct <= good_below*2 else C["bad"])
    p = [f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI,Arial,sans-serif">']
    p.append(f'<path d="M {cx-r} {cy} A {r} {r} 0 0 1 {cx+r} {cy}" fill="none" stroke="{C["line"]}" stroke-width="12"/>')
    big = 1 if pct > 50 else 0
    p.append(f'<path d="M {cx-r} {cy} A {r} {r} 0 {big} 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{col}" stroke-width="12"/>')
    p.append(f'<text x="{cx}" y="{cy-6}" font-size="22" font-weight="700" fill="{C["ink"]}" text-anchor="middle">{pct:.0f}%</text>')
    p.append(f'<text x="{cx}" y="{cy+14}" font-size="10" fill="{C["muted"]}" text-anchor="middle">{esc(label)}</text>')
    p.append("</svg>")
    return "".join(p)

# ---------- Graphviz lineage diagram ----------
def lineage_svg():
    dot = f'''
digraph lineage {{
  rankdir=LR; bgcolor="transparent";
  node [shape=box style="rounded,filled" fontname="Segoe UI" fontsize=10
        color="{C['line']}" fillcolor="#eef2fb" fontcolor="{C['ink']}"];
  edge [color="{C['muted']}" arrowsize=0.6];
  sp [label="SP Delivered"]; vh [label="Velocity (hours)"];
  cap [label="Total Capacity (FTE)"]; dn [label="Defect time (non-prod)"];
  dp [label="Defect time (prod)"];
  hsp [label="Avg Hours / SP" fillcolor="#dde7ff"];
  capst [label="Capacity on Stories %" fillcolor="#dde7ff"];
  rew [label="Rework Effort %" fillcolor="#dde7ff"];
  leak [label="Defect Leakage %" fillcolor="#dde7ff"];
  fc [label="Forecast SP" fillcolor="#cfe0ff"];
  sp -> hsp; vh -> hsp; vh -> capst; cap -> capst;
  dn -> rew; vh -> rew; dp -> leak; dn -> leak;
  sp -> fc; capst -> fc;
}}'''
    out = subprocess.run(["dot", "-Tsvg"], input=dot.encode(), capture_output=True)
    svg = out.stdout.decode(errors="ignore")
    i = svg.find("<svg")
    return svg[i:] if i >= 0 else ""

# ---------- HTML assembly ----------
def metric_row(m):
    sc = status_color(m.get("status"))
    tgt = f'<span class="tgt">target {esc(m["target"])}</span>' if m.get("target") not in (None, "") else ""
    note = f'<div class="note">{esc(m["note"])}</div>' if m.get("note") else ""
    return f'''<tr>
      <td class="mname">{esc(m["name"])}{note}</td>
      <td class="mval"><span class="dot" style="background:{sc}"></span>{esc(m["value"])} {tgt}</td>
    </tr>'''

def build_html(data, period_label):
    meta = data.get("meta", {})
    title = meta.get("title", "SDLC Report")
    charts = data.get("charts", {})
    velocity = [(c["label"], c["value"]) for c in charts.get("velocity", [])]
    seniority = [(c["label"], c["bands"]) for c in charts.get("sp_by_seniority", [])]
    gauges = charts.get("gauges", [])
    groups = data.get("groups", [])
    gen = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    chart_blocks = ""
    if velocity:
        chart_blocks += f'<div class="card wide"><h3>Velocity (story points)</h3>{bar_chart(velocity, target=charts.get("velocity_target"))}</div>'
    if seniority:
        chart_blocks += f'<div class="card wide"><h3>SP delivered by seniority</h3>{stacked_seniority(seniority)}</div>'
    if gauges:
        gblocks = "".join(f'<span class="gw">{gauge(g["value"], g["label"], good_below=g.get("good_below", 15))}</span>' for g in gauges)
        chart_blocks += f'<div class="card wide"><h3>Ratios</h3><div class="gauges">{gblocks}</div></div>'

    group_blocks = ""
    for g in groups:
        rows = "".join(metric_row(m) for m in g.get("metrics", []))
        group_blocks += f'<div class="card"><h3>{esc(g["name"])}</h3><table>{rows}</table></div>'

    lineage = lineage_svg()
    lineage_block = f'<div class="card wide"><h3>Metric lineage</h3><div class="lineage">{lineage}</div></div>' if lineage else ""

    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
  @page {{ size: A4; margin: 16mm; }}
  body {{ font-family: "Segoe UI", Arial, sans-serif; color: {C['ink']}; margin: 0; }}
  .head {{ border-bottom: 2px solid {C['ink']}; padding-bottom: 10px; margin-bottom: 16px; }}
  .head h1 {{ font-size: 20px; margin: 0 0 4px; }}
  .head .sub {{ color: {C['muted']}; font-size: 12px; }}
  .grid {{ font-size: 0; }}
  .card {{ display: inline-block; width: 47%; vertical-align: top; margin: 0 1.5% 14px;
          box-sizing: border-box; border: 1px solid {C['line']}; border-radius: 8px;
          padding: 12px 14px; font-size: 12px; }}
  .card.wide {{ width: 97%; }}
  .card h3 {{ font-size: 12px; text-transform: uppercase; letter-spacing: .04em;
             color: {C['muted']}; margin: 0 0 10px; }}
  .card svg {{ width: 100%; height: auto; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 12px; }}
  td {{ padding: 5px 0; border-bottom: 1px solid {C['line']}; vertical-align: top; }}
  .mname {{ color: {C['ink']}; }}
  .mval {{ text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }}
  .tgt {{ color: {C['muted']}; font-size: 10px; margin-left: 6px; }}
  .note {{ color: {C['muted']}; font-size: 10px; margin-top: 2px; }}
  .dot {{ display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 6px; }}
  .gauges {{ font-size: 0; text-align: center; }}
  .gw {{ display: inline-block; width: 150px; vertical-align: top; }}
  .gw svg {{ width: 150px; }}
  .lineage svg {{ max-width: 100%; height: auto; }}
  .foot {{ margin-top: 18px; color: {C['muted']}; font-size: 10px; border-top: 1px solid {C['line']}; padding-top: 8px; }}
</style></head><body>
  <div class="head">
    <h1>{esc(title)}</h1>
    <div class="sub">Period: {esc(period_label)} &nbsp;·&nbsp; {esc(meta.get("team",""))} &nbsp;·&nbsp; Generated {gen}</div>
  </div>
  <div class="grid">
    {chart_blocks}
    {group_blocks}
    {lineage_block}
  </div>
  <div class="foot">Generated by agentic-sdlc-reports. Metrics defined in /metrics catalogs.
  Reconstructed formulas (⚠) require confirmation before operational use.</div>
</body></html>'''

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--period", default="14d")
    ap.add_argument("--out", default="reports/snapshots")
    ap.add_argument("--format", default="html,pdf")
    ap.add_argument("--name", default=None)
    a = ap.parse_args()

    with open(a.data) as f: data = json.load(f)
    os.makedirs(a.out, exist_ok=True)
    stamp = datetime.date.today().isoformat()
    base = a.name or f'{stamp}_{data.get("meta",{}).get("slug","report")}'
    html_doc = build_html(data, a.period)
    fmts = [x.strip() for x in a.format.split(",")]
    written = []

    html_path = os.path.join(a.out, base + ".html")
    with open(html_path, "w") as f: f.write(html_doc)
    written.append(html_path)

    if "pdf" in fmts:
        if shutil.which("wkhtmltopdf"):
            pdf_path = os.path.join(a.out, base + ".pdf")
            r = subprocess.run(["wkhtmltopdf", "--enable-local-file-access", "-q",
                                html_path, pdf_path], capture_output=True)
            if os.path.exists(pdf_path): written.append(pdf_path)
            else: print("PDF step failed:", r.stderr.decode()[:300], file=sys.stderr)
        else:
            print("wkhtmltopdf not found; skipped PDF", file=sys.stderr)

    if "html" not in fmts:
        os.remove(html_path); written = [w for w in written if w != html_path]

    for w in written: print("WROTE", w)

if __name__ == "__main__":
    main()
