import sys, math, json
# mint + deep teal + coral (new palette)
PAL = ((236, 250, 244), (240, 98, 72), (10, 78, 84), (14, 40, 44), (84, 110, 112), (200, 228, 218), (255, 226, 216), (120, 190, 170))
HTAG = 'AI SETTINGS'; FIRST = 's1'; OUT = 'ciscenes'; CTA_T = [1.6, 3.2, 4.4]
exec(open('/home/claude/work/base.py').read())
TAG = 'مرة وحدة تكفي'
TEALD = (13, 148, 136)
# new background: soft dotted waves + big circles
def make_bg3():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for row in range(0, 34):
        y0 = row * 60
        for x in range(0, W + 60, 60):
            y = y0 + 14 * math.sin(x / 140 + row * 0.6)
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(205, 232, 222, 255))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g)
    gd.ellipse((-420, -300, 480, 520), fill=255); gd.ellipse((W - 380, 1400, W + 420, 2200), fill=230)
    blob = Image.new('RGBA', (W, H), TEALD + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.14)))
    b.alpha_composite(blob); return b
BGV = make_bg3()

def bub(txt, col, fg, size=40):
    tx = text_img(txt, 700, size, fg); b = rrect(tx.width + 60, tx.height + 40, 34, col); b.alpha_composite(tx, (30, 20)); return shadowed(b, 34, 6, 25)
REP = bub('أنا معلم… جاوبني باختصار', WHT, INK)
def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('كل محادثة جديدة', 800, 70, GRY), W / 2, 290, t, 0.2, 0.6)
    appear(fr, text_img('نفس الكلام؟', 900, 120, INK), W / 2, 420, t, 0.7, 0.6)
    T0 = [2.6, 3.4, 4.2]
    for i in range(3):
        a = smooth(prog(t, T0[i], T0[i] + 0.5)); y = 690 + i * 200
        if a <= 0: continue
        put(fr, REP, W / 2 + 40 - i * 30, y + float_y(t, i), a, 0.9 + 0.1 * a)
        c = text_img(f'{i + 1}x', 900, 56, COR, rtl=False); put(fr, c, W / 2 - 400 + i * 10, y, a)
    b = smooth(prog(t, D - 2.0, D - 1.5))
    if b > 0:
        put(fr, pill('تعبت من التكرار؟', COR), W / 2, 1380, b, 0.8 + 0.2 * back(prog(t, D - 2.0, D - 1.4)))
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

def doc_card(w=520, h=380):
    c = rrect(w, h, 32, WHT, 255, outline=TEALD + (255,), ow=5); d = ImageDraw.Draw(c)
    lb = text_img('تعليماتك', 800, 40, WHT); p = rrect(lb.width + 50, 66, 33, NAV); p.alpha_composite(lb, (25, (66 - lb.height) // 2)); c.alpha_composite(p, (w - 30 - p.width, 26))
    for k, L in enumerate([400, 440, 360, 300]): d.rounded_rectangle((w - 40 - L, 130 + k * 52, w - 40, 152 + k * 52), 11, fill=(214, 236, 228, 255))
    return shadowed(c, 32, 8, 30)
def mini_chat(w=260, h=200):
    c = rrect(w, h, 26, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((w - 30 - 150, 30, w - 30, 70), 16, fill=PAL[6] + (255,)); d.rounded_rectangle((30, 90, 30 + 170, 130), 16, fill=(214, 236, 228, 255))
    d.rounded_rectangle((30, h - 50, w - 30, h - 24), 13, outline=LINE + (255,), width=3)
    return shadowed(c, 26, 6, 25)
DOC = doc_card(); MC = mini_chat()
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('الحل اسمه', 800, 66, GRY), W / 2, 280, t, 0.2, 0.6)
    appear(fr, text_img('التعليمات المخصصة', 900, 104, TEALD), W / 2, 400, t, 0.8, 0.7)
    a = smooth(prog(t, 2.2, 2.8)); put(fr, DOC, W / 2, 720 + float_y(t, 0), a, 0.85 + 0.15 * a)
    appear(fr, pill('تكتبها مرة وحدة بس', NAV), W / 2, 960, t, 2.8, 0.5)
    xs = [W / 2 + 310, W / 2, W / 2 - 310]
    for i in range(3):
        t0 = D - 2.6 + i * 0.35; p = smooth(prog(t, t0, t0 + 0.5))
        if p <= 0: continue
        dash_path(fr, [(W / 2, 1010), (xs[i], 1170)], p, TEALD)
        put(fr, MC, xs[i], 1310, p, 0.8 + 0.2 * p)
        put(fr, CHK, xs[i] + 105, 1215, smooth(prog(t, t0 + 0.4, t0 + 0.7)))
    appear(fr, text_img('وتنطبق على كل محادثة جديدة', 800, 48, INK), W / 2, 1500, t, D - 2.4, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr

def gear(size=120, col=NAV):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n / 2
    for k in range(8):
        a = k * math.pi / 4; x = c + 0.38 * n * math.cos(a); y = c + 0.38 * n * math.sin(a)
        d.ellipse((x - 0.11 * n, y - 0.11 * n, x + 0.11 * n, y + 0.11 * n), fill=col + (255,))
    d.ellipse((0.17 * n, 0.17 * n, 0.83 * n, 0.83 * n), fill=col + (255,)); d.ellipse((0.36 * n, 0.36 * n, 0.64 * n, 0.64 * n), fill=WHT + (255,))
    return im.resize((size, size), Image.LANCZOS)
GEAR = gear()
ROWS = ['الإعدادات', 'التخصيص', 'التعليمات المخصصة']
def row_img(txt, hi):
    c = rrect(760, 130, 30, (PAL[6] if hi else WHT), 255, outline=(COR if hi else LINE) + (255,), ow=4)
    tx = text_img(txt, 800, 50, INK); c.alpha_composite(tx, (760 - 50 - tx.width, (130 - tx.height) // 2))
    ar = text_img('<', 800, 50, GRY, rtl=False); c.alpha_composite(ar, (40, (130 - ar.height) // 2)); return shadowed(c, 30, 6, 25)
RW = [(row_img(x, False), row_img(x, True)) for x in ROWS]
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وين ألقاها؟', 900, 96, INK), W / 2, 290, t, 0.2, 0.6)
    a = smooth(prog(t, 0.4, 1.0)); put(fr, GEAR, W / 2, 470, a, 1, 0)
    T0 = [1.0, 2.0, 3.0]
    for i, (r0, r1) in enumerate(RW):
        p = smooth(prog(t, T0[i], T0[i] + 0.5)); y = 680 + i * 190
        if p <= 0: continue
        hi = t > T0[i] + 0.7
        put(fr, r1 if hi else r0, W / 2 + (1 - p) * 200, y, p)
        if T0[i] + 0.3 < t < T0[i] + 1.1:
            q = smooth(prog(t, T0[i] + 0.3, T0[i] + 0.7)); hx = W / 2 - 100 + 120 * (1 - q); hy = y + 90 - 60 * q
            d = ImageDraw.Draw(fr); d.ellipse((hx - 26, hy - 26, hx + 26, hy + 26), fill=NAV + (150,), outline=WHT + (255,), width=4)
    appear(fr, text_img('في ChatGPT', 800, 46, GRY, rtl=False), W / 2, 1270, t, 0.6, 0.5)
    appear(fr, pill('متاحة حتى في النسخة المجانية', TEALD), W / 2, 1420, t, D - 2.6, 0.5)
    stripl(fr, t); trans(fr, t, D); return fr

EX = ['أنا معلم رياضيات للصف الثالث المتوسط', 'جاوبني بالعربي، باختصار، وبنقاط', 'مع مثال من الواقع']
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وش تكتب؟', 900, 100, INK), W / 2, 290, t, 0.2, 0.6)
    a = smooth(prog(t, 0.6, 1.1))
    box = rrect(940, 560, 36, WHT, 255, outline=NAV + (255,), ow=4)
    lb = text_img('مثال', 800, 38, WHT); p = rrect(lb.width + 46, 60, 30, COR); p.alpha_composite(lb, (23, (60 - lb.height) // 2)); box.alpha_composite(p, (940 - 30 - p.width, 24))
    total = sum(len(x) for x in EX); n = int(total * clamp((t - 1.3) / max(0.1, D - 3.2)))
    y = 130; caret = None
    for L in EX:
        s = L[:max(0, n)]; n -= len(L)
        if s:
            tx = text_img(s, 700, 44, INK); box.alpha_composite(tx, (940 - 50 - tx.width, y)); caret = (940 - 60 - tx.width, y)
        y += 120
    if caret and int(t * 2) % 2 == 0: ImageDraw.Draw(box).rounded_rectangle((caret[0] - 6, caret[1] + 8, caret[0], caret[1] + 70), 3, fill=COR + (255,))
    put(fr, shadowed(box, 36, 8, 30), W / 2, 820, a, 1, 30 * (1 - a))
    put(fr, check(110), W / 2, 1230, smooth(prog(t, D - 1.4, D - 1.0)), 0.6 + 0.4 * back(prog(t, D - 1.4, D - 0.9)))
    stripl(fr, t); trans(fr, t, D); return fr

def ans_card(label, col, lines, w=440, h=560, neat=False):
    c = rrect(w, h, 30, WHT, 255, outline=col + (255,), ow=5); d = ImageDraw.Draw(c)
    lb = text_img(label, 800, 44, WHT); p = rrect(lb.width + 50, 70, 35, col); p.alpha_composite(lb, (25, (70 - lb.height) // 2)); c.alpha_composite(p, ((w - p.width) // 2, 24))
    y = 130
    for L in lines:
        if neat:
            d.ellipse((w - 52, y, w - 30, y + 22), fill=col + (255,)); d.rounded_rectangle((w - 70 - L, y, w - 70, y + 22), 11, fill=(214, 236, 228, 255)); y += 64
        else:
            d.rounded_rectangle((w - 30 - L, y, w - 30, y + 18), 9, fill=(225, 225, 225, 255)); y += 34
    return shadowed(c, 30, 8, 30)
BEF = ans_card('قبل', (148, 163, 184), [380, 360, 390, 340, 380, 370, 300, 385, 360, 330, 380, 250])
AFT = ans_card('بعد', TEALD, [300, 260, 320, 220], neat=True)
def lock(size=90, col=NAV):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc((0.25 * n, 0.05 * n, 0.75 * n, 0.6 * n), 180, 360, fill=col + (255,), width=10 * S); d.rectangle((0.25 * n, 0.3 * n, 0.32 * n, 0.45 * n), fill=col + (255,)); d.rectangle((0.68 * n, 0.3 * n, 0.75 * n, 0.45 * n), fill=col + (255,))
    d.rounded_rectangle((0.15 * n, 0.42 * n, 0.85 * n, 0.95 * n), 0.08 * n, fill=col + (255,)); d.ellipse((0.44 * n, 0.58 * n, 0.56 * n, 0.7 * n), fill=WHT + (255,))
    return im.resize((size, size), Image.LANCZOS)
def warn_card():
    c = rrect(900, 150, 40, (255, 241, 236), 255, outline=COR + (255,), ow=4); c.alpha_composite(lock(90, COR), (900 - 40 - 90, 30))
    tx = text_img('لا تكتب فيها أي بيانات حساسة', 800, 48, INK); c.alpha_composite(tx, (900 - 150 - tx.width, (150 - tx.height) // 2)); return shadowed(c)
WARN = warn_card()
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والنتيجة؟', 900, 100, INK), W / 2, 290, t, 0.2, 0.6)
    a = smooth(prog(t, 0.6, 1.2)); put(fr, BEF, W / 2 + 240, 760, a, 1, 0)
    b = smooth(prog(t, 2.0, 2.6)); put(fr, AFT, W / 2 - 240, 760, b, 0.85 + 0.15 * back(prog(t, 2.0, 2.7)))
    appear(fr, text_img('رد على مقاسك من أول مرة', 800, 54, TEALD), W / 2, 1120, t, 2.4, 0.6)
    appear(fr, WARN, W / 2, 1360, t, D - 3.0, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('معلومة تستاهل تنتشر!', 900, 84, INK); CT2 = text_img('خلّ زملاءك يستفيدون', 800, 60, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('عرّف الذكاء الاصطناعي بنفسك', 900, 70, INK), W / 2, 300)
    put(fr, text_img('مرة وحدة بس!', 900, 130, COR), W / 2, 450)
    put(fr, BEF, W / 2 + 240, 860); put(fr, AFT, W / 2 - 240, 860)
    put(fr, pill('التعليمات المخصصة', TEALD), W / 2, 1300)
    put(fr, text_img('وفّر وقتك في كل محادثة', 800, 54, NAV), W / 2, 1440); put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_cta, 's7': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/ci_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_ci.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
