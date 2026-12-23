import sys, math, json, random
# warm cream + navy + orange — "padlocks & dots" background
PAL = ((250, 245, 236), (234, 88, 12), (23, 37, 84), (20, 24, 40), (100, 100, 115), (230, 222, 206), (253, 236, 220), (214, 190, 160))
HTAG = 'TECH TIP'; FIRST = 'none'; OUT = 'tfscenes'; CTA_T = [1.0, 2.4, 3.8]
exec(open('/home/claude/work/base.py').read())
TAG = 'معلومة سريعة'
AMB = (245, 158, 11); RED = (220, 38, 38); GRN = (22, 150, 100); BLU = (37, 99, 235)
def lock_icon(size, col, open_=0.0, body=None):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lift = int(0.18 * n * open_)
    d.arc((0.26 * n, 0.08 * n - lift, 0.74 * n, 0.56 * n - lift), 180, 360, fill=col + (255,), width=int(0.08 * n))
    d.line((0.30 * n, 0.32 * n - lift, 0.30 * n, 0.48 * n - lift), fill=col + (255,), width=int(0.08 * n))
    if open_ < 0.5: d.line((0.70 * n, 0.32 * n - lift, 0.70 * n, 0.48 * n), fill=col + (255,), width=int(0.08 * n))
    d.rounded_rectangle((0.16 * n, 0.44 * n, 0.84 * n, 0.94 * n), int(0.1 * n), fill=(body or col) + (255,))
    d.ellipse((0.44 * n, 0.58 * n, 0.56 * n, 0.70 * n), fill=(255, 255, 255, 255)); d.rectangle((0.48 * n, 0.66 * n, 0.52 * n, 0.80 * n), fill=(255, 255, 255, 255))
    return im.resize((size, size), Image.LANCZOS)
def key_icon(size, col):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.06 * n, 0.3 * n, 0.46 * n, 0.7 * n), outline=col + (255,), width=int(0.09 * n))
    d.rectangle((0.42 * n, 0.45 * n, 0.94 * n, 0.55 * n), fill=col + (255,)); d.rectangle((0.74 * n, 0.55 * n, 0.82 * n, 0.72 * n), fill=col + (255,)); d.rectangle((0.86 * n, 0.55 * n, 0.94 * n, 0.66 * n), fill=col + (255,))
    return im.resize((size, size), Image.LANCZOS)
def shield_icon(size, col):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0.5 * n, 0.04 * n), (0.9 * n, 0.18 * n), (0.86 * n, 0.55 * n), (0.5 * n, 0.96 * n), (0.14 * n, 0.55 * n), (0.1 * n, 0.18 * n)], fill=col + (255,))
    d.line([(0.32 * n, 0.5 * n), (0.45 * n, 0.63 * n), (0.7 * n, 0.36 * n)], fill=(255, 255, 255, 255), width=int(0.08 * n), joint='curve')
    return im.resize((size, size), Image.LANCZOS)
def make_bgt():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b); rng = random.Random(7)
    for _ in range(22):
        x, y = rng.randrange(40, W - 40), rng.randrange(150, H - 150)
        if rng.random() < 0.5:
            ic = lock_icon(rng.randrange(70, 120), GRIDC).rotate(rng.randrange(-20, 20), expand=True, resample=Image.BICUBIC)
            ic.putalpha(ic.getchannel('A').point(lambda v: int(v * 0.28))); b.alpha_composite(ic, (x, y))
        else:
            for k in range(4): d.ellipse((x + k * 34, y, x + k * 34 + 18, y + 18), fill=GRIDC + (35,))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-380, 1250, 620, 2250), fill=230); gd.ellipse((W - 420, -300, W + 320, 480), fill=210)
    blob = Image.new('RGBA', (W, H), COR + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12)))
    b.alpha_composite(blob); return b
BGV = make_bgt()
def chip(txt, col, fg=WHT, size=36):
    tx = text_img(txt, 700, size, fg); c = rrect(tx.width + 50, tx.height + 34, (tx.height + 34) // 2, col); c.alpha_composite(tx, (25, 17)); return shadowed(c, 38, 6, 25)
def fade(im, q):
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * q))); return im
def xmark(size=60, col=RED):
    S = 4; n = 60 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, n - 1, n - 1), fill=col + (255,))
    d.line([(19 * S, 19 * S), (41 * S, 41 * S)], fill=WHT + (255,), width=7 * S); d.line([(41 * S, 19 * S), (19 * S, 41 * S)], fill=WHT + (255,), width=7 * S); return im.resize((size, size), Image.LANCZOS)
def arrow_down(col, h=90):
    im = Image.new('RGBA', (60, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((30, 6, 30, h - 30), fill=col + (255,), width=9); d.polygon([(30, h), (8, h - 34), (52, h - 34)], fill=col + (255,)); return im
def arrow_left(col, w=110):
    im = Image.new('RGBA', (w, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((w - 6, 30, 34, 30), fill=col + (255,), width=9); d.polygon([(0, 30), (34, 8), (34, 52)], fill=col + (255,)); return im

# ---- s1: login card, password guessed
def login_card(t, t_open, w=760):
    c = rrect(w, 470, 36, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    tt = text_img('تسجيل الدخول', 800, 44, NAV); c.alpha_composite(tt, ((w - tt.width) // 2, 30))
    for k, (lab, val) in enumerate((('اسم المستخدم', 'fahad_2026'), ('كلمة المرور', '••••••••'))):
        y = 120 + k * 130; lt = text_img(lab, 700, 30, GRY); c.alpha_composite(lt, (w - 50 - lt.width, y))
        d.rounded_rectangle((50, y + 44, w - 50, y + 114), 18, fill=SOFT + (255,), outline=LINE + (255,), width=2)
        vt = text_img(val, 700, 36, INK, rtl=False); c.alpha_composite(vt, (80, y + 79 - vt.height // 2))
    o = smooth(prog(t, t_open, t_open + 0.6)); col = RED if o > 0.5 else GRN
    btn = rrect(w - 100, 70, 35, col); bt = text_img('تم الدخول!' if o > 0.5 else 'دخول', 800, 36, WHT); btn.alpha_composite(bt, ((w - 100 - bt.width) // 2, (70 - bt.height) // 2 - 2))
    c.alpha_composite(btn, (50, 380)); return shadowed(c, 36, 8, 30)
H1a = text_img('كلمة المرور لحالها…', 900, 100, INK); H1b = text_img('ما تكفي!', 900, 120, COR)
def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    put(fr, H1a, W / 2, 265); appear(fr, H1b, W / 2, 400, t, 0.5, 0.6)
    t_open = D * 0.5
    a = smooth(prog(t, 0.3, 0.8)); put(fr, login_card(t, t_open), W / 2, 830, a, 1, 20 * (1 - a))
    k = smooth(prog(t, D * 0.28, D * 0.48))
    if k > 0 and t < t_open + 0.4:
        put(fr, key_icon(150, RED), W / 2 + 520 - 330 * k, 1150 - 160 * k, k * (1 - smooth(prog(t, t_open, t_open + 0.4))))
        appear(fr, chip('أحد عرفها', RED, size=38), W / 2 + 280, 1290, t, D * 0.3, 0.4, t_out=t_open + 0.3)
    o = smooth(prog(t, t_open, t_open + 0.6))
    if o > 0: put(fr, lock_icon(170, RED, o), W / 2, 1160, o, 0.9 + 0.1 * o)
    appear(fr, chip('الحل: التحقق بخطوتين', NAV, size=46), W / 2, 1360, t, D * 0.82, 0.5, kind='pop')
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

# ---- s2: two steps
def step_card(n, title, sub, icon, col, w=420, h=380):
    c = rrect(w, h, 34, WHT, 255, outline=col + (255,), ow=4)
    b = rrect(70, 70, 35, col); bt = text_img(str(n), 800, 38, WHT, rtl=False); b.alpha_composite(bt, ((70 - bt.width) // 2, (70 - bt.height) // 2 - 3)); c.alpha_composite(b, (w - 94, 24))
    c.alpha_composite(icon, ((w - icon.width) // 2, 90))
    a = text_img(title, 800, 40, INK); c.alpha_composite(a, ((w - a.width) // 2, 250)); s = text_img(sub, 600, 30, GRY); c.alpha_composite(s, ((w - s.width) // 2, 310))
    return shadowed(c, 34, 8, 30)
def phone_code(code_n):
    c = rrect(140, 150, 22, NAV); scr = rrect(116, 110, 14, WHT); c.alpha_composite(scr, (12, 12))
    code = '482913'[:code_n]; ct = text_img(code[:3] + ' ' + code[3:], 800, 26, COR, rtl=False) if code else None
    if ct: c.alpha_composite(ct, ((140 - ct.width) // 2, 50))
    return c
ST1 = step_card(1, 'كلمة المرور', 'شي تعرفه', key_icon(140, NAV), NAV)
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('الفكرة', NAV), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('قفلين بدل قفل واحد', 900, 88, INK), W / 2, 390, t, 0.3, 0.6)
    a = smooth(prog(t, D * 0.1, D * 0.1 + 0.5)); put(fr, ST1, W / 2 + 240, 740, a, 1, 20 * (1 - a))
    if a > 0.9: put(fr, check(70), W / 2 + 70, 580, smooth(prog(t, D * 0.18, D * 0.18 + 0.3)))
    put(fr, arrow_left(COR), W / 2, 740, smooth(prog(t, D * 0.24, D * 0.24 + 0.4)))
    b = smooth(prog(t, D * 0.26, D * 0.26 + 0.5))
    if b > 0:
        st2 = step_card(2, 'رمز التحقق', 'يوصلك أنت بس', phone_code(int(clamp((t - D * 0.3) / 1.2) * 6)), COR)
        put(fr, st2, W / 2 - 240, 740, b, 1, 20 * (1 - b))
    # attacker blocked
    e = smooth(prog(t, D * 0.55, D * 0.55 + 0.6))
    if e > 0:
        box = rrect(900, 260, 36, (254, 242, 242), 255, outline=RED + (255,), ow=3)
        box.alpha_composite(key_icon(120, RED), (900 - 160, 70)); box.alpha_composite(shield_icon(130, GRN), (40, 64))
        l1 = text_img('حتى لو عرف كلمة مرورك', 800, 42, INK); l2 = text_img('ما يقدر يدخل!', 900, 52, RED)
        box.alpha_composite(l1, ((900 - l1.width) // 2, 60)); box.alpha_composite(l2, ((900 - l2.width) // 2, 140))
        put(fr, shadowed(box, 36, 8, 30), W / 2, 1200, e, 0.95 + 0.05 * e)
        if t > D * 0.72: put(fr, xmark(80), W / 2 + 330, 1090, smooth(prog(t, D * 0.72, D * 0.72 + 0.3)))
    stripl(fr, t); trans(fr, t, D); return fr

# ---- s3: whatsapp steps + PIN
PATH = ['الإعدادات', 'الحساب', 'التحقق بخطوتين', 'تشغيل']
def path_row(i, active, done, w=700):
    col = COR if active else (GRN if done else WHT)
    c = rrect(w, 104, 30, col if (active or done) else WHT, 255, outline=(LINE if not (active or done) else col) + (255,), ow=3)
    n = rrect(64, 64, 32, WHT if (active or done) else NAV); nt = text_img(str(i + 1), 800, 34, (col if (active or done) else WHT), rtl=False); n.alpha_composite(nt, ((64 - nt.width) // 2, (64 - nt.height) // 2 - 3))
    c.alpha_composite(n, (w - 84, 20)); tt = text_img(PATH[i], 800, 44, WHT if (active or done) else INK); c.alpha_composite(tt, (w - 110 - tt.width, (104 - tt.height) // 2 - 2))
    if done: c.alpha_composite(check(54, WHT), (30, 25)) if False else c.alpha_composite(check(54, (255, 255, 255)) if False else check(54), (30, 25))
    return shadowed(c, 30, 6, 25)
def pin_boxes(n, w=720):
    c = Image.new('RGBA', (w, 120), (0, 0, 0, 0))
    for k in range(6):
        x = w - (k + 1) * 118; b = rrect(100, 110, 22, WHT, 255, outline=(COR if k == n else LINE) + (255,), ow=4); d = ImageDraw.Draw(b)
        if k < n: d.ellipse((34, 39, 66, 71), fill=NAV + (255,))
        c.alpha_composite(b, (x + 9, 5))
    return c
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('في واتساب', GRN), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('فعّله الحين', 900, 92, INK), W / 2, 390, t, 0.3, 0.6)
    T = [D * 0.08, D * 0.18, D * 0.28, D * 0.4]
    for i in range(4):
        a = smooth(prog(t, T[i], T[i] + 0.4))
        if a <= 0: continue
        active = T[i] <= t < (T[i + 1] if i < 3 else D * 0.52); done = t >= (T[i + 1] if i < 3 else D * 0.52)
        put(fr, path_row(i, active, done), W / 2 - 60, 560 + i * 130, a, 1, 0, ) if True else None
    side_photo(fr, t, 760, 1.2, x=W - 100)
    p = smooth(prog(t, D * 0.52, D * 0.52 + 0.5))
    if p > 0:
        appear(fr, text_img('رمز من 6 أرقام تتذكره', 800, 48, NAV), W / 2, 1120, t, D * 0.52, 0.5)
        put(fr, pin_boxes(int(clamp((t - D * 0.56) / 1.4) * 6)), W / 2, 1240, p)
    appear(fr, chip('وأضف إيميلك للاسترجاع', NAV, size=42), W / 2, 1440, t, D * 0.78, 0.5, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr

# ---- s4: other accounts + authenticator
def toggle(on):
    c = rrect(130, 70, 35, GRN if on > 0.5 else (200, 200, 205)); d = ImageDraw.Draw(c); x = 8 + 60 * on
    d.ellipse((x, 8, x + 54, 62), fill=(255, 255, 255, 255)); return c
ACC = [('الإيميل', '@'), ('حسابات التواصل', '#'), ('حساباتك المهمة', '!')]
def acc_row(i, on, w=820):
    c = rrect(w, 120, 30, WHT, 255, outline=LINE + (255,), ow=3)
    ic = rrect(76, 76, 22, NAV); it = text_img(ACC[i][1], 800, 40, WHT, rtl=False); ic.alpha_composite(it, ((76 - it.width) // 2, (76 - it.height) // 2 - 3)); c.alpha_composite(ic, (w - 100, 22))
    tt = text_img(ACC[i][0], 800, 44, INK); c.alpha_composite(tt, (w - 130 - tt.width, (120 - tt.height) // 2 - 2)); c.alpha_composite(toggle(on), (36, 25))
    return shadowed(c, 30, 6, 25)
def cmp_card(t, t0, w=900):
    c = rrect(w, 330, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    q1 = smooth(prog(t, t0, t0 + 0.4)); q2 = smooth(prog(t, t0 + 0.6, t0 + 1.0))
    l = rrect(380, 250, 26, (243, 244, 246)); lt = text_img('رسالة الجوال', 800, 38, GRY); l.alpha_composite(lt, ((380 - lt.width) // 2, 150))
    bub = rrect(150, 90, 24, (156, 163, 175)); d2 = ImageDraw.Draw(bub)
    for k in range(3): d2.ellipse((30 + k * 36, 36, 48 + k * 36, 54), fill=(255, 255, 255, 255))
    l.alpha_composite(bub, (115, 40))
    r = rrect(380, 250, 26, (220, 252, 231), 255, outline=GRN + (255,), ow=4); rt = text_img('تطبيق المصادقة', 800, 38, GRN); r.alpha_composite(rt, ((380 - rt.width) // 2, 150))
    r.alpha_composite(shield_icon(110, GRN), (135, 30))
    c.alpha_composite(fade(r, q2), (w - 40 - 380, 40)); c.alpha_composite(fade(l, q1), (40, 40))
    if q2 > 0:
        bd = rrect(130, 56, 28, GRN); bt = text_img('أأمن', 800, 32, WHT); bd.alpha_composite(bt, ((130 - bt.width) // 2, (56 - bt.height) // 2 - 2)); c.alpha_composite(fade(bd, q2), (w - 40 - 380 + 125, 12))
    return shadowed(c, 34, 8, 30)
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('ولا توقف عند واتساب', AMB, INK), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('فعّله في كل مكان', 900, 88, INK), W / 2, 390, t, 0.3, 0.6)
    for i in range(3):
        t0 = D * 0.1 + i * D * 0.1; a = smooth(prog(t, t0, t0 + 0.4))
        if a > 0: put(fr, acc_row(i, smooth(prog(t, t0 + 0.5, t0 + 0.8))), W / 2, 560 + i * 145, a, 1, 18 * (1 - a))
    a = smooth(prog(t, D * 0.5, D * 0.5 + 0.5))
    if a > 0: put(fr, cmp_card(t, D * 0.52), W / 2, 1180, a, 0.95 + 0.05 * a)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- s5: golden rule
def code_card(w=880):
    c = rrect(w, 300, 40, NAV); c.alpha_composite(lock_icon(150, AMB, 0, AMB), (w - 200, 70))
    a = text_img('رمز التحقق', 800, 46, (253, 230, 138)); b = text_img('لا تعطيه لأحد أبدًا', 900, 64, WHT)
    c.alpha_composite(a, (w - 230 - a.width, 70)); c.alpha_composite(b, (w - 230 - b.width, 150)); return shadowed(c, 40, 8, 30)
CODE = code_card()
def fake_msg():
    c = rrect(700, 120, 30, WHT, 255, outline=LINE + (255,), ow=3); t1 = text_img('أنا من البنك… أرسل لي الرمز', 700, 38, INK)
    c.alpha_composite(t1, (700 - 36 - t1.width, (120 - t1.height) // 2 - 2)); return shadowed(c, 30, 6, 25)
FAKE = fake_msg()
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('القاعدة الذهبية', AMB, INK), W / 2, 265, t, 0.15, 0.5)
    a = smooth(prog(t, 0.4, 0.9)); put(fr, CODE, W / 2, 520, a, 0.95 + 0.05 * a)
    f = smooth(prog(t, D * 0.25, D * 0.25 + 0.5))
    if f > 0:
        put(fr, FAKE, W / 2 - 40, 790, f, 1, 18 * (1 - f))
        x = smooth(prog(t, D * 0.38, D * 0.38 + 0.3))
        if x > 0:
            d = ImageDraw.Draw(fr); L = 360 * x; d.line((W / 2 - 40 + 330, 790, W / 2 - 40 + 330 - 1.8 * L, 790), fill=RED + (230,), width=8)
            put(fr, xmark(90), W / 2 + 350, 790, x)
    side_photo(fr, t, 965, 1.0, x=W - 100)
    b = smooth(prog(t, D * 0.6, D * 0.6 + 0.6))
    if b > 0:
        q = rrect(900, 300, 40, COR); qt = text_img('فعّلته؟', 900, 72, WHT); qs = text_img('اكتب تم في التعليقات', 800, 50, (255, 247, 237))
        q.alpha_composite(qt, ((900 - qt.width) // 2, 55)); q.alpha_composite(qs, ((900 - qs.width) // 2, 175))
        put(fr, shadowed(q, 40, 8, 30), W / 2, 1250, b, 0.94 + 0.06 * b)
        put(fr, arrow_down(NAV), W / 2, 1490 + 10 * math.sin(t * 2), b)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('لا توقف هنا!', 900, 110, INK); CT2 = text_img('شاركه مع أهلك وأصحابك', 800, 60, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('احمِ حسابك', 900, 130, INK), W / 2, 290); put(fr, text_img('في دقيقة!', 900, 120, COR), W / 2, 440)
    put(fr, text_img('التحقق بخطوتين… قفل ثاني لحساباتك', 800, 48, NAV), W / 2, 570)
    put(fr, shield_icon(420, NAV), W / 2, 930); put(fr, lock_icon(170, AMB, 0, AMB), W / 2 + 190, 1060)
    put(fr, chip('كلمة المرور', NAV, size=42), W / 2 + 230, 1300); put(fr, text_img('+', 900, 80, COR, rtl=False), W / 2, 1295); put(fr, chip('رمز التحقق', COR, size=42), W / 2 - 230, 1300)
    put(fr, chip('خطوات واتساب داخل المقطع', GRN, size=40), W / 2, 1500)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_cta, 's7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/tf_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_tf.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
