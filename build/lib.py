# Helpers for building the bilingual Unit 5 review HTML.
N, G, R, P, GR = "#12355b", "#2c7a4b", "#c0392b", "#8e44ad", "#888"
_mid = [0]


def B(en, cn):
    """Bilingual paragraph."""
    return f'<div class="bi"><p class="en">{en}</p><p class="cn">{cn}</p></div>'


def BL(items, ordered=False):
    tag = "ol" if ordered else "ul"
    lis = "".join(f'<li><span class="en">{e}</span><br><span class="cn">{c}</span></li>' for e, c in items)
    return f"<{tag} class='bil'>{lis}</{tag}>"


def H2(en, cn, num=""):
    return f'<h2>{num} {en} <span class="h-cn">{cn}</span></h2>'


def H3(en, cn):
    return f'<h3>{en} <span class="h-cn">{cn}</span></h3>'


def BOX(inner, kind=""):
    return f'<div class="box {kind}">{inner}</div>'


def CH(en, cn=""):
    s = f'<div class="chain"><div>{en}</div>'
    if cn:
        s += f'<div class="cn">{cn}</div>'
    return s + "</div>"


def TABLE(head, rows, cls=""):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><tr>{h}</tr>{b}</table>'


def svg(elems, xl, yl, w=300, h=215):
    _mid[0] += 1
    m = f"m{_mid[0]}"
    out = [f'<svg viewBox="0 0 {w} {h}"><defs><marker id="{m}" viewBox="0 0 10 10" refX="8" refY="5" '
           f'markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{R}"/></marker></defs>',
           f'<line x1="40" y1="15" x2="40" y2="190" stroke="#000" stroke-width="1.5"/>',
           f'<line x1="40" y1="190" x2="{w-10}" y2="190" stroke="#000" stroke-width="1.5"/>',
           f'<text x="3" y="11" font-size="9.5">{yl}</text>',
           f'<text x="{w-10}" y="206" font-size="9.5" text-anchor="end">{xl}</text>']
    for e in elems:
        k = e[0]
        if k == "line":
            _, x1, y1, x2, y2, c, lab, lx, ly = e
            out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2"/>')
            if lab:
                out.append(f'<text x="{lx}" y="{ly}" font-size="9.5" fill="{c}">{lab}</text>')
        elif k == "path":
            _, d, c, lab, lx, ly = e[:6]
            tr = f' transform="{e[6]}"' if len(e) > 6 else ""
            out.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2"{tr}/>')
            if lab:
                out.append(f'<text x="{lx}" y="{ly}" font-size="9.5" fill="{c}">{lab}</text>')
        elif k == "dash":
            _, x1, y1, x2, y2, c, lab, lx, ly = e
            out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-dasharray="3,3"/>')
            if lab:
                out.append(f'<text x="{lx}" y="{ly}" font-size="8.5" fill="{c}">{lab}</text>')
        elif k == "pt":
            _, x, y, c, lab, lx, ly = e
            out.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{c}"/>')
            if lab:
                out.append(f'<text x="{lx}" y="{ly}" font-size="9" fill="{c}">{lab}</text>')
        elif k == "arrow":
            _, x1, y1, x2, y2 = e
            out.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{R}" stroke-width="1.4" marker-end="url(#{m})"/>')
        elif k == "text":
            _, x, y, t, c, s = e
            out.append(f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}">{t}</text>')
    out.append("</svg>")
    return "".join(out)


def FIG(svgs_caps):
    """List of (svg, caption_en, caption_cn) displayed side by side."""
    cells = "".join(f'<div class="fig">{s}<div class="cap">{ce}<br><span class="cn">{cc}</span></div></div>'
                    for s, ce, cc in svgs_caps)
    return f'<div class="figrow">{cells}</div>'


# ---------- reusable curves ----------
LRAS = ("line", 155, 20, 155, 190, N, "LRAS", 159, 28)
AD1 = ("line", 50, 50, 250, 180, G, "AD1", 236, 168)
SRAS1 = ("line", 60, 180, 260, 50, G, "SRAS1", 252, 46)
AD_L = ("line", 40, 69.5, 210, 180, R, "AD2", 196, 172)
AD_R = ("line", 90, 50, 290, 180, R, "AD2", 270, 162)
YF = ("text", 150, 201, "YF", "#000", 8.5)


def g_lr_eq():
    return svg([LRAS, AD1, SRAS1, ("pt", 155, 118, "#000", "E", 160, 114),
                ("dash", 40, 118, 155, 118, GR, "PLe", 14, 121), YF], "Real GDP", "Price Level")


def g_recession():
    return svg([LRAS, ("line", 40, 69.5, 210, 180, G, "AD", 196, 172), SRAS1,
                ("pt", 135, 131, R, "E1", 112, 128), ("dash", 40, 131, 135, 131, GR, "PL1", 14, 134),
                ("dash", 135, 131, 135, 190, GR, "Y1", 128, 201), YF,
                ("text", 60, 40, "Y1 &lt; YF: recessionary gap", R, 9)], "Real GDP", "Price Level")


def g_inflation():
    return svg([LRAS, ("line", 90, 50, 290, 180, G, "AD", 270, 162), SRAS1,
                ("pt", 175, 105, R, "E1", 181, 102), ("dash", 40, 105, 175, 105, GR, "PL1", 14, 108),
                ("dash", 175, 105, 175, 190, GR, "Y1", 172, 201), YF,
                ("text", 55, 40, "Y1 &gt; YF: inflationary gap", R, 9)], "Real GDP", "Price Level")


def g_ad_shift_right():
    return svg([LRAS, AD1, AD_R, SRAS1, ("pt", 155, 118, "#000", "E1", 128, 122),
                ("pt", 175, 105, R, "E2", 181, 102), ("arrow", 200, 140, 228, 140), YF],
               "Real GDP", "Price Level")


def g_supply_shock():
    return svg([LRAS, AD1, SRAS1, ("line", 40, 167, 220, 50, R, "SRAS2", 196, 44),
                ("pt", 155, 118, "#000", "E1", 160, 126), ("pt", 135, 103, R, "E2", 112, 100),
                ("arrow", 232, 70, 208, 70), YF], "Real GDP", "Price Level")


def g_selfadj_rec():
    return svg([LRAS, ("line", 40, 69.5, 210, 180, G, "AD", 196, 172), SRAS1,
                ("line", 85, 190, 280, 63, P, "SRAS2", 262, 60),
                ("pt", 135, 131, R, "E1", 110, 128), ("pt", 155, 144, P, "E2", 160, 152),
                ("arrow", 196, 92, 213, 106), YF], "Real GDP", "Price Level")


def g_selfadj_inf():
    return svg([LRAS, AD_R, SRAS1, ("line", 60, 154, 240, 37, P, "SRAS2", 222, 33),
                ("pt", 175, 105, R, "E1", 181, 108), ("pt", 155, 92, P, "E2", 118, 90),
                ("arrow", 238, 64, 212, 64), YF], "Real GDP", "Price Level")


def g_expansion_fix():
    return svg([LRAS, ("line", 40, 69.5, 210, 180, G, "AD1", 186, 186), AD1, SRAS1,
                ("pt", 135, 131, "#000", "E1", 110, 128), ("pt", 155, 118, R, "E2", 160, 114),
                ("arrow", 170, 160, 196, 160), YF], "Real GDP", "Price Level")


def g_lras_shift():
    return svg([LRAS, ("line", 200, 20, 200, 190, R, "LRAS2", 204, 28), ("arrow", 160, 60, 194, 60),
                ("text", 148, 201, "YF1", "#000", 8.5), ("text", 194, 201, "YF2", R, 8.5)], "Real GDP", "Price Level")


def g_money_limited():
    return svg([("line", 140, 20, 140, 190, G, "MS1", 120, 28), ("line", 180, 20, 180, 190, R, "MS2", 184, 28),
                ("line", 50, 40, 230, 180, N, "MD", 234, 180), ("dash", 40, 110, 140, 110, GR, "i1", 28, 113),
                ("dash", 40, 141, 180, 141, R, "i2", 28, 144), ("arrow", 145, 60, 174, 60)],
               "Quantity of Money", "Nominal i")


def g_money_md():
    return svg([("line", 140, 20, 140, 190, G, "MS", 144, 28), ("line", 50, 40, 230, 180, N, "MD1", 232, 180),
                ("line", 90, 40, 270, 180, R, "MD2", 262, 166), ("dash", 40, 110, 140, 110, GR, "i1", 28, 113),
                ("dash", 40, 79, 140, 79, R, "i2", 28, 82), ("arrow", 190, 140, 215, 140)],
               "Quantity of Money", "Nominal i")


def g_ample():
    return svg([("path", "M50,30 Q105,150 285,150", N, "Demand for reserves", 150, 140),
                ("path", "M50,30 Q105,150 285,150", R, "", 0, 0, "translate(0,25)"),
                ("line", 245, 20, 245, 190, G, "Supply (ample)", 200, 28),
                ("dash", 40, 150, 245, 150, GR, "IORB1", 4, 153), ("dash", 40, 175, 245, 175, R, "IORB2", 4, 178),
                ("arrow", 265, 152, 265, 172)], "Quantity of Reserves", "Policy rate")


def g_loanable():
    return svg([("line", 50, 180, 230, 40, G, "S (saving)", 222, 36), ("line", 50, 40, 230, 180, N, "D1", 232, 180),
                ("line", 90, 40, 270, 180, R, "D2", 262, 166), ("dash", 40, 110, 140, 110, GR, "r1", 28, 113),
                ("dash", 40, 94.5, 160, 94.5, R, "r2", 28, 97), ("arrow", 190, 140, 215, 140)],
               "Q of Loanable Funds", "Real interest rate")


SRPC_D = "M60,40 Q110,165 270,175"


def g_pc_basic():
    return svg([("line", 160, 20, 160, 190, N, "LRPC", 164, 28), ("path", SRPC_D, G, "SRPC", 245, 168),
                ("pt", 160, 149, "#000", "A", 165, 145), ("pt", 108, 113, R, "B", 92, 110),
                ("pt", 210, 166, R, "C", 207, 158), ("arrow", 154, 144, 116, 118),
                ("text", 150, 201, "NRU", "#000", 8.5)], "Unemployment rate", "Inflation rate")


def g_pc_shift():
    return svg([("line", 160, 20, 160, 190, N, "LRPC", 164, 28), ("path", SRPC_D, G, "SRPC1", 232, 186),
                ("path", SRPC_D, R, "SRPC2", 258, 128, "translate(30,-40)"), ("arrow", 120, 128, 145, 108),
                ("text", 150, 201, "NRU", "#000", 8.5)], "Unemployment rate", "Inflation rate")


def g_lrpc_shift():
    return svg([("line", 140, 20, 140, 190, N, "LRPC1", 108, 28), ("line", 190, 20, 190, 190, R, "LRPC2", 194, 28),
                ("arrow", 145, 70, 184, 70), ("text", 130, 201, "NRU1", "#000", 8.5),
                ("text", 180, 201, "NRU2", R, 8.5)], "Unemployment rate", "Inflation rate")


def g_pc_point_z():
    return svg([("line", 160, 20, 160, 190, N, "LRPC", 164, 28), ("path", SRPC_D, G, "SRPC", 245, 168),
                ("pt", 108, 113, R, "Z", 94, 110), ("dash", 108, 113, 108, 190, GR, "", 0, 0),
                ("text", 150, 201, "NRU", "#000", 8.5)], "Unemployment rate", "Inflation rate")


def g_fx(cur_y, cur_x, shift, label_d, label_s, who_shifts, lab2):
    """shift: 'S+' supply right, 'D+' demand right, 'D-' demand left"""
    el = [("line", 50, 40, 230, 180, N, label_d, 232, 180), ("line", 50, 180, 230, 40, G, label_s, 232, 40),
          ("dash", 40, 110, 140, 110, GR, "e1", 26, 113)]
    if shift == "S+":
        el += [("line", 90, 180, 270, 40, R, lab2, 262, 58), ("dash", 40, 125, 160, 125, R, "e2", 26, 128),
               ("arrow", 150, 72, 176, 72)]
    elif shift == "D+":
        el += [("line", 90, 40, 270, 180, R, lab2, 262, 168), ("dash", 40, 94.5, 160, 94.5, R, "e2", 26, 97),
               ("arrow", 196, 140, 222, 140)]
    elif shift == "D-":
        el += [("line", 40, 63.3, 190, 180, R, lab2, 160, 186), ("dash", 40, 125.5, 120, 125.5, R, "e2", 26, 128),
               ("arrow", 150, 120, 126, 120)]
    return svg(el, cur_x, cur_y)


def g_mn():
    return svg([LRAS, AD1, AD_R, SRAS1, ("line", 60, 154, 240, 37, P, "SRAS2", 222, 33),
                ("pt", 155, 118, "#000", "E1", 128, 126), ("pt", 175, 105, R, "E2", 181, 110),
                ("pt", 155, 92, P, "E3", 120, 90), YF], "Real GDP", "Price Level")
