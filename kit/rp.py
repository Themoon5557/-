import sys, math, json
# sky blue + royal blue + amber (new palette) — "stage spotlight" background
PAL = ((238, 245, 255), (37, 99, 235), (15, 23, 62), (17, 24, 45), (88, 100, 125), (208, 222, 245), (222, 234, 255), (140, 170, 225))
HTAG = 'AI SKILL'; FIRST = 's1'; OUT = 'rpscenes'; CTA_T = [1.2, 2.8, 4.2]
exec(open('/home/claude/work/base.py').read())
TAG = 'تدرّب قبل الموقف'
AMB = (245, 158, 11); GRN = (22, 163, 74); RED = (220, 38, 38)
DUR = json.load(open('rp_durs.json')) if os.path.exists('rp_durs.json') else {}

def make_bg5():
    b = Image.new('RGBA', (W, H), CRM + (255,))
    beams = Image.new('L', (W, H), 0); g = ImageDraw.Draw(beams)
    for cx, ang in ((W * 0.5, 0), (W * 0.15, 0.35), (W * 0.85, -0.35)):
        top = (cx, -80); w0 = 60; w1 = 520
        bx = cx + math.tan(ang) * H * 0.9
        g.polygon([(cx - w0, -80), (cx + w0, -80), (bx + w1, H * 0.95), (bx - w1, H * 0.95)], fill=110)
    beams = beams.filter(ImageFilter.GaussianBlur(90))
    lay = Image.new('RGBA', (W, H), (255, 255, 255, 0)); lay.putalpha(beams.point(lambda v: int(v * 0.85))); b.alpha_composite(lay)
    d = ImageDraw.Draw(b)
    for k in range(6):  # floor rings
        rx = 260 + k * 110; ry = 50 + k * 22
        d.ellipse((W / 2 - rx, 1650 - ry, W / 2 + rx, 1650 + ry), outline=PAL[7] + (22 - k * 2,), width=2)
    g2 = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g2); gd.ellipse((-400, 900, 500, 1800), fill=230); gd.ellipse((W - 300, 300, W + 400, 1000), fill=200)
    blob = Image.new('RGBA', (W, H), COR + (0,)); blob.putalpha(g2.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.10)))
    b.alpha_composite(blob); return b
BGV = make_bg5()

def person(col, size=220, tie=None):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.32 * n, 0.08 * n, 0.68 * n, 0.44 * n), fill=col + (255,))
    d.pieslice((0.12 * n, 0.5 * n, 0.88 * n, 1.3 * n), 180, 360, fill=col + (255,))
    if tie: d.polygon([(0.5 * n, 0.52 * n), (0.46 * n, 0.6 * n), (0.5 * n, 0.85 * n), (0.54 * n, 0.6 * n)], fill=tie + (255,))
    return im.resize((size, size), Image.LANCZOS)
def mask_icon(size=90, col=WHT, bg=COR):
    S = 4; n = 100 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=bg + (255,))
    d.chord((18 * S, 22 * S, 82 * S, 86 * S), 200, 340, fill=col + (255,)); d.rectangle((18 * S, 40 * S, 82 * S, 56 * S), fill=col + (255,))
    d.chord((18 * S, 26 * S, 82 * S, 82 * S), 0, 180, fill=col + (255,))
    d.ellipse((30 * S, 42 * S, 44 * S, 52 * S), fill=bg + (255,)); d.ellipse((56 * S, 42 * S, 70 * S, 52 * S), fill=bg + (255,))
    d.arc((38 * S, 58 * S, 62 * S, 72 * S), 20, 160, fill=bg + (255,), width=4 * S)
    return im.resize((size, size), Image.LANCZOS)
MASK = mask_icon(); MASK_S = mask_icon(64)
def user_av(size=64):
    c = rrect(size, size, size // 2, NAV); c.alpha_composite(person(WHT, int(size * 0.8)), (int(size * 0.1), int(size * 0.14))); return c
UAV = user_av()

def chat_bub(txt, mine, maxw=760, size=46, n=None):
    s = txt if n is None else txt[:n]
    if not s.strip(): s = txt[:2]
    fg = WHT if mine else INK
    p = para_img(s, 700, size, fg, maxw)
    full = para_img(txt, 700, size, fg, maxw)  # reserve final size to avoid jitter
    bw, bh = full.width + 50, full.height + 44
    b = rrect(bw, bh, 34, COR if mine else WHT, 255, outline=None if mine else LINE + (255,), ow=3)
    b.alpha_composite(p, (bw - 25 - p.width, 22)); b = shadowed(b, 34, 6, 25)
    av = UAV if mine else MASK_S
    im = Image.new('RGBA', (b.width + 80, max(b.height, 90)), (0, 0, 0, 0))
    if mine: im.alpha_composite(b, (0, 0)); im.alpha_composite(av, (b.width + 6, 40))
    else: im.alpha_composite(av, (10, 40)); im.alpha_composite(b, (80, 0))
    return im
def typing_dots(t):
    c = rrect(150, 70, 35, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    for k in range(3):
        a = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 5 - k * 0.9))
        d.ellipse((35 + k * 32 - 9, 26, 35 + k * 32 + 9, 44), fill=GRY + (int(255 * a),))
    im = Image.new('RGBA', (240, 90), (0, 0, 0, 0)); im.alpha_composite(MASK_S, (10, 10)); im.alpha_composite(c, (84, 10)); return im

def cal_card():
    c = rrect(300, 320, 32, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, 300, 90), 32, fill=COR + (255,)); d.rectangle((0, 50, 300, 90), fill=COR + (255,))
    for x in (80, 220): d.rounded_rectangle((x - 8, -10, x + 8, 30), 8, fill=NAV + (255,))
    tx = text_img('غدًا', 900, 90, INK); c.alpha_composite(tx, ((300 - tx.width) // 2, 130))
    t2 = text_img('مقابلة', 700, 40, GRY); c.alpha_composite(t2, ((300 - t2.width) // 2, 245)); return shadowed(c, 32, 8, 30)
CAL = cal_card()
def drop(size=50):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.15 * n, 0.35 * n, 0.85 * n, n - 1), fill=(96, 165, 250, 255)); d.polygon([(0.5 * n, 0), (0.18 * n, 0.55 * n), (0.82 * n, 0.55 * n)], fill=(96, 165, 250, 255))
    return im.resize((size, size), Image.LANCZOS)
DROP = drop()
PERS = person(NAV, 300, tie=COR)

def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('عندك مقابلة؟', 900, 120, INK), W / 2, 300, t, 0.2, 0.6)
    appear(fr, text_img('أو اجتماع مع ولي أمر معترض؟', 800, 58, GRY), W / 2, 440, t, 1.2, 0.6)
    a = smooth(prog(t, 0.5, 1.2)); put(fr, PERS, W / 2 + 170, 880 + float_y(t, 0), a)
    if a > 0.5:
        for k, (dx, dy, ph) in enumerate(((-60, -20, 0), (90, -60, 1.5))):
            q = (t * 0.6 + ph) % 1.0; put(fr, DROP, W / 2 + 170 + dx, 770 + dy + 60 * q, a * (1 - q))
    b = smooth(prog(t, 1.4, 2.0)); put(fr, CAL, W / 2 - 220, 900 + float_y(t, 1), b, 0.9 + 0.1 * b)
    appear(fr, pill('تدرّب عليه قبل ما يصير!', NAV), W / 2, 1330, t, D * 0.62, 0.6)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

P1 = 'تقمّص دور ولي أمر معترض على درجة ولده، وأنا المعلم. اسألني سؤال واحد كل مرة'
R1 = 'ولدي يذاكر كل يوم… ليش درجته نقصت؟'
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('خلّه يتقمّص الدور', 900, 100, INK), W / 2, 290, t, 0.2, 0.6)
    appear(fr, MASK, W / 2, 470, t, 0.6, 0.6, kind='pop')
    t0 = D * 0.16; t1 = D * 0.70
    n = int(len(P1) * clamp((t - t0) / (t1 - t0)))
    if t > t0 - 0.3: put(fr, chat_bub(P1, True, n=n), W / 2 + 20, 820, smooth(prog(t, t0 - 0.3, t0)))
    if t1 + 0.1 < t < t1 + 0.9: put(fr, typing_dots(t), W / 2 - 300, 1140, smooth(prog(t, t1 + 0.1, t1 + 0.3)))
    b = smooth(prog(t, t1 + 0.9, t1 + 1.3))
    if b > 0: put(fr, chat_bub(R1, False), W / 2 - 30, 1180, b, 1, 20 * (1 - b))
    stripl(fr, t); trans(fr, t, D); return fr

def role_card(title, sub, col, ic):
    c = rrect(420, 300, 36, WHT, 255, outline=col + (255,), ow=5)
    c.alpha_composite(ic, ((420 - ic.width) // 2, 24))
    tx = text_img(title, 800, 44, INK); c.alpha_composite(tx, ((420 - tx.width) // 2, 175))
    s2 = text_img(sub, 600, 30, GRY); c.alpha_composite(s2, ((420 - s2.width) // 2, 235)); return shadowed(c, 36, 8, 30)
RC1 = role_card('للمعلم', 'ولي أمر معترض', COR, person(COR, 150))
RC2 = role_card('للموظف', 'مدير يقابلك', AMB, person(AMB, 150, tie=NAV))
P2 = 'تقمّص دور مدير يقابلني لوظيفة محاسب، واسألني أصعب الأسئلة'
R2 = 'عرّفني بنفسك… وليش نختارك أنت بالذات؟'
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وللموظف', 900, 100, INK), W / 2, 290, t, 0.2, 0.6)
    a = smooth(prog(t, 0.3, 0.9)); m = smooth(prog(t, 0.9, 1.6))
    put(fr, RC1, W / 2 + 230, 590, a * (1 - 0.55 * m), 1 - 0.12 * m)
    put(fr, RC2, W / 2 - 230, 590, smooth(prog(t, 0.7, 1.3)), 0.88 + 0.12 * m)
    t0 = D * 0.22; t1 = D * 0.70
    n = int(len(P2) * clamp((t - t0) / (t1 - t0)))
    if t > t0 - 0.3: put(fr, chat_bub(P2, True, n=n), W / 2 + 20, 1000, smooth(prog(t, t0 - 0.3, t0)))
    if t1 + 0.1 < t < t1 + 0.8: put(fr, typing_dots(t), W / 2 - 300, 1290, smooth(prog(t, t1 + 0.1, t1 + 0.3)))
    b = smooth(prog(t, t1 + 0.8, t1 + 1.2))
    if b > 0: put(fr, chat_bub(R2, False), W / 2 - 30, 1330, b, 1, 20 * (1 - b))
    stripl(fr, t); trans(fr, t, D); return fr

def star(size, col):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(n / 2 + (n / 2 if k % 2 == 0 else n / 4.6) * math.sin(k * math.pi / 5), n / 2 - (n / 2 if k % 2 == 0 else n / 4.6) * math.cos(k * math.pi / 5)) for k in range(10)]
    d.polygon(pts, fill=col + (255,)); return im.resize((size, size), Image.LANCZOS)
STAR_ON = star(70, AMB); STAR_OFF = star(70, PAL[5])
TIPS = ['اختصر في البداية', 'استخدم أمثلة واقعية', 'اسمع قبل ما ترد']
def report(t, t0):
    c = rrect(900, 560, 36, WHT, 255, outline=LINE + (255,), ow=3)
    tx = text_img('تقييم أسلوبك', 800, 52, INK); c.alpha_composite(tx, (900 - 50 - tx.width, 34))
    for k in range(5):
        on = t > t0 + 0.2 + k * 0.18; c.alpha_composite(STAR_ON if (on and k < 4) else STAR_OFF, (50 + k * 82, 40))
    for i, s in enumerate(TIPS):
        p = smooth(prog(t, t0 + 1.4 + i * 0.7, t0 + 1.9 + i * 0.7))
        if p <= 0: continue
        y = 170 + i * 120; row = rrect(800, 96, 26, PAL[6]); r = text_img(s, 700, 42, INK); row.alpha_composite(r, (800 - 110 - r.width, (96 - r.height) // 2))
        nb = rrect(64, 64, 32, COR); nt = text_img(str(i + 1), 800, 34, WHT, rtl=False); nb.alpha_composite(nt, ((64 - nt.width) // 2, (64 - nt.height) // 2 - 2)); row.alpha_composite(nb, (800 - 84, 16))
        a = row.getchannel('A').point(lambda v: int(v * p)); row.putalpha(a); c.alpha_composite(row, (50 + int(40 * (1 - p)), y))
    return shadowed(c, 36, 8, 30)
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والأقوى؟', 900, 110, INK), W / 2, 290, t, 0.2, 0.6)
    appear(fr, text_img('بعد 5 ردود', 800, 60, GRY), W / 2, 420, t, 0.6, 0.6)
    d = ImageDraw.Draw(fr)
    for k in range(5):  # reply counter dots
        on = t > 0.9 + k * 0.25; x = W / 2 + 200 - k * 100
        d.ellipse((x - 26, 520, x + 26, 572), fill=(COR if on else PAL[5]) + (255,))
    t0 = D * 0.30
    appear(fr, chat_bub('قيّم أسلوبي، وأعطني 3 نصايح', True), W / 2 + 30, 680, t, t0 - 0.6, 0.5)
    b = smooth(prog(t, t0, t0 + 0.6)); put(fr, report(t, t0), W / 2, 1150, b, 1, 30 * (1 - b))
    stripl(fr, t); trans(fr, t, D); return fr

def mic_btn(size=300):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=COR + (255,))
    d.rounded_rectangle((0.4 * n, 0.2 * n, 0.6 * n, 0.58 * n), 0.1 * n, fill=WHT + (255,))
    d.arc((0.3 * n, 0.32 * n, 0.7 * n, 0.68 * n), 0, 180, fill=WHT + (255,), width=int(0.04 * n))
    d.line((0.5 * n, 0.68 * n, 0.5 * n, 0.78 * n), fill=WHT + (255,), width=int(0.04 * n)); d.rounded_rectangle((0.38 * n, 0.76 * n, 0.62 * n, 0.8 * n), 0.02 * n, fill=WHT + (255,))
    return im.resize((size, size), Image.LANCZOS)
MIC = shadowed(mic_btn(), 150, 10, 40)
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('أقرب للواقع؟', 900, 110, INK), W / 2, 300, t, 0.2, 0.6)
    a = smooth(prog(t, 0.6, 1.2))
    if a > 0:
        d = ImageDraw.Draw(fr)
        for k in range(3):  # calm expanding rings
            q = ((t - 0.6) * 0.35 + k / 3) % 1.0; r = 170 + 230 * q
            d.ellipse((W / 2 - r, 850 - r, W / 2 + r, 850 + r), outline=COR + (int(120 * (1 - q) * a),), width=5)
        put(fr, MIC, W / 2, 850, a, 0.9 + 0.1 * a)
        # waveform bars
        for k in range(15):
            h = 20 + 50 * abs(math.sin(t * 2.2 + k * 0.7)) * (0.6 + 0.4 * math.sin(k)); x = W / 2 - 350 + k * 50
            d.rounded_rectangle((x - 10, 1200 - h, x + 10, 1200 + h), 10, fill=NAV + (int(200 * a),))
    appear(fr, pill('المحادثة الصوتية', NAV), W / 2, 1380, t, D * 0.25, 0.5)
    appear(fr, text_img('كلّمه كأنه قدامك!', 800, 64, COR), W / 2, 1520, t, D * 0.55, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('لا توقف هنا!', 900, 110, INK); CT2 = text_img('شاركه مع اللي عنده مقابلة قريب', 800, 54, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('تدرّب على أي موقف صعب', 900, 82, INK), W / 2, 300)
    put(fr, text_img('مع الذكاء الاصطناعي', 900, 100, COR), W / 2, 430)
    put(fr, MASK.resize((240, 240), Image.LANCZOS), W / 2, 680)
    put(fr, chat_bub('تقمّص دور مدير يقابلني لوظيفة', True), W / 2 + 20, 960)
    put(fr, chat_bub(R2, False), W / 2 - 30, 1200)
    put(fr, pill('مقابلة • ولي أمر • عميل', NAV), W / 2, 1480); put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_cta, 's7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/rp_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_rp.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
