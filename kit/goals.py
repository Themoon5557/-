import sys, math
# lemon cream + lime green + slate
PAL = ((250, 250, 234), (77, 140, 18), (30, 41, 59), (22, 30, 44), (100, 106, 96), (226, 232, 196), (241, 245, 214), (190, 200, 140))
HTAG = 'AI SKILL'; FIRST = 'p1'; OUT = 'gscenes'; CTA_T = [0.5, 1.7, 2.9]
exec(open('/home/claude/work/base.py').read())
_ms = open('/home/claude/work/minutes.py').read()
exec(_ms[_ms.index('def zoomed'):_ms.index('# ---------- m1')])
TAG = 'أهدافك بالذكاء الاصطناعي'; BLU = (37, 99, 235); RED = (220, 38, 38); AMB = (217, 119, 6); TEAL = (13, 148, 136); VIO = (124, 58, 237)

def make_bgp():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for k in range(9):  # faint rising steps
        x0 = -80 + k * 150; y0 = H - 260 - k * 190
        d.line((x0, y0, x0 + 150, y0), fill=GRIDC + (20,), width=3); d.line((x0 + 150, y0, x0 + 150, y0 - 190), fill=GRIDC + (20,), width=3)
    for y in range(180, H, 90):
        for x in range(45, W, 90): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=GRIDC + (55,))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((W - 520, 1250, W + 380, 2250), fill=255); gd.ellipse((-380, -260, 480, 560), fill=210)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12))); b.alpha_composite(bl); return b
BGV = make_bgp()
def fade(im, q):
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * q))); return im

# ---- shared drawings
def calpage(year, col):
    w, h = 420, 440; c = rrect(w, h, 40, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, 130), 40, fill=col + (255,)); d.rectangle((0, 70, w, 130), fill=col + (255,))
    for x in (110, w - 110): d.rounded_rectangle((x - 14, -6, x + 14, 50), 14, fill=NAV + (255,))
    yt = text_img(year, 900, 150, INK, rtl=False); c.alpha_composite(yt, ((w - yt.width) // 2, 175))
    return shadowed(c, 40, 10, 35)
CAL6 = calpage('2026', GRY); CAL7 = calpage('2027', COR)
def checkbox(done, col=COR, s=54):
    im = rrect(s, s, 14, WHT, 255, outline=col + (255,), ow=5)
    if done: im.alpha_composite(check(s - 6, col), (3, 3))
    return im
def goalsheet(items, dim=0.0, ticks=()):
    w = 720; h = 140 + 110 * len(items); c = rrect(w, h, 34, WHT, 255, outline=LINE + (255,), ow=3)
    tt = text_img('أهدافي', 900, 54, NAV); c.alpha_composite(tt, (w - 50 - tt.width, 30))
    for i, s in enumerate(items):
        y = 130 + i * 110; cb = checkbox(i in ticks); c.alpha_composite(cb, (w - 50 - 54, y))
        tx = text_img(s, 700, 44, INK); c.alpha_composite(tx, (w - 130 - tx.width, y + 27 - tx.height // 2))
    c = shadowed(c, 34, 8, 30)
    if dim > 0:
        g = c.convert('LA').convert('RGBA'); g.putalpha(c.getchannel('A')); c = Image.blend(c, g, dim); c = fade(c, 1 - 0.55 * dim)
    return c
GS = ['أتعلم إنجليزي', 'أقرأ أكثر', 'أتعلم مهارة جديدة']
SHEET0 = goalsheet(GS)

# ---- p1: hook
H1 = text_img('أهدافك لسنة 2027', 900, 104, INK); H2 = text_img('وبعد شهر… تنساها؟', 900, 80, COR)
def s_p1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG); put(fr, H1, W / 2, 320)
    q = smooth(prog(t, 0.15 * D, 0.4 * D))  # 2026 -> 2027
    put(fr, CAL6, W / 2 - 40 * q, 700 - 80 * q, 1 - q, 1 - 0.15 * q)
    put(fr, CAL7, W / 2, 700 + 60 * (1 - q), q, 0.85 + 0.15 * q)
    for k in range(6):
        if q > 0.5:
            a = math.radians(k * 60 + t * 20); r = 290 + 10 * math.sin(t * 2 + k)
            s = text_img('✦', 700, 44, AMB, rtl=False) if False else rrect(18, 18, 9, AMB)
            put(fr, s, W / 2 + r * math.cos(a), 720 + r * 0.8 * math.sin(a), smooth((q - 0.5) * 2) * 0.8)
    dm = smooth(prog(t, 0.62 * D, 0.85 * D))
    put(fr, goalsheet(GS, dm), W / 2, 1320, smooth(prog(t, 0.35 * D, 0.55 * D)))
    if dm > 0:
        st = pillc('فبراير…', GRY, 50); put(fr, st.rotate(-8, expand=True, resample=Image.BICUBIC), W / 2 - 250, 1080, dm)
    appear(fr, H2, W / 2, 1640, t, 0.6 * D, 0.5)
    stripl(fr, 5); trans(fr, t, D, tin=False); return fr

# ---- p2: vague goals (before)
def cloud(w=760, h=430, col=GRY):
    S = 2; im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for (x, y, r) in [(0.3, 0.55, 0.26), (0.5, 0.4, 0.32), (0.72, 0.55, 0.25), (0.5, 0.66, 0.26), (0.18, 0.66, 0.16), (0.85, 0.68, 0.15)]:
        d.ellipse(((x - r * 0.75) * w * S, (y - r) * h * S, (x + r * 0.75) * w * S, (y + r) * h * S), fill=col + (60,))
    im = im.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6)); return im
CLD = cloud()
TH = [('أبي أتعلم إنجليزي', BLU), ('أبي أقرأ أكثر', TEAL)]
def s_p2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('المشكلة مو فيك', 900, 96, INK), W / 2, 320, t, 0.05, 0.4)
    appear(fr, text_img('المشكلة: الهدف غامض!', 900, 76, COR), W / 2, 450, t, 0.18 * D, 0.4)
    put(fr, CLD, W / 2 + 6 * math.sin(t), 930, smooth(prog(t, 0.2 * D, 0.45 * D)))
    for i, (s, c) in enumerate(TH):
        t0 = (0.38 + 0.14 * i) * D; a = smooth(prog(t, t0, t0 + 0.4))
        b = bubble(s, WHT, c); b = shadowed(b, 26, 5, 20)
        blur = 2.5 * smooth(prog(t, 0.7 * D, 0.9 * D)); bb = b.filter(ImageFilter.GaussianBlur(blur)) if blur > 0.2 else b
        put(fr, bb, W / 2 + (150 if i == 0 else -130), 860 + i * 150 + float_y(t, i), a)
    appear(fr, text_img('؟', 900, 150, GRY), W / 2 + 330, 760 + float_y(t, 2), t, 0.5 * D, 0.4)
    appear(fr, pillc('بدون خطة واضحة', RED, 62), W / 2, 1380, t, 0.66 * D, 0.4, kind='pop')
    side_photo(fr, t, 1590, 0.4 * D, 110)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- p3: the command
CMD = 'حوّل هدفي إلى خطة واضحة. هدفي: أتعلم إنجليزي، وعندي نص ساعة في اليوم. قسّمها على 12 شهر بخطوات أسبوعية'
CH3 = [('الهدف', BLU), ('وقتك المتاح', AMB), ('12 شهر + خطوات أسبوعية', COR)]
def s_p3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('اكتب للذكاء الاصطناعي', 900, 88, INK), W / 2, 310, t, 0.05, 0.4)
    T0 = 0.14 * D; n = int(clamp((t - T0) / (0.62 * D)) * len(CMD))
    put(fr, chatbox(CMD[:n], caret=n < len(CMD), size=48), W / 2, 700, smooth(prog(t, 0.03, 0.3)))
    marks = [0.27, 0.5, 0.76]
    for i, (lab, col) in enumerate(CH3):
        t0 = T0 + 0.62 * D * marks[i]; a = smooth(prog(t, t0, t0 + 0.35))
        put(fr, pillc(lab, col, 54), W / 2, 1150 + i * 160 + 20 * (1 - a), a)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- p4: the plan (after)
MON = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
def weekcard(p):
    w, h = 820, 430; c = rrect(w, h, 34, WHT, 255, outline=COR + (255,), ow=4); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, 100), 34, fill=COR + (255,)); d.rectangle((0, 60, w, 100), fill=COR + (255,))
    tt = text_img('الأسبوع الأول', 900, 48, WHT); c.alpha_composite(tt, (w - 40 - tt.width, 50 - tt.height // 2))
    tm = text_img('30 دقيقة يوميًا', 700, 36, WHT); c.alpha_composite(tm, (40, 50 - tm.height // 2))
    for i, s in enumerate(['10 دقائق كلمات جديدة', '10 دقائق استماع', '10 دقائق محادثة']):
        y = 135 + i * 95; cb = checkbox(p > (i + 1) / 3.6, COR, 50); c.alpha_composite(cb, (w - 40 - 50, y))
        tx = text_img(s, 700, 42, INK); c.alpha_composite(tx, (w - 115 - tx.width, y + 25 - tx.height // 2))
    return shadowed(c, 34, 8, 30)
def s_p4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وخلال ثواني…', 900, 96, INK), W / 2, 310, t, 0.03, 0.4)
    appear(fr, text_img('خطة كاملة لسنتك', 900, 76, COR), W / 2, 430, t, 0.12 * D, 0.4)
    # month road: 2 rows of 6
    pm = clamp((t - 0.15 * D) / (0.35 * D)); d = ImageDraw.Draw(fr)
    pts = [(W - 130 - (i % 6) * 164, 640 + (i // 6) * 210) for i in range(12)]
    for i, (x, y) in enumerate(pts):
        a = smooth(clamp(pm * 12 - i))
        if a <= 0: continue
        col = COR if i < 3 else (GRIDC)
        cir = rrect(96, 96, 48, col); nb = text_img(str(i + 1), 900, 42, WHT, rtl=False); cir.alpha_composite(nb, ((96 - nb.width) // 2, (96 - nb.height) // 2 - 3))
        put(fr, cir, x, y, a, 0.8 + 0.2 * a); put(fr, text_img(MON[i], 700, 30, INK), x, y + 78, a)
    lab = pillc('هدف لكل شهر', NAV, 46); put(fr, lab, W / 2, 1060, smooth(prog(t, 0.4 * D, 0.55 * D)))
    pw = clamp((t - 0.55 * D) / (0.4 * D)); put(fr, weekcard(pw), W / 2, 1390, smooth(prog(t, 0.5 * D, 0.65 * D)), 1, 30 * (1 - smooth(prog(t, 0.5 * D, 0.65 * D))))
    appear(fr, text_img('وتبدأ من بكرة!', 900, 60, COR), W / 2, 1680, t, 0.85 * D, 0.35)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- p5: weekly coach loop
GRN = (22, 150, 100); NODES = [('وش أنجزت؟', GRN), ('وش فاتك؟', AMB), ('عدّل الخطة', BLU)]
def s_p5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والأقوى؟', 900, 110, INK), W / 2, 320, t, 0.03, 0.4)
    appear(fr, text_img('خلّه مدربك الخاص', 900, 80, COR), W / 2, 460, t, 0.12 * D, 0.4)
    cx, cy, R = W / 2, 1050, 330; pr = clamp((t - 0.25 * D) / (0.55 * D))
    d = ImageDraw.Draw(fr)
    # ring arc drawn progressively
    S = 2; ring = Image.new('RGBA', (W * S, 900 * S), (0, 0, 0, 0)); rd = ImageDraw.Draw(ring)
    rd.arc(((cx - R) * S, (450 - R) * S, (cx + R) * S, (450 + R) * S), -90, -90 + 360 * pr, fill=GRIDC + (255,), width=10 * S)
    ring = ring.resize((W, 900), Image.LANCZOS); fr.alpha_composite(ring, (0, cy - 450))
    if pr > 0.02:
        ang = math.radians(-90 + 360 * pr); hx, hy = cx + R * math.cos(ang), cy + R * math.sin(ang)
        d.ellipse((hx - 16, hy - 16, hx + 16, hy + 16), fill=COR + (255,))
    put(fr, ai_av(170), cx, cy, smooth(prog(t, 0.15 * D, 0.3 * D)))
    put(fr, text_img('كل نهاية أسبوع', 800, 40, GRY), cx, cy - 135, smooth(prog(t, 0.2 * D, 0.35 * D)))
    for i, (lab, col) in enumerate(NODES):
        ang = math.radians(-90 + 120 * i); x, y = cx + R * math.cos(ang), cy + R * math.sin(ang)
        a = smooth(clamp((pr - i / 3) * 5 + 0.2)) if pr > i / 3 - 0.04 else 0
        if a > 0: put(fr, pillc(lab, col, 52), x, y + float_y(t, i) * 0.5, a, 0.9 + 0.1 * a)
    appear(fr, text_img('على ظروفك أنت', 900, 66, NAV), W / 2, 1560, t, 0.82 * D, 0.4)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- p6: tip — few goals, small steps
def target(size=200, col=COR):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, c in enumerate([col, WHT, col, WHT, col]):
        r = n / 2 * (1 - k * 0.19); d.ellipse((n / 2 - r, n / 2 - r, n / 2 + r, n / 2 + r), fill=c + (255,))
    return shadowed(im.resize((size, size), Image.LANCZOS), size // 2, 6, 25)
TG = target()
MANY = ['رياضة', 'لغة', 'قراءة', 'برمجة', 'تصوير', 'طبخ']
def s_p6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحة', 900, 120, INK), W / 2, 320, t, 0.03, 0.4)
    appear(fr, text_img('لا تكثّر!', 900, 76, COR), W / 2, 460, t, 0.1 * D, 0.4)
    q = smooth(prog(t, 0.2 * D, 0.42 * D))
    for i, s in enumerate(MANY):
        x = W / 2 + 330 - (i % 3) * 330; y = 690 + (i // 3) * 130
        keep = i < 2; a = smooth(prog(t, 0.08 * D + i * 0.02 * D, 0.2 * D))
        al = a * (1 if keep else 1 - 0.85 * q)
        put(fr, pillc(s, COR if keep and q > 0.3 else GRY, 50), x, y, al)
        if not keep and q > 0:
            d = ImageDraw.Draw(fr); d.line((x - 110 * q, y, x + 110 * q, y), fill=RED + (int(200 * (1 - 0.6 * q)),), width=7)
    appear(fr, text_img('هدف أو هدفين بس', 900, 70, NAV), W / 2, 1000, t, 0.4 * D, 0.4)
    # small steps streak
    ps = clamp((t - 0.5 * D) / (0.35 * D))
    for k in range(7):
        x = W / 2 + 330 - k * 110; y = 1290 - k * 22
        a = smooth(clamp(ps * 7 - k))
        if a > 0: put(fr, rrect(84, 60 + k * 22, 18, COR if k < 7 * ps else GRIDC), x, y + (60 + k * 22) / 2 - 30, a)
    if ps > 0.95: put(fr, TG, W / 2 - 430, 1110, smooth(prog(t, 0.85 * D, 0.92 * D)), 0.6)
    appear(fr, pillc('الاستمرار أهم من الحماس', NAV, 58), W / 2, 1520, t, 0.8 * D, 0.4)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('لا توقف هنا!', 900, 110, INK); CT2 = text_img('وش أول هدف لك في 2027؟ اكتبه لنا', 800, 54, COR)
def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, text_img('أهدافك 2027', 900, 140, INK), W / 2, 360); put(fr, text_img('حوّلها لخطة بأمر واحد', 900, 72, COR), W / 2, 530)
    put(fr, CAL7, W / 2 + 230, 900, 1, 0.85)
    put(fr, goalsheet(GS[:2], 0, (0, 1)), W / 2 - 150, 1250, 1, 0.8)
    put(fr, TG, W / 2 - 330, 840, 1, 0.9)
    put(fr, pillc('خطة شهرية + خطوات أسبوعية', NAV, 54), W / 2, 1560)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'p1': s_p1, 'p2': zoomed(s_p2), 'p3': zoomed(s_p3, 0.02), 'p4': zoomed(s_p4, 0.02), 'p5': zoomed(s_p5), 'p6': zoomed(s_p6), 'p7': s_cta, 'p8': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/g_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_goals.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D), out=OUT)
