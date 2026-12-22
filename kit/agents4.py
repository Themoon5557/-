import sys, math
PAL = ((250, 247, 240), (37, 99, 235), (17, 24, 39), (17, 24, 39), (100, 106, 120), (226, 222, 212), (224, 231, 255), (236, 232, 222))
HTAG = 'AI AGENTS'; FIRST = 's1'; OUT = 'a4scenes'; CTA_T = [1.6, 4.4, 5.8]
exec(open('/home/claude/work/base.py').read())
TAG = 'وكلاء الذكاء الاصطناعي'
CYN = (34, 211, 238); VIO = (139, 92, 246)
def pulse_bot(size, t, side):
    S = 3; n = size * S; im = Image.new('RGBA', (n, int(n * 1.25)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def L(a, b, t_): return tuple(int(a[i] * (1 - t_) + b[i] * t_) for i in range(3))
    # body
    d.rounded_rectangle((0.22 * n, 0.72 * n, 0.78 * n, 1.18 * n), 0.14 * n, fill=(30, 41, 82, 255))
    d.rounded_rectangle((0.36 * n, 0.84 * n, 0.64 * n, 0.92 * n), 0.04 * n, fill=CYN + (255,))
    # pointing arm toward content
    sx = 0.78 * n if side == 'L' else 0.22 * n; ex = sx + (0.2 * n if side == 'L' else -0.2 * n)
    wave = math.sin(t * 3) * 0.04 * n
    d.line((sx, 0.86 * n, ex, 0.70 * n + wave), fill=(30, 41, 82, 255), width=int(0.07 * n)); d.ellipse((ex - 0.05 * n, 0.65 * n + wave, ex + 0.05 * n, 0.75 * n + wave), fill=VIO + (255,))
    # head
    d.rounded_rectangle((0.12 * n, 0.18 * n, 0.88 * n, 0.70 * n), 0.2 * n, fill=(241, 245, 255, 255), outline=(30, 41, 82, 255), width=int(0.03 * n))
    d.rounded_rectangle((0.2 * n, 0.28 * n, 0.8 * n, 0.6 * n), 0.13 * n, fill=(15, 23, 42, 255))
    blink = (t % 3.2) < 0.12
    for ex_ in (0.38, 0.62):
        if blink: d.rounded_rectangle(((ex_ - 0.06) * n, 0.43 * n, (ex_ + 0.06) * n, 0.46 * n), 0.01 * n, fill=CYN + (255,))
        else: d.ellipse(((ex_ - 0.06) * n, 0.37 * n, (ex_ + 0.06) * n, 0.51 * n), fill=CYN + (255,))
    # antenna with pulse dot
    d.line((0.5 * n, 0.18 * n, 0.5 * n, 0.06 * n), fill=(30, 41, 82, 255), width=int(0.03 * n))
    g = 0.5 + 0.5 * math.sin(t * 5); c = L(CYN, VIO, g); r = (0.045 + 0.015 * g) * n
    d.ellipse((0.5 * n - r, 0.06 * n - r, 0.5 * n + r, 0.06 * n + r), fill=c + (255,))
    return im.resize((size, int(size * 1.25)), Image.LANCZOS)
def add_bot(fr, t, D, side='L'):
    a = smooth(prog(t, 0.6, 1.1)) * (1 - smooth(prog(t, D - 0.5, D)))
    if a <= 0: return
    x = 135 if side == 'L' else W - 135; y = 1610 + math.sin(t * 2.2) * 14
    put(fr, pulse_bot(180, t, side), x, y, a)
PH_S = None
def add_me(fr, t, D, side='R', t0=0.6):
    global PH_S
    if PH_S is None:
        src = Image.open('/home/claude/work/photo_src.png').convert('RGBA'); s_ = min(src.size); src = src.crop((0, 0, s_, s_)).resize((150, 150), Image.LANCZOS)
        m = Image.new('L', (600, 600), 0); ImageDraw.Draw(m).ellipse((0, 0, 599, 599), fill=255); m = m.resize((150, 150), Image.LANCZOS)
        ring = Image.new('RGBA', (510, 510), (0, 0, 0, 0)); rd = ImageDraw.Draw(ring)
        for i in range(360):
            u = abs(((i + 135) % 360) - 180) / 180; c = tuple(int(CYN[k] * (1 - u) + VIO[k] * u) for k in range(3)); rd.arc((0, 0, 509, 509), i, i + 1.5, fill=c + (255,), width=24)
        ring = ring.resize((170, 170), Image.LANCZOS); p = Image.new('RGBA', (150, 150)); p.paste(src, (0, 0), m); ring.alpha_composite(p, (10, 10)); PH_S = shadowed(ring.resize((140, 140), Image.LANCZOS))
    a = smooth(prog(t, t0, t0 + 0.5)) * (1 - smooth(prog(t, D - 0.5, D)))
    if a <= 0: return
    # 23 ديسمبر: طلب الأستاذ محمد — الصورة أعلى، في منتصف الشاشة يمين/يسار، تنزلق للداخل وتختفي بنعومة
    off = (1 - a) * 170; x = (78 - off) if side == 'L' else (W - 78 + off); y = 960 + math.sin(t * 2.0) * 14
    put(fr, PH_S, x, y, a, 0.85 + 0.15 * back(prog(t, t0, t0 + 0.6)))

AG = {'D': ('Dots', 'OpenAI', (245, 180, 0), (255, 246, 214)), 'M': ('Muse', 'Meta', (59, 130, 246), (226, 236, 255)),
      'G': ('Grok Bot', 'xAI', (17, 24, 39), (232, 234, 240)), 'C': ('Claude Duet', 'Anthropic', (217, 119, 87), (253, 236, 226))}
WH = (255, 255, 255)

def tile(k, size=230, label=True):
    name, org, col, soft = AG[k]; h = size + (70 if label else 0)
    c = rrect(size, h, 40, WH, 255, outline=(226, 228, 235, 255), ow=3); d = ImageDraw.Draw(c)
    S = 3; b = Image.new('RGBA', (size * S, size * S), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    m = int(size * 0.16) * S; bd.rounded_rectangle((m, m, size * S - m, size * S - m), 36 * S, fill=col + (255,))
    b = b.resize((size, size), Image.LANCZOS); c.alpha_composite(b, (0, 0))
    L = text_img(k, 900, int(size * 0.36), WH, rtl=False); c.alpha_composite(L, ((size - L.width) // 2, (size - L.height) // 2 - 4))
    if label:
        n = text_img(name, 800, 34, INK, rtl=False); c.alpha_composite(n, ((size - n.width) // 2, size - 22))
    return shadowed(c)
TILES = {k: tile(k) for k in AG}
def tagpill(k):
    name, org, col, soft = AG[k]; t = text_img(f'{org} • {name}', 800, 34, WH, rtl=False)
    w = t.width + 50; h = 64; p = rrect(w, h, 32, col if k != 'G' else (17, 24, 39)); p.alpha_composite(t, (25, (h - t.height) // 2)); return p
def bgfill(fr, col):
    ov = Image.new('RGBA', fr.size, col + (255,)); g = ImageDraw.Draw(ov)
    for x in range(0, W, 60): g.line((x, 0, x, H), fill=tuple(max(0, v - 10) for v in col) + (255,))
    for y in range(0, H, 60): g.line((0, y, W, y), fill=tuple(max(0, v - 10) for v in col) + (255,))
    fr.alpha_composite(ov)
def head(fr, t, k, title, t0=0.3):
    appear(fr, tagpill(k), W / 2, 300, t, t0, 0.5); appear(fr, text_img(title, 900, 78, INK), W / 2, 420, t, t0 + 0.2, 0.6)

def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('4 مساعدين ذكاء اصطناعي', 900, 72, INK), W / 2, 300, t, 0.6, 0.6)
    appear(fr, text_img('يشتغلون بدالك… حتى لو سكّرت التطبيق', 800, 46, GRY), W / 2, 400, t, 4.6, 0.6)
    for i, k in enumerate('DMCG'):
        x = W / 2 + (170 if i % 2 == 0 else -170); y = 720 + (i // 2) * 340; t0 = 1.0 + i * 0.35
        put(fr, TILES[k], x, y + float_y(t, i) * 0.6, smooth(prog(t, t0, t0 + 0.45)), 0.6 + 0.4 * back(prog(t, t0, t0 + 0.55)))
    appear(fr, pill('مين الأنسب لك؟', COR), W / 2, 1460, t, 6.9, 0.5)
    add_me(fr, t, D, 'R', 0.8)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

def s_2(t, D):
    fr = BGV.copy(); bgfill(fr, AG['D'][3]); header(fr, t, TAG); head(fr, t, 'D', 'شغل ما يوقف')
    cx, cy, R = W / 2, 860, 230; a = smooth(prog(t, 0.8, 1.4))
    if a > 0:
        d = ImageDraw.Draw(fr); d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(230, 214, 160, int(255 * a)), width=14)
        sw = 360 * smooth(prog(t, 1.8, 3.4)); d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + sw, fill=AG['D'][2] + (int(255 * a),), width=14)
        ang = math.radians(-90 + sw); put(fr, rrect(34, 34, 17, AG['D'][2]), cx + R * math.cos(ang), cy + R * math.sin(ang), a)
        put(fr, tile('D', 200, False), cx, cy + float_y(t, 0) * 0.5, a)
    appear(fr, pill('24/7', AG['D'][2]), cx + 200, cy - 210, t, 1.9, 0.4)
    for i, (s, t0) in enumerate([('يكمّل مهامك في الخلفية', 3.6), ('يتصل بآلاف التطبيقات', 6.2)]):
        a = smooth(prog(t, t0, t0 + 0.5)); y = 1230 + i * 130
        c = rrect(760, 104, 30, WH); tx = text_img(s, 800, 44, INK); c.alpha_composite(tx, (760 - 110 - tx.width, (104 - tx.height) // 2))
        put(fr, shadowed(c), W / 2 + (1 - a) * 160, y, a); put(fr, CHK, W / 2 + 320, y, smooth(prog(t, t0 + 0.3, t0 + 0.7)), 1.3)
    add_bot(fr, t, D, 'L')
    stripl(fr, t); trans(fr, t, D); return fr

def bubble(s, me, w=640):
    t = text_img(s, 700, 40, WH if me else INK); h = t.height + 44; ww = min(w, t.width + 60)
    b = rrect(ww, h, 30, AG['M'][2] if me else (241, 243, 247)); b.alpha_composite(t, ((ww - t.width) // 2, 22)); return b
def s_3(t, D):
    fr = BGV.copy(); bgfill(fr, AG['M'][3]); header(fr, t, TAG); head(fr, t, 'M', 'تكلّمه مثل صديق')
    a = smooth(prog(t, 0.9, 1.5))
    if a > 0:
        ph = rrect(640, 760, 60, WH, 255, outline=(205, 214, 235, 255), ow=4); put(fr, shadowed(ph), W / 2, 960, a)
    for s, me, t0, y in [('رتّب لي أسبوعي ومواعيدي', True, 2.0, 720), ('تم! وجهّزت لك إيميل للعميل', False, 5.8, 860), ('أرسله الحين؟', False, 8.0, 980)]:
        b = bubble(s, me); x = W / 2 + (280 - b.width / 2) * (1 if me else -1); appear(fr, b, x, y, t, t0, 0.4)
    ab = smooth(prog(t, 8.4, 8.9))
    if ab > 0:
        for i, (s, c) in enumerate([('موافق', (34, 197, 94)), ('تعديل', (148, 163, 184))]): put(fr, pill(s, c), W / 2 - 110 + i * 220, 1120, ab)
    appear(fr, pill('في تطبيقه أو داخل واتساب', INK), W / 2, 1420, t, 3.6, 0.5)
    add_bot(fr, t, D, 'R')
    stripl(fr, t); trans(fr, t, D); return fr

def bot(col, size=150):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0.12 * n, 0.2 * n, 0.88 * n, 0.86 * n), 0.2 * n, fill=col + (255,)); d.line((0.5 * n, 0.2 * n, 0.5 * n, 0.06 * n), fill=col + (255,), width=6 * S)
    d.ellipse((0.43 * n, 0.0, 0.57 * n, 0.14 * n), fill=col + (255,))
    for ex in (0.36, 0.64): d.ellipse(((ex - 0.07) * n, 0.42 * n, (ex + 0.07) * n, 0.56 * n), fill=WH + (255,))
    return im.resize((size, size), Image.LANCZOS)
ROLES = [('البحث', (59, 130, 246)), ('المبيعات', (34, 197, 94)), ('العمليات', (168, 85, 247))]
def s_4(t, D):
    fr = BGV.copy(); bgfill(fr, AG['G'][3]); header(fr, t, TAG); head(fr, t, 'G', 'مو بوت واحد… فريق كامل')
    put(fr, bot((17, 24, 39), 170), W / 2, 700, smooth(prog(t, 2.4, 2.9)), 0.7 + 0.3 * back(prog(t, 2.4, 3.0)))
    d = ImageDraw.Draw(fr)
    for i, (r, c) in enumerate(ROLES):
        t0 = 3.8 + i * 0.45; a = smooth(prog(t, t0, t0 + 0.5)); x = W / 2 + (i - 1) * 300; y = 1060
        if a > 0:
            d.line((W / 2, 790, W / 2 + (x - W / 2) * a, 790 + (y - 120 - 790) * a), fill=c + (int(200 * a),), width=6)
            put(fr, bot(c), x, y + float_y(t, i) * 0.5, a); put(fr, pill(r, c), x, y + 140, a)
    k = smooth(prog(t, 6.6, 7.1))
    if k > 0:
        for i in range(3):
            ph = (t * 1.4 + i * 0.33) % 1; x = W / 2 + (i - 1) * 300
            d.rounded_rectangle((x - 80, 1290, x + 80, 1306), 8, fill=(220, 224, 232, int(255 * k))); d.rounded_rectangle((x - 80, 1290, x - 80 + 160 * ph, 1306), 8, fill=ROLES[i][1] + (int(255 * k),))
    appear(fr, pill('يشتغلون مع بعض في نفس الوقت', INK), W / 2, 1440, t, 6.7, 0.5)
    add_bot(fr, t, D, 'L')
    stripl(fr, t); trans(fr, t, D); return fr

def sun(size=60):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (245, 158, 11, 255)
    d.ellipse((0.28 * n, 0.28 * n, 0.72 * n, 0.72 * n), fill=c)
    for k in range(8):
        a = k * math.pi / 4; d.line((n / 2 + 0.33 * n * math.cos(a), n / 2 + 0.33 * n * math.sin(a), n / 2 + 0.47 * n * math.cos(a), n / 2 + 0.47 * n * math.sin(a)), fill=c, width=4 * S)
    return im.resize((size, size), Image.LANCZOS)
def s_5(t, D):
    fr = BGV.copy(); bgfill(fr, AG['C'][3]); header(fr, t, TAG); head(fr, t, 'C', 'هو اللي يراسلك أول')
    a = smooth(prog(t, 2.6, 3.1))
    if a > 0:
        n = rrect(820, 130, 34, WH); n.alpha_composite(tile('C', 80, False), (820 - 120, 6))
        tx = text_img('رسالة جديدة من Duet', 800, 40, INK); n.alpha_composite(tx, (820 - 150 - tx.width, 36)); put(fr, shadowed(n), W / 2, 640 - (1 - a) * 80, a)
    a = smooth(prog(t, 4.2, 4.7))
    if a > 0:
        c = rrect(820, 300, 34, WH); dd = ImageDraw.Draw(c); c.alpha_composite(sun(64), (820 - 100, 28))
        tx = text_img('ملخص الصباح', 900, 46, INK); c.alpha_composite(tx, (820 - 120 - tx.width, 26))
        for i in range(3): dd.rounded_rectangle((60, 130 + i * 50, 760 - i * 90, 152 + i * 50), 10, fill=(236, 226, 218, 255))
        put(fr, shadowed(c), W / 2, 900, a)
    appear(fr, pill('شغل جاهز', AG['C'][2]), W / 2, 1120, t, 5.9, 0.5)
    ab = smooth(prog(t, 7.5, 8.0))
    if ab > 0:
        for i, (s, c) in enumerate([('موافقة', (34, 197, 94)), ('تعديل', (148, 163, 184))]): put(fr, pill(s, c), W / 2 - 120 + i * 240, 1270, ab)
        put(fr, CHK, W / 2 - 250, 1270, smooth(prog(t, 8.4, 8.8)), 1.3)
    add_bot(fr, t, D, 'R')
    stripl(fr, t); trans(fr, t, D); return fr

ROLE6 = {'D': 'شغل ما يوقف', 'M': 'حياتك اليومية', 'G': 'فريق كامل', 'C': 'شغل جاهز'}
def card6(k, on):
    name, org, col, soft = AG[k]; c = rrect(420, 330, 40, soft if on else (244, 244, 246), 255, outline=(col + (255,)) if on else None, ow=6)
    c.alpha_composite(tile(k, 120, False), (140, 22))
    n = text_img(name, 800, 40, INK, rtl=False); c.alpha_composite(n, ((420 - n.width) // 2, 185))
    r = text_img(ROLE6[k], 800, 38, col if k != 'G' else (75, 85, 99)); c.alpha_composite(r, ((420 - r.width) // 2, 252)); return shadowed(c)
C6 = {(k, o): card6(k, o) for k in AG for o in (0, 1)}
def s_6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('يعني باختصار…', 900, 80, INK), W / 2, 320, t, 0.2, 0.5)
    times = {'D': 1.85, 'M': 4.0, 'G': 6.15, 'C': 8.6}
    for i, k in enumerate('DMGC'):
        x = W / 2 + (225 if i % 2 == 0 else -225); y = 700 + (i // 2) * 380
        on = 1 if t >= times[k] else 0; sc = 1 + 0.06 * math.sin(min(1, max(0, (t - times[k]) / 0.4)) * math.pi)
        put(fr, C6[(k, on)], x, y, smooth(prog(t, 0.5 + i * 0.15, 0.9 + i * 0.15)), sc)
    add_bot(fr, t, D, 'L')
    stripl(fr, t); trans(fr, t, D); return fr

def opt(k, on):
    name, org, col, soft = AG[k]; c = rrect(700, 110, 55, col if on else WH, 255, outline=(226, 228, 235, 255), ow=3); d = ImageDraw.Draw(c)
    d.ellipse((40, 35, 80, 75), outline=(WH if on else (160, 164, 175)) + (255,), width=5)
    if on: d.ellipse((50, 45, 70, 65), fill=WH + (255,))
    n = text_img(name, 800, 42, WH if on else INK, rtl=False); c.alpha_composite(n, ((700 - n.width) // 2, (110 - n.height) // 2))
    c.alpha_composite(tile(k, 64, False), (700 - 100, 12)); return shadowed(c)
O7 = {(k, o): opt(k, o) for k in AG for o in (0, 1)}
def s_7(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('بعضها مجاني وبعضها باشتراك', 800, 44, GRY), W / 2, 300, t, 0.3, 0.5)
    appear(fr, text_img('والتوفّر يختلف من دولة لدولة', 800, 44, GRY), W / 2, 370, t, 2.6, 0.5)
    appear(fr, text_img('وش تبيني أشرح لك بالتفصيل؟', 900, 66, INK), W / 2, 520, t, 4.9, 0.6)
    sel = 'DMGC'[int(max(0, t - 5.6) / 0.6) % 4] if t > 5.6 else None
    for i, k in enumerate('DMGC'):
        a = smooth(prog(t, 5.0 + i * 0.12, 5.4 + i * 0.12)); put(fr, O7[(k, 1 if k == sel else 0)], W / 2 + (1 - a) * 120, 720 + i * 150, a)
    appear(fr, pill('اكتبه في التعليقات', COR), W / 2, 1400, t, 7.0, 0.5)
    add_me(fr, t, D, 'L', 0.5); add_bot(fr, t, D, 'R')
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('لا توقف هنا!', 900, 110, INK); CT2 = text_img('شارك المقطع مع كل واحد يحب التقنية', 900, 52, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('4 مساعدين ذكاء اصطناعي', 900, 80, INK), W / 2, 330); put(fr, text_img('مين الأنسب لك؟', 900, 96, COR), W / 2, 460)
    for i, k in enumerate('DMCG'): put(fr, TILES[k], W / 2 + (170 if i % 2 == 0 else -170), 790 + (i // 2) * 340)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_6, 's7': s_7, 's8': s_cta, 's9': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/a4_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_a4.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
