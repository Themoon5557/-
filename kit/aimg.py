import sys, math
# warm cream + navy + orange
PAL = ((250, 245, 236), (234, 108, 30), (22, 36, 71), (20, 28, 52), (110, 104, 96), (236, 226, 210), (246, 238, 224), (214, 196, 170))
HTAG = 'AI IMAGE'; FIRST = 'g1'; OUT = 'gscenes'; CTA_T = [0.6, 3.2, 4.6]
exec(open('/home/claude/work/base.py').read())
TAG = 'ولّد صورة بوصف عربي'; BLU = (37, 99, 235); GRN = (22, 150, 100); RED = (220, 38, 38); PUR = (124, 58, 237); TEA = (13, 148, 136)
def make_bgg():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for y in range(30, H, 90):
        for x in range(30 + (45 if (y // 90) % 2 else 0), W, 90): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=GRIDC + (110,))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-400, 1250, 500, 2150), fill=255); gd.ellipse((W - 380, -260, W + 360, 480), fill=220)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12))); b.alpha_composite(bl); return b
BGV = make_bgg()
def fade(im, q):
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * q))); return im
def chip(txt, col, fg=WHT, size=40):
    tx = text_img(txt, 800, size, fg); c = rrect(tx.width + 56, tx.height + 34, (tx.height + 34) // 2, col); c.alpha_composite(tx, (28, 17)); return shadowed(c, 38, 6, 25)
# ---------- the "generated" water-cycle illustration, painted progressively
def watercycle(w, h, p=1.0, sky=(214, 236, 250), sea=(56, 140, 214), plain=False, t=0):
    S = 2; im = Image.new('RGBA', (w * S, h * S), sky + (255,)); d = ImageDraw.Draw(im); W2, H2 = w * S, h * S
    def st(a, b): return smooth(clamp((p - a) / (b - a)))
    if plain:
        d.rectangle((0, H2 * .62, W2, H2), fill=(150, 160, 170, 255)); d.ellipse((W2 * .1, H2 * .15, W2 * .35, H2 * .32), fill=(200, 200, 205, 255))
        d.polygon([(W2 * .55, H2 * .62), (W2 * .75, H2 * .3), (W2 * .95, H2 * .62)], fill=(130, 130, 135, 255))
        return im.resize((w, h), Image.LANCZOS)
    a = st(0, .2)
    if a > 0: d.rectangle((0, H2 * .66, W2 * .55, H2), fill=sea + (int(255 * a),))
    a = st(.1, .3)
    if a > 0:
        d.polygon([(W2 * .45, H2 * .72), (W2 * .72, H2 * .28), (W2 * 1.05, H2 * .72)], fill=(120, 150, 100, int(255 * a)))
        d.polygon([(W2 * .66, H2 * .38), (W2 * .72, H2 * .28), (W2 * .78, H2 * .38)], fill=(255, 255, 255, int(255 * a)))
        d.rectangle((W2 * .5, H2 * .72, W2, H2), fill=(140, 180, 90, int(255 * a)))
    a = st(.2, .4)
    if a > 0:
        cx, cy, r = W2 * .16, H2 * .17, W2 * .08
        for k in range(10):
            an = k * math.pi / 5 + t * .3; d.line((cx + r * 1.25 * math.cos(an), cy + r * 1.25 * math.sin(an), cx + r * 1.6 * math.cos(an), cy + r * 1.6 * math.sin(an)), fill=(250, 176, 40, int(255 * a)), width=int(W2 * .012))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(252, 190, 50, int(255 * a)))
    a = st(.35, .55)
    if a > 0:
        for cx in (W2 * .52, W2 * .74):
            cy = H2 * .14 + 6 * S * math.sin(t + cx)
            for dx, dy, rr in ((-.07, .02, .06), (0, -.02, .075), (.07, .02, .06)):
                d.ellipse((cx + W2 * dx - W2 * rr, cy + H2 * dy - W2 * rr * .8, cx + W2 * dx + W2 * rr, cy + H2 * dy + W2 * rr * .8), fill=(255, 255, 255, int(255 * a)))
    a = st(.5, .7)
    if a > 0:
        for k in range(9):
            x = W2 * (.68 + (k % 5) * .03); y0 = H2 * (.24 + ((t * .6 + k * .37) % 1) * .1)
            d.line((x, y0, x - W2 * .008, y0 + H2 * .035), fill=(60, 130, 220, int(255 * a)), width=int(W2 * .007))
    a = st(.65, .9)
    if a > 0:
        col = (234, 108, 30, int(255 * a)); wd = int(W2 * .012)
        d.arc((W2 * .18, H2 * .2, W2 * .5, H2 * .62), 200, 330, fill=col, width=wd)  # evaporation
        d.polygon([(W2 * .43, H2 * .25), (W2 * .47, H2 * .29), (W2 * .41, H2 * .31)], fill=col)
        d.arc((W2 * .5, H2 * .05, W2 * .8, H2 * .3), 200, 340, fill=col, width=wd)
        d.arc((W2 * .4, H2 * .55, W2 * .9, H2 * .95), 20, 150, fill=col, width=wd)
        d.polygon([(W2 * .48, H2 * .83), (W2 * .52, H2 * .79), (W2 * .53, H2 * .86)], fill=col)
    return im.resize((w, h), Image.LANCZOS)
def frame(img, label=None):
    c = rrect(img.width + 40, img.height + 40 + (70 if label else 0), 34, WHT, 255, outline=LINE + (255,), ow=3)
    m = Image.new('L', img.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, img.width - 1, img.height - 1), 22, fill=255); c.paste(img, (20, 20), m)
    if label: tx = text_img(label, 800, 36, GRY); c.alpha_composite(tx, ((c.width - tx.width) // 2, img.height + 34))
    return shadowed(c)
def chatbox(txt, n, w=960, size=40):
    s = txt[:n].strip()
    while True:
        try: p = para_img(s if s else 'ا', 600, size, INK, w - 170); break
        except IndexError: s = s[:-1]
    h = max(140, p.height + 56); box = rrect(w, h, 36, WHT, 255, outline=COR + (170,), ow=3); d = ImageDraw.Draw(box)
    if s: box.alpha_composite(p, (w - 40 - p.width, (h - p.height) // 2))
    d.ellipse((28, h // 2 - 36, 100, h // 2 + 36), fill=COR + (255,)); d.polygon([(54, h // 2 - 15), (54, h // 2 + 15), (82, h // 2)], fill=(255, 255, 255, 255))
    return shadowed(box)
def sparkle(fr, x, y, t, a=1.0, col=COR):
    for k in range(3):
        ph = t * 2 + k * 2.1; s = 14 + 8 * math.sin(ph); xx = x + 60 * math.cos(k * 2.1); yy = y + 50 * math.sin(k * 2.1)
        ImageDraw.Draw(fr).polygon([(xx, yy - s), (xx + s * .3, yy - s * .3), (xx + s, yy), (xx + s * .3, yy + s * .3), (xx, yy + s), (xx - s * .3, yy + s * .3), (xx - s, yy), (xx - s * .3, yy - s * .3)], fill=col + (int(220 * a),))
# ---- g1 hook
P1 = 'رسمة تشرح دورة الماء…'
def s_g1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('تبي صورة لدرسك؟', 900, 104, INK), W / 2, 290, t, 0.3, 0.7)
    appear(fr, text_img('اكتب وصفها بالعربي… وهو يرسمها!', 800, 54, COR), W / 2, 410, t, D * 0.35, 0.7)
    n = int(clamp((t - 0.9) / 1.6) * len(P1)); put(fr, chatbox(P1, n, 900), W / 2, 600, smooth(prog(t, 0.6, 1.1)))
    p = smooth(prog(t, D * 0.45, D * 0.92)); a = smooth(prog(t, D * 0.42, D * 0.42 + 0.5))
    if a > 0:
        put(fr, frame(watercycle(820, 720, p, t=t)), W / 2, 1180, a, 0.94 + 0.06 * a)
        if p < 1: sparkle(fr, W / 2 + 300, 860, t, a)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
# ---- g2 before / after
def s_g2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('الفرق كله في الوصف', 900, 84, INK), W / 2, 280, t, 0.2, 0.7)
    a = smooth(prog(t, 0.4, 1.0))
    if a > 0:
        put(fr, chip('«ارسم دورة الماء»', GRY, size=38), W / 2 + 250, 450, a)
        put(fr, frame(watercycle(380, 470, plain=True), 'صورة عادية'), W / 2 + 250, 800, a)
    b = smooth(prog(t, D * 0.5, D * 0.5 + 0.7))
    if b > 0:
        put(fr, chip('وصف بالتفصيل', COR, size=38), W / 2 - 250, 450, b)
        put(fr, frame(watercycle(380, 470, smooth(prog(t, D * 0.5, D * 0.85)), t=t), 'زي ما تبي بالضبط'), W / 2 - 250, 800, b)
        put(fr, check(80, GRN), W / 2 - 250 + 170, 590, smooth(prog(t, D * 0.85, D * 0.85 + 0.4)))
    c = smooth(prog(t, D * 0.3, D * 0.3 + 0.5))
    if c > 0:
        q = rrect(860, 190, 40, NAV); qt = text_img('وصف قصير = نتيجة عادية', 800, 48, WHT); q.alpha_composite(qt, ((860 - qt.width) // 2, 30))
        q2 = text_img('وصف مفصّل = نتيجة مبهرة', 800, 48, (253, 186, 116)); q.alpha_composite(fade(q2, smooth(prog(t, D * 0.6, D * 0.6 + 0.5))), ((860 - q2.width) // 2, 100))
        put(fr, shadowed(q), W / 2, 1300, c)
    side_photo(fr, t, 1530, 1.2)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- g3 the 4-part formula
F4 = [('الموضوع', BLU), ('التفاصيل', GRN), ('الأسلوب', PUR), ('المقاس', COR)]
def s_g3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('السر في 4 أشياء', 900, 100, INK), W / 2, 300, t, 0.1, 0.6)
    for i, (s, c) in enumerate(F4):
        t0 = 0.45 + i * D * 0.17; q = smooth(prog(t, t0, t0 + 0.45))
        if q <= 0: continue
        y = 600 + i * 230; card = rrect(820, 180, 90, WHT, 255, outline=c + (255,), ow=5)
        nb = rrect(130, 130, 65, c); nt = text_img(str(i + 1), 900, 70, WHT, rtl=False); nb.alpha_composite(nt, ((130 - nt.width) // 2, (130 - nt.height) // 2 - 4)); card.alpha_composite(nb, (820 - 25 - 130, 25))
        tx = text_img(s, 900, 66, INK); card.alpha_composite(tx, (820 - 190 - tx.width, (180 - tx.height) // 2))
        put(fr, shadowed(card, 90), W / 2 + (1 - q) * (240 if i % 2 else -240), y, q)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- g4 full example typed with colour-coded parts
SEGS = [('رسمة توضيحية لدورة الماء لطلاب الابتدائي، ', BLU), ('فيها أسهم واضحة، ', GRN), ('بأسلوب كرتوني ملوّن وخلفية بيضاء، ', PUR), ('بمقاس طولي', COR)]
FULL = ''.join(s for s, _ in SEGS)
def s_g4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('مثال جاهز للنسخ', NAV), W / 2, 250, t, 0.15, 0.5)
    tt = (t - 0.5) / (D * 0.62); n = int(clamp(tt) * len(FULL))
    put(fr, chatbox(FULL, n, 980, 42), W / 2, 470, smooth(prog(t, 0.3, 0.8)))
    acc = 0
    for i, (s, c) in enumerate(SEGS):
        acc += len(s); q = smooth(clamp((n - acc + 2) / 6))
        if q > 0: put(fr, chip(F4[i][0], c, size=32), W / 2 + 330 - i * 220, 690, q, 0.8 + 0.2 * back(q))
    p = smooth(prog(t, D * 0.55, D * 0.95)); a = smooth(prog(t, D * 0.5, D * 0.5 + 0.5))
    if a > 0:
        put(fr, frame(watercycle(560, 860, p, sky=(255, 255, 255), t=t)), W / 2, 1270, a, 0.94 + 0.06 * a)
        if p < 1: sparkle(fr, W / 2 + 230, 900, t, a)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- g5 edit by chatting + tools
def s_g5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('ما عجبتك؟ عدّلها بكلمة', 900, 78, INK), W / 2, 280, t, 0.2, 0.7)
    ch = smooth(prog(t, D * 0.25, D * 0.25 + 0.9)); sky = tuple(int(255 + (v - 255) * ch) for v in (190, 220, 255))
    put(fr, frame(watercycle(520, 560, 1.0, sky=sky, t=t)), W / 2 - 180, 760, smooth(prog(t, 0.3, 0.8)))
    for i, (s, t0) in enumerate([('غيّر الألوان', D * 0.12), ('خلّ الخلفية زرقا', D * 0.22)]):
        q = smooth(prog(t, t0, t0 + 0.5))
        if q > 0: put(fr, bubble(s, COR, WHT), W / 2 + 320, 590 + i * 140, q, 0.85 + 0.15 * back(q))
    b = smooth(prog(t, D * 0.5, D * 0.5 + 0.6))
    if b > 0:
        appear(fr, text_img('جرّبها في', 800, 54, NAV), W / 2, 1150, t, D * 0.5, 0.5)
        put(fr, tile('G', BLU, 'GEMINI'), W / 2 + 190, 1360, b); put(fr, tile('C', (16, 163, 127), 'CHATGPT'), W / 2 - 190, 1360, smooth(prog(t, D * 0.6, D * 0.6 + 0.6)))
    appear(fr, chip('فيها استخدام مجاني محدود', GRN, size=36), W / 2, 1600, t, D * 0.75, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- g6 tip: text inside images
def s_g6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('نصيحة', (245, 158, 11), INK), W / 2, 260, t, 0.15, 0.5)
    appear(fr, text_img('الكتابة داخل الصورة', 900, 80, INK), W / 2, 380, t, 0.3, 0.6)
    appear(fr, text_img('أحيانًا تطلع غلط', 800, 56, RED), W / 2, 480, t, 0.6, 0.6)
    a = smooth(prog(t, 0.5, 1.0)); img = watercycle(420, 380, 1.0, sky=(255, 255, 255), t=t); d = ImageDraw.Draw(img)
    if t < D * 0.3:
        for k in range(3): d.rounded_rectangle((60 + k * 120, 300, 150 + k * 120, 340), 8, fill=(80, 80, 80, 255))
        gl = text_img('دوره المأا', 700, 30, WHT); img.alpha_composite(gl, (140, 30))
    else:
        q = smooth(prog(t, D * 0.3, D * 0.3 + 0.6)); tl = rrect(300, 56, 28, NAV, int(255 * q)); tx = text_img('دورة الماء', 800, 32, WHT); tl.alpha_composite(fade(tx, q), ((300 - tx.width) // 2, 8)); img.alpha_composite(tl, (60, 18))
    put(fr, frame(img), W / 2, 800, a)
    if D * 0.15 < t < D * 0.3 + 0.3: put(fr, chip('✗ نص مشوّه', RED, size=34) if False else bubble('نص مشوّه', RED, WHT), W / 2 + 300, 620, smooth(prog(t, D * 0.15, D * 0.15 + 0.4)))
    appear(fr, bubble('أضف العناوين بنفسك', GRN, WHT), W / 2 - 280, 1010, t, D * 0.32, 0.5)
    b = smooth(prog(t, D * 0.55, D * 0.55 + 0.6))
    if b > 0:
        q = rrect(900, 290, 40, NAV); qt = text_img('وش الصورة اللي بتسويها؟', 900, 58, WHT); qs = text_img('اكتب وصفها في التعليقات', 700, 44, (253, 186, 116))
        q.alpha_composite(qt, ((900 - qt.width) // 2, 60)); q.alpha_composite(qs, ((900 - qs.width) // 2, 168)); put(fr, shadowed(q, 40, 8, 30), W / 2, 1320, b, 0.94 + 0.06 * b)
    side_photo(fr, t, 760, 1.0, x=W - 95)
    stripl(fr, t); trans(fr, t, D); return fr
CT1 = text_img('معلومة تستاهل تنتشر!', 900, 92, INK); CT2 = text_img('شارك المقطع مع زملائك', 800, 60, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('اكتب بالعربي…', 900, 116, INK), W / 2, 290); put(fr, text_img('والذكاء الاصطناعي يرسم!', 900, 78, COR), W / 2, 430)
    put(fr, chatbox('رسمة توضيحية لدورة الماء بأسلوب كرتوني…', 99, 900), W / 2, 610)
    put(fr, frame(watercycle(820, 760, 1.0, t=1.0)), W / 2, 1200); sparkle(fr, W / 2 + 330, 860, 0.7)
    put(fr, chip('الوصف الصح = صورة مبهرة', NAV, size=42), W / 2, 1650)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'g1': s_g1, 'g2': s_g2, 'g3': s_g3, 'g4': s_g4, 'g5': s_g5, 'g6': s_g6, 'g7': s_cta, 'g8': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/g_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_g.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
