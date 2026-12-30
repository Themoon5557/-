import sys, math
# warm cream + navy + orange (calendar theme)
PAL = ((251, 246, 238), (234, 88, 12), (30, 41, 82), (24, 24, 40), (110, 104, 98), (236, 226, 210), (248, 238, 224), (214, 180, 140))
HTAG = 'MONTH RECAP'; FIRST = 'p1'; OUT = 'moscenes'; CTA_T = [0.5, 1.7, 2.9]
exec(open('/home/claude/work/base.py').read())
_ms = open('/home/claude/work/minutes.py').read()
exec(_ms[_ms.index('def zoomed'):_ms.index('# ---------- icons')])
TAG = 'ملخص ديسمبر'; GRN = (22, 150, 100); BLU = (37, 99, 235); TEAL = (13, 148, 136); PUR = (124, 58, 237); RED = (220, 38, 38)
CT1 = text_img('أي وحدة استفدت منها؟', 900, 84, INK); CT2 = text_img('اكتب رقمها في التعليقات', 800, 58, COR)

def make_bgcal():
    b = Image.new('RGBA', (W, H), CRM + (255,)); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    cw = 150
    for r in range(14):
        for c in range(8):
            x = c * cw - 40 + (r % 2) * 0; y = 140 + r * cw
            d.rounded_rectangle((x + 10, y + 10, x + cw - 10, y + cw - 10), 22, outline=GRIDC + (60,), width=3)
            if (r * 3 + c * 5) % 11 == 0:
                d.line([(x + 50, y + 78), (x + 68, y + 96), (x + 100, y + 58)], fill=COR + (40,), width=5)
    b.alpha_composite(ov)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-420, 1250, 540, 2200), fill=255); gd.ellipse((W - 440, -300, W + 360, 520), fill=220)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12))); b.alpha_composite(bl)
    return b
BGV = make_bgcal()

def numbadge(n, col, s=120):
    im = rrect(s, s, s // 2, col); t = text_img(str(n), 900, int(s * 0.58), WHT, rtl=False)
    im.alpha_composite(t, ((s - t.width) // 2, (s - t.height) // 2 - 4)); return shadowed(im, s // 2, 6, 30)

# ---------- calendar page
def calpage(p, w=640, h=600):
    c = rrect(w, h, 40, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, 150), 40, fill=COR + (255,)); d.rectangle((0, 100, w, 150), fill=COR + (255,))
    for k in (170, w - 170): d.rounded_rectangle((k - 14, -10, k + 14, 50), 14, fill=NAV + (255,))
    tt = text_img('ديسمبر 2026', 900, 62, WHT); c.alpha_composite(tt, ((w - tt.width) // 2, 75 - tt.height // 2))
    gx, gy, cs = 50, 190, (w - 100) / 7
    n = int(31 * p)
    for i in range(31):
        r, k = divmod(i + 2, 7); x = w - gx - (k + 1) * cs; y = gy + r * 72
        if i < n: d.rounded_rectangle((x + 6, y + 6, x + cs - 6, y + 64), 12, fill=(COR if i == 29 else SOFT) + (255,))
        else: d.rounded_rectangle((x + 6, y + 6, x + cs - 6, y + 64), 12, outline=LINE + (255,), width=2)
    return shadowed(c, 40, 10, 35)
CAL_FULL = calpage(1)

def s_p1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('أهم 3 أدوات', 900, 120, INK), W / 2, 290)
    put(fr, text_img('جربناها معًا هالشهر', 900, 74, COR), W / 2, 420)
    p = clamp((t - 0.05 * D) / (0.45 * D)); put(fr, calpage(p), W / 2, 860 + float_y(t, 0), 1.0)
    for i, col in enumerate((BLU, TEAL, PUR)):
        t0 = (0.42 + 0.1 * i) * D; q = smooth(prog(t, t0, t0 + 0.45))
        put(fr, numbadge(i + 1, col, 130), W / 2 + 300 - i * 300, 1290 + 30 * (1 - q), q, 0.8 + 0.2 * q)
    appear(fr, pillc('لو ما جربتها… فاتك كثير!', NAV, 58), W / 2, 1520, t, 0.75 * D, 0.45, kind='pop')
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

def toolhead(fr, t, D, n, col, title, tiles):
    put(fr, numbadge(n, col, 110), W - 130, 300, smooth(prog(t, 0.02, 0.35)))
    appear(fr, text_img(title, 900, 84, INK), W / 2 - 60, 300, t, 0.05, 0.4)
    for i, (L, c, nm) in enumerate(tiles):
        x = W / 2 + (len(tiles) - 1) * 130 - i * 260
        appear(fr, tile(L, c, nm, 120), x, 540, t, 0.08 * D + i * 0.06 * D, 0.45, kind='pop')

# ---------- p2: chatbots + prompt formula blocks
BLK = [('الدور', BLU, 'أنت معلم خبير'), ('المهمة', COR, 'اكتب خطة درس'), ('التفاصيل', TEAL, 'للصف الخامس'), ('الشكل', PUR, 'في جدول')]
def block(lab, col, ex, w=430, h=200):
    c = rrect(w, h, 36, WHT, 255, outline=col + (255,), ow=5)
    a = text_img(lab, 900, 58, col); b = text_img(ex, 600, 36, GRY)
    c.alpha_composite(a, ((w - a.width) // 2, 36)); c.alpha_composite(b, ((w - b.width) // 2, 122)); return shadowed(c, 36, 8, 28)
BLKS = [block(*b) for b in BLK]
def s_p2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    toolhead(fr, t, D, 1, BLU, 'روبوتات المحادثة', [('C', (16, 163, 127), 'ChatGPT'), ('G', BLU, 'Gemini')])
    appear(fr, text_img('بس اكتب الأمر صح', 800, 60, COR), W / 2, 760, t, 0.26 * D, 0.4)
    for i, b in enumerate(BLKS):
        t0 = (0.36 + 0.09 * i) * D; q = smooth(prog(t, t0, t0 + 0.4))
        x = W / 2 + (235 if i % 2 == 0 else -235); y = 990 + (i // 2) * 240
        put(fr, b, x, y + 40 * (1 - q), q, 0.9 + 0.1 * q)
    appear(fr, pillc('4 كلمات تغيّر النتيجة كلها!', NAV, 54), W / 2, 1560, t, 0.8 * D, 0.4, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- p3: Canva for education — three things built
def doc_slide(w=260, h=200):
    c = rrect(w, h, 24, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((20, 20, w - 20, 70), 12, fill=TEAL + (255,)); d.rounded_rectangle((w - 130, 90, w - 20, h - 20), 12, fill=SOFT + (255,))
    for j in range(3): d.rounded_rectangle((20, 95 + j * 30, w - 150, 110 + j * 30), 7, fill=LINE + (255,))
    return c
def doc_sheet(w=200, h=260):
    c = rrect(w, h, 20, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((20, 20, w - 20, 50), 10, fill=COR + (255,))
    for j in range(5):
        y = 75 + j * 36; d.rounded_rectangle((w - 50, y, w - 22, y + 22), 6, outline=NAV + (255,), width=3); d.rounded_rectangle((22, y + 4, w - 64, y + 18), 7, fill=LINE + (255,))
    return c
def doc_cert(w=270, h=200):
    c = rrect(w, h, 18, (255, 251, 235), 255, outline=(217, 119, 6, 255), ow=6); d = ImageDraw.Draw(c)
    d.rounded_rectangle((50, 40, w - 50, 66), 12, fill=(217, 119, 6, 255)); d.rounded_rectangle((70, 90, w - 70, 106), 8, fill=LINE + (255,)); d.rounded_rectangle((90, 118, w - 90, 132), 7, fill=LINE + (255,))
    d.ellipse((w / 2 - 26, 140, w / 2 + 26, 192), fill=COR + (255,)); return c
def itemcard(img, lab, col, w=300, h=380):
    c = rrect(w, h, 36, WHT, 255, outline=LINE + (255,), ow=3); c.alpha_composite(img, ((w - img.width) // 2, 40))
    tt = text_img(lab, 800, 44, col); c.alpha_composite(tt, ((w - tt.width) // 2, h - 90)); return shadowed(c, 36, 8, 28)
ITEMS = [itemcard(doc_slide(), 'عروض', TEAL), itemcard(doc_sheet(), 'أوراق عمل', COR), itemcard(doc_cert(), 'شهادات', (217, 119, 6))]
def s_p3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    toolhead(fr, t, D, 2, TEAL, 'كانفا للتعليم', [('C', TEAL, 'Canva for Education')])
    appear(fr, pillc('مجانية للمعلم', GRN, 56), W / 2, 790, t, 0.2 * D, 0.4, kind='pop')
    for i, c in enumerate(ITEMS):
        t0 = (0.34 + 0.13 * i) * D; q = smooth(prog(t, t0, t0 + 0.45))
        put(fr, c, W / 2 + 330 - i * 330, 1130 + float_y(t, i) * 0.6 + 50 * (1 - q), q)
        if t > t0 + 0.5: put(fr, check(60, GRN), W / 2 + 330 - i * 330 + 110, 960, smooth(prog(t, t0 + 0.5, t0 + 0.8)))
    appear(fr, text_img('في دقايق!', 900, 72, NAV), W / 2, 1460, t, 0.8 * D, 0.4)
    side_photo(fr, t, 1610, 0.82 * D, 140)
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- p4: Google Lens — phone scans a page
def phone_scan(q, w=420, h=760):
    c = rrect(w, h, 60, NAV); scr = rrect(w - 32, h - 32, 46, (238, 242, 248)); c.alpha_composite(scr, (16, 16)); d = ImageDraw.Draw(c)
    px, py, pw, ph = 70, 140, w - 140, 400
    d.rounded_rectangle((px, py, px + pw, py + ph), 16, fill=WHT + (255,))
    for j in range(8):
        ww = [0.85, 0.7, 0.9, 0.6, 0.8, 0.75, 0.5, 0.65][j]; y = py + 34 + j * 44
        lit = q > (j + 1) / 9
        d.rounded_rectangle((px + pw - 24 - (pw - 48) * ww, y, px + pw - 24, y + 18), 9, fill=(BLU if lit else LINE) + (255 if not lit else 200,))
    k = 26
    for (x, y, sx, sy) in ((px - 14, py - 14, 1, 1), (px + pw + 14, py - 14, -1, 1), (px - 14, py + ph + 14, 1, -1), (px + pw + 14, py + ph + 14, -1, -1)):
        d.line([(x, y + sy * k * 2), (x, y), (x + sx * k * 2, y)], fill=COR + (255,), width=8, joint='curve')
    if 0 < q < 1:
        sy = py + ph * q; d.rectangle((px - 6, sy - 3, px + pw + 6, sy + 3), fill=COR + (220,))
    d.ellipse((w / 2 - 44, h - 150, w / 2 + 44, h - 62), fill=WHT + (255,), outline=COR + (255,), width=8)
    return shadowed(c, 60, 10, 35)
RES = [pillc('انسخ النص', BLU, 50), pillc('ترجمه', PUR, 50)]
def s_p4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    toolhead(fr, t, D, 3, PUR, 'جوجل لنز', [('L', PUR, 'Google Lens')])
    a = smooth(prog(t, 0.15 * D, 0.3 * D)); q = clamp((t - 0.3 * D) / (0.3 * D))
    put(fr, phone_scan(q), W / 2 + 190, 1140 + 40 * (1 - a), a)
    for i, r in enumerate(RES):
        t0 = (0.62 + 0.1 * i) * D; b = smooth(prog(t, t0, t0 + 0.45))
        put(fr, r, W / 2 - 250 - 60 * (1 - b), 1000 + i * 180, b)
        if b > 0.5: put(fr, check(54, GRN), W / 2 - 250 - r.width / 2 - 20, 1000 + i * 180, smooth(prog(t, t0 + 0.3, t0 + 0.6)))
    appear(fr, text_img('من كاميرا جوالك!', 800, 56, NAV), W / 2 - 250, 1400, t, 0.82 * D, 0.4)
    stripl(fr, t); trans(fr, t, D); return fr

# ---------- p5: tip — one tool per week
WEEKS = [('الأسبوع 1', ('C', BLU, 'ChatGPT')), ('الأسبوع 2', ('C', TEAL, 'Canva')), ('الأسبوع 3', ('L', PUR, 'Lens'))]
def weekcol(lab, w=290, h=520):
    c = rrect(w, h, 36, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w, 100), 36, fill=NAV + (255,)); d.rectangle((0, 60, w, 100), fill=NAV + (255,))
    tt = text_img(lab, 800, 40, WHT); c.alpha_composite(tt, ((w - tt.width) // 2, 50 - tt.height // 2))
    for j in range(3): d.rounded_rectangle((40, 360 + j * 42, w - 40, 380 + j * 42), 10, fill=SOFT + (255,))
    return shadowed(c, 36, 8, 28)
WK = [weekcol(w[0]) for w in WEEKS]
def s_p5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحتي', 900, 116, INK), W / 2, 290, t, 0.03, 0.4)
    appear(fr, text_img('لا تجربها كلها مرة وحدة', 800, 62, GRY), W / 2, 410, t, 0.08 * D, 0.4)
    for i, c in enumerate(WK):
        x = W / 2 + 320 - i * 320; a = smooth(prog(t, (0.25 + 0.05 * i) * D, (0.25 + 0.05 * i) * D + 0.4))
        put(fr, c, x, 900, a)
        t0 = (0.42 + 0.1 * i) * D; q = smooth(prog(t, t0, t0 + 0.5))
        if q > 0: put(fr, mono(WEEKS[i][1][0], WEEKS[i][1][1], 130), x, 640 + 240 * q, min(1, q * 2), 0.8 + 0.2 * q)
    appear(fr, pillc('أداة وحدة كل أسبوع', COR, 58), W / 2, 1300, t, 0.62 * D, 0.4, kind='pop')
    appear(fr, text_img('وطبّقها على شغلك الحقيقي', 800, 56, NAV), W / 2, 1450, t, 0.76 * D, 0.4)
    side_photo(fr, t, 1640, 0.8 * D, 140)
    stripl(fr, t); trans(fr, t, D); return fr

def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, text_img('أهم 3 أدوات', 900, 150, INK), W / 2, 330); put(fr, text_img('جربناها في ديسمبر', 900, 76, COR), W / 2, 490)
    put(fr, CAL_FULL.resize((int(CAL_FULL.width * 0.8), int(CAL_FULL.height * 0.8)), Image.LANCZOS).rotate(-4, expand=True, resample=Image.BICUBIC), W / 2, 900)
    for i, (L, c, nm) in enumerate((('C', BLU, 'ChatGPT'), ('C', TEAL, 'Canva'), ('L', PUR, 'Lens'))):
        put(fr, tile(L, c, nm, 130), W / 2 + 320 - i * 320, 1340)
    put(fr, pillc('لو ما جربتها… فاتك كثير!', NAV, 56), W / 2, 1600)
    put(fr, STRIPL, W / 2, 1830); return fr

SC = {'p1': s_p1, 'p2': zoomed(s_p2), 'p3': zoomed(s_p3, 0.02), 'p4': zoomed(s_p4, 0.02), 'p5': zoomed(s_p5), 'p6': s_cta, 'p7': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/mo_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_mo.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D), out=OUT)
