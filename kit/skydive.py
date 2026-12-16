import sys, math
PAL = ((240, 251, 248), (5, 150, 105), (15, 35, 40), (16, 30, 34), (90, 112, 110), (214, 236, 230), (209, 250, 229), (170, 215, 200))
HTAG = 'AI NEWS'; FIRST = 's1'; OUT = 'skscenes'; CTA_T = [1.0, 2.6, 3.9]
exec(open('/home/claude/work/base.py').read())
TAG = 'أخبار الذكاء الاصطناعي'; RED = (220, 38, 38); AMB = (245, 158, 11)
def mouse_icon(size=200):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0.25 * n, 0.05 * n, 0.75 * n, 0.95 * n), 0.25 * n, fill=WHT + (255,), outline=NAV + (255,), width=8 * S)
    d.line((0.5 * n, 0.05 * n, 0.5 * n, 0.38 * n), fill=NAV + (255,), width=6 * S); d.line((0.25 * n, 0.38 * n, 0.75 * n, 0.38 * n), fill=NAV + (255,), width=6 * S)
    return im.resize((size, size), Image.LANCZOS)
def kb_icon(w=420):
    h = int(w * 0.42); im = rrect(w, h, 26, WHT, 255, outline=NAV + (255,), ow=8); d = ImageDraw.Draw(im)
    for r in range(3):
        for c in range(9 - (r == 2) * 4):
            x = 26 + c * (w - 52) / 9 + (r == 2) * (w - 52) / 9 * 2; y = 26 + r * (h - 52) / 3
            d.rounded_rectangle((x + 4, y + 4, x + (w - 52) / 9 * (5 if r == 2 else 1) - 4, y + (h - 52) / 3 - 4), 8, fill=(226, 236, 234, 255))
    return im
def mic(size=240, glow=0):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if glow > 0: d.ellipse((0, 0, n, n), fill=COR + (int(50 * glow),))
    d.ellipse((0.12 * n, 0.12 * n, 0.88 * n, 0.88 * n), fill=COR + (255,))
    d.rounded_rectangle((0.4 * n, 0.24 * n, 0.6 * n, 0.58 * n), 0.1 * n, fill=WHT + (255,))
    d.arc((0.32 * n, 0.36 * n, 0.68 * n, 0.66 * n), 0, 180, fill=WHT + (255,), width=6 * S)
    d.line((0.5 * n, 0.66 * n, 0.5 * n, 0.75 * n), fill=WHT + (255,), width=6 * S); d.line((0.42 * n, 0.75 * n, 0.58 * n, 0.75 * n), fill=WHT + (255,), width=6 * S)
    return im.resize((size, size), Image.LANCZOS)
def xline(fr, cx, cy, s, p):
    if p <= 0: return
    d = ImageDraw.Draw(fr); d.line((cx - s, cy - s, cx - s + 2 * s * p, cy - s + 2 * s * p), fill=RED + (255,), width=14)
def wave(fr, cx, cy, t, a, w=520):
    d = ImageDraw.Draw(fr)
    for k in range(17):
        x = cx - w / 2 + k * w / 16; h = (20 + 60 * abs(math.sin(t * 5 + k * 0.7))) * a
        d.rounded_rectangle((x - 7, cy - h, x + 7, cy + h), 7, fill=COR + (int(255 * a),))
def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نستغني عن', 800, 80, GRY), W / 2, 290, t, 0.3, 0.7)
    appear(fr, text_img('الماوس ولوحة المفاتيح؟', 900, 80, INK), W / 2, 410, t, 0.8, 0.8)
    a = smooth(prog(t, 1.2, 1.8)); xo = smooth(prog(t, 10.0, 10.8))
    put(fr, mouse_icon(220), W / 2 + 280, 760, a * (1 - 0.6 * xo)); put(fr, kb_icon(460), W / 2 - 140, 780, a * (1 - 0.6 * xo))
    xline(fr, W / 2 + 280, 760, 120, smooth(prog(t, 10.0, 10.6))); xline(fr, W / 2 - 140, 780, 160, smooth(prog(t, 10.2, 10.8)))
    m = smooth(prog(t, 10.3, 11.1))
    if m > 0: put(fr, mic(260, 0.5 + 0.5 * math.sin(t * 3)), W / 2, 1130, m, 0.7 + 0.3 * back(prog(t, 10.3, 11.2))); wave(fr, W / 2, 1380, t, m)
    appear(fr, pill('OpenAI • Skydive', NAV), W / 2, 1530, t, 7.9, 0.6)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
def laptop(w=900, h=560):
    im = Image.new('RGBA', (w, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 0, w - 40, h), 28, fill=NAV + (255,)); d.rounded_rectangle((60, 20, w - 60, h - 20), 16, fill=(250, 252, 252, 255))
    d.rounded_rectangle((60, 20, w - 60, 66), 16, fill=(226, 236, 234, 255)); d.rectangle((60, 44, w - 60, 66), fill=(226, 236, 234, 255))
    for k, c in enumerate([(239, 68, 68), (245, 158, 11), (34, 197, 94)]): d.ellipse((84 + k * 30, 34, 102 + k * 30, 52), fill=c + (255,))
    d.polygon([(0, h + 10), (w, h + 10), (w - 40, h), (40, h)], fill=(148, 163, 184, 255)); d.rounded_rectangle((0, h + 6, w, h + 30), 10, fill=(100, 116, 139, 255))
    return im
LAP = laptop()
CMD = 'رتّب ملفات سطح المكتب في مجلدات'
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('كلّم جهازك… وهو ينفّذ', 900, 76, INK), W / 2, 290, t, 0.3, 0.8)
    bx = W / 2; by = 560; a = smooth(prog(t, 5.6, 6.2))
    if a > 0:
        tx = text_img(CMD, 700, 40, WHT); b = rrect(tx.width + 140, 100, 50, COR); b.alpha_composite(tx, (40, (100 - tx.height) // 2)); b.alpha_composite(mic(70), (b.width - 90, 15))
        put(fr, shadowed(b, 22, 6, 26), bx, by, a)
    put(fr, LAP, W / 2, 1030, smooth(prog(t, 1.4, 2.0)))
    ox, oy = W / 2 - 390, 780; d = ImageDraw.Draw(fr)
    q = clamp((t - 6.5) / 4.0)
    files = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)]
    for i, (c, r) in enumerate(files):
        sx, sy = ox + 60 + c * 130, oy + 80 + r * 150; tgt = (ox + 500 + (i % 2) * 150, oy + 140 + (i // 2) * 0)
        f = smooth(clamp(q * 6 - i)); x = sx + (tgt[0] - sx) * f; y = sy + (tgt[1] - sy) * f
        d.rounded_rectangle((x, y, x + 80, y + 100), 10, fill=(203, 213, 225, int(255 * (1 - 0.7 * f))))
    for k in range(2):
        fx = ox + 480 + k * 150; d.rounded_rectangle((fx, oy + 100, fx + 130, oy + 200), 14, fill=(250, 204, 21, int(255 * smooth(prog(t, 6.6, 7.2)))))
    cx = ox + 120 + 400 * (0.5 + 0.5 * math.sin(t * 1.6)); cy = oy + 160 + 80 * math.sin(t * 2.1)
    if t > 6.4: d.polygon([(cx, cy), (cx, cy + 40), (cx + 12, cy + 30), (cx + 28, cy + 34)], fill=NAV + (255,))
    for i, s in enumerate(['يضغط', 'يكتب', 'يتنقّل بين التطبيقات']):
        appear(fr, pill(s, NAV if i < 2 else COR), W / 2 + (1 - i) * 270 - (40 if i == 2 else 0), 1460, t, 8.8 + i * 0.8, 0.5)
    stripl(fr, t); trans(fr, t, D); return fr
def shot(w=150, h=100):
    im = rrect(w, h, 12, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(im)
    for k in range(3): d.rounded_rectangle((14, 16 + k * 26, w - 14 - k * 20, 28 + k * 26), 6, fill=(214, 226, 224, 255))
    return im
SHOT = shot()
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('السر في السرعة', 900, 90, INK), W / 2, 290, t, 0.3, 0.7)
    appear(fr, text_img('قبل: صورة… صورة… صورة', 800, 48, GRY), W / 2, 470, t, 2.4, 0.6)
    for k in range(4):
        a = smooth(prog(t, 2.6 + k * 0.4, 3.0 + k * 0.4)); put(fr, SHOT, W / 2 + 300 - k * 200, 600, a * (1 - 0.5 * smooth(prog(t, 5.2, 6.2))))
    appear(fr, text_img('الآن: بث مباشر للشاشة', 900, 56, COR), W / 2, 790, t, 5.0, 0.6)
    a = smooth(prog(t, 5.2, 5.8))
    if a > 0:
        scr = rrect(700, 300, 24, NAV); put(fr, scr, W / 2, 1000, a)
        on = 0.5 + 0.5 * math.sin(t * 4); d = ImageDraw.Draw(fr); d.ellipse((W / 2 - 310, 875, W / 2 - 280, 905), fill=RED + (int(255 * a * (0.4 + 0.6 * on)),))
        put(fr, text_img('LIVE', 800, 34, WHT, rtl=False), W / 2 - 230, 890, a); wave(fr, W / 2 + 40, 1020, t, a * 0.7, 460)
    n = int(26 * smooth(prog(t, 9.8, 11.0)))
    if t > 9.6: put(fr, text_img(f'×{n}', 900, 150, COR, rtl=False), W / 2, 1310, smooth(prog(t, 9.6, 10.1)))
    appear(fr, text_img('أسرع حتى 26 مرة • حسب OpenAI', 700, 38, GRY), W / 2, 1450, t, 11.0, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr
def ctl_icon(kind, size=140):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=SOFT + (255,))
    if kind == 0:
        d.ellipse((0.18 * n, 0.33 * n, 0.82 * n, 0.67 * n), outline=COR + (255,), width=7 * S); d.ellipse((0.4 * n, 0.4 * n, 0.6 * n, 0.6 * n), fill=COR + (255,))
    elif kind == 1:
        d.polygon([(0.28 * n, 0.72 * n), (0.32 * n, 0.58 * n), (0.62 * n, 0.28 * n), (0.72 * n, 0.38 * n), (0.42 * n, 0.68 * n)], fill=COR + (255,))
    else:
        d.rounded_rectangle((0.32 * n, 0.32 * n, 0.68 * n, 0.68 * n), 0.05 * n, fill=RED + (255,))
    return im.resize((size, size), Image.LANCZOS)
CTL = [('تشوف كل خطوة', 0), ('تعدّل الطلب وهو شغّال', 1), ('توقفه في أي لحظة', 2)]
def ccard(s, k):
    c = rrect(920, 190, 36, WHT, 255, outline=LINE + (255,), ow=3); c.alpha_composite(ctl_icon(k), (920 - 40 - 140, 25))
    tx = text_img(s, 800, 52, INK); c.alpha_composite(tx, (920 - 210 - tx.width, (190 - tx.height) // 2)); return shadowed(c)
CTLC = [ccard(*x) for x in CTL]
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وأنت دايم المتحكّم', 900, 90, INK), W / 2, 300, t, 0.3, 0.7)
    for i, c in enumerate(CTLC):
        t0 = [2.9, 4.3, 6.3][i]; a = smooth(prog(t, t0, t0 + 0.6)); put(fr, c, W / 2 + (1 - a) * 220, 600 + i * 240, a)
    stripl(fr, t); trans(fr, t, D); return fr
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('متاحة حاليًا', 900, 96, INK), W / 2, 560, t, 0.2, 0.7)
    appear(fr, pill('ChatGPT Pro', COR), W / 2 + 190, 760, t, 2.6, 0.5); appear(fr, pill('macOS', NAV), W / 2 - 190, 760, t, 3.4, 0.5)
    appear(fr, text_img('في أغلب الدول', 700, 50, GRY), W / 2, 900, t, 4.2, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr
def bubble_ic(size=260):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0.06 * n, 0.1 * n, 0.94 * n, 0.72 * n), 0.16 * n, fill=COR + (255,)); d.polygon([(0.24 * n, 0.7 * n), (0.2 * n, 0.92 * n), (0.42 * n, 0.7 * n)], fill=COR + (255,))
    for k in range(3): d.ellipse(((0.3 + k * 0.2) * n - 0.05 * n, 0.36 * n, (0.3 + k * 0.2) * n + 0.05 * n, 0.46 * n), fill=WHT + (255,))
    return im.resize((size, size), Image.LANCZOS)
BI = bubble_ic()
def s_6(t, D):
    fr = BGV.copy(); header(fr, t, 'رأيك يهمنا')
    appear(fr, text_img('في رأيك…', 800, 80, GRY), W / 2, 440, t, 0.2, 0.6)
    appear(fr, text_img('بنستغني عن الماوس؟', 900, 96, INK), W / 2, 580, t, 0.6, 0.7)
    put(fr, BI, W / 2, 900 + float_y(t, 0), smooth(prog(t, 2.6, 3.2)), 0.7 + 0.3 * back(prog(t, 2.6, 3.3)))
    appear(fr, pill('اكتب رأيك في التعليقات', COR), W / 2, 1150, t, 2.9, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr
CT1 = text_img('لا تفوّت الجديد!', 900, 110, INK); CT2 = text_img('شارك المقطع الحين', 800, 64, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('نستغني عن', 800, 80, GRY), W / 2, 290); put(fr, text_img('الماوس ولوحة المفاتيح؟', 900, 80, INK), W / 2, 410)
    put(fr, mouse_icon(220), W / 2 + 280, 760, 0.4); put(fr, kb_icon(460), W / 2 - 140, 780, 0.4); xline(fr, W / 2 + 280, 760, 120, 1); xline(fr, W / 2 - 140, 780, 160, 1)
    put(fr, mic(260, 1), W / 2, 1130); put(fr, pill('OpenAI • Skydive', NAV), W / 2, 1450); put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_6, 's7': s_cta, 's8': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/sk_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_skydive.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
