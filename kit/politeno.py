import sys, math
# warm cream + orange + navy
PAL = ((250, 245, 236), (234, 108, 40), (23, 37, 84), (20, 28, 52), (110, 104, 96), (232, 220, 200), (252, 236, 218), (214, 160, 110))
HTAG = 'AI TIP'; FIRST = 'p1'; OUT = 'pscenes'; CTA_T = [0.5, 1.7, 2.9]
exec(open('/home/claude/work/base.py').read())
_ms = open('/home/claude/work/minutes.py').read()
exec(_ms[_ms.index('def zoomed'):_ms.index('# ---------- m1')])
TAG = 'الرفض بلباقة بالذكاء الاصطناعي'; BLU = (37, 99, 235); GRN = (22, 150, 100); VIO = (124, 58, 237); TEAL = (13, 148, 136)

def make_bgp():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    import random; R = random.Random(5)
    for _ in range(16):
        x, y, s = R.randint(-60, W), R.randint(150, H - 200), R.randint(90, 200)
        d.rounded_rectangle((x, y, x + s * 1.5, y + s), s // 3, outline=GRIDC + (20,), width=3)
        d.polygon([(x + s * 0.3, y + s), (x + s * 0.55, y + s), (x + s * 0.25, y + s * 1.3)], outline=GRIDC + (20,))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-350, 1250, 650, 2250), fill=255); gd.ellipse((W - 420, -300, W + 380, 520), fill=220)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12))); b.alpha_composite(bl); return b
BGV = make_bgp()

def speech(txt, col, fg, size=150, tail='left'):
    t = text_img(txt, 900, size, fg); w = t.width + 140; h = t.height + 90
    im = Image.new('RGBA', (w, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), h // 2.4, fill=col + (255,))
    x0 = w * 0.25 if tail == 'left' else w * 0.7
    d.polygon([(x0, h - 5), (x0 + 70, h - 5), (x0 - 10, h + 55)], fill=col + (255,))
    im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2)); return shadowed(im, 40, 8, 30)
def person(col, size=170, kind='p'):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n, n), fill=col + (40,)); d.ellipse((0.34 * n, 0.16 * n, 0.66 * n, 0.48 * n), fill=col + (255,))
    d.pieslice((0.18 * n, 0.52 * n, 0.82 * n, 1.16 * n), 180, 360, fill=col + (255,))
    if kind == 'boss': d.polygon([(0.5 * n, 0.55 * n), (0.45 * n, 0.62 * n), (0.5 * n, 0.82 * n), (0.55 * n, 0.62 * n)], fill=WHT + (255,))
    if kind == 'two':
        d.ellipse((0.62 * n, 0.24 * n, 0.84 * n, 0.46 * n), fill=col + (170,)); d.pieslice((0.55 * n, 0.52 * n, 0.95 * n, 0.95 * n), 180, 360, fill=col + (170,))
    return im.resize((size, size), Image.LANCZOS)

# ---- p1: hook
H1 = text_img('صعب عليك تقول', 900, 110, INK)
B_NO = speech('لا', COR, WHT, 220); B_OK = speech('طيب…', LINE, GRY, 120, 'right')
def s_p1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, H1, W / 2, 330)
    q = smooth(prog(t, 0.45 * D, 0.75 * D))
    put(fr, B_NO, W / 2, 860, 1 - 0.75 * q, 1 - 0.45 * q, -60 * q)
    put(fr, B_OK, W / 2 - 40, 1180, q, 0.85 + 0.15 * q)
    put(fr, text_img('؟', 900, 160, COR), W / 2 + 330, 600 + 6 * math.sin(t * 1.5), 1 - q)
    if q > 0.5: put(fr, text_img('وترجع تقول نعم!', 800, 66, NAV), W / 2, 1480, smooth((q - 0.5) * 2))
    stripl(fr, 5); trans(fr, t, D, tin=False); return fr

# ---- p2: incoming request + pile
def _mb():
    tt = para_img('ممكن تكمّل التقرير عني الليلة؟', 700, 44, INK, 440); c = rrect(tt.width + 60, tt.height + 50, 30, WHT); c.alpha_composite(tt, (30, 25)); return c
def phone_msg(p):
    w, h = 580, 860; ph = rrect(w, h, 70, NAV); scr = rrect(w - 40, h - 40, 54, (246, 243, 238)); ph.alpha_composite(scr, (20, 20))
    d = ImageDraw.Draw(ph); d.rounded_rectangle((w / 2 - 70, 40, w / 2 + 70, 64), 12, fill=NAV + (255,))
    nm = text_img('أبو فيصل', 800, 40, INK); ph.alpha_composite(nm, (w - 70 - nm.width, 110)); ph.alpha_composite(person(BLU, 70, 'boss'), (w - 70 - nm.width - 85, 98))
    if p > 0:
        b = shadowed(_mb(), 30, 5, 20)
        a = b.getchannel('A').point(lambda v: int(v * smooth(p))); b = b.copy(); b.putalpha(a)
        ph.alpha_composite(b, (w - 50 - b.width, int(260 + 40 * (1 - smooth(p)))))
    return shadowed(ph, 70, 10, 35)
def paper(col, w=300, h=90):
    im = rrect(w, h, 16, WHT, 255, outline=col + (255,), ow=4); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 30, 60, 60), 8, fill=col + (255,)); d.rounded_rectangle((80, 38, w - 30, 52), 7, fill=LINE + (255,)); return shadowed(im, 16, 5, 20)
PILE = [paper(c) for c in (COR, BLU, TEAL, VIO, COR, BLU)]
def s_p2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    put(fr, phone_msg(prog(t, 0.5, 1.2)), W / 2 + 190, 900, smooth(prog(t, 0.05, 0.5)))
    for i, pp in enumerate(PILE):
        t0 = 0.25 * D + i * 0.07 * D; a = smooth(prog(t, t0, t0 + 0.4))
        put(fr, pp.rotate((i % 3 - 1) * 4, expand=True, resample=Image.BICUBIC), 230, 1280 - i * 92 - 40 * (1 - a), a)
    appear(fr, text_img('تبي ترفض…', 900, 90, INK), W / 2, 1540, t, 0.6 * D, 0.4)
    appear(fr, text_img('بدون ما تحرج أحد!', 900, 76, COR), W / 2, 1660, t, 0.7 * D, 0.4)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- p3: the command
CMD = 'اكتب لي رد مهذب أرفض فيه هذا الطلب بلطف، واذكر السبب باختصار، واقترح بديل'
CH3 = [('بلطف', COR), ('السبب باختصار', BLU), ('اقترح بديل', GRN)]
def s_p3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('خلّ الذكاء الاصطناعي', 900, 84, INK), W / 2, 310, t, 0.05, 0.4)
    appear(fr, text_img('يكتب الرد عنك', 900, 84, COR), W / 2, 420, t, 0.25, 0.4)
    T0 = 0.28 * D; n = int(clamp((t - T0) / (0.5 * D)) * len(CMD))
    put(fr, chatbox(CMD[:n], caret=n < len(CMD), size=50), W / 2, 780, smooth(prog(t, T0 - 0.3, T0)))
    for i, (lab, col) in enumerate(CH3):
        t0 = T0 + 0.5 * D * (i + 1) / 3.2; a = smooth(prog(t, t0, t0 + 0.35))
        put(fr, pillc(lab, col, 56), W / 2, 1150 + i * 165 + 20 * (1 - a), a)
    side_photo(fr, t, 1560, 0.85 * D, 110)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- p4: paste the message + who is it for
PPL = [('مديرك', BLU, 'boss'), ('زميلك', TEAL, 'two'), ('ولي أمر', VIO, 'p')]
def msgcard():
    c = rrect(760, 150, 30, WHT, 255, outline=LINE + (255,), ow=3); tt = text_img('ممكن تكمّل التقرير عني الليلة؟', 700, 42, INK)
    c.alpha_composite(tt, (760 - 40 - tt.width, (150 - tt.height) // 2)); return shadowed(c, 30, 6, 25)
MC = msgcard()
def s_p4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('الصق الرسالة اللي جاتك', 900, 80, INK), W / 2, 320, t, 0.05, 0.4)
    q = smooth(prog(t, 0.15 * D, 0.4 * D))
    put(fr, chatbox('' if q < 0.98 else '[الرسالة اللي جاتك…]'), W / 2, 760, smooth(prog(t, 0.05, 0.4)))
    put(fr, MC, W / 2, 520 + 230 * q, 1 - 0.9 * q, 1 - 0.4 * q)
    appear(fr, text_img('وحدّد لمين الرد:', 900, 72, NAV), W / 2, 1030, t, 0.42 * D, 0.4)
    for i, (lab, col, k) in enumerate(PPL):
        t0 = 0.5 * D + i * 0.13 * D; a = smooth(prog(t, t0, t0 + 0.4)); x = W / 2 + 320 - i * 320
        if a <= 0: continue
        hl = t0 < t < t0 + 0.13 * D + 0.3 or (i == 2 and t > t0)
        put(fr, person(col, 190 if hl else 170, k), x, 1270 + 20 * (1 - a), a)
        put(fr, text_img(lab, 800, 50, col if hl else INK), x, 1420, a)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- p5: three versions
def vcard(lab, col, nl):
    c = rrect(300, 420, 30, WHT, 255, outline=col + (255,), ow=5); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 300, 100), 30, fill=col + (255,)); d.rectangle((0, 60, 300, 100), fill=col + (255,))
    tt = text_img(lab, 800, 46, WHT); c.alpha_composite(tt, ((300 - tt.width) // 2, (100 - tt.height) // 2))
    for k in range(nl): lw = 220 if k % 3 != 2 else 140; d.rounded_rectangle((280 - 20 - lw + 20, 140 + k * 46, 260, 158 + k * 46), 9, fill=LINE + (255,))
    return shadowed(c, 30, 8, 30)
VC = [vcard('رسمية', NAV, 6), vcard('ودّية', COR, 5), vcard('مختصرة', GRN, 2)]
def s_p5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والأقوى؟', 900, 110, INK), W / 2, 320, t, 0.05, 0.4)
    appear(fr, text_img('أعطني 3 نسخ', 900, 80, COR), W / 2, 460, t, 0.3, 0.4)
    for i, c in enumerate(VC):
        t0 = 0.25 * D + i * 0.12 * D; a = smooth(prog(t, t0, t0 + 0.5)); x = W / 2 + 330 - i * 330
        sel = i == 1 and t > 0.72 * D; s = smooth(prog(t, 0.72 * D, 0.72 * D + 0.4)) if i == 1 else 0
        put(fr, c, x, 930 - 40 * s + 30 * (1 - a), a * (1 - 0.45 * smooth(prog(t, 0.72 * D, 0.72 * D + 0.4)) if i != 1 else a), 1 + 0.08 * s)
        if sel: put(fr, check(80, GRN), x + 120, 720 - 40 * s, s)
    appear(fr, text_img('واختار اللي يناسبك!', 900, 76, NAV), W / 2, 1360, t, 0.74 * D, 0.4)
    side_photo(fr, t, 1560, 0.3 * D, 110)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- p6: tip – edit in your own style
def pen(size=150):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0.78 * n, 0.08 * n), (0.92 * n, 0.22 * n), (0.32 * n, 0.82 * n), (0.18 * n, 0.68 * n)], fill=COR + (255,))
    d.polygon([(0.18 * n, 0.68 * n), (0.32 * n, 0.82 * n), (0.1 * n, 0.9 * n)], fill=NAV + (255,)); return im.resize((size, size), Image.LANCZOS)
PEN = pen()
def reply(p):
    w, h = 860, 560; c = rrect(w, h, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    tt = text_img('الرد', 800, 44, NAV); c.alpha_composite(tt, (w - 40 - tt.width, 30))
    for k in range(5):
        y = 130 + k * 78; lw = 700 if k != 4 else 420
        if k == 2:
            q = clamp(p * 2); d.rounded_rectangle((w - 40 - lw, y, w - 40, y + 22), 11, fill=LINE + (255,))
            if q > 0: d.line((w - 40 - lw * q, y + 11, w - 40, y + 11), fill=GRY + (255,), width=5)
            r = clamp(p * 2 - 1)
            if r > 0: d.rounded_rectangle((w - 40 - 560 * r, y + 34, w - 40, y + 56), 11, fill=COR + (255,))
        else: d.rounded_rectangle((w - 40 - lw, y + (0 if k < 2 else 30), w - 40, y + 22 + (0 if k < 2 else 30)), 11, fill=(NAV if k == 0 else LINE) + (255,))
    return shadowed(c, 34, 8, 30)
def s_p6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحة', 900, 120, INK), W / 2, 330, t, 0.05, 0.4)
    appear(fr, text_img('عدّل الرد بأسلوبك قبل ما ترسله', 800, 62, NAV), W / 2, 470, t, 0.25, 0.4)
    p = clamp((t - 0.2 * D) / (0.5 * D)); put(fr, reply(p), W / 2, 920, smooth(prog(t, 0.1, 0.5)))
    if 0 < p < 1:
        x = W / 2 + 390 - (700 if p < 0.5 else 560) * smooth(p % 0.5 * 2 if p < 0.999 else 1); y = 920 - 280 + 130 + 2 * 78 + (11 if p < 0.5 else 45) - 60
        put(fr, PEN, x, y)
    appear(fr, pillc('عشان يطلع بصوتك أنت', COR, 58), W / 2, 1370, t, 0.75 * D, 0.4)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('معلومة تستاهل تنتشر!', 900, 100, INK); CT2 = text_img('وش أصعب طلب ودّك ترفضه؟ اكتبه لنا', 800, 54, COR)
def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, text_img('قل لا… بلباقة!', 900, 128, INK), W / 2, 370); put(fr, text_img('بأمر واحد للذكاء الاصطناعي', 900, 66, COR), W / 2, 530)
    put(fr, B_NO, W / 2 + 240, 960, 1, 0.8)
    put(fr, VC[1], W / 2 - 230, 1000, 1, 1.0); put(fr, check(90, GRN), W / 2 - 110, 790)
    put(fr, pillc('رسمية • ودّية • مختصرة', NAV, 54), W / 2, 1400)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'p1': s_p1, 'p2': zoomed(s_p2), 'p3': zoomed(s_p3, 0.02), 'p4': zoomed(s_p4, 0.02), 'p5': zoomed(s_p5), 'p6': zoomed(s_p6), 'p7': s_cta, 'p8': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/p_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_politeno.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D), out=OUT)
