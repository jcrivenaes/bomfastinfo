"""Hovedfigur for innsiktsartikkelen om D&V på Hordfast. Skriver SVG; PNG lages med Inkscape.

Tallene er fra oppsummeringstabellen i index.md (k-faktor × 44 mrd.). Kjøres fra artikkelmappen:

    python3 hovedfigur.py /tmp/hovedfigur.svg
    inkscape /tmp/hovedfigur.svg --export-type=png --export-filename=hovedfigur.png --export-dpi=192
"""
import sys

out = sys.argv[1]

# (etikett, lav, høy, gruppe). lav == høy betyr ett tall.
GROUPS = [
    ("Vegvesenets anslag for Hordfast", "vv", [
        ("Reguleringsplan 2024", 170, 210),
        ("Konsekvensutredning 2016", 250, 250),
    ]),
    ("Andre anlegg, overført til Hordfast", "cmp", [
        ("Storebælt, faktisk", 250, 405),
        ("Rogfast, Vegvesenet", 315, 405),
        ("Kattegat, forundersøkelsen 2022", 455, 455),
        ("Storebælt, mot opprinnelig budsjett", 385, 630),
        ("Kattegat, 2018 (40 år)", 635, 635),
        ("Sotrasambandet, kontraktspris", 685, 685),
        ("Kattegat, hele levetiden", 535, 690),
        ("Broer, behov ifølge COST 345", 705, 750),
        ("Ryfast og Eiganes, Menon", 685, 835),
    ]),
    ("Vårt overslag nedenfra", "own", [
        ("Lavt", 215, 215),
        ("Middels", 380, 380),
        ("Høyt", 555, 555),
        ("Høyt med tillegg", 745, 745),
    ]),
]
COL = {"vv": ("#f47230", "#f9b08b"), "cmp": ("#257de0", "#92bef0"), "own": ("#00b894", "#80dcc9")}

W = 1000
LEFT = 300          # plass til etiketter
RIGHT = 70
PLOT_W = W - LEFT - RIGHT
XMAX = 900
ROW = 30
GHEAD = 34
TOP = 118
TXT, TXT2, GRID, SURF = "#191919", "#666666", "#e4e4e4", "#ffffff"
FONT = "font-family='Helvetica, Arial, sans-serif'"


def x(v):
    return LEFT + v / XMAX * PLOT_W


n_rows = sum(len(r) for _, _, r in GROUPS)
H = TOP + len(GROUPS) * GHEAD + n_rows * ROW + 84
s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
     f"<rect width='{W}' height='{H}' fill='{SURF}'/>"]

s.append(f"<text x='24' y='38' {FONT} font-size='22' font-weight='bold' fill='{TXT}'>"
         "Ulike anslag for årlig drift og vedlikehold av Hordfast</text>")
s.append(f"<text x='24' y='64' {FONT} font-size='15' fill='{TXT2}'>"
         "Millioner 2023-kroner per år, uten mva. Andre anlegg er regnet som k-faktor × 44 milliarder.</text>")

plot_top = TOP - 8
plot_bot = H - 72

# Bånd for vårt spenn
s.append(f"<rect x='{x(380):.1f}' y='{plot_top}' width='{x(745)-x(380):.1f}' height='{plot_bot-plot_top}' fill='#00b894' fill-opacity='0.09'/>")
s.append(f"<text x='{(x(380)+x(745))/2:.1f}' y='{plot_top-8}' {FONT} font-size='13' font-weight='bold' fill='{TXT}' text-anchor='middle'>"
         "Vårt spenn: 380–745</text>")
# Bånd for Vegvesenet
s.append(f"<rect x='{x(170):.1f}' y='{plot_top}' width='{x(210)-x(170):.1f}' height='{plot_bot-plot_top}' fill='#f47230' fill-opacity='0.12'/>")
s.append(f"<text x='{(x(170)+x(210))/2:.1f}' y='{plot_top-8}' {FONT} font-size='13' font-weight='bold' fill='{TXT}' text-anchor='middle'>"
         "Vegvesenet: 170–210</text>")

# Rutenett og akse
for v in range(0, XMAX + 1, 100):
    s.append(f"<line x1='{x(v):.1f}' x2='{x(v):.1f}' y1='{plot_top}' y2='{plot_bot}' stroke='{GRID}' stroke-width='1'/>")
    s.append(f"<text x='{x(v):.1f}' y='{plot_bot+18}' {FONT} font-size='12' fill='{TXT2}' text-anchor='middle'>{v}</text>")
s.append(f"<line x1='{x(0):.1f}' x2='{x(0):.1f}' y1='{plot_top}' y2='{plot_bot}' stroke='#999' stroke-width='1'/>")

y = TOP
BAR = 18
for title, key, rows in GROUPS:
    y += GHEAD
    s.append(f"<text x='24' y='{y-10}' {FONT} font-size='14' font-weight='bold' fill='{TXT}'>{title}</text>")
    dark, light = COL[key]
    for label, lo, hi in rows:
        cy = y + ROW / 2
        by = cy - BAR / 2
        s.append(f"<text x='{LEFT-10}' y='{cy+5}' {FONT} font-size='14' fill='{TXT}' text-anchor='end'>{label}</text>")
        # Heltrukket del til lav verdi, rett venstre kant, avrundet ende
        r = 4
        w = x(lo) - x(0)
        if hi > lo:
            s.append(f"<rect x='{x(0):.1f}' y='{by}' width='{w:.1f}' height='{BAR}' fill='{dark}'/>")
            # lysere del for spennet, 2px luke
            ex0 = x(lo) + 2
            ew = x(hi) - ex0
            s.append(f"<path d='M{ex0:.1f},{by} h{ew-r:.1f} a{r},{r} 0 0 1 {r},{r} v{BAR-2*r} a{r},{r} 0 0 1 -{r},{r} h-{ew-r:.1f} z' fill='{light}'/>")
            lab = f"{lo}–{hi}"
        else:
            s.append(f"<path d='M{x(0):.1f},{by} h{w-r:.1f} a{r},{r} 0 0 1 {r},{r} v{BAR-2*r} a{r},{r} 0 0 1 -{r},{r} h-{w-r:.1f} z' fill='{dark}'/>")
            lab = f"{lo}"
        s.append(f"<text x='{x(hi)+6:.1f}' y='{cy+5}' {FONT} font-size='13' fill='{TXT}'>{lab}</text>")
        y += ROW

s.append(f"<text x='{x(XMAX/2):.1f}' y='{plot_bot+38}' {FONT} font-size='12' fill='{TXT2}' text-anchor='middle'>"
         "Millioner kroner per år</text>")
s.append(f"<text x='24' y='{H-12}' {FONT} font-size='12' fill='{TXT2}'>"
         "Lys del av søylen viser spennet i anslaget. Kilder og forbehold i artikkelen. bomfast.info</text>")
s.append("</svg>")
open(out, "w").write("\n".join(s))
