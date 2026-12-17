import sys, math, json
# lemon cream + navy + orange
PAL = ((253, 250, 236), (234, 88, 12), (30, 41, 82), (22, 28, 52), (98, 104, 128), (230, 224, 200), (255, 237, 213), (210, 190, 120))
HTAG = 'AI PROMPT'; FIRST = 's1'; OUT = 'opscenes'; CTA_T = [1.0, 3.6, 5.0]
exec(open('/home/claude/work/base.py').read())
TAG = 'جملة تختصر عليك'
# new background: soft diagonal ribbons + rings (no grid)
def make_bg2():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for k in range(-6, 14):
        x = k * 170
        d.polygon([(x, 0), (x + 60, 0), (x + 60 - 700, H), (x - 700, H)], fill=(249, 244, 222, 255))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g)
    gd.ellipse((W - 520, -260, W + 320, 560), fill=255); gd.ellipse((-380, 1380, 520, 2260), fill=220)
    blob = Image.new('RGBA', (W, H), COR + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.13)))
    b.alpha_composite(blob)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for r in (240, 300, 360): d.ellipse((W - 120 - r, 1540 - r, W - 120 + r, 1540 + r), outline=NAV + (22,), width=3)
    b.alpha_composite(ov); return b
BGV = make_bg2()
BLUE = (37, 99, 235); GRN = (22, 163, 74); PURP = (124, 58, 237)

def chat_box(txt, n_chars, w=900, caret=True, t=0):
    b = rrect(w, 150, 75, WHT, 255, outline=NAV + (255,), ow=4)
    s = txt[:n_chars]
    if s:
        tx = text_img(s, 700, 44, INK); b.alpha_composite(tx, (w - 60 - tx.width, (150 - tx.height) // 2))
        cx = w - 60 - tx.width - 10
    else: cx = w - 60
    if caret and int(t * 2) % 2 == 0: ImageDraw.Draw(b).rounded_rectangle((cx - 6, 45, cx, 105), 3, fill=COR + (255,))
    # send button (left)
    sb = rrect(100, 100, 50, COR); d = ImageDraw.Draw(sb); d.polygon([(30, 50), (72, 28), (72, 72)], fill=WHT + (255,)); b.alpha_composite(sb, (25, 25))
    return shadowed(b, 75, 8, 30)

def reply_card(w, h, lines, col, label=None, accent=None):
    c = rrect(w, h, 32, WHT, 255, outline=(accent or LINE) + (255,), ow=4); d = ImageDraw.Draw(c)
    y = 40 if not label else 110
    if label:
        lb = text_img(label, 800, 44, WHT); p = rrect(lb.width + 50, 70, 35, col); p.alpha_composite(lb, (25, (70 - lb.height) // 2)); c.alpha_composite(p, (w - 30 - p.width, 25))
    for k, L in enumerate(lines):
        d.rounded_rectangle((w - 40 - L, y + k * 46, w - 40, y + k * 46 + 22), 11, fill=(232, 228, 214, 255))
    return shadowed(c, 32, 8, 30)

def meh_face(size=200):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=(250, 204, 21, 255))
    d.ellipse((0.3 * n, 0.35 * n, 0.4 * n, 0.45 * n), fill=INK + (255,)); d.ellipse((0.6 * n, 0.35 * n, 0.7 * n, 0.45 * n), fill=INK + (255,))
    d.line((0.32 * n, 0.68 * n, 0.68 * n, 0.68 * n), fill=INK + (255,), width=7 * S)
    return im.resize((size, size), Image.LANCZOS)
def refresh_icon(size=150, col=NAV):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc((0.15 * n, 0.15 * n, 0.85 * n, 0.85 * n), 40, 330, fill=col + (255,), width=12 * S)
    d.polygon([(0.78 * n, 0.12 * n), (0.86 * n, 0.42 * n), (0.58 * n, 0.32 * n)], fill=col + (255,))
    return im.resize((size, size), Image.LANCZOS)
FACE = meh_face(); REF = refresh_icon()
ONE = reply_card(620, 300, [480, 520, 400, 300], NAV)

def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('أول رد…', 900, 96, INK), W / 2, 300, t, 0.2, 0.7)
    appear(fr, text_img('ما عجبك؟', 900, 110, COR), W / 2, 440, t, 2.5, 0.6)
    a = smooth(prog(t, 0.8, 1.5)); put(fr, ONE, W / 2 + 60, 830 + float_y(t, 0), a)
    put(fr, FACE, W / 2 - 280, 700, smooth(prog(t, 2.7, 3.2)), 0.6 + 0.4 * back(prog(t, 2.7, 3.3)))
    b = smooth(prog(t, 3.5, 4.0))
    if b > 0:
        put(fr, REF, W / 2, 1240, b); xline(fr, W / 2, 1240, 90, smooth(prog(t, 3.9, 4.4)))
        appear(fr, text_img('لا تعيد السؤال من جديد', 800, 58, INK), W / 2, 1420, t, 3.6, 0.6)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
def xline(fr, cx, cy, s, p):
    if p <= 0: return
    d = ImageDraw.Draw(fr); d.line((cx - s, cy - s, cx - s + 2 * s * p, cy - s + 2 * s * p), fill=(220, 38, 38, 255), width=16)

CMD = 'أعطني 3 صيغ مختلفة'
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('أضف لطلبك', 800, 76, GRY), W / 2, 300, t, 0.2, 0.6)
    appear(fr, text_img('جملة وحدة', 900, 110, INK), W / 2, 430, t, 1.0, 0.6)
    a = smooth(prog(t, 1.4, 1.9)); n = int(len(CMD) * clamp((t - 2.1) / 1.4))
    put(fr, chat_box(CMD, n, t=t), W / 2, 820, a, 1, 30 * (1 - a))
    sent = t > 3.5
    if sent:
        q = smooth(prog(t, 3.5, 4.0)); bb = bubble(CMD, COR, WHT); put(fr, bb, W / 2 + 120, 1080 - 60 * q, q)
        for k in range(3):
            c = smooth(prog(t, 3.7 + k * 0.15, 4.1 + k * 0.15))
            put(fr, rrect(220, 150, 26, [BLUE, GRN, PURP][k]), W / 2 + (k - 1) * 260, 1330, c, 0.7 + 0.3 * c)
            put(fr, text_img(str(k + 1), 900, 80, WHT, rtl=False), W / 2 + (k - 1) * 260, 1325, c)
    stripl(fr, t); trans(fr, t, D); return fr

OPT = [('رسمية', BLUE, [560, 600, 520, 480]), ('ودية', GRN, [520, 580, 440]), ('مختصرة', PURP, [420, 300])]
OPTC = [reply_card(780, 320, L, c, lb, c) for lb, c, L in OPT]
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('مثال', 800, 60, GRY), W / 2, 270, t, 0.2, 0.6)
    appear(fr, text_img('رسالة لأولياء الأمور', 900, 84, INK), W / 2, 380, t, 1.0, 0.6)
    T0 = [2.8, 3.9, 5.0]
    for i, c in enumerate(OPTC):
        a = smooth(prog(t, T0[i], T0[i] + 0.7)); y = 690 + i * 370
        put(fr, c, W / 2 + (1 - a) * 260 * (1 if i % 2 == 0 else -1), y, a)
    stripl(fr, t); trans(fr, t, D); return fr

MERGED = reply_card(820, 360, [600, 640, 560, 420], NAV, 'الأفضل', GRN)
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('اختر الأحسن', 900, 96, INK), W / 2, 300, t, 0.2, 0.7)
    appear(fr, text_img('أو قل له ادمج الأولى مع الثالثة', 800, 50, COR), W / 2, 430, t, 1.5, 0.6)
    m = smooth(prog(t, 1.9, 2.9))
    small = [c.resize((int(c.width * 0.62), int(c.height * 0.62)), Image.LANCZOS) for c in OPTC]
    xs = [W / 2 + 280, W / 2, W / 2 - 280]
    for i, s in enumerate(small):
        a = smooth(prog(t, 0.4, 1.0))
        if i == 1: put(fr, s, xs[i], 760, a * (1 - 0.75 * m))
        else:
            x = xs[i] + (W / 2 - xs[i]) * m; y = 760 + 330 * m
            put(fr, s, x, y, a * (1 - smooth(prog(t, 2.6, 3.1))))
    g = smooth(prog(t, 2.8, 3.4))
    if g > 0:
        put(fr, MERGED, W / 2, 1150, g, 0.85 + 0.15 * g)
        put(fr, check(96), W / 2 + 390, 990, smooth(prog(t, 3.3, 3.7)))
    appear(fr, pill('وخلاص!', NAV), W / 2, 1480, t, 3.7, 0.4)
    stripl(fr, t); trans(fr, t, D); return fr

def use_icon(kind, size=150):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=SOFT + (255,))
    if kind == 0:  # heading
        d.rounded_rectangle((0.25 * n, 0.3 * n, 0.75 * n, 0.42 * n), 0.05 * n, fill=COR + (255,))
        for k in range(2): d.rounded_rectangle((0.3 * n, (0.52 + k * 0.12) * n, 0.75 * n, (0.58 + k * 0.12) * n), 0.03 * n, fill=NAV + (200,))
    elif kind == 1:  # bulb
        d.ellipse((0.3 * n, 0.2 * n, 0.7 * n, 0.6 * n), fill=(250, 204, 21, 255)); d.rounded_rectangle((0.42 * n, 0.58 * n, 0.58 * n, 0.76 * n), 0.03 * n, fill=NAV + (255,))
    else:  # chat
        d.rounded_rectangle((0.2 * n, 0.25 * n, 0.8 * n, 0.62 * n), 0.1 * n, fill=COR + (255,)); d.polygon([(0.32 * n, 0.6 * n), (0.3 * n, 0.78 * n), (0.46 * n, 0.6 * n)], fill=COR + (255,))
    return im.resize((size, size), Image.LANCZOS)
USES = [('العناوين', 0), ('أفكار الأنشطة', 1), ('ردود العملاء', 2)]
def ucard(s, k):
    c = rrect(880, 180, 36, WHT, 255, outline=LINE + (255,), ow=3); c.alpha_composite(use_icon(k), (880 - 30 - 150, 15))
    tx = text_img(s, 800, 56, INK); c.alpha_composite(tx, (880 - 210 - tx.width, (180 - tx.height) // 2)); c.alpha_composite(check(60), (50, 60)); return shadowed(c)
UC = [ucard(*x) for x in USES]
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('تنفع مع', 900, 90, INK), W / 2, 290, t, 0.2, 0.6)
    T0 = [0.4, 1.3, 2.4]
    for i, c in enumerate(UC):
        a = smooth(prog(t, T0[i], T0[i] + 0.6)); put(fr, c, W / 2 + (1 - a) * 220, 540 + i * 225, a)
    b = smooth(prog(t, 3.0, 3.5))
    if b > 0:
        one = text_img('1', 900, 170, GRY, rtl=False); three = text_img('3', 900, 210, COR, rtl=False)
        put(fr, one, W / 2 + 230, 1360, b * (1 - 0.4 * smooth(prog(t, 3.9, 4.4))))
        d = ImageDraw.Draw(fr); p = smooth(prog(t, 3.3, 3.9)); x0 = W / 2 + 130; x1 = x0 - 260 * p
        if p > 0:
            d.line((x0, 1360, x1, 1360), fill=NAV + (255,), width=14)
            if p > 0.9: d.polygon([(x1 - 30, 1360), (x1 + 6, 1335), (x1 + 6, 1385)], fill=NAV + (255,))
        put(fr, three, W / 2 - 240, 1350, smooth(prog(t, 4.0, 4.5)), 0.7 + 0.3 * back(prog(t, 4.0, 4.6)))
        appear(fr, text_img('بدل خيار واحد', 700, 44, GRY), W / 2, 1560, t, 3.1, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr
CT1 = text_img('لا توقف هنا!', 900, 110, INK); CT2 = text_img('معلومة تستاهل تنتشر', 800, 64, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('لا تقبل أول رد!', 900, 100, INK), W / 2, 300); put(fr, text_img('اطلب 3 صيغ', 900, 120, COR), W / 2, 450)
    small = [c.resize((int(c.width * 0.9), int(c.height * 0.9)), Image.LANCZOS) for c in OPTC]
    for i, s in enumerate(small): put(fr, s, W / 2 + (1 - i) * 50, 790 + i * 290)
    put(fr, pill('جملة وحدة تغيّر النتيجة', NAV), W / 2, 1640); put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_cta, 's7': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/op_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_opts.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
