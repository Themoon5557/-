import sys, math
# light sage/olive + gold + deep green ink (islamic, different from yesterday's sand)
PAL = ((238, 243, 232), (176, 132, 36), (36, 74, 52), (26, 46, 34), (96, 112, 98), (208, 222, 200), (228, 236, 220), (150, 176, 140))
HTAG = 'DUA'; FIRST = 'q1'; OUT = 'qscenes'; CTA_T = [0.8, 5.6, 7.4]
exec(open('/home/claude/work/base.py').read())
TAG = 'دُعَاءٌ جَامِعٌ'; GOLD = COR; GOLDL = (247, 236, 200); GREEN = NAV; SKY = (200, 226, 236); ROSE = (205, 92, 70)
def make_bgq():
    b = Image.new('RGBA', (W, H), CRM + (255,)); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # soft eight-point stars lattice
    s = 210
    for gy in range(-1, H // s + 2):
        for gx in range(-1, W // s + 2):
            cx, cy = gx * s + (s // 2 if gy % 2 else 0), gy * s + 40
            pts = []
            for k in range(16):
                r = 46 if k % 2 == 0 else 26; a = k * math.pi / 8
                pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
            d.polygon(pts, outline=GRIDC + (70,))
    b.alpha_composite(ov)
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((W / 2 - 650, 250, W / 2 + 650, 1550), fill=255)
    lay = Image.new('RGBA', (W, H), CRM + (0,)); lay.putalpha(g.filter(ImageFilter.GaussianBlur(220)).point(lambda v: int(v * 0.9))); b.alpha_composite(lay)
    g2 = Image.new('L', (W, H), 0); ImageDraw.Draw(g2).ellipse((W - 500, -300, W + 400, 500), fill=255)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g2.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.16))); b.alpha_composite(bl)
    return b
BGV = make_bgq()
QF = '/home/claude/fonts/sch.ttf'; _qc = {}
def qfont(s):
    if s not in _qc: _qc[s] = ImageFont.truetype(QF, s, layout_engine=RAQM)
    return _qc[s]
def qline(txt, size, color):
    f = qfont(size); d = ImageDraw.Draw(Image.new('L', (1, 1))); bb = d.textbbox((0, 0), txt, font=f, direction='rtl'); pad = 30
    im = Image.new('RGBA', (bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - bb[0], pad - bb[1]), txt, font=f, fill=color, direction='rtl'); return im
def fade(im, q):
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * q))); return im
# ---------- icons (code-drawn)
def sun_ic(n):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = m / 2
    for k in range(12):
        a = k * math.pi / 6; d.line((c + m * 0.3 * math.cos(a), c + m * 0.3 * math.sin(a), c + m * 0.45 * math.cos(a), c + m * 0.45 * math.sin(a)), fill=(240, 170, 40, 255), width=int(m * 0.05))
    d.ellipse((c - m * 0.22, c - m * 0.22, c + m * 0.22, c + m * 0.22), fill=(245, 180, 50, 255)); return im.resize((n, n), Image.LANCZOS)
def gate_ic(n, col=GREEN):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.pieslice((m * 0.18, m * 0.08, m * 0.82, m * 0.62), 180, 360, fill=col + (255,)); d.rectangle((m * 0.18, m * 0.35, m * 0.82, m * 0.92), fill=col + (255,))
    d.pieslice((m * 0.32, m * 0.26, m * 0.68, m * 0.6), 180, 360, fill=GOLDL + (255,)); d.rectangle((m * 0.32, m * 0.43, m * 0.68, m * 0.92), fill=GOLDL + (255,))
    for x in (0.08, 0.92):
        d.ellipse((m * (x - 0.08), m * 0.5, m * (x + 0.08), m * 0.72), fill=(90, 150, 90, 255)); d.rectangle((m * (x - 0.015), m * 0.7, m * (x + 0.015), m * 0.92), fill=(120, 90, 50, 255))
    return im.resize((n, n), Image.LANCZOS)
def pulse_ic(n):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((m * .08, m * .14, m * .52, m * .58), fill=ROSE + (255,)); d.ellipse((m * .48, m * .14, m * .92, m * .58), fill=ROSE + (255,)); d.polygon([(m * .1, m * .45), (m * .9, m * .45), (m * .5, m * .9)], fill=ROSE + (255,))
    d.line([(m * .18, m * .45), (m * .36, m * .45), (m * .44, m * .28), (m * .54, m * .62), (m * .62, m * .45), (m * .82, m * .45)], fill=(255, 255, 255, 255), width=int(m * .06), joint='curve'); return im.resize((n, n), Image.LANCZOS)
def wheat_ic(n):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im); col = (200, 150, 40, 255)
    for dx in (-0.16, 0, 0.16):
        x = m * (0.5 + dx); d.line((x, m * 0.92, x, m * 0.3), fill=(150, 120, 40, 255), width=int(m * .035))
        for k in range(4):
            y = m * (0.3 + k * 0.12)
            d.ellipse((x - m * .1, y - m * .04, x, y + m * .05), fill=col); d.ellipse((x, y - m * .04, x + m * .1, y + m * .05), fill=col)
        d.ellipse((x - m * .04, m * .16, x + m * .04, m * .3), fill=col)
    return im.resize((n, n), Image.LANCZOS)
def book_ic(n, col=(52, 120, 170)):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(m * .5, m * .3), (m * .9, m * .2), (m * .9, m * .78), (m * .5, m * .88)], fill=col + (255,)); d.polygon([(m * .5, m * .3), (m * .1, m * .2), (m * .1, m * .78), (m * .5, m * .88)], fill=tuple(min(255, c + 40) for c in col) + (255,))
    for k in range(3):
        y = m * (0.38 + k * 0.12); d.line((m * .18, y - m * .02, m * .42, y + m * .03), fill=(255, 255, 255, 230), width=int(m * .025)); d.line((m * .58, y + m * .03, m * .82, y - m * .02), fill=(255, 255, 255, 230), width=int(m * .025))
    return im.resize((n, n), Image.LANCZOS)
def hands_ic(n, col=GREEN):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for sg in (-1, 1):
        cx = m * (0.5 + sg * 0.17)
        d.rounded_rectangle((cx - m * .13, m * .22, cx + m * .13, m * .72), int(m * .12), fill=col + (255,))
        d.polygon([(cx - m * .13, m * .6), (cx + m * .13, m * .6), (cx + sg * m * .02, m * .92)], fill=col + (255,))
    d.ellipse((m * .44, m * .04, m * .56, m * .16), fill=GOLD + (255,)); return im.resize((n, n), Image.LANCZOS)
def shield_ic(n, col=(52, 120, 170)):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(m * .5, m * .06), (m * .88, m * .2), (m * .82, m * .6), (m * .5, m * .94), (m * .18, m * .6), (m * .12, m * .2)], fill=col + (255,))
    d.line([(m * .32, m * .5), (m * .46, m * .64), (m * .7, m * .36)], fill=(255, 255, 255, 255), width=int(m * .08), joint='curve'); return im.resize((n, n), Image.LANCZOS)
def scroll_ic(n):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((m * .2, m * .12, m * .8, m * .88), int(m * .06), fill=(255, 250, 235, 255), outline=GOLD + (255,), width=int(m * .04))
    for k in range(4): d.line((m * .32, m * (.28 + k * .13), m * .68, m * (.28 + k * .13)), fill=GRY + (255,), width=int(m * .03))
    d.ellipse((m * .52, m * .6, m * .9, m * .98), fill=(22, 150, 100, 255)); d.line([(m * .6, m * .79), (m * .68, m * .87), (m * .82, m * .7)], fill=(255, 255, 255, 255), width=int(m * .045)); return im.resize((n, n), Image.LANCZOS)
def mat_ic(n):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((m * .22, m * .1, m * .78, m * .92), int(m * .05), fill=GREEN + (255,))
    d.pieslice((m * .3, m * .18, m * .7, m * .58), 180, 360, fill=GOLDL + (255,)); d.rectangle((m * .3, m * .38, m * .7, m * .8), fill=GOLDL + (255,))
    return im.resize((n, n), Image.LANCZOS)
def clock_ic(n):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((m * .08, m * .08, m * .92, m * .92), fill=GOLD + (255,)); d.ellipse((m * .16, m * .16, m * .84, m * .84), fill=(255, 250, 235, 255))
    d.line((m * .5, m * .5, m * .5, m * .26), fill=GREEN + (255,), width=int(m * .06)); d.line((m * .5, m * .5, m * .68, m * .6), fill=GREEN + (255,), width=int(m * .06)); return im.resize((n, n), Image.LANCZOS)
def badge(ic, bg, size=200):
    c = rrect(size, size, size // 2, bg); c.alpha_composite(ic, ((size - ic.width) // 2, (size - ic.height) // 2)); return c
# ---- q1 hook: two worlds join
def s_q1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('دُعَاءٌ قَصِيرٌ', 900, 112, INK), W / 2, 300, t, 0.3, 0.8)
    appear(fr, text_img('جَمَعَ لَكَ خَيْرَ الدُّنْيَا وَالْآخِرَةِ', 800, 58, GOLD), W / 2, 430, t, 0.8, 0.8)
    m = smooth(prog(t, D * 0.55, D * 0.55 + 1.2))
    for k, (ic, lab, bg, x0) in enumerate([(sun_ic(150), 'الدُّنْيَا', SKY, W / 2 + 270), (gate_ic(150), 'الْآخِرَةُ', GOLDL, W / 2 - 270)]):
        a = smooth(prog(t, 0.9 + k * 0.4, 1.6 + k * 0.4))
        if a <= 0: continue
        x = x0 + (W / 2 - x0) * m * 0.55; y = 900 + 8 * math.sin(t * 1.2 + k * 2)
        put(fr, shadowed(badge(ic, bg, 250), 125, 8, 30), x, y, a * (1 - 0.35 * m), 1 - 0.25 * m)
        put(fr, text_img(lab, 800, 56, INK), x, y + 190, a * (1 - m))
    if m > 0:
        ImageDraw.Draw(fr).ellipse((W / 2 - 300 * m, 900 - 300 * m, W / 2 + 300 * m, 900 + 300 * m), outline=GOLD + (int(120 * m),), width=5)
        c = rrect(720, 200, 100, GREEN); tx = text_img('فِي دُعَاءٍ وَاحِدٍ', 900, 66, WHT); c.alpha_composite(tx, ((720 - tx.width) // 2, (200 - tx.height) // 2))
        put(fr, shadowed(c, 100), W / 2, 1330, m, 0.85 + 0.15 * back(m))
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
# ---- q2 the verse
V1 = 'وَمِنۡهُم مَّن يَقُولُ رَبَّنَآ ءَاتِنَا'; V2 = 'فِي ٱلدُّنۡيَا حَسَنَةٗ وَفِي ٱلۡأٓخِرَةِ'; V3 = 'حَسَنَةٗ وَقِنَا عَذَابَ ٱلنَّارِ'
QV = [qline(V1, 78, INK), qline(V2, 78, GOLD), qline(V3, 78, INK)]
REF = pill('سورة البقرة • الآية 201', GREEN)
def archframe(w, h, col, a):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = w / 2
    d.rounded_rectangle((0, r, w, h), 40, fill=WHT + (int(240 * a),)); d.pieslice((0, 0, w, w), 180, 360, fill=WHT + (int(240 * a),))
    d.arc((14, 14, w - 14, w - 14), 180, 360, fill=col + (int(255 * a),), width=6); d.line((14, r, 14, h - 40), fill=col + (int(255 * a),), width=6); d.line((w - 14, r, w - 14, h - 40), fill=col + (int(255 * a),), width=6)
    return im
def s_q2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    a = smooth(prog(t, 0.1, 0.8)); put(fr, archframe(980, 1180, GOLD, a), W / 2, 960)
    put(fr, fade(sun_ic(70), a), W / 2 + 4 * math.sin(t), 520)
    appear(fr, text_img('ذَكَرَهُ اللَّهُ فِي الْقُرْآنِ', 800, 56, GREEN), W / 2, 260, t, 0.3, 0.7)
    for i, q in enumerate(QV): appear(fr, q, W / 2, 760 + i * 190, t, 0.8 + i * 0.9, 1.0)
    appear(fr, REF, W / 2, 1360, t, 3.4, 0.7)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- q3 hadith
H1 = text_img('كَانَ أَكْثَرُ دُعَاءِ النَّبِيِّ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ', 900, 54, INK)
HQ = [qline('اللَّهُمَّ رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً', 66, GREEN), qline('وَفِي الْآخِرَةِ حَسَنَةً', 66, GOLD), qline('وَقِنَا عَذَابَ النَّارِ', 66, GREEN)]
SRC = pill('البخاري (6389) ومسلم (2690) • صحيح', GREEN)
def s_q3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('عَنْ أَنَسِ بْنِ مَالِكٍ رَضِيَ اللَّهُ عَنْهُ', GOLD, WHT), W / 2, 280, t, 0.2, 0.6)
    appear(fr, H1, W / 2, 420, t, D * 0.15, 0.8)
    g = smooth(prog(t, D * 0.3, D * 0.3 + 0.7))
    if g > 0:
        c = rrect(1000, 640, 50, GOLDL, int(255 * g), outline=GOLD + (int(255 * g),), ow=5); put(fr, shadowed(c), W / 2, 900)
        for i, q in enumerate(HQ): appear(fr, q, W / 2, 720 + i * 180, t, D * 0.32 + i * 0.35, 0.8)
    appear(fr, SRC, W / 2, 1340, t, D * 0.7, 0.6)
    side_photo(fr, t, 1520, D * 0.5, x=W - 110)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- q4 good of dunya: 2x2 tiles
DUN = [('الْعَافِيَةُ', pulse_ic, (252, 228, 222)), ('الرِّزْقُ الْوَاسِعُ', wheat_ic, (250, 240, 210)), ('الْعِلْمُ النَّافِعُ', book_ic, (222, 236, 246)), ('الْعَمَلُ الصَّالِحُ', hands_ic, (226, 238, 222))]
def dtile(i):
    lab, ic, bg = DUN[i]; c = rrect(460, 380, 40, WHT, 255, outline=LINE + (255,), ow=3)
    b = badge(ic(130), bg, 190); c.alpha_composite(b, ((460 - 190) // 2, 40)); tx = text_img(lab, 800, 48, INK); c.alpha_composite(tx, ((460 - tx.width) // 2, 260)); return shadowed(c)
DT = [dtile(i) for i in range(4)]
def s_q4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('حَسَنَةُ الدُّنْيَا', 900, 100, INK), W / 2, 280, t, 0.2, 0.7)
    appear(fr, text_img('كُلُّ خَيْرٍ تَطْلُبُهُ فِي دُنْيَاكَ', 800, 52, GOLD), W / 2, 400, t, D * 0.12, 0.7)
    for i in range(4):
        t0 = D * (0.4 + i * 0.12); q = smooth(prog(t, t0, t0 + 0.6))
        if q <= 0: continue
        x = W / 2 + (250 if i % 2 == 0 else -250); y = 720 + (i // 2) * 430
        put(fr, DT[i], x, y + (1 - q) * 60 + float_y(t, i) * 0.4, q, 0.85 + 0.15 * back(prog(t, t0, t0 + 0.7)))
    appear(fr, pill('تفسير ابن كثير', GREEN), W / 2, 1420, t, D * 0.2, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- q5 good of akhira: path rising
AKH = [('تَيْسِيرُ الْحِسَابِ', scroll_ic), ('الْأَمْنُ مِنَ الْفَزَعِ الْأَكْبَرِ', shield_ic), ('دُخُولُ الْجَنَّةِ', gate_ic)]
def s_q5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('حَسَنَةُ الْآخِرَةِ', 900, 100, INK), W / 2, 280, t, 0.2, 0.7)
    pts = [(W / 2 + 60, 1300), (W / 2 - 60, 1060), (W / 2 + 60, 820), (W / 2 - 60, 580)]
    dash_path(fr, pts, smooth(prog(t, 0.6, D * 0.55)), GOLD)
    order = [2, 1, 0]  # spoken: جنة, أمن, حساب -> show top first? keep spoken order
    for k, i in enumerate([2, 1, 0]):
        t0 = D * (0.12 + k * 0.17); q = smooth(prog(t, t0, t0 + 0.6))
        if q <= 0: continue
        lab, ic = AKH[i]; x, y = pts[i + 1]
        c = rrect(860, 190, 95, WHT, 255, outline=(GOLD if i == 2 else LINE) + (255,), ow=4); b = badge(ic(120), GOLDL if i == 2 else (230, 238, 226), 150)
        c.alpha_composite(b, (860 - 20 - 150, 20)); tx = text_img(lab, 800, 50, INK); c.alpha_composite(tx, (860 - 200 - tx.width, (190 - tx.height) // 2))
        put(fr, shadowed(c, 95), x, y + float_y(t, k) * 0.4, q, 0.85 + 0.15 * back(prog(t, t0, t0 + 0.7)))
    b = smooth(prog(t, D * 0.72, D * 0.72 + 0.7))
    if b > 0:
        c = rrect(900, 170, 85, GREEN); tx = text_img('وَخُتِمَ بِالنَّجَاةِ مِنَ النَّارِ', 900, 56, WHT); c.alpha_composite(tx, ((900 - tx.width) // 2, (170 - tx.height) // 2)); put(fr, shadowed(c, 85), W / 2, 1530, b, 0.9 + 0.1 * b)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- q6 when to say it
WH = [('فِي آخِرِ صَلَاتِكَ', 'قَبْلَ السَّلَامِ', mat_ic), ('فِي كُلِّ دُعَاءٍ', 'اجْعَلْهُ وِرْدًا ثَابِتًا', hands_ic), ('سَاعَةُ الْإِجَابَةِ', 'الْيَوْمَ جُمُعَةٌ فَلَا تَنْسَهُ', clock_ic)]
def wcard(i, hi):
    a, s, ic = WH[i]; c = rrect(960, 230, 40, GOLDL if hi else WHT, 255, outline=(GOLD if hi else LINE) + (255,), ow=4 if hi else 3)
    c.alpha_composite(badge(ic(120), (230, 238, 226) if not hi else WHT, 170), (960 - 30 - 170, 30))
    x = text_img(a, 900, 58, INK); y = text_img(s, 700, 42, GOLD if hi else GRY); c.alpha_composite(x, (960 - 230 - x.width, 36)); c.alpha_composite(y, (960 - 230 - y.width, 126)); return shadowed(c)
WC = [wcard(0, False), wcard(1, False), wcard(2, True)]
def s_q6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('مَتَى تَقُولُهُ؟', 900, 100, INK), W / 2, 290, t, 0.2, 0.7)
    for i in range(3):
        t0 = D * [0.08, 0.3, 0.55][i]; q = smooth(prog(t, t0, t0 + 0.6))
        if q > 0: put(fr, WC[i], W / 2 + (1 - q) * 220, 620 + i * 290, q, 1 + (0.03 * math.sin(t * 2) if i == 2 and t > t0 + 0.8 else 0))
    stripl(fr, t); trans(fr, t, D); return fr
CT1 = text_img('شَارِكِ الدُّعَاءَ', 900, 104, INK); CT2 = text_img('مَنْ دَلَّ عَلَى خَيْرٍ فَلَهُ مِثْلُ أَجْرِ فَاعِلِهِ', 800, 48, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('دُعَاءٌ وَاحِدٌ', 900, 120, INK), W / 2, 290)
    put(fr, text_img('يَجْمَعُ لَكَ خَيْرَ الدُّنْيَا وَالْآخِرَةِ', 800, 60, GOLD), W / 2, 430)
    put(fr, pill('كَانَ أَكْثَرَ دُعَاءِ النَّبِيِّ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ', GREEN), W / 2, 545)
    put(fr, shadowed(badge(sun_ic(130), SKY, 220), 110), W / 2 + 200, 780); put(fr, shadowed(badge(gate_ic(130), GOLDL, 220), 110), W / 2 - 200, 780)
    c = rrect(1000, 560, 50, GOLDL, 255, outline=GOLD + (255,), ow=5); put(fr, shadowed(c), W / 2, 1270)
    for i, q in enumerate(HQ): put(fr, q, W / 2, 1090 + i * 180)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'q1': s_q1, 'q2': s_q2, 'q3': s_q3, 'q4': s_q4, 'q5': s_q5, 'q6': s_q6, 'q7': s_cta, 'q8': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/q_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_q.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
