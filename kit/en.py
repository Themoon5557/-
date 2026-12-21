import sys, math, json
# ice-white + cyan/teal + deep navy + coral — "flight path / envelopes" background
PAL = ((240, 248, 252), (8, 145, 178), (15, 40, 70), (12, 28, 48), (84, 104, 124), (200, 222, 232), (225, 242, 248), (120, 180, 200))
HTAG = 'AI SKILL'; FIRST = 's1'; OUT = 'enscenes'; CTA_T = [1.1, 2.6, 4.0]
exec(open('/home/claude/work/base.py').read())
TAG = 'إيميل بالإنجليزي؟'
AMB = (245, 158, 11); RED = (220, 38, 38); GRN = (22, 150, 100); CORL = (244, 114, 82)

def env_icon(w, h, col, a):
    S = 3; im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), 8 * S, outline=col + (a,), width=3 * S)
    d.line([(4 * S, 6 * S), (w * S / 2, h * S * 0.58), (w * S - 4 * S, 6 * S)], fill=col + (a,), width=3 * S)
    return im.resize((w, h), Image.LANCZOS)
def make_bg7():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    # dotted curved flight paths
    for k in range(4):
        pts = [(x, 300 + k * 420 + 110 * math.sin(x / 260 + k)) for x in range(-40, W + 60, 36)]
        for (x, y) in pts: d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=GRIDC + (60,))
    for (x, y, r) in ((140, 520, -12), (930, 980, 10), (170, 1480, 8), (900, 300, -6), (820, 1650, -10)):
        e = env_icon(90, 62, GRIDC, 70).rotate(r, expand=True, resample=Image.BICUBIC); b.alpha_composite(e, (x - e.width // 2, y - e.height // 2))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-380, 1250, 620, 2250), fill=230); gd.ellipse((W - 420, -300, W + 320, 480), fill=210)
    blob = Image.new('RGBA', (W, H), COR + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12)))
    b.alpha_composite(blob); return b
BGV = make_bg7()

def chip(txt, col, fg=WHT, size=36):
    tx = text_img(txt, 700, size, fg); c = rrect(tx.width + 50, tx.height + 34, (tx.height + 34) // 2, col); c.alpha_composite(tx, (25, 17)); return shadowed(c, 38, 6, 25)
def en_line(s, size=34, col=None, w=700): return text_img(s, w, size, col or INK, rtl=False)

EMAIL = ['Dear Mohamed,', 'Could you kindly submit the', 'quarterly report by Thursday?', 'Please confirm at your', 'earliest convenience.']
def email_card(p=1.0, w=560, title='Inbox', hl=False):
    h = 120 + 56 * len(EMAIL); c = rrect(w, h, 30, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, 70), 30, fill=SOFT + (255,)); d.rectangle((0, 40, w, 70), fill=SOFT + (255,))
    c.alpha_composite(env_icon(46, 32, COR, 255), (24, 19)); c.alpha_composite(en_line(title, 30, NAV, 800), (84, 16))
    for i, s in enumerate(EMAIL):
        q = clamp(p * len(EMAIL) - i)
        if q <= 0: continue
        tx = en_line(s, 30); tx.putalpha(tx.getchannel('A').point(lambda v: int(v * q))); c.alpha_composite(tx, (30, 92 + i * 56))
    return shadowed(c, 30, 8, 30)
def qmark(size=70):
    tx = text_img('?', 900, size, WHT, rtl=False); c = rrect(size + 20, size + 20, (size + 20) // 2, CORL); c.alpha_composite(tx, ((c.width - tx.width) // 2, (c.height - tx.height) // 2 - 4)); return c
QM = qmark()
SUM = ['تسليم التقرير الربعي', 'الموعد: يوم الخميس', 'أكّد الاستلام بالرد']
def sum_card(p=1.0, w=560, title='المطلوب منك'):
    h = 120 + 78 * len(SUM); c = rrect(w, h, 30, WHT, 255, outline=COR + (255,), ow=4)
    tt = text_img(title, 800, 40, COR); c.alpha_composite(tt, (w - 34 - tt.width, 24))
    for i, s in enumerate(SUM):
        q = clamp(p * len(SUM) - i)
        if q <= 0: continue
        n = rrect(52, 52, 26, COR); nt = text_img(str(i + 1), 800, 30, WHT, rtl=False); n.alpha_composite(nt, ((52 - nt.width) // 2, (52 - nt.height) // 2 - 2))
        tx = text_img(s, 700, 34, INK)
        row = Image.new('RGBA', (w - 60, 60), (0, 0, 0, 0)); row.alpha_composite(n, (w - 60 - 52, 4)); row.alpha_composite(tx, (w - 60 - 52 - 18 - tx.width, (60 - tx.height) // 2))
        row.putalpha(row.getchannel('A').point(lambda v: int(v * q))); c.alpha_composite(row, (30, 100 + i * 78))
    return shadowed(c, 30, 8, 30)
def arrow_l(col, w=120):
    im = Image.new('RGBA', (w, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((w - 10, 30, 30, 30), fill=col + (255,), width=10); d.polygon([(0, 30), (36, 6), (36, 54)], fill=col + (255,)); return im
def arrow_d(col, h=110):
    im = Image.new('RGBA', (60, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((30, 6, 30, h - 34), fill=col + (255,), width=10); d.polygon([(30, h), (6, h - 38), (54, h - 38)], fill=col + (255,)); return im
ARD = arrow_d(COR)

def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('جاك إيميل بالإنجليزي؟', 900, 96, INK), W / 2, 280, t, 0.2, 0.6)
    a = smooth(prog(t, 0.4, 1.0))
    put(fr, email_card(clamp((t - 0.6) / 1.2)), W / 2, 700, a, 1, 24 * (1 - a))
    for i, (dx, dy, ph) in enumerate(((330, -180, 0), (-330, -60, 1.7), (300, 180, 3.1))):
        q = smooth(prog(t, 1.3 + i * 0.3, 1.8 + i * 0.3)) * (1 - smooth(prog(t, D * 0.5, D * 0.5 + 0.4)))
        if q > 0: put(fr, QM, W / 2 + dx, 700 + dy + 8 * math.sin(t * 1.4 + ph), q)
    b = smooth(prog(t, D * 0.5, D * 0.5 + 0.5))
    if b > 0: put(fr, ARD, W / 2, 1065, b)
    c = smooth(prog(t, D * 0.55, D * 0.55 + 0.6))
    if c > 0: put(fr, sum_card(clamp((t - D * 0.6) / 1.2)), W / 2, 1360, c, 0.94 + 0.06 * c)
    appear(fr, chip('3 خطوات وترد بثقة', NAV), W / 2, 1655, t, D * 0.72, 0.5)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

def chat_box(prompt, n, w=900, size=40):
    s = prompt[:max(1, n)]
    p = para_img(s, 700, size, INK, w - 200); full = para_img(prompt, 700, size, INK, w - 200)
    h = full.height + 60; c = rrect(w, h, 40, WHT, 255, outline=COR + (255,), ow=4)
    c.alpha_composite(p, (w - 40 - p.width, 30))
    send = rrect(80, 80, 40, COR); ImageDraw.Draw(send).polygon([(26, 20), (26, 60), (58, 40)], fill=WHT + (255,)); c.alpha_composite(send, (24, h - 100 if h > 120 else (h - 80) // 2))
    return shadowed(c, 40, 8, 30)
def typing(prompt, t, t0, t1): return int(len(prompt) * clamp((t - t0) / max(0.1, t1 - t0)))

SM_EMAIL = email_card(1.0, 460, 'Paste')
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('الخطوة 1', NAV), W / 2, 270, t, 0.15, 0.5)
    appear(fr, text_img('ترجم ولخّص', 900, 104, INK), W / 2, 400, t, 0.3, 0.6)
    a = smooth(prog(t, 0.5, 1.0))
    sm = SM_EMAIL; sm = sm.resize((int(sm.width * 0.72), int(sm.height * 0.72)), Image.LANCZOS)
    put(fr, sm, W / 2 - 220, 650, a, 1, 20 * (1 - a))
    appear(fr, chip('الصق الإيميل', COR), W / 2 + 250, 650, t, 0.8, 0.5)
    P = 'ترجمه بالعربي، ولخّص لي وش المطلوب مني في 3 نقاط'
    t0 = D * 0.25; t1 = D * 0.58
    if t > t0 - 0.3: put(fr, chat_box(P, typing(P, t, t0, t1)), W / 2, 1010, smooth(prog(t, t0 - 0.3, t0)))
    c = smooth(prog(t, t1 + 0.2, t1 + 0.7))
    if c > 0: put(fr, sum_card(clamp((t - t1 - 0.3) / 1.4), 700), W / 2, 1420, c, 0.95 + 0.05 * c)
    stripl(fr, t); trans(fr, t, D); return fr

def ubub(txt, col=None, size=38, maxw=760):
    col = col or COR; p = para_img(txt, 700, size, WHT, maxw); b = rrect(p.width + 50, p.height + 40, 32, col); b.alpha_composite(p, (25, 20)); return shadowed(b, 32, 6, 25)
REPLY = ['Dear Mr. Khalid,', 'Thank you for your email.', 'I confirm that I will submit', 'the report on Thursday.', 'Best regards,', 'Mohamed']
def reply_card(p, w=760):
    h = 130 + 58 * len(REPLY); c = rrect(w, h, 30, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, 70), 30, fill=(230, 247, 240, 255)); d.rectangle((0, 40, w, 70), fill=(230, 247, 240, 255))
    c.alpha_composite(en_line('Reply', 30, GRN, 800), (30, 16))
    for i, s in enumerate(REPLY):
        q = clamp(p * len(REPLY) - i)
        if q <= 0: continue
        tx = en_line(s, 32, INK, 800 if i in (0, 5) else 600); tx.putalpha(tx.getchannel('A').point(lambda v: int(v * q))); c.alpha_composite(tx, (34, 94 + i * 58))
    return shadowed(c, 30, 8, 30)
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('الخطوة 2', NAV), W / 2, 270, t, 0.15, 0.5)
    appear(fr, text_img('ردّك بالعربي… والرد بالإنجليزي', 900, 74, INK), W / 2, 395, t, 0.3, 0.6)
    a = smooth(prog(t, D * 0.12, D * 0.12 + 0.5)); put(fr, ubub('موافق، وبسلّم التقرير يوم الخميس', NAV), W / 2 + 70, 590, a, 1, 18 * (1 - a))
    b = smooth(prog(t, D * 0.45, D * 0.45 + 0.5)); put(fr, ubub('اكتب الرد بالإنجليزي، رسمي ومختصر'), W / 2 + 40, 760, b, 1, 18 * (1 - b))
    c = smooth(prog(t, D * 0.62, D * 0.62 + 0.6))
    if c > 0: put(fr, reply_card(clamp((t - D * 0.65) / 1.6)), W / 2, 1240, c, 0.95 + 0.05 * c)
    if t > D * 0.65 + 1.8: put(fr, check(64), W / 2 + 360, 950, smooth(prog(t, D * 0.65 + 1.8, D * 0.65 + 2.2)))
    stripl(fr, t); trans(fr, t, D); return fr

def cmp_card(head, col, en, mark_ok):
    w = 900; c = rrect(w, 220, 34, WHT, 255, outline=col + (255,), ow=4)
    hd = text_img(head, 800, 42, col); c.alpha_composite(hd, (w - 40 - hd.width, 26))
    tx = en_line(en, 34, INK, 600); c.alpha_composite(tx, (40, 120))
    mk = check(60, col) if mark_ok else xmark(60, col); c.alpha_composite(mk, (w - 40 - 60, 125))
    return shadowed(c, 34, 8, 30)
def xmark(size=60, col=RED):
    S = 4; n = 60 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, n - 1, n - 1), fill=col + (255,))
    d.line([(19 * S, 19 * S), (41 * S, 41 * S)], fill=WHT + (255,), width=7 * S); d.line([(41 * S, 19 * S), (19 * S, 41 * S)], fill=WHT + (255,), width=7 * S); return im.resize((size, size), Image.LANCZOS)
CMP1 = cmp_card('ترجمة حرفية', RED, 'Your email reached me and I understood it.', False)
CMP2 = cmp_card('أسلوب طبيعي', GRN, 'Thanks for your email. Noted!', True)
VOC = [('submit', 'يسلّم'), ('confirm', 'يؤكّد'), ('regards', 'تحياتي')]
def voc_card(en, ar):
    e = en_line(en, 40, COR, 800); a = text_img(ar, 700, 38, INK); w = max(e.width, a.width) + 70
    c = rrect(w, 150, 30, WHT, 255, outline=LINE + (255,), ow=3); c.alpha_composite(e, ((w - e.width) // 2, 18)); c.alpha_composite(a, ((w - a.width) // 2, 80)); return shadowed(c, 30, 6, 25)
VOCI = [voc_card(*v) for v in VOC]
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('السر هنا', AMB, INK), W / 2, 270, t, 0.15, 0.5)
    appear(fr, text_img('لا تترجم حرفيًا!', 900, 104, INK), W / 2, 400, t, 0.3, 0.6)
    appear(fr, CMP1, W / 2, 640, t, 0.7, 0.6)
    appear(fr, CMP2, W / 2, 900, t, D * 0.25, 0.6)
    appear(fr, text_img('واشرح لي الكلمات الجديدة', 800, 56, COR), W / 2, 1120, t, D * 0.5, 0.5)
    for i, v in enumerate(VOCI):
        p = smooth(prog(t, D * 0.56 + i * 0.35, D * 0.56 + i * 0.35 + 0.5))
        if p > 0: put(fr, v, W / 2 + (1 - i) * 300, 1320 + 6 * math.sin(t * 1.2 + i), p, 0.9 + 0.1 * p)
    appear(fr, chip('ترد… وتتعلم بنفس الوقت', NAV), W / 2, 1560, t, D * 0.78, 0.5)
    stripl(fr, t); trans(fr, t, D); return fr

def lens(size=170):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.06 * n, 0.06 * n, 0.66 * n, 0.66 * n), outline=NAV + (255,), width=int(0.07 * n)); d.ellipse((0.12 * n, 0.12 * n, 0.6 * n, 0.6 * n), fill=(255, 255, 255, 60))
    d.line((0.6 * n, 0.6 * n, 0.92 * n, 0.92 * n), fill=NAV + (255,), width=int(0.11 * n)); return im.resize((size, size), Image.LANCZOS)
LENS = lens()
def lock_icon(size=150, col=None):
    col = col or NAV; S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc((0.28 * n, 0.08 * n, 0.72 * n, 0.56 * n), 180, 360, fill=col + (255,), width=int(0.08 * n)); d.line((0.32 * n, 0.32 * n, 0.32 * n, 0.46 * n), fill=col + (255,), width=int(0.08 * n)); d.line((0.68 * n, 0.32 * n, 0.68 * n, 0.46 * n), fill=col + (255,), width=int(0.08 * n))
    d.rounded_rectangle((0.18 * n, 0.42 * n, 0.82 * n, 0.92 * n), 0.08 * n, fill=col + (255,)); d.ellipse((0.45 * n, 0.58 * n, 0.55 * n, 0.68 * n), fill=WHT + (255,)); d.rectangle((0.48 * n, 0.64 * n, 0.52 * n, 0.78 * n), fill=WHT + (255,))
    return im.resize((size, size), Image.LANCZOS)
LOCK = shadowed(lock_icon(), 40, 6, 25)
def review_card(t, t0):
    w = 860; c = rrect(w, 330, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    rows = ['Dear Mr. Khalid,', 'Thursday, 24 Dec', 'Report No. 3']
    for i, s in enumerate(rows):
        y = 50 + i * 92; tx = en_line(s, 44, INK, 700)
        hi = smooth(prog(t, t0 + i * 0.7, t0 + 0.5 + i * 0.7))
        if hi > 0: d.rounded_rectangle((50, y - 2, 50 + int((tx.width + 20) * hi), y + tx.height + 2), 14, fill=(253, 230, 138, 255))
        c.alpha_composite(tx, (60, y))
        if hi >= 1: c.alpha_composite(check(54), (w - 100, y + 4))
    return shadowed(c, 34, 8, 30)
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('نصيحة مهمة', AMB, INK), W / 2, 280, t, 0.15, 0.5)
    appear(fr, text_img('راجع قبل ما ترسل', 900, 100, INK), W / 2, 420, t, 0.3, 0.6)
    a = smooth(prog(t, 0.6, 1.2)); put(fr, review_card(t, D * 0.18), W / 2, 800, a, 1, 24 * (1 - a))
    lx = W / 2 - 250 + 380 * smooth(prog(t, D * 0.2, D * 0.55)); ly = 720 + 160 * smooth(prog(t, D * 0.2, D * 0.55))
    put(fr, LENS, lx, ly + 6 * math.sin(t * 1.2), smooth(prog(t, 1.0, 1.5)) * (1 - smooth(prog(t, D * 0.6, D * 0.68))))
    for i, s in enumerate(['الأسماء', 'التواريخ', 'الأرقام']):
        appear(fr, chip(s, AMB, INK), W / 2 + (1 - i) * 290, 1080, t, D * 0.22 + i * 0.5, 0.5)
    b = smooth(prog(t, D * 0.62, D * 0.62 + 0.6))
    if b > 0:
        put(fr, LOCK, W / 2, 1330, b, 0.9 + 0.1 * b)
        put(fr, text_img('ولا تلصق بيانات سرية', 800, 60, RED), W / 2, 1500, b)
    side_photo(fr, t, 1330, 1.2, x=W - 120)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('خلّ الفايدة توصل!', 900, 104, INK); CT2 = text_img('شاركه مع زملائك في الشغل', 800, 54, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('إيميل بالإنجليزي؟', 900, 118, INK), W / 2, 300)
    put(fr, text_img('الذكاء الاصطناعي يترجم ويرد عنك', 800, 60, COR), W / 2, 440)
    put(fr, email_card(1.0), W / 2, 790); put(fr, QM, W / 2 + 330, 620); put(fr, ARD, W / 2, 1120)
    rc = reply_card(1.0, 700); put(fr, rc.resize((int(rc.width * 0.82), int(rc.height * 0.82)), Image.LANCZOS), W / 2, 1450)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_cta, 's7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/en_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_en.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
