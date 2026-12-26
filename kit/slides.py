import sys, math
# lavender + violet + deep indigo
PAL = ((243, 240, 252), (109, 64, 217), (30, 27, 75), (24, 22, 56), (100, 96, 128), (216, 208, 240), (232, 226, 250), (150, 130, 210))
HTAG = 'TEACHER TIP'; FIRST = 'p1'; OUT = 'pscenes'; CTA_T = [0.8, 2.6, 4.4]
exec(open('/home/claude/work/base.py').read())
TAG = 'للمعلمين'; RED = (220, 38, 38); GRN = (22, 150, 100); YELT = (250, 204, 21); AMB = (234, 88, 12)

def make_bgp():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for (cx, cy, r0) in ((W - 120, 260, 120), (140, 1650, 140)):
        for k in range(7): r = r0 + k * 70; d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=GRIDC + (40 - k * 4,), width=3)
    for y in range(40, H, 96):
        for x in range(40, W, 96): d.rectangle((x - 2, y - 2, x + 2, y + 2), fill=GRIDC + (40,))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((W / 2 - 600, 500, W / 2 + 600, 1500), fill=255)
    bl = Image.new('RGBA', (W, H), (255, 255, 255, 0)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(200)).point(lambda v: int(v * 0.55))); b.alpha_composite(bl); return b
BGV = make_bgp()
def drift(fn, amt=0.025):
    def g(t, D):
        fr = fn(t, D); z = 1 + amt * smooth(clamp(t / D))
        w, h = int(W * z), int(H * z); big = fr.resize((w, h), Image.BILINEAR); x, y = (w - W) // 2, (h - H) // 2
        return big.crop((x, y, x + W, y + H))
    return g
def pillc(txt, col, size=48, fg=WHT):
    t = text_img(txt, 800, size, fg); w = t.width + 80; h = t.height + 40
    p = rrect(w, h, h // 2, col); p.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2)); return shadowed(p, h // 2, 6, 25)
def xmark(s=100):
    c = rrect(s, s, s // 2, RED); d = ImageDraw.Draw(c); m = s * 0.3
    d.line((m, m, s - m, s - m), fill=WHT + (255,), width=s // 9); d.line((s - m, m, m, s - m), fill=WHT + (255,), width=s // 9); return c
XM = xmark()

# ---------- slide mockups (16:9 card 880x495)
SW, SH = 880, 495
def slide(bg=WHT, outline=LINE):
    return rrect(SW, SH, 26, bg, 255, outline=outline + (255,), ow=4)
def sl_crowded(lines=11, col=(120, 116, 150), lw=6):
    im = slide(); d = ImageDraw.Draw(im); d.rounded_rectangle((SW - 60 - 360, 34, SW - 60, 64), 8, fill=NAV + (255,))
    for k in range(lines):
        w = 760 - (k * 53) % 260; d.rounded_rectangle((SW - 60 - w, 92 + k * 34, SW - 60, 92 + k * 34 + lw * 2), 5, fill=col + (255,))
    return im
def sl_one_idea():
    im = slide(); t1 = text_img('دورة الماء', 900, 96, NAV); im.alpha_composite(t1, ((SW - t1.width) // 2, 70))
    d = ImageDraw.Draw(im); cx, cy = SW / 2, 330
    d.ellipse((cx - 150, cy - 70, cx - 10, cy + 50), fill=(191, 219, 254, 255)); d.ellipse((cx - 80, cy - 110, cx + 90, cy + 40), fill=(191, 219, 254, 255)); d.ellipse((cx + 20, cy - 60, cx + 160, cy + 50), fill=(191, 219, 254, 255))
    for k in range(5): x = cx - 100 + k * 50; d.line((x, cy + 70, x - 14, cy + 110), fill=(59, 130, 246, 255), width=8)
    return im
def sl_tiny():
    im = slide(); t = para_img('النتائج المتوقعة من المشروع تشمل تحسين مستوى الطلاب في مهارات القراءة والكتابة وزيادة المشاركة داخل الفصل', 600, 22, (110, 110, 130), 760)
    im.alpha_composite(t, (SW - 60 - t.width, 60)); return im
def sl_big():
    im = slide(); t = text_img('هدف الدرس', 900, 110, NAV); im.alpha_composite(t, ((SW - t.width) // 2, 90))
    t2 = text_img('القراءة بطلاقة', 800, 80, COR); im.alpha_composite(t2, ((SW - t2.width) // 2, 270)); return im
def sl_contrast(good):
    if good:
        im = slide((248, 250, 252)); t = text_img('قوانين الفصل', 900, 96, NAV); t2 = text_img('احترم دورك في الكلام', 800, 64, (51, 65, 85))
    else:
        im = slide(); t = text_img('قوانين الفصل', 900, 96, YELT); t2 = text_img('احترم دورك في الكلام', 800, 64, (186, 230, 253))
    im.alpha_composite(t, ((SW - t.width) // 2, 110)); im.alpha_composite(t2, ((SW - t2.width) // 2, 280)); return im
def sl_para():
    im = slide(); t = para_img('النباتات تصنع غذاءها بنفسها عن طريق عملية البناء الضوئي التي تحتاج إلى ضوء الشمس والماء وثاني أكسيد الكربون', 700, 36, INK, 760)
    im.alpha_composite(t, (SW - 60 - t.width, 70)); return im
def sl_points():
    im = slide(); d = ImageDraw.Draw(im)
    for k, s in enumerate(['ضوء الشمس', 'الماء', 'ثاني أكسيد الكربون']):
        y = 90 + k * 125; d.ellipse((SW - 120, y + 18, SW - 80, y + 58), fill=COR + (255,))
        t = text_img(s, 800, 62, NAV); im.alpha_composite(t, (SW - 140 - t.width, y))
    return im
def size_ruler(p):
    im = Image.new('RGBA', (860, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, s in enumerate((18, 24, 30, 40)):
        x = 860 - 80 - k * 220; ok = s >= 30
        t = text_img('أ', 800, int(s * 2.2), (GRN if ok else RED)); im.alpha_composite(t, (int(x - t.width / 2), 120 - t.height))
        n = text_img(str(s), 700, 34, GRY, rtl=False); im.alpha_composite(n, (int(x - n.width / 2), 140))
    return im
RULER = size_ruler(1)

def numbadge(n, s=150):
    c = rrect(s, s, s // 2, COR); t = text_img(str(n), 900, int(s * 0.55), WHT, rtl=False); c.alpha_composite(t, ((s - t.width) // 2, (s - t.height) // 2 - 6)); return shadowed(c, s // 2, 6, 30)

def mistake_scene(n, title, fix, before, after, extra=None):
    BEF = shadowed(before, 26, 8, 30); AFT = shadowed(after, 26, 8, 30, ) if after else None
    TT = text_img(title, 900, 82, INK); FX = pillc(fix, GRN, 50)
    def f(t, D):
        fr = BGV.copy(); header(fr, t, TAG)
        a = smooth(prog(t, 0.05, 0.4)); put(fr, numbadge(n), W / 2, 330, a, 0.7 + 0.3 * back(a))
        appear(fr, TT, W / 2, 500, t, 0.2, 0.4)
        sw = 0.5 * D; q = smooth(prog(t, sw, sw + 0.6))
        y = 960
        if q < 1:
            put(fr, BEF, W / 2 - 900 * q, y, 1 - q * 0.5, 1.12 - 0.1 * q)
            xa = smooth(prog(t, 0.22 * D, 0.22 * D + 0.3)) * (1 - q)
            if xa > 0: put(fr, XM, W / 2 + 430 - 900 * q, y - 260, xa)
        if q > 0:
            put(fr, AFT, W / 2 + 900 * (1 - q), y, q, 1.12)
            if q > 0.9: put(fr, check(100, GRN), W / 2 + 430, y - 260, smooth(prog(t, sw + 0.55, sw + 0.85)))
        if extra: extra(fr, t, D)
        if n == 3: side_photo(fr, t, 1600, 1.0, 120)
        appear(fr, FX, W / 2, 1400, t, sw + 0.35, 0.4, kind='pop')
        stripl(fr, t); trans(fr, t, D); return fr
    return f

# ---------- p1 hook
def projector():
    im = Image.new('RGBA', (900, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 900, 24), 12, fill=NAV + (255,)); d.line((450, 24, 450, 60), fill=NAV + (255,), width=8)
    s = sl_crowded(12).resize((800, 450), Image.LANCZOS); im.alpha_composite(s, (50, 60)); return im
PROJ = shadowed(projector(), 20, 8, 30)
def chair(col=(124, 112, 180)):
    im = Image.new('RGBA', (120, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((15, 0, 105, 70), 18, fill=col + (255,)); d.rounded_rectangle((5, 64, 115, 92), 12, fill=col + (255,)); d.rectangle((20, 92, 32, 130), fill=col + (255,)); d.rectangle((88, 92, 100, 130), fill=col + (255,)); return im
CHAIR = chair()
H1 = text_img('عرضك ممتاز…', 900, 110, INK); H2 = text_img('بس الطلاب سرحوا؟', 900, 120, COR)
def s_p1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG); put(fr, H1, W / 2, 300); put(fr, H2, W / 2, 450)
    put(fr, PROJ, W / 2, 880)
    for i in range(4):
        x = W / 2 - 330 + i * 220; put(fr, CHAIR, x, 1330)
        for k in range(3):
            ph = (t * 0.6 + k / 3 + i * 0.27) % 1
            z = text_img('z', 800, 34 + k * 8, GRY, rtl=False); put(fr, z, x + 20 + 30 * ph, 1240 - 120 * ph, min(1, (1 - ph) * 2) * smooth(prog(t, 0.6, 1.2)))
    appear(fr, pillc('السبب… في الشرائح نفسها!', NAV, 52), W / 2, 1560, t, 0.55 * D, 0.45, kind='pop')
    stripl(fr, 5); trans(fr, t, D, tin=False); return fr

def ex_ruler(fr, t, D):
    a = smooth(prog(t, 0.5 * D + 0.6, 0.5 * D + 1.1))
    if a > 0: put(fr, RULER, W / 2, 1610, a)
def ex_voice(fr, t, D):
    a = smooth(prog(t, 0.5 * D + 0.7, 0.5 * D + 1.2))
    if a > 0:
        b = rrect(620, 120, 40, NAV); tt = text_img('والشرح منك أنت 🎙'.replace(' 🎙', ''), 800, 50, WHT); b.alpha_composite(tt, ((620 - tt.width) // 2, (120 - tt.height) // 2))
        put(fr, shadowed(b, 40, 6, 25), W / 2, 1590, a)
S_P2 = mistake_scene(1, 'كلام كثير في الشريحة', 'فكرة وحدة لكل شريحة', sl_crowded(), sl_one_idea())
S_P3 = mistake_scene(2, 'خط صغير ما ينقري', 'خط 30 أو أكبر', sl_tiny(), sl_big(), ex_ruler)
S_P4 = mistake_scene(3, 'ألوان ما تتباين', 'غامق على خلفية فاتحة', sl_contrast(False), sl_contrast(True))
S_P5 = mistake_scene(4, 'تقرأ الشريحة حرف حرف', 'الشريحة للنقاط فقط', sl_para(), sl_points(), ex_voice)

# ---------- p6 summary
SUM = [('قلّل', COR), ('كبّر', AMB), ('وضّح', GRN), ('اشرح', (37, 99, 235))]
def stile(txt, col):
    c = rrect(400, 260, 44, WHT, 255, outline=col + (255,), ow=6); tt = text_img(txt, 900, 100, col); c.alpha_composite(tt, ((400 - tt.width) // 2, (260 - tt.height) // 2)); return shadowed(c, 44, 8, 30)
STL = [stile(*s) for s in SUM]
def s_p6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('الخلاصة', 900, 120, INK), W / 2, 340, t, 0.0, 0.3)
    for i, s in enumerate(STL):
        t0 = 0.15 + i * 0.4; a = smooth(prog(t, t0, t0 + 0.3))
        if a > 0: put(fr, s, W / 2 + 230 - (i % 2) * 460, 760 + (i // 2) * 320, a, 0.85 + 0.15 * back(a))
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('أي خطأ كنت تسوّيه؟', 900, 92, INK); CT2 = text_img('اكتبه في التعليقات', 800, 62, COR)
def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, pillc('للمعلمين', NAV, 50), W / 2, 220)
    put(fr, text_img('4 أخطاء', 900, 170, COR), W / 2, 420); put(fr, text_img('تخرّب عرضك التقديمي', 900, 96, INK), W / 2, 590)
    put(fr, shadowed(sl_crowded(), 26, 8, 30), W / 2, 1000, 1, 0.95); put(fr, xmark(150), W / 2 + 380, 760)
    put(fr, pillc('وكيف تتجنبها؟', GRN, 60), W / 2, 1380)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'p1': s_p1, 'p2': drift(S_P2), 'p3': drift(S_P3), 'p4': drift(S_P4), 'p5': drift(S_P5), 'p6': s_p6, 'p7': s_cta, 'p8': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/p_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_slides.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D), out=OUT)
