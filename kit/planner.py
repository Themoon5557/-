import sys, math, random
# lavender + violet + deep indigo
PAL = ((244, 241, 252), (124, 58, 237), (30, 27, 75), (24, 22, 52), (100, 96, 130), (221, 214, 243), (235, 230, 250), (180, 168, 228))
HTAG = 'AI SKILL'; FIRST = 'p1'; OUT = 'pscenes'; CTA_T = [1.2, 3.2, 4.4]
exec(open('/home/claude/work/base.py').read())
TAG = 'رتّب أسبوعك'; RED = (220, 38, 38); GRN = (22, 150, 100); AMB = (245, 158, 11); BLU = (37, 99, 235); PINK = (236, 72, 153)
def make_bgp():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for y in range(140, H, 220): d.line((0, y, W, y), fill=GRIDC + (45,), width=2)
    for x in range(0, W, 216): d.line((x, 0, x, H), fill=GRIDC + (25,), width=2)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((W - 500, 1300, W + 300, 2200), fill=230); gd.ellipse((-350, -250, 450, 520), fill=200)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.13))); b.alpha_composite(bl); return b
BGV = make_bgp()
def chip(txt, col, fg=WHT, size=38):
    tx = text_img(txt, 700, size, fg); c = rrect(tx.width + 54, tx.height + 34, (tx.height + 34) // 2, col); c.alpha_composite(tx, (27, 17)); return shadowed(c, 38, 6, 25)
def fade(im, q):
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * q))); return im
TASKS = [('تصحيح أوراق', BLU), ('اجتماع', PINK), ('تقرير', AMB), ('إيميلات', GRN), ('تحضير درس', COR), ('مراجعة ملف', (14, 116, 144))]
TCH = [chip(s, c) for s, c in TASKS]
DAYS = ['الأحد', 'الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس']
# table: col x centers right->left
CX = [W - 150 - i * 195 for i in range(5)]
PLAN = [(0, 0, 0), (0, 3, 1), (1, 1, 0), (1, 4, 1), (2, 2, 0), (2, 5, 1), (3, 0, 0), (3, 3, 1), (4, 4, 0), (4, 1, 1)]  # day, task, slot
def week(t, t0, w0=1000, top=0, urgent=None, step=0.12):
    im = rrect(w0, 700, 40, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w0, 100), 40, fill=NAV + (255,)); d.rectangle((0, 50, w0, 100), fill=NAV + (255,))
    for i, dn in enumerate(DAYS):
        x = w0 - 100 - i * 195; tx = text_img(dn, 800, 34, WHT); im.alpha_composite(tx, (int(x - tx.width / 2), 50 - tx.height // 2))
        if i: d.line((x + 97, 110, x + 97, 680), fill=LINE + (255,), width=2)
    for k, (dy, tk, sl) in enumerate(PLAN):
        q = smooth(prog(t, t0 + k * step, t0 + k * step + 0.4))
        if q <= 0: continue
        x = w0 - 100 - dy * 195; y = 130 + sl * 190; s, c = TASKS[tk]
        blk = rrect(176, 160, 22, c, int(255 * q)); tx = para_img(s, 800, 30, WHT, 150, align='center') if False else text_img(s, 800, 28, WHT)
        if tx.width > 160: tx = tx.resize((160, int(tx.height * 160 / tx.width)), Image.LANCZOS)
        blk.alpha_composite(fade(tx, q), ((176 - tx.width) // 2, (160 - tx.height) // 2))
        if urgent is not None and (dy, tk) in ((0, 0), (1, 1), (2, 2)):
            u = smooth(prog(t, urgent, urgent + 0.5))
            if u > 0: ImageDraw.Draw(blk).rounded_rectangle((2, 2, 173, 157), 22, outline=RED + (int(255 * u),), width=8); blk.alpha_composite(fade(flag(46), u), (120, 8))
        im.alpha_composite(blk, (int(x - 88), int(y + (1 - q) * 30)))
    fq = smooth(prog(t, t0 + len(PLAN) * step, t0 + len(PLAN) * step + 0.6))
    if fq > 0:
        for i in range(5):
            x = w0 - 100 - i * 195; b = rrect(176, 120, 22, (220, 245, 232), int(255 * fq), outline=GRN + (int(255 * fq),), ow=3)
            tx = text_img('ساعة فاضية', 700, 26, GRN); b.alpha_composite(fade(tx, fq), ((176 - tx.width) // 2, 20)); b.alpha_composite(fade(check(40, GRN), fq), (68, 66))
            im.alpha_composite(b, (int(x - 88), 530))
    return shadowed(im)
def flag(size):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, n - 1, n - 1), fill=WHT + (255,))
    d.rectangle((0.3 * n, 0.2 * n, 0.37 * n, 0.82 * n), fill=RED + (255,)); d.polygon([(0.37 * n, 0.2 * n), (0.78 * n, 0.34 * n), (0.37 * n, 0.5 * n)], fill=RED + (255,)); return im.resize((size, size), Image.LANCZOS)
SCAT = [(780, 660, -8, 0), (300, 760, 10, 1), (620, 960, 6, 2), (240, 1150, -10, 3), (820, 1260, 9, 4), (480, 1420, -6, 5)]
def s_p1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('مهام كثيرة…', 900, 100, INK), W / 2, 290, t, 0.2, 0.7)
    appear(fr, text_img('وما تدري من وين تبدأ؟', 800, 60, COR), W / 2, 410, t, 0.7, 0.7)
    sw = D * 0.55; m = smooth(prog(t, sw, sw + 1.0))
    for i, c in enumerate(TCH):
        a = smooth(prog(t, 0.4 + i * 0.15, 0.9 + i * 0.15))
        if a <= 0 or m >= 1: continue
        x, y, r, ph = SCAT[i]; im = c.rotate(r * (1 - m), expand=True, resample=Image.BICUBIC)
        put(fr, im, x + (W / 2 - x) * m, y + 10 * math.sin(t * 1.4 + ph) + (1000 - y) * m, a * (1 - m), 1 - 0.5 * m)
    if m > 0: put(fr, week(t, sw + 0.4, step=0.06), W / 2, 1000, m, 0.85 + 0.15 * m)
    appear(fr, chip('في دقيقة!', NAV, size=46), W / 2, 1590, t, sw + 1.2, 0.6)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
def chatbox(txt, n, w=960):
    s = txt[:n].strip()
    while True:
        try: p = para_img(s if s else 'ا', 600, 40, INK, w - 170); break
        except IndexError: s = s[:-1]
    h = max(150, p.height + 60); box = rrect(w, h, 36, WHT, 255, outline=COR + (170,), ow=3); d = ImageDraw.Draw(box)
    if s: box.alpha_composite(p, (w - 40 - p.width, (h - p.height) // 2))
    d.ellipse((28, h // 2 - 38, 104, h // 2 + 38), fill=COR + (255,)); d.polygon([(56, h // 2 - 16), (56, h // 2 + 16), (84, h // 2)], fill=(255, 255, 255, 255))
    return shadowed(box)
def s_p2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('الخطوة 1', NAV), W / 2, 250, t, 0.15, 0.5)
    appear(fr, text_img('اكتب كل مهامك زي ما هي', 900, 74, INK), W / 2, 370, t, 0.3, 0.7)
    appear(fr, text_img('بدون ترتيب', 800, 56, COR), W / 2, 470, t, 0.8, 0.6)
    box = rrect(960, 520, 40, WHT, 255, outline=LINE + (255,), ow=3); put(fr, shadowed(box), W / 2, 900, smooth(prog(t, 0.6, 1.1)))
    for i, c in enumerate(TCH):
        t0 = D * 0.2 + i * D * 0.09; q = smooth(prog(t, t0, t0 + 0.5))
        if q <= 0: continue
        col, row = i % 2, i // 2; x = W / 2 + 220 - col * 440; y = 760 + row * 140
        put(fr, c, x, y - (1 - q) * 60, q, 0.8 + 0.2 * back(prog(t, t0, t0 + 0.6)))
    appear(fr, chip('كلها مرة وحدة', COR, size=44), W / 2, 1300, t, D * 0.78, 0.6)
    side_photo(fr, t, 1480, 1.0)
    stripl(fr, t); trans(fr, t, D); return fr
PROMPT = 'رتّبها لي في جدول من الأحد إلى الخميس حسب الأهمية والموعد، وخلّ لي ساعة فاضية كل يوم'
def s_p3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('الخطوة 2', NAV), W / 2, 250, t, 0.15, 0.5)
    appear(fr, text_img('وقل له:', 900, 74, INK), W / 2, 360, t, 0.3, 0.6)
    n = int(clamp((t - 0.6) / (D * 0.5)) * len(PROMPT)); put(fr, chatbox(PROMPT, n), W / 2, 560, smooth(prog(t, 0.3, 0.8)))
    a = smooth(prog(t, D * 0.55, D * 0.55 + 0.7))
    if a > 0: put(fr, week(t, D * 0.55, 1000, step=D * 0.025), W / 2, 1180, a, 0.92 + 0.08 * a)
    stripl(fr, t); trans(fr, t, D); return fr
def s_p4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('والأقوى؟', RED), W / 2, 250, t, 0.15, 0.5)
    appear(fr, text_img('حدد العاجل… وقسّم الكبير', 900, 70, INK), W / 2, 370, t, 0.4, 0.7)
    put(fr, week(99, 0, 1000, urgent=D * 0.15).resize((840, 655), Image.LANCZOS), W / 2, 820, smooth(prog(t, 0.2, 0.7)))
    b = smooth(prog(t, D * 0.45, D * 0.45 + 0.6))
    if b > 0:
        big = chip('تقرير نهاية الفصل', AMB, size=46); put(fr, big, W / 2, 1300, b)
        for i, s in enumerate(['جمع البيانات', 'كتابة المسودة', 'المراجعة']):
            t0 = D * 0.55 + i * D * 0.08; q = smooth(prog(t, t0, t0 + 0.5))
            if q > 0:
                x = W / 2 + 330 - i * 330; ImageDraw.Draw(fr).line((W / 2, 1350, x, 1440), fill=AMB + (int(200 * q),), width=5)
                put(fr, chip(s, WHT, INK, 36), x, 1490, q, 0.8 + 0.2 * back(prog(t, t0, t0 + 0.6)))
    stripl(fr, t); trans(fr, t, D); return fr
CHK_L = ['وقت دوامك', 'مواعيدك الثابتة', 'المهام اللي لها موعد تسليم']
def checklist(t, t0, w=820):
    c = rrect(w, 330, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    for i, s in enumerate(CHK_L):
        y = 40 + i * 96; tx = text_img(s, 800, 46, INK); c.alpha_composite(tx, (w - 140 - tx.width, y + 6))
        d.rounded_rectangle((w - 110, y + 6, w - 50, y + 66), 14, outline=GRY + (255,), width=4)
        q = smooth(prog(t, t0 + i * 0.7, t0 + i * 0.7 + 0.35))
        if q > 0: c.alpha_composite(fade(check(64), q), (w - 112, y + 4))
    return shadowed(c, 34, 8, 30)
def s_p5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('نصيحة', AMB, INK), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('عشان يطلع الجدول واقعي', 900, 78, INK), W / 2, 395, t, 0.3, 0.6)
    a = smooth(prog(t, 0.5, 1.0)); put(fr, checklist(t, D * 0.1, 780), W / 2 - 70, 700, a, 1, 24 * (1 - a))
    side_photo(fr, t, 700, 1.0, x=W - 95)
    b = smooth(prog(t, D * 0.55, D * 0.55 + 0.6))
    if b > 0:
        q = rrect(900, 300, 40, NAV); qt = text_img('وش أكثر مهمة تاخذ وقتك؟', 900, 60, WHT); qs = text_img('اكتبها في التعليقات', 700, 46, (196, 181, 253))
        q.alpha_composite(qt, ((900 - qt.width) // 2, 60)); q.alpha_composite(qs, ((900 - qs.width) // 2, 170)); put(fr, shadowed(q, 40, 8, 30), W / 2, 1200, b, 0.94 + 0.06 * b)
    stripl(fr, t); trans(fr, t, D); return fr
CT1 = text_img('لا توقف هنا!', 900, 104, INK); CT2 = text_img('شارك المقطع مع زملائك', 800, 60, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('رتّب أسبوعك', 900, 124, INK), W / 2, 290); put(fr, text_img('في دقيقة!', 900, 124, COR), W / 2, 430)
    put(fr, text_img('بأمر واحد للذكاء الاصطناعي', 800, 48, NAV), W / 2, 560)
    put(fr, week(99, 0, 1000), W / 2, 1060); put(fr, chip('للمعلم والموظف وأي شخص', NAV, size=42), W / 2, 1640)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'p1': s_p1, 'p2': s_p2, 'p3': s_p3, 'p4': s_p4, 'p5': s_p5, 'p6': s_cta, 'p7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/p_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_p.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
