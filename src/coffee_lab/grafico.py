"""Deterministic SVG bar chart from the demo result rows."""
from .core import chart_rows


def grafico_svg(res):
    rows = chart_rows(res)
    maxv = max([r["value"] for r in rows] + [1])
    h = 90 + len(rows) * 54
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 %d" font-family="sans-serif">' % h,
           '<rect width="760" height="%d" fill="#0b1220"/>' % h,
           '<text x="32" y="44" fill="#eef4fb" font-size="24" font-weight="bold">ARA 1922 · pour schedule (ml per pour)</text>']
    for i, r in enumerate(rows):
        y = 72 + i * 54
        wdt = r["value"] / maxv * 360
        out.append('<text x="32" y="%d" fill="#c8d6e4" font-size="16">%s</text>' % (y + 20, r["label"]))
        out.append('<rect x="300" y="%d" width="%.1f" height="26" rx="13" fill="%s"/>' % (y, wdt, r["color"]))
        out.append('<text x="%.1f" y="%d" fill="#eef4fb" font-size="16" font-weight="bold">%s</text>' % (312 + wdt, y + 20, r["text"]))
    out.append("</svg>")
    return "\n".join(out) + "\n"
