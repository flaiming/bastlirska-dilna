# Schematické nákresy ke krokům návodů. V Markdownu se vkládají řádkem {{nakres jmeno}}.
import math

KAR = 'fill="#DDBB86" stroke="#9C7442" stroke-width="1.5"'
SPEJLE = '#C49A5E'
def dim_h(x1, x2, y, label):
    return (f'<g class="dim"><line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}"/>'
            f'<line x1="{x1}" y1="{y-5}" x2="{x1}" y2="{y+5}"/><line x1="{x2}" y1="{y-5}" x2="{x2}" y2="{y+5}"/></g>'
            f'<text class="lbl" x="{(x1+x2)/2}" y="{y-6}" text-anchor="middle">{label}</text>')
def dim_v(x, y1, y2, label):
    return (f'<g class="dim"><line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}"/>'
            f'<line x1="{x-5}" y1="{y1}" x2="{x+5}" y2="{y1}"/><line x1="{x-5}" y1="{y2}" x2="{x+5}" y2="{y2}"/></g>'
            f'<text class="lbl" x="{x-8}" y="{(y1+y2)/2+4}" text-anchor="end">{label}</text>')
MEZERA = 2  # mezera mezi hrotem šipky popisku a místem, aby ho šipka nepřekryla
def note(x1, y1, x2, y2, label, anchor="start", odstup=MEZERA):
    tx = x2 + (4 if anchor == "start" else -4 if anchor == "end" else 0)
    ty = y2 + 4 if anchor != "middle" else (y2 + 12 if y2 > y1 else y2 - 4)
    # šipka vede od popisku k místu (x1, y1) a končí kousek před ním
    d = math.hypot(x2 - x1, y2 - y1) or 1
    sx, sy = x1 + (x2 - x1) * odstup / d, y1 + (y2 - y1) * odstup / d
    return (f'<line class="lead" x1="{x2}" y1="{y2}" x2="{sx:.1f}" y2="{sy:.1f}" marker-end="url(#hrot{{n}})"/>'
            f'<text class="lbl" x="{tx}" y="{ty}" text-anchor="{anchor}">{label}</text>')
def glue(x1, y1, x2, y2, pad=3.5, amp=1.6, step=2.0):
    # vlnitý obrys tavného lepidla po celém obvodu dílu
    x1, y1, x2, y2 = x1 - pad, y1 - pad, x2 + pad, y2 + pad
    w, h = x2 - x1, y2 - y1
    per = 2 * (w + h)
    pts = []
    t = 0.0
    while t < per:
        if t < w: x, y, nx, ny = x1 + t, y1, 0, -1
        elif t < w + h: x, y, nx, ny = x2, y1 + t - w, 1, 0
        elif t < 2 * w + h: x, y, nx, ny = x2 - (t - w - h), y2, 0, 1
        else: x, y, nx, ny = x1, y2 - (t - 2 * w - h), -1, 0
        o = amp * math.sin(t / 2.2)
        pts.append(f'{x + nx * o:.1f},{y + ny * o:.1f}')
        t += step
    return f'<polygon points="{" ".join(pts)}" fill="#EEF5FA" stroke="#93A9BF" stroke-width="1.1" stroke-linejoin="round"/>'
def old(*parts): return '<g class="old">' + ''.join(parts) + '</g>'

# --- podvozek (shora i zespodu vypadá stejně, výřez je vzadu) ---
chassis = f'<path d="M60 60 H260 V85 H230 V115 H260 V140 H60 Z" {KAR}/>'
ends = '<text class="hint" x="70" y="104">předek</text><text class="hint" x="222" y="104" text-anchor="end">zadek</text>'
def straw(x, y1, y2):
    # lepidlo jen tam, kde je pod brčkem karton (y 60–85 a 115–140 vzadu, 60–140 vpředu)
    gy1, gy2 = max(y1, 60) + 3.5, min(y2, 140) - 3.5
    if y2 <= 86: gy2 = 85 - 3.5
    if y1 >= 114: gy1 = 115 + 3.5
    return (glue(x - 5, gy1, x + 5, gy2)
            + f'<rect x="{x-5}" y="{y1}" width="10" height="{y2-y1}" rx="2" fill="#E6EEFB" stroke="#2F6FE0" stroke-width="1.5"/>')
straws = straw(85, 58, 142) + straw(245, 58, 86) + straw(245, 114, 142)
def wheels(x, d):
    return (f'<rect x="{x-d/2}" y="44" width="{d}" height="11" rx="3" fill="#1B2B4B"/>'
            f'<rect x="{x-d/2}" y="145" width="{d}" height="11" rx="3" fill="#1B2B4B"/>')
def axle(x):
    return f'<line x1="{x}" y1="38" x2="{x}" y2="162" stroke="{SPEJLE}" stroke-width="3.5" stroke-linecap="round"/>'
axles = axle(85) + axle(245) + wheels(85, 30) + wheels(245, 42)
# pohled shora: osy jsou pod kartonem, zadní je vidět ve výřezu
top_base = axle(85) + axle(245) + chassis + wheels(85, 30) + wheels(245, 42)
hook = (f'<line x1="36" y1="100" x2="60" y2="100" stroke="{SPEJLE}" stroke-width="3.5" stroke-linecap="round"/>'
        f'<line x1="60" y1="100" x2="88" y2="100" stroke="{SPEJLE}" stroke-width="2" stroke-dasharray="3 3"/>')
pin = glue(242, 96, 248, 104, pad=1.5, amp=0.8) + f'<rect x="237" y="97" width="16" height="6" rx="2" fill="{SPEJLE}"/>'
band = ('<rect x="56" y="96" width="84" height="8" rx="4" fill="none" stroke="#E8487A" stroke-width="2.5"/>'
        '<rect x="134" y="95" width="116" height="10" rx="5" fill="none" stroke="#C93A66" stroke-width="2.5"/>')

# --- detail zarážky ve výřezu, zvětšeno ---
detail_base = ('<line x1="170" y1="0" x2="170" y2="200" stroke="#C49A5E" stroke-width="10" stroke-linecap="round"/>'
               f'<path d="M20 8 H230 V45 H110 V155 H230 V192 H20 Z" {KAR}/>'
               '<text class="hint" x="40" y="104">karton</text>')
# lepidlo pod zarážkou, jen ve styku s osou
detail_pin = (glue(162, 92, 178, 108, pad=3, amp=1.6)
              + '<rect x="140" y="94" width="60" height="12" rx="3" fill="#C49A5E" stroke="#9C7442" stroke-width="1"/>')
detail_thread = '<path d="M158 88 L182 112 M182 88 L158 112 M161 86 L185 110" stroke="#1B2B4B" stroke-width="1.6" stroke-linecap="round"/>'

# --- pohled z boku ---
def wheel(cx, cy, r):
    sp = ''.join(f'<line x1="{cx}" y1="{cy}" x2="{cx + r*c:.1f}" y2="{cy + r*s:.1f}"/>'
                 for c, s in [(1,0),(-1,0),(.5,.866),(-.5,-.866),(.5,-.866),(-.5,.866)])
    return (f'<g stroke="#D98C9A" stroke-width="2">{sp}</g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#1B2B4B" stroke-width="4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="#1B2B4B"/>')
side_car = ('<line x1="60" y1="134" x2="262" y2="126" stroke="#DDBB86" stroke-width="7"/>'
            f'<line x1="46" y1="134.5" x2="62" y2="134" stroke="{SPEJLE}" stroke-width="3" stroke-linecap="round"/>'
            + wheel(85, 146, 14) + wheel(245, 140, 20))
side_band = ('<path d="M61 131.5 L230 122.5 L243 136" fill="none" stroke="#E8487A" stroke-width="2.5" stroke-linejoin="round"/>'
             '<circle cx="245" cy="140" r="5.5" fill="none" stroke="#E8487A" stroke-width="3"/>')
ground = '<line class="ground" x1="20" y1="160" x2="320" y2="160"/>'

ARROW = ('<defs><marker id="sip{n}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M0 0 L10 5 L0 10 z" fill="#1B2B4B"/></marker>'
         # malý hrot pro šipky popisků, velikost v px nezávislá na tloušťce čáry
         '<marker id="hrot{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" markerUnits="userSpaceOnUse" orient="auto">'
         '<path d="M0 1 L10 5 L0 9 z" fill="#1B2B4B"/></marker></defs>')

def svg(n, body, label, vb='0 0 340 200'):
    return (f'<figure class="diagram"><svg viewBox="{vb}" role="img" aria-label="{label}">'
            + ARROW.format(n=n) + body.replace('{n}', str(n)) + '</svg>'
            f'<figcaption>{label}</figcaption></figure>')

NAKRESY = {
 'podvozek': svg(1,
    chassis + ends + dim_h(60, 260, 40, '20 cm') + dim_v(42, 60, 140, '8 cm')
    + note(245, 108, 290, 178, 'výřez 3 × 3 cm', 'end'),
    'Podvozek s výřezem vzadu uprostřed'),
 'brcka': svg(2,
    old(chassis) + straws + dim_h(85, 245, 44, 'stejně daleko') + dim_h(85, 245, 166, 'jako tady')
    + note(245, 100, 262, 22, 'střed volný'),
    'Pohled zespodu: vpředu jedno brčko, vzadu dva kousky vedle výřezu'),
 'kola': svg(3,
    old(chassis, straws) + axles
    + note(230, 157, 196, 186, 'větší zadní kola', 'end') + note(101, 57, 140, 20, 'jen malá mezera'),
    'Pohled zespodu: špejle v brčkách, na koncích kola'),
 'hacek': svg(4,
    old(top_base) + hook + note(44, 102, 70, 188, 'kousek špejle zasunutý do kartonu', 'start'),
    'Pohled shora: háček ze špejle v přední hraně kartonu'),
 'zarazka': svg(5,
    old(detail_base) + detail_pin + detail_thread
    + note(196, 93, 234, 66, 'zarážka 1–1,5 cm')
    + note(184, 114, 234, 132, 'přilepit a přivázat')
    + note(176, 176, 234, 176, 'zadní osa'),
    'Detail výřezu shora: zarážka přilepená napříč přes střed zadní osy'),
 'gumicka': svg(6,
    old(top_base, hook, pin) + band
    + note(138, 107, 150, 186, '2–3 gumičky za sebou', 'middle'),
    'Pohled shora: gumička od háčku po kartonu na zarážku, ani volná, ani napnutá'),
 'natoceni': svg(7,
    ground + old(side_car) + side_band
    + '<path d="M217 124 A32 32 0 0 1 273 124" fill="none" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{n})"/>'
    + '<text class="lbl" x="245" y="84" text-anchor="middle">točit dozadu 5–10×</text>'
    + '<line x1="200" y1="182" x2="90" y2="182" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{n})"/>'
    + '<text class="lbl" x="208" y="186">pak auto pojede sem</text>',
    'Pohled z boku: natočením zadních kol se gumička navine na osu', '0 68 340 128'),
 'mereni': svg(8,
    '<line class="ground" x1="20" y1="160" x2="320" y2="160"/>'
    + '<g transform="translate(-10 80) scale(.5)">' + side_car + side_band + '</g>'
    + '<line x1="300" y1="110" x2="300" y2="166" stroke="#1B2B4B" stroke-width="2" stroke-dasharray="5 4"/>'
    + '<text class="lbl" x="300" y="102" text-anchor="middle">start</text>'
    + '<line x1="20" y1="140" x2="20" y2="186" stroke="#1B2B4B" stroke-width="1.2" stroke-dasharray="3 3"/>'
    + '<g class="dim"><line x1="20" y1="182" x2="300" y2="182"/>'
    + ''.join(f'<line x1="{x}" y1="178" x2="{x}" y2="186"/>' for x in range(20, 301, 35)) + '</g>'
    + '<text class="lbl" x="230" y="176" text-anchor="middle">dojezd</text>'
    + '<g stroke="#9AA6B8" stroke-width="2" stroke-linecap="round"><line x1="150" y1="130" x2="180" y2="130"/><line x1="146" y1="140" x2="186" y2="140"/><line x1="152" y1="150" x2="172" y2="150"/></g>',
    'Změřte, jak daleko auto dojelo od startu', '0 88 340 108'),
}



# --- věž ze špaget: obecné zásady stavby, ne hotový návrh, ať zbude prostor pro vlastní nápady ---
def spag(*body, barva='#E9B425', sirka=4):
    """Lomená čára ze špaget přes zadané body."""
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in body)
    return f'<path d="{d}" fill="none" stroke="{barva}" stroke-width="{sirka}" stroke-linecap="round" stroke-linejoin="round"/>'
def kulicka(x, y, barva, r=7):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r - 1}" fill="{barva}"/>'
def kulicky(body, barvy=('#E8487A', '#2F6FE0', '#13A39A', '#F08A24')):
    return ''.join(kulicka(x, y, barvy[i % len(barvy)]) for i, (x, y) in enumerate(body))
def paska(x, y, w, h=7):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#EEF5FA" fill-opacity=".45" stroke="#93A9BF" stroke-width="1.1"/>'
def sipka_dolu(x, y1, y2):
    return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{{n}})"/>'
stul = '<line class="ground" x1="20" y1="170" x2="320" y2="170"/>'

troj = [(40, 160), (140, 160), (90, 73)]
ctverec = [(205, 75), (295, 75), (295, 160), (205, 160)]
kosoctverec = [(40, 150), (130, 150), (160, 60), (70, 60)]

NAKRESY.update({
 'vez-zaklad': svg(11,
    spag(*troj, troj[0]) + kulicky(troj) + spag(*ctverec, ctverec[0]) + kulicky(ctverec)
    + '<text class="lbl" x="90" y="190" text-anchor="middle">trojúhelník</text>'
    + '<text class="lbl" x="250" y="190" text-anchor="middle">nebo čtverec</text>'
    + note(295, 75, 250, 34, 'kulička plastelíny obalí konce špaget', 'end', odstup=10),
    'Základna shora: špagety spojené v rozích kuličkami plastelíny'),
 'vez-steny': svg(12,
    old(spag(*kosoctverec[:2], (130, 60), (40, 60), kosoctverec[0]))
    + spag(*kosoctverec, kosoctverec[0]) + kulicky(kosoctverec)
    + '<line x1="22" y1="60" x2="58" y2="60" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{n})"/>'
    + spag((300, 150), (210, 150), (210, 60), (300, 60), (300, 150), (210, 60))
    + kulicky([(210, 150), (300, 150), (300, 60), (210, 60)])
    + '<line x1="176" y1="60" x2="198" y2="60" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{n})"/>'
    + note(255, 105, 290, 30, 'šikmá špageta', 'end', odstup=5)
    + '<text class="lbl" x="95" y="185" text-anchor="middle">bez šikmé se zkroutí</text>'
    + '<text class="lbl" x="255" y="185" text-anchor="middle">se šikmou drží</text>',
    'Stěna z boku: čtverec se po zatlačení zkřiví, s šikmou špagetou drží tvar'),
 'vez-svazek': svg(13,
    stul
    + sipka_dolu(75, 18, 42) + '<path d="M75 170 Q100 110 75 50" fill="none" stroke="#E9B425" stroke-width="4" stroke-linecap="round"/>'
    + sipka_dolu(170, 18, 42) + spag((165, 170), (165, 50)) + spag((170, 170), (170, 50)) + spag((175, 170), (175, 50))
    + paska(161, 74, 18, 14) + paska(161, 132, 18, 14)
    + '<line x1="225" y1="30" x2="225" y2="176" stroke="#9AA6B8" stroke-width="1.2" stroke-dasharray="4 4"/>'
    + spag((272, 170), (272, 84)) + spag((278, 136), (278, 50)) + paska(268, 88, 14, 12) + paska(268, 120, 14, 12)
    + '<text class="lbl" x="75" y="192" text-anchor="middle">jedna se ohne</text>'
    + '<text class="lbl" x="170" y="192" text-anchor="middle">svazek drží</text>'
    + '<text class="lbl" x="275" y="192" text-anchor="middle">prodloužení</text>',
    'Jedna dlouhá špageta se pod zátěží ohne, svazek vydrží. Delší kus vznikne překrytím dvou špaget a páskou.'),
 'vez-mereni': svg(14,
    '<line class="ground" x1="20" y1="175" x2="320" y2="175"/>'
    + old(spag((110, 175), (150, 55), (190, 55), (230, 175), (110, 175)),
          spag((123, 135), (217, 135)), spag((137, 95), (203, 95)),
          spag((110, 175), (217, 135), (137, 95), (190, 55)),
          kulicky([(110, 175), (230, 175), (123, 135), (217, 135), (137, 95), (203, 95), (150, 55), (190, 55)]))
    + '<text class="hint" x="170" y="193" text-anchor="middle">tvar věže je na vás</text>'
    + '<path d="M155 25 L185 25 L181 50 L159 50 Z" fill="#F4F7FA" stroke="#1B2B4B" stroke-width="2" stroke-linejoin="round"/>'
    + dim_v(70, 55, 175, 'výška') + '<line class="lead" x1="70" y1="55" x2="146" y2="55" stroke-dasharray="3 3"/>'
    + note(183, 36, 236, 24, 'zátěž navrch'),
    'Výška se měří od stolu po vrchol, zátěž se položí na nejvyšší bod'),
})


# --- věž ze špaget v úvodu webu ---
def vez():
    """Věž s rovnou horní plošinou, na které stojí kelímek s hřebíky. Metr měří výšku po plošinu."""
    zem, vrch, cm = 540, 60, 112          # vrch = horní plošina, ta měří 112 cm
    px = (zem - vrch) / cm                # pixelů na centimetr
    # patra: mezery se směrem nahoru zmenšují, šířka se zužuje rovnoměrně
    mezery = [96 * 0.93 ** k for k in range(6)]
    mezery = [m * (zem - vrch) / sum(mezery) for m in mezery]
    patra, y = [], zem
    for m in [0] + mezery:
        y -= m
        patra.append((round(y), round(26 + 109 * (y - vrch) / (zem - vrch))))
    body = [((200 - w, y), (200 + w, y)) for y, w in patra]

    cary = []
    def cara(a, b):
        cary.append(f'<line class="s" style="--i:{len(cary)}" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" pathLength="1"/>')
    for k, (l, r) in enumerate(body):
        cara(l, r)
        if k + 1 < len(body):
            l2, r2 = body[k + 1]
            cara(l, l2)
            cara(r, r2)
            cara(l, r2) if k % 2 == 0 else cara(r, l2)

    barvy = ['#E8487A', '#2F6FE0', '#2F6FE0', '#F08A24', '#E8487A', '#13A39A', '#F08A24',
             '#13A39A', '#E0402B', '#13A39A', '#13A39A', '#2F6FE0', '#E0402B', '#2F6FE0']
    spoje = []
    for k, (l, r) in enumerate(body):
        for j, (x, y) in enumerate((l, r)):
            rx = 8 + (k + j) % 3
            spoje.append(f'<ellipse class="b" style="--i:{k}" cx="{x}" cy="{y}" rx="{rx}" ry="{rx - 1 - j}" fill="{barvy[2 * k + j]}"/>')

    metr = [f'<line x1="408" y1="{zem}" x2="408" y2="{vrch}"/>']
    for d in range(0, cm - 5, 10):
        sirka = 10 if d % 50 == 0 else 6
        metr.append(f'<line x1="{408 - sirka}" y1="{zem - d * px:.0f}" x2="{408 + sirka}" y2="{zem - d * px:.0f}"/>')
    metr.append(f'<line x1="398" y1="{vrch}" x2="418" y2="{vrch}"/>')
    popisky = ''.join(f'<text class="ruler-note" x="392" y="{zem - d * px + 4:.0f}" text-anchor="end">{d}</text>' for d in (50, 100))

    # kelímek stojí na plošině
    dno = vrch - 3
    kelimek = (f'<g class="top"><g stroke="#7A8696" stroke-width="2.5" stroke-linecap="round">'
               f'<line x1="193" y1="{dno - 20}" x2="188" y2="{dno - 40}"/><line x1="185" y1="{dno - 40}" x2="191" y2="{dno - 41}"/>'
               f'<line x1="200" y1="{dno - 20}" x2="201" y2="{dno - 43}"/><line x1="198" y1="{dno - 43}" x2="204" y2="{dno - 43}"/>'
               f'<line x1="207" y1="{dno - 20}" x2="213" y2="{dno - 38}"/><line x1="210" y1="{dno - 39}" x2="216" y2="{dno - 37}"/></g>'
               f'<path d="M182 {dno - 30} L218 {dno - 30} L213 {dno} L187 {dno} Z" fill="#F4F7FA" stroke="#1B2B4B" stroke-width="2" stroke-linejoin="round"/></g>')

    return ('<svg class="tower" viewBox="0 0 440 570" role="img" aria-labelledby="vez-popis">'
            f'<title id="vez-popis">Věž ze špaget spojených plastelínou, na horní plošině kelímek s hřebíky, vedle metr ukazující {cm} cm</title>'
            '<g class="ruler" aria-hidden="true">' + ''.join(metr) + '</g>'
            f'<text class="ruler-label" x="420" y="{vrch - 12}" text-anchor="end">{cm} cm</text>' + popisky
            + '\n'.join(cary) + '\n'.join(spoje) + kelimek + '</svg>')


# --- drátěný hlavolam a pájení ---
MED, MED_TMAVA = '#C9763A', '#8E4A1E'
CIN = '#B7C0CB'
MODRA = '#2F6FE0'
PASKA = '#2E4A7A'
def med(d, sirka=4):
    return f'<path d="{d}" fill="none" stroke="{MED}" stroke-width="{sirka}" stroke-linecap="round" stroke-linejoin="round"/>'
def kabel(d, barva, sirka=4):
    return f'<path d="{d}" fill="none" stroke="{barva}" stroke-width="{sirka}" stroke-linecap="round" stroke-linejoin="round"/>'
def spoj(x, y, r=4.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CIN}" stroke="#7D8794" stroke-width="1"/><circle cx="{x - r/3:.1f}" cy="{y - r/3:.1f}" r="{r/3:.1f}" fill="#fff"/>'
def izolepa(x, y, w, h):
    pruhy = ''.join(f'<line x1="{x + i}" y1="{y}" x2="{x + i + 3}" y2="{y + h}" stroke="#fff" stroke-opacity=".35" stroke-width="1"/>'
                    for i in range(3, int(w) - 2, 5))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{PASKA}"/>' + pruhy

CERNA, KOLEBKA = '#23272E', '#4A515C'
def vypinac_bok(x, y, w=22, h=14, nozicky=0):
    """Černý kolébkový vypínač z boku: tělo s límcem, nakloněná kolébka, vespod volitelně dva ploché kontakty."""
    k = (f'<rect x="{x + w * .25 - 2:.1f}" y="{y + h}" width="4" height="{nozicky}" fill="#9AA6B8"/>'
         f'<rect x="{x + w * .75 - 2:.1f}" y="{y + h}" width="4" height="{nozicky}" fill="#9AA6B8"/>') if nozicky else ''
    return (k + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{CERNA}"/>'
            f'<rect x="{x - 2}" y="{y}" width="{w + 4}" height="3" rx="1" fill="{CERNA}"/>'
            f'<path d="M{x + 3} {y} L{x + 3} {y - h * .3:.1f} L{x + w - 3} {y - h * .6:.1f} L{x + w - 3} {y} Z" fill="{KOLEBKA}"/>'
            f'<line x1="{x + w - 7}" y1="{y - h * .45:.1f}" x2="{x + w - 7}" y2="{y - h * .15:.1f}" stroke="#fff" stroke-width="1.2"/>')

draha = 'M70 170 V128 C70 98 98 88 114 102 C130 116 128 134 148 132 C170 130 168 92 192 92 C214 92 210 122 228 120 C248 118 256 92 242 90 C228 88 230 116 252 118 C268 120 270 112 270 128 V170'
hlavolam = (
    f'<rect x="40" y="170" width="260" height="16" rx="3" {KAR}/>'
    + '<text class="hint" x="282" y="181" text-anchor="end">prkénko</text>'
    # baterie a bzučák přilepené na prkénku
    + f'<rect x="80" y="150" width="56" height="20" rx="3" fill="#3B4A63"/><rect x="136" y="155" width="4" height="10" fill="#3B4A63"/>'
    + '<text x="108" y="164" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">2× AA</text>'
    + vypinac_bok(150, 156)
    + '<rect x="182" y="152" width="22" height="18" rx="3" fill="#1B2B4B"/><text x="188" y="165" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">+</text>'
    + med(draha) + izolepa(65, 128, 10, 28) + izolepa(265, 128, 10, 28)
    + kabel('M140 160 C145 160 146 164 150 164', '#E0402B', 3)
    + kabel('M172 164 C176 164 178 166 184 166', '#E0402B', 3)
    + kabel('M202 166 C226 166 244 165 266 165', '#E0402B', 3) + spoj(269, 165, 3.5)
    # očko na dráze, rukojeť nahoru, lanko k baterii
    + f'<ellipse cx="192" cy="92" rx="5" ry="13" fill="none" stroke="{MED_TMAVA}" stroke-width="3"/>'
    + med('M192 80 L196 30', 3) + izolepa(191, 30, 10, 34)
    + kabel('M196 30 C200 6 120 4 60 40 C20 64 30 150 80 160', MODRA, 3)
    + note(65, 140, 22, 120, 'start', 'end') + note(275, 140, 318, 120, 'cíl')
    + note(115, 108, 120, 62, 'dráha', 'middle', odstup=5) + note(201, 46, 236, 34, 'očko s rukojetí')
    + note(193, 152, 214, 140, 'bzučák')
    + note(161, 170, 161, 190, 'vypínač', 'middle')
)

def krokosvorka(x, y=130):
    """Krokosvorka shora zakousnutá do kabelu, střed kabelu v (x, y)."""
    zuby = ' '.join(f'L{x - 4 + 2 * i} {y + (9 if i % 2 else 7)}' for i in range(1, 4))
    return (f'<path d="M{x - 5} {y - 30} H{x + 5} V{y - 12} L{x + 4} {y + 7} {zuby} L{x - 4} {y + 7} L{x - 5} {y - 12} Z" fill="#9AA3AE" stroke="#5B6577" stroke-width="1"/>'
            f'<circle cx="{x}" cy="{y - 20}" r="2" fill="#5B6577"/>')


def treti_ruka():
    """Stojánek s ramenem a krokosvorkou, která drží kabel."""
    return ('<rect x="4" y="192" width="78" height="12" rx="4" fill="#5B6577"/><rect x="14" y="58" width="6" height="136" fill="#8A939F"/>'
            '<path d="M17 58 L60 48 L84 100" fill="none" stroke="#5B6577" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            + ''.join(f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="#1B2B4B"/>' for cx, cy in ((17, 58), (60, 48)))
            + krokosvorka(84) + '<text class="hint" x="68" y="46">třetí ruka</text>')


NAKRESY.update({
 'hlavolam': svg(21, hlavolam,
    'Hotový hlavolam: dráha je zastrčená v prkénku, na koncích izolepa. Baterie, vypínač, bzučák a očko jsou spojené lanky.',
    '-16 0 356 208'),
 'pajeni-postup': svg(22,
    # drát upnutý vlevo, páječka zprava shora, cín zleva zdola
    kabel('M30 130 H122', '#2F6FE0', 9) + med('M120 130 H196', 4) + treti_ruka()
    + '<g transform="translate(173 128) rotate(-36)">'
    + '<path d="M0 0 L28 -4 L28 4 Z" fill="#8A939F"/><rect x="28" y="-3" width="62" height="6" fill="#B9C1CB"/>'
    + '<rect x="86" y="-6" width="10" height="12" rx="2" fill="#5B6577"/><rect x="96" y="-9" width="84" height="18" rx="8" fill="#1B2B4B"/></g>'
    + f'<path d="M166 135 C162 158 158 182 155 206" fill="none" stroke="{CIN}" stroke-width="3" stroke-linecap="round"/>'
    + f'<ellipse cx="169" cy="131" rx="7" ry="4" fill="{CIN}"/><ellipse cx="167" cy="130" rx="2" ry="1" fill="#fff"/>'
    + note(188, 118, 230, 138, 'hrot ohřívá drát') + note(162, 162, 192, 176, 'cín přikládej k drátu,', odstup=5)
    + '<text class="lbl" x="196" y="194">ne na hrot</text>',
    'Hrot ohřívá drát shora, cín se přikládá z druhé strany k drátu a roztaví se jeho teplem.', '0 20 340 186'),
})

def pruzinka(x, y):
    """Pružinka v držáku baterií, 10 px na šířku, střed výšky v y."""
    body = ' '.join(f'{x + i * 2},{y + (-8 if i % 2 else 8)}' for i in range(6))
    return f'<polyline points="{body}" fill="none" stroke="#9AA6B8" stroke-width="2" stroke-linejoin="round"/>'
def clanek(x, y, plus_vpravo=True):
    """Tužková baterie 84 × 30 px: plochý mínus, plus s hrbolkem, znaménka na obalu."""
    hx = x + 84 if plus_vpravo else x - 4
    plus_x, minus_x = (x + 74, x + 10) if plus_vpravo else (x + 10, x + 74)
    tx = x + 38 if plus_vpravo else x + 46
    return (f'<rect x="{hx}" y="{y + 10}" width="4" height="10" rx="1" fill="#9AA6B8"/>'
            f'<rect x="{x}" y="{y}" width="84" height="30" rx="4" fill="#E9B425"/>'
            # hnědý konec u plusu jako u běžných baterií
            + (f'<rect x="{x + 62}" y="{y}" width="22" height="30" rx="4" fill="#9A5527"/><rect x="{x + 62}" y="{y}" width="6" height="30" fill="#9A5527"/>' if plus_vpravo
               else f'<rect x="{x}" y="{y}" width="22" height="30" rx="4" fill="#9A5527"/><rect x="{x + 16}" y="{y}" width="6" height="30" fill="#9A5527"/>')
            + 
            f'<text x="{tx}" y="{y + 13}" text-anchor="middle" font-size="10" font-weight="700" fill="#1B2B4B">AA</text>'
            f'<text x="{tx}" y="{y + 25}" text-anchor="middle" font-size="10" font-weight="700" fill="#1B2B4B">1,5 V</text>'
            f'<text x="{plus_x}" y="{y + 21}" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">+</text>'
            f'<text x="{minus_x}" y="{y + 21}" text-anchor="middle" font-size="14" font-weight="700" fill="#1B2B4B">−</text>')

def zkrut(x, y, w=26, holy=4):
    """Dva zkroucené drátky, konce v izolaci. holy je kus holého drátu mezi izolací a zkrutem."""
    a = f'M{x - w} {y} ' + ' '.join(f'Q{x - w + 6.5 + 13 * i} {y + (-5 if i % 2 else 5)} {x - w + 13 * (i + 1)} {y}' for i in range(4))
    b = f'M{x - w} {y} ' + ' '.join(f'Q{x - w + 6.5 + 13 * i} {y + (5 if i % 2 else -5)} {x - w + 13 * (i + 1)} {y}' for i in range(4))
    return (kabel(f'M{x - w - holy - 16} {y} H{x - w - holy}', '#2F6FE0', 9) + kabel(f'M{x + w + holy} {y} H{x + w + holy + 16}', '#2F6FE0', 9)
            + med(f'M{x - w - holy - 2} {y} H{x - w}', 3) + med(f'M{x + w} {y} H{x + w + holy + 2}', 3) + med(a, 3) + med(b, 3))

def popisek(x, y, *radky, znak='', barva='#1B2B4B'):
    t = f'<text class="lbl" x="{x}" y="{y}" text-anchor="middle" style="fill:{barva};font-size:14px">{znak}</text>' if znak else ''
    return t + ''.join(f'<text class="lbl" x="{x}" y="{y + 18 + 14 * i}" text-anchor="middle">{r}</text>' for i, r in enumerate(radky))

hrbolky = ' '.join(f'{170 + (12 + (2.5 if i % 2 else 0)) * math.cos(i * math.pi / 7):.1f},{78 + (11 + (2.5 if i % 2 else 0)) * math.sin(i * math.pi / 7):.1f}' for i in range(14))
# Držák 2× AA shora: dva články vedle sebe, vývody vpravo (+ nahoře v y 77, − dole v y 123)
drzak_2aa = (
    '<rect x="24" y="56" width="128" height="88" rx="6" fill="#3B4A63"/>'
    # články v sérii, každý otočený obráceně: plochý mínus vždy k pružince
    + ''.join(f'<polyline points="{b}" fill="none" stroke="#9AA6B8" stroke-width="3" stroke-linejoin="round"/>'
              for b in ('35,79 31,79 31,121 39,121', '133,79 144,79 144,77 152,77', '137,121 144,121 144,123 152,123'))
    + clanek(46, 64, plus_vpravo=True) + pruzinka(34, 79) + clanek(42, 106, plus_vpravo=False) + pruzinka(128, 121)
    + '<rect x="152" y="74" width="10" height="6" fill="#9AA6B8"/><rect x="152" y="120" width="10" height="6" fill="#9AA6B8"/>'
    + '<text class="lbl" x="166" y="72" style="font-size:15px">+</text><text class="lbl" x="166" y="140" style="font-size:15px">−</text>'
)

NAKRESY.update({
 'pajeni-spoj': svg(23,
    zkrut(57, 80)
    + f'<path d="M27 80 Q35 72 57 73 Q79 72 87 80 Q79 88 57 87 Q35 88 27 80 Z" fill="{CIN}" fill-opacity=".8" stroke="#8D97A3" stroke-width="1"/>'
    + med('M33 80 Q40 76 47 80 Q54 84 61 80 Q68 76 75 80 Q78 82 81 80', 1.5).replace(MED, '#8D97A3')
    + '<path d="M38 76 Q57 73 76 76" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>'
    + popisek(57, 122, 'lesklý a hladký,', 'zatekl mezi dráty', znak='✓ dobře', barva='#13A39A')
    + zkrut(170, 80)
    + f'<polygon points="{hrbolky}" fill="#8F969E" stroke="#6E747B" stroke-width="1" stroke-linejoin="round"/>'
    + '<path d="M164 72 l4 5 M175 80 l-3 4 M168 86 l5 -2" stroke="#6E747B" stroke-width="1"/>'
    + popisek(170, 122, 'matná kulička,', 'drát byl studený', znak='✗ studený spoj', barva='#E8487A')
    + zkrut(283, 80)
    + f'<circle cx="283" cy="78" r="19" fill="{CIN}" stroke="#8D97A3" stroke-width="1"/><ellipse cx="276" cy="70" rx="6" ry="4" fill="#fff" fill-opacity=".85"/>'
    + popisek(283, 122, 'velká koule,', 'stačí kapka', znak='✗ moc cínu', barva='#E8487A'),
    'Dva zkroucené drátky po zapájení: dobrý spoj, studený spoj a spoj s moc cínu.', '0 50 340 112'),
 'ocko': svg(24,
    f'<path d="M128 85 A28 28 0 1 0 114 109.2" fill="none" stroke="{MED}" stroke-width="4" stroke-linecap="round"/>'
    + med('M128 85 H262') + izolepa(150, 79, 100, 12)
    + kabel('M262 85 C282 85 292 110 304 128', MODRA, 4) + spoj(262, 85, 4)
    + dim_v(62, 57, 113, '1,5–2 cm')
    + note(117, 103, 140, 126, 'mezera, aby šlo očko')
    + '<text class="lbl" x="144" y="144">nasadit na dráhu</text>'
    + note(200, 79, 200, 52, 'rukojeť omotaná izolepou', 'middle') + note(278, 91, 300, 52, 'lanko', 'middle', odstup=5),
    'Očko ohnuté kolem fixy, s mezerou. Rukojeť je omotaná izolepou, na konci je připájené lanko.', '0 30 340 124'),
 'zapojeni': svg(25,
    drzak_2aa
    # bzučák z boku: delší nožka je plus
    + '<rect x="236" y="20" width="40" height="26" rx="4" fill="#1B2B4B"/><text x="246" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">+</text>'
    + '<line x1="246" y1="46" x2="246" y2="86" stroke="#9AA6B8" stroke-width="2.5"/><line x1="266" y1="46" x2="266" y2="72" stroke="#9AA6B8" stroke-width="2.5"/>'
    + vypinac_bok(182, 58, 36, 18, 14)
    + kabel('M162 77 C178 77 186 90 191 90', '#E0402B', 3.5) + spoj(162, 77) + spoj(191, 90)
    + kabel('M209 90 C224 90 234 86 246 86', '#E0402B', 3.5) + spoj(209, 90) + spoj(246, 86)
    + kabel('M266 72 C280 72 290 84 300 84', '#E0402B', 3.5) + spoj(266, 72)
    + '<line x1="300" y1="84" x2="324" y2="84" stroke="#1B2B4B" stroke-width="2" marker-end="url(#sip{n})"/>'
    + '<text class="lbl" x="322" y="104" text-anchor="end">k dráze</text>'
    + kabel('M162 123 C200 123 240 150 300 150', MODRA, 3.5) + spoj(162, 123)
    + '<line x1="300" y1="150" x2="324" y2="150" stroke="#1B2B4B" stroke-width="2" marker-end="url(#sip{n})"/>'
    + '<text class="lbl" x="322" y="170" text-anchor="end">k očku</text>'
    + note(276, 33, 292, 33, 'bzučák') + note(246, 91, 240, 104, 'delší nožka +', 'end')
    + note(200, 50, 200, 40, 'vypínač', 'middle'),
    'Zapojení: plus baterie přes vypínač k delší nožce bzučáku, druhá nožka k dráze, mínus baterie dlouhým lankem k očku. Baterie jsou v držáku každá obráceně, plochým mínusem k pružince. Tečky jsou pájené spoje.',
    '0 8 340 172'),
})

# --- bonus: hlavolam s pamětí (samodržné relé), schéma v klidu ---
def sp(x1, x2, y, barva='#1B2B4B'):
    """Rozepnutý spínač ve schématu."""
    return (f'<line x1="{x1}" y1="{y}" x2="{x2 - 3}" y2="{y - 13}" stroke="{barva}" stroke-width="2.5" stroke-linecap="round"/>'
            f'<circle cx="{x1}" cy="{y}" r="3" fill="#fff" stroke="#1B2B4B" stroke-width="1.5"/>'
            f'<circle cx="{x2}" cy="{y}" r="3" fill="#fff" stroke="#1B2B4B" stroke-width="1.5"/>')
def vodic(body):
    return f'<polyline points="{body}" fill="none" stroke="#1B2B4B" stroke-width="2.5" stroke-linejoin="round"/>'
def uzel(x, y):
    return f'<circle cx="{x}" cy="{y}" r="3" fill="#1B2B4B"/>'
rele = (
    vodic('30,58 30,30 200,30') + '<circle cx="55" cy="30" r="3" fill="#fff" stroke="#1B2B4B" stroke-width="1.5"/><circle cx="85" cy="30" r="3" fill="#fff" stroke="#1B2B4B" stroke-width="1.5"/>' + vodic('200,30 305,30')
    + vodic('115,30 115,70 145,70') + vodic('170,70 200,70 200,30')
    + vodic('225,30 225,75') + vodic('225,105 225,150') + vodic('305,30 305,78') + vodic('305,108 305,150 30,150 30,111')
    # očko a dráha jako spínač v barvě mědi; přes ně je vodič přerušený
    + '<line x1="140" y1="30" x2="175" y2="30" stroke="#EDF1F4" stroke-width="5"/><rect x="140" y="26" width="35" height="8" fill="#fff"/>'
    + sp(145, 170, 30, MED) + sp(145, 170, 70)
    # baterie: kryt na 2× AA a za ním do série kryt na 1× AA, dohromady 4,5 V
    + '<rect x="12" y="50" width="36" height="39" rx="5" fill="none" stroke="#9AA6B8" stroke-width="1.2" stroke-dasharray="3 3"/>'
    + '<rect x="12" y="97" width="36" height="21" rx="5" fill="none" stroke="#9AA6B8" stroke-width="1.2" stroke-dasharray="3 3"/>'
    + '<g stroke="#1B2B4B" stroke-linecap="round">'
    + ''.join(f'<line x1="18" y1="{y}" x2="42" y2="{y}" stroke-width="2.5"/><line x1="24" y1="{y + 7}" x2="36" y2="{y + 7}" stroke-width="4"/>'
              for y in (58, 75, 104)) + '</g>'
    + vodic('30,65 30,75') + vodic('30,82 30,104')
    + '<text class="lbl" x="52" y="60">+</text>'
    + '<text class="lbl" x="7" y="74" text-anchor="end">2× AA</text><text class="lbl" x="7" y="112" text-anchor="end">1× AA</text>'
    + '<text class="hint" x="7" y="136" text-anchor="end">= 4,5 V</text>'
    # cívka relé a vazba na kontakt
    + '<rect x="215" y="75" width="20" height="30" rx="2" fill="#fff" stroke="#2F6FE0" stroke-width="2.5"/><line x1="217" y1="103" x2="233" y2="77" stroke="#2F6FE0" stroke-width="1.2"/>'
    + '<polyline points="157,63 157,90 215,90" fill="none" stroke="#2F6FE0" stroke-width="1.5" stroke-dasharray="4 3"/>'
    # dioda proužkem k plusu
    + '<polyline points="262,30 262,82" fill="none" stroke="#1B2B4B" stroke-width="1.5"/><polyline points="262,96 262,150" fill="none" stroke="#1B2B4B" stroke-width="1.5"/>'
    + '<path d="M255 96 L269 96 L262 84 Z" fill="#1B2B4B"/><line x1="255" y1="83" x2="269" y2="83" stroke="#1B2B4B" stroke-width="2"/>'
    # bzučák
    + '<rect x="296" y="78" width="18" height="30" rx="3" fill="#fff" stroke="#1B2B4B" stroke-width="2.5"/><text class="lbl" x="300" y="90" style="font-size:10px">+</text>'
    + uzel(115, 30) + uzel(200, 30) + uzel(225, 30) + uzel(262, 30) + uzel(225, 150) + uzel(262, 150)
    + '<text class="lbl" x="70" y="14" text-anchor="middle">vypínač = reset</text>'
    + f'<text class="lbl" x="158" y="14" text-anchor="middle" style="fill:{MED_TMAVA}">očko ~ dráha</text>'
    + '<text class="lbl" x="140" y="90" text-anchor="end">kontakt relé</text>'
    + '<text class="hint" x="140" y="103" text-anchor="end">COM a NO</text>'
    + '<text class="lbl" x="218" y="121" text-anchor="end">cívka</text><text class="lbl" x="218" y="134" text-anchor="end">relé</text>'
    + '<text class="hint" x="262" y="140" text-anchor="middle">dioda</text>'
    + '<text class="lbl" x="305" y="124" text-anchor="middle">bzučák</text>'
)
NAKRESY['hlavolam-rele'] = svg(26, rele,
    'Schéma v klidu, vypínač je zapnutý. Napájí ho kryt na 2× AA a za ním kryt na 1× AA, dohromady 4,5 V. Kontakt relé je zapojený vedle očka a dráhy: když ho cívka přitáhne, vede proud místo nich.',
    '-40 0 380 162')

TMAVA = '#1B2B4B'
pramenky = ''.join(med(f'M180 80 Q192 80 204 {80 + d}', 1.4) for d in (-7, -3.5, 0, 3.5, 7))
NAKRESY['odizolovani'] = svg(27,
    kabel('M11 80 H97', '#2F6FE0', 9) + '<line x1="81" y1="70" x2="81" y2="90" stroke="#1B2B4B" stroke-width="1.5" stroke-dasharray="3 2"/>'
    + dim_h(81, 101, 64, '1 cm') + popisek(57, 112, 'kleštěmi asi', '1 cm od konce', znak='1. naříznout', barva=TMAVA)
    + kabel('M124 80 H176', '#2F6FE0', 9) + pramenky + kabel('M212 80 H222', '#2F6FE0', 9)
    + popisek(170, 112, 'izolace sjede,', 'drátky trčí', znak='2. stáhnout', barva=TMAVA)
    + kabel('M237 80 H289', '#2F6FE0', 9) + med('M289 80 H317', 4)
    + ''.join(f'<line x1="{x}" y1="78" x2="{x + 3}" y2="82" stroke="{MED_TMAVA}" stroke-width="1"/>' for x in range(292, 315, 4))
    + popisek(283, 112, 'prsty do sebe,', 'ať neodstávají', znak='3. zakroutit', barva=TMAVA),
    'Odizolování lanka: naříznout izolaci asi 1 cm od konce, stáhnout ji a tenké drátky zakroutit do sebe.', '0 50 340 102')
NAKRESY['spojeni'] = svg(28,
    zkrut(85, 80, holy=12) + popisek(85, 112, 'konce zakruťte', 'do sebe', znak='zakroucené', barva=TMAVA)
    # háčky provlečené jako dva články řetězu: nahoře je přes pravý levý, dole pravý přes levý
    + kabel('M200 89 H226', '#2F6FE0', 9) + med('M224 89 H248 A9 9 0 1 0 239 80', 3)
    + kabel('M284 71 H310', '#2F6FE0', 9) + med('M286 71 H262 A9 9 0 1 0 271 80', 3).replace(MED, MED_TMAVA)
    + '<path d="M256.16 76.2 A9 9 0 0 0 253.16 72.63" fill="none" style="stroke:var(--paper)" stroke-width="7"/>'
    + med('M256.16 76.2 A9 9 0 0 0 253.16 72.63', 3)
    + popisek(255, 112, 'zahákněte', 'jeden za druhý', znak='dva háčky', barva=TMAVA),
    'Dva způsoby, jak drátky spojit před pájením: zakroutit do sebe, nebo zaháknout jako dva háčky.', '0 50 340 102')


# --- ikony nářadí pro kartičky „Co budeme používat“, viewBox 120 × 80 ---

SEDA, SEDA_SVETLA, SEDA_TMAVA, MOSAZ = '#8A939F', '#B9C1CB', '#5B6577', '#C9A23A'
cara = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'


def kleste(cerist, rukojeti):
    """Kleště ležící čelistmi doleva, kloub v (52, 40)."""
    return (f'<path d="M52 38 C70 30 90 24 112 24" {cara} stroke="{rukojeti}" stroke-width="8"/>'
            f'<path d="M52 42 C70 50 90 56 112 56" {cara} stroke="{rukojeti}" stroke-width="8"/>'
            + cerist + f'<circle cx="52" cy="40" r="4.5" fill="{SEDA_TMAVA}"/>')


IKONY = {
    'pajecka': f'<rect x="8" y="64" width="56" height="10" rx="3" fill="{SEDA_TMAVA}"/><rect x="28" y="54" width="4" height="12" fill="{SEDA}"/>'
        '<path d="M20 60 L30 55 L30 51 Z" fill="#8A939F"/><path d="M29 52 L62 34" stroke="#B9C1CB" stroke-width="4"/>'
        '<rect x="60" y="28" width="8" height="9" rx="2" fill="#5B6577" transform="rotate(-30 64 32)"/>'
        '<path d="M70 28 L106 8" stroke="#1B2B4B" stroke-width="12" stroke-linecap="round"/>'
        + ''.join(f'<ellipse cx="{30 + 6 * i}" cy="{56 - 3.4 * i}" rx="4" ry="9" fill="none" stroke="{SEDA}" stroke-width="1.6" transform="rotate(-30 {30 + 6 * i} {56 - 3.4 * i})"/>' for i in range(5)),
    'cin': f'<path d="M62 60 C80 70 98 62 112 46" {cara} stroke="{CIN}" stroke-width="3"/>'
        f'<circle cx="44" cy="40" r="27" fill="#DDE2E8" stroke="{SEDA}" stroke-width="2"/><circle cx="44" cy="40" r="20" fill="{CIN}"/>'
        + ''.join(f'<circle cx="44" cy="40" r="{r}" fill="none" stroke="#9AA3AE" stroke-width="0.8"/>' for r in (12, 15, 18))
        + f'<circle cx="44" cy="40" r="8" fill="#fff" stroke="{SEDA}" stroke-width="2"/>',
    'dratenka': ''.join(f'<circle cx="{34 + 4.2 * i}" cy="{44 + (-6 if i % 2 else 2)}" r="8" fill="none" stroke="{MOSAZ}" stroke-width="1.6"/>' for i in range(13))
        + f'<path d="M20 48 L28 68 H92 L100 48 Z" fill="{SEDA_TMAVA}"/><ellipse cx="60" cy="48" rx="40" ry="5" fill="none" stroke="{SEDA}" stroke-width="2"/>',
    'treti-ruka': f'<rect x="8" y="66" width="50" height="9" rx="3" fill="{SEDA_TMAVA}"/><rect x="17" y="18" width="5" height="50" fill="{SEDA}"/>'
        f'<path d="M20 20 L56 12 L80 22" {cara} stroke="{SEDA_TMAVA}" stroke-width="3"/>'
        + ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#1B2B4B"/>' for x, y in ((20, 20), (56, 12)))
        + kabel('M64 52 H94', '#2F6FE0', 8) + med('M94 52 H112', 3) + krokosvorka(80, 52),
    'podlozka': '<rect x="8" y="14" width="104" height="54" rx="7" fill="#2E8C82"/>'
        + ''.join(f'<circle cx="{x}" cy="30" r="7" fill="#4FB0A5"/>' for x in (26, 46, 66))
        + '<rect x="80" y="22" width="22" height="16" rx="3" fill="#4FB0A5"/><rect x="20" y="46" width="82" height="12" rx="3" fill="#4FB0A5"/>',
    'odizolovaci-kleste': kleste(
        f'<path d="M54 35 L10 37 L10 40 L54 40 Z" fill="{SEDA}"/><path d="M54 40 L10 40 L10 43 L54 45 Z" fill="{SEDA_TMAVA}"/>'
        + ''.join(f'<circle cx="{x}" cy="40" r="{r}" fill="#fff" stroke="#1B2B4B" stroke-width="1"/>' for x, r in ((22, 1.8), (31, 2.3), (41, 2.8))),
        '#E0402B'),
    'stipacky': kleste(
        f'<path d="M54 32 L24 36 L14 40 L54 40 Z" fill="{SEDA}"/><path d="M54 40 L14 40 L24 44 L54 48 Z" fill="{SEDA_TMAVA}"/>',
        '#E9B425'),
    'drat-lanko': kabel('M10 24 H62', '#2F6FE0', 9) + med('M62 24 H82', 4)
        + kabel('M10 56 H62', '#2F6FE0', 9) + ''.join(med(f'M62 56 Q72 56 82 {56 + d}', 1.3) for d in (-6, -3, 0, 3, 6))
        + '<text class="ikona-popisek" x="88" y="28">drát</text><text class="ikona-popisek" x="88" y="60">lanko</text>',
    'izolepa': '<path d="M44 62 H106 L102 65 L106 68 H44 Z" fill="#1B2B4B"/>'
        '<circle cx="44" cy="40" r="27" fill="#1B2B4B"/><circle cx="44" cy="40" r="14" style="fill:var(--paper)" stroke="#C8CDD3" stroke-width="4"/>',
    'bryle': '<path d="M14 38 H4 M106 38 H116" stroke="#1B2B4B" stroke-width="4" stroke-linecap="round"/>'
        + ''.join(f'<rect x="{x}" y="22" width="44" height="32" rx="13" fill="#D6ECF5" stroke="#1B2B4B" stroke-width="3.5"/>'
                  f'<path d="M{x + 9} 30 L{x + 17} 30" stroke="#fff" stroke-width="3" stroke-linecap="round"/>' for x in (12, 64))
        + '<path d="M56 34 Q60 29 64 34" fill="none" stroke="#1B2B4B" stroke-width="3.5"/>',
}


def ikona(jmeno):
    return f'<svg class="ikona" viewBox="0 0 120 80" aria-hidden="true">{IKONY[jmeno]}</svg>'


# --- vibrobot z kartáče ---
DREVO = 'fill="#C9955A" stroke="#8C6234" stroke-width="1.5"'
STETINA = '#4A3B2A'
POCINOVANE = 'fill="#C3CAD3" stroke="#7D8794" stroke-width="1.2"'
EXCENTR = '#13A39A'


def kryt_bok(x, y, w, h):
    """Zavřený černý kryt na baterie z boku, nahoře u pravého konce posuvný vypínač."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{CERNA}"/>'
            f'<line x1="{x + 2}" y1="{y + 7}" x2="{x + w - 2}" y2="{y + 7}" stroke="#3A4049" stroke-width="1.2"/>'
            f'<rect x="{x + w - 18}" y="{y - 4}" width="10" height="5" rx="1" fill="{KOLEBKA}"/>')
def kryt_shora(x, y, w, h):
    """Zavřený černý kryt na baterie shora, u pravého konce posuvný vypínač ON/OFF."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{CERNA}"/>'
            f'<rect x="{x + 5}" y="{y + 5}" width="{w - 10}" height="{h - 10}" rx="3" fill="none" stroke="#3A4049" stroke-width="1.2"/>'
            f'<rect x="{x + w - 26}" y="{y + 10}" width="12" height="22" rx="2" fill="#15181D"/>'
            f'<rect x="{x + w - 24}" y="{y + 12}" width="8" height="9" rx="1" fill="{KOLEBKA}"/>'
            f'<text x="{x + w - 30}" y="{y + 18}" text-anchor="end" font-size="6" fill="#8A939F">ON</text>'
            f'<text x="{x + w - 30}" y="{y + 30}" text-anchor="end" font-size="6" fill="#8A939F">OFF</text>'
            f'<text x="{x + (w - 30) / 2}" y="{y + h / 2 + 4}" text-anchor="middle" font-size="11" font-weight="700" fill="#B7C0CB">2× AA</text>')


def motor_bok(x, y, w=44, h=28):
    """Motorek z boku: zadní víčko s vývody vlevo v x, plechové tělo, vpravo ložisko a hřídel."""
    return (f'<rect x="{x - 5}" y="{y + 6}" width="5" height="3" fill="#9AA6B8"/>'
            f'<rect x="{x - 5}" y="{y + h - 9}" width="5" height="3" fill="#9AA6B8"/>'
            f'<rect x="{x}" y="{y + 4}" width="8" height="{h - 8}" rx="2" fill="#5B6577"/>'
            f'<rect x="{x + 6}" y="{y}" width="{w}" height="{h}" rx="6" {POCINOVANE}/>'
            f'<rect x="{x + 6 + w}" y="{y + h / 2 - 5}" width="4" height="10" fill="#7D8794"/>')


vibrobot = (
    '<line class="ground" x1="20" y1="179" x2="320" y2="179"/>'
    # štětiny skloněné konci dozadu (doprava), robot jede dopředu (doleva)
    + ''.join(f'<line x1="{x}" y1="150" x2="{x + 9}" y2="178" stroke="{STETINA}" stroke-width="2" stroke-linecap="round"/>'
              for x in range(48, 284, 6))
    + f'<rect x="40" y="128" width="250" height="22" rx="6" {DREVO}/>'
    # kryt na baterie s posuvným vypínačem nahoře, dráty vedou z čela přímo k motorku
    + kabel('M156 113 C174 113 180 92 195 92', '#E0402B', 3) + kabel('M156 121 C178 121 182 104 195 104', CERNA, 3)
    + kryt_bok(56, 100, 100, 28)
    # podložka a motorek, excentr se šroubkem končí před okrajem kartáče
    + '<rect x="204" y="112" width="48" height="16" rx="2" fill="#D9B98C" stroke="#9C7442" stroke-width="1.2"/>'
    + motor_bok(200, 84)
    + '<line x1="254" y1="98" x2="266" y2="98" stroke="#7D8794" stroke-width="2.5"/>'
    # kolečko excentru na konci hřídele, náboj k motorku, šroubek hlavou ven
    + f'<rect x="257" y="93" width="11" height="10" rx="1" fill="{EXCENTR}"/><rect x="262" y="83" width="6" height="30" rx="2" fill="{EXCENTR}"/>'
    + '<rect x="258" y="86" width="10" height="4" fill="#9AA3AE"/><rect x="268" y="83" width="4" height="10" rx="1" fill="#7D8794"/>'
    # oko a tykadlo z chlupatého drátku
    + '<path d="M62 100 C54 88 38 86 34 72 C32 64 42 62 42 70" fill="none" stroke="#E8487A" stroke-width="3.5" stroke-linecap="round"/>'
    + '<circle cx="50" cy="120" r="8" fill="#fff" stroke="#1B2B4B" stroke-width="1.5"/><circle cx="47" cy="122" r="3.5" fill="#1B2B4B"/>'
    + '<line x1="110" y1="50" x2="44" y2="50" stroke="#1B2B4B" stroke-width="2" marker-end="url(#sip{n})"/>'
    + '<text class="lbl" x="116" y="54">jede tam</text>'
    + note(143, 96, 128, 78, 'vypínač', 'end') + note(226, 84, 214, 64, 'motorek', 'end')
    + '<text x="100" y="118" text-anchor="middle" font-size="10" font-weight="700" fill="#B7C0CB">2× AA</text>'
    + note(272, 82, 300, 56, 'excentr') + '<text class="lbl" x="304" y="74">se šroubkem</text>'
    + note(252, 122, 300, 140, 'podložka')
    + '<text class="lbl" x="150" y="193" text-anchor="middle">štětiny skloněné dozadu</text>'
)

# Excentr zepředu, měřítko 3 px na 1 mm: motor 20 × 15 mm, kolečko 18 mm, otvory pro šroubky 6 mm od osy.
# Šroubek je v otvoru M3 vpravo nahoře, jeho hlava sahá asi 9,5 mm od osy.
OSA_X, OSA_Y = 130, 110
OTVORY = [1.9, 2.3, 2.7, 3.2, 3.6]
def _otvor(i):
    a = math.radians(-45 + 72 * (i - 2))
    return OSA_X + 18 * math.cos(a), OSA_Y + 18 * math.sin(a)
sroub_x, sroub_y = _otvor(2)
excentr_zepredu = (
    '<line class="ground" x1="20" y1="195" x2="240" y2="195"/>'
    + ''.join(f'<line x1="{x}" y1="172" x2="{x}" y2="194" stroke="{STETINA}" stroke-width="2" stroke-linecap="round"/>'
              for x in range(46, 218, 6))
    + f'<rect x="40" y="150" width="180" height="22" rx="5" {DREVO}/><text class="hint" x="50" y="165">kartáč</text>'
    + '<rect x="100" y="132" width="60" height="18" rx="2" fill="#D9B98C" stroke="#9C7442" stroke-width="1.2"/>'
    + f'<path d="M108 87 H152 A30 30 0 0 1 152 132 H108 A30 30 0 0 1 108 87 Z" {POCINOVANE}/>'
    + f'<circle cx="{OSA_X}" cy="{OSA_Y}" r="27" fill="{EXCENTR}" stroke="#0E7A73" stroke-width="1.2"/>'
    + ''.join(f'<circle cx="{_otvor(i)[0]:.1f}" cy="{_otvor(i)[1]:.1f}" r="{d * 1.5:.1f}" fill="#0B5E58"/>'
              for i, d in enumerate(OTVORY) if i != 2)
    + f'<circle cx="{OSA_X}" cy="{OSA_Y}" r="9" fill="#17B5AB" stroke="#0E7A73" stroke-width="1"/>'
    + f'<circle cx="{sroub_x:.1f}" cy="{sroub_y:.1f}" r="8" fill="#9AA3AE" stroke="#5B6577" stroke-width="1.2"/>'
    + f'<path d="M{sroub_x - 4:.1f} {sroub_y:.1f} h8 M{sroub_x:.1f} {sroub_y - 4:.1f} v8" stroke="#5B6577" stroke-width="1.6"/>'
    + f'<circle cx="{OSA_X}" cy="{OSA_Y}" r="3" fill="#1B2B4B"/>'
    # osa musí být výš nad kartáčem, než kam dosáhne kolečko se šroubkem
    + f'<line x1="{OSA_X}" y1="{OSA_Y}" x2="204" y2="{OSA_Y}" stroke="#4A5875" stroke-width="1" stroke-dasharray="3 3"/>'
    + f'<g class="dim"><line x1="200" y1="{OSA_Y}" x2="200" y2="150"/><line x1="195" y1="{OSA_Y}" x2="205" y2="{OSA_Y}"/><line x1="195" y1="150" x2="205" y2="150"/></g>'
    + '<text class="lbl" x="210" y="127">osa aspoň</text><text class="lbl" x="210" y="141">11 mm nad kartáčem</text>'
    + note(sroub_x, sroub_y, 178, 64, 'šroubek je závaží', odstup=10)
    + note(OSA_X - 19.1, OSA_Y - 19.1, 80, 64, 'kolečko excentru', 'middle')
    + note(160, 144, 238, 172, 'podložka')
)

NAKRESY.update({
 'vibrobot': svg(31, vibrobot,
    'Hotový vibrobot z boku: na kartáči je kryt na baterie s vypínačem a na podložce motorek. Kolečko excentru se šroubkem se točí nad kartáčem a nepřečnívá přes jeho okraj.',
    '0 30 360 172'),
 'vibrobot-excentr': svg(32, excentr_zepredu,
    'Pohled zepředu na hřídel: kolečko excentru má po obvodu otvory pro různé šroubky. Podložka zvedne motorek tak, aby kolečko ani šroubek nikdy neškrtly o kartáč.',
    '0 50 340 152'),
 'vibrobot-zapojeni': svg(33,
    kryt_shora(20, 52, 150, 76)
    + motor_bok(244, 58, 60, 44)
    + '<line x1="314" y1="80" x2="330" y2="80" stroke="#7D8794" stroke-width="2.5"/>'
    + kabel('M170 100 C204 100 214 65 239 65', '#E0402B', 3.5) + kabel('M170 112 C208 112 220 95 239 95', CERNA, 3.5)
    + spoj(239, 65) + spoj(239, 95)
    + note(150, 61, 164, 36, 'vypínač', 'start', odstup=3) + note(282, 58, 282, 40, 'motorek', 'middle')
    + '<text class="hint" x="95" y="148" text-anchor="middle">kryt na baterie</text>'
    + '<text class="hint" x="282" y="124" text-anchor="middle">vývody motorku</text>'
    + '<text class="hint" x="282" y="137" text-anchor="middle">lze prohodit</text>',
    'Zapojení: kryt na baterie má vypínač i dráty. Červený drát připájejte k jednomu vývodu motorku, černý k druhému. Tečky jsou pájené spoje, jsou jen dva.',
    '0 20 340 136'),
})


# --- hlavolam: LED s odporem vedle bzučáku (rozšíření), bzučák nožkami dolů ---
def odpor_svisle(x, y1, y2, pruhy=('#8B4A1C', '#1B1B1B', '#8B4A1C')):
    """Odpor nastojato, tělo mezi y1 a y2, barevné proužky odshora; poslední zlatý."""
    p = ''.join(f'<rect x="{x - 6}" y="{y1 + 5 + 6 * i}" width="12" height="3" fill="{b}"/>' for i, b in enumerate(pruhy))
    return (f'<rect x="{x - 6}" y="{y1}" width="12" height="{y2 - y1}" rx="5" fill="#E8D3A8" stroke="#A88B5A" stroke-width="1"/>'
            + p + f'<rect x="{x - 6}" y="{y2 - 9}" width="12" height="3" fill="#C9A23A"/>')


NAKRESY['hlavolam-led'] = svg(34,
    '<rect x="115" y="20" width="40" height="26" rx="4" fill="#1B2B4B"/><text x="145" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">+</text>'
    + '<line x1="125" y1="46" x2="125" y2="80" stroke="#9AA6B8" stroke-width="2.5"/><line x1="145" y1="46" x2="145" y2="90" stroke="#9AA6B8" stroke-width="2.5"/>'
    # lanka, která už jsou zapájená z minula
    + kabel('M125 80 C100 80 80 70 44 70', '#E0402B', 3.5) + '<text class="lbl" x="44" y="62">k dráze</text>'
    + kabel('M145 90 C175 90 200 70 256 70', '#E0402B', 3.5) + '<text class="lbl" x="256" y="62" text-anchor="end">od vypínače</text>'
    # nové: odpor na plusovou nožku, LED hlavičkou dolů; plusová nožka LED je viditelně delší
    + '<path d="M145 90 V94 Q145 99 150 99 H167 Q172 99 172 104 V106 M172 134 V139 Q172 144 167 144 H145" fill="none" stroke="#9AA6B8" stroke-width="2"/>'
    + odpor_svisle(172, 106, 134)
    + '<line x1="145" y1="144" x2="145" y2="180" stroke="#9AA6B8" stroke-width="2.5"/>'
    + '<line x1="129" y1="158" x2="129" y2="180" stroke="#9AA6B8" stroke-width="2.5"/>'
    + kabel('M125 80 C125 110 129 130 129 158', '#1B2B4B', 3)
    # LED: okraj je na mínusové straně (vlevo) zkosený, plusová strana přečnívá
    + '<path d="M126 180 H152 V186 H126 Z" fill="#B8331F"/>'
    + '<path d="M126 186 V200 A11 11 0 0 0 148 200 V186 Z" fill="#E0402B"/><ellipse cx="132" cy="197" rx="2.5" ry="5" fill="#fff" fill-opacity=".5"/>'
    + '<line x1="152" y1="180" x2="152" y2="186" stroke="#8E2615" stroke-width="1"/>'
    + spoj(125, 80) + spoj(145, 90) + spoj(129, 158, 4) + spoj(145, 144, 4)
    + note(155, 30, 186, 30, 'bzučák')
    + note(178, 120, 200, 120, 'odpor 100 Ω')
    + note(145, 162, 186, 158, 'delší nožka: plus', odstup=4)
    + note(129, 170, 100, 160, 'kratší nožka', 'end', odstup=4) + '<text class="lbl" x="96" y="180" text-anchor="end">mínus</text>'
    + note(126, 183, 100, 200, 'zkosení: mínus', 'end')
    + note(150, 204, 186, 204, 'LED')
    # LED zblízka, před připájením: hlavičkou nahoru, delší nožka plus, zkosení na straně mínusu
    + '<rect x="334" y="22" width="126" height="196" rx="10" fill="none" stroke="#C9D2DE" stroke-dasharray="4 4"/>'
    + '<text class="lbl" x="397" y="42" text-anchor="middle">LED zblízka</text>'
    + '<path d="M384 112 V82 A17 17 0 0 1 418 82 V112 Z" fill="#E0402B"/><ellipse cx="392" cy="86" rx="3.5" ry="9" fill="#fff" fill-opacity=".5"/>'
    + '<path d="M384 112 H426 V120 H384 Z" fill="#B8331F"/>'
    + '<line x1="392" y1="120" x2="392" y2="160" stroke="#9AA6B8" stroke-width="3"/>'
    + '<line x1="410" y1="120" x2="410" y2="194" stroke="#9AA6B8" stroke-width="3"/>'
    + '<text x="392" y="180" text-anchor="middle" font-size="22" font-weight="700" fill="#1B2B4B">−</text>'
    + '<text x="410" y="213" text-anchor="middle" font-size="20" font-weight="700" fill="#E0402B">+</text>'
    + '<text class="lbl" x="386" y="148" text-anchor="end">kratší</text>'
    + '<text class="lbl" x="416" y="172">delší</text>'
    + note(384, 115, 366, 98, 'zkosení', 'end'),
    'LED s odporem vedle bzučáku: odpor na delší (plusovou) nožku bzučáku, na něj delší nožka LED. Kratší nožka LED, na jejíž straně má LED zkosený okraj, se připojí kouskem lanka na kratší nožku bzučáku. Tečky jsou pájené spoje.',
    '0 8 470 214')


# --- hotový hlavolam s pamětí: relé na nožkách bzučáku, napájení 2× AA + 1× AA ---
draha_rele = ('M60 170 V128 C60 98 90 88 108 102 C126 116 124 134 146 132 C170 130 170 92 196 92 '
              'C222 92 220 124 244 120 C270 116 272 92 300 92 C326 92 322 126 346 120 C372 114 380 110 380 128 V170')
RELE = '#2F5FC0'
hlavolam_rele = (
    f'<rect x="30" y="170" width="380" height="16" rx="3" {KAR}/>'
    + '<text class="hint" x="402" y="181" text-anchor="end">prkénko</text>'
    # baterie: kryt na 1× AA a kryt na 2× AA za sebou, krátké lanko spojí mínus dvojky s plusem jedničky
    + '<rect x="72" y="152" width="34" height="18" rx="3" fill="#3B4A63"/><rect x="106" y="157" width="3" height="8" fill="#3B4A63"/>'
    + '<text x="89" y="165" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">1× AA</text>'
    + '<rect x="122" y="150" width="56" height="20" rx="3" fill="#3B4A63"/><rect x="178" y="155" width="4" height="10" fill="#3B4A63"/>'
    + '<text x="150" y="164" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">2× AA</text>'
    + kabel('M109 161 C114 161 116 160 122 160', MODRA, 3)
    + vypinac_bok(194, 156)
    + '<rect x="232" y="152" width="22" height="18" rx="3" fill="#1B2B4B"/><text x="238" y="165" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">+</text>'
    # relé s diodou navrchu, proužek diody k plusu (k bzučáku)
    + f'<rect x="282" y="144" width="38" height="26" rx="3" fill="{RELE}"/>'
    + '<text x="301" y="161" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">relé</text>'
    + '<line x1="289" y1="144" x2="289" y2="139" stroke="#9AA6B8" stroke-width="1.5"/><line x1="313" y1="144" x2="313" y2="139" stroke="#9AA6B8" stroke-width="1.5"/>'
    + '<rect x="292" y="135" width="18" height="7" rx="2" fill="#1B1B1B"/><rect x="294" y="135" width="3" height="7" fill="#C9D2DE"/>'
    + '<line x1="289" y1="139" x2="292" y2="139" stroke="#9AA6B8" stroke-width="1.5"/><line x1="310" y1="139" x2="313" y2="139" stroke="#9AA6B8" stroke-width="1.5"/>'
    + med(draha_rele) + izolepa(55, 128, 10, 28) + izolepa(375, 128, 10, 28)
    # plus: držák → vypínač → bzučák; bzučák → cívka relé; relé (COM) → dráha
    + kabel('M182 160 C188 160 190 164 194 164', '#E0402B', 3)
    + kabel('M216 164 C222 164 226 166 232 166', '#E0402B', 3)
    + kabel('M254 158 C266 158 270 154 282 154', '#E0402B', 3)
    + kabel('M254 166 C266 166 270 164 282 164', '#E0402B', 3)
    + kabel('M320 164 C344 164 360 165 376 165', '#E0402B', 3) + spoj(379, 165, 3.5)
    # mínus: kontakt relé (NO) po prkénku k mínusu baterie, odtud dlouhé lanko k očku
    + kabel('M320 168 C330 174 324 177 310 177 H82 C74 177 70 173 72 166', MODRA, 3)
    + f'<ellipse cx="196" cy="92" rx="5" ry="13" fill="none" stroke="{MED_TMAVA}" stroke-width="3"/>'
    + med('M196 80 L200 30', 3) + izolepa(195, 30, 10, 34)
    + kabel('M200 30 C204 6 120 4 60 40 C20 64 30 150 72 160', MODRA, 3)
    + note(55, 140, 14, 120, 'start', 'end') + note(385, 140, 412, 120, 'cíl', 'end')
    + note(119, 108, 124, 62, 'dráha', 'middle', odstup=5) + note(205, 46, 240, 34, 'očko s rukojetí')
    + note(243, 151, 252, 128, 'bzučák', 'middle')
    + note(301, 134, 330, 112, 'dioda')
    + note(205, 170, 205, 200, 'vypínač', 'middle')
    + note(262, 180, 250, 198, 'lanko od relé k mínusu')
)
NAKRESY['hlavolam-rele-sestava'] = svg(35, hlavolam_rele,
    'Hotový hlavolam s pamětí. Za kryt na 2× AA je zapojený kryt na 1× AA, dohromady 4,5 V. Relé má cívku připojenou na obě nožky bzučáku, dioda je přes cívku proužkem k plusu. Kontakt relé vede od dráhy po prkénku k mínusu baterie, tedy vedle očka.',
    '-16 0 436 216')


# --- svítící ozdoba: LED na knoflíkové baterii, LED k boxu CR2032, hotová ozdoba ---
CERVENA = '#E0402B'
ORANZOVA = '#F08A24'
NOZKA = 'stroke="#9AA6B8" stroke-width="3" stroke-linecap="round"'
def paprsky(cx, cy, r1, r2, uhly):
    """Krátké žluté paprsky kolem svítící LED."""
    return ''.join(f'<line x1="{cx + r1 * math.cos(math.radians(u)):.1f}" y1="{cy + r1 * math.sin(math.radians(u)):.1f}" '
                   f'x2="{cx + r2 * math.cos(math.radians(u)):.1f}" y2="{cy + r2 * math.sin(math.radians(u)):.1f}" '
                   'stroke="#E9B425" stroke-width="3" stroke-linecap="round"/>' for u in uhly)
def hvezda(cx, cy, R, r):
    body = ' '.join(f'{cx + (R if i % 2 == 0 else r) * math.sin(i * math.pi / 5):.1f},{cy - (R if i % 2 == 0 else r) * math.cos(i * math.pi / 5):.1f}'
                    for i in range(10))
    return f'<polygon points="{body}" {KAR} stroke-linejoin="round"/>'

NAKRESY['led-knoflik'] = svg(36,
    # LED hlavičkou nahoru, zkosení vlevo (mínus), plusová strana okraje přečnívá vpravo
    paprsky(168, 62, 24, 34, (-160, -125, -90, -55, -20))
    + '<path d="M151 92 V62 A17 17 0 0 1 185 62 V92 Z" fill="#E0402B"/><ellipse cx="159" cy="66" rx="3.5" ry="9" fill="#fff" fill-opacity=".5"/>'
    + '<path d="M151 92 H193 V100 H151 Z" fill="#B8331F"/>'
    + f'<line x1="158" y1="100" x2="158" y2="166" {NOZKA}/><line x1="178" y1="100" x2="178" y2="202" {NOZKA}/>'
    # knoflíková baterie z boku: vpravo rovná strana plus, vlevo menší vystouplý mínus
    + f'<rect x="160" y="128" width="3.5" height="54" fill="#A9B2BE" stroke="#7D8794" stroke-width="1"/>'
    + f'<rect x="163.5" y="120" width="13" height="70" rx="2" fill="#C3CAD3" stroke="#7D8794" stroke-width="1"/>'
    + '<text x="195" y="133" font-size="16" font-weight="700" fill="#E0402B">+</text>'
    + '<text x="143" y="186" font-size="18" font-weight="700" fill="#1B2B4B">−</text>'
    + note(180, 196, 214, 196, 'delší nožka: plus')
    + '<text class="hint" x="218" y="212">ke straně s nápisem</text>'
    + note(156, 158, 128, 150, 'kratší nožka: mínus', 'end')
    + note(150, 70, 126, 58, 'LED', 'end')
    + note(176, 126, 214, 112, 'knoflíková baterie')
    + '<text class="hint" x="218" y="128">z boku</text>',
    'LED na knoflíkové baterii: delší nožka (plus) se přiloží na stranu baterie s nápisem a značkou +, kratší nožka na druhou stranu. Obráceně LED nesvítí.',
    '0 20 340 200')

NAKRESY['ozdoba-zapojeni'] = svg(37,
    # box CR2032 shora s posuvným vypínačem na horní hraně
    '<rect x="20" y="62" width="92" height="76" rx="8" fill="#23272E"/>'
    + '<circle cx="66" cy="100" r="25" fill="none" stroke="#4A515C" stroke-width="2"/>'
    + '<text x="66" y="104" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">CR2032</text>'
    + '<rect x="54" y="54" width="22" height="9" rx="2" fill="#4A515C"/><rect x="58" y="51" width="8" height="6" rx="1" fill="#9AA6B8"/>'
    # vodiče z boxu k nožkám LED
    + kabel('M112 80 C160 80 180 90 220 90', CERVENA, 3.5) + kabel('M112 120 C170 120 210 110 260 110', CERNA, 3.5)
    # LED naležato, hlavičkou doprava: zkosení dole (mínus), plusová strana okraje přečnívá nahoru
    + f'<line x1="226" y1="90" x2="300" y2="90" {NOZKA}/><line x1="266" y1="110" x2="300" y2="110" {NOZKA}/>'
    + '<path d="M300 75 H308 V117 H300 Z" fill="#B8331F"/>'
    + '<path d="M308 83 H322 A17 17 0 0 1 322 117 H308 Z" fill="#E0402B"/><ellipse cx="326" cy="91" rx="9" ry="3.5" fill="#fff" fill-opacity=".5"/>'
    + spoj(224, 90) + spoj(264, 110)
    + note(65, 51, 65, 34, 'vypínač', 'middle')
    + '<text class="hint" x="140" y="70">červený: plus</text><text class="hint" x="140" y="136">černý: mínus</text>'
    + note(262, 88, 262, 60, 'delší nožka', 'middle')
    + note(284, 112, 284, 140, 'kratší nožka', 'middle')
    + note(304, 72, 330, 52, 'okraj přečnívá na straně plusu')
    + note(341, 100, 360, 100, 'LED')
    + note(66, 138, 66, 160, 'box s knoflíkovou baterií', 'middle'),
    'Zapojení ozdoby: červený vodič z boxu (plus) k delší nožce LED, černý (mínus) ke kratší. Tečky jsou pájené spoje, každý se pak omotá izolepou, aby se nedotkly.',
    '0 20 400 160')

ozdoba = (
    # zepředu: hvězda, uprostřed svítící LED v kapce lepidla, nahoře provázek
    hvezda(110, 128, 82, 34)
    + kabel('M110 62 C96 40 96 22 110 18 C124 22 124 40 110 62', '#B8331F', 2)
    + '<circle cx="110" cy="62" r="3" fill="#fff" stroke="#9C7442" stroke-width="1"/>'
    + '<circle cx="80" cy="150" r="5" fill="#E8487A"/><circle cx="140" cy="150" r="5" fill="#13A39A"/><circle cx="110" cy="96" r="4" fill="#2F6FE0"/>'
    + paprsky(110, 128, 19, 29, range(-150, 210, 60))
    + '<ellipse cx="110" cy="128" rx="14" ry="13" fill="#EEF5FA" fill-opacity=".8" stroke="#93A9BF" stroke-width="1.1"/>'
    + '<circle cx="110" cy="128" r="8" fill="#E0402B"/><circle cx="107" cy="125" r="2.5" fill="#fff" fill-opacity=".6"/>'
    + note(124, 133, 180, 196, 'LED s kapkou lepidla', odstup=4)
    + note(118, 30, 150, 22, 'provázek')
    + '<text class="lbl" x="110" y="226" text-anchor="middle">zepředu</text>'
    # zezadu: hvězda, nožky LED otvorem, box přilepený tavnou pistolí
    + hvezda(330, 128, 82, 34)
    + kabel('M330 62 C316 40 316 22 330 18 C344 22 344 40 330 62', '#B8331F', 2)
    + '<circle cx="330" cy="62" r="3" fill="#fff" stroke="#9C7442" stroke-width="1"/>'
    + glue(312, 140, 348, 170)
    + '<rect x="312" y="140" width="36" height="30" rx="4" fill="#23272E"/>'
    + '<rect x="324" y="169" width="12" height="6" rx="1" fill="#4A515C"/>'
    + '<circle cx="330" cy="112" r="9" fill="#B8331F"/>'
    + kabel('M333 113 C346 116 346 126 340 140', CERVENA, 2.5) + kabel('M327 113 C314 116 314 126 320 140', CERNA, 2.5)
    + izolepa(337, 117, 9, 8) + izolepa(314, 117, 9, 8)
    + note(352, 152, 392, 156, 'box přilepený', odstup=4) + '<text class="lbl" x="396" y="174">tavnou pistolí</text>'
    + note(337, 176, 372, 202, 'vypínač')
    + note(339, 108, 378, 78, 'LED zezadu')
    + '<text class="lbl" x="330" y="226" text-anchor="middle">zezadu</text>'
)
NAKRESY['ozdoba'] = svg(38, ozdoba,
    'Hotová ozdoba. Zepředu svítí LED prostrčená otvorem v kartonu, kapka tavného lepidla rozptýlí světlo. Zezadu je přilepený box s baterií, spoje jsou omotané izolepou.',
    '0 8 470 228')


# --- hlavolam s pamětí: zapojení s relé zespodu, součástky jak vypadají ---
def drzak(x, y, w, h, text):
    """Kryt na tužkové baterie shora, vývody vpravo."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#3B4A63"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + 4}" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">{text}</text>')
def bzucak(x, y):
    """Bzučák z boku, plusová (delší) nožka vlevo v x + 10, mínusová v x + 30; tělo 40 × 26 od (x, y)."""
    return (f'<line x1="{x + 10}" y1="{y + 26}" x2="{x + 10}" y2="{y + 66}" {NOZKA}/>'
            f'<line x1="{x + 30}" y1="{y + 26}" x2="{x + 30}" y2="{y + 60}" {NOZKA}/>'
            f'<rect x="{x}" y="{y}" width="40" height="26" rx="4" fill="#1B2B4B"/>'
            f'<text x="{x + 10}" y="{y + 18}" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">+</text>')
def dioda(x1, x2, y):
    """Dioda naležato, černé tělo, šedý proužek u levého konce (x1)."""
    return (f'<rect x="{x1}" y="{y - 5}" width="{x2 - x1}" height="10" rx="3" fill="#1B1B1B"/>'
            f'<rect x="{x1 + 3}" y="{y - 5}" width="4" height="10" fill="#C9D2DE"/>')

# relé SRD-05VDC zespodu: COM u kraje, vedle něj dva vývody cívky, na druhém konci NO a NC
RX, RY = 291, 110
PIN = {'com': (345, 120), 'c1': (303, 134), 'c2': (387, 134), 'no': (303, 219), 'nc': (387, 219)}
rele_zespodu = (
    f'<rect x="{RX}" y="{RY}" width="108" height="133" rx="5" fill="{RELE}"/>'
    f'<rect x="{RX + 5}" y="{RY + 5}" width="98" height="123" rx="3" fill="#2A2F38"/>'
    + ''.join(f'<rect x="{x - 4}" y="{y - 2}" width="8" height="4" fill="#C3CAD3"/>' for x, y in PIN.values())
)
hlavolam_rele_zapojeni = (
    drzak(20, 40, 90, 40, '2× AA') + drzak(20, 110, 50, 26, '1× AA')
    + vypinac_bok(140, 46) + bzucak(200, 150) + rele_zespodu
    # baterie za sebou: mínus krytu 2× AA na plus krytu 1× AA
    + kabel('M110 70 C134 70 126 116 70 116', MODRA, 3)
    + kabel('M110 50 C124 50 128 54 140 54', CERVENA, 3)
    # za vypínačem: lanko k dráze a lanko na COM
    + kabel('M162 54 C196 54 206 40 240 40 H440', CERVENA, 3)
    + kabel('M162 54 C240 60 345 62 345 120', CERVENA, 3)
    # mínus krytu 1× AA na levý vývod cívky a z něj na kratší nožku bzučáku
    + kabel('M70 130 C140 112 250 124 303 134', MODRA, 3)
    + kabel('M303 134 C272 150 236 170 230 210', MODRA, 3)
    # pravý vývod cívky spojený s pravým NO; odtud na delší nožku bzučáku, kde je i lanko od očka
    + kabel('M387 134 H405 Q415 134 415 144 V209 Q415 219 405 219 H387', ORANZOVA, 3)
    + kabel('M387 219 C387 262 360 264 300 264 H232 C216 264 210 240 210 216', ORANZOVA, 3)
    + kabel('M210 216 C196 252 90 252 40 252', ORANZOVA, 3)
    # dioda přímo na vývodech cívky, proužek k plusu (vpravo)
    + '<path d="M303 134 L325 180 M365 180 L387 134" fill="none" stroke="#9AA6B8" stroke-width="2"/>'
    + '<rect x="325" y="175" width="40" height="10" rx="3" fill="#1B1B1B"/><rect x="355" y="175" width="4" height="10" fill="#C9D2DE"/>'
    + ''.join(spoj(x, y, 3.5) for x, y in ((110, 50), (110, 70), (70, 116), (70, 130), (162, 54), (210, 216), (230, 210)))
    + ''.join(spoj(*PIN[k], 3.5) for k in ('com', 'c1', 'c2', 'nc'))
    + '<text class="lbl" x="303" y="104" text-anchor="middle">cívka</text><text class="lbl" x="392" y="104" text-anchor="middle">cívka</text>'
    + '<text x="352" y="126" font-size="10" font-weight="700" fill="#fff">COM</text>'
    + '<text x="303" y="238" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">NO</text>'
    + '<text x="387" y="238" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">NO</text>'
    + '<text class="hint" x="303" y="256" text-anchor="middle">stačí jeden NO</text>'
    + note(366, 186, 424, 196, 'dioda', odstup=3) + '<text class="hint" x="428" y="212">proužek k plusu</text>'
    + note(151, 61, 151, 82, 'vypínač', 'middle') + note(199, 160, 178, 150, 'bzučák', 'end')
    + '<text class="lbl" x="444" y="44">k dráze</text><text class="lbl" x="36" y="268">k očku</text>'
)
NAKRESY['hlavolam-rele-zapojeni'] = svg(39, hlavolam_rele_zapojeni,
    'Zapojení s relé podle schématu, relé je nakreslené zespodu. Za vypínačem vede lanko k dráze a lanko na COM. Lanko od očka, jeden vývod NO a jeden vývod cívky jsou na delší nožce bzučáku. Kratší nožka bzučáku a druhý vývod cívky vedou k mínusu krytu na 1× AA. Dioda je připájená přímo na vývody cívky, proužkem k plusu.',
    '0 14 520 270')


# --- hlavolam s pamětí z tranzistorů: modul od vedoucího, BC557 + BC547 a čtyři odpory ---
R10K = ('#8B4A1C', '#1B1B1B', '#F08A24')
R4K7 = ('#E9B425', '#7B3FB0', '#E0402B')
def odpor_vodorovne(x1, x2, y, pruhy):
    p = ''.join(f'<rect x="{x1 + 5 + 6 * i}" y="{y - 6}" width="3" height="12" fill="{b}"/>' for i, b in enumerate(pruhy))
    return (f'<rect x="{x1}" y="{y - 6}" width="{x2 - x1}" height="12" rx="5" fill="#E8D3A8" stroke="#A88B5A" stroke-width="1"/>'
            + p + f'<rect x="{x2 - 9}" y="{y - 6}" width="3" height="12" fill="#C9A23A"/>')
def to92(x, y, nozky_vpravo, nazev):
    """Tranzistor TO-92 plochou stranou k nám, otočený nožkami do strany; tělo 30 × 40 od (x, y)."""
    # zaoblená strana je odvrácená od nožek, rovná strana je u nožek
    d = (f'M{x + 30} {y} H{x + 10} Q{x} {y} {x} {y + 10} V{y + 30} Q{x} {y + 40} {x + 10} {y + 40} H{x + 30} Z' if nozky_vpravo
         else f'M{x} {y} H{x + 20} Q{x + 30} {y} {x + 30} {y + 10} V{y + 30} Q{x + 30} {y + 40} {x + 20} {y + 40} H{x} Z')
    return (f'<path d="{d}" fill="#23272E"/>'
            f'<text transform="translate({x + 18} {y + 20}) rotate(-90)" text-anchor="middle" font-size="9" font-weight="700" fill="#B7C0CB">{nazev}</text>')
def drat(d):
    return f'<path d="{d}" fill="none" stroke="#9AA6B8" stroke-width="2.5" stroke-linejoin="round"/>'

modul = (
    # PNP vlevo, nožky doprava: shora E, B, C
    to92(50, 80, True, 'BC557')
    + drat('M80 92 L110 60 H162') + drat('M80 100 H162') + drat('M80 108 L110 140 H162')
    # NPN vpravo, nožky doleva: shora C, B, E
    + to92(340, 120, False, 'BC547')
    + drat('M340 132 L310 100 H300') + drat('M340 140 H300') + drat('M340 148 L310 180 H300')
    # odpory: 10k mezi E a B PNP, 4k7 z B PNP do X, 4k7 z C PNP do B NPN, 10k mezi B a E NPN
    + drat('M162 60 V100') + odpor_svisle(162, 66, 94, R10K)
    + drat('M162 100 H300') + odpor_vodorovne(196, 232, 100, R4K7)
    + drat('M162 140 H300') + odpor_vodorovne(196, 232, 140, R4K7)
    + drat('M300 140 V180') + odpor_svisle(300, 146, 174, R10K)
)
modul_spoje = (
    ''.join(spoj(x, y, 4) for x, y in ((162, 60), (162, 100), (162, 140), (300, 100), (300, 140), (300, 180)))
    + ''.join(f'<text class="hint" x="{x}" y="{y}" text-anchor="middle">{t}</text>' for x, y, t in
              ((124, 55, 'E'), (124, 95, 'B'), (124, 135, 'C'), (322, 95, 'C'), (322, 135, 'B'), (322, 175, 'E')))
    + '<text class="lbl" x="44" y="96" text-anchor="end">PNP</text><text class="hint" x="44" y="110" text-anchor="end">BC557</text>'
    + '<text class="lbl" x="376" y="136">NPN</text><text class="hint" x="376" y="150">BC547</text>'
    + '<text class="lbl" x="152" y="84" text-anchor="end">10 kΩ</text><text class="lbl" x="214" y="90" text-anchor="middle">4,7 kΩ</text>'
    + '<text class="lbl" x="214" y="162" text-anchor="middle">4,7 kΩ</text><text class="lbl" x="290" y="164" text-anchor="end">10 kΩ</text>'
)
# celé zapojení: obvod z minula (baterie, vypínač, bzučák, lanka k dráze a k očku) a modul posunutý o (60, 60)
hlavolam_tranzistory_zapojeni = (
    '<rect x="68" y="106" width="406" height="150" rx="8" fill="none" stroke="#9AA6B8" stroke-width="1.2" stroke-dasharray="5 4"/>'
    + '<g transform="translate(60 60)">' + modul + '</g>'
    + drzak(20, 30, 90, 40, '2× AA') + vypinac_bok(140, 36) + bzucak(300, 20)
    + kabel('M110 40 C124 40 128 44 140 44', CERVENA, 3)
    + kabel('M162 44 C230 44 270 92 310 86', CERVENA, 3)
    + kabel('M330 80 C340 70 350 50 380 50 H476', CERVENA, 3)
    + kabel('M110 60 C100 84 20 76 20 110 V290', MODRA, 3)
    # modul: + na delší nožku bzučáku, X na kratší, − na mínus baterií
    + kabel('M222 120 V110 C222 96 300 112 310 88', CERVENA, 3)
    + kabel('M360 160 V115 C360 95 335 98 330 82', ORANZOVA, 3)
    + kabel('M110 60 C130 62 120 100 60 100 Q40 100 40 120 V262 Q40 274 52 274 H348 Q360 274 360 262 V240', MODRA, 3)
    + '<g transform="translate(60 60)">' + modul_spoje + '</g>'
    + ''.join(spoj(x, y, 3.5) for x, y in ((110, 40), (110, 60), (162, 44), (310, 86), (330, 80)))
    + note(151, 51, 151, 72, 'vypínač', 'middle') + note(299, 33, 280, 28, 'bzučák', 'end')
    + '<text class="hint" x="78" y="250">modul od vedoucího</text>'
    + '<text class="lbl" x="480" y="54">k dráze</text><text class="lbl" x="22" y="306" text-anchor="middle">k očku</text>'
)
NAKRESY['hlavolam-tranzistory-zapojeni'] = svg(40, hlavolam_tranzistory_zapojeni,
    'Celé zapojení s modulem z tranzistorů. Obvod z minula zůstává: plus baterií přes vypínač na delší nožku bzučáku, z kratší nožky lanko k dráze a z mínusu baterií lanko k očku. Modul se připojí třemi lanky: + (červené) na delší nožku bzučáku, X (oranžové) na kratší nožku a − (modré) na mínus baterií. Tranzistory leží plochou stranou s nápisem nahoru. Odpory 10 kΩ mají proužky hnědý, černý, oranžový, odpory 4,7 kΩ žlutý, fialový, červený.',
    '0 10 540 305')

# schéma hlavolamu s modulem z tranzistorů, ve stejném stylu jako schéma s relé
def tranzistor_zn(cx, cy, baze_vlevo, pnp):
    """Schematická značka tranzistoru: báze z boku, kolektor a emitor vycházejí nahoru a dolů."""
    d = 1 if baze_vlevo else -1
    bx, lx = cx - 7 * d, cx + 7 * d
    e = ((lx, cy - 13), (bx, cy - 5)) if pnp else ((bx, cy + 5), (lx, cy + 13))  # šipka emitoru: od, k
    (ax, ay), (tx, ty) = e
    dx, dy = tx - ax, ty - ay
    delka = math.hypot(dx, dy)
    ux, uy = dx / delka, dy / delka
    kx, ky = ax + ux * delka * .85, ay + uy * delka * .85
    hrot = (f'{kx:.1f},{ky:.1f} {kx - 7 * ux - 3.5 * uy:.1f},{ky - 7 * uy + 3.5 * ux:.1f} '
            f'{kx - 7 * ux + 3.5 * uy:.1f},{ky - 7 * uy - 3.5 * ux:.1f}')
    return (f'<circle cx="{cx}" cy="{cy}" r="18" fill="#fff" stroke="#1B2B4B" stroke-width="2"/>'
            f'<line x1="{bx}" y1="{cy - 11}" x2="{bx}" y2="{cy + 11}" stroke="#1B2B4B" stroke-width="3.5"/>'
            f'<polyline points="{bx},{cy - 5} {lx},{cy - 13} {lx},{cy - 18}" fill="none" stroke="#1B2B4B" stroke-width="2"/>'
            f'<polyline points="{bx},{cy + 5} {lx},{cy + 13} {lx},{cy + 18}" fill="none" stroke="#1B2B4B" stroke-width="2"/>'
            f'<polygon points="{hrot}" fill="#1B2B4B"/>')
def odpor_zn(x, y1, y2):
    """Schematická značka odporu na svislém vodiči."""
    return f'<rect x="{x - 5}" y="{y1}" width="10" height="{y2 - y1}" fill="#fff" stroke="#1B2B4B" stroke-width="2.5"/>'

hlavolam_tranzistory = (
    # vypínač zapnutý, bzučák a pod ním očko ~ dráha
    vodic('30,95 30,30 150,30') + '<circle cx="55" cy="30" r="3" fill="#fff" stroke="#1B2B4B" stroke-width="1.5"/><circle cx="85" cy="30" r="3" fill="#fff" stroke="#1B2B4B" stroke-width="1.5"/>'
    + vodic('120,30 120,150') + vodic('120,180 120,210') + vodic('30,119 30,210 310,210')
    + '<rect x="111" y="55" width="18" height="30" rx="3" fill="#fff" stroke="#1B2B4B" stroke-width="2.5"/><text class="lbl" x="115" y="67" style="font-size:10px">+</text>'
    + f'<line x1="120" y1="180" x2="106" y2="153" stroke="{MED}" stroke-width="2.5" stroke-linecap="round"/>'
    + '<circle cx="120" cy="150" r="3" fill="#fff" stroke="#1B2B4B" stroke-width="1.5"/><circle cx="120" cy="180" r="3" fill="#fff" stroke="#1B2B4B" stroke-width="1.5"/>'
    # baterie: jen kryt na 2× AA
    + '<rect x="12" y="87" width="36" height="40" rx="5" fill="none" stroke="#9AA6B8" stroke-width="1.2" stroke-dasharray="3 3"/>'
    + '<g stroke="#1B2B4B" stroke-linecap="round">'
    + ''.join(f'<line x1="18" y1="{y}" x2="42" y2="{y}" stroke-width="2.5"/><line x1="24" y1="{y + 7}" x2="36" y2="{y + 7}" stroke-width="4"/>'
              for y in (95, 112)) + '</g>'
    + vodic('30,102 30,112') + '<text class="lbl" x="52" y="97">+</text>'
    + '<text class="lbl" x="7" y="111" text-anchor="end">2× AA</text><text class="hint" x="7" y="129" text-anchor="end">= 3 V</text>'
    # modul: tři vývody +, X a −
    + '<rect x="148" y="18" width="212" height="204" rx="8" fill="none" stroke="#9AA6B8" stroke-width="1.2" stroke-dasharray="5 4"/>'
    + vodic('150,30 252,30 252,57') + vodic('120,120 255,120 255,147') + vodic('255,183 255,210')
    + vodic('180,30 180,120') + odpor_zn(180, 40, 64) + odpor_zn(180, 86, 110) + vodic('180,75 238,75')
    + vodic('252,93 252,100 310,100 310,210') + odpor_zn(310, 118, 146) + odpor_zn(310, 176, 200) + vodic('269,165 310,165')
    + tranzistor_zn(245, 75, True, True) + tranzistor_zn(262, 165, False, False)
    + uzel(120, 30) + uzel(120, 120) + uzel(120, 210) + uzel(180, 30) + uzel(180, 75) + uzel(180, 120)
    + uzel(255, 120) + uzel(255, 210) + uzel(310, 165)
    + f'<text class="lbl" x="156" y="46" style="fill:{CERVENA}">+</text>'
    + f'<text class="lbl" x="156" y="114" style="fill:{ORANZOVA}">X</text>'
    + f'<text class="lbl" x="156" y="204" style="fill:{MODRA}">−</text>'
    + '<text class="lbl" x="190" y="56">10 kΩ</text><text class="lbl" x="190" y="102">4,7 kΩ</text>'
    + '<text class="lbl" x="318" y="136">4,7 kΩ</text><text class="lbl" x="318" y="192">10 kΩ</text>'
    + '<text class="lbl" x="274" y="70">PNP</text><text class="hint" x="274" y="84">BC557</text>'
    + '<text class="lbl" x="236" y="168" text-anchor="end">NPN</text><text class="hint" x="236" y="182" text-anchor="end">BC547</text>'
    + '<text class="lbl" x="70" y="14" text-anchor="middle">vypínač = reset</text>'
    + '<text class="lbl" x="254" y="12" text-anchor="middle">modul od vedoucího</text>'
    + '<text class="lbl" x="104" y="74" text-anchor="end">bzučák</text>'
    + f'<text class="lbl" x="102" y="164" text-anchor="end" style="fill:{MED_TMAVA}">očko</text>'
    + f'<text class="lbl" x="102" y="178" text-anchor="end" style="fill:{MED_TMAVA}">~ dráha</text>'
)
NAKRESY['hlavolam-tranzistory'] = svg(42, hlavolam_tranzistory,
    'Schéma s modulem z tranzistorů v klidu, vypínač je zapnutý. Stačí kryt na 2× AA. Modul má tři vývody: + na delší nožku bzučáku, X na kratší nožku a − na mínus baterií. Tranzistor NPN je zapojený vedle očka a dráhy: když se otevře, vede proud místo nich.',
    '-40 0 410 230')

def nozka_3d(x, kx):
    """Nožka zespodu tranzistoru: u těla širší ramínko, pak tenký drát, který se lehce rozbíhá ke kx."""
    return (f'<path d="M{x - 3.5} 100 H{x + 3.5} V112 L{x + 1.8} 116 H{x - 1.8} L{x - 3.5} 112 Z" fill="#AEB6C1"/>'
            f'<path d="M{x - 1.8} 116 L{kx - 1.8} 204 H{kx + 1.8} L{x + 1.8} 116 Z" fill="#C3CAD3"/>'
            f'<path d="M{x + 0.6} 116 L{kx + 0.6} 204 H{kx + 1.8} L{x + 1.8} 116 Z" fill="#8A939F"/>')
NAKRESY['tranzistor-nozky'] = svg(41,
    # úzký kulatý bok vpravo, spodní plocha, ze které vycházejí nožky
    '<path d="M214 22 Q221 24 223 30 V95 Q220 93 214 92 Z" fill="#3A414B"/>'
    + '<path d="M160 92 H214 Q221 93 223 95 C222 104 204 109 188 109 C172 109 160 102 160 92 Z" fill="#4A515C"/>'
    + ''.join(nozka_3d(x, kx) for x, kx in ((174, 170), (190, 190), (206, 210)))
    # plochá strana s nápisem, světlá zaoblená horní hrana
    + '<path d="M160 92 V27 Q160 22 165 22 H209 Q214 22 214 27 V92 Z" fill="#1E2228"/>'
    + '<path d="M161 30 V27 Q161 23 165 23 H209 Q213 23 213 27" fill="none" stroke="#8A939F" stroke-width="1.5"/>'
    + '<text x="187" y="52" text-anchor="middle" font-size="14" font-weight="700" fill="#D5DBE3">BC</text>'
    + '<text x="187" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="#D5DBE3">547</text>'
    + ''.join(f'<text x="{x}" y="222" text-anchor="middle" font-size="16" font-weight="700" fill="#1B2B4B">{t}</text>'
              for x, t in ((170, 'C'), (190, 'B'), (210, 'E')))
    + note(158, 44, 140, 30, 'plochá strana', 'end') + '<text class="lbl" x="136" y="48" text-anchor="end">s nápisem</text>'
    + note(224, 60, 244, 50, 'kulatá strana')
    + '<text class="lbl" x="250" y="140">C kolektor</text><text class="lbl" x="250" y="158">B báze</text><text class="lbl" x="250" y="176">E emitor</text>',
    'Tranzistor plochou stranou s nápisem k sobě, nožky dolů: zleva C, B, E. Platí pro BC547 (NPN) i BC557 (PNP).',
    '40 8 300 222')


# --- katapult ze špejlí a gumiček (karta 20), pohled z boku: střílí se doprava, 1 cm = 10 px ---
GUMA = '#E8487A'
VICKO = '#13A39A'
ALOBAL = '#B7C0CB'
KAT_OSA = (210, 170)      # 3 cm nad základnou
KAT_PRICKA = (140, 100)   # 7 cm za osou, 10 cm nad základnou
def kat_rot(x, y, uhel):
    """Bod z místních souřadnic ramene (osa v 0,0, rameno míří do −x) do souřadnic obrázku."""
    a = math.radians(uhel)
    return (KAT_OSA[0] + x * math.cos(a) - y * math.sin(a), KAT_OSA[1] + x * math.sin(a) + y * math.cos(a))
def kat_mistni(x, y, uhel):
    a = math.radians(-uhel)
    dx, dy = x - KAT_OSA[0], y - KAT_OSA[1]
    return (dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a))
def smycka(p1, p2, w=4.5, barva=GUMA):
    """Gumička natažená kolem dvou špejlí: protáhlá smyčka mezi body p1 a p2."""
    (x1, y1), (x2, y2) = p1, p2
    d = math.hypot(x2 - x1, y2 - y1) or 1
    nx, ny = -(y2 - y1) / d * w, (x2 - x1) / d * w
    return (f'<path d="M{x1 + nx:.1f} {y1 + ny:.1f} L{x2 + nx:.1f} {y2 + ny:.1f} A{w} {w} 0 0 0 {x2 - nx:.1f} {y2 - ny:.1f}'
            f' L{x1 - nx:.1f} {y1 - ny:.1f} A{w} {w} 0 0 0 {x1 + nx:.1f} {y1 + ny:.1f} Z" fill="none" stroke="{barva}" stroke-width="2.2"/>')
KAT_DELKA = 160   # rameno 16 cm, víčko 15 cm od osy
PROVAZEK = '#8A6D3B'
KAT_KOLICEK = (-38, 32)   # kolíček naležato vzadu na základně, čelisti dopředu
def kat_zaklad(hx=230, hy=96, anchor='end'):
    return (f'<rect x="-40" y="200" width="300" height="6" {KAR}/>'
            f'<rect x="120" y="80" width="120" height="120" {KAR} fill-opacity=".55"/>'
            f'<text class="hint" x="{hx}" y="{hy}" text-anchor="{anchor}">bočnice</text>')
def kat_konec_spejle(x, y):
    return f'<circle cx="{x}" cy="{y}" r="3" fill="{SPEJLE}" stroke="#8C6234" stroke-width="1"/>'
def kat_kolicek():
    """Kolíček na prádlo naležato, spodní půlka přilepená na základnu, čelisti dopředu."""
    x1, x2 = KAT_KOLICEK
    return (glue(x1 + 4, 199.2, x2 - 4, 199.6, pad=1.2, amp=0.6)
            + f'<rect x="{x1}" y="195" width="{x2 - x1}" height="5" fill="#C9955A" stroke="#8C6234" stroke-width="1.2"/>'
            + f'<rect x="{x1}" y="190" width="{x2 - x1}" height="5" fill="#C9955A" stroke="#8C6234" stroke-width="1.2"/>'
            + f'<circle cx="{x1 + 32}" cy="195" r="3.2" fill="{CIN}" stroke="#7D8794" stroke-width="1"/>')
def kat_provazek_napnuty(uhel):
    """Provázek od konce ramene do čelistí kolíčku, sevřený asi 1 cm."""
    kx, ky = kat_rot(-KAT_DELKA + 4, 0, uhel)
    return f'<path d="M{kx:.1f} {ky:.1f} L{KAT_KOLICEK[1]} 195 L{KAT_KOLICEK[1] - 10} 195" fill="none" stroke="{PROVAZEK}" stroke-width="1.8"/>'
def kat_provazek_volny(uhel):
    kx, ky = kat_rot(-KAT_DELKA + 4, 0, uhel)
    return f'<path d="M{kx:.1f} {ky:.1f} q-6 14 2 28" fill="none" stroke="{PROVAZEK}" stroke-width="1.8" stroke-linecap="round"/>'
def kat_rameno(uhel, gumicka=True, kulicka=False):
    telo = (glue(-158, -3.5, -138, -2.5, pad=2, amp=1)          # lepidlo pod víčkem
            + glue(-12, -2.5, -5, 2.5, pad=2.5, amp=1)           # lepidlo mezi brčkem a ramenem
            + f'<rect x="-{KAT_DELKA}" y="-2.5" width="{KAT_DELKA - 5}" height="5" rx="2" fill="{SPEJLE}"/>'
            + paska(-125, -4.5, 9, 9) + paska(-50, -4.5, 9, 9)
            + f'<path d="M-162 -3.5 V-14 H-134 V-3.5 Z" fill="{VICKO}"/><rect x="-163" y="-16" width="30" height="3" rx="1" fill="#0E7A73"/>'
            + '<circle cx="0" cy="0" r="7" fill="#E6EEFB" stroke="#2F6FE0" stroke-width="1.5"/>')
    if kulicka:
        telo += f'<circle cx="-148" cy="-21" r="7" fill="{ALOBAL}" stroke="#8A939F" stroke-width="1"/>'
    g = f'<g transform="translate({KAT_OSA[0]} {KAT_OSA[1]}) rotate({uhel})">{telo}'
    if gumicka:
        g += smycka((-70, 0), kat_mistni(*KAT_PRICKA, uhel))
    return g + '</g>' + kat_konec_spejle(*KAT_OSA)
# v klidu se rameno opírá o příčku: natočené tak, aby se jí horní hranou dotklo
KAT_KLID = 45 - math.degrees(math.asin(5.5 / math.hypot(70, 70)))
# natažené: konec ramene je v čelistech kolíčku, 0,6 cm nad základnou
KAT_NATAZ = -4   # natažené: rameno skoro vodorovně, drží ho provázek v kolíčku

kat_ram = (
    '<rect x="26" y="40" width="288" height="108" fill="#DDBB86" stroke="#9C7442" stroke-width="1.5"/>'
    + '<rect x="134" y="40" width="72" height="108" fill="#CFAE79"/>'
    + '<g stroke="#1B2B4B" stroke-width="1.5" stroke-dasharray="6 4"><line x1="134" y1="36" x2="134" y2="152"/><line x1="206" y1="36" x2="206" y2="152"/></g>'
    + '<text class="hint" x="80" y="125" text-anchor="middle">bočnice</text>'
    + '<text class="hint" x="170" y="90" text-anchor="middle">dno</text>'
    + '<text class="hint" x="170" y="104" text-anchor="middle">na základnu</text>'
    + '<text class="hint" x="260" y="125" text-anchor="middle">bočnice</text>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#1B2B4B"/>' for x, y in ((107, 67), (44, 130), (233, 67), (296, 130)))
    + dim_h(26, 134, 22, '12 cm') + dim_h(134, 206, 22, '8 cm') + dim_h(206, 314, 22, '12 cm')
    + dim_v(14, 40, 67, '3 cm') + dim_v(-34, 40, 130, '10 cm')
    + dim_h(107, 134, 166, '3') + dim_h(44, 134, 192, '10 cm')
    + note(233, 63, 250, 52, 'osa') + note(292, 130, 278, 165, 'příčka', 'end')
    + '<text class="hint" x="320" y="48">přední</text><text class="hint" x="320" y="60">okraj</text>'
)
NAKRESY['katapult-ram'] = svg(43, kat_ram,
    'Rám z jednoho pruhu kartonu 32 × 12 cm. Čárkovaně ohyby, které vedoucí nařízne do půlky. '
    'Otvory propíchnout přes obě bočnice najednou, až když je pruh ohnutý do U.',
    '-82 4 440 196')

kat_klid = (
    '<line class="ground" x1="-60" y1="206" x2="320" y2="206"/>' + kat_zaklad(126, 192, 'start')
    + kat_kolicek()
    + kat_konec_spejle(*KAT_PRICKA) + kat_rameno(KAT_KLID) + kat_provazek_volny(KAT_KLID)
    + note(143, 96, 172, 30, 'příčka (zarážka)')
    + note(*kat_rot(-146, -18, KAT_KLID), 118, 44, 'víčko', 'start')
    + note(*kat_rot(-105, 3, KAT_KLID), 84, 124, '2 špejle', 'end')
    + '<text class="lbl" x="80" y="142" text-anchor="end">a páska</text>'
    + note(*kat_rot(-80, -7, KAT_KLID), 236, 66, 'gumička přes')
    + '<text class="lbl" x="240" y="84">příčku a rameno</text>'
    + note(214, 177, 270, 192, 'osa v brčku', 'start')
    + note(-20, 188, -40, 160, 'kolíček', 'middle')
    + note(*kat_rot(-KAT_DELKA + 2, 14, KAT_KLID), 30, 86, 'provázek', 'end')
    + dim_h(-40, 260, 228, 'základna 30 cm')
)
NAKRESY['katapult'] = svg(44, kat_klid,
    'Katapult z boku v klidu: rameno se otáčí na ose a gumička ho táhne k příčce, o kterou se opře. Na konci ramene provázek, vzadu kolíček jako spoušť.',
    '-70 14 420 222')

vicko_klid = kat_rot(-148, -23, KAT_KLID)
R_OBLOUK = KAT_DELKA + 14
kat_strela = (
    '<line class="ground" x1="-60" y1="206" x2="350" y2="206"/>' + kat_zaklad()
    + old(kat_rameno(KAT_KLID, gumicka=False))
    + kat_konec_spejle(*KAT_PRICKA)
    + smycka(kat_rot(-70, 0, KAT_NATAZ), KAT_PRICKA)
    + kat_rameno(KAT_NATAZ, gumicka=False, kulicka=True)
    + kat_provazek_napnuty(KAT_NATAZ) + kat_kolicek()
    # rameno se po zmáčknutí kolíčku otočí nahoru k příčce
    + f'<path d="M{kat_rot(-R_OBLOUK, -4, KAT_NATAZ)[0]:.0f} {kat_rot(-R_OBLOUK, -4, KAT_NATAZ)[1]:.0f} A{R_OBLOUK} {R_OBLOUK} 0 0 1 '
      f'{kat_rot(-R_OBLOUK, 0, KAT_KLID - 6)[0]:.0f} {kat_rot(-R_OBLOUK, 0, KAT_KLID - 6)[1]:.0f}" fill="none" stroke="#1B2B4B" stroke-width="2" marker-end="url(#sip{{n}})"/>'
    # kulička letí dál šikmo nahoru a dopředu
    + f'<path d="M{vicko_klid[0]:.0f} {vicko_klid[1]:.0f} Q{vicko_klid[0] + 120:.0f} {vicko_klid[1] - 120:.0f} {vicko_klid[0] + 240:.0f} {vicko_klid[1] - 10:.0f}" '
      'fill="none" stroke="#1B2B4B" stroke-width="1.8" stroke-dasharray="5 5" marker-end="url(#sip{n})"/>'
    + sipka_dolu(-26, 150, 184)
    + '<text class="lbl" x="-6" y="142" text-anchor="end">zmáčknout</text>'
    + note(40, 190, 70, 226, 'provázek sevřený v kolíčku', 'start')
    + note(146, 140, 232, 132, 'gumička natažená')
    + '<text class="lbl" x="250" y="66">kulička letí</text><text class="lbl" x="250" y="80">šikmo nahoru</text>'
)
NAKRESY['katapult-strela'] = svg(45, kat_strela,
    'Natažený katapult: rameno drží provázek sevřený v kolíčku. Po zmáčknutí kolíčku provázek vyklouzne, gumička vymrští rameno k příčce, ta ho zastaví a kulička letí dál.',
    '-70 0 430 240')

# pohled shora, natažený: stejné vodorovné míry jako z boku (střílí se doprava)
KAT_SHORA_KONEC = 210 - KAT_DELKA * math.cos(math.radians(KAT_NATAZ))
KAT_SHORA_VICKO = 210 - 148 * math.cos(math.radians(KAT_NATAZ))
kat_shora = (
    f'<rect x="-40" y="60" width="300" height="80" {KAR}/>'
    + '<rect x="120" y="64" width="120" height="72" fill="#CFAE79"/>'
    + '<rect x="120" y="60" width="120" height="4" fill="#B08655" stroke="#8C6234" stroke-width="1"/>'
    + '<rect x="120" y="136" width="120" height="4" fill="#B08655" stroke="#8C6234" stroke-width="1"/>'
    + glue(-38, 93, 32, 107, pad=1.5, amp=1)
    + f'<line x1="{KAT_KOLICEK[1] - 10}" y1="100" x2="{KAT_SHORA_KONEC + 4:.1f}" y2="100" stroke="{PROVAZEK}" stroke-width="1.8"/>'
    + f'<rect x="{KAT_KOLICEK[0]}" y="93" width="{KAT_KOLICEK[1] - KAT_KOLICEK[0]}" height="14" rx="1.5" fill="#C9955A" stroke="#8C6234" stroke-width="1.2"/>'
    + f'<rect x="{KAT_KOLICEK[0] + 29}" y="90.5" width="6" height="19" rx="1.5" fill="{CIN}" stroke="#7D8794" stroke-width="1"/>'
    + f'<rect x="{KAT_SHORA_KONEC:.1f}" y="96.5" width="{210 - 5 - KAT_SHORA_KONEC:.1f}" height="7" rx="2" fill="{SPEJLE}"/>'
    + f'<line x1="{KAT_SHORA_KONEC + 2:.1f}" y1="100" x2="204" y2="100" stroke="#8C6234" stroke-width="0.8"/>'
    + paska(84, 94, 9, 12) + paska(158, 94, 9, 12)
    + f'<circle cx="{KAT_SHORA_VICKO:.1f}" cy="100" r="15" fill="#0E7A73"/><circle cx="{KAT_SHORA_VICKO:.1f}" cy="100" r="12" fill="{VICKO}"/>'
    + f'<circle cx="{KAT_SHORA_VICKO:.1f}" cy="100" r="6.5" fill="{ALOBAL}" stroke="#8A939F" stroke-width="1"/>'
    + f'<line x1="210" y1="50" x2="210" y2="150" stroke="{SPEJLE}" stroke-width="3.5" stroke-linecap="round"/>'
    + '<rect x="205" y="70" width="10" height="60" rx="2" fill="#E6EEFB" stroke="#2F6FE0" stroke-width="1.5"/>'
    + f'<line x1="140" y1="50" x2="140" y2="150" stroke="{SPEJLE}" stroke-width="3.5" stroke-linecap="round"/>'
    + f'<rect x="134.5" y="92.5" width="12" height="15" rx="5" fill="none" stroke="{GUMA}" stroke-width="2.2"/>'
    + note(-6, 91, -14, 36, 'kolíček (spoušť)', 'middle')
    + note(KAT_SHORA_VICKO, 84, 84, 36, 'víčko', 'middle')
    + note(40, 101.5, 30, 160, 'provázek', 'middle')
    + note(141, 48, 150, 24, 'příčka nahoře', 'middle')
    + note(146, 108, 110, 168, 'gumička', 'middle')
    + note(216, 128, 250, 168, 'brčko 6 cm na ose', 'middle')
    + '<text class="hint" x="180" y="56" text-anchor="middle">bočnice</text>'
    + '<text class="hint" x="180" y="152" text-anchor="middle">bočnice</text>'
    + dim_v(-50, 60, 140, '8 cm')
    + '<line x1="270" y1="100" x2="300" y2="100" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{n})"/>'
    + '<text class="lbl" x="284" y="88" text-anchor="middle">střílí</text>'
)
NAKRESY['katapult-shora'] = svg(46, kat_shora,
    'Pohled shora na natažený katapult: rameno ze 2 špejlí uprostřed mezi bočnicemi, provázek z konce ramene sevřený v kolíčku',
    '-92 10 400 176')

# --- papírové vlaštovky: sklady se počítají z papíru A4 (mm), střed je x = 0, špička nahoře ---
PAPIR = '#FFFFFF'
PAPIR_RUB = '#BFD4F7'
def _pulka(body, a, b, vlevo):
    """Část mnohoúhelníku na jedné straně přímky a–b."""
    def s(p): return ((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) * (1 if vlevo else -1)
    ven = []
    for p, q in zip(body, body[1:] + body[:1]):
        sp_, sq = s(p), s(q)
        if sp_ >= -1e-9: ven.append(p)
        if (sp_ > 1e-9 and sq < -1e-9) or (sp_ < -1e-9 and sq > 1e-9):
            t = sp_ / (sp_ - sq)
            ven.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    plocha = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(ven, ven[1:] + ven[:1])) if len(ven) > 2 else 0
    return ven if abs(plocha) > 1e-3 else []
def prehyb(vrstvy, a, b, hybe):
    """Přehne vrstvy papíru podle přímky a–b; na druhou stranu jde ta část, kde leží bod hybe. Vrstva = (body, je_rub)."""
    vlevo = (b[0] - a[0]) * (hybe[1] - a[1]) - (b[1] - a[1]) * (hybe[0] - a[0]) > 0
    d2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
    def zrcadlo(p):
        t = ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / d2
        return (2 * (a[0] + t * (b[0] - a[0])) - p[0], 2 * (a[1] + t * (b[1] - a[1])) - p[1])
    lezi = [(c, rub) for body, rub in vrstvy if (c := _pulka(body, a, b, not vlevo))]
    presly = [([zrcadlo(p) for p in c], not rub) for body, rub in vrstvy if (c := _pulka(body, a, b, vlevo))]
    return lezi + presly[::-1]
def prehyb_oba(vrstvy, a, b, hybe):
    """Stejný přehyb vpravo i vlevo, souměrně podle středu."""
    z = lambda p: (-p[0], p[1])
    return prehyb(prehyb(vrstvy, a, b, hybe), z(a), z(b), z(hybe))
def skladacka(vrstvy, x, y, m, barva_rubu=PAPIR_RUB):
    """Nakreslí složený papír: střed na x, horní okraj papíru na y, měřítko m px/mm."""
    return ''.join(
        '<polygon points="' + ' '.join(f'{x + px * m:.1f},{y + py * m:.1f}' for px, py in body)
        + f'" fill="{barva_rubu if rub else PAPIR}" stroke="#1B2B4B" stroke-width="1.3" stroke-linejoin="round"/>'
        for body, rub in vrstvy)
def ohyb(x, y, m, *usecky):
    """Čárkované čáry, podle kterých se bude v tomto kroku ohýbat."""
    return ''.join(f'<line x1="{x + a[0] * m:.1f}" y1="{y + a[1] * m:.1f}" x2="{x + b[0] * m:.1f}" y2="{y + b[1] * m:.1f}" '
                   'stroke="#E0402B" stroke-width="1.8" stroke-dasharray="5 3"/>' for a, b in usecky)
def ohni(x1, y1, x2, y2, prohnuti=10):
    """Oblouková šipka: odkud kam se papír přehne."""
    d = math.hypot(x2 - x1, y2 - y1) or 1
    cx, cy = (x1 + x2) / 2 + (y2 - y1) / d * prohnuti, (y1 + y2) / 2 - (x2 - x1) / d * prohnuti
    return (f'<path d="M{x1:.1f} {y1:.1f} Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="#1B2B4B" '
            'stroke-width="1.8" marker-end="url(#sip{n})"/>')
def krok(x, y, cislo, *radky):   # písmeno obrázku; čísla mají kroky návodu
    return (f'<circle cx="{x}" cy="{y}" r="9" fill="#1B2B4B"/><text x="{x}" y="{y + 4}" text-anchor="middle" '
            f'style="font:700 12px \'Bricolage Grotesque\',sans-serif" fill="#fff">{cislo}</text>'
            + ''.join(f'<text class="lbl" x="{x + 14}" y="{y + 4 + i * 13}">{r}</text>' for i, r in enumerate(radky)))

T225 = math.tan(math.radians(22.5))
HRBET = 25                       # výška hřbetu v mm, stejná u šipky i kluzáku
LIST = [([(-105, 0), (105, 0), (105, 297), (-105, 297)], False)]
ROHY = ((0, 0), (105, 105), (105, 0))          # rohy ke středu
SIPKA2 = ((0, 0), (297 * T225, 297), (105, 110))   # šikmé okraje ke středu
SIPKA_STAV = [LIST]
SIPKA_STAV.append(prehyb_oba(SIPKA_STAV[0], *ROHY))
SIPKA_STAV.append(prehyb_oba(SIPKA_STAV[1], *SIPKA2))
SIPKA_STAV.append(prehyb(SIPKA_STAV[2], (-50, 10), (50, 10), (0, 0)))


ZAMEK_H = 80                     # kluzák: horní rohy se sejdou 8 cm pod horním okrajem
ZAMEK_X = 52.5 - ZAMEK_H ** 2 / 210   # tupá špička, půlka šířky
ZAMEK = ((ZAMEK_X, 105), (105, 105 + ZAMEK_H / 2 + 52.5 * 105 / ZAMEK_H), (105, 105))
KLUZAK_STAV = [LIST, SIPKA_STAV[1]]
KLUZAK_STAV.append(prehyb(KLUZAK_STAV[1], (-105, 105), (105, 105), (0, 0)))
KLUZAK_STAV.append(prehyb_oba(KLUZAK_STAV[2], *ZAMEK))
# Spodní okraj přehnutého rohu od středu klesá. Ohyb smí začít až
# v průsečíku tohoto okraje s bokem špičky (y = 210 - x).
ZAMEK_STRED = 105 + ZAMEK_H
ZAMEK_SKLON = (ZAMEK[1][1] - ZAMEK_STRED) / 105
ZAMEK_PULKA = (210 - ZAMEK_STRED) / (1 + ZAMEK_SKLON)
ZAMEK_Y = 210 - ZAMEK_PULKA
ZAMEK_OSA = ((ZAMEK_PULKA, ZAMEK_Y), (-ZAMEK_PULKA, ZAMEK_Y))

def _zamecek(vrstvy):
    """Rozdělí jen vrstvy sahající až do hrotu, v původním pořadí."""
    pevne, volne = [], []
    for body, rub in vrstvy:
        if any(abs(x) < 1e-6 and abs(y - 210) < 1e-6 for x, y in body):
            volne.append((_pulka(body, *ZAMEK_OSA, False), rub))
            body = _pulka(body, *ZAMEK_OSA, True)
        pevne.append((body, rub))
    return pevne, volne

ZAMEK_PEVNE, ZAMEK_VOLNE = _zamecek(KLUZAK_STAV[3])
KLUZAK_STAV.append(ZAMEK_PEVNE + prehyb(ZAMEK_VOLNE, *ZAMEK_OSA, (0, 210)))
def otoc(vrstvy):
    """Složený papír otočený na druhou stranu (jako list v knize), špička zůstává nahoře."""
    return [([(-px, py) for px, py in body], not rub) for body, rub in reversed(vrstvy)]
# tryskáč: začíná jako šipka s tupou špičkou. Z = pohled na hladký rub, bez Z = pohled na sklady.
TR_F = (10 + 297) / 2            # tupá špička se přiloží k zadnímu okraji
TR_V = TR_F * (1 + 2 * T225) / (1 + T225)   # tady špička vylézá zpod ohnutých rohů, tudy se vrací dopředu
TR_KONCE = 15                    # ohnuté konce křídel
def _tryskac():
    z1 = otoc(SIPKA_STAV[3])
    z2 = prehyb(z1, (-50, TR_F), (50, TR_F), (0, 0))
    spicka = sum(1 for body, _ in z1 if _pulka(body, (-200, TR_F), (200, TR_F), False))
    s2 = otoc(z2)                # špička je teď vespod, tedy první v pořadí
    roh = ((0, TR_F), (105, TR_F + 105), (60, TR_F))
    s3 = prehyb_oba(s2, *roh)
    uvnitr = 0                   # kolik vrstev špičky nezůstalo chycených v rozích
    for body, _ in s2[:spicka]:
        c = _pulka(body, roh[0], roh[1], True)
        uvnitr += bool(c and _pulka(c, roh[0], (-105, TR_F + 105), False))
    z3 = otoc(s3)
    z4 = z3[:-uvnitr] + prehyb(z3[-uvnitr:], (-60, TR_V), (60, TR_V), (0, 297))
    return z1, z2, s2, s3, z3, z4, otoc(z4), uvnitr
TR_Z1, TR_Z2, TR_S2, TR_S3, TR_Z3, TR_Z4, TR_S4, TR_UVNITR = _tryskac()
def obrys(vrstvy):
    """Pravá půlka obrysu složeného papíru (největší šířka v každé výšce), od špičky dozadu."""
    ys = sorted({round(p[1], 3) for body, _ in vrstvy for p in body})
    def sirka(y):
        xs = [0]
        for body, _ in vrstvy:
            for p, q in zip(body, body[1:] + body[:1]):
                if min(p[1], q[1]) - 1e-6 <= y <= max(p[1], q[1]) + 1e-6:
                    xs += [p[0], q[0]] if abs(p[1] - q[1]) < 1e-6 else [p[0] + (y - p[1]) / (q[1] - p[1]) * (q[0] - p[0])]
        return max(xs)
    return [(sirka(y), y) for y in ys]
def telo_obrysu(o): return [(0, o[0][1])] + o + [(0, o[-1][1])]
SIPKA_OBRYS, KLUZAK_OBRYS = obrys(SIPKA_STAV[3]), obrys(KLUZAK_STAV[4])
def bok(vrstvy, x, y, m, vyska=None, hladky=False):
    """Složené napůl, z boku: hřbet dole na y, špička vpravo na x. vyska = jen hřbet do této výšky (křídla už ohnutá).
    hladky = přeložené k sobě, sklady jsou uvnitř a zvenku je vidět jen rub papíru."""
    y0 = min(p[1] for body, _ in vrstvy for p in body)
    if hladky: vrstvy = [(telo_obrysu(obrys(vrstvy)), True)]
    casti = [(_pulka(body, (0, 0), (0, 300), False), rub) for body, rub in vrstvy]
    if vyska: casti = [(_pulka(body, (vyska, 0), (vyska, 300), True), rub) for body, rub in casti if body]
    return ''.join(
        '<polygon points="' + ' '.join(f'{x - (py - y0) * m:.1f},{y - px * m:.1f}' for px, py in body)
        + f'" fill="{PAPIR_RUB if rub else PAPIR}" stroke="#1B2B4B" stroke-width="1.3" stroke-linejoin="round"/>'
        for body, rub in casti if body)
def zeshora(obrys_, x, y, m):
    """Hotové letadlo shora, špička nahoře: křídla jsou to, co přečnívá přes výšku hřbetu."""
    y0 = obrys_[0][1]
    kridlo = [(px - HRBET, py) for px, py in _pulka([(0, y0)] + obrys_ + [(0, obrys_[-1][1])], (HRBET, 0), (HRBET, 300), False)]
    def poly(zn): return ('<polygon points="' + ' '.join(f'{x + zn * (px + 1) * m:.1f},{y + (py - y0) * m:.1f}' for px, py in kridlo)
                          + f'" fill="{PAPIR_RUB}" stroke="#1B2B4B" stroke-width="1.3" stroke-linejoin="round"/>')
    return (f'<line x1="{x}" y1="{y:.1f}" x2="{x}" y2="{y + (obrys_[-1][1] - y0) * m:.1f}" stroke="#1B2B4B" stroke-width="3.5" stroke-linecap="round"/>'
            + poly(1) + poly(-1))

PAPIR_HRBET = '#9FBEF0'   # hřbet o odstín tmavší než křídla, ať je v prostorovém pohledu poznat
def prostorove(vrstvy, x, y, m, dovnitr, natoceni=-30, vyska=38, zdvih=12, otoc=14, konce=0, rub=None, barva_rubu=PAPIR_RUB):
    """Hotové letadlo šikmo zezadu shora: špička vpravo (na x, y je horní hrana hřbetu u špičky). m px/mm.
    dovnitr = přeložené k sobě: sklady jsou vidět shora na křídlech. Jinak jsou zespodu a na hřbetu.
    Záporná vyska je pohled zespodu, otoc otočí celý obrázek kolem špičky (stupně).
    konce = kolik mm konců křídel je ohnutých nahoru, rub = vrstvy z druhé strany, když nejsou hladké."""
    a, e, z, o = (math.radians(u) for u in (natoceni, vyska, zdvih, otoc))
    y0 = min(p[1] for body, _ in vrstvy for p in body)
    def bod(px, py, strana):
        """Bod složeného papíru: px od středu, py od špičky dozadu; strana 1 = blíž k nám."""
        if px <= HRBET: s, u = strana * 2.5 * px / HRBET, px - HRBET
        else:
            k = min(px, 105 - konce)
            s, u = strana * (2.5 + (k - HRBET) * math.cos(z)), (k - HRBET) * math.sin(z) + px - k
        d = -(py - y0)
        vx, vy = d * math.cos(a) - s * math.sin(a), (d * math.sin(a) + s * math.cos(a)) * math.sin(e) - u * math.cos(e)
        return (x + (vx * math.cos(o) - vy * math.sin(o)) * m, y + (vx * math.sin(o) + vy * math.cos(o)) * m)
    def kresli(casti, strana, kridlo):
        if not (kridlo and konce): return kresli_cast(casti, strana, kridlo)
        ohnute = kresli_cast(cele if strana * vyska > 0 else vrstvy, strana, True, 1)
        return (kresli_cast(casti, strana, True, -1) + ohnute) if vyska > 0 else ohnute + kresli_cast(casti, strana, True, -1)
    def kresli_cast(casti, strana, kridlo, konec=0):
        t = ''
        for body, rub in casti:
            c = _pulka(body, (0, 0), (0, 300), False)
            c = c and _pulka(c, (HRBET, 0), (HRBET, 300), not kridlo)
            if konec: c = c and _pulka(c, (105 - konce, 0), (105 - konce, 300), konec < 0)
            if c:
                barva = PAPIR if not rub else barva_rubu if kridlo else PAPIR_HRBET
                t += ('<polygon points="' + ' '.join('{:.1f},{:.1f}'.format(*bod(px, py, strana)) for px, py in c)
                      + f'" fill="{barva}" stroke="#1B2B4B" stroke-width="1.3" stroke-linejoin="round"/>')
        return t
    cele = rub or [(telo_obrysu(obrys(vrstvy)), True)]
    shora, zvenku = (vrstvy, cele) if dovnitr else (cele, vrstvy)
    kridla = shora if vyska > 0 else zvenku
    return kresli(kridla, -1, True) + kresli(cele, -1, False) + kresli(zvenku, 1, False) + kresli(kridla, 1, True)

M = 0.42
def stred(x, y, y1, y2):   # záhyb uprostřed papíru, už přehnutý z minula
    return f'<line x1="{x}" y1="{y + y1 * M:.1f}" x2="{x}" y2="{y + y2 * M:.1f}" stroke="#8A939F" stroke-width="1" stroke-dasharray="2 3"/>'
NAKRESY['kluzak-1'] = svg(49,
    skladacka(KLUZAK_STAV[0], 55, 44, M) + stred(55, 44, 0, 297)
    + ohyb(55, 44, M, ((0, 0), (105, 105)), ((0, 0), (-105, 105)))
    + ohni(14, 50, 46, 84, -6) + ohni(96, 50, 64, 84, 6)
    + skladacka(KLUZAK_STAV[1], 170, 44, M) + ohyb(170, 44, M, ((-105, 105), (105, 105)))
    + ohni(176, 54, 176, 122, 20)
    + skladacka(KLUZAK_STAV[2], 285, 44, M) + ohyb(285, 44, M, ZAMEK[:2], tuple((-p[0], p[1]) for p in ZAMEK[:2]))
    + ohni(245, 92, 278, 119, -6) + ohni(325, 92, 292, 119, 6)
    + krok(14, 14, 'A', 'rohy', 'ke středu') + krok(129, 14, 'B', 'trojúhelník', 'dolů') + krok(244, 14, 'C', 'nové rohy', 'ke středu'),
    'Kluzák začíná stejně jako šipka. Na obrázku C se rohy sejdou kousek nad špičkou trojúhelníku, aby špička zůstala venku.',
    '0 0 340 176')
NAKRESY['kluzak-2'] = svg(50,
    skladacka(KLUZAK_STAV[3], 55, 0, M) + ohyb(55, 0, M, ZAMEK_OSA)
    + ohni(55, 210 * M, 55, (2 * ZAMEK_Y - 210) * M, 14)
    + krok(14, 14, 'D', 'špičku nahoru')
    + skladacka(KLUZAK_STAV[4], 170, 0, M) + ohyb(170, 0, M, ((0, 105), (0, 297)))
    + krok(129, 14, 'E', 'v půli dozadu')
    + bok(KLUZAK_STAV[4], 334, 106, 0.42) + ohyb(334, 106, 0.42, ((-192, -HRBET), (0, -HRBET)))
    + ohni(276, 54, 276, 122, 18)
    + krok(244, 14, 'F', 'křídla dolů')
    + '<text class="hint" x="334" y="120" text-anchor="end">hřbet</text>',
    'Malý trojúhelník je zámeček, drží rohy u sebe. Pak přeložte kluzák v půli, zámeček zůstane venku, a ohněte křídla 2,5 cm nad hřbetem.',
    '0 0 340 134')

BRCKO = 'fill="#E6EEFB" stroke="#2F6FE0" stroke-width="1.5"'
def krouzkovy(x, y, m):
    """Kroužkový kluzák z boku, malý kroužek vpředu (vpravo). m px/cm, brčko 20 cm. Kroužky jsou mírně natočené, ať je vidět díra."""
    def kruh(cx, r):
        w, rx = 2.5 * m, r * 0.3
        return (f'<path d="M{cx - w / 2:.1f} {y - 2 * r:.1f} A{rx:.1f} {r:.1f} 0 0 0 {cx - w / 2:.1f} {y:.1f} L{cx + w / 2:.1f} {y:.1f} '
                f'A{rx:.1f} {r:.1f} 0 0 0 {cx + w / 2:.1f} {y - 2 * r:.1f} Z" fill="{PAPIR_RUB}" stroke="#1B2B4B" stroke-width="1.3"/>'
                f'<ellipse cx="{cx + w / 2:.1f}" cy="{y - r:.1f}" rx="{rx:.1f}" ry="{r:.1f}" fill="#fff" stroke="#1B2B4B" stroke-width="1.3"/>')
    return (f'<rect x="{x}" y="{y - 1}" width="{20 * m}" height="6" rx="2" {BRCKO}/>'
            + kruh(x + 2 * m, 12 / math.pi * m) + kruh(x + 18 * m, 6 / math.pi * m)
            + f'<rect x="{x + 0.9 * m:.1f}" y="{y - 2}" width="{2.2 * m:.1f}" height="8" fill="#fff" opacity=".75" stroke="#9AA6B8" stroke-width="1"/>'
            + f'<rect x="{x + 16.9 * m:.1f}" y="{y - 2}" width="{2.2 * m:.1f}" height="8" fill="#fff" opacity=".75" stroke="#9AA6B8" stroke-width="1"/>')
NAKRESY['krouzky'] = svg(51,
    krouzkovy(40, 130, 11)
    + note(88, 74, 116, 44, 'velký: proužek 2,5 × 25 cm')
    + note(240, 86, 246, 70, 'malý: 2,5 × 13 cm', 'middle')
    + note(150, 135, 150, 160, 'brčko', 'middle')
    + note(62, 137, 50, 160, 'izolepa', 'middle')
    + '<line x1="275" y1="132" x2="316" y2="132" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{n})"/>'
    + '<text class="lbl" x="296" y="122" text-anchor="middle">letí</text>',
    'Kroužkový kluzák: malý kroužek vpředu, velký vzadu, oba nad brčkem',
    '10 12 330 170')

# --- háček ze sponky, prak a rampa; letadla z boku letí doprava ---
GUM = f'stroke="{GUMA}" stroke-width="2.6" stroke-linecap="round" fill="none"'
def sipka_bok(x, y, m, hacek=True):
    """Hotová šipka z boku: hřbet dole na y, špička na x, křídla nahoře z hrany. m px/mm."""
    delka = 287 * m
    kx = x - (HRBET / T225 - 10) * m   # kde začínají křídla
    t = bok(SIPKA_STAV[3], x, y, m, HRBET, hladky=True) + (f'<line x1="{x - delka:.1f}" y1="{y - HRBET * m:.1f}" x2="{kx:.1f}" y2="{y - HRBET * m:.1f}" '
                                       'stroke="#1B2B4B" stroke-width="3.5" stroke-linecap="round"/>')
    if hacek:   # nožka sponky: ze špičky dopředu, dolů a zpátky pod hřbet
        t += (f'<path d="M{x - 6 * m:.1f} {y - 2.5 * m:.1f} L{x} {y - 2.5 * m:.1f} Q{x + 4 * m:.1f} {y - 1.5 * m:.1f} {x + 3 * m:.1f} {y + 2.5 * m:.1f} '
              f'Q{x + 1 * m:.1f} {y + 4 * m:.1f} {x - 13 * m:.1f} {y + 6 * m:.1f}" fill="none" stroke="#5F6B7A" stroke-width="1.8" stroke-linecap="round"/>')
    return t
def sponka(x, y, m, odehnuta=True, otocena=True, uvnitr=''):
    """Kancelářská sponka, přední ohyb vpravo; dlouhý drát vede ve výšce y a u špičky letadla končí na x. m px/mm.
    odehnuta = vnější nožka rozevřená do háčku, otocena = vnitřní očko překlopené nad dlouhý drát. uvnitr = styl schované části."""
    def b(d, v): return f'{x - d * m:.1f} {y - v * m:.1f}'
    z, sm = (1, 0) if otocena else (-1, 1)
    drat = 'fill="none" stroke="#5F6B7A" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"'
    ocko = (f'M{b(15.5, 1.2 * z)} L{b(4, 1.2 * z)} A{1.55 * m:.1f} {1.55 * m:.1f} 0 0 {sm} {b(4, 4.3 * z)} L{b(19, 4.3 * z)} '
            f'A{2.15 * m:.1f} {2.15 * m:.1f} 0 0 {sm} {b(19, 0)} L{b(0, 0)}')
    nozka = (f'M{b(0, 0)} L{b(-1.5, 0)} Q{b(-5.5, -.4)} {b(-5, -3.2)} Q{b(-4.4, -5.1)} {b(0, -6)} L{b(15.5, -9.2)}' if odehnuta else
             f'M{b(0, 0)} A{2.9 * m:.1f} {2.9 * m:.1f} 0 0 1 {b(0, -5.8)} L{b(15.5, -5.8)}')
    return f'<path d="{ocko}" {drat} {uvnitr}/><path d="{nozka}" {drat}/>'
def detail_spicky(x, y, m, sirka, otevrena):
    """Pohled do špičky. Obě půlky se potkávají v nepřerušeném spodním ohybu."""
    h = 10 * T225 * m
    okraj = h + sirka * T225
    papir = (f'<path d="M{x-sirka} {y}v{-okraj:.1f}L{x} {y-h:.1f}V{y}Z" '
             f'fill="{PAPIR_RUB}" stroke="#1B2B4B" stroke-width="1.3"/>')
    if otevrena:
        papir += (f'<path d="M{x-sirka} {y}H{x}l-6 {h*.45:.1f}L{x-sirka} {y+okraj*.45:.1f}Z" '
                  'fill="#E1EFFF" stroke="#1B2B4B" stroke-width="1.3"/>')
    return papir

NAKRESY['vlastovka-hacek'] = svg(52,
    sponka(88, 58, 3.1, False, False)
    + sponka(206, 58, 3.1, True, False) + ohni(150, 70, 150, 94, -8)
    + sponka(324, 58, 3.1) + ohni(258, 70, 258, 42, 14)
    + krok(14, 14, 'A', 'malá', 'sponka') + krok(129, 14, 'B', 'vnější nožku', 'odehnout') + krok(246, 14, 'C', 'očko otočit', 'nahoru')
    + '<line x1="14" y1="104" x2="350" y2="104" stroke="#C9D2DE" stroke-width="1"/>'
    + krok(14, 122, 'D', 'rozevřít a zasunout', 'očko zepředu')
    + detail_spicky(85, 193, 2.5, 70, True) + sponka(155, 191, 2.5)
    + ohni(129, 165, 84, 175, 8)
    + krok(194, 122, 'E', 'přilepit očko uvnitř')
    + detail_spicky(315, 200, 3.6, 109, True) + sponka(315, 197, 3.6)
    + '<rect x="250" y="176" width="36" height="23" fill="#FFE6A1" opacity=".9" stroke="#BD913F"/>'
    + note(276, 176, 304, 148, 'páska', 'middle')
    + '<line x1="14" y1="241" x2="350" y2="241" stroke="#C9D2DE" stroke-width="1"/>'
    + krok(14, 261, 'F', 'zavřít', 'vlaštovku')
    + detail_spicky(233, 314, 4, 116, False)
    + sponka(233, 310.6, 4, uvnitr='visibility="hidden"')
    + f'<circle cx="244" cy="320" r="4" fill="{GUMA}"/>'
    + note(179, 346, 138, 339, 'háček dozadu', 'end')
    + note(244, 320, 273, 295, 'gumička', odstup=6),
    'Očko leží nad spodním ohybem. Po zavření jsou očko i páska uvnitř papíru, venku zůstane jen háček.',
    '0 0 356 357')

# prak: pruh kartonu přeložený v půli, nahoře mezi rameny vložené U. Rozměry v cm, letí se podél x, vršek je z = 0.
PAS = 'fill="#F3E3A8" opacity=".85" stroke="#C9A93A" stroke-width="1"'
PRAK_U = [(-1.3, 0), (-1, 0), (-1, -3), (1, -3), (1, 0), (1.3, 0), (1.3, -3.3), (-1.3, -3.3)]
def prak_pruh(stazeny=True):
    """Pruh zepředu. stazeny = pod žlábkem drží ramena u sebe gumička."""
    z = -6 if stazeny else -17.4
    pul = [(1.3, 0), (1.6, 0), (1.6, -3.4), (.3, z), (.3, -18)]
    vnitrek = [(0, -17.7), (0, z), (1.3, -3.5)]
    return pul + [(-a, b) for a, b in reversed(pul)] + [(-a, b) for a, b in reversed(vnitrek)][:2] + vnitrek[:2] + [(1.3, -3.5)]
def mnoho(body, styl): return '<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in body) + f'" {styl} stroke-linejoin="round"/>'
def prak_zepredu(x, y, c, u=True, stazeny=True, paska=True):
    """Prak zepředu, střed na x, horní hrana na y, c px/cm."""
    def t(body): return [(x + a * c, y - b * c) for a, b in body]
    return (mnoho(t(prak_pruh(stazeny)), KAR)
            + (mnoho(t(PRAK_U), 'fill="#C99B5C" stroke="#7A5628" stroke-width="1.3"') if u else '')
            + (''.join(f'<rect x="{x + k * 1.3 * c - .55 * c:.1f}" y="{y - 3}" width="{1.1 * c:.1f}" height="{1.1 * c:.1f}" rx="1" {PAS}/>' for k in (-1, 1)) if paska else '')
            + (f'<rect x="{x - .6 * c:.1f}" y="{y + 5.8 * c:.1f}" width="{1.2 * c:.1f}" height="{.7 * c:.1f}" rx="2" fill="{GUMA}"/>' if stazeny else ''))
def prak_3d(x, y, c, natoceni=34, vyska=34):
    """Hotový prak šikmo zepředu shora: letí se doprava dopředu. Zadní horní roh bližší stěny je kolem x, y."""
    a, e = math.radians(natoceni), math.radians(vyska)
    def b(px, py, pz): return (x + (px * math.cos(a) + py * math.sin(a)) * c, y + (-pz * math.cos(e) + (px * math.sin(a) - py * math.cos(a)) * math.sin(e)) * c)
    def plocha(body, barva): return mnoho([b(*q) for q in body], f'fill="{barva}" stroke="#7A5628" stroke-width="1.2"')
    def cara(body, w=2.6, barva=GUMA): return '<polyline points="' + ' '.join('{:.1f},{:.1f}'.format(*b(*q)) for q in body) + f'" fill="none" stroke="{barva}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    def stena(y1, z1, y2, z2, barva): return plocha([(0, y1, z1), (7, y1, z1), (7, y2, z2), (0, y2, z2)], barva)
    uzel = b(1, -1.6, -.5)
    return (stena(1, 0, 1, -3, '#E6CB9C') + stena(1, 0, 1.6, 0, '#B98A50') + cara([(1, 1, 0), (1, 1, -.5)], 1.6, '#1B2B4B')
            + stena(1, -3, -1, -3, '#CFAE79')
            + cara([(1, 1, -.5), (-1.2, .9, -.6), (-2.2, .6, -.7), (-2.6, 0, -.7), (-2.2, -.6, -.7), (-1.2, -.9, -.6), (1, -1, -.5)])
            + plocha([(7, yy, zz) for yy, zz in [(-1.3, -3.3), (1.3, -3.3), (0, -6)]], '#8C6234')
            + stena(-1.6, 0, -1.6, -3.4, '#DDBB86') + stena(-1.6, -3.4, -.3, -6, '#C9A066') + stena(-.3, -6, -.3, -18, '#DDBB86')
            + stena(-1, 0, -1.6, 0, '#B98A50')
            + plocha([(7, yy, zz) for yy, zz in prak_pruh()], '#B98A50') + plocha([(7, yy, zz) for yy, zz in PRAK_U], '#A87A42')
            + cara([(1, -1.6, 0), (1, -1.6, -.5)], 1.8, '#1B2B4B')
            + cara([(0, -.45, -6.1), (7, -.45, -6.1), (7, .45, -6.1)], 4.5)
            + f'<circle cx="{uzel[0]:.1f}" cy="{uzel[1]:.1f}" r="{max(3, .42 * c):.1f}" fill="{GUMA}"/>')
def vlnky(x, y, w, h): return ''.join(f'<line x1="{x + k}" y1="{y + 2}" x2="{x + k}" y2="{y + h - 2}" stroke="#C49A5E" stroke-width=".8"/>' for k in range(6, int(w) - 2, 6))
def cary_ohybu(*xs, y1, y2): return ''.join(f'<line x1="{x:.1f}" y1="{y1}" x2="{x:.1f}" y2="{y2}" stroke="#E0402B" stroke-width="1.8" stroke-dasharray="5 3"/>' for x in xs)
NAKRESY['prak-dily'] = svg(73,
    f'<rect x="44" y="44" width="216" height="42" {KAR}/>' + vlnky(44, 44, 216, 42) + cary_ohybu(152, y1=40, y2=90)
    + dim_h(44, 152, 34, '18 cm') + dim_h(152, 260, 34, '18 cm') + dim_v(34, 44, 86, '')
    + '<text class="lbl" x="28" y="69" text-anchor="end">7 cm</text>'
    + f'<rect x="284" y="44" width="48" height="42" {KAR}/>' + vlnky(284, 44, 48, 42) + cary_ohybu(302, 314, y1=40, y2=90)
    + '<text class="lbl" x="308" y="30" text-anchor="middle">3 + 2 + 3 cm</text>'
    + '<text class="hint" x="152" y="106" text-anchor="middle">tělo praku</text><text class="hint" x="308" y="106" text-anchor="middle">žlábek</text>'
    # gumička: rozstřihnout a uzly
    + f'<ellipse cx="80" cy="142" rx="36" ry="10" {GUM}/>'
    + '<line x1="28" y1="142" x2="62" y2="142" stroke="#1B2B4B" stroke-width="2" stroke-dasharray="4 3"/>'
    + note(35, 140, 32, 124, 'rozstřihnout', 'middle')
    + '<line x1="126" y1="142" x2="152" y2="142" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{n})"/>'
    + f'<path d="M180 142 C210 134 250 150 284 142" {GUM}/><path d="M180 142 l-9 3 M284 142 l9 -3" {GUM}/>'
    + f'<circle cx="180" cy="142" r="5" fill="{GUMA}"/><circle cx="284" cy="142" r="5" fill="{GUMA}"/>'
    + '<text class="lbl" x="232" y="166" text-anchor="middle">uzel na každém konci</text>',
    'Dva díly z vlnitého kartonu a gumička. Tenké čárky ukazují, kudy vedou vlnky uvnitř kartonu, červeně se ohýbá.',
    '-6 12 352 160')
NAKRESY['prak-telo'] = svg(74,
    prak_zepredu(54, 48, 9.5, u=False, stazeny=False, paska=False)
    + prak_zepredu(170, 48, 9.5, stazeny=False)
    + prak_zepredu(286, 48, 9.5)
    + note(186, 66, 204, 84, 'žlábek') + note(152, 51, 138, 76, 'páska', 'end')
    + note(293, 106, 306, 128, 'gumička')
    + krok(14, 14, 'A', 'pruh', 'v půli') + krok(129, 14, 'B', 'nahoru vlepit', 'žlábek') + krok(244, 14, 'C', 'pod ním', 'stáhnout'),
    'Prak zepředu. Žlábek je mezi rameny úplně nahoře, pod ním drží ramena u sebe omotaná gumička.',
    '0 0 366 226')
RD = 13   # pohled z boku, px/cm
NAKRESY['prak'] = svg(53,
    prak_3d(62, 42, 10.5)
    + f'<line x1="146" y1="100" x2="174" y2="112" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{{n}})"/><text class="lbl" x="152" y="96">letí</text>'
    + '<rect x="196" y="22" width="158" height="176" rx="8" fill="#fff" stroke="#9AA6B8" stroke-width="1.2" stroke-dasharray="5 4"/>'
    + '<text class="hint" x="275" y="190" text-anchor="middle">vršek z boku</text>'
    + f'<path d="M247 {74 + .5 * RD} H214" {GUM}/>'
    + f'<rect x="234" y="74" width="{7 * RD}" height="{3.4 * RD:.1f}" {KAR}/><rect x="234" y="{74 + 3.4 * RD:.1f}" width="{7 * RD}" height="{2.6 * RD:.1f}" fill="#C9A066" stroke="#9C7442" stroke-width="1.5"/>'
    + f'<rect x="231" y="148" width="{7 * RD + 6}" height="8" rx="2" fill="{GUMA}"/><path d="M234 156 V172 M{234 + 7 * RD} 156 V172" stroke="#9C7442" stroke-width="1.5"/>'
    + f'<rect x="231" y="69" width="34" height="17" {PAS}/>'
    + f'<line x1="247" y1="74" x2="247" y2="{74 + .5 * RD}" stroke="#1B2B4B" stroke-width="2"/><circle cx="247" cy="{74 + .5 * RD + 1}" r="5" fill="{GUMA}"/>'
    + dim_h(234, 247, 60, '1 cm')
    + note(266, 72, 278, 48, 'nejdřív') + '<text class="lbl" x="282" y="65">páska</text>'
    + note(251, 86, 256, 104, 'uzel venku')
    + '<line x1="284" y1="134" x2="318" y2="134" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{n})"/><text class="lbl" x="280" y="138" text-anchor="end">letí</text>',
    'Nejdřív přelepte obě hrany. Potom nastřihněte pásku i karton do hloubky 0,5 cm a zasuňte gumičku.',
    '4 14 356 226')

MS = 0.6   # px/mm v pohledech z boku
sx, sy_ = 286, 72          # zadní zářez praku a horní hrana žlábku
zx = sx - 114 * MS         # špička s háčkem, gumička natažená
hd = sy_ + 4 * MS          # spodek hřbetu, háček je ve výšce gumičky
NAKRESY['prak-strela'] = svg(54,
    f'<path d="M{sx - 6} {sy_ + 36} H{sx + 36} V{sy_ + 108} H{sx - 6} Z" {KAR}/>'
    + sipka_bok(zx, hd, MS)
    + f'<path d="M{zx + 1:.1f} {hd + .8:.1f} L{sx} {sy_ + 5 * MS}" {GUM}/>'
    + f'<rect x="{sx - 6}" y="{sy_}" width="42" height="37" {KAR}/>'
    + f'<line x1="{sx}" y1="{sy_}" x2="{sx}" y2="{sy_ + 5 * MS}" stroke="#1B2B4B" stroke-width="1.8"/><circle cx="{sx}" cy="{sy_ + 5 * MS + 1}" r="4" fill="{GUMA}"/>'
    + f'<rect x="{sx - 8}" y="{sy_ + 35}" width="46" height="5" rx="2" fill="{GUMA}"/>'
    + f'<line x1="38" y1="{hd - 7:.1f}" x2="6" y2="{hd - 7:.1f}" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{{n}})"/>'
    + '<text class="lbl" x="48" y="34">chytit vzadu za hřbet</text><text class="lbl" x="48" y="48">a natáhnout</text>'
    + f'<line x1="{zx + 6:.1f}" y1="{hd - 16:.1f}" x2="{sx + 30}" y2="{hd - 16:.1f}" stroke="#1B2B4B" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#sip{{n}})"/>'
    + f'<text class="lbl" x="{sx - 12}" y="46" text-anchor="middle">mířit do žlábku</text>'
    + note(zx - 3, hd + 6, zx - 16, 112, 'gumička na háčku', 'middle')
    + note(sx + 37, sy_ + 50, sx + 52, sy_ + 50, 'prak držet')
    + f'<text class="lbl" x="{sx + 56}" y="{sy_ + 67}">tady nahoře</text>',
    'Z boku: hřbet míří do žlábku a křídla zůstávají nad kartonem. Po puštění letadlo žlábkem proletí.',
    '0 18 428 166')

# rampa: přední stěna vpravo na RX, dno krabice (nahoře) na RY; 0,6 px/mm
RX, RY = 320, 80
def kolicek_lezi(x, y):
    """Kolíček naležato na kartičce, čelisti vpravo na x, spodek na y."""
    return (f'<rect x="{x - 48}" y="{y - 3}" width="50" height="3" {KAR}/>'
            + f'<rect x="{x - 43}" y="{y - 8}" width="43" height="5" fill="#C9955A" stroke="#8C6234" stroke-width="1.2"/>'
            + f'<rect x="{x - 43}" y="{y - 13}" width="43" height="5" fill="#C9955A" stroke="#8C6234" stroke-width="1.2"/>'
            + f'<circle cx="{x - 24}" cy="{y - 8}" r="3.2" fill="{CIN}" stroke="#7D8794" stroke-width="1"/>')
rspicka = RX - 80 * MS                # špička s háčkem, gumička natažená
rz = rspicka + 1.5
rocas = rspicka - 287 * MS
rkol = rocas - 12
NAKRESY['rampa-strela'] = svg(55,
    f'<rect x="{RX - 300}" y="{RY}" width="300" height="36" fill="#DDBB86" fill-opacity=".35" stroke="#9C7442" stroke-width="1.5"/>'
    + f'<line x1="{RX - 300}" y1="{RY}" x2="{RX - 240}" y2="{RY}" stroke="#9C7442" stroke-width="4"/>'
    + sipka_bok(rspicka, RY + HRBET * MS - 2, MS)
    + f'<path d="M{rz:.1f} {RY + HRBET * MS - 1:.1f} L{RX - 1} {RY + 23 * MS:.1f} M{rz:.1f} {RY + HRBET * MS - 1:.1f} L{RX - 1} {RY + 27 * MS:.1f}" {GUM}/>'
    + f'<path d="M{rocas + 10:.1f} {RY - 2} L{rocas:.1f} {RY - 4} L{rkol - 9:.1f} {RY - 8}" fill="none" stroke="#C9A93A" stroke-width="2.5"/>'
    + kolicek_lezi(rkol, RY)
    + sipka_dolu(rkol - 38, 34, 62)
    + f'<text class="lbl" x="{rkol - 38:.0f}" y="28" text-anchor="middle">zmáčknout</text>'
    + note(rkol + 5, RY - 7, rkol + 34, 44, 'poutko z pásky')
    + note(rz + 24, RY + 14, rz + 4, 138, 'gumička', 'middle')
    + note(100, RY + 37, 100, 138, 'krabice dnem vzhůru', 'middle')
    + f'<line x1="{RX + 10}" y1="{RY + 2}" x2="{RX + 46}" y2="{RY + 2}" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{{n}})"/>'
    + f'<text class="lbl" x="{RX + 28}" y="{RY - 8}" text-anchor="middle">letí</text>',
    'Rampa z boku, jako by stěna krabice byla průhledná: hřbet visí v drážce, křídla leží na krabici a ocas drží kolíček.',
    '0 14 374 136')
sy = 82   # osa rampy shora
NAKRESY['rampa'] = svg(56,
    f'<rect x="{RX - 300}" y="{sy - 45}" width="300" height="90" {KAR}/>'
    + f'<rect x="{RX - 240}" y="{sy - 3}" width="241" height="6" fill="#6B4E2A"/>'
    + f'<path d="M{RX - 4} {sy - 24} V{sy + 24}" {GUM} stroke-dasharray="4 4"/>'
    + ''.join(f'<rect x="{RX + 1}" y="{sy + s * 24 - 6}" width="4" height="12" rx="2" fill="{SPEJLE}" stroke="#8C6234" stroke-width="1"/>' for s in (-1, 1))
    + f'<rect x="{rkol - 48:.1f}" y="{sy - 10}" width="50" height="20" fill="#CFAE79" stroke="#9C7442" stroke-width="1"/>'
    + f'<rect x="{rkol - 43:.1f}" y="{sy - 4}" width="43" height="8" rx="1.5" fill="#C9955A" stroke="#8C6234" stroke-width="1.2"/>'
    + f'<rect x="{rkol - 27:.1f}" y="{sy - 6}" width="5" height="12" rx="1.5" fill="{CIN}" stroke="#7D8794" stroke-width="1"/>'
    + dim_h(RX - 300, RX, 26, 'aspoň 50 cm')
    + dim_h(RX - 240, RX, sy + 24, 'drážka 40 cm, široká 1 cm')
    + dim_v(RX + 24, sy - 24, sy + 24, '') + f'<text class="lbl" x="{RX + 32}" y="{sy + 4}">8 cm</text>'
    + note(rkol - 20, sy + 11, 46, 148, 'kolíček na kartičce', 'start')
    + note(RX - 6, sy + 20, 292, 148, 'gumička pod dnem', 'middle'),
    'Rampa shora. Gumička vede uvnitř krabice napříč drážkou, její konce drží zvenku kousky špejle.',
    '10 8 374 154')

def letadlo_zezadu(x, y):
    """Pohled zezadu: hřbet dolů, křídla mírně do V."""
    return f'<path d="M{x - 62} {y - 14} L{x - 2} {y} L{x} {y + 24} L{x + 2} {y} L{x + 62} {y - 14}" fill="none" stroke="#1B2B4B" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
NAKRESY['vlastovka-ladeni'] = svg(57,
    zeshora(KLUZAK_OBRYS, 70, 34, 0.62)
    + '<rect x="66.5" y="28" width="7" height="19" rx="3.5" fill="none" stroke="#7D8794" stroke-width="2"/>'
    + ''.join(f'<rect x="{x}" y="{34 + 186 * .62:.1f}" width="48" height="{6 * .62:.1f}" fill="{ORANZOVA}"/>' for x in (21, 71))
    + note(75, 38, 112, 28, 'sponka na špičku')
    + note(112, 34 + 189 * .62, 150, 140, 'zadní okraj křídel')
    + '<text class="lbl" x="154" y="157">ohnout kousek nahoru</text>'
    + '<text class="hint" x="250" y="66" text-anchor="middle">zezadu</text>'
    + letadlo_zezadu(250, 92)
    + '<path d="M188 78 v-9 M312 78 v-9" stroke="#F08A24" stroke-width="3" stroke-linecap="round"/>',
    'Ladění: sponka na špičce, oranžově ohnutý zadní okraj. Při pohledu zezadu mají být obě křídla stejně vysoko.',
    '10 12 330 152')

# --- hotová letadla: jak to má vypadat ---
def hotove(n, vrstvy, dovnitr, x, m, popis, zezadu=letadlo_zezadu, **tvar):
    return svg(n,
        prostorove(vrstvy, x, 74, m, dovnitr, **tvar)
        + '<line x1="232" y1="22" x2="232" y2="168" stroke="#C9D2DE" stroke-width="1"/>'
        + '<text class="hint" x="290" y="32" text-anchor="middle">zezadu</text>'
        + f'<g transform="translate(290 62) scale(.68)">{zezadu(0, 0)}</g>'
        + '<line x1="244" y1="46" x2="336" y2="46" stroke="#8A939F" stroke-width="1" stroke-dasharray="3 3"/>'
        + '<text class="hint" x="290" y="104" text-anchor="middle">zespodu</text>'
        + prostorove(vrstvy, 336 if dovnitr else 330, 128, m * (.41 if dovnitr else .44), dovnitr, 24, -32, 12, 0, **tvar),
        popis, '0 18 344 154')
NAKRESY['kluzak-hotovy'] = hotove(60, KLUZAK_STAV[4], False, 208, 1.0,
    'Hotový kluzák: široká křídla jsou shora hladká, špička je tupá a zámeček je vidět zespodu na hřbetu. Obě křídla jsou stejně vysoko.')
NAKRESY['krouzky-slepeni'] = svg(61,
    f'<rect x="20" y="40" width="150" height="15" fill="{PAPIR_RUB}" stroke="#1B2B4B" stroke-width="1.3"/>'
    + f'<rect x="20" y="104" width="78" height="15" fill="{PAPIR_RUB}" stroke="#1B2B4B" stroke-width="1.3"/>'
    + dim_h(20, 170, 32, '25 cm') + dim_h(20, 98, 96, '13 cm')
    + '<text class="lbl" x="176" y="52">2,5 cm</text><text class="lbl" x="104" y="116">2,5 cm</text>'
    + ''.join(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#1B2B4B" stroke-width="2.5" marker-end="url(#sip{{n}})"/>' for x1, x2, y in ((222, 250, 48), (150, 250, 112)))
    + ''.join(f'<path d="M{290 - 7} {y - rr} A{rr * .4:.1f} {rr} 0 0 0 {290 - 7} {y + rr} L{290 + 8} {y + rr} A{rr * .4:.1f} {rr} 0 0 0 {290 + 8} {y - rr} Z" fill="{PAPIR_RUB}" stroke="#1B2B4B" stroke-width="1.3"/>'
              f'<ellipse cx="{290 + 8}" cy="{y}" rx="{rr * .4:.1f}" ry="{rr}" fill="#fff" stroke="#1B2B4B" stroke-width="1.3"/>'
              f'<rect x="{290 - 8}" y="{y + rr - 3}" width="17" height="6" fill="#fff" opacity=".85" stroke="#9AA6B8" stroke-width="1"/>' for y, rr in ((48, 24), (112, 12.5)))
    + note(292, 129, 284, 148, 'konce slepit izolepou', 'middle'),
    'Z každého proužku jeden kroužek. Konce se kousek překrývají.',
    '10 14 344 152')

# --- tryskáč: A–C jako šipka, pak se papír třikrát otáčí ---
def otocit(x, y):
    """Značka „otočte na druhou stranu“ vedle písmene kroku: smyčka se šipkou."""
    return (f'<path d="M{x} {y} H{x + 13} C{x + 27} {y} {x + 24} {y - 13} {x + 16} {y - 10} C{x + 9} {y - 7} {x + 14} {y} {x + 25} {y} H{x + 34}" '
            f'fill="none" stroke="{ORANZOVA}" stroke-width="2.2" stroke-linecap="round"/>'
            f'<path d="M{x + 32} {y - 4.5} L{x + 40} {y} L{x + 32} {y + 4.5} Z" fill="{ORANZOVA}"/>')
NAKRESY['tryskac-1'] = svg(67,
    skladacka(SIPKA_STAV[0], 55, 44, M) + stred(55, 44, 0, 297)
    + ohyb(55, 44, M, ((0, 0), (105, 105)), ((0, 0), (-105, 105)))
    + ohni(14, 50, 46, 84, -6) + ohni(96, 50, 64, 84, 6)
    + skladacka(SIPKA_STAV[1], 170, 44, M) + ohyb(170, 44, M, ((0, 0), (105, 105 / T225)), ((0, 0), (-105, 105 / T225)))
    + ohni(130, 98, 162, 118, -6) + ohni(210, 98, 178, 118, 6)
    + skladacka(SIPKA_STAV[2], 285, 44, M) + ohyb(285, 44, M, ((-16, 10), (16, 10)))
    + ohni(292, 38, 292, 60, 10)
    + krok(14, 14, 'A', 'rohy', 'ke středu') + krok(129, 14, 'B', 'okraje', 'ke středu') + krok(244, 14, 'C', 'špičku', '1 cm dolů'),
    'Začátek je stejný jako u šipky.',
    '0 0 340 176')
TY = 46 - 10 * M   # horní okraj papíru v nákresu tryskac-2
NAKRESY['tryskac-2'] = svg(68,
    skladacka(TR_Z1, 55, TY, M) + ohyb(55, TY, M, ((-62, TR_F), (62, TR_F)))
    + ohni(62, 54, 62, 160, 16)
    + skladacka(TR_S2, 170, TY, M) + ohyb(170, TY, M, ((0, TR_F), (103, TR_F + 103)), ((0, TR_F), (-103, TR_F + 103)))
    + ohni(203, 101, 178, 131, 6) + ohni(137, 101, 162, 131, -6)
    + skladacka(TR_Z3, 285, TY, M) + ohyb(285, TY, M, ((-43, TR_V), (43, TR_V)))
    + ohni(290, 160, 290, 88, -18)
    + krok(14, 14, 'D', 'špičku na', 'zadní okraj') + krok(129, 14, 'E', 'nové rohy', 'ke středu') + krok(244, 14, 'F', 'špičku', 'zase dopředu')
    + otocit(6, 54) + otocit(121, 54) + otocit(236, 54),
    'Oranžová smyčka znamená: nejdřív papír otočte na druhou stranu.',
    '0 0 340 180')
TO = obrys(TR_S4)
NAKRESY['tryskac-3'] = svg(69,
    skladacka(TR_S4, 56, 46 - TO[0][1] * M, M) + ohyb(56, 46 - TO[0][1] * M, M, ((0, TO[0][1]), (0, 297)))
    + ohni(20, 136, 92, 136, 20)
    + krok(14, 14, 'G', 'v půli k sobě') + otocit(6, 40)
    + bok(TR_Z4, 330, 106, 0.8) + ohyb(330, 106, 0.8, ((-197, -HRBET), (-50, -HRBET)))
    + ohni(196, 34, 196, 124, 18)
    + dim_v(160, 106 - HRBET * 0.8, 106, '2,5 cm')
    + '<text class="hint" x="236" y="121">hřbet</text><text class="hint" x="332" y="121" text-anchor="end">špička</text>'
    + krok(222, 14, 'H', 'křídla dolů', 'na obě strany'),
    'Sklady se schovají dovnitř. Křídla ohněte 2,5 cm nad hřbetem.',
    '0 0 340 146')
def tryskac_zezadu(x, y):
    """Pohled zezadu: křídla do V a konce ohnuté nahoru."""
    return (f'<path d="M{x - 50} {y - 11} L{x - 2} {y} L{x} {y + 19} L{x + 2} {y} L{x + 50} {y - 11}" fill="none" stroke="#1B2B4B" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
            + f'<path d="M{x - 50} {y - 11} v-12 M{x + 50} {y - 11} v-12" stroke="{ORANZOVA}" stroke-width="3.4" stroke-linecap="round"/>')
TK = 105 - TR_KONCE   # tady se ohýbá konec křídla
def kridla_shora(vrstvy, x, y, m, od=HRBET, do=200, barva=None):
    """Křídla shora i se sklady; od–do je vzdálenost od hřbetu, barva přebarví všechny vrstvy."""
    t = ''
    for z in (-1, 1):
        for body, rub in vrstvy:
            c = _pulka(body, (od, 0), (od, 300), False)
            c = c and _pulka(c, (do, 0), (do, 300), True)
            if c:
                t += ('<polygon points="' + ' '.join(f'{x + z * (px - HRBET + 1) * m:.1f},{y + py * m:.1f}' for px, py in c)
                      + f'" fill="{barva or (PAPIR_RUB if rub else PAPIR)}" stroke="#1B2B4B" stroke-width="1.3" stroke-linejoin="round"/>')
    return t
KY = 34 - TO[0][1] * .66
NAKRESY['tryskac-konce'] = svg(70,
    f'<line x1="90" y1="34" x2="90" y2="{KY + 297 * .66:.1f}" stroke="#1B2B4B" stroke-width="3.5" stroke-linecap="round"/>'
    + kridla_shora(TR_S4, 90, KY, .66, do=TK) + kridla_shora([(telo_obrysu(TO), True)], 90, KY, .66, od=TK, barva='#FBD9B0')
    + ohyb(90, KY, .66, *(((z * (TK - HRBET + 1), TR_F + TK - 6), (z * (TK - HRBET + 1), 303)) for z in (-1, 1)))
    + note(90 + (106 - HRBET) * .66, 150, 176, 138, 'tenhle proužek') + '<text class="lbl" x="180" y="155">1,5 cm nahoru</text>'
    + '<text class="hint" x="250" y="34" text-anchor="middle">zezadu</text>'
    + tryskac_zezadu(250, 80),
    'Ohyb vede rovnoběžně s hřbetem.',
    '10 22 330 154')
NAKRESY['tryskac-hotovy'] = hotove(71, TR_S4, True, 214, 0.95,
    'Hotový tryskáč: úzký nos, široká křídla a ohnuté konce.',
    tryskac_zezadu, konce=TR_KONCE, rub=TR_Z4)

# malé obrázky do rozcestníku lekce, všechny ve stejném výřezu
NV = '0 0 200 110'
NAKRESY['nahled-sipka'] = svg(62, prostorove(SIPKA_STAV[3], 190, 62, 0.66, True), 'Hotová šipka', NV)
NAKRESY['nahled-kluzak'] = svg(63, prostorove(KLUZAK_STAV[4], 178, 60, 0.82, False), 'Hotový kluzák', NV)
NAKRESY['nahled-tryskac'] = svg(72, prostorove(TR_S4, 184, 60, 0.8, True, konce=TR_KONCE, rub=TR_Z4), 'Hotový tryskáč', NV)
NAKRESY['nahled-krouzky'] = svg(64, krouzkovy(20, 88, 8), 'Hotový kroužkový kluzák', NV)
NAKRESY['nahled-ladeni'] = svg(65,
    letadlo_zezadu(100, 58) + '<path d="M38 44 v-10 M162 44 v-10" stroke="#F08A24" stroke-width="4" stroke-linecap="round"/>',
    'Vlaštovka zezadu s ohnutým okrajem křídel', NV)
NAKRESY['nahled-prak'] = svg(66, prak_3d(76, 12, 5), 'Hotový prak', NV)

NAKRESY['vlastovky'] = svg(58,
    prostorove(SIPKA_STAV[3], 166, 46, 0.56, True) + prostorove(KLUZAK_STAV[4], 322, 50, 0.68, False)
    + prostorove(TR_S4, 158, 150, 0.66, True, konce=TR_KONCE, rub=TR_Z4)
    + krouzkovy(196, 190, 6.4)
    + ''.join(f'<text class="lbl" x="{x}" y="{y}" text-anchor="middle">{t}</text>' for x, y, t in
              ((80, 112, 'šipka'), (258, 112, 'kluzák'), (80, 226, 'tryskáč'), (262, 226, 'kroužkový kluzák'))),
    'Čtyři letadla, která jdou složit: šipka, kluzák se zámečkem, tryskáč a kroužkový kluzák',
    '0 8 340 226')


def letadlo_3d(druh):
    """Pravá polovina papíru, vrstvy odspodu. Levou prohlížeč zrcadlí.
    Osa ohybu je orientovaná tak, aby pohyblivá část ležela vpravo.
    """
    if druh == 'krouzky':
        return {}

    def cast(vrstvy, a, b, vlevo):
        return [([(round(x, 5), round(y, 5)) for x, y in c], rub)
                for body, rub in vrstvy if (c := _pulka(body, a, b, vlevo))]

    def pul(vrstvy):
        return cast(vrstvy, (0, 0), (0, 297), False)

    def rozdel(vrstvy, a, b):
        return dict(osa=[a, b], pevna=cast(vrstvy, a, b, True), volna=cast(vrstvy, a, b, False))

    def svisle(vrstvy, x):
        casti = rozdel(vrstvy, (x, 0), (x, 297))
        casti['osa'][0] = (x, min(y for body, _ in casti['volna'] for u, y in body if abs(u-x)<.001))
        return casti

    list_, rohy, okraje, trup = map(pul, SIPKA_STAV)
    data = dict(list=list_, rohy=rozdel(list_, *ROHY[:2]))
    if druh == 'kluzak':
        zamek = dict(osa=[ZAMEK_OSA[0], (0, ZAMEK_Y)], pevna=pul(ZAMEK_PEVNE),
                     volna=pul(ZAMEK_VOLNE))
        data.update(trojuhelnik=rozdel(rohy, (0, 105), (105, 105)),
                    noveRohy=rozdel(pul(KLUZAK_STAV[2]), *ZAMEK[:2]), zamek=zamek)
        trup = pul(otoc(KLUZAK_STAV[4]))
    else:
        data.update(okraje=rozdel(rohy, (0, 0), (105, 105 / T225)),
                    spicka=rozdel(okraje, (0, 10), (10 * T225, 10)))
    if druh == 'tryskac':
        zpet = rozdel(pul(TR_Z3[-TR_UVNITR:]), (TR_V-TR_F, TR_V), (0, TR_V))
        zpet['pevna'] = pul(TR_Z3[:-TR_UVNITR]) + zpet['pevna']
        data.update(dozadu=rozdel(pul(TR_Z1), (0, TR_F), (TR_F*T225, TR_F)),
                    rohyTryskace=rozdel(pul(TR_S2), (0, TR_F), (105, TR_F+105)), zpet=zpet)
        trup = pul(TR_S4)
    data.update(trup=trup, kridla=svisle(trup, HRBET), nos=min(y for body, _ in trup for _, y in body))
    if druh == 'tryskac':
        data['konce'] = svisle(data['kridla']['volna'], TK)
    return data


def tisk_letadel():
    """Pro každou animaci jeden list A4 se stejným pořadím kroků."""
    inkoust, modra, svetla = '#1B2B4B', '#8FB9F3', '#E4EEFC'

    def text(x, y, s, velikost=14, vaha=450, kotva='start', barva=inkoust):
        return (f'<text x="{x}" y="{y}" text-anchor="{kotva}" fill="{barva}" '
                f'font-size="{velikost}" font-weight="{vaha}">{s}</text>')

    def titulek(x, y, cislo, nazev, *radky):
        return (f'<ellipse cx="{x+14}" cy="{y}" rx="14" ry="12.5" fill="#E8487A" '
                f'transform="rotate(-9 {x+14} {y})"/>'
                + text(x+14, y+5, cislo, 16, 800, 'middle', 'white')
                + text(x+36, y+6, nazev, 17, 800)
                + ''.join(text(x, y+34+i*18, r) for i, r in enumerate(radky)))

    def krok_listu(x, y, cislo, nazev, *radky):
        return titulek(x, y, cislo, nazev, *radky) + kroky[cislo-1][1]

    def predel(cesta):
        return f'<path d="{cesta}" fill="none" stroke="#C9D5E4" stroke-width="1.3"/>'

    def dalsi(x, y):
        return (f'<path d="M{x-13} {y}h26m-8-8 8 8-8 8" stroke="#2F6FE0" fill="none" '
                'stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>')

    def vyska(x, y, h, popis):
        return (f'<path d="M{x} {y}v{h}m-5 0h10m-10 {-h}h10" stroke="{inkoust}" stroke-width="1.4"/>'
                + text(x, y-9, popis, 15, 750, 'middle'))

    def detail(x, y, po):
        # Výřez horních 32 mm papíru ve stejném měřítku před ohybem a po něm.
        vrstvy = [(_pulka(body, (-100, 32), (100, 32), False), rub)
                  for body, rub in SIPKA_STAV[3 if po else 2]]
        return (skladacka([(c, rub) for c, rub in vrstvy if c], x, y, 4, modra)
                + f'<path d="M{x-54} {y+128}h108" stroke="white" stroke-width="2.5"/>'
                + f'<path d="M{x-53} {y+128}h106" stroke="#748DB1" stroke-dasharray="3 4"/>')

    def sevreni(x, y):
        # V průběhu přehybu je ještě vidět dovnitř. Bližší polovinu odlišíme odstínem.
        uhel, otoceni, sklon = map(math.radians, (45, 35, 22))
        def bod(px, py, strana):
            u = strana * px * math.cos(uhel)
            v = py - 10
            a = u * math.cos(otoceni) - v * math.sin(otoceni)
            b = u * math.sin(otoceni) + v * math.cos(otoceni)
            return x + a*.67, y + (b*math.cos(sklon) - px*math.sin(uhel)*math.sin(sklon))*.67
        casti = ''
        vrstvy = letadlo_3d('sipka')['trup']
        for strana in (-1, 1):
            lic, opacna = (PAPIR, PAPIR_RUB) if strana < 0 else (svetla, modra)
            for body, rub in vrstvy:
                body_2d = ' '.join('%.1f,%.1f' % bod(px, py, strana) for px, py in body)
                barva = opacna if rub else lic
                casti += (f'<polygon points="{body_2d}" fill="{barva}" stroke="{inkoust}" '
                          'stroke-width="1.4" stroke-linejoin="round"/>')
        return casti

    # List A4 je ve všech prvních třech obrázcích stejně velký.
    m = .55
    rohy = prehyb(LIST, (0, 0), (-105, 105), (-105, 0))
    okraje = prehyb(SIPKA_STAV[1], (0, 0), (-297*T225, 297), (-105, 110))
    kroky = [
        ('41 208 140 180',
            skladacka(LIST, 111, 216, m)
            + ohyb(111, 216, m, ((0, 0), (0, 297)))
            + ohni(161, 290, 61, 290, -51)
            + '<g stroke-dasharray="5 4">' + ohni(61, 309, 161, 309, -51) + '</g>'),
        ('290 208 140 180',
            skladacka(rohy, 360, 216, m)
            + '<path d="M360 274v105" stroke="#7388A5" stroke-width="1.3" stroke-dasharray="3 4"/>'
            + ohyb(360, 216, m, ROHY[:2]) + ohni(411, 222, 365, 269, 20)),
        ('538 208 140 180',
            skladacka(okraje, 608, 216, m)
            + '<path d="M608 298v81" stroke="#7388A5" stroke-width="1.3" stroke-dasharray="3 4"/>'
            + ohyb(608, 216, m, ((0, 0), (105, 105/T225))) + ohni(660, 281, 615, 296, 23)),
        ('1 490 334 186',
            detail(72, 518, False) + detail(264, 518, True)
            + ohyb(72, 558, 1, ((-18, 0), (18, 0))) + ohni(65, 519, 65, 596, -68)
            + vyska(113, 518, 40, '1 cm') + predel('M76 518H108 M91 558H108')
            + dalsi(171, 585)
            + text(72, 664, 'Před ohybem', 14, 600, 'middle') + text(264, 664, 'Po ohybu', 14, 600, 'middle')),
        ('377 494 340 186',
            skladacka(SIPKA_STAV[3], 443, 502, .55)
            + ohyb(443, 502, .55, ((0, 10), (0, 297)))
            + ohni(399, 648, 435, 640, 24) + ohni(487, 648, 451, 640, -24)
            + dalsi(534, 564) + sevreni(710, 515)),
        ('1 796 340 205',
            bok(SIPKA_STAV[3], 332, 902, .90, hladky=True)
            + ohyb(332, 902, .90, ((-287, -HRBET), (10-HRBET/T225, -HRBET)))
            + vyska(40, 879.5, 22.5, '2,5 cm') + predel('M45 879.5H70 M45 902H70')
            + ohni(113, 821, 113, 920, 58)
            + text(193, 925, 'hřbet', 14, 650, 'middle')
            + text(7, 973, 'Zezadu', 14, 650)
            + '<path d="M118 942l5 52 5-52 M230 994l25-48 2 17 2-17 25 48" '
              f'fill="none" stroke="{inkoust}" stroke-width="2.7" stroke-linejoin="round" stroke-linecap="round"/>'
            + ohni(110, 946, 95, 979, -32) + ohni(136, 946, 151, 979, 32)
            + dalsi(192, 967)),
        ('378 796 340 205',
            prostorove(SIPKA_STAV[3], 697, 819, 1.02, True, -31, 42, 11, 5, barva_rubu=modra)
            + text(387, 973, 'Zezadu', 14, 650)
            + '<path d="M489 954h204" stroke="#7186A2" stroke-width="1.3" stroke-dasharray="4 4"/>'
            + '<g transform="translate(591 974) scale(1.38 .83)">' + letadlo_zezadu(0, 0) + '</g>'),
    ]

    obsah = (
        '<path d="M0 3H720" stroke="#E8487A" stroke-width="6"/>'
        + text(0, 52, 'Šipka', 38, 800)
        + text(126, 48, '1 list papíru A4 a pravítko', 16, 600)
        + prostorove(SIPKA_STAV[3], 707, 35, .50, True, -30, 42, 11, 6)
        + ohyb(0, 85, 1, ((0, 0), (36, 0))) + text(45, 90, 'místo ohybu', 14, 600)
        + ohni(163, 90, 197, 90, 20) + text(209, 90, 'směr přehnutí', 14, 600)
        + f'<rect x="337" y="77" width="21" height="15" rx="2" fill="{PAPIR_RUB}" stroke="{inkoust}"/>'
        + text(368, 90, 'rub papíru', 14, 600)
        + predel('M0 110H720 M236 127V380 M484 127V380 M0 399H720 M360 421V675 M0 695H720 M360 717V991')
        + krok_listu(0, 141, 1, 'Vyznačte střed', 'Přeložte papír podélně napůl.', 'Ohyb uhlaďte a list otevřete.')
        + krok_listu(250, 141, 2, 'Složte rohy', 'Oba horní rohy přehněte tak,', 'aby se okraje sešly uprostřed.')
        + krok_listu(499, 141, 3, 'Přehněte okraje', 'Přiložte i oba šikmé okraje', 'ke středu. Ohyby uhlaďte.')
        + krok_listu(0, 432, 4, 'Otupte špičku', 'Od špičky odměřte 1 cm. Všechny vrstvy', 'přehněte najednou dolů, ať špička nepíchá.')
        + krok_listu(380, 432, 5, 'Schovejte sklady dovnitř', 'Zvedněte obě poloviny k sobě podél středu.', 'Položte šipku na bok, špičkou doprava.')
        + krok_listu(0, 728, 6, 'Ohněte křídla', 'Odměřte 2,5 cm od spodní hrany. Ohněte', 'křídlo dolů. Totéž udělejte na druhé straně.')
        + krok_listu(380, 728, 7, 'Rozevřete křídla', 'Držte šipku za hřbet. Křídla rozevřete do', 'mírného V. Oba konce mají být stejně vysoko.')
        + predel('M0 1007H720')
    )
    paticka = 'Bastlířská dílna · bastleni.oram.cz/papirove-vlastovky/'
    listy = {'sipka-tisk': svg(75, obsah, paticka, '0 0 720 1012')}

    def list_a4(cislo, jmeno, nazev, barva, nahled, radky, potreby='1 list papíru A4 a pravítko'):
        list_ = (f'<path d="M0 3H720" stroke="{barva}" stroke-width="6"/>'
                 + text(0, 51, nazev, 35, 800) + text(0, 86, potreby, 16, 600) + nahled)
        h = 896 / len(radky)
        n = 0
        for r, rada in enumerate(radky):
            y = 110 + r*h
            w = 720/len(rada)
            list_ += predel(f'M0 {y}h720')
            for i, (nadpis, veta, pokyn, obrazek) in enumerate(rada):
                n += 1
                x = w*i
                if i:
                    list_ += predel(f'M{x} {y+14}v{h-28}')
                list_ += titulek(x+10, y+28, n, nadpis, veta, pokyn)
                vyrez, kresba = obrazek
                list_ += (f'<svg x="{x+10}" y="{y+90}" width="{w-20}" height="{h-102}" '
                          f'viewBox="{vyrez}">{kresba}</svg>')
        list_ += predel('M0 1007H720')
        listy[jmeno+'-tisk'] = svg(cislo, list_.replace('#E8487A', barva), paticka, '0 0 720 1012')

    def ze_sipky(i):
        return kroky[i-1]

    def shora(vrstvy, osy, sipky, zacatek=0):
        kresba = skladacka(vrstvy, 0, 0, 1) + ohyb(0, 0, 1, *osy)
        kresba += ''.join(ohni(*s) for s in sipky)
        if zacatek < 20:
            kresba = kresba.replace('stroke-width="1.3"', 'stroke-width="2.3"').replace('stroke-width="1.8"', 'stroke-width="3"')
        return f'-113 {zacatek-6} 226 {309-zacatek}', kresba

    def z_boku(vrstvy, zacatek):
        delka = 297 - obrys(vrstvy)[0][1]
        return ('0 0 280 150', bok(vrstvy, 265, 113, 1)
                + ohyb(265, 113, 1, ((-delka, -25), (zacatek-delka, -25)))
                + vyska(39, 88, 25, '2,5 cm') + ohni(115, 34, 115, 137, 45))

    stred_listu = ('Vyznačte střed', 'Přeložte papír podélně napůl.', 'Uhlaďte ho a zase otevřete.', ze_sipky(1))
    rohy_listu = ('Složte rohy', 'Přiložte oba horní rohy', 'ke středové čáře.', ze_sipky(2))
    zam = KLUZAK_STAV
    list_a4(83, 'kluzak', 'Kluzák se zámečkem', '#2F6FE0', prostorove(zam[4], 704, 50, .64, False), [
        [stred_listu, rohy_listu,
         ('Špičku dolů', 'Sklopte celý trojúhelník.', 'Hrot leží na středové čáře.',
          shora(zam[1], [((-105,105),(105,105))], [(6,10,6,202,52)]))],
        [('Nové rohy', 'Rohy spojte na středu', '2,5 cm nad hrotem.',
          shora(zam[2], [ZAMEK[:2], [(-x,y) for x,y in ZAMEK[:2]]],
                [(s*97,113,s*8,180,s*22) for s in (-1,1)], 105)),
         ('Zámeček', 'Volnou špičku přehněte', 'nahoru přes oba rohy.',
          shora(zam[3], [ZAMEK_OSA], [(0,210,0,2 * ZAMEK_Y - 210,-40)], 105)),
         ('Zámek venku', 'Otočte list zámečkem dolů.', 'Zvedněte půlky k sobě.',
          shora(otoc(zam[4]), [((0,105),(0,297))], [(-92,235,-7,235,38),(92,235,7,235,-38)], 105))],
        [('Ohněte křídla', 'Na obou stranách ohněte křídla dolů.', 'Hřbet nechte vysoký 2,5 cm.', z_boku(zam[4], 188)),
         ('Rozevřete křídla', 'Zvedněte křídla do mírného V. Zezadu', 'ověřte, že jsou obě stejně vysoko.',
          ('0 0 300 185', prostorove(zam[4], 270, 69, 1.06, False)
           + text(12,164,'Zezadu',14,650) + letadlo_zezadu(184,158)))],
    ])

    list_a4(84, 'tryskac', 'Tryskáč', '#A06B38', prostorove(TR_S4,703,52,.65,True,konce=TR_KONCE,rub=TR_Z4), [
        [stred_listu, rohy_listu, ('Šikmé okraje', 'Přiložte je znovu ke středu.', 'Všechny ohyby uhlaďte.', ze_sipky(3))],
        [('Otupte špičku', 'Přehněte 1 cm špičky dolů,', 'ať nepíchá.', ze_sipky(4)),
         ('Špičku dozadu', 'Otočte list. Přiložte špičku', 'k zadnímu okraji.',
          shora(TR_Z1, [((-64,TR_F),(64,TR_F))], [(0,16,0,289,63)], 10)),
         ('Nové rohy', 'Otočte list. Nové horní rohy', 'přiložte ke středu.',
          shora(TR_S2, [((0,TR_F),(s*105,TR_F+105)) for s in (-1,1)],
                [(s*58,160,s*6,211,s*24) for s in (-1,1)], TR_F))],
        [('Špičku dopředu', 'Otočte list. Ohněte špičku', 'tam, kde vyčnívá zpod rohů.',
          shora(TR_Z3, [((-45,TR_V),(45,TR_V))], [(0,291,0,169,-36)], TR_F)),
         ('Sklady dovnitř', 'Otočte list sklady nahoru.', 'Přeložte ho v půli k sobě.',
          shora(TR_S4, [((0,TO[0][1]),(0,297))], [(-84,266,82,266,48)], TO[0][1])),
         ('Křídla dolů', 'Na obou stranách nechte', 'hřbet vysoký 2,5 cm.', z_boku(TR_Z4,147))],
        [('Rozevřete křídla', 'Uchopte hřbet zespodu. Křídla rozevřete', 'do mírného V a srovnejte je.',
          ('0 0 285 132', prostorove(TR_S4,260,62,1.02,True,rub=TR_Z4))),
         ('Konce nahoru', 'Na krajích ohněte nahoru 1,5 cm široký', 'proužek. Tryskáč házejte jen rukou.',
          ('0 0 302 143', kridla_shora(TR_S4,75,-62,.66,do=TK)
           + kridla_shora([(telo_obrysu(TO), True)],75,-62,.66,od=TK,barva='#FBD9B0')
           + ohyb(75,-62,.66,*(((s*66,243),(s*66,297)) for s in (-1,1)))
           + tryskac_zezadu(225,74) + text(225,119,'Zezadu',15,650,'middle')))],
    ])

    def krouzek(x, y, r):
        return (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.49}" fill="{PAPIR_RUB}" stroke="{inkoust}" stroke-width="1.6"/>'
                + f'<ellipse cx="{x}" cy="{y+25}" rx="{r}" ry="{r*.49}" fill="white" stroke="{inkoust}" stroke-width="1.6"/>'
                + f'<path d="M{x-r} {y}v25a{r} {r*.49} 0 0 0 {2*r} 0v-25a{r} {r*.49} 0 0 1 {-2*r} 0" fill="{modra}" stroke="{inkoust}" stroke-width="1.6"/>'
                + f'<rect x="{x-9}" y="{y+.49*r-3}" width="18" height="31" fill="#FFE4A9" stroke="#996129"/>')

    list_a4(85, 'krouzky', 'Kroužkový kluzák', '#C26712', krouzkovy(526,89,8.5), [
        [('Vystřihněte dva proužky', 'Oba jsou široké 2,5 cm. Kratší měří 13 cm,', 'delší 25 cm.',
          ('0 0 328 190', f'<rect x="53" y="46" width="130" height="25" fill="{modra}" stroke="{inkoust}"/>'
           + f'<rect x="53" y="136" width="250" height="25" fill="{PAPIR_RUB}" stroke="{inkoust}"/>'
           + dim_h(53,183,24,'13 cm') + dim_h(53,303,114,'25 cm')
           + vyska(28,46,25,'2,5 cm') + vyska(28,136,25,'2,5 cm'))),
         ('Slepte kroužky', 'Proužky stočte. Konce nechte asi 1 cm', 'přes sebe a přelepte je izolepou.',
          ('0 0 310 180', krouzek(63,80,40)+krouzek(208,80,80)+text(63,170,'Přední',15,650,'middle')+text(208,170,'Zadní',15,650,'middle')))],
        [('Přilepte je na brčko', 'Oba kroužky stojí nad brčkem. Přilepte je', 'izolepou na konce, malý dopředu.',
          ('0 0 330 210', krouzkovy(20,147,13)+dim_h(20,280,185,'aspoň 18 cm')+dalsi(307,148)+text(306,129,'letí',14,650,'middle'))),
         ('Zkontrolujte je zezadu', 'Oba kroužky srovnejte nad brčkem.', 'Házejte malým kroužkem dopředu.',
          ('0 0 300 212', f'<g stroke="{inkoust}" fill="none" stroke-width="3"><circle cx="150" cy="96" r="87"/>'
           '<circle cx="150" cy="139.5" r="43.5"/></g><circle cx="150" cy="191" r="7" stroke="#2F6FE0" stroke-width="3" fill="white"/>'
           '<path d="M150 0V205" stroke="#7186A2" stroke-dasharray="4 4" stroke-width="1.5"/>'))],
    ], 'Papír, brčko, izolepa, nůžky a pravítko')
    return listy


NAKRESY.update(tisk_letadel())
