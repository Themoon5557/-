import sys, math
# sand + gold, faint islamic star lattice
PAL = ((246, 238, 222), (168, 120, 28), (74, 54, 26), (44, 33, 18), (118, 102, 78), (226, 212, 184), (241, 230, 204), (196, 170, 120))
HTAG = 'REMINDER'; FIRST = 'u1'; OUT = 'uscenes'; CTA_T = [0.6, 5.4, 7.0]
exec(open('/home/claude/work/base.py').read())
TAG = 'وَصِيَّةٌ نَبَوِيَّةٌ'; GOLD = COR; GOLDL = (250, 236, 196)
def make_bgu():
    b = Image.new('RGBA', (W, H), CRM + (255,)); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); s = 180
    for gy in range(-1, H // s + 2):
        for gx in range(-1, W // s + 2):
            cx, cy = gx * s + (s // 2 if gy % 2 else 0), gy * s
            for rot in (0, math.pi / 4):
                pts = [(cx + 62 * math.cos(rot + k * math.pi / 2), cy + 62 * math.sin(rot + k * math.pi / 2)) for k in range(4)]
                d.polygon(pts, outline=GRIDC + (60,))
    b.alpha_composite(ov)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((W / 2 - 700, 300, W / 2 + 700, 1500), fill=255)
    lay = Image.new('RGBA', (W, H), CRM + (0,)); lay.putalpha(g.filter(ImageFilter.GaussianBlur(220)).point(lambda v: int(v * 0.85))); b.alpha_composite(lay)
    g2 = Image.new('L', (W, H), 0); ImageDraw.Draw(g2).ellipse((-300, 1400, 600, 2300), fill=255)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g2.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.14))); b.alpha_composite(bl)
    return b
BGV = make_bgu()
QF = '/home/claude/fonts/sch.ttf'; _qc = {}
def qfont(s):
    if s not in _qc: _qc[s] = ImageFont.truetype(QF, s, layout_engine=RAQM)
    return _qc[s]
def qline(txt, size, color):
    f = qfont(size); d = ImageDraw.Draw(Image.new('L', (1, 1))); bb = d.textbbox((0, 0), txt, font=f, direction='rtl'); pad = 30
    im = Image.new('RGBA', (bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - bb[0], pad - bb[1]), txt, font=f, fill=color, direction='rtl'); return im
def heart(size, col):
    S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.06 * n, 0.12 * n, 0.52 * n, 0.58 * n), fill=col + (255,)); d.ellipse((0.48 * n, 0.12 * n, 0.94 * n, 0.58 * n), fill=col + (255,))
    d.polygon([(0.09 * n, 0.45 * n), (0.91 * n, 0.45 * n), (0.5 * n, 0.92 * n)], fill=col + (255,)); return im.resize((size, size), Image.LANCZOS)
def arch(w, h, col, width=10):
    S = 2; im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = w * S / 2
    d.arc((width, width, w * S - width, w * S - width), 180, 360, fill=col + (255,), width=width * S)
    d.line((width + width * S / 2 - 2, r, width + width * S / 2 - 2, h * S), fill=col + (255,), width=width * S)
    d.line((w * S - width - width * S / 2 + 2, r, w * S - width - width * S / 2 + 2, h * S), fill=col + (255,), width=width * S)
    return im.resize((w, h), Image.LANCZOS)
# ---- s1 hook
def s_u1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وَصِيَّةٌ مِنَ النَّبِيِّ', 900, 96, INK), W / 2, 300, t, 0.3, 0.8)
    appear(fr, text_img('صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ', 700, 50, COR), W / 2, 420, t, 0.6, 0.8)
    a = smooth(prog(t, D * 0.45, D * 0.45 + 0.9))
    if a > 0:
        for k in range(3):
            r = 230 + k * 70 + 20 * math.sin(t * 0.9 + k); al = int(70 * a * (1 - k * 0.3))
            ImageDraw.Draw(fr).ellipse((W / 2 - r, 880 - r, W / 2 + r, 880 + r), outline=GOLD + (al,), width=4)
        put(fr, heart(260, GOLD), W / 2, 880 + 6 * math.sin(t * 1.2), a, 0.85 + 0.15 * back(prog(t, D * 0.45, D * 0.45 + 1)))
    appear(fr, qline('وَاللَّهِ إِنِّي لَأُحِبُّكَ', 104, INK), W / 2, 1290, t, D * 0.55, 0.9)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
# ---- s2 narrative lines building
L2 = ['أَخَذَ رَسُولُ اللَّهِ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ', 'بِيَدِ مُعَاذِ بْنِ جَبَلٍ وَقَالَ', 'يَا مُعَاذُ وَاللَّهِ إِنِّي لَأُحِبُّكَ', 'أُوصِيكَ يَا مُعَاذُ', 'لَا تَدَعَنَّ فِي دُبُرِ كُلِّ صَلَاةٍ تَقُولُ']
Q2 = [qline(s, 60, GOLD if i in (2, 3) else INK) for i, s in enumerate(L2)]
CARD2 = shadowed(rrect(1000, 860, 46, WHT, 255, outline=LINE + (255,), ow=3))
def s_u2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    put(fr, CARD2, W / 2, 860, smooth(prog(t, 0.0, 0.6)))
    put(fr, arch(180, 120, GOLD, 8), W / 2, 500, smooth(prog(t, 0.3, 0.9)))
    T = [0.3, 0.33, 0.6, 0.75]
    for i, q in enumerate(Q2): appear(fr, q, W / 2, 620 + i * 130, t, D * [0.02, 0.15, 0.3, 0.55, 0.7][i], 0.8)
    side_photo(fr, t, 1430, 1.0, x=W - 120)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- s3 the dua
DUA = [qline('اللَّهُمَّ أَعِنِّي', 100, INK), qline('عَلَى ذِكْرِكَ', 92, GOLD), qline('وَشُكْرِكَ', 92, GOLD), qline('وَحُسْنِ عِبَادَتِكَ', 92, GOLD)]
SRC = pill('رواه أبو داود (1522) والنسائي (1303) • صحيح', NAV)
def s_u3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    g = smooth(prog(t, 0, 0.7)); c = rrect(1000, 900, 60, GOLDL, int(255 * g), outline=GOLD + (int(255 * g),), ow=5); put(fr, shadowed(c), W / 2, 830)
    tt = [0.03, 0.2, 0.33, 0.45]
    for i, q in enumerate(DUA):
        t0 = D * tt[i]; a = smooth(prog(t, t0, t0 + 0.7)); y = 520 + i * 185
        if a > 0:
            if i: put(fr, rrect(q.width - 20, 110, 55, WHT, 200), W / 2, y + 6, a)
            put(fr, q, W / 2, y, a, 0.85 + 0.15 * back(prog(t, t0, t0 + 0.8)))
    appear(fr, SRC, W / 2, 1400, t, D * 0.62, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- s4 three meanings with drawn icons
def beads(size, t):
    S = 2; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(24):
        a = k * 2 * math.pi / 24 + t * 0.25; x = n / 2 + n * 0.36 * math.cos(a); y = n / 2 + n * 0.36 * math.sin(a); r = n * 0.055
        d.ellipse((x - r, y - r, x + r, y + r), fill=(GOLD if k % 8 else NAV) + (255,))
    return im.resize((size, size), Image.LANCZOS)
def mat(size):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); a = arch(int(size * 0.6), int(size * 0.75), NAV, 9); im.alpha_composite(a, ((size - a.width) // 2, int(size * 0.1)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((size * 0.12, size * 0.86, size * 0.88, size * 0.93), 6, fill=GOLD + (255,)); return im
ITEMS = [('ذِكْرٌ', 'بِلِسَانِكَ وَقَلْبِكَ', 0.12), ('شُكْرٌ', 'عَلَى نِعَمِهِ', 0.30), ('حُسْنُ عِبَادَةٍ', 'بِإِخْلَاصٍ وَإِتْقَانٍ', 0.45)]
def icard(i, t):
    c = rrect(960, 250, 40, WHT, 255, outline=LINE + (255,), ow=3)
    ic = [beads(170, t), heart(150, GOLD), mat(180)][i]; cir = rrect(200, 200, 100, GOLDL); cir.alpha_composite(ic, ((200 - ic.width) // 2, (200 - ic.height) // 2)); c.alpha_composite(cir, (960 - 230, 25))
    a = text_img(ITEMS[i][0], 900, 66, INK); b = text_img(ITEMS[i][1], 700, 44, GRY); c.alpha_composite(a, (960 - 270 - a.width, 40)); c.alpha_composite(b, (960 - 270 - b.width, 140))
    return shadowed(c)
def s_u4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('ثَلَاثُ كَلِمَاتٍ تَجْمَعُ الْخَيْرَ', 900, 80, INK), W / 2, 290, t, 0.2, 0.8)
    for i in range(3):
        t0 = D * ITEMS[i][2]; a = smooth(prog(t, t0, t0 + 0.6))
        if a > 0: put(fr, icard(i, t), W / 2 + (1 - a) * 200, 600 + i * 300 + float_y(t, i) * 0.5, a)
    b = smooth(prog(t, D * 0.72, D * 0.72 + 0.7))
    if b > 0: put(fr, pill('وَكُلُّهَا تَبْدَأُ بِطَلَبِ الْعَوْنِ مِنَ اللَّهِ', GOLD, WHT), W / 2, 1530, b, 0.9 + 0.1 * b)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- s5 five prayers timeline
PR = ['الْفَجْرُ', 'الظُّهْرُ', 'الْعَصْرُ', 'الْمَغْرِبُ', 'الْعِشَاءُ']
def sun(size, frac):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = size * 0.3
    col = (240, 170, 40) if 0.15 < frac < 0.85 else (90, 90, 140)
    d.ellipse((size / 2 - r, size / 2 - r, size / 2 + r, size / 2 + r), fill=col + (255,))
    if col[0] < 100: d.ellipse((size / 2 - r * 0.4, size / 2 - r * 1.1, size / 2 + r * 1.4, size / 2 + r * 0.7), fill=CRM + (255,))
    return im
def s_u5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('بَعْدَ التَّسْلِيمِ مِنْ كُلِّ صَلَاةٍ', 900, 74, INK), W / 2, 290, t, 0.2, 0.8)
    appear(fr, text_img('قَبْلَ أَنْ تَقُومَ مِنْ مَكَانِكَ', 700, 52, COR), W / 2, 400, t, D * 0.15, 0.7)
    d = ImageDraw.Draw(fr); x0, x1, y = W - 150, 150, 900
    a = smooth(prog(t, D * 0.3, D * 0.3 + 0.6))
    if a > 0:
        d.arc((x1, y - 330, x0, y + 330), 180, 360, fill=LINE + (int(255 * a),), width=6)
    for i, p in enumerate(PR):
        t0 = D * (0.33 + i * 0.07); q = smooth(prog(t, t0, t0 + 0.5))
        if q <= 0: continue
        ang = math.pi * (i + 0.5) / 5; cx = W / 2 + (x0 - x1) / 2 * math.cos(ang); cy = y - 330 * math.sin(ang)
        put(fr, sun(90, (i + 0.5) / 5), cx, cy - 70, q)
        c = rrect(150, 150, 75, WHT, 255, outline=GOLD + (255,), ow=5); c.alpha_composite(check(80, (22, 140, 90)), (35, 35)); put(fr, shadowed(c, 75, 6, 25), cx, cy + 40, q, 0.7 + 0.3 * back(prog(t, t0, t0 + 0.6)))
        put(fr, text_img(p, 800, 40, INK), cx, cy + 160, q)
    b = smooth(prog(t, D * 0.72, D * 0.72 + 0.7))
    if b > 0:
        q = rrect(860, 200, 40, NAV); qt = text_img('خَمْسَ مَرَّاتٍ فِي يَوْمِكَ', 900, 60, WHT); q.alpha_composite(qt, ((860 - qt.width) // 2, (200 - qt.height) // 2)); put(fr, shadowed(q), W / 2, 1450, b, 0.94 + 0.06 * b)
    stripl(fr, t); trans(fr, t, D); return fr
CT1 = text_img('شَارِكِ الْوَصِيَّةَ', 900, 104, INK); CT2 = text_img('وَكُنْ سَبَبًا فِي أَجْرٍ يَدُومُ لَكَ', 800, 56, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('وَصِيَّةٌ مِنَ النَّبِيِّ', 900, 104, INK), W / 2, 280)
    put(fr, text_img('صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ', 700, 50, NAV), W / 2, 395)
    put(fr, text_img('بَدَأَهَا بِـ «وَاللَّهِ إِنِّي لَأُحِبُّكَ»', 800, 54, COR), W / 2, 500)
    put(fr, heart(180, GOLD), W / 2, 730)
    c = rrect(980, 520, 50, GOLDL, 255, outline=GOLD + (255,), ow=5); put(fr, shadowed(c), W / 2, 1180)
    put(fr, DUA[0], W / 2, 1010); put(fr, qline('عَلَى ذِكْرِكَ وَشُكْرِكَ', 84, GOLD), W / 2, 1170); put(fr, qline('وَحُسْنِ عِبَادَتِكَ', 84, GOLD), W / 2, 1320)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'u1': s_u1, 'u2': s_u2, 'u3': s_u3, 'u4': s_u4, 'u5': s_u5, 'u6': s_cta, 'u7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/u_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_u.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
