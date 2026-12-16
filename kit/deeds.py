import sys, math
PAL = ((247, 244, 234), (101, 120, 60), (40, 46, 28), (36, 38, 26), (110, 108, 92), (228, 224, 208), (236, 240, 218), (190, 186, 160))
HTAG = 'REMINDER'; FIRST = 'd1'; OUT = 'dscenes'; CTA_T = [0.4, 4.6, 5.9]
exec(open('/home/claude/work/base.py').read())
TAG = 'إسلامي'; GOLD = (191, 144, 30); GRAYB = (170, 165, 150)
QF = '/home/claude/fonts/sch.ttf'; _qc = {}
def qfont(s):
    if s not in _qc: _qc[s] = ImageFont.truetype(QF, s, layout_engine=RAQM)
    return _qc[s]
def qline(txt, size, color):
    f = qfont(size); d = ImageDraw.Draw(Image.new('L', (1, 1)))
    bb = d.textbbox((0, 0), txt, font=f, direction='rtl'); pad = 30
    im = Image.new('RGBA', (bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - bb[0], pad - bb[1]), txt, font=f, fill=color, direction='rtl'); return im
def s_d1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('عمل صغير…', 900, 104, INK), W / 2, 320, t, 0.3, 0.8)
    appear(fr, text_img('أحب إلى الله من عمل كبير تتركه!', 800, 58, COR), W / 2, 460, t, 2.9, 0.8)
    d = ImageDraw.Draw(fr); x0, x1 = W - 120, 120
    a = smooth(prog(t, 1.6, 3.0))
    if a > 0:
        xe = x0 - (x0 - x1) * 0.42 * a; d.rounded_rectangle((xe, 760, x0, 860), 20, fill=GRAYB + (255,))
        if t > 3.2: put(fr, text_img('ثم توقف', 700, 40, GRY), xe - 120, 810, smooth(prog(t, 3.2, 3.6)))
    n = int(smooth(prog(t, 2.0, 5.6)) * 16)
    for k in range(n):
        x = x0 - 40 - k * 58; d.ellipse((x - 18, 1080 - 18, x + 18, 1080 + 18), fill=GOLD + (255,))
    appear(fr, text_img('كبير ومتقطع', 700, 38, GRY), W - 220, 700, t, 1.8, 0.5)
    appear(fr, text_img('صغير ودائم', 700, 38, GOLD), W - 220, 1000, t, 2.2, 0.5)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
HAD = qline('أَحَبُّ الْأَعْمَالِ إِلَى اللَّهِ أَدْوَمُهَا', 76, INK); HAD2 = qline('وَإِنْ قَلَّ', 96, GOLD)
INTRO = text_img('قال رسول الله صلى الله عليه وسلم', 700, 40, GRY)
SRC = pill('رواه البخاري (6465) ومسلم (783) واللفظ له', NAV)
CARD = shadowed(rrect(1000, 720, 46, WHT, 255, outline=GOLD + (255,), ow=5))
def s_d2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    put(fr, CARD, W / 2, 820, smooth(prog(t, 0.0, 0.6)))
    appear(fr, INTRO, W / 2, 560, t, 0.5, 0.6)
    appear(fr, HAD, W / 2, 740, t, 3.8, 0.8)
    if t > 6.9:
        g = smooth(prog(t, 6.9, 7.6)); put(fr, rrect(HAD2.width + 40, 130, 40, (250, 240, 205)), W / 2, 920, g); put(fr, HAD2, W / 2, 920, g, 0.8 + 0.2 * back(prog(t, 6.9, 7.7)))
    appear(fr, SRC, W / 2, 1310, t, 8.0, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr
def s_d3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('العبرة بالاستمرار', 900, 92, INK), W / 2, 300, t, 0.3, 0.8)
    appear(fr, text_img('لا بالكثرة', 900, 76, COR), W / 2, 420, t, 2.4, 0.7)
    d = ImageDraw.Draw(fr); cs = 120; ox = W / 2 + 3 * cs; oy = 560
    filled = int(smooth(prog(t, 3.6, D - 0.6)) * 30)
    for i in range(30):
        r, c = divmod(i, 7); x = ox - c * cs - cs; y = oy + r * cs
        on = i < filled; d.rounded_rectangle((x + 8, y + 8, x + cs - 8, y + cs - 8), 18, fill=(GOLD if on else LINE) + (255,))
        if on: fr.alpha_composite(check(44, (140, 100, 15)), (int(x + cs / 2 - 22), int(y + cs / 2 - 22)))
    put(fr, pill(f'اليوم {max(1, filled)}', COR), W / 2, 1260, smooth(prog(t, 3.6, 4.2)))
    stripl(fr, t); trans(fr, t, D); return fr
DEEDS = [('صفحة من القرآن', 3.0), ('ركعتان من الليل', 4.9), ('ذكر بعد كل صلاة', 6.9), ('صدقة ولو بريال', 9.2)]
def dcard(s):
    c = rrect(440, 230, 36, WHT, 255, outline=COR + (255,), ow=4); tx = para_img(s, 800, 48, INK, 380); c.alpha_composite(tx, ((440 - tx.width) // 2, (230 - tx.height) // 2)); return shadowed(c)
DC = [dcard(s) for s, _ in DEEDS]
def s_d4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('اختر لك عملًا يوميًا صغيرًا', 900, 70, INK), W / 2, 320, t, 0.3, 0.8)
    pos = [(W / 2 + 240, 640), (W / 2 - 240, 640), (W / 2 + 240, 930), (W / 2 - 240, 930)]
    for i, (x, y) in enumerate(pos):
        t0 = DEEDS[i][1]; a = smooth(prog(t, t0, t0 + 0.5))
        if a > 0: put(fr, DC[i], x, y + float_y(t, i), a, 0.7 + 0.3 * back(prog(t, t0, t0 + 0.6)))
    stripl(fr, t); trans(fr, t, D); return fr
def clock(size=360, t=0):
    S = 2; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=WHT + (255,), outline=COR + (255,), width=12 * S)
    for k in range(12):
        a = k * math.pi / 6; r1, r2 = n * 0.4, n * 0.45; d.line((n / 2 + r1 * math.sin(a), n / 2 - r1 * math.cos(a), n / 2 + r2 * math.sin(a), n / 2 - r2 * math.cos(a)), fill=NAV + (255,), width=4 * S)
    for (L, ang, w) in [(0.25, t * 0.2, 10), (0.36, t * 1.2, 6)]:
        d.line((n / 2, n / 2, n / 2 + n * L * math.sin(ang), n / 2 - n * L * math.cos(ang)), fill=NAV + (255,), width=w * S)
    d.ellipse((n / 2 - 14 * S, n / 2 - 14 * S, n / 2 + 14 * S, n / 2 + 14 * S), fill=GOLD + (255,))
    return im.resize((size, size), Image.LANCZOS)
def s_d5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('واجعله عادة ثابتة', 900, 90, INK), W / 2, 330, t, 0.2, 0.7)
    put(fr, clock(380, t), W / 2, 760, smooth(prog(t, 0.5, 1.1)))
    appear(fr, pill('كل يوم • في نفس الوقت', GOLD, INK), W / 2, 1070, t, 2.6, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr
CT1 = text_img('شارك من تحب', 900, 104, INK); CT2 = text_img('وكن سببًا في عمل دائم له', 800, 58, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('عمل صغير…', 900, 110, INK), W / 2, 320); put(fr, text_img('أحب إلى الله من عمل كبير تتركه!', 800, 58, COR), W / 2, 460)
    put(fr, qline('أَدْوَمُهَا وَإِنْ قَلَّ', 96, GOLD), W / 2, 900); put(fr, STRIPL, W / 2, 1830); return fr
SC = {'d1': s_d1, 'd2': s_d2, 'd3': s_d3, 'd4': s_d4, 'd5': s_d5, 'd6': s_cta, 'd7': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/d_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_deeds.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
