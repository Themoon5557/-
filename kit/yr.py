import sys, math
# dawn sand + gold + night indigo (day/night theme)
PAL = ((251, 245, 236), (184, 134, 40), (34, 46, 92), (28, 30, 48), (112, 104, 98), (234, 222, 202), (246, 238, 225), (214, 192, 150))
HTAG = 'REFLECTION'; FIRST = 'y1'; OUT = 'yscenes'; CTA_T = [0.8, 4.9, 6.6]
exec(open('/home/claude/work/base.py').read())
TAG = 'تَأَمُّلٌ'; GOLD = COR; GOLDL = (248, 236, 204); GREEN = (36, 96, 70); SKY = (205, 226, 240); ROSE = (205, 92, 70)
_ms = open('/home/claude/work/minutes.py').read(); exec(_ms[_ms.index('def zoomed'):_ms.index('# ---------- icons')])
_d = open('/home/claude/work/dunya.py').read(); exec(_d[_d.index('QF = '):_d.index('# ---- q1 hook')]); exec(_d[_d.index('def archframe'):_d.index('def s_q2')])
def make_bgy():
    b = Image.new('RGBA', (W, H), CRM + (255,)); top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(top)
    for y in range(0, 900, 6): d.rectangle((0, y, W, y + 6), fill=(250, 222, 196, int(70 * (1 - y / 900))))
    b.alpha_composite(top); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    rnd = [(83, 260), (980, 520), (160, 1180), (930, 1460), (520, 120), (60, 1650), (1010, 980), (300, 760)]
    for (x, y) in rnd:
        pts = []
        for k in range(8):
            r = 14 if k % 2 == 0 else 5; a = k * math.pi / 4 - math.pi / 2; pts.append((x + r * math.cos(a), y + r * math.sin(a)))
        d.polygon(pts, fill=GRIDC + (120,))
    for y in range(1680, H, 26): d.line((0, y, W, y), fill=GRIDC + (25,))
    b.alpha_composite(ov)
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((W - 520, -320, W + 420, 560), fill=255)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.15))); b.alpha_composite(bl)
    g2 = Image.new('L', (W, H), 0); ImageDraw.Draw(g2).ellipse((-460, 1250, 520, 2150), fill=255)
    bl2 = Image.new('RGBA', (W, H), NAV + (0,)); bl2.putalpha(g2.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.08))); b.alpha_composite(bl2)
    return b
BGV = make_bgy()
def moon_ic(n, col=(246, 232, 190)):
    S = 4; m = n * S; im = Image.new('RGBA', (m, m), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((m * .1, m * .1, m * .9, m * .9), fill=col + (255,)); d.ellipse((m * .32, m * .02, m * 1.08, m * .78), fill=(0, 0, 0, 0))
    return im.resize((n, n), Image.LANCZOS)
def mix(a, b, u): return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))
# ---- y1 hook: a year ring of 12 segments fills
def ring(fr, cx, cy, R, frac, t):
    d = ImageDraw.Draw(fr)
    for k in range(12):
        a0 = -90 + k * 30 + 3; a1 = a0 + 24; on = frac * 12 > k
        col = (GOLD if on else LINE) + (255,)
        d.arc((cx - R, cy - R, cx + R, cy + R), a0, a1, fill=col, width=46)
    if frac > 0:
        a = math.radians(-90 + 360 * min(frac, 1)); x = cx + R * math.cos(a); y = cy + R * math.sin(a)
        d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=NAV + (255,), outline=WHT + (255,), width=6)
def s_y1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('سَنَةٌ كَامِلَةٌ مَضَتْ', 900, 104, INK), W / 2, 300, t, 0.2, 0.6)
    f = smooth(prog(t, 0.4, 2.5)); ring(fr, W / 2, 900, 300, f, t)
    c = smooth(prog(t, 0.6, 1.2)); put(fr, sun_ic(150) if f < 0.5 else moon_ic(150), W / 2, 900 + 6 * math.sin(t * 1.4), c)
    appear(fr, pillc('وَكَأَنَّهَا الْأَمْسُ!', NAV, 70), W / 2, 1400, t, 2.7, 0.5, kind='pop')
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
# ---- y2 the verse
V1 = 'يُقَلِّبُ ٱللَّهُ ٱلَّيۡلَ وَٱلنَّهَارَۚ'; V2 = 'إِنَّ فِي ذَٰلِكَ لَعِبۡرَةٗ'; V3 = 'لِّأُوْلِي ٱلۡأَبۡصَٰرِ'
QV = [qline(V1, 84, INK), qline(V2, 84, GOLD), qline(V3, 84, INK)]
REF = pill('سورة النور • الآية 44', NAV)
def s_y2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    a = smooth(prog(t, 0.1, 0.8)); put(fr, archframe(980, 1160, GOLD, a), W / 2, 980)
    put(fr, fade(sun_ic(74), a), W / 2 + 70, 540 + 4 * math.sin(t)); put(fr, fade(moon_ic(60, (120, 130, 180)), a), W / 2 - 70, 540 - 4 * math.sin(t))
    appear(fr, text_img('قَالَ اللَّهُ تَعَالَى', 800, 60, NAV), W / 2, 270, t, 0.3, 0.6)
    for i, q in enumerate(QV): appear(fr, q, W / 2, 780 + i * 190, t, 1.0 + i * 0.8, 0.9)
    appear(fr, REF, W / 2, 1370, t, 2.0, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- y3 day/night orbit
def skydisc(R, u):
    day, night = (206, 230, 246), (40, 52, 104); col = mix(day, night, u)
    im = Image.new('RGBA', (2 * R, 2 * R), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=col + (255,))
    if u > 0.3:
        for (x, y) in ((0.3, 0.3), (0.7, 0.22), (0.55, 0.42), (0.2, 0.55), (0.82, 0.5)):
            r = 5; d.ellipse((x * 2 * R - r, y * 2 * R - r, x * 2 * R + r, y * 2 * R + r), fill=(255, 255, 255, int(255 * (u - 0.3) / 0.7)))
    d.pieslice((-R * 0.3, R * 1.25, 2.3 * R, 3.2 * R), 180, 360, fill=mix((120, 160, 110), (30, 60, 50), u) + (255,))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255); im.putalpha(Image.composite(im.getchannel('A'), m, m)); return im
SUN = sun_ic(130); MOON = moon_ic(120)
def s_y3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('لَيْلٌ يَذْهَبُ… وَنَهَارٌ يَجِيءُ', 900, 82, INK), W / 2, 290, t, 0.4, 0.6)
    R = 330; cx, cy = W / 2, 860; ph = (t / 7.0) % 1.0; ang = ph * 2 * math.pi
    u = (1 - math.cos(ang)) / 2  # 0 day -> 1 night
    a = smooth(prog(t, 0.2, 0.9)); put(fr, shadowed(skydisc(R, u), R, 10, 30), cx, cy, a)
    ImageDraw.Draw(fr).ellipse((cx - R - 14, cy - R - 14, cx + R + 14, cy + R + 14), outline=GOLD + (int(255 * a),), width=6)
    for k, ic in enumerate((SUN, MOON)):
        th = -math.pi / 2 + ang + k * math.pi; x = cx + (R - 120) * math.cos(th) * 0.9; y = cy - 40 + (R - 120) * math.sin(th) * 0.75
        put(fr, ic, x, y, a)
    appear(fr, text_img('آيَةٌ عَلَى عَظَمَةِ اللَّهِ وَقُدْرَتِهِ', 800, 62, GOLD), W / 2, 1310, t, 3.6, 0.6)
    b = smooth(prog(t, 6.5, 7.2))
    if b > 0:
        c = rrect(960, 190, 95, NAV); tx = text_img('كُلُّ يَوْمٍ يَمْضِي… جُزْءٌ مِنْ عُمُرِكَ', 900, 60, WHT); c.alpha_composite(tx, ((960 - tx.width) // 2, (190 - tx.height) // 2 - 4))
        put(fr, shadowed(c, 95), W / 2, 1520, b, 0.9 + 0.1 * back(b))
    stripl(fr, t); trans(fr, t, D); return fr
# ---- y4 hadith
H1 = text_img('قَالَ النَّبِيُّ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ', 900, 58, INK)
HQ = [qline('لَا تَزُولُ قَدَمَا عَبْدٍ يَوْمَ الْقِيَامَةِ', 70, NAV), qline('حَتَّى يُسْأَلَ عَنْ عُمُرِهِ', 70, GOLD), qline('فِيمَ أَفْنَاهُ', 70, NAV)]
SRC = pill('رواه الترمذي (2417) • وقال: حسن صحيح', GREEN)
def s_y4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('عَنْ أَبِي بَرْزَةَ الْأَسْلَمِيِّ رَضِيَ اللَّهُ عَنْهُ', GOLD, WHT), W / 2, 280, t, 0.2, 0.6)
    appear(fr, H1, W / 2, 420, t, 0.6, 0.7)
    g = smooth(prog(t, 2.6, 3.3))
    if g > 0:
        c = rrect(1000, 660, 50, GOLDL, int(255 * g), outline=GOLD + (int(255 * g),), ow=5); put(fr, shadowed(c), W / 2, 900)
        for i, q in enumerate(HQ): appear(fr, q, W / 2, 720 + i * 185, t, [3.0, 5.6, 7.4][i], 0.8)
    appear(fr, SRC, W / 2, 1340, t, 9.6, 0.6)
    side_photo(fr, t, 1540, 10.5, x=W - 110)
    stripl(fr, t); trans(fr, t, D); return fr
# ---- y5 three actions
AC = [('حَاسِبْ نَفْسَكَ بِهُدُوءٍ', 'مَاذَا قَدَّمْتُ؟ وَمَاذَا فَاتَنِي؟', scroll_ic), ('أَكْثِرْ مِنَ الِاسْتِغْفَارِ', 'وَجَدِّدِ التَّوْبَةَ', hands_ic), ('عَمَلٌ صَالِحٌ صَغِيرٌ', 'وَدَاوِمْ عَلَيْهِ', clock_ic)]
def acard(i):
    a, s, ic = AC[i]; hi = i == 2; c = rrect(960, 230, 40, GOLDL if hi else WHT, 255, outline=(GOLD if hi else LINE) + (255,), ow=4 if hi else 3)
    nb = rrect(70, 70, 35, NAV); tt = text_img(str(i + 1), 800, 40, WHT, rtl=False); nb.alpha_composite(tt, ((70 - tt.width) // 2, (70 - tt.height) // 2 - 3)); c.alpha_composite(nb, (30, 80))
    c.alpha_composite(badge(ic(120), (236, 230, 214) if not hi else WHT, 170), (960 - 30 - 170, 30))
    x = text_img(a, 900, 56, INK); y = text_img(s, 700, 42, GOLD if hi else GRY); c.alpha_composite(x, (960 - 230 - x.width, 38)); c.alpha_composite(y, (960 - 230 - y.width, 128)); return shadowed(c)
ACC = [acard(i) for i in range(3)]
def s_y5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('قَبْلَ أَنْ تَطْوِيَ الصَّفْحَةَ', 900, 86, INK), W / 2, 290, t, 0.3, 0.6)
    for i in range(3):
        t0 = [3.0, 5.7, 8.3][i]; q = smooth(prog(t, t0, t0 + 0.6))
        if q > 0: put(fr, ACC[i], W / 2 + (1 - q) * 220, 620 + i * 300 + float_y(t, i) * 0.3, q)
    stripl(fr, t); trans(fr, t, D); return fr
CT1 = text_img('شَارِكْهَا مَعَ مَنْ تُحِبُّ', 900, 90, INK); CT2 = text_img('فَالدَّالُّ عَلَى الْخَيْرِ كَفَاعِلِهِ', 800, 54, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('سَنَةٌ مَضَتْ…', 900, 130, INK), W / 2, 300)
    put(fr, text_img('فَمَاذَا قَدَّمْتَ فِيهَا؟', 900, 80, GOLD), W / 2, 450)
    put(fr, shadowed(skydisc(250, 0.55), 250, 10, 30), W / 2, 820); ImageDraw.Draw(fr).ellipse((W / 2 - 264, 820 - 264, W / 2 + 264, 820 + 264), outline=GOLD + (255,), width=6)
    put(fr, SUN, W / 2 + 110, 740); put(fr, MOON, W / 2 - 110, 760)
    c = rrect(1000, 520, 50, GOLDL, 255, outline=GOLD + (255,), ow=5); put(fr, shadowed(c), W / 2, 1390)
    for i, q in enumerate(QV): put(fr, q.resize((int(q.width * 0.86), int(q.height * 0.86)), Image.LANCZOS), W / 2, 1230 + i * 160)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'y1': s_y1, 'y2': s_y2, 'y3': s_y3, 'y4': s_y4, 'y5': s_y5, 'y6': s_cta, 'y7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/y_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_y.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
