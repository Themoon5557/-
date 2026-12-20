import sys, math, json
# mint + emerald + deep navy + amber — "sound waves" background
PAL = ((236, 250, 244), (5, 150, 105), (12, 38, 52), (14, 30, 40), (80, 104, 112), (198, 232, 218), (220, 245, 234), (120, 200, 170))
HTAG = 'AI SKILL'; FIRST = 's1'; OUT = 'vtscenes'; CTA_T = [1.1, 2.6, 4.0]
exec(open('/home/claude/work/base.py').read())
TAG = 'تكلّم بدل ما تكتب'
AMB = (245, 158, 11); RED = (220, 38, 38); BLU = (37, 99, 235)

def make_bg6():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    # soft horizontal sound-wave lines across the canvas
    for k in range(9):
        y0 = 260 + k * 190; amp = 26 + 10 * (k % 3); ph = k * 0.8
        pts = [(x, y0 + amp * math.sin(x / 140 + ph)) for x in range(-20, W + 40, 20)]
        d.line(pts, fill=GRIDC + (34,), width=3)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-350, 1200, 650, 2200), fill=240); gd.ellipse((W - 380, -260, W + 340, 520), fill=210)
    blob = Image.new('RGBA', (W, H), COR + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12)))
    b.alpha_composite(blob); return b
BGV = make_bg6()

def mic_btn(size=300, col=None):
    col = col or COR
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=col + (255,))
    d.rounded_rectangle((0.4 * n, 0.2 * n, 0.6 * n, 0.58 * n), 0.1 * n, fill=WHT + (255,))
    d.arc((0.3 * n, 0.32 * n, 0.7 * n, 0.68 * n), 0, 180, fill=WHT + (255,), width=int(0.04 * n))
    d.line((0.5 * n, 0.68 * n, 0.5 * n, 0.78 * n), fill=WHT + (255,), width=int(0.04 * n)); d.rounded_rectangle((0.38 * n, 0.76 * n, 0.62 * n, 0.8 * n), 0.02 * n, fill=WHT + (255,))
    return im.resize((size, size), Image.LANCZOS)
MIC = shadowed(mic_btn(), 150, 10, 40); MIC_M = shadowed(mic_btn(150), 75, 6, 30)

def rings(fr, cx, cy, t, a, r0=170, span=230, col=None):
    d = ImageDraw.Draw(fr); col = col or COR
    for k in range(3):
        q = (t * 0.35 + k / 3) % 1.0; r = r0 + span * q
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col + (int(110 * (1 - q) * a),), width=5)
def wave(fr, cx, cy, t, a, n=15, gap=46, hmax=50, col=None):
    d = ImageDraw.Draw(fr); col = col or NAV
    for k in range(n):
        h = 14 + hmax * abs(math.sin(t * 2.0 + k * 0.7)) * (0.6 + 0.4 * math.sin(k * 1.3)); x = cx - (n - 1) * gap / 2 + k * gap
        d.rounded_rectangle((x - 9, cy - h, x + 9, cy + h), 9, fill=col + (int(210 * a),))

def phone_frame(w=380, h=640):
    im = rrect(w, h, 56, NAV); scr = rrect(w - 28, h - 28, 44, WHT); im.alpha_composite(scr, (14, 14))
    ImageDraw.Draw(im).rounded_rectangle((w / 2 - 50, 28, w / 2 + 50, 44), 8, fill=NAV + (255,)); return im
def keyboard(w=352):
    im = rrect(w, 220, 20, PAL[6]); d = ImageDraw.Draw(im)
    for r in range(3):
        for c in range(8):
            x = 12 + c * 42; y = 14 + r * 62; d.rounded_rectangle((x, y, x + 34, y + 50), 8, fill=WHT + (255,))
    return im
PH = phone_frame(); KB = keyboard()
SLOW = 'السلام عليكم، حبيت أبلغكم إن'
def phone_typing(t, t0, speed=3.2):
    im = PH.copy(); n = int(max(0, t - t0) * speed); s = SLOW[:max(1, min(len(SLOW), n))]
    p = para_img(s, 700, 30, INK, 300); im.alpha_composite(p, (380 - 40 - p.width, 90))
    im.alpha_composite(KB, (14, 640 - 14 - 220))
    return shadowed(im, 56, 10, 35)
def finger(size=70):
    c = Image.new('RGBA', (size, size), (0, 0, 0, 0)); ImageDraw.Draw(c).ellipse((0, 0, size - 1, size - 1), fill=NAV + (150,), outline=WHT + (255,), width=4); return c
FING = finger()

def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('تكتب بإصبع واحد؟', 900, 104, INK), W / 2, 290, t, 0.2, 0.6)
    # BEFORE (right, RTL first): slow typing phone
    a = smooth(prog(t, 0.4, 1.0)); px = W / 2 + 235
    put(fr, phone_typing(t, 0.8), px, 860, a, 0.86)
    if a > 0.5:  # tapping finger, slow
        k = int(t * 2.2) % 6; tap = (t * 2.2) % 1
        put(fr, FING, px - 120 + k * 40, 1040 + (0 if tap > 0.5 else 8), a)
    appear(fr, pill('قبل', (148, 163, 184), WHT), px, 520, t, 0.6, 0.5)
    # AFTER (left): mic + fast text
    b = smooth(prog(t, D * 0.48, D * 0.48 + 0.6)); mx = W / 2 - 235
    if b > 0:
        rings(fr, mx, 760, t, b, 110, 150); put(fr, MIC_M, mx, 760, b)
        wave(fr, mx, 960, t, b, n=7, gap=40, hmax=36, col=COR)
        put(fr, rrect(300, 16, 8, PAL[5]), mx, 1060, b)
        for i in range(3):
            w = int(300 * [1, 0.85, 0.6][i] * clamp((t - D * 0.5 - i * 0.25) / 0.5));
            if w > 2: put(fr, rrect(w, 16, 8, COR), mx + (300 - w) / 2, 1060 + i * 36, b)
    appear(fr, pill('بعد', COR, WHT), mx, 520, t, D * 0.48, 0.5)
    appear(fr, text_img('تكلّم… وهو يكتب!', 900, 92, COR), W / 2, 1330, t, D * 0.62, 0.6)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

def chip(txt, col, fg=WHT):
    tx = text_img(txt, 700, 36, fg); c = rrect(tx.width + 50, 76, 38, col); c.alpha_composite(tx, (25, (76 - tx.height) // 2)); return shadowed(c, 38, 6, 25)
def wbub(w):
    tx = text_img(w, 700, 34, INK); b = rrect(tx.width + 40, tx.height + 26, 22, WHT, 255, outline=LINE + (255,), ow=2); b.alpha_composite(tx, (20, 13)); return b
WORDS = ['بكرة', 'الاجتماع', 'يعني', 'الساعة تسع', 'آه', 'التقرير', 'لا تنسون']
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('الخطوة 1', NAV), W / 2, 270, t, 0.15, 0.5)
    appear(fr, text_img('اضغط المايك', 900, 104, INK), W / 2, 400, t, 0.3, 0.6)
    a = smooth(prog(t, 0.5, 1.1))
    if a > 0:
        rings(fr, W / 2, 790, t, a); put(fr, MIC, W / 2, 790, a, 0.9 + 0.1 * a)
        wave(fr, W / 2, 1110, t, a * smooth(prog(t, 1.2, 1.6)))
    appear(fr, chip('تطبيق الذكاء الاصطناعي', COR), W / 2 + 225, 1260, t, D * 0.18, 0.5)
    appear(fr, chip('كيبورد جوالك', NAV), W / 2 - 250, 1260, t, D * 0.30, 0.5)
    # messy floating words
    t0 = D * 0.55
    for i, w in enumerate(WORDS):
        p = smooth(prog(t, t0 + i * 0.22, t0 + i * 0.22 + 0.5))
        if p <= 0: continue
        x = W / 2 + [-330, 250, -60, 300, -300, 40, 160][i]; y = 1400 + [0, 30, 80, 120, 150, 185, 215][i] - 20 * (1 - p)
        ang = [-6, 5, -3, 7, 4, -5, 3][i]
        im = wbub(w).rotate(ang, expand=True, resample=Image.BICUBIC)
        put(fr, im, x, y + 6 * math.sin(t * 1.1 + i), p)
    appear(fr, text_img('حتى لو كلامك مبعثر', 700, 44, GRY), W / 2, 1715, t, D * 0.72, 0.5)
    side_photo(fr, t, 1020)
    stripl(fr, t); trans(fr, t, D); return fr

def ubub(txt, n=None, maxw=760, size=44):
    s = txt if n is None else txt[:max(2, n)]
    p = para_img(s, 700, size, WHT, maxw); full = para_img(txt, 700, size, WHT, maxw)
    b = rrect(full.width + 50, full.height + 44, 34, COR); b.alpha_composite(p, (full.width + 25 - p.width, 22)); return shadowed(b, 34, 6, 25)
def msg_card(lines, title, p_lines, w=820):
    h = 130 + 64 * len(lines); c = rrect(w, h, 34, WHT, 255, outline=LINE + (255,), ow=3)
    tt = text_img(title, 800, 42, NAV); c.alpha_composite(tt, (w - 40 - tt.width, 28)); d = ImageDraw.Draw(c)
    d.line((40, 98, w - 40, 98), fill=PAL[5] + (255,), width=3)
    for i, s in enumerate(lines):
        q = clamp(p_lines * len(lines) - i)
        if q <= 0: continue
        tx = text_img(s, 600, 34, INK); m = tx.getchannel('A').point(lambda v: int(v * q)); tx.putalpha(m); c.alpha_composite(tx, (w - 40 - tx.width, 116 + i * 64))
    return shadowed(c, 34, 8, 30)
MSG = ['السلام عليكم ورحمة الله،', 'نذكّركم باجتماع الغد الساعة 9 صباحًا', 'لمناقشة التقرير الشهري.', 'شاكرين تعاونكم.']
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('الخطوة 2', NAV), W / 2, 270, t, 0.15, 0.5)
    appear(fr, text_img('قل له يرتّب', 900, 104, INK), W / 2, 400, t, 0.3, 0.6)
    P = 'رتّب كلامي في رسالة رسمية ومختصرة'
    t0 = D * 0.12; t1 = D * 0.42
    n = int(len(P) * clamp((t - t0) / (t1 - t0)))
    if t > t0 - 0.3: put(fr, ubub(P, n), W / 2 + 40, 640, smooth(prog(t, t0 - 0.3, t0)))
    # messy words collapse into the card
    m = smooth(prog(t, t1 + 0.1, t1 + 1.0))
    for i, w in enumerate(WORDS[:5]):
        sx = W / 2 + [-300, 260, -40, 280, -260][i]; sy = 880 + [0, 20, 70, 110, 130][i]
        x = sx + (W / 2 - sx) * m; y = sy + (1150 - sy) * m
        if m < 1: put(fr, wbub(w), x, y, (1 - m) * smooth(prog(t, 0.6, 1.2)), 1 - 0.5 * m)
    c = smooth(prog(t, t1 + 0.8, t1 + 1.3))
    if c > 0: put(fr, msg_card(MSG, 'رسالتك جاهزة', clamp((t - t1 - 1.0) / 1.6)), W / 2, 1180, c, 0.95 + 0.05 * c)
    if t > t1 + 2.6: put(fr, CHK, W / 2 - 360, 1000, smooth(prog(t, t1 + 2.6, t1 + 3.0)))
    appear(fr, text_img('خلال ثواني', 800, 56, COR), W / 2, 1560, t, t1 + 2.4, 0.5)
    stripl(fr, t); trans(fr, t, D); return fr

def mini_note(lines, w=360):
    h = 60 + 56 * len(lines); c = rrect(w, h, 26, (255, 251, 235), 255, outline=(253, 230, 138, 255), ow=3)
    for i, s in enumerate(lines):
        tx = text_img(s, 700, 32, (120, 90, 20)).rotate([-2, 1.5, -1, 2][i % 4], expand=True, resample=Image.BICUBIC); c.alpha_composite(tx, (w - 26 - tx.width, 24 + i * 56))
    return shadowed(c, 26, 6, 25)
def doc_card(title, icon_col, rows, w=360):
    c = rrect(w, 300, 26, WHT, 255, outline=icon_col + (255,), ow=4); d = ImageDraw.Draw(c)
    tt = text_img(title, 800, 32, INK); c.alpha_composite(tt, (w - 24 - tt.width, 22))
    for i in range(rows):
        y = 100 + i * 48; d.ellipse((w - 44, y, w - 26, y + 18), fill=icon_col + (255,)); d.rounded_rectangle((30, y + 2, w - 60, y + 16), 7, fill=PAL[5] + (255,))
    return shadowed(c, 26, 8, 28)
N1 = mini_note(['محمد متميز', 'يحتاج تركيز', 'بالواجبات']); D1 = doc_card('رسالة لولي الأمر', COR, 4)
N2 = mini_note(['الميزانية', 'موعد التسليم', 'مين المسؤول']); D2 = doc_card('محضر بنقاط', BLU, 4)
def arrow_l(col, w=120):
    im = Image.new('RGBA', (w, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((w - 10, 30, 30, 30), fill=col + (255,), width=10); d.polygon([(0, 30), (36, 6), (36, 54)], fill=col + (255,)); return im
ARL = arrow_l(COR); ARB = arrow_l(BLU)
def row_scene(fr, t, t0, y, label, col, note, doc, arr):
    appear(fr, chip(label, col), W / 2, y - 250, t, t0, 0.5)
    a = smooth(prog(t, t0 + 0.2, t0 + 0.8)); put(fr, note, W / 2 + 270, y, a)
    q = smooth(prog(t, t0 + 0.9, t0 + 1.5))
    if q > 0: put(fr, arr, W / 2 + 60 - 60 * q, y, q)
    b = smooth(prog(t, t0 + 1.3, t0 + 1.9)); put(fr, doc, W / 2 - 230, y, b, 0.92 + 0.08 * b)
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('مثالين من الواقع', 900, 96, INK), W / 2, 270, t, 0.2, 0.6)
    row_scene(fr, t, 0.4, 720, 'للمعلم', COR, N1, D1, ARL)
    row_scene(fr, t, D * 0.50, 1360, 'للموظف', BLU, N2, D2, ARB)
    stripl(fr, t); trans(fr, t, D); return fr

def lens(size=180):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.06 * n, 0.06 * n, 0.66 * n, 0.66 * n), outline=NAV + (255,), width=int(0.07 * n)); d.ellipse((0.12 * n, 0.12 * n, 0.6 * n, 0.6 * n), fill=(255, 255, 255, 60))
    d.line((0.6 * n, 0.6 * n, 0.92 * n, 0.92 * n), fill=NAV + (255,), width=int(0.11 * n)); return im.resize((size, size), Image.LANCZOS)
LENS = lens()
def review_card(t, t0):
    w = 860; c = rrect(w, 470, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    rows = [('الاسم: محمد', 'name'), ('الموعد: الساعة 9', 'num'), ('شاكرين تعاونكم', None)]
    for i, (s, k) in enumerate(rows):
        y = 60 + i * 130; tx = text_img(s, 700, 46, INK)
        hi = smooth(prog(t, t0 + 0.4 + i * 0.9, t0 + 0.9 + i * 0.9)) if k else 0
        if hi > 0:
            hw = int((tx.width + 20) * hi); d.rounded_rectangle((w - 50 - hw, y - 2, w - 50, y + tx.height + 2), 14, fill=(253, 230, 138, 255))
        c.alpha_composite(tx, (w - 60 - tx.width, y))
        if k and hi >= 1: c.alpha_composite(check(54), (60, y + 6))
    return shadowed(c, 34, 8, 30)
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('نصيحة مهمة', AMB, INK), W / 2, 280, t, 0.15, 0.5)
    appear(fr, text_img('راجع قبل ما ترسل', 900, 100, INK), W / 2, 420, t, 0.3, 0.6)
    a = smooth(prog(t, 0.6, 1.2)); put(fr, review_card(t, D * 0.30), W / 2, 900, a, 1, 24 * (1 - a))
    lx = W / 2 + 220 - 360 * smooth(prog(t, D * 0.35, D * 0.85)); ly = 820 + 140 * smooth(prog(t, D * 0.35, D * 0.85))
    put(fr, LENS, lx, ly + 6 * math.sin(t * 1.2), smooth(prog(t, 1.0, 1.5)))
    appear(fr, chip('الأسماء', AMB, INK), W / 2 + 190, 1320, t, D * 0.55, 0.5)
    appear(fr, chip('الأرقام', AMB, INK), W / 2 - 190, 1320, t, D * 0.65, 0.5)
    side_photo(fr, t, 1520)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('لا توقف هنا!', 900, 110, INK); CT2 = text_img('شاركه مع زملائك ووفّر عليهم الكتابة', 800, 52, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('تكلّم بدل ما تكتب!', 900, 112, INK), W / 2, 310)
    put(fr, text_img('والذكاء الاصطناعي يرتّب كلامك', 800, 62, COR), W / 2, 450)
    rings(fr, W / 2, 800, 1.3, 1); put(fr, MIC, W / 2, 800)
    wave(fr, W / 2, 1100, 1.0, 1)
    put(fr, msg_card(MSG[:3], 'رسالتك جاهزة', 1.0), W / 2, 1420, 1, 0.92)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_cta, 's7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/vt_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_vt.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
