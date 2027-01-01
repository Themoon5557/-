import sys, math
# lavender paper + violet + deep indigo ink
PAL = ((245, 242, 252), (109, 40, 217), (46, 16, 101), (24, 20, 40), (98, 94, 120), (222, 214, 245), (236, 231, 250), (170, 150, 220))
HTAG = 'AI SKILL'; FIRST = 'p1'; OUT = 'pscenes'; CTA_T = [1.4, 2.8, 4.0]
exec(open('/home/claude/work/base.py').read())
_ms = open('/home/claude/work/minutes.py').read(); exec(_ms[_ms.index('def zoomed'):_ms.index('# ---------- icons')])
_cv = open('/home/claude/work/cv.py').read(); exec(_cv[_cv.index('def chatbox2'):_cv.index('# ---------- p3')])
TAG = 'لخّص ملفك'; AMB = (217, 119, 6); GRN = (22, 150, 100); RED = (220, 38, 38); BLU = (37, 99, 235); TEAL = (13, 148, 136)
_ex = open('/home/claude/work/explain.py').read(); exec(_ex[_ex.index('def bulb'):_ex.index('def make_bgx')]); exec(_ex[_ex.index('def shield'):_ex.index('def replybtn')])
CT1 = text_img('وش أطول ملف ودّك تلخّصه؟', 900, 74, INK); CT2 = text_img('اكتبه في التعليقات', 800, 60, COR)
def make_bgp():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for y in range(140, H, 90):
        for x in range(45 + (y // 90 % 2) * 45, W, 90): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=GRIDC + (70,))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((W - 520, -260, W + 340, 560), fill=255); gd.ellipse((-380, 1380, 460, 2240), fill=210)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(180)).point(lambda v: int(v * 0.13))); b.alpha_composite(bl); return b
BGV = make_bgp()
# ---------- pdf page / stack ----------
def page(w=420, h=540, lines=9, hl=None, tagc=RED):
    c = rrect(w, h, 22, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.polygon([(w - 90, 0), (w, 0), (w, 90)], fill=SOFT + (255,)); d.line((w - 90, 0, w, 90), fill=LINE + (255,), width=3)
    d.rounded_rectangle((30, 34, 150, 84), 12, fill=tagc + (255,)); p = text_img('PDF', 800, 30, WHT, rtl=False); c.alpha_composite(p, (90 - p.width // 2, 59 - p.height // 2))
    for i in range(lines):
        y = 130 + i * 42; x0 = 40 if i % 3 else 110
        if hl is not None and i in hl: d.rounded_rectangle((32, y - 10, w - 32, y + 22), 8, fill=(255, 236, 150, 255))
        d.rounded_rectangle((x0, y, w - 40, y + 12), 6, fill=(LINE if i % 4 else GRIDC) + (255,))
    return c
PG = shadowed(page(), 22, 6, 18)
def stack(n, t=0, spread=1.0):
    S = Image.new('RGBA', (640, 760), (0, 0, 0, 0))
    for k in range(n - 1, -1, -1):
        ang = (k - n / 2) * 2.2 * spread; im = PG.rotate(ang, expand=True, resample=Image.BICUBIC)
        S.alpha_composite(im, (320 - im.width // 2 + int(k * 9 * spread), 380 - im.height // 2 - int(k * 11 * spread)))
    return S
STK = stack(6)
def clock(s=120, col=NAV, t=0):
    S = 4; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((6, 6, n - 6, n - 6), fill=WHT + (255,), outline=col + (255,), width=int(0.08 * n)); c = n / 2
    a = t * 2.2; d.line((c, c, c + 0.28 * n * math.sin(a), c - 0.28 * n * math.cos(a)), fill=RED + (255,), width=int(0.06 * n))
    d.line((c, c, c + 0.2 * n * math.sin(a / 12 + 1), c - 0.2 * n * math.cos(a / 12 + 1)), fill=col + (255,), width=int(0.07 * n)); d.ellipse((c - 18, c - 18, c + 18, c + 18), fill=col + (255,))
    return im.resize((s, s), Image.LANCZOS)
def s_p1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('ملف 50 صفحة؟', 900, 110, INK), W / 2, 300)
    q = smooth(prog(t, 0.1, 1.0)); put(fr, STK, W / 2, 830 + float_y(t, 0) * 0.6, q, 0.9 + 0.1 * q)
    appear(fr, pillc('50 صفحة', RED, 52), W / 2 + 250, 540, t, 0.6, 0.4, kind='pop')
    for i, (lab, col) in enumerate((('لائحة', NAV), ('تعميم', COR), ('تقرير', TEAL))):
        put(fr, pillc(lab, col, 50), W / 2 + 280 - i * 280, 1290 + 20 * (1 - smooth(prog(t, 3.0 + i * 0.8, 3.4 + i * 0.8))), smooth(prog(t, 3.0 + i * 0.8, 3.4 + i * 0.8)))
    a = smooth(prog(t, D - 1.9, D - 1.4))
    if a > 0:
        row = Image.new('RGBA', (900, 140), (0, 0, 0, 0)); tx = text_img('وما عندك وقت تقراه؟', 900, 76, INK); ck = clock(120, NAV, t)
        row.alpha_composite(tx, (900 - tx.width, 70 - tx.height // 2)); row.alpha_composite(ck, (900 - tx.width - 140, 10)); put(fr, row, W / 2, 1500, a)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
# ---------- p2 upload + command ----------
def filechip(w=520):
    c = rrect(w, 110, 30, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((w - 96, 20, w - 24, 90), 14, fill=RED + (255,)); p = text_img('PDF', 800, 24, WHT, rtl=False); c.alpha_composite(p, (w - 60 - p.width // 2, 55 - p.height // 2))
    n = text_img('اللائحة', 700, 38, INK); c.alpha_composite(n, (w - 120 - n.width, 18)); s = text_img('PDF • 50 صفحة', 600, 28, GRY); c.alpha_composite(s, (w - 120 - s.width, 62))
    return shadowed(c, 30, 6, 24)
FC = filechip()
CMD = 'لخّص هذا الملف في 5 نقاط، واستخرج المواعيد والمطلوب مني'
CH = [('5 نقاط', COR, 0.15), ('المواعيد', AMB, 0.55), ('المطلوب مني', NAV, 0.85)]
def s_p2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('ارفعه واكتب', 900, 100, INK), W / 2, 290, t, 0.05, 0.4)
    q = smooth(prog(t, 0.4, 1.3)); put(fr, FC, W / 2 + 160 + 260 * (1 - q), 480 - 120 * (1 - q), q)
    appear(fr, pillc('تم الرفع', GRN, 40), W / 2 - 250, 480, t, 1.3, 0.35, kind='pop')
    T0 = 2.8; n = int(clamp((t - T0) / max(1, D - 3.6)) * len(CMD))
    put(fr, chatbox2(CMD[:n], caret=n < len(CMD), size=50), W / 2, 800, smooth(prog(t, 2.2, 2.7)))
    for i, (lab, col, m) in enumerate(CH):
        t0 = T0 + (D - 3.6) * m; a = smooth(prog(t, t0, t0 + 0.35))
        put(fr, pillc(lab, col, 50), [W / 2 + 230, W / 2 - 230, W / 2][i], [1150, 1150, 1300][i] + 20 * (1 - a), a)
    side_photo(fr, t, 1500, D * 0.7, 140)
    stripl(fr, t); trans(fr, t, D); return fr
# ---------- p3 before -> after ----------
PTS = ['الهدف من اللائحة', 'أهم 3 تغييرات', 'من تشمل', 'آلية التطبيق', 'الجهة المسؤولة']
def sumcard(t, t0):
    w, h = 900, 620; c = rrect(w, h, 40, WHT, 255, outline=COR + (255,), ow=4); d = ImageDraw.Draw(c)
    hd = text_img('الخلاصة', 800, 52, COR); c.alpha_composite(hd, (w - 50 - hd.width, 30))
    for i, p in enumerate(PTS):
        a = smooth(prog(t, t0 + i * 0.35, t0 + i * 0.35 + 0.3)); y = 130 + i * 92
        if a <= 0: continue
        bub = rrect(58, 58, 29, COR, int(255 * a)); nn = text_img(str(i + 1), 800, 32, WHT, rtl=False); bub.alpha_composite(nn, (29 - nn.width // 2, 29 - nn.height // 2))
        c.alpha_composite(bub, (w - 50 - 58, y)); tx = text_img(p, 700, 42, INK); tx.putalpha(tx.getchannel('A').point(lambda v: int(v * a)))
        c.alpha_composite(tx, (w - 130 - tx.width, y + 29 - tx.height // 2))
    return shadowed(c, 40, 8, 30)
def s_p3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('خلال ثواني…', 900, 96, INK), W / 2, 280, t, 0.05, 0.4)
    s = smooth(prog(t, 0.3, 1.2))
    if s < 1: put(fr, STK, W / 2 + 0 * s, 800 - 120 * s, 1 - s, 1 - 0.7 * s)
    a = smooth(prog(t, 0.9, 1.5))
    if a > 0: put(fr, sumcard(t, 1.3), W / 2, 760 + 40 * (1 - a), a, 0.9 + 0.1 * a)
    appear(fr, pillc('التاريخ: 15 رجب', AMB, 48), W / 2 + 200, 1250, t, 3.6, 0.4, kind='pop')
    appear(fr, pillc('المطلوب: نموذج', NAV, 48), W / 2 - 220, 1250, t, 4.3, 0.4, kind='pop')
    appear(fr, pillc('وش لازم تسوّي ✓', GRN, 54) if False else pillc('وش لازم تسوّي', GRN, 54), W / 2, 1420, t, 4.9, 0.4, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr
# ---------- p4 ask with page citation ----------
def qbubble(txt, col, fg, w=760):
    tt = text_img(txt, 800, 46, fg); c = rrect(min(w, tt.width + 80), tt.height + 50, 36, col); c.alpha_composite(tt, ((c.width - tt.width) // 2, 25)); return shadowed(c, 36, 6, 24)
CMD4 = 'جاوبني من الملف بس، واذكر رقم الصفحة'
def s_p4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والأقوى؟', 900, 104, INK), W / 2, 280, t, 0.03, 0.4)
    appear(fr, qbubble('متى آخر موعد للتقديم؟', NAV, WHT), W / 2 + 120, 470, t, 1.0, 0.4)
    T0 = 2.5; n = int(clamp((t - T0) / 3.0) * len(CMD4))
    put(fr, chatbox2(CMD4[:n], caret=n < len(CMD4), size=50), W / 2, 690, smooth(prog(t, 2.0, 2.4)))
    q = smooth(prog(t, 5.5, 6.0))
    if q > 0:
        c = rrect(620, 270, 36, WHT, 255, outline=LINE + (255,), ow=3); a1 = text_img('آخر موعد: 15 رجب', 800, 50, INK); c.alpha_composite(a1, (620 - 40 - a1.width, 40))
        ch = pillc('صفحة 12', COR, 40); c.alpha_composite(ch, (620 - 40 - ch.width, 135)); put(fr, shadowed(c, 36, 6, 24), W / 2 - 150, 1040 + 30 * (1 - q), q)
    p = smooth(prog(t, 5.9, 6.4))
    if p > 0:
        pg = page(300, 400, 7, hl=[3], tagc=COR); lb = text_img('ص 12', 800, 36, COR); pg.alpha_composite(lb, (300 - 40 - lb.width, 34))
        put(fr, shadowed(pg, 22, 6, 24), W - 240, 1130, p, 0.85 + 0.15 * p)
        dash_path(fr, [(W / 2 + 160, 1090), (W - 400, 1110)], p, COR)
    appear(fr, pillc('ترجع للمصدر وتتأكد بنفسك!', COR, 56), W / 2, 1460, t, 6.3, 0.4, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr
# ---------- p5 tips ----------
def lockic(s=130, col=NAV):
    S = 4; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc((0.28 * n, 0.08 * n, 0.72 * n, 0.56 * n), 180, 360, fill=col + (255,), width=int(0.09 * n)); d.line((0.325 * n, 0.32 * n, 0.325 * n, 0.46 * n), fill=col + (255,), width=int(0.09 * n)); d.line((0.675 * n, 0.32 * n, 0.675 * n, 0.46 * n), fill=col + (255,), width=int(0.09 * n))
    d.rounded_rectangle((0.16 * n, 0.42 * n, 0.84 * n, 0.94 * n), int(0.08 * n), fill=col + (255,)); d.ellipse((0.44 * n, 0.58 * n, 0.56 * n, 0.7 * n), fill=WHT + (255,))
    return im.resize((s, s), Image.LANCZOS)
def tipcard(ic, a, b, col):
    c = rrect(960, 250, 40, WHT, 255, outline=col + (255,), ow=4); c.alpha_composite(ic, (960 - 50 - 130, 60))
    x = text_img(a, 800, 52, INK); y = text_img(b, 700, 40, col); c.alpha_composite(x, (960 - 220 - x.width, 55)); c.alpha_composite(y, (960 - 220 - y.width, 145)); return shadowed(c, 40, 8, 28)
TC = [tipcard(lockic(130, RED), 'لا ترفع ملفات سرية', 'أو فيها بيانات شخصية', RED), tipcard(shield(), 'راجع الأرقام المهمة', 'من الملف نفسه', TEAL)]
def s_p5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحة', 900, 120, INK), W / 2, 300, t, 0.03, 0.4)
    appear(fr, TC[0], W / 2, 700, t, 0.4, 0.5); appear(fr, TC[1], W / 2, 1020, t, 4.3, 0.5)
    side_photo(fr, t, 1330, 1.4, 140)
    stripl(fr, t); trans(fr, t, D); return fr
def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, text_img('لخّص أي ملف PDF', 900, 108, INK), W / 2, 320); put(fr, text_img('في ثواني بالذكاء الاصطناعي', 900, 66, COR), W / 2, 470)
    put(fr, stack(6), W / 2 + 230, 940, 1, 0.62)
    dd = ImageDraw.Draw(fr); y = 940; dd.line((W / 2 + 20, y, W / 2 - 60, y), fill=NAV + (255,), width=12); dd.polygon([(W / 2 - 100, y), (W / 2 - 55, y - 30), (W / 2 - 55, y + 30)], fill=NAV + (255,))
    c = rrect(360, 470, 34, WHT, 255, outline=COR + (255,), ow=5); cd = ImageDraw.Draw(c)
    for i in range(5):
        yy = 60 + i * 80; cd.ellipse((360 - 80, yy, 360 - 36, yy + 44), fill=COR + (255,)); nn = text_img(str(i + 1), 800, 26, WHT, rtl=False); c.alpha_composite(nn, (360 - 58 - nn.width // 2, yy + 22 - nn.height // 2))
        cd.rounded_rectangle((40, yy + 14, 360 - 100, yy + 30), 8, fill=LINE + (255,))
    put(fr, shadowed(c, 34, 8, 28), W / 2 - 280, 940)
    put(fr, pillc('5 نقاط + رقم الصفحة', NAV, 56), W / 2, 1400)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'p1': s_p1, 'p2': zoomed(s_p2), 'p3': zoomed(s_p3, 0.02), 'p4': zoomed(s_p4, 0.02), 'p5': zoomed(s_p5), 'p6': s_cta, 'p7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/p_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_p.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
