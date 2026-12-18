import sys, math, json
# lavender + violet + navy (new palette)
PAL = ((244, 241, 252), (124, 58, 237), (30, 27, 75), (24, 22, 52), (100, 96, 130), (222, 214, 244), (237, 228, 255), (170, 150, 220))
HTAG = 'AI TOOLS'; FIRST = 's1'; OUT = 'ytscenes'; CTA_T = [1.4, 3.4, 4.6]
exec(open('/home/claude/work/base.py').read())
TAG = 'أدوات الذكاء الاصطناعي'
AMB = (245, 158, 11); GRN = (22, 163, 74)
# new background: soft vertical light beams + diagonal confetti dashes
def make_bg4():
    b = Image.new('RGBA', (W, H), CRM + (255,)); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    import random; r = random.Random(4)
    for k in range(70):
        x = r.randint(0, W); y = r.randint(0, H); L = r.randint(14, 30)
        d.line((x, y, x + L, y - L), fill=(COR if k % 3 else AMB) + (34,), width=6)
    b.alpha_composite(ov)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g)
    gd.ellipse((W - 600, -200, W + 200, 700), fill=255); gd.ellipse((-300, 1200, 600, 2100), fill=220)
    blob = Image.new('RGBA', (W, H), COR + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(180)).point(lambda v: int(v * 0.12)))
    b.alpha_composite(blob); return b
BGV = make_bg4()

def player(w=860, h=500, prog_frac=0.0, dur='60:00'):
    c = rrect(w, h, 34, NAV); d = ImageDraw.Draw(c)
    cx, cy = w // 2, h // 2 - 20
    d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=WHT + (235,)); d.polygon([(cx - 22, cy - 36), (cx - 22, cy + 36), (cx + 38, cy)], fill=COR + (255,))
    d.rounded_rectangle((40, h - 70, w - 40, h - 58), 6, fill=(90, 86, 140, 255))
    if prog_frac > 0: d.rounded_rectangle((40, h - 70, 40 + (w - 80) * prog_frac, h - 58), 6, fill=COR + (255,))
    tx = text_img(dur, 700, 34, WHT, rtl=False); c.alpha_composite(tx, (w - 40 - tx.width, h - 50))
    return shadowed(c, 34, 10, 40)
def note_card(w=560, h=420):
    c = rrect(w, h, 30, WHT, 255, outline=COR + (255,), ow=5); d = ImageDraw.Draw(c)
    lb = text_img('الزبدة', 800, 44, WHT); p = rrect(lb.width + 50, 70, 35, COR); p.alpha_composite(lb, (25, (70 - lb.height) // 2)); c.alpha_composite(p, (w - 30 - p.width, 24))
    for k, L in enumerate([380, 330, 400, 280, 350]):
        y = 130 + k * 56; d.ellipse((w - 54, y, w - 30, y + 24), fill=COR + (255,)); d.rounded_rectangle((w - 74 - L, y + 2, w - 74, y + 22), 10, fill=PAL[5] + (255,))
    return shadowed(c, 30, 8, 30)
NOTE = note_card()
def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('مقطع طوله ساعة…', 900, 92, INK), W / 2, 300, t, 0.2, 0.6)
    appear(fr, text_img('وأنت تبي الزبدة بس؟', 800, 66, GRY), W / 2, 430, t, 1.2, 0.6)
    m = smooth(prog(t, 3.0, 4.0))
    a = smooth(prog(t, 0.5, 1.1))
    pl = player(prog_frac=clamp((t - 0.8) / 6) * 0.15)
    if m < 1: put(fr, pl, W / 2, 820, a * (1 - m), 1 - 0.5 * m)
    if m > 0: put(fr, NOTE, W / 2, 860, m, 0.6 + 0.4 * back(m))
    appear(fr, pill('لخّصه في ثواني!', NAV), W / 2, 1260, t, 3.6, 0.5)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

def chat_box(txt, n_chars, w=920, t=0):
    b = rrect(w, 150, 75, WHT, 255, outline=NAV + (255,), ow=4); s = txt[:n_chars]
    cx = w - 60
    if s: tx = text_img(s, 700, 40, INK); b.alpha_composite(tx, (w - 50 - tx.width, (150 - tx.height) // 2)); cx = w - 60 - tx.width
    if int(t * 2) % 2 == 0: ImageDraw.Draw(b).rounded_rectangle((cx - 6, 45, cx, 105), 3, fill=COR + (255,))
    sb = rrect(100, 100, 50, COR); d = ImageDraw.Draw(sb); d.polygon([(30, 50), (72, 28), (72, 72)], fill=WHT + (255,)); b.alpha_composite(sb, (25, 25))
    return shadowed(b, 75, 8, 30)
def link_chip():
    tx = text_img('youtube.com/watch?v=…', 700, 36, NAV, rtl=False); c = rrect(tx.width + 110, 84, 42, WHT, 255, outline=COR + (255,), ow=3)
    d = ImageDraw.Draw(c); d.ellipse((22, 22, 62, 62), outline=COR + (255,), width=6); c.alpha_composite(tx, (80, (84 - tx.height) // 2)); return shadowed(c, 42, 6, 25)
LINK = link_chip()
STEPS = ['انسخ الرابط', 'الصقه في Gemini', 'اكتب طلبك']
def step_chip(i, s, on):
    n = rrect(64, 64, 32, COR if on else PAL[5]); tn = text_img(str(i + 1), 800, 36, WHT if on else GRY, rtl=False); n.alpha_composite(tn, ((64 - tn.width) // 2, (64 - tn.height) // 2 - 2))
    tx = text_img(s, 800, 50, INK if on else GRY); c = Image.new('RGBA', (tx.width + 80, 76), (0, 0, 0, 0)); c.alpha_composite(n, (tx.width + 16, 3)); c.alpha_composite(tx, (0, (70 - tx.height) // 2)); return c
CMD = 'لخص هذا المقطع في 5 نقاط'
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('3 خطوات بس', 900, 96, INK), W / 2, 290, t, 0.2, 0.6)
    T = [0.4, 1.6, 2.8]
    for i, s in enumerate(STEPS):
        on = t > T[i]; a = smooth(prog(t, 0.3 + i * 0.15, 0.8 + i * 0.15)); im = step_chip(i, s, on)
        put(fr, im, W - 110 - im.width / 2, 450 + i * 100, a)
    # link chip flies into chat box
    q = smooth(prog(t, 0.6, 1.0)); f = smooth(prog(t, 1.6, 2.4))
    if q > 0 and f < 1: put(fr, LINK, W / 2, 800 + 200 * f, q * (1 - f), 1 - 0.3 * f)
    n = int(len(CMD) * clamp((t - 2.9) / 1.8))
    put(fr, chat_box(CMD, n, t=t), W / 2, 1050, smooth(prog(t, 1.2, 1.7)))
    if t > 2.4 and t < 3.4: put(fr, pill('تم لصق الرابط', GRN), W / 2, 1200, smooth(prog(t, 2.4, 2.7)) * (1 - smooth(prog(t, 3.1, 3.4))))
    for k in range(5):
        t0 = D - 2.0 + k * 0.22; p = smooth(prog(t, t0, t0 + 0.35))
        if p <= 0: continue
        y = 1250 + k * 75; d = ImageDraw.Draw(fr)
        L = [560, 480, 620, 420, 520][k]; x1 = W / 2 + 360; d.ellipse((x1 - 14, y - 14, x1 + 14, y + 14), fill=COR + (int(255 * p),))
        d.rounded_rectangle((x1 - 40 - L * p, y - 12, x1 - 40, y + 12), 12, fill=PAL[7] + (int(200 * p),))
    stripl(fr, t); trans(fr, t, D); return fr

def qcard(title, kind, w=900, h=420):
    c = rrect(w, h, 34, WHT, 255, outline=LINE + (255,), ow=4); d = ImageDraw.Draw(c)
    tx = text_img(title, 800, 46, INK); c.alpha_composite(tx, (w - 40 - tx.width, 30))
    if kind == 0:
        for k, (ts, L) in enumerate([('02:15', 420), ('18:40', 360), ('41:05', 460)]):
            y = 130 + k * 92; tc = text_img(ts, 700, 32, WHT, rtl=False); p = rrect(tc.width + 36, 56, 28, COR); p.alpha_composite(tc, (18, (56 - tc.height) // 2))
            c.alpha_composite(p, (40, y)); d.rounded_rectangle((w - 40 - L, y + 16, w - 40, y + 40), 12, fill=PAL[5] + (255,))
    else:
        for k in range(3):
            y = 130 + k * 92; d.rounded_rectangle((w - 80, y + 6, w - 40, y + 46), 8, outline=NAV + (255,), width=4)
            d.rounded_rectangle((w - 120 - [500, 420, 540][k], y + 16, w - 120, y + 38), 11, fill=PAL[5] + (255,))
            for j in range(3): d.ellipse((60 + j * 70, y + 10, 92 + j * 70, y + 42), outline=GRY + (255,), width=3)
    return shadowed(c, 34, 8, 30)
Q1 = qcard('أهم 3 أفكار… وفي أي دقيقة؟', 0); Q2 = qcard('للمعلم: 5 أسئلة اختبار', 1)
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('واسأله أكثر', 900, 96, INK), W / 2, 290, t, 0.2, 0.6)
    a = smooth(prog(t, 0.5, 1.1)); put(fr, Q1, W / 2 + (1 - a) * 240, 650, a)
    b = smooth(prog(t, D - 3.2, D - 2.6)); put(fr, Q2, W / 2 - (1 - b) * 240, 1140, b)
    stripl(fr, t); trans(fr, t, D); return fr

def desc_panel(pressed):
    c = rrect(900, 520, 34, WHT, 255, outline=LINE + (255,), ow=4); d = ImageDraw.Draw(c)
    tx = text_img('وصف المقطع', 800, 44, INK); c.alpha_composite(tx, (900 - 40 - tx.width, 30))
    for k, L in enumerate([700, 640, 560]): d.rounded_rectangle((900 - 40 - L, 120 + k * 46, 860, 142 + k * 46), 11, fill=(232, 230, 240, 255))
    bt = text_img('عرض النص', 800, 44, WHT if pressed else NAV); b = rrect(bt.width + 80, 96, 48, COR if pressed else PAL[6], 255, outline=COR + (255,), ow=3)
    b.alpha_composite(bt, (40, (96 - bt.height) // 2)); c.alpha_composite(b, ((900 - b.width) // 2, 330))
    return shadowed(c, 34, 8, 30)
DP0 = desc_panel(False); DP1 = desc_panel(True)
def transcript():
    c = rrect(900, 360, 30, NAV); d = ImageDraw.Draw(c)
    for k, L in enumerate([560, 600, 480, 620]):
        y = 40 + k * 76; tc = text_img(f'0{k}:{k * 17 % 60:02d}', 700, 30, AMB, rtl=False); c.alpha_composite(tc, (40, y))
        d.rounded_rectangle((860 - L, y + 10, 860, y + 32), 11, fill=(120, 110, 190, 255))
    return shadowed(c, 30, 8, 35)
TR = transcript()
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('الرابط ما اشتغل؟', 900, 92, INK), W / 2, 290, t, 0.2, 0.6)
    tap = 3.6; a = smooth(prog(t, 0.8, 1.4))
    put(fr, DP1 if t > tap else DP0, W / 2, 700, a)
    if 2.8 < t < tap + 0.6:
        q = smooth(prog(t, 2.8, tap)); hx = W / 2 + 160 * (1 - q); hy = 790 + 120 * (1 - q)
        r = 26 + (10 * math.sin(math.pi * clamp((t - tap) / 0.4)) if t > tap else 0)
        ImageDraw.Draw(fr).ellipse((hx - r, hy - r, hx + r, hy + r), fill=NAV + (150,), outline=WHT + (255,), width=4)
    b = smooth(prog(t, tap + 0.3, tap + 0.9)); put(fr, TR, W / 2, 1180, b, 1, 30 * (1 - b))
    appear(fr, pill('انسخه والصقه في أي أداة ذكاء اصطناعي', NAV), W / 2, 1450, t, D - 2.4, 0.5)
    stripl(fr, t); trans(fr, t, D); return fr

def magnifier(size=260):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.08 * n, 0.08 * n, 0.68 * n, 0.68 * n), fill=(255, 255, 255, 150), outline=NAV + (255,), width=14 * S)
    d.line((0.6 * n, 0.6 * n, 0.9 * n, 0.9 * n), fill=NAV + (255,), width=24 * S)
    return im.resize((size, size), Image.LANCZOS)
MAG = magnifier()
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وتذكّر', 900, 96, INK), W / 2, 290, t, 0.2, 0.6)
    a = smooth(prog(t, 0.5, 1.0)); put(fr, NOTE, W / 2, 780, a)
    m = smooth(prog(t, 1.4, 2.0))
    if m > 0:
        mx = W / 2 + 200 - 300 * smooth(prog(t, 2.0, D - 1.5)); put(fr, MAG, mx, 760 + 40 * math.sin(t * 1.4), m)
    appear(fr, text_img('التلخيص يعتمد على نص المقطع', 800, 52, GRY), W / 2, 1140, t, 0.9, 0.6)
    appear(fr, pill('راجع المعلومات المهمة بنفسك', COR), W / 2, 1290, t, D - 3.0, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('لا توقف هنا!', 900, 110, INK); CT2 = text_img('شاركه مع اللي يحب يتعلّم', 800, 58, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('لخّص أي مقطع يوتيوب', 900, 84, INK), W / 2, 300)
    put(fr, text_img('في ثواني!', 900, 130, COR), W / 2, 450)
    put(fr, player(prog_frac=0.1).resize((688, 400), Image.LANCZOS), W / 2 + 120, 820)
    put(fr, NOTE.resize((int(NOTE.width * 0.8), int(NOTE.height * 0.8)), Image.LANCZOS), W / 2 - 200, 1150)
    put(fr, pill('من ساعة كاملة إلى 5 نقاط', NAV), W / 2, 1500); put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_cta, 's7': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/yt_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_yt.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
