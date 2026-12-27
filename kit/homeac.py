import sys, math
# icy white-blue + cyan + deep navy
PAL = ((240, 247, 252), (8, 145, 178), (12, 38, 74), (14, 30, 52), (90, 108, 125), (200, 222, 236), (226, 240, 249), (120, 175, 205))
HTAG = 'HOW IT WORKS'; FIRST = 'a1'; OUT = 'ascenes'; CTA_T = [0.5, 1.7, 2.9]
exec(open('/home/claude/work/base.py').read())
_ms = open('/home/claude/work/minutes.py').read()
exec(_ms[_ms.index('def zoomed'):_ms.index('def chatbox')])
TAG = 'كيف يعمل المكيف المنزلي؟'; RED = (220, 38, 38); ORG = (234, 120, 30); ICE = (59, 130, 246); LIB = (125, 190, 240); GRN = (22, 150, 100)

def make_bga():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for k in range(0, H + 200, 140):
        pts = [(x, k + 30 * math.sin(x / 180 + k)) for x in range(0, W + 30, 30)]; d.line(pts, fill=GRIDC + (22,), width=3)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-300, -250, 600, 600), fill=220); gd.ellipse((W - 500, 1350, W + 350, 2250), fill=255)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12))); b.alpha_composite(bl); return b
BGV = make_bga()

def lerp(a, b, q): return tuple(int(a[i] + (b[i] - a[i]) * q) for i in range(3))
def snow(size=160, col=ICE):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n / 2
    for k in range(6):
        a = k * math.pi / 3; x, y = c + math.cos(a) * n * 0.45, c + math.sin(a) * n * 0.45; d.line((c, c, x, y), fill=col + (255,), width=int(0.07 * n))
        for f in (0.6,):
            mx, my = c + math.cos(a) * n * 0.45 * f, c + math.sin(a) * n * 0.45 * f
            for s in (-1, 1):
                b = a + s * 0.7; d.line((mx, my, mx + math.cos(b) * n * 0.14, my + math.sin(b) * n * 0.14), fill=col + (255,), width=int(0.06 * n))
    return im.resize((size, size), Image.LANCZOS)
def thermo(size, q, col):
    S = 4; w, h = int(size * 0.42) * S, size * S; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((w * 0.3, 0, w * 0.7, h * 0.8), w * 0.2, fill=WHT + (255,), outline=NAV + (255,), width=3 * S)
    d.ellipse((w * 0.08, h * 0.68, w * 0.92, h), fill=col + (255,), outline=NAV + (255,), width=3 * S)
    top = h * 0.75 - h * 0.62 * q; d.rounded_rectangle((w * 0.4, top, w * 0.6, h * 0.82), w * 0.1, fill=col + (255,))
    return im.resize((w // S, h // S), Image.LANCZOS)

# ---------- the AC cycle diagram
WX = 540; Y0, Y1 = 760, 1330
LOOP = [(230, Y1), (230, Y0), (840, Y0), (840, Y1), (230, Y1)]
SEGC = [RED, ORG, ICE, LIB]  # compressor->cond, cond->evap (valve), evap->down, back
def seg_col(s):
    # s in [0,1) along loop length
    L = poly_len(LOOP); acc = 0
    for i in range(4):
        l = math.dist(LOOP[i], LOOP[i + 1])
        if s * L <= acc + l:
            if i == 1:  # top pipe: valve at x=660 -> warm to cold
                x = LOOP[1][0] + (s * L - acc); return ORG if x < 640 else ICE
            return SEGC[i]
        acc += l
    return LIB
def at(s):
    L = poly_len(LOOP); d0 = (s % 1) * L; acc = 0
    for i in range(4):
        l = math.dist(LOOP[i], LOOP[i + 1])
        if d0 <= acc + l:
            q = (d0 - acc) / l; return (LOOP[i][0] + (LOOP[i + 1][0] - LOOP[i][0]) * q, LOOP[i][1] + (LOOP[i + 1][1] - LOOP[i][1]) * q)
        acc += l
    return LOOP[-1]
def fan(size, ang, col=NAV):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n / 2
    d.ellipse((0, 0, n, n), outline=col + (255,), width=4 * S)
    for k in range(3):
        a = ang + k * 2 * math.pi / 3
        pts = [(c, c), (c + math.cos(a - 0.35) * n * 0.44, c + math.sin(a - 0.35) * n * 0.44), (c + math.cos(a + 0.25) * n * 0.44, c + math.sin(a + 0.25) * n * 0.44)]
        d.polygon(pts, fill=col + (200,))
    d.ellipse((c - 6 * S, c - 6 * S, c + 6 * S, c + 6 * S), fill=col + (255,)); return im.resize((size, size), Image.LANCZOS)
def outdoor(t, hl):
    w, h = 360, 330; im = rrect(w, h, 26, WHT, 255, outline=(RED if hl else LINE) + (255,), ow=6 if hl else 4); d = ImageDraw.Draw(im)
    for x in range(30, w - 30, 22): d.line((x, 30, x, h - 30), fill=LINE + (255,), width=3)
    im.alpha_composite(fan(230, t * 1.6, NAV), ((w - 230) // 2, (h - 230) // 2)); return shadowed(im, 26, 8, 25)
def compressor(hl):
    w, h = 190, 220; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, w - 20, h - 10), 50, fill=(NAV if not hl else RED) + (255,)); d.ellipse((20, 0, w - 20, 70), fill=lerp(NAV if not hl else RED, WHT, 0.25) + (255,))
    d.rounded_rectangle((60, 100, w - 60, 130), 12, fill=WHT + (120,)); return shadowed(im, 50, 8, 25)
def indoor(t, hl):
    w, h = 400, 170; im = rrect(w, h, 40, WHT, 255, outline=(ICE if hl else LINE) + (255,), ow=6 if hl else 4); d = ImageDraw.Draw(im)
    d.rounded_rectangle((30, h - 50, w - 30, h - 30), 10, fill=LINE + (255,)); dot = ICE if hl else GRN; d.ellipse((w - 60, 30, w - 40, 50), fill=dot + (255,))
    return shadowed(im, 40, 8, 25)
def valve(hl):
    im = Image.new('RGBA', (90, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (ORG if hl else NAV) + (255,)
    d.polygon([(5, 15), (45, 45), (5, 75)], fill=c); d.polygon([(85, 15), (45, 45), (85, 75)], fill=c); d.rectangle((40, 0, 50, 45), fill=c); return im
LBL = {}
def lbl(s, col):
    k = (s, col)
    if k not in LBL: LBL[k] = text_img(s, 800, 44, col)
    return LBL[k]
def diagram(fr, t, stage, flow=1.0, a=1.0):
    """stage: 0 none,1 compressor,2 condenser,3 valve,4 evaporator,5 all"""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line((WX, 600, WX, 1480), fill=GRY + (120,), width=8)
    for i in range(4): d.line((LOOP[i], LOOP[i + 1]), fill=SEGC[i] + (90,), width=18)
    d.line(((640, Y0 - 9), (840, Y0 - 9)), fill=ICE + (90,), width=0)
    for k in range(26):
        s = (k / 26 + t * 0.07 * flow) % 1; x, y = at(s); c = seg_col(s); r = 13
        d.ellipse((x - r, y - r, x + r, y + r), fill=c + (255,))
    put(lay, lbl('برّا', GRY), 300, 590); put(lay, lbl('الغرفة', GRY), 800, 590)
    put(lay, outdoor(t, stage == 2), 230, 930); put(lay, compressor(stage == 1), 230, 1270)
    put(lay, indoor(t, stage == 4), 840, 880); put(lay, valve(stage == 3), 650, Y0 - 2)
    if stage >= 1: put(lay, lbl('الكمبريسر', RED if stage == 1 else INK), 230, 1430)
    if stage >= 2: put(lay, lbl('المكثّف', RED if stage == 2 else INK), 230, 700)
    if stage >= 3: put(lay, lbl('صمام التمدد', ORG if stage == 3 else INK), 650, 676)
    if stage >= 4: put(lay, lbl('المبخّر', ICE if stage == 4 else INK), 840, 872)
    put(fr, lay, W / 2, H / 2, a)
def heatwaves(fr, t, x, y, a, col=RED, dirx=-1):
    d = ImageDraw.Draw(fr)
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1; xx = x + dirx * 60 * ph * 2; al = int(200 * a * math.sin(math.pi * ph))
        pts = [(xx + 12 * math.sin(j / 3 + t * 2), y - 100 + j * 10 + k * 60 - 60) for j in range(14)]
        d.line(pts, fill=col + (al,), width=7)
def coldair(fr, t, x, y, a):
    d = ImageDraw.Draw(fr)
    for k in range(4):
        ph = (t * 0.5 + k / 4) % 1; al = int(210 * a * math.sin(math.pi * ph)); yy = y + 30 + 140 * ph
        d.line([(x - 150 + j * 25, yy + 10 * math.sin(j / 2 + t * 2)) for j in range(13)], fill=ICE + (al,), width=6)

def cap(fr, t, a1, a2=None, c2=COR, t0=0.05):
    appear(fr, text_img(a1, 900, 80, INK), W / 2, 300, t, t0, 0.4)
    if a2:
        im = text_img(a2, 800, 62, c2)
        if im.width > 980: im = text_img(a2, 800, int(62 * 980 / im.width), c2)
        appear(fr, im, W / 2, 420, t, t0 + 0.3, 0.4)

# ---- a1 hook
H1 = text_img('تدري إن المكيف…', 900, 110, INK); H2 = text_img('ما يصنع برودة أصلًا؟', 900, 100, COR)
SN = snow(330)
def s_a1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, H1, W / 2, 330); put(fr, H2, W / 2, 480)
    put(fr, SN, W / 2, 960 + 8 * math.sin(t * 1.2), 1, 1, 0)
    q = smooth(prog(t, 0.4 * D, 0.7 * D))
    if q > 0:
        d = ImageDraw.Draw(fr); r = 230; d.ellipse((W / 2 - r, 960 - r, W / 2 + r, 960 + r), outline=RED + (int(255 * q),), width=22)
        a = math.radians(-45); d.line((W / 2 - r * math.cos(a) * q, 960 + r * math.sin(a) * q, W / 2 + r * math.cos(a) * q, 960 - r * math.sin(a) * q), fill=RED + (255,), width=22) if False else d.line((W / 2 + r * 0.7, 960 - r * 0.7, W / 2 + r * 0.7 - 2 * r * 0.7 * q, 960 - r * 0.7 + 2 * r * 0.7 * q), fill=RED + (255,), width=22)
    appear(fr, pillc('إذن وش يسوي؟', NAV, 60), W / 2, 1400, t, 0.75 * D, 0.4)
    stripl(fr, 5); trans(fr, t, D, tin=False); return fr

# ---- a2 moves heat outside
def house():
    w, h = 520, 420; im = Image.new('RGBA', (w, h + 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0, 170), (w / 2, 0), (w, 170)], fill=NAV + (255,)); d.rectangle((40, 160, w - 40, h + 150), fill=WHT + (255,), outline=LINE + (255,), width=5)
    return shadowed(im, 10, 8, 25)
HOUSE = house()
def s_a2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    cap(fr, t, 'يسحب الحرارة من غرفتك', 'ويرميها برّا!')
    put(fr, HOUSE, W / 2 + 140, 1000, smooth(prog(t, 0.05, 0.5)))
    # heat dots inside travel out
    d = ImageDraw.Draw(fr)
    for k in range(10):
        ph = (t * 0.25 + k / 10) % 1; x = W / 2 + 260 - 600 * smooth(ph); y = 1050 + 120 * math.sin(k * 1.7) - 40 * ph
        al = int(255 * min(1, ph * 6) * (1 - max(0, ph - 0.85) * 6) * smooth(prog(t, 0.4, 1)))
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=RED + (max(0, al),))
    tq = 1 - 0.6 * smooth(prog(t, 0.5, 0.7 * D))
    put(fr, thermo(240, tq, lerp(ICE, RED, tq)), W / 2 + 270, 1060, smooth(prog(t, 0.2, 0.6)))
    a = smooth(prog(t, 0.6 * D, 0.6 * D + 0.4))
    if a > 0: put(fr, pillc('نفس فكرة مكيف السيارة', COR, 54), W / 2, 1500, a)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- a3..a6: cycle steps
def s_a3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    cap(fr, t, '1. الكمبريسر', 'يضغط غاز التبريد… فيصير حار جدًا', RED)
    diagram(fr, t, 1, 1.0, smooth(prog(t, 0.1, 0.6)))
    if t > 0.5 * D: heatwaves(fr, t, 120, 1300, smooth(prog(t, 0.5 * D, 0.5 * D + 0.5)))
    stripl(fr, t); trans(fr, t, D); return fr
def s_a4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    cap(fr, t, '2. المكثّف', 'المروحة تطلّع حرارته للهوا اللي برّا', RED)
    diagram(fr, t, 2); heatwaves(fr, t, 70, 960, smooth(prog(t, 0.3, 0.9)))
    appear(fr, pillc('عشان كذا تحس هوا حار جنب الوحدة الخارجية', NAV, 44), W / 2, 1560, t, 0.6 * D, 0.4)
    stripl(fr, t); trans(fr, t, D); return fr
def s_a5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    cap(fr, t, '3. صمام التمدد', 'يخفّف الضغط… فيبرد الغاز بقوة', ORG)
    diagram(fr, t, 3)
    a = smooth(prog(t, 0.4 * D, 0.4 * D + 0.5))
    if a > 0: put(fr, pillc('من حار… إلى بارد جدًا', ORG, 50), W / 2, 1560, a)
    side_photo(fr, t, 1180, 0.5 * D)
    stripl(fr, t); trans(fr, t, D); return fr
def drops(fr, t, x, y, a):
    d = ImageDraw.Draw(fr)
    for k in range(3):
        ph = (t * 0.7 + k / 3) % 1; yy = y + 160 * ph; xx = x + (k - 1) * 40; al = int(255 * a * (1 - ph))
        d.ellipse((xx - 10, yy - 10, xx + 10, yy + 14), fill=ICE + (al,)); d.polygon([(xx - 9, yy - 2), (xx + 9, yy - 2), (xx, yy - 22)], fill=ICE + (al,))
def s_a6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    cap(fr, t, '4. المبخّر', 'يمتص حرارة الغرفة… ويطلع لك هوا بارد', ICE)
    diagram(fr, t, 4); coldair(fr, t, 900, 960, smooth(prog(t, 0.3, 0.9)))
    a = smooth(prog(t, 0.55 * D, 0.55 * D + 0.4))
    if a > 0:
        drops(fr, t, 1000, 980, a)
        put(fr, pillc('والموية اللي تنقّط = رطوبة الغرفة تكثّفت', NAV, 44), W / 2, 1560, a)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- a7 tip
def filt(size=170):
    im = rrect(size, size, 26, WHT, 255, outline=COR + (255,), ow=6); d = ImageDraw.Draw(im)
    for k in range(20, size - 20, 18): d.line((20, k, size - 20, k), fill=LINE + (255,), width=4); d.line((k, 20, k, size - 20), fill=LINE + (255,), width=4)
    return im
def tipcard2(icon, txt, col):
    c = rrect(900, 250, 40, WHT, 255, outline=col + (255,), ow=5); c.alpha_composite(icon, (900 - 40 - icon.width, (250 - icon.height) // 2))
    tt = para_img(txt, 800, 50, INK, 600); c.alpha_composite(tt, (900 - 240 - tt.width, (250 - tt.height) // 2)); return shadowed(c, 40, 8, 30)
def disp(val):
    c = rrect(180, 180, 40, NAV); tt = text_img(f'{val}°', 900, 70, WHT, rtl=False); c.alpha_composite(tt, ((180 - tt.width) // 2, (180 - tt.height) // 2 - 4)); return c
T1 = tipcard2(filt(170), 'نظّف الفلتر بانتظام', COR)
def s_a7(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحة', 900, 120, INK), W / 2, 330, t, 0.05, 0.4)
    a = smooth(prog(t, 0.12 * D, 0.12 * D + 0.45)); put(fr, T1, W / 2 + 200 * (1 - a), 760, a)
    t0 = 0.4 * D; b = smooth(prog(t, t0, t0 + 0.45))
    if b > 0:
        v = 18 + int(round(6 * smooth(prog(t, t0, t0 + 0.35 * D))))
        put(fr, tipcard2(disp(v), 'خلّه على 24 درجة', ICE), W / 2 + 200 * (1 - b), 1080, b)
    appear(fr, pillc('ترتاح… وتوفّر في الفاتورة', GRN, 58), W / 2, 1400, t, 0.78 * D, 0.4)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('معلومة تستاهل تنتشر!', 900, 100, INK); CT2 = text_img('وش الجهاز اللي نشرحه بعده؟ اكتبه لنا', 800, 52, COR)
def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, text_img('كيف يعمل', 900, 120, INK), W / 2, 330); put(fr, text_img('المكيف المنزلي؟', 900, 130, COR), W / 2, 490)
    diagram(fr, 1.3, 5); heatwaves(fr, 0.4, 70, 960, 1); coldair(fr, 0.4, 900, 960, 1)
    put(fr, pillc('الحرارة تطلع برّا… والبرودة تبقى لك', NAV, 48), W / 2, 1590)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'a1': s_a1, 'a2': zoomed(s_a2), 'a3': s_a3, 'a4': s_a4, 'a5': s_a5, 'a6': s_a6, 'a7': zoomed(s_a7), 'a8': s_cta, 'a9': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/a_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_homeac.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D), out=OUT)
