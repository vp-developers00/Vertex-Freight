"""Inline SVG pieces: icons, hero truck, combination diagrams, Australia route map."""

_IC = {
    'truck': '<path d="M3 6h11v10H3z"/><path d="M14 9h4l3 3v4h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    'route': '<circle cx="6" cy="18" r="2.2"/><circle cx="18" cy="6" r="2.2"/><path d="M8.2 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.8"/>',
    'shield': '<path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'driver': '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    'box': '<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5l9 4.5 9-4.5M12 12v9"/>',
    'gear': '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    'bolt': '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    'mine': '<path d="M2 20l7-12 5 8 3-4 5 8z"/>',
    'tag': '<path d="M20.6 13.4l-7.2 7.2a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
    'chat': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
    'wrench': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
    'scale': '<path d="M12 3v18M7 21h10M5 7h14"/><path d="M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/>',
    'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    'hardhat': '<path d="M3 18h18M5 18v-3a7 7 0 0 1 14 0v3M10 8V5h4v3"/>',
    'moon': '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
    'gauge': '<path d="M12 14l4-4"/><path d="M3.3 17a9 9 0 1 1 17.4 0"/>',
    'ban': '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
    'card': '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="12" r="2.5"/><path d="M14 10h4M14 14h4"/>',
    'layers': '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'down': '<path d="M6 9l6 6 6-6"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7"/>',
    'handshake': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M21.5 20a6.5 6.5 0 0 0-4-6"/>',
    'calendar': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    'pump': '<path d="M4 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16"/><path d="M3 21h12M6 8h6"/><path d="M14 10h2a2 2 0 0 1 2 2v5a1.5 1.5 0 0 0 3 0V8l-3-3"/>',
    'plan': '<rect x="3" y="6" width="18" height="12" rx="1.5"/><path d="M8.5 6v12M14 6v12M3 12h11"/>',
    'pallet': '<rect x="4" y="4" width="16" height="11" rx="1"/><path d="M3 15h18M5 15v5M12 15v5M19 15v5M3 20h18"/>',
}


def icon(name, cls='ic'):
    return ('<svg class="%s" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>'
            % (cls, _IC[name]))


def chevrons_bg():
    """Large faint chevrons used behind heroes (logo motif)."""
    return ('<svg class="chev-bg" viewBox="0 0 1400 860" preserveAspectRatio="xMaxYMid slice" aria-hidden="true" focusable="false">'
            '<polygon points="0,0 531,430 0,860 213,430" fill="#ffffff" opacity=".035"/>'
            '<polygon points="414,0 945,430 414,860 627,430" fill="#6DA7EC" opacity=".07"/>'
            '<polygon points="829,0 1360,430 829,860 1042,430" fill="#6DA7EC" opacity=".12"/>'
            '</svg>')


def truck_svg():
    """Side profile of a conventional prime mover in Vertex livery, facing right."""
    return '''<svg class="truck" viewBox="0 0 660 300" role="img" aria-label="Vertex Freight prime mover">
<defs>
<linearGradient id="vfBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".7" stop-color="#e8eef5"/><stop offset="1" stop-color="#c9d5e3"/></linearGradient>
<linearGradient id="vfAlu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f7fa"/><stop offset=".45" stop-color="#b9c5d3"/><stop offset="1" stop-color="#8393a7"/></linearGradient>
<linearGradient id="vfGlass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b4566"/><stop offset="1" stop-color="#0e1a2b"/></linearGradient>
<radialGradient id="vfHub" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#eef2f6"/><stop offset="1" stop-color="#8a99ab"/></radialGradient>
<g id="vfWheel"><circle r="35" fill="#0b1422"/><circle r="27" fill="#16233a"/><circle r="19" fill="url(#vfHub)"/><circle r="7" fill="#5b6b80"/><circle r="31" fill="none" stroke="#24344d" stroke-width="2"/></g>
</defs>
<ellipse cx="330" cy="281" rx="300" ry="9" fill="#000" opacity=".35"/>
<rect x="36" y="212" width="568" height="16" rx="3" fill="#0e1826"/>
<rect x="66" y="198" width="128" height="14" rx="3" fill="#2a3a50"/>
<rect x="74" y="192" width="112" height="6" rx="2" fill="#3c4f68"/>
<rect x="64" y="204" width="186" height="8" rx="2" fill="#0e1826"/>
<rect x="40" y="218" width="7" height="50" rx="2" fill="#0e1826"/>
<path d="M238 214 V80 Q238 62 256 62 H356 V214 Z" fill="url(#vfBody)"/>
<path d="M238 80 Q238 62 256 62 H356 V67 H258 Q243 67 243 82 V214 H238 Z" fill="#ffffff"/>
<rect x="322" y="84" width="22" height="30" rx="4" fill="url(#vfGlass)"/>
<polygon points="256,118 284,148 256,178 266,148" fill="#415E80"/>
<polygon points="276,118 304,148 276,178 286,148" fill="#5882B6"/>
<polygon points="296,118 324,148 296,178 306,148" fill="#6DA7EC"/>
<rect x="345" y="14" width="10" height="80" rx="3" fill="url(#vfAlu)"/>
<rect x="343" y="40" width="14" height="30" rx="3" fill="#c3ceda"/>
<path d="M356 214 V70 H442 L466 140 V214 Z" fill="url(#vfBody)"/>
<path d="M356 70 H442 L444 76 H356 Z" fill="#ffffff"/>
<rect x="352" y="60" width="96" height="11" rx="4" fill="#1f3149"/>
<path d="M370 84 H432 L452 136 H370 Z" fill="url(#vfGlass)"/>
<path d="M378 88 L392 88 L380 132 L372 132 Z" fill="#ffffff" opacity=".12"/>
<path d="M364 80 H446 L470 146 V208 H364 Z" fill="none" stroke="#b7c4d4" stroke-width="2"/>
<rect x="378" y="150" width="20" height="5" rx="2" fill="#8d9bae"/>
<rect x="468" y="96" width="7" height="44" rx="3" fill="#1f3149"/>
<path d="M452 112 H468" stroke="#1f3149" stroke-width="3"/>
<path d="M466 214 V142 L474 134 L590 142 Q606 144 608 160 V214 Z" fill="url(#vfBody)"/>
<path d="M474 134 L590 142 Q606 144 608 160 L604 160 Q602 148 588 147 L474 139 Z" fill="#ffffff"/>
<rect x="472" y="146" width="22" height="58" rx="11" fill="url(#vfAlu)"/>
<rect x="600" y="152" width="12" height="58" rx="3" fill="#8d9bae"/>
<rect x="592" y="168" width="18" height="10" rx="3" fill="#fff4d6"/>
<path d="M474 214 A54 54 0 0 1 584 214" fill="none" stroke="#0e1826" stroke-width="10"/>
<rect x="290" y="194" width="160" height="34" rx="17" fill="url(#vfAlu)"/>
<rect x="296" y="198" width="148" height="5" rx="2.5" fill="#ffffff" opacity=".7"/>
<rect x="456" y="194" width="12" height="5" rx="2" fill="#8d9bae"/><rect x="456" y="208" width="12" height="5" rx="2" fill="#8d9bae"/>
<rect x="476" y="208" width="146" height="20" rx="5" fill="url(#vfAlu)"/>
<use href="#vfWheel" x="112" y="244"/>
<use href="#vfWheel" x="198" y="244"/>
<use href="#vfWheel" x="529" y="244"/>
</svg>'''


def _pm(x):
    """Small prime mover for combination diagrams; rear at x, faces right (length 92)."""
    return (f'<rect x="{x}" y="49" width="92" height="5" rx="1.5" fill="#1f3149"/>'
            f'<rect x="{x+4}" y="45" width="26" height="4" rx="1" fill="#415E80"/>'
            f'<rect x="{x+40}" y="14" width="22" height="36" rx="3" fill="#1f3149"/>'
            f'<path d="M{x+62} 50 V17 H{x+77} L{x+82} 32 V50 Z" fill="#1f3149"/>'
            f'<path d="M{x+65} 21 H{x+75} L{x+79} 31 H{x+65} Z" fill="#6DA7EC"/>'
            f'<path d="M{x+82} 50 V33 H{x+90} Q{x+93} 34 {x+93} 38 V50 Z" fill="#1f3149"/>'
            + ''.join(f'<circle cx="{cx}" cy="57" r="6.5" fill="#17243a"/><circle cx="{cx}" cy="57" r="2.4" fill="#c9d3df"/>'
                      for cx in (x+12, x+26, x+80)))


def _trailer(x0, x1, wheels):
    return (f'<rect x="{x0}" y="12" width="{x1-x0}" height="35" rx="2.5" fill="#5882B6"/>'
            f'<rect x="{x0}" y="12" width="{x1-x0}" height="4" rx="2" fill="#6DA7EC"/>'
            f'<rect x="{x0}" y="47" width="{x1-x0}" height="4" fill="#1f3149"/>'
            + ''.join(f'<circle cx="{cx}" cy="57" r="6.5" fill="#17243a"/><circle cx="{cx}" cy="57" r="2.4" fill="#c9d3df"/>'
                      for cx in wheels))


def _wheels(xs):
    return ''.join(f'<circle cx="{cx}" cy="57" r="6.5" fill="#17243a"/><circle cx="{cx}" cy="57" r="2.4" fill="#c9d3df"/>' for cx in xs)


def _rigid():
    """Heavy rigid tautliner with tailgate, about 12.5 m, faces right.
    Rear tandem axles sit under the back third of the body; the steer axle sits under the cab."""
    return ('<rect x="0" y="36" width="5" height="16" rx="1.2" fill="#415E80"/>'
            '<rect x="5" y="14" width="125" height="33" rx="2.5" fill="#5882B6"/>'
            '<rect x="5" y="14" width="125" height="4" rx="2" fill="#6DA7EC"/>'
            '<rect x="5" y="47" width="168" height="4" fill="#1f3149"/>'
            '<rect x="30" y="44" width="34" height="4" rx="1" fill="#1f3149"/>'
            '<rect x="96" y="50" width="22" height="6" rx="3" fill="#8393a7"/>'
            '<path d="M133 51 V17 H166 Q171 17 172 22 L176 38 V51 Z" fill="#1f3149"/>'
            '<path d="M150 21 H165 L168 33 H150 Z" fill="#6DA7EC"/>'
            '<rect x="137" y="22" width="9" height="11" rx="1" fill="#6DA7EC" opacity=".55"/>'
            '<rect x="171" y="40" width="5" height="4" rx="1" fill="#fff4d6"/>'
            '<rect x="168" y="49" width="10" height="4" rx="1.5" fill="#415E80"/>'
            + _wheels((40, 54, 157)))


def combo_svg(kind, full=False):
    """Vehicle side profiles drawn to a shared scale (about 14 px per metre)."""
    if kind == 'rigid':
        w, body = 178, _rigid()
        label = 'Heavy rigid tautliner truck with tailgate, 10 to 14 pallets'
    elif kind == 'semi':
        w, body = 266, _trailer(4, 208, (22, 36, 50)) + _pm(170)
        label = 'Single semi-trailer combination, up to 19 metres'
    else:
        # Lead (A) trailer is shorter than the rear (B) trailer. The A trailer's chassis runs back
        # under the front of the B trailer, so its tri-axle group sits beneath the B trailer's nose,
        # where the B trailer couples onto the A trailer's rear fifth wheel. The B trailer's
        # tri-axle group is at its rear. The prime mover's tandem drive sits under the A trailer.
        w = 364
        body = (_trailer(4, 189, (21, 35, 49))
                + '<rect x="150" y="47" width="156" height="4" fill="#1f3149"/>'
                + '<rect x="195" y="12" width="111" height="35" rx="2.5" fill="#5882B6"/>'
                + '<rect x="195" y="12" width="111" height="4" rx="2" fill="#6DA7EC"/>'
                + _wheels((157, 171, 185))
                + _pm(268))
        label = 'B-double combination, up to 26 metres: prime mover, shorter lead trailer and longer rear trailer'
    pct = 100 if full else round(w / 364 * 100, 1)
    return (f'<svg class="combo" viewBox="0 0 {w} 66" style="width:{pct}%" role="img" aria-label="{label}">'
            f'<rect x="0" y="63.5" width="{w}" height="1.5" fill="#c5d0dd"/>{body}</svg>')


# --- Australia route map -------------------------------------------------
_COAST = [(142.5,-10.7),(143.5,-12.5),(143.8,-14.4),(145.2,-15.5),(145.8,-16.9),(146.3,-18.5),(146.8,-19.3),(148.4,-20.2),(149.2,-21.1),
          (150.2,-22.4),(150.8,-23.5),(152.4,-24.9),(153.2,-25.5),(153.1,-26.6),(153.4,-27.5),(153.6,-28.6),(153.2,-30.0),(152.9,-31.4),
          (152.4,-32.4),(151.8,-32.9),(151.3,-33.9),(150.9,-34.4),(150.7,-35.1),(150.1,-36.3),(149.9,-37.1),(149.98,-37.5),(148.3,-37.8),
          (147.3,-38.3),(146.4,-39.1),(145.4,-38.4),(144.9,-38.1),(144.4,-38.3),(143.5,-38.8),(142.5,-38.4),(141.6,-38.4),(140.5,-38.0),
          (139.8,-37.2),(139.3,-35.9),(138.5,-35.6),(138.5,-34.9),(138.1,-34.2),(137.6,-35.1),(137.0,-35.2),(137.5,-34.0),(137.8,-32.6),
          (137.2,-33.6),(135.9,-34.7),(135.2,-33.8),(134.2,-32.8),(133.7,-32.1),(132.2,-32.0),(131.0,-31.5),(128.9,-31.7),(126.0,-32.3),
          (124.0,-33.0),(121.9,-33.9),(119.8,-34.0),(117.9,-35.0),(116.0,-34.8),(115.1,-34.4),(115.6,-33.3),(115.7,-32.0),(115.0,-30.0),
          (114.6,-28.8),(113.5,-26.0),(113.6,-24.9),(113.6,-23.0),(114.1,-21.8),(115.1,-21.6),(116.8,-20.7),(118.6,-20.3),(120.5,-19.6),
          (122.2,-18.0),(123.6,-17.3),(124.2,-16.0),(125.5,-14.5),(126.9,-13.8),(128.1,-15.5),(129.5,-14.9),(130.2,-13.2),(130.8,-12.4),
          (132.2,-11.4),(133.5,-11.8),(135.0,-12.0),(136.8,-12.2),(136.5,-13.3),(135.9,-15.0),(137.5,-16.2),(139.3,-17.4),(140.8,-17.5),
          (141.5,-15.5),(141.6,-13.5),(141.9,-12.6),(142.3,-11.0)]
_TAS = [(144.7,-40.7),(146.5,-41.1),(148.3,-40.9),(148.3,-42.2),(147.9,-43.2),(146.8,-43.6),(145.9,-43.4),(145.2,-42.2),(144.7,-41.2)]


def _xy(lon, lat):
    return round((lon - 112) * 20, 1), round((-lat - 9) * 22, 1)


def map_svg():
    def path(pts):
        p = [_xy(*q) for q in pts]
        return 'M' + ' L'.join(f'{x} {y}' for x, y in p) + ' Z'
    nx, ny = _xy(151.78, -32.93)
    cities = [  # name, lon, lat, label x offset, y offset, anchor
        ('Brisbane', 153.03, -27.47, 16, 8, 'start'),
        ('Sydney', 151.21, -33.87, 18, 30, 'start'),
        ('Melbourne', 144.96, -37.81, 0, 36, 'middle'),
        ('Adelaide', 138.60, -34.93, -14, 8, 'end'),
        ('Perth', 115.86, -31.95, 14, -10, 'start'),
        ('Darwin', 130.84, -12.46, 14, 8, 'start'),
        ('Bowen Basin', 148.05, -22.0, -14, 8, 'end'),
        ('Coffs Harbour', 153.11, -30.30, 16, 8, 'start'),
        ('Dubbo', 148.60, -32.25, -14, 8, 'end'),
    ]
    routes, dots, labels = [], [], []
    for name, lon, lat, dx, dy, anc in cities:
        x, y = _xy(lon, lat)
        mx, my = (nx + x) / 2, (ny + y) / 2
        # bow each route away from the coast a little
        cx, cy = mx - (y - ny) * 0.12, my + (x - nx) * 0.12
        if name == 'Sydney':
            cx, cy = mx + 14, my
        routes.append(f'<path d="M{nx} {ny} Q{round(cx,1)} {round(cy,1)} {x} {y}"/>')
        dots.append(f'<circle cx="{x}" cy="{y}" r="7"/>')
        labels.append(f'<text x="{x+dx}" y="{y+dy}" text-anchor="{anc}">{name}</text>')
    return (f'<svg class="ausmap" viewBox="0 0 1010 790" role="img" aria-label="Map of Australia showing Vertex Freight routes from Newcastle to Brisbane, Sydney, Melbourne, Adelaide, Perth, Darwin, the Bowen Basin, Coffs Harbour and Dubbo">'
            f'<path class="land" d="{path(_COAST)} {path(_TAS)}"/>'
            f'<g class="routes">{"".join(routes)}</g>'
            f'<g class="dots">{"".join(dots)}</g>'
            f'<g class="labels">{"".join(labels)}</g>'
            f'<circle class="home-ring" cx="{nx}" cy="{ny}" r="22"/><circle class="home" cx="{nx}" cy="{ny}" r="11"/>'
            f'<text class="home-label" x="{nx+30}" y="{ny+6}" text-anchor="start">Newcastle</text>'
            '</svg>')


# --- NSW map: truck base, trip start points and regional runs ---------------
_NSW_COAST = [(153.57, -28.6), (153.64, -28.64), (153.59, -28.87), (153.40, -29.43), (153.27, -29.93), (153.14, -30.30),
              (153.02, -30.65), (153.06, -30.88), (152.92, -31.43), (152.76, -31.84), (152.53, -32.18), (152.52, -32.44),
              (152.18, -32.72), (151.98, -32.80), (151.78, -32.93), (151.66, -33.09), (151.56, -33.29), (151.44, -33.45),
              (151.33, -33.58), (151.29, -33.83), (151.23, -34.00), (151.15, -34.10), (150.92, -34.40), (150.86, -34.67),
              (150.75, -35.05), (150.60, -35.40)]


def _nxy(lon, lat):
    return round((lon - 147.4) * 78, 1), round((-lat - 28.6) * 92, 1)


def nsw_map_svg():
    W, H = 546, 626
    land = [(147.2, -28.4), (153.6, -28.4)] + _NSW_COAST + [(150.5, -35.6), (147.2, -35.6)]
    pts = ' L'.join('%s %s' % _nxy(*q) for q in land)
    hx, hy = _nxy(151.78, -32.93)
    starts = [('Singleton', 151.17, -32.57, -16, -2, 'end'), ('Central Coast', 151.34, -33.43, -16, 6, 'end'), ('Sydney', 151.21, -33.87, -16, 10, 'end')]
    dests = [('Dubbo', 148.60, -32.25, 0, 30, 'middle'), ('Coffs Harbour', 153.11, -30.30, -16, 6, 'end')]
    routes, marks, labels = [], [], []
    for name, lon, lat, dx, dy, anc in dests + starts:
        x, y = _nxy(lon, lat)
        if (name, lon, lat, dx, dy, anc) in dests:
            mx, my = (hx + x) / 2, (hy + y) / 2
            cx, cy = mx - (y - hy) * 0.18, my + (x - hx) * 0.18
            routes.append(f'<path d="M{hx} {hy} Q{round(cx, 1)} {round(cy, 1)} {x} {y}"/>')
        labels.append(f'<text x="{round(x + dx, 1)}" y="{round(y + dy, 1)}" text-anchor="{anc}">{name}</text>')
    for name, lon, lat, *_ in dests:
        x, y = _nxy(lon, lat)
        marks.append(f'<circle class="dest" cx="{x}" cy="{y}" r="7"/>')
    for name, lon, lat, *_ in starts:
        x, y = _nxy(lon, lat)
        marks.append(f'<circle class="start" cx="{x}" cy="{y}" r="8.5"/>')
    lx, ly = 24, H - 92
    legend = (f'<g class="legend"><rect x="{lx - 10}" y="{ly - 24}" width="232" height="104" rx="8"/>'
              f'<circle class="home" cx="{lx + 6}" cy="{ly}" r="7"/><text x="{lx + 24}" y="{ly + 5}">Truck base</text>'
              f'<circle class="start" cx="{lx + 6}" cy="{ly + 28}" r="7"/><text x="{lx + 24}" y="{ly + 33}">Trips can also start here</text>'
              f'<circle class="dest" cx="{lx + 6}" cy="{ly + 56}" r="6"/><text x="{lx + 24}" y="{ly + 61}">Regional deliveries</text></g>')
    ox, oy = _nxy(153.0, -34.6)
    rx, ry = _nxy(147.75, -31.0)
    return (f'<svg class="nswmap" viewBox="0 0 {W} {H}" role="img" aria-label="Map of New South Wales. Vertex Freight trucks are based in Newcastle. '
            f'Trips can also start from the Central Coast, Singleton or Sydney. Regional deliveries include Dubbo and Coffs Harbour.">'
            f'<defs><clipPath id="nsw-clip"><rect x="0" y="0" width="{W}" height="{H}" rx="14"/></clipPath></defs>'
            f'<g clip-path="url(#nsw-clip)"><rect class="sea" x="0" y="0" width="{W}" height="{H}"/>'
            f'<path class="land" d="M{pts} Z"/></g>'
            f'<text class="region" x="{rx}" y="{ry}">NEW SOUTH WALES</text>'
            f'<text class="ocean" x="{ox}" y="{oy}" text-anchor="middle">Tasman Sea</text>'
            f'<g class="routes">{"".join(routes)}</g>'
            f'<g class="marks">{"".join(marks)}</g>'
            f'<circle class="home-ring" cx="{hx}" cy="{hy}" r="19"/><circle class="home" cx="{hx}" cy="{hy}" r="10"/>'
            f'<g class="labels">{"".join(labels)}</g>'
            f'<text class="home-label" x="{hx + 24}" y="{hy + 8}">Newcastle</text>'
            f'{legend}</svg>')
