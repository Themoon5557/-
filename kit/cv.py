import sys, math
# powder blue-gray + indigo + amber (new palette)
PAL = ((242, 245, 251), (67, 56, 202), (23, 27, 66), (20, 22, 44), (96, 102, 124), (218, 222, 240), (231, 234, 250), (160, 166, 215))
HTAG = 'AI SKILL'; FIRST = 'p1'; OUT = 'cvscenes'; CTA_T = [0.5, 1.7, 2.9]
exec(open('/home/claude/work/base.py').read())
_ms = open('/home/claude/work/minutes.py').read()
exec(_ms[_ms.index('def zoomed'):_ms.index('# ---------- m1')])
TAG = 'سيرتك بالذكاء الاصطناعي'; AMB = (217, 119, 6); RED = (220, 38, 38); GRN = (22, 150, 100); BLU = (37, 99, 235)
CT1 = text_img('لا توقف هنا!', 900, 110, INK); CT2 = text_img('وش الوظيفة اللي تحلم فيها؟', 800, 58, COR)

def make_bgc():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for k in range(7):  # faint stacked paper sheets on the edges
        x = -120 + (k % 2) * (W - 140); y = 260 + k * 250
        d.rounded_rectangle((x, y, x + 260, y + 340), 22, outline=GRIDC + (26,), width=3)
        for j in range(5): d.line((x + 30, y + 60 + j * 50, x + 230, y + 60 + j * 50), fill=GRIDC + (22,), width=3)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-420, 1200, 520, 2200), fill=255); gd.ellipse((W - 460, -300, W + 360, 520), fill=200)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.11))); b.alpha_composite(bl)
    bl2 = Image.new('RGBA', (W, H), AMB + (0,)); g2 = Image.new('L', (W, H), 0); ImageDraw.Draw(g2).ellipse((W - 300, 900, W + 300, 1500), fill=255)
    bl2.putalpha(g2.filter(ImageFilter.GaussianBlur(150)).point(lambda v: int(v * 0.07))); b.alpha_composite(bl2); return b
BGV = make_bgc()

# ---------- CV page drawing
SECS = [('نبذة قصيرة', COR), ('الخبرات والإنجازات', BLU), ('المهارات', AMB), ('المؤهلات', GRN)]
def cvdoc(p, w=660, h=900, plain=False):
    c = rrect(w, h, 30, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    hc = GRY if plain else COR
    d.rounded_rectangle((0, 0, w, 190), 30, fill=hc + (255,)); d.rectangle((0, 140, w, 190), fill=hc + (255,))
    d.ellipse((w - 170, 35, w - 50, 155), fill=(255, 255, 255, 200))
    d.ellipse((w - 140, 55, w - 80, 105), fill=hc + (160,)); d.pieslice((w - 160, 95, w - 60, 175), 180, 360, fill=hc + (160,))
    d.rounded_rectangle((w - 480, 60, w - 200, 88), 14, fill=(255, 255, 255, 235)); d.rounded_rectangle((w - 420, 110, w - 200, 130), 10, fill=(255, 255, 255, 150))
    if plain:
        for j in range(13):
            y = 240 + j * 48; ww = [0.9, 0.7, 0.85, 0.6, 0.8][j % 5]
            d.rounded_rectangle((w - 50 - (w - 100) * ww, y, w - 50, y + 18), 9, fill=LINE + (255,))
        return shadowed(c, 30, 10, 35)
    y = 220
    for i, (lab, col) in enumerate(SECS):
        a = clamp(p * 4 - i)
        if a <= 0: break
        tt = text_img(lab, 800, 34, col)
        tt = tt.copy(); tt.putalpha(tt.getchannel('A').point(lambda v: int(v * a)))
        c.alpha_composite(tt, (w - 50 - tt.width, y)); d.rectangle((w - 50 - tt.width, y + tt.height + 4, w - 50, y + tt.height + 8), fill=col + (int(255 * a),))
        n = 3 if i == 1 else 2
        for j in range(n):
            yy = y + 72 + j * 40; ww = (0.86 - 0.12 * j) * a
            if i == 1: d.ellipse((w - 62, yy + 2, w - 48, yy + 16), fill=col + (int(255 * a),))
            d.rounded_rectangle((w - 72 - (w - 140) * ww, yy, w - 72, yy + 16), 8, fill=LINE + (int(255 * a),))
        if i == 2:
            for k in range(3):
                d.rounded_rectangle((w - 72 - k * 150 - 130, y + 160, w - 72 - k * 150, y + 196), 18, fill=col + (int(70 * a),))
        y += 72 + n * 40 + (60 if i == 2 else 30)
    return shadowed(c, 30, 10, 35)
CV_PLAIN = cvdoc(0, plain=True)

def envelope(s=150, col=NAV):
    S = 3; n = s * S; im = Image.new('RGBA', (n, int(n * 0.7)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); h = int(n * 0.7)
    d.rounded_rectangle((0, 0, n - 1, h - 1), 14 * S, fill=WHT + (255,), outline=col + (255,), width=5 * S)
    d.line([(8 * S, 8 * S), (n / 2, h * 0.58), (n - 8 * S, 8 * S)], fill=col + (255,), width=5 * S, joint='curve')
    return shadowed(im.resize((s, int(s * 0.7)), Image.LANCZOS), 14, 5, 20)
ENV = envelope()

# ---------- p1: hook — CV sent everywhere, zero replies
H1 = text_img('سيرتك الذاتية', 900, 110, INK); H1b = text_img('ترسلها لكل وظيفة…', 900, 76, COR)
def s_p1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG); put(fr, H1, W / 2, 300); put(fr, H1b, W / 2, 430)
    put(fr, CV_PLAIN.resize((int(CV_PLAIN.width * 0.62), int(CV_PLAIN.height * 0.62)), Image.LANCZOS), W / 2, 930 + float_y(t, 0))
    targets = [(200, 760), (W - 200, 760), (180, 1180), (W - 180, 1180)]
    for i, (x, y) in enumerate(targets):
        t0 = 0.12 * D + i * 0.1 * D; q = smooth(prog(t, t0, t0 + 0.5))
        if q <= 0: continue
        sx, sy = W / 2 + (x - W / 2) * q, 930 + (y - 930) * q
        put(fr, ENV, sx, sy + float_y(t, i) * 0.6, min(1, q * 1.5), 0.6 + 0.4 * q)
    rp = smooth(prog(t, 0.6 * D, 0.75 * D))
    pc = pillc('الردود: 0', RED, 66)
    put(fr, pc, W / 2, 1470, rp, 0.85 + 0.15 * back(rp) if rp < 1 else 1)
    appear(fr, text_img('وما أحد يرد؟', 900, 84, NAV), W / 2, 1640, t, 0.72 * D, 0.4)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

# ---------- p2: tasks vs achievements (before -> after)
def card2(label, txt, col, fg, w=900):
    lines = wrap_rtl(txt, 800, 50, w - 110); lh = 80; h = 130 + lh * len(lines)
    h = 70 + lh * len(lines); c = rrect(w, h, 36, WHT, 255, outline=col + (255,), ow=5)
    y = 40
    for ln in lines:
        tt = text_img(ln, 800, 50, fg); c.alpha_composite(tt, (w - 55 - tt.width, y)); y += lh
    c = shadowed(c, 36, 8, 30); tg = pillc(label, col, 36)
    out = Image.new('RGBA', (c.width, c.height + tg.height // 2), (0, 0, 0, 0)); out.alpha_composite(c, (0, tg.height // 2))
    out.alpha_composite(tg, (c.width - 90 - tg.width, 0)); return out
BEF = card2('مهمة', 'مسؤول عن تقارير القسم', GRY, GRY)
AFT = card2('إنجاز', 'جهّزت تقرير شهري وفّر على الإدارة ساعات من المتابعة', COR, INK)
def arrow_down(s=110, col=AMB):
    S = 3; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((n * 0.38, 0, n * 0.62, n * 0.55), 10 * S, fill=col + (255,)); d.polygon([(n * 0.12, n * 0.5), (n * 0.88, n * 0.5), (n / 2, n * 0.95)], fill=col + (255,))
    return im.resize((s, s), Image.LANCZOS)
ARD = arrow_down()
def s_p2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('السبب غالبًا…', 900, 90, INK), W / 2, 300, t, 0.03, 0.4)
    appear(fr, text_img('تكتب مهام… مو إنجازات!', 900, 78, COR), W / 2, 430, t, 0.1 * D, 0.4)
    a1 = smooth(prog(t, 0.34 * D, 0.46 * D)); put(fr, BEF, W / 2 + 200 * (1 - a1), 720, a1)
    q = smooth(prog(t, 0.5 * D, 0.62 * D))
    if q > 0:
        d = ImageDraw.Draw(fr); x0 = W / 2 - 330; d.line((x0 + 660 * (1 - q), 760, W / 2 + 330, 760), fill=RED + (int(180 * q),), width=7)
    put(fr, ARD, W / 2, 940 + 10 * math.sin(t * 3), smooth(prog(t, 0.52 * D, 0.62 * D)))
    a2 = smooth(prog(t, 0.6 * D, 0.74 * D)); put(fr, AFT, W / 2, 1210 + 40 * (1 - a2), a2, 0.94 + 0.06 * a2)
    if t > 0.8 * D: put(fr, check(80, GRN), W / 2 - 420, 1050, smooth(prog(t, 0.8 * D, 0.88 * D)))
    side_photo(fr, t, 1560, 0.45 * D)
    stripl(fr, t); trans(fr, t, D); return fr

def chatbox2(txt, w=920, caret=False, size=46):
    lines = wrap_rtl(txt, 800, size, w - 190) if txt else []
    lh = int(size * 1.6); h = max(200, 70 + lh * max(1, len(lines)))
    c = rrect(w, h, 40, WHT, 255, outline=COR + (255,), ow=6); d = ImageDraw.Draw(c)
    send = rrect(76, 76, 38, COR); dd = ImageDraw.Draw(send); dd.polygon([(24, 22), (58, 38), (24, 54), (30, 38)], fill=WHT + (255,)); c.alpha_composite(send, (24, h - 100))
    y = 35; last = None
    for ln in lines:
        tt = text_img(ln, 800, size, INK); x = w - 50 - tt.width; c.alpha_composite(tt, (x, y)); last = (x, y, tt); y += lh
    if caret and last:
        x, y_, tt = last; d.rectangle((x - 10, y_ + 14, x - 4, y_ + tt.height - 10), fill=COR + (255,))
    return shadowed(c, 40, 8, 30)
# ---------- p3: the command typed
CMD = 'أنت خبير توظيف. هذي خبراتي… اكتب لي سيرة ذاتية من صفحة وحدة، وحوّل كل مهمة إلى إنجاز يبدأ بفعل'
CH3 = [('الدور: خبير توظيف', BLU), ('خبراتك كما هي', AMB), ('صفحة وحدة', NAV), ('كل مهمة إنجاز', COR)]
def s_p3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('اكتب للذكاء الاصطناعي', 900, 88, INK), W / 2, 300, t, 0.05, 0.4)
    T0 = 0.08 * D; n = int(clamp((t - T0) / (0.8 * D)) * len(CMD))
    put(fr, chatbox2(CMD[:n], caret=n < len(CMD), size=46), W / 2, 680, smooth(prog(t, 0.03, 0.3)))
    marks = [0.12, 0.3, 0.62, 0.85]
    for i, (lab, col) in enumerate(CH3):
        t0 = T0 + 0.8 * D * marks[i]; a = smooth(prog(t, t0, t0 + 0.35))
        x = W / 2 + (230 if i % 2 == 0 else -230); y = 1150 + (i // 2) * 170
        put(fr, pillc(lab, col, 46), x, y + 20 * (1 - a), a)
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- p4: the CV builds itself
def s_p4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وخلال ثواني…', 900, 92, INK), W / 2, 300, t, 0.03, 0.4)
    appear(fr, text_img('سيرة مرتبة وجاهزة', 900, 76, COR), W / 2, 420, t, 0.1 * D, 0.4)
    p = clamp((t - 0.2 * D) / (0.65 * D)); a = smooth(prog(t, 0.08 * D, 0.25 * D))
    doc = cvdoc(p); put(fr, doc, W / 2 + 120, 1050 + 30 * (1 - a), a, 0.9 + 0.1 * a)
    for i, (lab, col) in enumerate(SECS):
        t0 = 0.2 * D + 0.65 * D * i / 4; b = smooth(prog(t, t0, t0 + 0.35))
        if b > 0:
            put(fr, check(58, col), 150, 760 + i * 190, b, 0.8 + 0.2 * b)
    if t > 0.88 * D: side_photo(fr, t, 1620, 0.88 * D, 140)
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- p5: match with the job ad
def jobad(w=430, h=520):
    c = rrect(w, h, 28, WHT, 255, outline=AMB + (255,), ow=4); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, 96), 28, fill=AMB + (255,)); d.rectangle((0, 60, w, 96), fill=AMB + (255,))
    tt = text_img('إعلان الوظيفة', 900, 40, WHT); c.alpha_composite(tt, ((w - tt.width) // 2, 48 - tt.height // 2))
    for j in range(7):
        y = 140 + j * 52; ww = [0.85, 0.6, 0.75, 0.5, 0.8, 0.65, 0.4][j]
        d.rounded_rectangle((w - 40 - (w - 80) * ww, y, w - 40, y + 18), 9, fill=LINE + (255,))
    for j, y in enumerate((140, 296)): d.rounded_rectangle((w - 40 - 140, y - 6, w - 40, y + 24), 12, fill=AMB + (90,))
    return shadowed(c, 28, 8, 30)
JOB = jobad()
KW = [('إدارة الوقت', BLU), ('العمل بالفريق', GRN), ('Excel', AMB)]
def meter(v, w=860):
    h = 54; c = rrect(w, h, h // 2, LINE); fw = int(w * v)
    col = RED if v < 0.6 else (AMB if v < 0.8 else GRN)
    if fw > h: c.alpha_composite(rrect(fw, h, h // 2, col), (w - fw, 0))
    return c, col
def s_p5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والأقوى؟', 900, 104, INK), W / 2, 290, t, 0.03, 0.4)
    appear(fr, text_img('قارنها بإعلان الوظيفة', 900, 74, COR), W / 2, 410, t, 0.1 * D, 0.4)
    a = smooth(prog(t, 0.12 * D, 0.28 * D))
    put(fr, JOB, W / 2 + 230, 820 + float_y(t, 1) * 0.5, a)
    small = cvdoc(1).resize((int(660 * 0.58), int(900 * 0.58)), Image.LANCZOS)
    put(fr, small, W / 2 - 240, 820 + float_y(t, 2) * 0.5, smooth(prog(t, 0.18 * D, 0.32 * D)))
    for i, (lab, col) in enumerate(KW):  # missing keywords fly from the ad into a row
        t0 = (0.36 + 0.1 * i) * D; q = smooth(prog(t, t0, t0 + 0.6))
        if q <= 0: continue
        tx = W / 2 + 320 - i * 320; ty = 1150
        x = W / 2 + 230 + (tx - W / 2 - 230) * q; y = 760 + (ty - 760) * q - 120 * math.sin(math.pi * q)
        put(fr, pillc(lab, col, 36), x, y, min(1, q * 2), 0.8 + 0.2 * q)
    v = 0.55 + 0.37 * smooth(prog(t, 0.4 * D, 0.82 * D))
    if t > 0.32 * D:
        m, col = meter(v); al = smooth(prog(t, 0.32 * D, 0.42 * D)); put(fr, m, W / 2, 1300, al)
        put(fr, text_img('التطابق مع الوظيفة', 800, 46, GRY), W / 2 + 160, 1390, al)
        put(fr, text_img(f'{int(round(v * 100))}%', 900, 64, col, rtl=False), W / 2 - 260, 1390, al)
    appear(fr, pillc('سيرة مفصّلة على الوظيفة بالضبط', NAV, 54), W / 2, 1570, t, 0.84 * D, 0.4, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- p6: tip — three rules with drawn icons
def ic_x(s=120, col=RED):
    S = 4; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, n - 1, n - 1), fill=col + (255,))
    for a, b in (((0.32, 0.32), (0.68, 0.68)), ((0.68, 0.32), (0.32, 0.68))): d.line([(a[0] * n, a[1] * n), (b[0] * n, b[1] * n)], fill=WHT + (255,), width=int(0.1 * n))
    return im.resize((s, s), Image.LANCZOS)
def ic_lens(s=120, col=BLU):
    S = 4; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, n - 1, n - 1), fill=col + (255,))
    d.ellipse((0.24 * n, 0.22 * n, 0.62 * n, 0.6 * n), outline=WHT + (255,), width=int(0.08 * n)); d.line([(0.57 * n, 0.56 * n), (0.76 * n, 0.76 * n)], fill=WHT + (255,), width=int(0.1 * n))
    return im.resize((s, s), Image.LANCZOS)
def ic_lock(s=120, col=NAV):
    S = 4; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, n - 1, n - 1), fill=col + (255,))
    d.arc((0.33 * n, 0.2 * n, 0.67 * n, 0.56 * n), 180, 360, fill=WHT + (255,), width=int(0.07 * n))
    d.rounded_rectangle((0.27 * n, 0.42 * n, 0.73 * n, 0.76 * n), int(0.06 * n), fill=WHT + (255,)); d.ellipse((0.46 * n, 0.53 * n, 0.54 * n, 0.61 * n), fill=col + (255,))
    return im.resize((s, s), Image.LANCZOS)
RULES = [(ic_x(), 'لا تخليه يألّف خبرات', 'اكتب اللي سويته فعلًا بس'), (ic_lens(), 'راجع كل رقم بنفسك', 'الأرقام والتواريخ والأسماء'), (ic_lock(), 'لا بيانات حساسة', 'لا رقم هوية ولا عنوان بيتك')]
def rulecard(ic, a, b, w=920):
    c = rrect(w, 220, 40, WHT, 255, outline=LINE + (255,), ow=3); c.alpha_composite(ic, (w - 40 - ic.width, 50))
    t1 = text_img(a, 800, 52, INK); t2 = text_img(b, 600, 36, GRY)
    c.alpha_composite(t1, (w - 190 - t1.width, 42)); c.alpha_composite(t2, (w - 190 - t2.width, 128)); return shadowed(c, 40, 8, 28)
RC = [rulecard(*r) for r in RULES]
def s_p6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحة', 900, 120, INK), W / 2, 300, t, 0.03, 0.4)
    appear(fr, text_img('أنت المسؤول عن سيرتك', 900, 70, COR), W / 2, 430, t, 0.1 * D, 0.4)
    for i, c in enumerate(RC):
        t0 = (0.15 + 0.25 * i) * D; a = smooth(prog(t, t0, t0 + 0.45))
        put(fr, c, W / 2 - 160 * (1 - a), 720 + i * 290, a)
    stripl(fr, t); trans(fr, t, D); return fr

def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, text_img('سيرتك الذاتية', 900, 140, INK), W / 2, 340); put(fr, text_img('بأمر واحد للذكاء الاصطناعي', 900, 70, COR), W / 2, 500)
    put(fr, CV_PLAIN.resize((int(660 * 0.5), int(900 * 0.5)), Image.LANCZOS).rotate(6, expand=True, resample=Image.BICUBIC), W / 2 + 250, 960, 0.75)
    put(fr, cvdoc(1).resize((int(660 * 0.72), int(900 * 0.72)), Image.LANCZOS), W / 2 - 90, 1020)
    put(fr, ARD.rotate(-90, expand=True), W / 2 + 230, 1300)
    put(fr, check(110, GRN), W / 2 - 330, 720)
    put(fr, pillc('من مهام عادية إلى إنجازات', NAV, 56), W / 2, 1560)
    put(fr, STRIPL, W / 2, 1830); return fr

SC = {'p1': s_p1, 'p2': zoomed(s_p2), 'p3': zoomed(s_p3, 0.02), 'p4': zoomed(s_p4, 0.02), 'p5': zoomed(s_p5), 'p6': zoomed(s_p6), 'p7': s_cta, 'p8': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/cv_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_cv.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D), out=OUT)
