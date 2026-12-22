import sys, math, json
# lavender + violet + deep indigo + amber — "floating slide decks" background
PAL = ((244, 241, 252), (109, 40, 217), (30, 27, 75), (24, 22, 48), (98, 94, 120), (221, 214, 243), (236, 232, 250), (167, 150, 220))
HTAG = 'AI SKILL'; FIRST = 'none'; OUT = 'tsscenes'; CTA_T = [1.0, 2.4, 3.8]
exec(open('/home/claude/work/base.py').read())
TAG = 'عرض في دقيقة'
AMB = (245, 158, 11); RED = (220, 38, 38); GRN = (22, 150, 100); TEA = (13, 148, 136)

def make_bg8():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    # faint floating slide outlines
    for (x, y, w, h, r) in ((150, 560, 220, 130, -8), (930, 860, 200, 118, 7), (130, 1500, 210, 124, 6), (920, 330, 180, 106, -5), (900, 1640, 230, 136, -9), (560, 1180, 160, 94, 4)):
        s = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
        sd.rounded_rectangle((4, 4, w, h), 14, outline=GRIDC + (70,), width=4)
        sd.line((22, 30, w * 0.6, 30), fill=GRIDC + (70,), width=6)
        for k in range(3): sd.line((22, 58 + k * 20, w * 0.75 - k * 20, 58 + k * 20), fill=GRIDC + (50,), width=4)
        s = s.rotate(r, expand=True, resample=Image.BICUBIC); b.alpha_composite(s, (x - s.width // 2, y - s.height // 2))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-380, 1250, 620, 2250), fill=230); gd.ellipse((W - 420, -300, W + 320, 480), fill=210)
    blob = Image.new('RGBA', (W, H), COR + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12)))
    b.alpha_composite(blob); return b
BGV = make_bg8()

def chip(txt, col, fg=WHT, size=36):
    tx = text_img(txt, 700, size, fg); c = rrect(tx.width + 50, tx.height + 34, (tx.height + 34) // 2, col); c.alpha_composite(tx, (25, 17)); return shadowed(c, 38, 6, 25)
def fade(im, q):
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * q))); return im
def img_icon(w, h, col=None):
    col = col or COR; S = 3; im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), 10 * S, fill=SOFT + (255,), outline=col + (255,), width=3 * S)
    d.ellipse((w * S * 0.62, h * S * 0.18, w * S * 0.8, h * S * 0.18 + w * S * 0.18), fill=AMB + (255,))
    d.polygon([(w * S * 0.08, h * S * 0.88), (w * S * 0.38, h * S * 0.38), (w * S * 0.6, h * S * 0.88)], fill=col + (200,))
    d.polygon([(w * S * 0.42, h * S * 0.88), (w * S * 0.66, h * S * 0.55), (w * S * 0.92, h * S * 0.88)], fill=col + (130,))
    return im.resize((w, h), Image.LANCZOS)

# blank slide (before)
def blank_slide(t, w=760, h=440):
    c = rrect(w, h, 30, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    for x in range(60, w - 60, 28): d.line((x, 90, x + 14, 90), fill=GRIDC + (200,), width=3); d.line((x, 200, x + 14, 200), fill=GRIDC + (200,), width=3)
    for y in range(90, 200, 28): d.line((60, y, 60, y + 14), fill=GRIDC + (200,), width=3); d.line((w - 60, y, w - 60, y + 14), fill=GRIDC + (200,), width=3)
    ph = text_img('اضغط لإضافة عنوان', 700, 40, GRY); c.alpha_composite(ph, ((w - ph.width) // 2, 120))
    if int(t * 2) % 2 == 0: d.rectangle((w // 2 + ph.width // 2 + 10, 118, w // 2 + ph.width // 2 + 15, 172), fill=INK + (255,))
    for k in range(3): d.rounded_rectangle((90, 260 + k * 50, w - 90 - k * 120, 276 + k * 50), 8, fill=SOFT + (255,))
    return shadowed(c, 30, 8, 30)
TITLES = ['دورة الماء', 'التبخّر', 'التكاثف', 'الهطول', 'أمثلة من حياتنا', 'سؤال للنقاش']
def mini_slide(i, w=280, h=168, col=None):
    col = col or COR; c = rrect(w, h, 18, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rectangle((0, 0, 10, h), fill=col + (255,)); d.rounded_rectangle((0, 0, 18, h), 18, fill=col + (255,))
    n = text_img(str(i + 1), 800, 24, GRY, rtl=False); c.alpha_composite(n, (30, 12))
    tt = text_img(TITLES[i], 800, 30, INK); c.alpha_composite(tt, (w - 22 - tt.width, 18))
    for k in range(3):
        y = 76 + k * 26; d.ellipse((w - 34, y - 5, w - 24, y + 5), fill=col + (255,)); d.rounded_rectangle((110, y - 5, w - 44, y + 5), 5, fill=SOFT + (255,))
    c.alpha_composite(img_icon(70, 54, col), (26, 66 + 26))
    return shadowed(c, 18, 6, 25)
MINIS = [mini_slide(i) for i in range(6)]
def grid(fr, t, t0, cy, step=0.28):
    for i, m in enumerate(MINIS):
        r, cc = divmod(i, 2); x = W / 2 + (155 if cc == 0 else -155); y = cy + (r - 1) * 200
        q = smooth(prog(t, t0 + i * step, t0 + i * step + 0.5))
        if q > 0: put(fr, m, x, y + 6 * math.sin(t * 1.1 + i) , q, 0.85 + 0.15 * q, 30 * (1 - q))
def xmark(size=60, col=RED):
    S = 4; n = 60 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, n - 1, n - 1), fill=col + (255,))
    d.line([(19 * S, 19 * S), (41 * S, 41 * S)], fill=WHT + (255,), width=7 * S); d.line([(41 * S, 19 * S), (19 * S, 41 * S)], fill=WHT + (255,), width=7 * S); return im.resize((size, size), Image.LANCZOS)
H1a = text_img('لا تبدأ عرضك', 900, 112, INK); H1b = text_img('من شريحة فاضية!', 900, 112, COR)
def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    put(fr, H1a, W / 2, 265); put(fr, H1b, W / 2, 400)
    out = smooth(prog(t, D * 0.6, D * 0.6 + 0.5))
    a = smooth(prog(t, 0.2, 0.7)) * (1 - out)
    if a > 0:
        put(fr, blank_slide(t), W / 2, 780 - 60 * out, a, 1 - 0.15 * out)
        q = smooth(prog(t, 1.0, 1.4)) * (1 - out)
        if q > 0: put(fr, xmark(80), W / 2 + 360, 590, q)
    grid(fr, t, D * 0.63, 1020, 0.22)
    appear(fr, chip('المخطط جاهز في دقيقة', NAV, size=40), W / 2, 1520, t, D * 0.88, 0.5)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

def doc_card(w=420):
    c = rrect(w, 300, 26, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    tt = text_img('درس: دورة الماء', 800, 32, NAV); c.alpha_composite(tt, (w - 28 - tt.width, 22))
    for k in range(6): d.rounded_rectangle((28 + (k % 3) * 30, 92 + k * 32, w - 28, 104 + k * 32), 6, fill=SOFT + (255,))
    return shadowed(c, 26, 6, 25)
DOC = doc_card()
def chat_box(prompt, n, w=920, size=40):
    s = prompt[:max(1, n)]
    p = para_img(s, 700, size, INK, w - 200); full = para_img(prompt, 700, size, INK, w - 200)
    h = full.height + 60; c = rrect(w, h, 40, WHT, 255, outline=COR + (255,), ow=4)
    c.alpha_composite(p, (w - 40 - p.width, 30))
    send = rrect(80, 80, 40, COR); ImageDraw.Draw(send).polygon([(26, 20), (26, 60), (58, 40)], fill=WHT + (255,)); c.alpha_composite(send, (24, h - 100))
    return shadowed(c, 40, 8, 30)
def typing(prompt, t, t0, t1): return int(len(prompt) * clamp((t - t0) / max(0.1, t1 - t0)))
P2 = 'حوّل هذا النص إلى عرض من 6 شرائح: لكل شريحة عنوان، و3 نقاط قصيرة، واقتراح صورة'
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('الأمر', NAV), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('الصق النص… واكتب له', 900, 92, INK), W / 2, 390, t, 0.3, 0.6)
    a = smooth(prog(t, 0.4, 0.9)); put(fr, DOC, W / 2 + 190, 660, a, 1, 20 * (1 - a))
    appear(fr, chip('الصق النص', COR), W / 2 - 250, 660, t, 0.8, 0.5)
    t0 = D * 0.22; t1 = D * 0.62
    if t > t0 - 0.3: put(fr, chat_box(P2, typing(P2, t, t0, t1)), W / 2, 1050, smooth(prog(t, t0 - 0.3, t0)))
    for i, (s, col) in enumerate((('عنوان', NAV), ('ثلاث نقاط', COR), ('اقتراح صورة', TEA))):
        appear(fr, chip(s, col, size=38), W / 2 + (1 - i) * 300, 1380, t, D * 0.66 + i * 0.35, 0.5, kind='pop')
    side_photo(fr, t, 1560, 1.5, x=W - 120)
    stripl(fr, t); trans(fr, t, D); return fr

def big_slide(t, t0, D, w=900, h=640, notes=0.0):
    c = rrect(w, h, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((w - 22, 0, w, h), 34, fill=COR + (255,)); d.rectangle((w - 22, 0, w - 10, h), fill=COR + (255,))
    n = pill('الشريحة 2', SOFT, NAV); c.alpha_composite(n, (40, 30))
    # title
    q1 = smooth(prog(t, t0, t0 + 0.5)); tt = text_img('مراحل دورة الماء', 900, 60, INK)
    if q1 > 0:
        if q1 < 1 or t < t0 + 1.4: d.rounded_rectangle((w - 60 - tt.width - 16, 106, w - 44, 106 + tt.height + 10), 14, fill=(253, 230, 138, int(255 * q1 * (1 - smooth(prog(t, t0 + 1.0, t0 + 1.4))))))
        c.alpha_composite(fade(tt, q1), (w - 52 - tt.width, 110))
    # bullets
    for k, s in enumerate(['التبخّر: الشمس تسخّن الماء', 'التكاثف: تتكوّن السحب', 'الهطول: ينزل المطر']):
        q = smooth(prog(t, t0 + D * 0.14 + k * 0.3, t0 + D * 0.14 + k * 0.3 + 0.4))
        if q <= 0: continue
        y = 230 + k * 78; d.ellipse((w - 76, y + 14, w - 56, y + 34), fill=COR + (int(255 * q),))
        tx = text_img(s, 700, 40, INK); c.alpha_composite(fade(tx, q), (w - 96 - tx.width, y))
    # image suggestion
    q3 = smooth(prog(t, t0 + D * 0.32, t0 + D * 0.32 + 0.5))
    if q3 > 0:
        box = rrect(w - 100, 140, 24, (240, 253, 250), 255, outline=TEA + (255,), ow=3)
        box.alpha_composite(img_icon(110, 84, TEA), (w - 100 - 30 - 110, 28))
        a = text_img('اقتراح صورة', 800, 32, TEA); b = text_img('رسم يوضح رحلة الماء', 600, 32, INK)
        box.alpha_composite(a, (w - 100 - 160 - a.width, 26)); box.alpha_composite(b, (w - 100 - 160 - b.width, 78))
        c.alpha_composite(fade(box, q3), (50, h - 180))
    return shadowed(c, 34, 8, 30)
def tabs(fr, t, cy, act=1):
    for i in range(6):
        x = W / 2 + (2.5 - i) * 150; col = COR if i == act else WHT
        tb = rrect(120, 76, 20, col, 255, outline=LINE + (255,), ow=3)
        n = text_img(str(i + 1), 800, 34, WHT if i == act else GRY, rtl=False); tb.alpha_composite(n, ((120 - n.width) // 2, (76 - n.height) // 2 - 3))
        put(fr, shadowed(tb, 20, 4, 18), x, cy, smooth(prog(t, 0.3 + i * 0.08, 0.7 + i * 0.08)))
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('النتيجة', GRN), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('المخطط كامل في ثواني', 900, 92, INK), W / 2, 390, t, 0.3, 0.6)
    tabs(fr, t, 560)
    a = smooth(prog(t, 0.5, 1.0)); put(fr, big_slide(t, D * 0.38, D), W / 2, 1000, a, 0.96 + 0.04 * a, 24 * (1 - a))
    appear(fr, chip('6 شرائح بنفس الترتيب', NAV), W / 2, 1450, t, D * 0.8, 0.5)
    stripl(fr, t); trans(fr, t, D); return fr

def ubub(txt, col=None, size=38, maxw=760):
    col = col or COR; p = para_img(txt, 700, size, WHT, maxw); b = rrect(p.width + 50, p.height + 40, 32, col); b.alpha_composite(p, (25, 20)); return shadowed(b, 32, 6, 25)
def notes_card(p, w=860):
    c = rrect(w, 230, 28, (255, 251, 235), 255, outline=AMB + (255,), ow=3); d = ImageDraw.Draw(c)
    tt = text_img('ملاحظات المتحدث', 800, 34, (180, 110, 0)); c.alpha_composite(tt, (w - 30 - tt.width, 20))
    lines = ['ابدأ بسؤال: وين يروح ماء المطر؟', 'اربط التبخّر بكوب الشاي الحار']
    for k, s in enumerate(lines):
        q = clamp(p * 2 - k)
        if q > 0: tx = text_img(s, 600, 32, INK); c.alpha_composite(fade(tx, q), (w - 30 - tx.width, 86 + k * 62))
    return shadowed(c, 28, 6, 25)
def quiz_slide(w=860):
    c = rrect(w, 190, 28, NAV); q = rrect(110, 110, 55, AMB); qt = text_img('?', 900, 70, NAV, rtl=False); q.alpha_composite(qt, ((110 - qt.width) // 2, (110 - qt.height) // 2 - 4))
    c.alpha_composite(q, (w - 40 - 110, 40)); a = text_img('سؤال تفاعلي', 800, 34, AMB); b = text_img('أي مرحلة تشوفها كل يوم؟', 700, 40, WHT)
    c.alpha_composite(a, (w - 175 - a.width, 36)); c.alpha_composite(b, (w - 175 - b.width, 98)); return shadowed(c, 28, 8, 30)
QZ = quiz_slide()
def laptop(w=300):
    S = 3; h = int(w * 0.66); im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((w * S * 0.1, 0, w * S * 0.9, h * S * 0.78), 14 * S, fill=NAV + (255,)); d.rounded_rectangle((w * S * 0.14, h * S * 0.06, w * S * 0.86, h * S * 0.72), 6 * S, fill=WHT + (255,))
    for k in range(3): d.rounded_rectangle((w * S * 0.2 + k * w * S * 0.22, h * S * 0.2, w * S * 0.38 + k * w * S * 0.22, h * S * 0.58), 4 * S, fill=SOFT + (255,), outline=COR + (255,), width=2 * S)
    d.rounded_rectangle((0, h * S * 0.8, w * S, h * S * 0.92), 8 * S, fill=GRY + (255,)); return im.resize((w, h), Image.LANCZOS)
LAP = laptop(); CLIP_MINI = MINIS[0]
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('تبيه أقوى؟', AMB, INK), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('أضف عليه', 900, 96, INK), W / 2, 390, t, 0.3, 0.6)
    a = smooth(prog(t, D * 0.17, D * 0.17 + 0.5)); put(fr, ubub('أضف ملاحظات المتحدث تحت كل شريحة'), W / 2 + 40, 560, a, 1, 18 * (1 - a))
    b = smooth(prog(t, D * 0.24, D * 0.24 + 0.5))
    if b > 0: put(fr, notes_card(clamp((t - D * 0.26) / 1.4)), W / 2, 790, b, 0.95 + 0.05 * b)
    c = smooth(prog(t, D * 0.6, D * 0.6 + 0.5)); put(fr, ubub('وسؤال تفاعلي في النهاية', NAV), W / 2 + 120, 1010, c, 1, 18 * (1 - c))
    e = smooth(prog(t, D * 0.65, D * 0.65 + 0.5))
    if e > 0: put(fr, QZ, W / 2, 1200, e, 0.95 + 0.05 * e)
    f = smooth(prog(t, D * 0.76, D * 0.76 + 0.5))
    if f > 0:
        put(fr, LAP, W / 2 - 240, 1520, f)
        mv = smooth(prog(t, D * 0.8, D * 0.94)); put(fr, CLIP_MINI, W / 2 + 260 - 500 * mv, 1500 - 20 * math.sin(math.pi * mv), f * (1 - 0.6 * smooth(prog(t, D * 0.93, D * 0.98))), 1 - 0.45 * mv)
        appear(fr, text_img('انسخه لبرنامج العروض', 800, 44, COR), W / 2 + 180, 1660, t, D * 0.78, 0.5)
    stripl(fr, t); trans(fr, t, D); return fr

CHK_L = ['المعلومات صحيحة', 'أمثلة من واقعك', 'مناسب لجمهورك']
def checklist(t, t0, w=820):
    c = rrect(w, 330, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    for i, s in enumerate(CHK_L):
        y = 40 + i * 96; tx = text_img(s, 800, 46, INK); c.alpha_composite(tx, (w - 140 - tx.width, y + 6))
        d.rounded_rectangle((w - 110, y + 6, w - 50, y + 66), 14, outline=GRY + (255,), width=4)
        q = smooth(prog(t, t0 + i * 0.6, t0 + i * 0.6 + 0.35))
        if q > 0: c.alpha_composite(fade(check(64), q), (w - 112, y + 4))
    return shadowed(c, 34, 8, 30)
def arrow_down(col, h=90):
    im = Image.new('RGBA', (60, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((30, 6, 30, h - 30), fill=col + (255,), width=9); d.polygon([(30, h), (8, h - 34), (52, h - 34)], fill=col + (255,)); return im
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('نصيحة', AMB, INK), W / 2, 265, t, 0.15, 0.5)
    appear(fr, text_img('راجع… وحط لمستك', 900, 96, INK), W / 2, 395, t, 0.3, 0.6)
    a = smooth(prog(t, 0.5, 1.0)); put(fr, checklist(t, D * 0.15, 780), W / 2 - 70, 700, a, 1, 24 * (1 - a))
    side_photo(fr, t, 700, 1.0, x=W - 95)
    b = smooth(prog(t, D * 0.66, D * 0.66 + 0.6))
    if b > 0:
        q = rrect(900, 300, 40, NAV); qt = text_img('وش موضوع عرضك الجاي؟', 900, 66, WHT); qs = text_img('اكتبه في التعليقات', 700, 46, AMB)
        q.alpha_composite(qt, ((900 - qt.width) // 2, 60)); q.alpha_composite(qs, ((900 - qs.width) // 2, 170))
        put(fr, shadowed(q, 40, 8, 30), W / 2, 1200, b, 0.94 + 0.06 * b)
        put(fr, arrow_down(COR), W / 2, 1440 + 10 * math.sin(t * 2), b)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('لا توقف هنا!', 900, 110, INK); CT2 = text_img('شاركه مع زملائك', 800, 60, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, H1a, W / 2, 265); put(fr, H1b, W / 2, 400)
    put(fr, text_img('الذكاء الاصطناعي يجهّز لك المخطط في دقيقة', 800, 48, NAV), W / 2, 520)
    grid(fr, 50, 0, 1000)
    put(fr, chip('حوّل أي نص لعرض تقديمي', NAV, size=40), W / 2, 1480)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_cta, 's7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/ts_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_ts.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
