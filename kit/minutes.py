import sys, math
# mint + emerald + deep teal
PAL = ((236, 248, 243), (5, 150, 105), (6, 47, 60), (14, 36, 44), (88, 110, 114), (196, 224, 212), (222, 242, 234), (110, 180, 155))
HTAG = 'AI TIP'; FIRST = 'm1'; OUT = 'mscenes'; CTA_T = [0.5, 1.7, 2.9]
exec(open('/home/claude/work/base.py').read())
TAG = 'محضر الاجتماع بالذكاء الاصطناعي'; BLU = (37, 99, 235); RED = (220, 38, 38); AMB = (217, 119, 6); YEL = (254, 240, 138)

def make_bgm():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for k in range(-6, 30):
        y0 = k * 110
        pts = [(x, y0 + 40 * math.sin(x / 260 + k * 0.6) + x * 0.18) for x in range(0, W + 40, 40)]
        d.line(pts, fill=GRIDC + (26,), width=3)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-350, 1150, 650, 2150), fill=255); gd.ellipse((W - 420, -300, W + 380, 520), fill=230)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.13))); b.alpha_composite(bl); return b
BGV = make_bgm()
def zoomed(fn, amt=0.03):
    def g(t, D):
        fr = fn(t, D); z = 1 + amt * smooth(clamp(t / D))
        w, h = int(W * z), int(H * z); big = fr.resize((w, h), Image.BILINEAR); x, y = (w - W) // 2, (h - H) // 2
        return big.crop((x, y, x + W, y + H))
    return g
def pillc(txt, col, size=48, fg=WHT):
    t = text_img(txt, 800, size, fg); w = t.width + 80; h = t.height + 40
    p = rrect(w, h, h // 2, col); p.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2)); return shadowed(p, h // 2, 6, 25)

# ---------- icons
def clock(size, col, frac=1.0, hand=0.0):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n / 2
    d.ellipse((4 * S, 4 * S, n - 4 * S, n - 4 * S), fill=WHT + (255,), outline=col + (255,), width=10 * S)
    if frac > 0: d.pieslice((22 * S, 22 * S, n - 22 * S, n - 22 * S), -90, -90 + 360 * frac, fill=col + (70,))
    a = -math.pi / 2 + hand * 2 * math.pi
    d.line((c, c, c + math.cos(a) * n * 0.32, c + math.sin(a) * n * 0.32), fill=NAV + (255,), width=8 * S)
    d.line((c, c, c, c - n * 0.2), fill=NAV + (255,), width=8 * S); d.ellipse((c - 9 * S, c - 9 * S, c + 9 * S, c + 9 * S), fill=col + (255,))
    return im.resize((size, size), Image.LANCZOS)
def messy_paper(w=430, h=520, rot=-5):
    im = rrect(w, h, 18, (255, 253, 240), 255, outline=(230, 220, 190, 255), ow=3); d = ImageDraw.Draw(im)
    for y in range(70, h - 20, 46): d.line((20, y, w - 20, y), fill=(190, 215, 235, 255), width=2)
    rng = [0.9, 0.6, 0.8, 0.5, 0.95, 0.7, 0.4, 0.85, 0.6]
    for k, f in enumerate(rng):
        y0 = 60 + k * 46; x1 = w - 40; x0 = x1 - (w - 80) * f
        pts = [(x1 - i * 12, y0 + 6 * math.sin(i * 1.3 + k * 2)) for i in range(int((x1 - x0) / 12))]
        if len(pts) > 1: d.line(pts, fill=(60, 70, 90, 230), width=5)
    d.line([(60, 200), (200, 260)], fill=(220, 38, 38, 200), width=5); d.ellipse((240, 330, 360, 400), outline=(220, 38, 38, 200), width=5)
    return shadowed(im, 18, 8, 30).rotate(rot, expand=True, resample=Image.BICUBIC)
def chatbox(txt, w=900, caret=False, hl=0.0, size=46):
    lines = wrap_rtl(txt, 800, size, w - 120) if txt else []
    lh = int(size * 1.6); h = max(200, 70 + lh * max(1, len(lines)))
    c = rrect(w, h, 40, WHT, 255, outline=COR + (255,), ow=6); d = ImageDraw.Draw(c)
    send = rrect(76, 76, 38, COR); dd = ImageDraw.Draw(send); dd.polygon([(24, 22), (58, 38), (24, 54), (30, 38)], fill=WHT + (255,)); c.alpha_composite(send, (24, h - 100))
    y = 35; last = None
    for ln in lines:
        tt = text_img(ln, 800, size, INK); x = w - 50 - tt.width; c.alpha_composite(tt, (x, y)); last = (x, y, tt); y += lh
    if caret and last:
        x, y_, tt = last; d.rectangle((x - 10, y_ + 14, x - 4, y_ + tt.height - 10), fill=COR + (255,))
    elif not txt:
        tt = text_img('اكتب رسالتك…', 600, 42, GRY); c.alpha_composite(tt, (w - 50 - tt.width, (h - tt.height) // 2))
    return shadowed(c, 40, 8, 30)
def ai_av(s=96):
    c = rrect(s, s, s // 2, COR); t = text_img('AI', 900, int(s * 0.42), WHT, rtl=False); c.alpha_composite(t, ((s - t.width) // 2, (s - t.height) // 2 - 3)); return c

# ---------- m1: hook
H1 = text_img('اجتماع ساعة…', 900, 120, INK); H2 = text_img('وساعة ثانية للمحضر؟', 900, 104, COR)
def s_m1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, H1, W / 2, 320); put(fr, H2, W / 2, 470)
    f1 = clamp(t / (0.45 * D)); put(fr, clock(300, COR, f1, f1 * 4), W / 2 + 230, 860)
    put(fr, text_img('الاجتماع', 800, 50, INK), W / 2 + 230, 1060)
    a = smooth(prog(t, 0.45 * D, 0.45 * D + 0.4)); f2 = clamp((t - 0.45 * D) / (0.5 * D))
    if a > 0:
        put(fr, clock(300, RED, f2, f2 * 4), W / 2 - 230, 860, a, 0.8 + 0.2 * a)
        put(fr, text_img('كتابة المحضر', 800, 50, RED), W / 2 - 230, 1060, a)
        put(fr, text_img('+', 900, 120, GRY, rtl=False), W / 2, 860, a)
    put(fr, messy_paper(380, 380, 4), W / 2, 1420 + 6 * math.sin(t * 1.4))
    stripl(fr, 5); trans(fr, t, D, tin=False); return fr

# ---------- m2: paste messy notes
def s_m2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('الصق ملاحظاتك كما هي', 900, 84, INK), W / 2, 320, t, 0.05, 0.4)
    appear(fr, text_img('حتى لو ملخبطة!', 800, 70, COR), W / 2, 450, t, 0.4, 0.4)
    q = smooth(prog(t, 0.35 * D, 0.75 * D))
    sc = 1 - 0.55 * q; y = 860 + 520 * q
    put(fr, messy_paper(), W / 2 + 40 * (1 - q), y, 1 - 0.6 * q, sc)
    put(fr, chatbox('' if q < 0.98 else '[ملاحظات الاجتماع…]'), W / 2, 1430, smooth(prog(t, 0.2, 0.6)))
    side_photo(fr, t, 700, 0.8, 105)
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- m3: the command
CMD = 'رتّبها في محضر: القرارات، والمهام، ومسؤول كل مهمة، والموعد'
CHIPS = [('القرارات', BLU), ('المهام', COR), ('المسؤول', AMB), ('الموعد', (124, 58, 237))]
def s_m3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('واكتب له:', 900, 100, INK), W / 2, 330, t, 0.05, 0.4)
    n = int(clamp((t - 0.3) / (0.42 * D)) * len(CMD))
    put(fr, chatbox(CMD[:n], caret=n < len(CMD), size=50), W / 2, 700, smooth(prog(t, 0.1, 0.4)))
    for i, (lab, col) in enumerate(CHIPS):
        t0 = 0.3 + (0.42 * D) * (0.2 + 0.8 * (i + 1) / 4) - 0.1
        a = smooth(prog(t, t0, t0 + 0.35))
        if a > 0:
            x = W / 2 + 300 - (i % 2) * 600; y = 1080 + (i // 2) * 190
            put(fr, pillc(lab, col, 56), x, y + 20 * (1 - a), a)
    appear(fr, text_img('أمر واحد… محضر كامل', 900, 70, NAV), W / 2, 1520, t, 0.78 * D, 0.4)
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- m4: result table
ROWS = [('تجهيز التقرير', 'أحمد', 'الأحد'), ('حجز القاعة', 'خالد', 'الاثنين'), ('إرسال الدعوات', 'سعد', 'الثلاثاء')]
def table(nrows, colw=(400, 220, 220)):
    Wt = sum(colw) + 40; rh = 110; h = 40 + rh * (1 + len(ROWS)) + 20
    im = rrect(Wt, h, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, Wt - 20, 20 + rh), 22, fill=NAV + (255,))
    heads = ('المهمة', 'المسؤول', 'الموعد'); x = Wt - 20
    for k, hd in enumerate(heads):
        tt = text_img(hd, 800, 44, WHT); im.alpha_composite(tt, (int(x - colw[k] / 2 - tt.width / 2), 20 + (rh - tt.height) // 2)); x -= colw[k]
    for r in range(nrows):
        y = 20 + rh * (r + 1); x = Wt - 20
        if r % 2 == 0: d.rectangle((20, y, Wt - 20, y + rh), fill=SOFT + (255,))
        for k, v in enumerate(ROWS[r]):
            tt = text_img(v, 700, 42, INK if k == 0 else (COR if k == 1 else AMB)); im.alpha_composite(tt, (int(x - colw[k] / 2 - tt.width / 2), y + (rh - tt.height) // 2)); x -= colw[k]
    return shadowed(im, 34, 8, 30)
TABS = [table(k) for k in range(4)]
def s_m4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وفي ثواني…', 900, 100, INK), W / 2, 320, t, 0.05, 0.4)
    put(fr, ai_av(110), W / 2 + 400, 520, smooth(prog(t, 0.1, 0.4)))
    dec = rrect(760, 120, 30, (219, 234, 254), 255); tt = text_img('قرار: الحفل يوم الخميس', 800, 46, NAV); dec.alpha_composite(tt, (760 - 40 - tt.width, (120 - tt.height) // 2))
    put(fr, shadowed(dec, 30, 6, 25), W / 2 - 60, 520, smooth(prog(t, 0.3, 0.7)))
    k = 0
    for i in range(3):
        if t > 0.2 * D + i * 0.18 * D: k = i + 1
    put(fr, TABS[k], W / 2, 980, smooth(prog(t, 0.15 * D, 0.15 * D + 0.4)))
    appear(fr, text_img('كل واحد يعرف وش عليه… ومتى!', 900, 64, COR), W / 2, 1420, t, 0.78 * D, 0.4)
    side_photo(fr, t, 1600, 0.9 * D if D < 4 else 2.5, 120)
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- m5: email bonus
def envelope(p):
    w, h = 820, 620; im = rrect(w, h, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, 100), 34, fill=SOFT + (255,)); d.rectangle((0, 60, w, 100), fill=SOFT + (255,))
    t1 = text_img('إلى: فريق العمل', 700, 38, GRY); im.alpha_composite(t1, (w - 40 - t1.width, 28))
    t2 = text_img('الموضوع: مهام اجتماع اليوم', 800, 42, INK); im.alpha_composite(t2, (w - 40 - t2.width, 130))
    for k in range(6):
        q = clamp(p * 7 - k)
        if q > 0:
            lw = (680 if k % 3 != 2 else 440) * q; d.rounded_rectangle((w - 50 - lw, 230 + k * 58, w - 50, 252 + k * 58), 10, fill=(NAV if k else COR) + (190,))
    return shadowed(im, 34, 8, 30)
def plane(size=130):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0.05 * n, 0.45 * n), (0.95 * n, 0.1 * n), (0.6 * n, 0.9 * n), (0.45 * n, 0.58 * n)], fill=COR + (255,))
    d.polygon([(0.45 * n, 0.58 * n), (0.95 * n, 0.1 * n), (0.5 * n, 0.75 * n)], fill=NAV + (255,)); return im.resize((size, size), Image.LANCZOS)
PLANE = plane()
def s_m5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والأقوى؟', 900, 110, INK), W / 2, 320, t, 0.05, 0.4)
    appear(fr, text_img('إيميل للفريق بالمهام', 800, 70, COR), W / 2, 460, t, 0.3, 0.4)
    p = clamp((t - 0.25 * D) / (0.45 * D)); put(fr, envelope(p), W / 2, 930, smooth(prog(t, 0.2 * D, 0.2 * D + 0.4)))
    b = smooth(prog(t, 0.72 * D, 0.92 * D))
    if b > 0:
        put(fr, pillc('جاهز للإرسال', COR, 54), W / 2, 1360, min(1, b * 2))
        put(fr, PLANE, W / 2 - 300 + 520 * b, 1360 - 260 * b, 1 - max(0, b - 0.8) * 5)
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- m6: tip
def lock(size=120, col=RED):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc((0.25 * n, 0.08 * n, 0.75 * n, 0.6 * n), 180, 360, fill=col + (255,), width=int(0.1 * n)); d.rectangle((0.25 * n, 0.32 * n, 0.33 * n, 0.45 * n), fill=col + (255,)); d.rectangle((0.67 * n, 0.32 * n, 0.75 * n, 0.45 * n), fill=col + (255,))
    d.rounded_rectangle((0.15 * n, 0.42 * n, 0.85 * n, 0.95 * n), int(0.08 * n), fill=col + (255,)); d.ellipse((0.44 * n, 0.58 * n, 0.56 * n, 0.7 * n), fill=WHT + (255,)); d.rectangle((0.48 * n, 0.66 * n, 0.52 * n, 0.8 * n), fill=WHT + (255,))
    return im.resize((size, size), Image.LANCZOS)
def tipcard(icon, txt, col):
    c = rrect(900, 230, 40, WHT, 255, outline=col + (255,), ow=5); cir = rrect(150, 150, 75, col, 40); cir.alpha_composite(icon, ((150 - icon.width) // 2, (150 - icon.height) // 2)); c.alpha_composite(cir, (900 - 40 - 150, 40))
    tt = para_img(txt, 800, 46, INK, 640); c.alpha_composite(tt, (900 - 220 - tt.width, (230 - tt.height) // 2)); return shadowed(c, 40, 8, 30)
TC = [tipcard(check(110, COR), 'راجع الأسماء والتواريخ قبل ما ترسل', COR), tipcard(lock(110), 'لا تلصق أي بيانات سرّية', RED)]
def s_m6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحة', 900, 120, INK), W / 2, 340, t, 0.05, 0.4)
    for i, c in enumerate(TC):
        t0 = 0.12 * D + i * 0.42 * D; a = smooth(prog(t, t0, t0 + 0.45)); put(fr, c, W / 2 + (1 - a) * 200, 820 + i * 360, a, 1.12)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('لا توقف هنا!', 900, 110, INK); CT2 = text_img('جرّبها في اجتماعك الجاي', 800, 62, COR)
def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, text_img('محضر الاجتماع', 900, 140, INK), W / 2, 360); put(fr, text_img('في ثواني!', 900, 150, COR), W / 2, 540)
    put(fr, messy_paper(330, 400, -6), W / 2 + 300, 1000)
    ar = Image.new('RGBA', (150, 90), (0, 0, 0, 0)); ImageDraw.Draw(ar).polygon([(150, 30), (55, 30), (55, 0), (0, 45), (55, 90), (55, 60), (150, 60)], fill=COR + (255,))
    put(fr, ar, W / 2 + 70, 1000)
    tb = TABS[3]; tb = tb.resize((int(tb.width * 0.55), int(tb.height * 0.55)), Image.LANCZOS); put(fr, tb, W / 2 - 230, 1000)
    put(fr, pillc('بأمر واحد للذكاء الاصطناعي', NAV, 54), W / 2, 1400)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'m1': s_m1, 'm2': zoomed(s_m2), 'm3': zoomed(s_m3, 0.02), 'm4': zoomed(s_m4, 0.02), 'm5': zoomed(s_m5), 'm6': zoomed(s_m6), 'm7': s_cta, 'm8': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/m_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_minutes.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D), out=OUT)
