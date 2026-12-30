import sys, math
# lavender + violet + amber (lightbulb theme)
PAL = ((246, 243, 253), (124, 58, 237), (46, 16, 101), (28, 20, 50), (105, 98, 125), (226, 220, 244), (240, 235, 252), (170, 150, 220))
HTAG = 'AI SKILL'; FIRST = 'p1'; OUT = 'exscenes'; CTA_T = [0.5, 1.7, 2.9]
exec(open('/home/claude/work/base.py').read())
_ms = open('/home/claude/work/minutes.py').read()
exec(_ms[_ms.index('def zoomed'):_ms.index('# ---------- icons')])
_cv = open('/home/claude/work/cv.py').read()
exec(_cv[_cv.index('def chatbox2'):_cv.index('# ---------- p3')])
TAG = 'افهم أي موضوع'; AMB = (217, 119, 6); GRN = (22, 150, 100); RED = (220, 38, 38); BLU = (37, 99, 235); TEAL = (13, 148, 136)
CT1 = text_img('وش الموضوع اللي تبي تفهمه؟', 900, 74, INK); CT2 = text_img('اكتبه في التعليقات', 800, 60, COR)

def bulb(s=120, col=AMB, a=255):
    S = 4; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.18 * n, 0.05 * n, 0.82 * n, 0.68 * n), fill=col + (a,))
    d.rounded_rectangle((0.34 * n, 0.6 * n, 0.66 * n, 0.82 * n), int(0.04 * n), fill=col + (a,))
    for k in range(2): d.rounded_rectangle((0.36 * n, (0.84 + k * 0.07) * n, 0.64 * n, (0.88 + k * 0.07) * n), int(0.02 * n), fill=NAV + (a,))
    d.arc((0.32 * n, 0.2 * n, 0.68 * n, 0.56 * n), 200, 290, fill=(255, 255, 255, int(a * 0.8)), width=int(0.05 * n))
    return im.resize((s, s), Image.LANCZOS)
def make_bgx():
    b = Image.new('RGBA', (W, H), CRM + (255,)); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for y in range(40, H, 70):
        for x in range(40 + (y // 70 % 2) * 35, W, 70): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=GRIDC + (90,))
    b.alpha_composite(ov)
    for (x, y, s) in ((90, 640, 110), (W - 90, 1080, 130), (110, 1500, 90), (W - 120, 1720, 80), (W - 80, 420, 70)):
        bb = bulb(s, GRIDC, 40); b.alpha_composite(bb, (int(x - s / 2), int(y - s / 2)))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-400, 1200, 560, 2200), fill=255); gd.ellipse((W - 460, -320, W + 360, 520), fill=220)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12))); b.alpha_composite(bl)
    bl2 = Image.new('RGBA', (W, H), AMB + (0,)); g2 = Image.new('L', (W, H), 0); ImageDraw.Draw(g2).ellipse((W - 320, 860, W + 320, 1480), fill=255)
    bl2.putalpha(g2.filter(ImageFilter.GaussianBlur(150)).point(lambda v: int(v * 0.07))); b.alpha_composite(bl2); return b
BGV = make_bgx()

# ---------- p1: dense page + confused question marks
def densepage(w=560, h=700):
    c = rrect(w, h, 30, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((w - 300, 40, w - 40, 76), 16, fill=NAV + (255,))
    for j in range(17):
        y = 110 + j * 33; ww = [0.95, 0.9, 0.97, 0.85, 0.92][j % 5]
        d.rounded_rectangle((w - 40 - (w - 80) * ww, y, w - 40, y + 14), 7, fill=GRIDC + (150,))
    return shadowed(c, 30, 10, 35)
DP = densepage()
QM = text_img('؟', 900, 130, COR)
def s_p1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('موضوع ما دخل مخك؟', 900, 90, INK), W / 2, 300)
    put(fr, DP, W / 2, 880 + float_y(t, 0))
    for i, (x, y, ph) in enumerate(((W / 2 - 360, 640, 0), (W / 2 + 370, 760, 1), (W / 2 - 330, 1120, 2), (W / 2 + 340, 1180, 3))):
        t0 = (0.08 + 0.08 * i) * D; q = smooth(prog(t, t0, t0 + 0.45))
        put(fr, QM, x, y + 10 * math.sin(t * 1.5 + ph), q, 0.7 + 0.3 * q)
    for i, lab in enumerate(('قريته مرة', 'ومرتين…')):
        t0 = (0.3 + 0.17 * i) * D; put(fr, pillc(lab, NAV if i == 0 else COR, 50), W / 2 + 190 - i * 380, 1360, smooth(prog(t, t0, t0 + 0.4)))
    appear(fr, text_img('وبرضه مو فاهم؟', 900, 88, RED), W / 2, 1560, t, 0.7 * D, 0.45)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

# ---------- p2: the command typed
CMD = 'اشرح لي هذا الموضوع كأني عمري 12 سنة، بمثال من حياتي اليومية'
CH2 = [('كأني عمري 12', COR, 0.42), ('مثال من حياتي', AMB, 0.85)]
def s_p2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('اكتب للذكاء الاصطناعي', 900, 88, INK), W / 2, 300, t, 0.05, 0.4)
    T0 = 0.1 * D; n = int(clamp((t - T0) / (0.7 * D)) * len(CMD))
    put(fr, chatbox2(CMD[:n], caret=n < len(CMD), size=50), W / 2, 680, smooth(prog(t, 0.03, 0.3)))
    for i, (lab, col, m) in enumerate(CH2):
        t0 = T0 + 0.7 * D * m; a = smooth(prog(t, t0, t0 + 0.35))
        put(fr, pillc(lab, col, 52), W / 2 + (220 if i == 0 else -220), 1060 + 20 * (1 - a), a)
    bl = smooth(prog(t, 0.82 * D, 0.95 * D))
    if bl > 0:
        g = Image.new('RGBA', (360, 360), (0, 0, 0, 0)); m = Image.new('L', (360, 360), 0); ImageDraw.Draw(m).ellipse((30, 30, 330, 330), fill=int(120 * bl))
        g.putalpha(m.filter(ImageFilter.GaussianBlur(40))); gg = Image.new('RGBA', (360, 360), AMB + (0,)); gg.putalpha(g.getchannel('A'))
        put(fr, gg, W / 2, 1360); put(fr, bulb(200), W / 2, 1360, bl, 0.85 + 0.15 * bl)
    side_photo(fr, t, 1620, 0.5 * D, 140)
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- p3: cloud computing example, drawer -> safe locker
def drawer(s=300):
    S = 2; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0.08 * n, 0.3 * n, 0.92 * n, 0.95 * n), 20 * S, fill=(180, 120, 70, 255))
    d.rounded_rectangle((0.14 * n, 0.4 * n, 0.86 * n, 0.62 * n), 12 * S, fill=(150, 95, 50, 255)); d.rounded_rectangle((0.14 * n, 0.68 * n, 0.86 * n, 0.9 * n), 12 * S, fill=(150, 95, 50, 255))
    for k in (0.51, 0.79): d.rounded_rectangle((0.42 * n, (k - 0.02) * n, 0.58 * n, (k + 0.02) * n), 6 * S, fill=(240, 220, 190, 255))
    for k in range(3): d.rounded_rectangle(((0.2 + k * 0.2) * n, (0.12 + k * 0.03) * n, (0.36 + k * 0.2) * n, 0.42 * n), 6 * S, fill=WHT + (255,), outline=LINE + (255,), width=3 * S)
    return im.resize((s, s), Image.LANCZOS)
def locker(s=300, glow=1.0):
    S = 2; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for (cx, cy, r) in ((0.3, 0.32, 0.18), (0.52, 0.22, 0.22), (0.72, 0.34, 0.17)): d.ellipse(((cx - r) * n, (cy - r) * n, (cx + r) * n, (cy + r) * n), fill=(221, 214, 254, 255))
    d.rounded_rectangle((0.12 * n, 0.3 * n, 0.88 * n, 0.5 * n), 30 * S, fill=(221, 214, 254, 255))
    d.rounded_rectangle((0.22 * n, 0.42 * n, 0.78 * n, 0.95 * n), 22 * S, fill=COR + (255,))
    d.ellipse((0.4 * n, 0.58 * n, 0.6 * n, 0.78 * n), fill=WHT + (255,)); d.ellipse((0.46 * n, 0.64 * n, 0.54 * n, 0.72 * n), fill=COR + (255,))
    return im.resize((s, s), Image.LANCZOS)
def keyic(s=110, col=AMB):
    S = 4; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.05 * n, 0.3 * n, 0.45 * n, 0.7 * n), fill=col + (255,)); d.ellipse((0.16 * n, 0.41 * n, 0.34 * n, 0.59 * n), fill=(0, 0, 0, 0))
    d.rectangle((0.4 * n, 0.45 * n, 0.95 * n, 0.55 * n), fill=col + (255,)); d.rectangle((0.75 * n, 0.55 * n, 0.83 * n, 0.68 * n), fill=col + (255,)); d.rectangle((0.87 * n, 0.55 * n, 0.95 * n, 0.65 * n), fill=col + (255,))
    return im.resize((s, s), Image.LANCZOS)
def device(kind, s=120):
    c = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    if kind == 'phone': d.rounded_rectangle((s * 0.3, s * 0.08, s * 0.7, s * 0.92), 14, fill=NAV + (255,)); d.rounded_rectangle((s * 0.35, s * 0.16, s * 0.65, s * 0.8), 8, fill=(221, 214, 254, 255))
    elif kind == 'laptop': d.rounded_rectangle((s * 0.15, s * 0.2, s * 0.85, s * 0.68), 10, fill=NAV + (255,)); d.rounded_rectangle((s * 0.2, s * 0.25, s * 0.8, s * 0.63), 6, fill=(221, 214, 254, 255)); d.rounded_rectangle((s * 0.05, s * 0.7, s * 0.95, s * 0.8), 8, fill=NAV + (255,))
    else: d.rounded_rectangle((s * 0.15, s * 0.12, s * 0.85, s * 0.88), 14, fill=NAV + (255,)); d.rounded_rectangle((s * 0.21, s * 0.18, s * 0.79, s * 0.8), 8, fill=(221, 214, 254, 255))
    w = rrect(s + 30, s + 30, 30, WHT, 255, outline=LINE + (255,), ow=3); w.alpha_composite(c, (15, 15)); return shadowed(w, 30, 6, 25)
DRW = drawer(); LCK = locker(); KEY = keyic(); DEV = [device(k) for k in ('phone', 'laptop', 'tablet')]
def lab_under(fr, txt, x, y, a, col=GRY): put(fr, text_img(txt, 800, 44, col), x, y, a)
def s_p3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('مثلًا…', 900, 80, GRY), W / 2, 280, t, 0.02, 0.4)
    appear(fr, text_img('وش هي الحوسبة السحابية؟', 900, 72, INK), W / 2, 400, t, 0.06 * D, 0.4)
    a = smooth(prog(t, 0.28 * D, 0.4 * D)); xL, xR, y = W / 2 + 260, W / 2 - 260, 860
    put(fr, DRW, xL, y + 30 * (1 - a), a); lab_under(fr, 'درج مكتبك', xL, y + 200, a)
    if t > 0.45 * D:
        q = smooth(prog(t, 0.45 * D, 0.58 * D)); dd = ImageDraw.Draw(fr)
        x1 = xL - 170; x2 = x1 - (x1 - (xR + 170)) * q; dd.line((x1, y, x2, y), fill=AMB + (255,), width=10)
        if q > 0.95: dd.polygon([(xR + 170, y), (xR + 200, y - 22), (xR + 200, y + 22)], fill=AMB + (255,))
    b = smooth(prog(t, 0.55 * D, 0.68 * D)); put(fr, LCK, xR, y + 30 * (1 - b) + float_y(t, 1) * 0.6, b, 0.9 + 0.1 * b)
    lab_under(fr, 'خزانة آمنة', xR, y + 200, b, COR)
    k = smooth(prog(t, 0.7 * D, 0.82 * D)); put(fr, KEY, xR + 180 - 60 * k, y + 90, k)
    for i, dv in enumerate(DEV):
        t0 = (0.76 + 0.05 * i) * D; q = smooth(prog(t, t0, t0 + 0.4)); x = W / 2 + 280 - i * 280
        put(fr, dv, x, 1330 + 30 * (1 - q), q)
        if q > 0: dash_path(fr, [(xR, y + 245), (x, 1250)], q * 0.9, COR)
    appear(fr, pillc('تفتحها من أي مكان بمفتاحك!', NAV, 52), W / 2, 1540, t, 0.86 * D, 0.4, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- p4: quiz me, one by one
CMD4 = 'اختبرني بثلاث أسئلة، واحد واحد… وصحّح لي غلطي'
def qcard(i, state, w=900):
    col = {0: LINE, 1: GRN, 2: RED}[state]
    c = rrect(w, 140, 34, WHT, 255, outline=col + (255,), ow=5)
    nb = rrect(84, 84, 42, COR); tt = text_img(f'س{i + 1}', 800, 38, WHT); nb.alpha_composite(tt, ((84 - tt.width) // 2, (84 - tt.height) // 2)); c.alpha_composite(nb, (w - 30 - 84, 28))
    d = ImageDraw.Draw(c); d.rounded_rectangle((180, 50, w - 150, 70), 10, fill=LINE + (255,)); d.rounded_rectangle((330, 86, w - 150, 102), 8, fill=SOFT + (255,))
    if state == 1: c.alpha_composite(check(76, GRN), (40, 32))
    if state == 2: c.alpha_composite(text_img('صحّحها', 800, 36, RED), (40, 46))
    return shadowed(c, 34, 6, 25)
def s_p4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والأقوى؟', 900, 104, INK), W / 2, 290, t, 0.03, 0.4)
    T0 = 0.08 * D; n = int(clamp((t - T0) / (0.4 * D)) * len(CMD4))
    put(fr, chatbox2(CMD4[:n], caret=n < len(CMD4), size=50), W / 2, 580, smooth(prog(t, 0.03, 0.25)))
    for i in range(3):
        t0 = (0.45 + 0.1 * i) * D; a = smooth(prog(t, t0, t0 + 0.35))
        st = 0
        if t > t0 + 0.5: st = 2 if (i == 1 and t < 0.8 * D) else 1
        put(fr, qcard(i, st), W / 2 + 120 * (1 - a), 900 + i * 180, a)
    appear(fr, pillc('تتأكد إنك فهمت صح!', COR, 56), W / 2, 1480, t, 0.84 * D, 0.4, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- p5: tip
def shield(s=130, col=TEAL):
    S = 4; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0.5 * n, 0.04 * n), (0.9 * n, 0.2 * n), (0.86 * n, 0.55 * n), (0.5 * n, 0.96 * n), (0.14 * n, 0.55 * n), (0.1 * n, 0.2 * n)], fill=col + (255,))
    d.line([(0.32 * n, 0.5 * n), (0.45 * n, 0.63 * n), (0.7 * n, 0.36 * n)], fill=WHT + (255,), width=int(0.09 * n), joint='curve')
    return im.resize((s, s), Image.LANCZOS)
def replybtn(txt, col):
    t_ = text_img(txt, 800, 54, col); w = t_.width + 100; c = rrect(w, 120, 60, WHT, 255, outline=col + (255,), ow=5); c.alpha_composite(t_, ((w - t_.width) // 2, (120 - t_.height) // 2)); return shadowed(c, 60, 6, 25)
RB = [replybtn('أبسط', COR), replybtn('أعطني مثال ثاني', AMB)]
def s_p5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحة', 900, 120, INK), W / 2, 290, t, 0.03, 0.4)
    appear(fr, text_img('ما فهمت الشرح؟ قل له', 800, 64, GRY), W / 2, 420, t, 0.1 * D, 0.4)
    for i, b in enumerate(RB):
        t0 = (0.2 + 0.14 * i) * D; q = smooth(prog(t, t0, t0 + 0.4)); y = 640 + i * 190
        tap = t0 + 0.7; sc = 1 - 0.05 * math.sin(math.pi * clamp((t - tap) / 0.3)) if t > tap else 1
        put(fr, b, W / 2 + 160 * (1 - q), y, q, sc)
    c = rrect(920, 260, 40, WHT, 255, outline=TEAL + (255,), ow=4); c.alpha_composite(shield(), (920 - 50 - 130, 65))
    a1 = text_img('المعلومات المهمة؟', 800, 54, INK); a2 = text_img('راجعها من مصدر موثوق', 700, 44, TEAL)
    c.alpha_composite(a1, (920 - 220 - a1.width, 60)); c.alpha_composite(a2, (920 - 220 - a2.width, 150)); c = shadowed(c, 40, 8, 28)
    appear(fr, c, W / 2, 1260, t, 0.6 * D, 0.5)
    side_photo(fr, t, 1560, 0.85 * D, 140)
    stripl(fr, t); trans(fr, t, D); return fr

def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, text_img('افهم أي موضوع صعب', 900, 98, INK), W / 2, 330); put(fr, text_img('بأمر واحد للذكاء الاصطناعي', 900, 70, COR), W / 2, 480)
    put(fr, DP.resize((int(DP.width * 0.6), int(DP.height * 0.6)), Image.LANCZOS).rotate(5, expand=True, resample=Image.BICUBIC), W / 2 + 230, 940, 0.85)
    put(fr, QM, W / 2 + 230, 940)
    g = Image.new('RGBA', (420, 420), AMB + (0,)); m = Image.new('L', (420, 420), 0); ImageDraw.Draw(m).ellipse((40, 40, 380, 380), fill=110); g.putalpha(m.filter(ImageFilter.GaussianBlur(45)))
    put(fr, g, W / 2 - 230, 940); put(fr, bulb(260), W / 2 - 230, 940)
    put(fr, pillc('كأني عمري 12 سنة', NAV, 60), W / 2, 1360)
    put(fr, pillc('+ مثال من حياتي', AMB, 54), W / 2, 1520)
    put(fr, STRIPL, W / 2, 1830); return fr

SC = {'p1': s_p1, 'p2': zoomed(s_p2), 'p3': zoomed(s_p3, 0.02), 'p4': zoomed(s_p4, 0.02), 'p5': zoomed(s_p5), 'p6': s_cta, 'p7': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/ex_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_ex.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D), out=OUT)
