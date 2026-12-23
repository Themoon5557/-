import sys, math, json
# mint + emerald + deep teal — spreadsheet-cells background
PAL = ((236, 248, 243), (5, 150, 105), (6, 60, 54), (16, 40, 36), (84, 108, 100), (198, 226, 214), (222, 243, 234), (140, 196, 174))
HTAG = 'AI SKILL'; FIRST = 'none'; OUT = 'exscenes'; CTA_T = [1.0, 2.4, 3.8]
exec(open('/home/claude/work/base.py').read())
TAG = 'إكسل بالذكاء الاصطناعي'
AMB = (245, 158, 11); RED = (220, 38, 38); GRN = (22, 150, 100); BLU = (37, 99, 235)

def make_bgx():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    cw, ch = 180, 64
    for y in range(0, H, ch): d.line((0, y, W, y), fill=GRIDC + (40,), width=2)
    for x in range(0, W, cw): d.line((x, 0, x, H), fill=GRIDC + (40,), width=2)
    rng = __import__('random').Random(4)
    for _ in range(26):
        cx = rng.randrange(0, W // cw) * cw; cy = rng.randrange(0, H // ch) * ch
        d.rectangle((cx + 1, cy + 1, cx + cw - 1, cy + ch - 1), fill=SOFT + (120,))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-380, 1250, 620, 2250), fill=230); gd.ellipse((W - 420, -300, W + 320, 480), fill=210)
    blob = Image.new('RGBA', (W, H), COR + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12)))
    b.alpha_composite(blob); return b
BGV = make_bgx()
def chip(txt, col, fg=WHT, size=36):
    tx = text_img(txt, 700, size, fg); c = rrect(tx.width + 50, tx.height + 34, (tx.height + 34) // 2, col); c.alpha_composite(tx, (25, 17)); return shadowed(c, 38, 6, 25)
def fade(im, q):
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * q))); return im
def xmark(size=60, col=RED):
    S = 4; n = 60 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, n - 1, n - 1), fill=col + (255,))
    d.line([(19 * S, 19 * S), (41 * S, 41 * S)], fill=WHT + (255,), width=7 * S); d.line([(41 * S, 19 * S), (19 * S, 41 * S)], fill=WHT + (255,), width=7 * S); return im.resize((size, size), Image.LANCZOS)
def ubub(txt, col=None, size=38, maxw=760):
    col = col or COR; p = para_img(txt, 700, size, WHT, maxw); b = rrect(p.width + 50, p.height + 40, 32, col); b.alpha_composite(p, (25, 20)); return shadowed(b, 32, 6, 25)
def chat_box(prompt, n, w=920, size=40):
    s = prompt[:max(1, n)]
    p = para_img(s, 700, size, INK, w - 200); full = para_img(prompt, 700, size, INK, w - 200)
    h = full.height + 60; c = rrect(w, h, 40, WHT, 255, outline=COR + (255,), ow=4)
    c.alpha_composite(p, (w - 40 - p.width, 30))
    send = rrect(80, 80, 40, COR); ImageDraw.Draw(send).polygon([(26, 20), (26, 60), (58, 40)], fill=WHT + (255,)); c.alpha_composite(send, (24, h - 100))
    return shadowed(c, 40, 8, 30)
def typing(prompt, t, t0, t1): return int(len(prompt) * clamp((t - t0) / max(0.1, t1 - t0)))

# formula pieces (LTR, latin only)
def ftxt(s, size=44, col=None): return text_img(s, 700, size, col or NAV, rtl=False)
FORM = '=IF(B2>=50, "ناجح", "راسب")'
def formula_img(size=44, col=None):
    col = col or NAV
    parts = [('=IF(B2>=50,', col, False), ('"ناجح"', GRN, True), (',', col, False), ('"راسب"', RED, True), (')', col, False)]
    ims = [text_img(s, 700, size, c, rtl=r) for s, c, r in parts]
    ims = [ims[0], ims[1], ims[2], ims[3], ims[4]]
    w = sum(i.width + 4 for i in ims); h = max(i.height for i in ims)
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0)); x = 0
    for i in ims: out.alpha_composite(i, (x, (h - i.height) // 2 if i.height > h * 0.5 else h - i.height - 4)); x += i.width + 4
    return out
FIMG = formula_img()

# ---- s1 hook
H1a = text_img('تحفظ معادلات إكسل؟', 900, 104, INK); H1b = text_img('خلّ الذكاء الاصطناعي يكتبها!', 900, 84, COR)
FRAGS = ['=VLOOKUP(', '=IF(', 'SUMIF', '>=', '$B$2', 'COUNTIF(', ';', '=INDEX(']
def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    put(fr, H1a, W / 2, 270); appear(fr, H1b, W / 2, 400, t, 0.4, 0.6)
    out = smooth(prog(t, D * 0.45, D * 0.45 + 0.6))
    # confusing fragments (before)
    for i, s in enumerate(FRAGS):
        a = smooth(prog(t, 0.2 + i * 0.12, 0.6 + i * 0.12)) * (1 - out)
        if a <= 0: continue
        x = W / 2 + (-330 if i % 2 else 300) + (i % 3) * 30 - 30; y = 640 + (i // 2) * 150 + float_y(t, i) * 1.5
        put(fr, ftxt(s, 50, GRY), x, y, a * 0.9)
        if i in (1, 4, 6): put(fr, text_img('?', 900, 70, RED, rtl=False), x + 140, y - 40, a)
    # after: arabic bubble -> formula
    q = smooth(prog(t, D * 0.5, D * 0.5 + 0.5))
    if q > 0:
        put(fr, ubub('اوصف اللي تبيه بالعربي', NAV, 46), W / 2, 760, q, 0.9 + 0.1 * q)
        put(fr, arrow_down(COR), W / 2, 930 + 8 * math.sin(t * 2), smooth(prog(t, D * 0.62, D * 0.62 + 0.4)))
        r = smooth(prog(t, D * 0.7, D * 0.7 + 0.5))
        if r > 0:
            c = rrect(FIMG.width + 80, FIMG.height + 60, 30, WHT, 255, outline=COR + (255,), ow=4); c.alpha_composite(FIMG, (40, 30))
            put(fr, shadowed(c, 30, 8, 30), W / 2, 1110, r, 0.9 + 0.1 * r)
            put(fr, check(80), W / 2 + c.width / 2 + 10, 1040, smooth(prog(t, D * 0.8, D * 0.8 + 0.3)))
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
def arrow_down(col, h=90):
    im = Image.new('RGBA', (60, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((30, 6, 30, h - 30), fill=col + (255,), width=9); d.polygon([(30, h), (8, h - 34), (52, h - 34)], fill=col + (255,)); return im

# ---- sheet mock
NAMES = ['فهد', 'سعد', 'عبدالله', 'خالد', 'ناصر']; SC_ = [88, 45, 72, 39, 95]
def sheet(t, t_fill, D, fill_dur=1.6, show_formula=1.0, w=900):
    rh = 92; cols = [('A', 'الاسم', 300), ('B', 'الدرجة', 260), ('C', 'النتيجة', 340)]
    h = 60 + rh * 6 + 8; c = rrect(w, h, 26, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    # column letters bar (RTL sheet: A at right)
    d.rounded_rectangle((0, 0, w, 60), 26, fill=SOFT + (255,)); d.rectangle((0, 30, w, 60), fill=SOFT + (255,))
    x = w
    xs = []
    for L, name, cw in cols:
        xs.append((x - cw, x)); lt = text_img(L, 800, 30, GRY, rtl=False); c.alpha_composite(lt, (x - cw // 2 - lt.width // 2, 12)); x -= cw
    for i, (x0, x1) in enumerate(xs):
        if i: d.line((x1, 0, x1, h), fill=LINE + (255,), width=2)
    for r in range(7): d.line((0, 60 + r * rh, w, 60 + r * rh), fill=LINE + (255,), width=2)
    # header row
    for (L, name, cw), (x0, x1) in zip(cols, xs):
        tt = text_img(name, 800, 36, NAV); c.alpha_composite(tt, (int((x0 + x1) / 2 - tt.width / 2), 60 + (rh - tt.height) // 2))
    for k in range(5):
        y = 60 + (k + 1) * rh
        a = text_img(NAMES[k], 700, 38, INK); c.alpha_composite(a, (int(sum(xs[0]) / 2 - a.width / 2), y + (rh - a.height) // 2))
        b = text_img(str(SC_[k]), 700, 38, INK, rtl=False); c.alpha_composite(b, (int(sum(xs[1]) / 2 - b.width / 2), y + (rh - b.height) // 2))
        q = smooth(prog(t, t_fill + k * fill_dur / 5, t_fill + k * fill_dur / 5 + 0.3))
        if q > 0:
            ok = SC_[k] >= 50; col = GRN if ok else RED
            x0, x1 = xs[2]; d.rectangle((x0 + 3, y + 3, x1 - 3, y + rh - 3), fill=((220, 252, 231) if ok else (254, 226, 226)) + (int(255 * q),))
            r = text_img('ناجح' if ok else 'راسب', 800, 38, col); c.alpha_composite(fade(r, q), (int((x0 + x1) / 2 - r.width / 2), y + (rh - r.height) // 2))
    # selection outline moving down while filling
    p = clamp((t - t_fill) / fill_dur)
    if t > t_fill - 0.6:
        k = min(4, int(p * 5)); y = 60 + (k + 1) * rh; x0, x1 = xs[2]
        d.rectangle((x0 + 2, 60 + rh + 2, x1 - 2, y + rh - 2), outline=COR + (255,), width=5)
        d.rectangle((x0 - 6, y + rh - 10, x0 + 10, y + rh + 6), fill=COR + (255,))
    return shadowed(c, 26, 8, 30)
def fbar(n=None, w=900):
    c = rrect(w, 96, 24, WHT, 255, outline=COR + (255,), ow=4)
    fx = text_img('fx', 800, 36, COR, rtl=False); c.alpha_composite(fx, (24, (96 - fx.height) // 2))
    ImageDraw.Draw(c).line((90, 18, 90, 78), fill=LINE + (255,), width=3)
    f = FIMG if n is None else FIMG.crop((0, 0, max(1, int(FIMG.width * n)), FIMG.height))
    c.alpha_composite(f, (110, (96 - f.height) // 2)); return shadowed(c, 24, 6, 25)

P2 = 'عندي درجات الطلاب في العمود B، اكتب لي معادلة تكتب ناجح إذا الدرجة 50 أو أكثر، وراسب إذا أقل'
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('الأمر', NAV), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('اكتب له بالعربي', 900, 92, INK), W / 2, 390, t, 0.3, 0.6)
    t0 = 0.7; t1 = D * 0.8
    put(fr, chat_box(P2, typing(P2, t, t0, t1)), W / 2, 760, smooth(prog(t, 0.4, 0.8)))
    for i, (s, col) in enumerate((('العمود', NAV), ('الشرط', AMB), ('النتيجة', COR))):
        appear(fr, chip(s, col, size=38), W / 2 + (1 - i) * 280, 1060, t, D * 0.35 + i * D * 0.17, 0.5, kind='pop')
    side_photo(fr, t, 1420, 1.5, x=W - 120)
    stripl(fr, t); trans(fr, t, D); return fr

def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('النتيجة', GRN), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('المعادلة جاهزة!', 900, 92, INK), W / 2, 390, t, 0.3, 0.6)
    a = smooth(prog(t, 0.4, 0.8)); put(fr, fbar(clamp((t - 0.6) / 1.4)), W / 2, 550, a)
    b = smooth(prog(t, 0.7, 1.2)); put(fr, sheet(t, D * 0.45, D), W / 2, 1010, b, 0.96 + 0.04 * b, 20 * (1 - b))
    appear(fr, chip('اسحبها لتحت… وخلاص', NAV, size=40), W / 2, 1480, t, D * 0.42, 0.5)
    stripl(fr, t); trans(fr, t, D); return fr

STEPS = [('IF', 'يعني إذا', BLU), ('B2>=50', 'الشرط: 50 أو أكثر', AMB), ('ناجح / راسب', 'النتيجة حسب الشرط', GRN)]
def steps_card(t, t0, w=880):
    c = rrect(w, 360, 30, WHT, 255, outline=LINE + (255,), ow=3)
    for i, (k, v, col) in enumerate(STEPS):
        q = smooth(prog(t, t0 + i * 0.45, t0 + i * 0.45 + 0.35))
        if q <= 0: continue
        y = 30 + i * 108; n = rrect(70, 70, 35, col); nt = text_img(str(i + 1), 800, 36, WHT, rtl=False); n.alpha_composite(nt, ((70 - nt.width) // 2, (70 - nt.height) // 2 - 3))
        c.alpha_composite(fade(n, q), (w - 100, y + 10))
        kt = text_img(k, 800, 40, col, rtl=k[0] not in 'IB'); c.alpha_composite(fade(kt, q), (w - 130 - kt.width, y + 14))
        vt = text_img(v, 600, 36, INK); c.alpha_composite(fade(vt, q), (40, y + 18))
    return shadowed(c, 30, 8, 30)
def err_card(fixed):
    c = rrect(520, 130, 26, (254, 242, 242) if not fixed else (236, 253, 245), 255, outline=(RED if not fixed else GRN) + (255,), ow=4)
    t1 = text_img('#NAME?' if not fixed else 'ناجح', 800, 50, RED if not fixed else GRN, rtl=fixed); c.alpha_composite(t1, (520 - 40 - t1.width, (130 - t1.height) // 2))
    ic = xmark(70) if not fixed else check(70); c.alpha_composite(ic, (34, 30)); return shadowed(c, 26, 6, 25)
E0, E1 = err_card(False), err_card(True)
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('والأقوى', AMB, INK), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('خلّه يعلّمك', 900, 92, INK), W / 2, 390, t, 0.3, 0.6)
    a = smooth(prog(t, D * 0.06, D * 0.06 + 0.5)); put(fr, ubub('اشرح لي المعادلة خطوة خطوة'), W / 2 + 60, 560, a, 1, 18 * (1 - a))
    b = smooth(prog(t, D * 0.14, D * 0.14 + 0.5))
    if b > 0: put(fr, steps_card(t, D * 0.16), W / 2, 830, b, 0.95 + 0.05 * b)
    e = smooth(prog(t, D * 0.5, D * 0.5 + 0.5))
    if e > 0:
        fix = smooth(prog(t, D * 0.86, D * 0.86 + 0.4))
        put(fr, E0, W / 2 + 180, 1200, e * (1 - fix)); put(fr, E1, W / 2 + 180, 1200, fix)
    f = smooth(prog(t, D * 0.62, D * 0.62 + 0.5)); put(fr, ubub('وش المشكلة؟', NAV, 42), W / 2 - 150, 1390, f, 1, 18 * (1 - f))
    stripl(fr, t); trans(fr, t, D); return fr

CHK_L = ['اذكر أسماء الأعمدة', 'حدد رقم أول صف', 'جرّبها على نسخة من ملفك']
def checklist(t, t0, w=820):
    c = rrect(w, 330, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    for i, s in enumerate(CHK_L):
        y = 40 + i * 96; tx = text_img(s, 800, 46, INK); c.alpha_composite(tx, (w - 140 - tx.width, y + 6))
        d.rounded_rectangle((w - 110, y + 6, w - 50, y + 66), 14, outline=GRY + (255,), width=4)
        q = smooth(prog(t, t0 + i * 0.7, t0 + i * 0.7 + 0.35))
        if q > 0: c.alpha_composite(fade(check(64), q), (w - 112, y + 4))
    return shadowed(c, 34, 8, 30)
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('نصيحة', AMB, INK), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('عشان تطلع صح من أول مرة', 900, 80, INK), W / 2, 395, t, 0.3, 0.6)
    a = smooth(prog(t, 0.5, 1.0)); put(fr, checklist(t, D * 0.12, 780), W / 2 - 70, 700, a, 1, 24 * (1 - a))
    side_photo(fr, t, 700, 1.0, x=W - 95)
    b = smooth(prog(t, D * 0.62, D * 0.62 + 0.6))
    if b > 0:
        q = rrect(900, 300, 40, NAV); qt = text_img('وش المعادلة اللي تحتاجها؟', 900, 62, WHT); qs = text_img('اكتبها في التعليقات', 700, 46, AMB)
        q.alpha_composite(qt, ((900 - qt.width) // 2, 60)); q.alpha_composite(qs, ((900 - qs.width) // 2, 170))
        put(fr, shadowed(q, 40, 8, 30), W / 2, 1200, b, 0.94 + 0.06 * b)
        put(fr, arrow_down(COR), W / 2, 1440 + 10 * math.sin(t * 2), b)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('معلومة تستاهل تنتشر!', 900, 96, INK); CT2 = text_img('شاركها مع زملائك', 800, 60, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('معادلات إكسل', 900, 120, INK), W / 2, 280); put(fr, text_img('بدون حفظ!', 900, 120, COR), W / 2, 420)
    put(fr, text_img('اوصفها بالعربي… والذكاء الاصطناعي يكتبها', 800, 46, NAV), W / 2, 545)
    put(fr, fbar(), W / 2, 700); put(fr, sheet(50, 0, 10), W / 2, 1130)
    put(fr, chip('للمعلم والموظف', NAV, size=42), W / 2, 1600)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_cta, 's7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/ex_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_ex.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
