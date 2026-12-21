import sys, math
_src = open('/home/claude/work/pin.py').read()
exec(_src.split("SC = {")[0])
HTAG = 'TECH TIP #2'; OUTD = 'searchscenes'

def mag(size=56, col=INK):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.08 * n, 0.08 * n, 0.68 * n, 0.68 * n), outline=col + (255,), width=int(0.12 * n)); d.line((0.6 * n, 0.6 * n, 0.92 * n, 0.92 * n), fill=col + (255,), width=int(0.14 * n))
    return im.resize((size, size), Image.LANCZOS)
def searchbar(txt, w=780, caret=False):
    c = rrect(w, 120, 60, WH, 255, outline=COR + (255,), ow=5); c.alpha_composite(mag(56, GRY), (w - 90, 32))
    if txt:
        t = text_img(txt, 800, 50, INK); c.alpha_composite(t, (w - 120 - t.width, (120 - t.height) // 2))
        if caret: ImageDraw.Draw(c).rectangle((w - 128 - t.width, 34, w - 122 - t.width, 86), fill=COR + (255,))
    else:
        t = text_img('ابحث في الصور', 600, 44, GRY); c.alpha_composite(t, (w - 120 - t.width, (120 - t.height) // 2))
    return shadowed(c)
def car(size=120, col=(59, 130, 246)):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0.08 * n, 0.45 * n, 0.92 * n, 0.72 * n), 0.08 * n, fill=col + (255,)); d.polygon([(0.25 * n, 0.46 * n), (0.35 * n, 0.28 * n), (0.68 * n, 0.28 * n), (0.78 * n, 0.46 * n)], fill=col + (255,))
    d.polygon([(0.38 * n, 0.44 * n), (0.43 * n, 0.33 * n), (0.62 * n, 0.33 * n), (0.68 * n, 0.44 * n)], fill=(219, 234, 254, 255))
    for x in (0.28, 0.72): d.ellipse(((x - 0.09) * n, 0.62 * n, (x + 0.09) * n, 0.8 * n), fill=(17, 24, 39, 255))
    return im.resize((size, size), Image.LANCZOS)
TH_C = [(254, 215, 170), (191, 219, 254), (187, 247, 208), (233, 213, 255), (254, 202, 202), (203, 213, 225), (253, 230, 138), (165, 243, 252)]
def thumb(k, hit=False, s=150):
    c = rrect(s, s, 22, TH_C[k % 8]); d = ImageDraw.Draw(c)
    if hit: c.alpha_composite(car(110), (20, 24))
    else:
        d.ellipse((s * 0.55, s * 0.15, s * 0.8, s * 0.4), fill=(255, 255, 255, 170)); d.polygon([(0, s), (s * 0.4, s * 0.45), (s * 0.7, s * 0.75), (s, s * 0.55), (s, s)], fill=(255, 255, 255, 120))
    return c
def grid(fr, cx, cy, off, cols=4, rows=6, hits=(), s=150, gap=16, a=1.0):
    W_ = cols * s + (cols - 1) * gap; H_ = 880
    layer = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    for r in range(rows + 3):
        for c_ in range(cols):
            k = r * cols + c_; y = r * (s + gap) - off % ((s + gap) * 3)
            if -s < y < H_: layer.alpha_composite(thumb(k, k in hits, s), (c_ * (s + gap), int(y)))
    put(fr, layer, cx, cy, a)

H1 = text_img('تدوّر على صورة وحدة…', 900, 90, INK); H2 = text_img('من نص ساعة؟', 900, 112, COR)
def s_1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG); put(fr, H1, W / 2, 300); put(fr, H2, W / 2, 440)
    grid(fr, W / 2, 1060, t * 900 if t > 0.15 else 0)
    if t > 0.2:
        q = (t * 2.2) % 1; d = ImageDraw.Draw(fr); y = 1300 - 380 * q; d.ellipse((W / 2 + 240 - 34, y - 34, W / 2 + 240 + 34, y + 34), fill=NAV + (140,), outline=WH + (255,), width=4)
    put(fr, pill('⏱ 30 دقيقة'.replace('⏱ ', ''), RED), W / 2, 1560, smooth(prog(t, 0.3 * D, 0.3 * D + 0.3)))
    add_me(fr, t, D, 'R', 0.0); stripl(fr, 5); trans(fr, t, D, tin=False); return fr

WORD = 'سيارة'
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('اكتب كلمة وحدة بس', 900, 80, INK), W / 2, 300, t, 0.1, 0.5)
    n = int(clamp((t - 0.6) / 0.9) * len(WORD)); put(fr, searchbar(WORD[:n], caret=n < len(WORD)), W / 2, 480, smooth(prog(t, 0.3, 0.7)))
    a = smooth(prog(t, 1.7, 2.1))
    if a > 0: grid(fr, W / 2, 1080, 0, rows=4, hits=set(range(32)), a=a)
    appear(fr, pill('في ثانية!', COR), W / 2, 1560, t, 2.0, 0.4)
    add_bot(fr, t, D, 'L'); stripl(fr, t); trans(fr, t, D); return fr

def row2(i, txt, col):
    c = rrect(820, 120, 34, WH, 255, outline=LINE + (255,), ow=4)
    n_ = rrect(70, 70, 35, col); nt = text_img(str(i), 900, 40, WH, rtl=False); n_.alpha_composite(nt, ((70 - nt.width) // 2, (70 - nt.height) // 2 - 2)); c.alpha_composite(n_, (820 - 30 - 70, 25))
    tx = text_img(txt, 800, 46, INK); c.alpha_composite(tx, (820 - 130 - tx.width, (120 - tx.height) // 2)); return shadowed(c)
def steps2(fr, t, D, items, col, f0, gap, y0=600):
    for i, s in enumerate(items):
        t0 = f0 * D + i * gap * D; a = smooth(prog(t, t0, t0 + 0.4)); y = y0 + i * 170
        if a > 0: put(fr, row2(i + 1, s, col), W / 2 + (1 - a) * 150, y, a)
        if i < len(items) - 1 and t > t0 + 0.3:
            ImageDraw.Draw(fr).polygon([(W / 2 - 16, y + 68), (W / 2 + 16, y + 68), (W / 2, y + 90)], fill=GRY + (200,))
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('آيفون', (17, 24, 39)), W / 2, 280, t, 0.1, 0.4); appear(fr, text_img('تطبيق الصور', 900, 78, INK), W / 2, 390, t, 0.2, 0.5)
    steps2(fr, t, D, ['افتح تطبيق الصور', 'اضغط البحث 🔍'.replace(' 🔍', ''), 'اكتب: سيارة', 'أو كلمة مكتوبة داخل الصورة'], (59, 130, 246), 0.05, 0.17, 580)
    add_bot(fr, t, D, 'L'); stripl(fr, t); trans(fr, t, D); return fr

def shot_card(hl):
    c = rrect(560, 300, 30, WH, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    t1 = text_img('كلمة سر الواي فاي:', 700, 42, INK)
    if hl: d.rounded_rectangle((560 - 50 - t1.width, 40, 560 - 30, 50 + t1.height), 14, fill=(253, 230, 138, 255))
    c.alpha_composite(t1, (560 - 40 - t1.width, 45))
    w_ = text_img('Home2026', 800, 46, INK, rtl=False); c.alpha_composite(w_, (560 - 40 - w_.width, 130))
    for k in range(2): d.rounded_rectangle((40, 215 + k * 40, 480 - k * 120, 235 + k * 40), 10, fill=(226, 232, 240, 255))
    return shadowed(c)
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('أندرويد', GRN), W / 2, 280, t, 0.1, 0.4); appear(fr, text_img('صور جوجل', 900, 78, INK), W / 2, 390, t, 0.2, 0.5)
    ph = 0.45 * D
    if t < ph: steps2(fr, t, D, ['افتح تطبيق صور جوجل', 'اكتب الكلمة في البحث'], GRN, 0.05, 0.18, 620)
    else:
        put(fr, searchbar('الواي فاي'), W / 2, 620, smooth(prog(t, ph, ph + 0.4)))
        put(fr, shot_card(t > ph + 1.0), W / 2, 960, smooth(prog(t, ph + 0.4, ph + 0.8)))
        put(fr, pill('حتى لقطات الشاشة!', GRN), W / 2, 1260, smooth(prog(t, ph + 1.0, ph + 1.4)))
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('لا تضيّع وقتك تقلّب…', 900, 84, INK), W / 2, 360, t, 0.1, 0.5)
    appear(fr, text_img('خلّ البحث يشتغل عنك!', 900, 96, COR), W / 2, 500, t, 0.45 * D, 0.5)
    a = smooth(prog(t, 0.3, 0.8))
    if a > 0:
        c = rrect(360, 360, 180, WH, 255, outline=COR + (255,), ow=10); c.alpha_composite(mag(200, COR), (80, 80)); put(fr, shadowed(c), W / 2, 1000 + float_y(t, 0), a, 0.7 + 0.3 * back(prog(t, 0.3, 0.9)))
    if t > 0.7 * D: put(fr, CHK, W / 2 + 160, 860, smooth(prog(t, 0.7 * D, 0.7 * D + 0.3)), 1.8)
    add_me(fr, t, D, 'L', 0.3); stripl(fr, t); trans(fr, t, D); return fr

CHIPS = [('الإيصالات', (245, 158, 11)), ('لقطات الشاشة', (59, 130, 246)), ('صور الشغل', GRN)]
def s_6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وش أكثر صورة', 900, 92, INK), W / 2, 330, t, 0.1, 0.5); appear(fr, text_img('تدوّر عليها دايم؟', 900, 92, COR), W / 2, 450, t, 0.3, 0.5)
    for i, (s, c) in enumerate(CHIPS): appear(fr, pill(s, c), W / 2, 680 + i * 120, t, 0.6 + i * 0.25, 0.4, kind='pop')
    appear(fr, pill('اكتبها لي في التعليقات', COR), W / 2, 1100, t, 0.4 * D, 0.5)
    appear(fr, text_img('وتابعنا لحيلة بكرة!', 900, 70, NAV), W / 2, 1270, t, 0.65 * D, 0.5)
    add_bot(fr, t, D, 'R'); add_me(fr, t, D, 'L', 0.5); stripl(fr, t); trans(fr, t, D); return fr

def cover(): return s_1(0.0, 10)
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_6, 's7': s_close}
if sys.argv[1] == 'still':
    n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/sr_{n}_{t}.jpg', quality=85)
elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_search.jpg', quality=92)
else:
    for a in sys.argv[2:]:
        n, D = a.split('='); render(n, SC[n], float(D), out=OUTD)
