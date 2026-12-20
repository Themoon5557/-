import sys, math, json
# lavender + indigo + orange — "orbit map" background
PAL = ((243, 240, 255), (234, 88, 12), (49, 46, 129), (24, 22, 60), (98, 94, 130), (214, 208, 245), (232, 228, 255), (150, 140, 220))
HTAG = 'HOW IT WORKS'; FIRST = 's1'; OUT = 'gpsscenes'; CTA_T = [1.1, 2.6, 4.0]
exec(open('/home/claude/work/base.py').read())
TAG = 'كيف يعمل؟'
IND = (79, 70, 229); SKY = (56, 189, 248); GRN = (22, 163, 74); SAND = (234, 179, 8)

def make_bg7():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for k in range(7):  # concentric orbit arcs from bottom center
        r = 520 + k * 210; d.ellipse((W / 2 - r, 2300 - r, W / 2 + r, 2300 + r), outline=GRIDC + (30,), width=3)
    for i in range(70):  # faint dots like stars on a map
        x = (i * 397) % W; y = (i * 811) % 1500 + 150; d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=GRIDC + (45,))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-380, 1150, 620, 2200), fill=240); gd.ellipse((W - 360, -280, W + 360, 520), fill=210)
    blob = Image.new('RGBA', (W, H), IND + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12)))
    b.alpha_composite(blob); return b
BGV = make_bg7()

def satellite(size=150, col=None):
    col = col or NAV; S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0.36 * n, 0.36 * n, 0.64 * n, 0.64 * n), 0.05 * n, fill=col + (255,))
    for x0 in (0.02, 0.68):
        d.rectangle((x0 * n, 0.4 * n, (x0 + 0.3) * n, 0.6 * n), fill=SKY + (255,))
        for k in range(1, 3): d.line(((x0 + 0.1 * k) * n, 0.4 * n, (x0 + 0.1 * k) * n, 0.6 * n), fill=WHT + (200,), width=S * 2)
    d.line((0.32 * n, 0.5 * n, 0.36 * n, 0.5 * n), fill=col + (255,), width=S * 4); d.line((0.64 * n, 0.5 * n, 0.68 * n, 0.5 * n), fill=col + (255,), width=S * 4)
    d.line((0.5 * n, 0.36 * n, 0.5 * n, 0.24 * n), fill=col + (255,), width=S * 4); d.ellipse((0.45 * n, 0.18 * n, 0.55 * n, 0.28 * n), fill=COR + (255,))
    return im.resize((size, size), Image.LANCZOS)
SAT = satellite(); SAT_S = satellite(110)
def earth_arc(fr, cy=2050, r=1000, a=1.0):
    d = ImageDraw.Draw(fr); d.ellipse((W / 2 - r, cy - r, W / 2 + r, cy + r), fill=(199, 210, 254, int(255 * a)), outline=IND + (int(200 * a),), width=6)
    for k in range(4):
        rr = r - 120 - k * 140; d.arc((W / 2 - rr, cy - rr, W / 2 + rr, cy + rr), 200, 340, fill=WHT + (int(110 * a),), width=3)
def phone_pin(size=260):
    w, h = size, int(size * 1.7); im = rrect(w, h, 40, NAV); scr = rrect(w - 24, h - 24, 30, (224, 231, 255)); im.alpha_composite(scr, (12, 12))
    d = ImageDraw.Draw(im)
    for k in range(5): d.line((12, 60 + k * 80, w - 12, 20 + k * 90), fill=WHT + (200,), width=6)
    pin = map_pin(110); im.alpha_composite(pin, ((w - pin.width) // 2, h // 2 - pin.height + 20)); return shadowed(im, 40, 10, 35)
def map_pin(size=120, col=None):
    col = col or COR; S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.18 * n, 0.02 * n, 0.82 * n, 0.66 * n), fill=col + (255,)); d.polygon([(0.24 * n, 0.46 * n), (0.76 * n, 0.46 * n), (0.5 * n, 0.98 * n)], fill=col + (255,))
    d.ellipse((0.37 * n, 0.21 * n, 0.63 * n, 0.47 * n), fill=WHT + (255,)); return im.resize((size, size), Image.LANCZOS)
PIN = map_pin(); PHN = phone_pin()

def dunes(fr, a):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k, (y0, col) in enumerate(((1260, (253, 224, 160)), (1340, (251, 207, 120)))):
        pts = [(x, y0 + 50 * math.sin(x / 260 + k * 1.7)) for x in range(-20, W + 40, 20)] + [(W, 1720), (0, 1720)]
        d.polygon(pts, fill=col + (int(255 * a),))
    fr.alpha_composite(lay)
def sun(size=170):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse((0, 0, n - 1, n - 1), fill=(251, 191, 36, 255)); return im.resize((size, size), Image.LANCZOS)
SUN = sun()

def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('جوالك يعرف مكانك', 900, 100, INK), W / 2, 290, t, 0.2, 0.6)
    appear(fr, text_img('حتى في وسط الصحراء!', 800, 70, COR), W / 2, 420, t, 0.8, 0.6)
    a = smooth(prog(t, 0.4, 1.1)); put(fr, SUN, W / 2 - 330, 640 + float_y(t, 0.5), a)
    dunes(fr, a)
    b = smooth(prog(t, 0.9, 1.6)); put(fr, PHN, W / 2 + 40, 1080 + float_y(t, 0), b, 0.9 + 0.1 * b)
    if b > 0.5:
        d = ImageDraw.Draw(fr)
        for k in range(2):
            q = (t * 0.4 + k / 2) % 1; r = 60 + 120 * q; cy = 1050
            d.ellipse((W / 2 + 40 - r, cy - r * 0.35, W / 2 + 40 + r, cy + r * 0.35), outline=COR + (int(150 * (1 - q)),), width=4)
    appear(fr, text_img('طيب… كيف؟', 900, 96, NAV), W / 2, 1560, t, D * 0.66, 0.6, kind='pop')
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

ORB = [(-0.9, 780), (0.0, 640), (0.9, 780), (1.8, 980), (-1.8, 980)]
def sat_pos(i, t, speed=0.012):
    ang, _ = ORB[i % len(ORB)]; ang = ang * 0.3 + t * speed
    R = 1300; cx, cy = W / 2, 2050
    return cx + R * math.sin(ang), cy - R * math.cos(ang) * 0.95
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('فوق الأرض', 900, 100, INK), W / 2, 290, t, 0.2, 0.6)
    earth_arc(fr, a=smooth(prog(t, 0.2, 0.9)))
    d = ImageDraw.Draw(fr); R = 1300
    if t > 0.5: d.ellipse((W / 2 - R, 2050 - R * 0.95, W / 2 + R, 2050 + R * 0.95), outline=IND + (int(90 * smooth(prog(t, 0.5, 1.0))),), width=3)
    for i in range(5):
        p = smooth(prog(t, 0.6 + i * 0.25, 1.1 + i * 0.25)); x, y = sat_pos(i, t)
        put(fr, SAT_S, x, y, p)
    appear(fr, pill('حوالي 30 قمر صناعي', NAV), W / 2, 450, t, D * 0.12, 0.5)
    appear(fr, pill('على ارتفاع 20 ألف كم', IND), W / 2, 1650, t, D * 0.30, 0.5)
    # signal with timestamp
    t0 = D * 0.58
    if t > t0:
        x, y = sat_pos(1, t); q = smooth(prog(t, t0, t0 + 0.6))
        for k in range(3):
            r = 60 + ((t - t0) * 70 + k * 45) % 140
            d.arc((x - r, y - r, x + r, y + r), 50, 130, fill=COR + (int(200 * q * (1 - (r - 60) / 140)),), width=6)
        tag = rrect(330, 84, 42, WHT, 255, outline=COR + (255,), ow=4); tx = text_img('وقت الإرسال 10:00:00.000', 700, 28, INK); tx = text_img('وقت الإرسال', 800, 34, INK)
        tag.alpha_composite(tx, ((330 - tx.width) // 2, (84 - tx.height) // 2)); put(fr, shadowed(tag, 42, 6, 25), x, y + 260, q)
    stripl(fr, t); trans(fr, t, D); return fr

def stopwatch(size=200, frac=0.0):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0.42 * n, 0.0, 0.58 * n, 0.1 * n), 0.02 * n, fill=NAV + (255,))
    d.ellipse((0.06 * n, 0.1 * n, 0.94 * n, 0.98 * n), fill=WHT + (255,), outline=NAV + (255,), width=int(0.06 * n))
    d.pieslice((0.16 * n, 0.2 * n, 0.84 * n, 0.88 * n), -90, -90 + 360 * frac, fill=COR + (120,))
    a = -math.pi / 2 + 2 * math.pi * frac; cx, cy = 0.5 * n, 0.54 * n
    d.line((cx, cy, cx + 0.3 * n * math.cos(a), cy + 0.3 * n * math.sin(a)), fill=NAV + (255,), width=int(0.04 * n))
    return im.resize((size, size), Image.LANCZOS)
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('جوالك يحسب', 900, 100, INK), W / 2, 290, t, 0.2, 0.6)
    sx, sy = W / 2 + 300, 560; px, py = W / 2 - 250, 1150
    put(fr, SAT, sx, sy + float_y(t, 0), smooth(prog(t, 0.3, 0.9)))
    put(fr, PHN.resize((200, 330), Image.LANCZOS), px, py, smooth(prog(t, 0.5, 1.1)))
    # travelling pulse along dashed path
    pts = [(sx - 40, sy + 60), (px + 70, py - 150)]
    f = smooth(prog(t, 0.9, D * 0.45)); dash_path(fr, pts, f, IND)
    if 0 < f < 1:
        x = pts[0][0] + (pts[1][0] - pts[0][0]) * f; y = pts[0][1] + (pts[1][1] - pts[0][1]) * f
        ImageDraw.Draw(fr).ellipse((x - 18, y - 18, x + 18, y + 18), fill=COR + (255,))
    put(fr, stopwatch(190, clamp((t - 0.9) / (D * 0.45 - 0.9))), W / 2 + 280, 1080, smooth(prog(t, 0.9, 1.4)))
    # formula
    t0 = D * 0.52
    parts = [('الوقت', IND), ('×', NAV), ('سرعة الضوء', COR), ('=', NAV), ('المسافة', GRN)]
    xs = [W / 2 + 360, W / 2 + 205, W / 2 + 20, W / 2 - 175, W / 2 - 340]
    for i, ((s, c), x) in enumerate(zip(parts, xs)):
        im = pill(s, c) if s not in '×=' else text_img(s, 900, 80, c, rtl=False)
        appear(fr, im, x, 1500, t, t0 + i * 0.35, 0.5, kind='pop')
    side_photo(fr, t, 1300)
    stripl(fr, t); trans(fr, t, D); return fr

CIRC = [(-250, 830, 0, IND), (260, 800, 0, COR), (-20, 1420, 0, GRN)]
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    title = 'قمر واحد = دائرة' if t < D * 0.30 else '3 أقمار = نقطة وحدة'
    appear(fr, text_img(title, 900, 92, INK), W / 2, 290, t, 0.2 if t < D * 0.3 else D * 0.3, 0.5)
    tx, ty = W / 2 + 10, 1110  # intersection target
    times = [0.4, D * 0.30, D * 0.42]
    for i, (dx, dy, r, c) in enumerate(CIRC):
        cx, cy = W / 2 + dx, dy; p = smooth(prog(t, times[i], times[i] + 0.9))
        if p <= 0: continue
        rr = math.dist((cx, cy), (tx, ty)); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=c + (int(28 * p),)); d.arc((cx - rr, cy - rr, cx + rr, cy + rr), -90, -90 + 360 * p, fill=c + (230,), width=7)
        fr.alpha_composite(lay); put(fr, SAT_S, cx, cy, p)
    q = smooth(prog(t, D * 0.55, D * 0.55 + 0.6))
    if q > 0:
        d = ImageDraw.Draw(fr); r = 40 + 30 * (1 - q); d.ellipse((tx - r, ty - r, tx + r, ty + r), outline=NAV + (255,), width=6)
        put(fr, PIN, tx, ty - 55, q, 0.8 + 0.2 * q)
        appear(fr, text_img('هذا مكانك!', 900, 80, COR), W / 2, 1640, t, D * 0.58, 0.5)
    c4 = smooth(prog(t, D * 0.75, D * 0.75 + 0.6))
    if c4 > 0:
        put(fr, SAT_S, W / 2 - 360, 1450, c4); put(fr, stopwatch(90, (t * 0.3) % 1), W / 2 - 250, 1450, c4)
        put(fr, pill('القمر 4 يضبط الوقت', NAV), W / 2 - 300, 1550 - 20 * (1 - c4), c4, 0.75)
    stripl(fr, t); trans(fr, t, D); return fr

def atom(size=300):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(3):
        o = Image.new('RGBA', (n, n), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse((0.05 * n, 0.36 * n, 0.95 * n, 0.64 * n), outline=IND + (255,), width=int(0.025 * n))
        im.alpha_composite(o.rotate(k * 60, resample=Image.BICUBIC))
    d = ImageDraw.Draw(im); d.ellipse((0.42 * n, 0.42 * n, 0.58 * n, 0.58 * n), fill=COR + (255,)); return im.resize((size, size), Image.LANCZOS)
ATOM = atom()
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والأقوى؟', 900, 110, INK), W / 2, 290, t, 0.2, 0.6)
    a = smooth(prog(t, 0.4, 1.0)); put(fr, ATOM.rotate(t * 12, resample=Image.BICUBIC), W / 2, 620, a)
    appear(fr, pill('ساعات ذرية دقيقة جدًا', NAV), W / 2, 850, t, D * 0.15, 0.5)
    t0 = D * 0.45
    appear(fr, text_img('خطأ جزء من مليون من الثانية', 800, 56, INK), W / 2, 1010, t, t0, 0.5)
    # ruler with true pin and shifted pin
    b = smooth(prog(t, t0 + 0.3, t0 + 0.9))
    if b > 0:
        d = ImageDraw.Draw(fr); y = 1300; x0, x1 = W / 2 + 320, W / 2 - 320
        d.line((x1, y, x0, y), fill=NAV + (int(255 * b),), width=8)
        for k in range(7): x = x1 + k * (x0 - x1) / 6; d.line((x, y - 18, x, y + 18), fill=NAV + (int(255 * b),), width=5)
        put(fr, map_pin(100, GRN), x0, y - 70, b)
        s = smooth(prog(t, t0 + 1.0, t0 + 2.2)); put(fr, map_pin(100, (220, 38, 38)), x0 + (x1 - x0) * s, y - 70, b)
        appear(fr, text_img('حوالي 300 متر بعيد عن مكانك!', 900, 66, COR), W / 2, 1460, t, t0 + 2.0, 0.5)
    side_photo(fr, t, 640)
    stripl(fr, t); trans(fr, t, D); return fr

def building(w=300, h=520):
    im = rrect(w, h, 18, (199, 210, 254)); d = ImageDraw.Draw(im)
    for r in range(6):
        for c in range(3): d.rounded_rectangle((30 + c * 90, 40 + r * 75, 90 + c * 90, 90 + r * 75), 8, fill=WHT + (230,))
    return shadowed(im, 18, 8, 30)
def wifi_icon(size=150, col=None):
    col = col or IND; S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, r in enumerate((0.45, 0.32, 0.19)): d.arc((0.5 * n - r * n, 0.7 * n - r * n, 0.5 * n + r * n, 0.7 * n + r * n), 225, 315, fill=col + (255,), width=int(0.07 * n))
    d.ellipse((0.43 * n, 0.63 * n, 0.57 * n, 0.77 * n), fill=col + (255,)); return im.resize((size, size), Image.LANCZOS)
def tower_icon(size=150, col=None):
    col = col or NAV; S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0.5 * n, 0.25 * n), (0.25 * n, 0.95 * n), (0.33 * n, 0.95 * n), (0.5 * n, 0.45 * n), (0.67 * n, 0.95 * n), (0.75 * n, 0.95 * n)], fill=col + (255,))
    d.ellipse((0.43 * n, 0.18 * n, 0.57 * n, 0.32 * n), fill=COR + (255,))
    for r in (0.18, 0.3): d.arc((0.5 * n - r * n, 0.25 * n - r * n, 0.5 * n + r * n, 0.25 * n + r * n), 200, 340, fill=col + (255,), width=int(0.04 * n))
    return im.resize((size, size), Image.LANCZOS)
BLD = building(); WIFI = wifi_icon(); TOWER = tower_icon()
def badge(icon, label, col):
    c = rrect(300, 300, 40, WHT, 255, outline=col + (255,), ow=4); c.alpha_composite(icon, ((300 - icon.width) // 2, 30))
    tx = text_img(label, 800, 38, INK); c.alpha_composite(tx, ((300 - tx.width) // 2, 220)); return shadowed(c, 40, 8, 28)
B1 = badge(WIFI, 'الواي فاي', IND); B2 = badge(tower_icon(), 'أبراج الاتصال', COR)
def s_6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('نصيحة', COR), W / 2, 280, t, 0.15, 0.5)
    appear(fr, text_img('داخل المباني؟', 900, 100, INK), W / 2, 410, t, 0.3, 0.6)
    a = smooth(prog(t, 0.5, 1.1)); put(fr, BLD, W / 2, 870, a)
    # weak signal: fading dashed rays stopping at roof
    if a > 0.5:
        d = ImageDraw.Draw(fr)
        for k in range(3):
            x = W / 2 - 120 + k * 120
            for j in range(6):
                y = 470 + j * 26; al = int(200 * (1 - j / 6) * a); d.line((x, y, x, y + 14), fill=(220, 38, 38, al), width=6)
    appear(fr, text_img('الإشارة تضعف', 800, 54, (220, 38, 38)), W / 2, 1180, t, D * 0.15, 0.5)
    appear(fr, B1, W / 2 + 200, 1420, t, D * 0.48, 0.6, kind='pop'); appear(fr, B2, W / 2 - 200, 1420, t, D * 0.60, 0.6, kind='pop')
    side_photo(fr, t, 880)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('معلومة تستاهل تنتشر!', 900, 96, INK); CT2 = text_img('شاركها مع اللي يحب يعرف كيف تشتغل الأشياء', 800, 46, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('كيف يعرف جوالك', 900, 104, INK), W / 2, 300)
    put(fr, text_img('مكانك بالضبط؟', 900, 118, COR), W / 2, 440)
    earth_arc(fr)
    R = 1300; ImageDraw.Draw(fr).ellipse((W / 2 - R, 2050 - R * 0.95, W / 2 + R, 2050 + R * 0.95), outline=IND + (90,), width=3)
    for i in range(3): x, y = sat_pos(i, 0); put(fr, SAT, x, y)
    put(fr, PHN, W / 2, 1220); put(fr, pill('GPS في دقيقة', NAV), W / 2, 1640)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_6, 's7': s_cta, 's8': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/gps_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_gps.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
