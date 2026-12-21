import sys, math
PAL = ((250, 247, 240), (37, 99, 235), (17, 24, 39), (17, 24, 39), (100, 106, 120), (226, 222, 212), (224, 231, 255), (236, 232, 222))
HTAG = 'TECH TIP #1'; FIRST = 'none'; OUT = 'pinscenes'; CTA_T = [1.6, 4.4, 5.8]
exec(open('/home/claude/work/base.py').read())
_a4 = open('/home/claude/-/kit/agents4.py').read()
exec(_a4[_a4.index('CYN = '):_a4.index('AG = {')])
TAG = 'حيلة اليوم'
WH = (255, 255, 255); GRN = (22, 163, 74); RED = (220, 38, 38)

def phone_frame(w=430, h=800):
    p = rrect(w, h, 64, (17, 24, 39)); s = rrect(w - 36, h - 36, 50, (241, 245, 255)); p.alpha_composite(s, (18, 18))
    ImageDraw.Draw(p).rounded_rectangle((w / 2 - 60, 34, w / 2 + 60, 58), 12, fill=(17, 24, 39, 255)); return p
PH = phone_frame()
GAME_C = [(251, 191, 36), (59, 130, 246), (34, 197, 94), (239, 68, 68), (168, 85, 247), (14, 165, 233)]
def game_screen(t, k=0):
    im = PH.copy(); d = ImageDraw.Draw(im)
    for r in range(5):
        for c in range(4):
            col = GAME_C[(r * 4 + c + int(t * 3)) % 6]
            d.rounded_rectangle((50 + c * 85, 150 + r * 110, 120 + c * 85, 240 + r * 110), 18, fill=col + (255,))
    return im
APPS = [('الرسائل', (34, 197, 94)), ('الصور', (245, 158, 11)), ('الإعدادات', (100, 116, 139)), ('المتجر', (59, 130, 246))]
def app_screen(i):
    name, col = APPS[i % 4]; im = PH.copy(); d = ImageDraw.Draw(im)
    d.rounded_rectangle((18, 18, im.width - 18, 230), 50, fill=col + (255,)); tx = text_img(name, 800, 46, WH); im.alpha_composite(tx, ((im.width - tx.width) // 2, 110))
    for k in range(5): d.rounded_rectangle((60, 290 + k * 90, im.width - 60 - (k % 2) * 80, 330 + k * 90), 14, fill=(215, 222, 235, 255))
    return im

H1 = text_img('عطيت جوالك لولدك…', 900, 92, INK); H2 = text_img('وطلع من اللعبة؟', 900, 110, COR)
def s_1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, H1, W / 2, 300); put(fr, H2, W / 2, 440)
    chaos = t > 0.25 * D
    scr = app_screen(int((t - 0.25 * D) / 0.35)) if chaos else game_screen(t)
    sh = 6 * math.sin(t * 40) if chaos else 0
    put(fr, shadowed(scr), W / 2 + sh, 1040)
    if chaos: put(fr, pill('فتح تطبيقات ثانية!', RED), W / 2, 1520, smooth(prog(t, 0.25 * D, 0.25 * D + 0.3)))
    add_me(fr, t, D, 'R', 0.0)
    stripl(fr, 5); trans(fr, t, D, tin=False); return fr

def lock_icon(size=120, col=COR):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc((0.25 * n, 0.08 * n, 0.75 * n, 0.6 * n), 180, 360, fill=col + (255,), width=int(0.1 * n))
    d.line((0.25 * n + 0.05 * n, 0.34 * n, 0.3 * n, 0.5 * n), fill=col + (255,), width=int(0.1 * n)); d.line((0.7 * n, 0.34 * n, 0.7 * n, 0.5 * n), fill=col + (255,), width=int(0.1 * n))
    d.rounded_rectangle((0.15 * n, 0.45 * n, 0.85 * n, 0.95 * n), 0.1 * n, fill=col + (255,)); d.ellipse((0.44 * n, 0.6 * n, 0.56 * n, 0.72 * n), fill=WH + (255,))
    return im.resize((size, size), Image.LANCZOS)
LOCK = lock_icon(130)
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('خاصية مخفية في جوالك', 900, 80, INK), W / 2, 320, t, 0.1, 0.5)
    a = smooth(prog(t, 0.3, 0.8)); put(fr, shadowed(game_screen(1)), W / 2, 1000, a)
    b = smooth(prog(t, 0.45 * D, 0.45 * D + 0.4))
    if b > 0:
        c = rrect(190, 190, 95, WH, 255, outline=COR + (255,), ow=8); c.alpha_composite(LOCK, (30, 26)); put(fr, shadowed(c), W / 2 + 190, 650, b, 0.7 + 0.3 * back(b))
    appear(fr, pill('تقفل الجوال على تطبيق واحد بس', COR), W / 2, 1520, t, 0.5 * D, 0.5)
    add_bot(fr, t, D, 'L'); stripl(fr, t); trans(fr, t, D); return fr

def toggle(on):
    w, h = 110, 62; im = rrect(w, h, 31, GRN if on else (203, 213, 225)); d = ImageDraw.Draw(im)
    x = w - 31 if on else 31; d.ellipse((x - 25, 6, x + 25, 56), fill=WH + (255,)); return im
def row(i, txt, col, last=False, on=False):
    c = rrect(820, 120, 34, WH, 255, outline=(col + (255,)) if last else LINE + (255,), ow=4)
    n = rrect(70, 70, 35, col); nt = text_img(str(i), 900, 40, WH, rtl=False); n.alpha_composite(nt, ((70 - nt.width) // 2, (70 - nt.height) // 2 - 2)); c.alpha_composite(n, (820 - 30 - 70, 25))
    tx = text_img(txt, 800, 48, INK); c.alpha_composite(tx, (820 - 130 - tx.width, (120 - tx.height) // 2))
    if last: c.alpha_composite(toggle(on), (36, 29))
    return shadowed(c)
def steps(fr, t, D, items, col, f0, gap):
    for i, s in enumerate(items):
        t0 = f0 * D + i * gap * D; last = i == len(items) - 1
        on = last and t > t0 + 0.25 * gap * D + 0.6
        a = smooth(prog(t, t0, t0 + 0.4)); y = 560 + i * 170
        if a > 0: put(fr, row(i + 1, s, col, last, on), W / 2 + (1 - a) * 150, y, a)
        if i < len(items) - 1 and t > t0 + 0.3:
            d = ImageDraw.Draw(fr); d.polygon([(W / 2 - 16, y + 68), (W / 2 + 16, y + 68), (W / 2, y + 90)], fill=GRY + (200,))

def side_phone(t, t0, col):
    im = phone_frame(300, 560).resize((300, 560)); out = Image.new('RGBA', (340, 560), (0, 0, 0, 0)); out.alpha_composite(im, (0, 0))
    k = max(0, t - t0); n = int(k / 0.35); pressed = n < 3 and (k % 0.35) < 0.18 and k > 0
    ImageDraw.Draw(out).rounded_rectangle((296, 140, 316 + (0 if pressed else 8), 240), 8, fill=(col if pressed else (55, 65, 81)) + (255,))
    return out, min(n, 3) if k > 0 else 0
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('آيفون', (17, 24, 39)), W / 2, 280, t, 0.1, 0.4); appear(fr, text_img('الوصول الموجَّه', 900, 78, INK), W / 2, 390, t, 0.2, 0.5)
    ph = 0.58 * D
    if t < ph: steps(fr, t, D, ['الإعدادات', 'تسهيلات الاستخدام', 'الوصول الموجَّه'], (59, 130, 246), 0.06, 0.14)
    else:
        a = smooth(prog(t, ph, ph + 0.4)); im, n = side_phone(t, ph + 0.9, COR); put(fr, shadowed(im), W / 2, 950, a)
        cnt = text_img(f'{n} / 3', 900, 90, COR, rtl=False); put(fr, cnt, W / 2 + 330, 880, a)
        put(fr, pill('اضغط الزر الجانبي 3 مرات', COR), W / 2, 1400, smooth(prog(t, ph + 0.3, ph + 0.7)))
    add_bot(fr, t, D, 'L'); stripl(fr, t); trans(fr, t, D); return fr

def recents(t, t0):
    a = smooth(prog(t, t0, t0 + 0.4))
    im = Image.new('RGBA', (900, 700), (0, 0, 0, 0))
    for k in range(3):
        sc = app_screen(k).resize((258, 480)); im.alpha_composite(sc, (30 + k * 300, 150))
    d = ImageDraw.Draw(im); m = rrect(330, 120, 30, WH, 255, outline=LINE + (255,), ow=3)
    tx = text_img('تثبيت 📌'.replace(' 📌', ''), 800, 44, INK); m.alpha_composite(tx, ((330 - tx.width) // 2, (120 - tx.height) // 2))
    if t > t0 + 1.0: im.alpha_composite(shadowed(m), (290, 20))
    return im, a
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('أندرويد', GRN), W / 2, 280, t, 0.1, 0.4); appear(fr, text_img('تثبيت التطبيق', 900, 78, INK), W / 2, 390, t, 0.2, 0.5)
    ph = 0.62 * D
    if t < ph:
        steps(fr, t, D, ['الإعدادات', 'الأمان', 'تثبيت التطبيق'], GRN, 0.06, 0.15)
        appear(fr, text_img('في سامسونج اسمها: تثبيت النافذة', 700, 40, GRY), W / 2, 1120, t, 0.45 * D, 0.5)
    else:
        im, a = recents(t, ph); put(fr, im, W / 2, 1000, a)
        put(fr, pill('من التطبيقات الأخيرة ثم تثبيت', GRN), W / 2, 1460, smooth(prog(t, ph + 0.3, ph + 0.7)))
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('ما يطلع من التطبيق…', 900, 80, INK), W / 2, 330, t, 0.1, 0.5)
    appear(fr, text_img('إلا برمزك أنت!', 900, 100, COR), W / 2, 460, t, 0.45 * D, 0.5)
    a = smooth(prog(t, 0.3, 0.7))
    if a > 0:
        c = rrect(620, 760, 50, WH, 255, outline=LINE + (255,), ow=4); d = ImageDraw.Draw(c); c.alpha_composite(lock_icon(110, NAV), (255, 40))
        filled = int(clamp((t - 0.35 * D) / (0.4 * D)) * 4)
        for k in range(4):
            x = 190 + k * 80; d.ellipse((x - 22, 200, x + 22, 244), fill=(NAV + (255,)) if k < filled else None, outline=NAV + (255,), width=4)
        for r in range(3):
            for q in range(3):
                x = 160 + q * 150; y = 330 + r * 130; d.ellipse((x - 55, y - 55, x + 55, y + 55), fill=(241, 245, 255, 255))
                tx = text_img(str(r * 3 + q + 1), 800, 48, INK, rtl=False); c.alpha_composite(tx, (int(x - tx.width / 2), int(y - tx.height / 2) - 3))
        put(fr, shadowed(c), W / 2, 1060, a)
    if t > 0.8 * D: put(fr, CHK, W / 2 + 300, 720, smooth(prog(t, 0.8 * D, 0.8 * D + 0.3)), 1.6)
    add_me(fr, t, D, 'L', 0.3); stripl(fr, t); trans(fr, t, D); return fr

def opt2(txt, col):
    c = rrect(400, 220, 44, WH, 255, outline=col + (255,), ow=6); tx = text_img(txt, 900, 60, col); c.alpha_composite(tx, ((400 - tx.width) // 2, (220 - tx.height) // 2)); return shadowed(c)
O1 = opt2('آيفون', (17, 24, 39)); O2 = opt2('أندرويد', GRN)
def s_6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('جوالك وش هو؟', 900, 96, INK), W / 2, 380, t, 0.1, 0.5)
    put(fr, O1, W / 2 + 265, 760 + float_y(t, 0), smooth(prog(t, 0.4, 0.8)), 0.8 + 0.2 * back(prog(t, 0.4, 0.9)))
    put(fr, O2, W / 2 - 265, 760 + float_y(t, 1), smooth(prog(t, 0.6, 1.0)), 0.8 + 0.2 * back(prog(t, 0.6, 1.1)))
    appear(fr, text_img('ولا', 800, 46, GRY), W / 2, 760, t, 0.8, 0.4)
    appear(fr, pill('اكتب لي في التعليقات 💬'.replace(' 💬', ''), COR), W / 2, 1080, t, 0.35 * D, 0.5)
    appear(fr, text_img('وتابعنا لحيلة بكرة!', 900, 70, NAV), W / 2, 1260, t, 0.65 * D, 0.5)
    add_bot(fr, t, D, 'R'); add_me(fr, t, D, 'L', 0.5); stripl(fr, t); trans(fr, t, D); return fr

def cover(): return s_1(0.0, 10)
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_6, 's7': s_close}
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/pin_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_pin.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
