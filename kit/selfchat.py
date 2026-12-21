import sys, math
_src = open('/home/claude/work/search.py').read()
exec(_src.split("H1 = text_img(")[0])
_s2 = open('/home/claude/work/search.py').read()
exec(_s2[_s2.index("def row2("):_s2.index("def s_3(")])
HTAG = 'TECH TIP #3'; OUTD = 'selfscenes'; WG = (37, 211, 102); WGD = (7, 94, 84)

def avatar(kind, s=96):
    c = rrect(s, s, s // 2, (203, 213, 225) if kind != 'me' else COR); d = ImageDraw.Draw(c)
    if kind == 'group':
        for dx in (-0.16, 0.16): d.ellipse(((0.5 + dx - 0.12) * s, 0.22 * s, (0.5 + dx + 0.12) * s, 0.46 * s), fill=WH + (255,)); d.pieslice(((0.5 + dx - 0.2) * s, 0.5 * s, (0.5 + dx + 0.2) * s, 0.95 * s), 180, 360, fill=WH + (255,))
    else:
        d.ellipse((0.34 * s, 0.18 * s, 0.66 * s, 0.5 * s), fill=WH + (255,)); d.pieslice((0.2 * s, 0.55 * s, 0.8 * s, 1.15 * s), 180, 360, fill=WH + (255,))
    return c
def pin_icon(s=44, col=GRY):
    S = 3; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0.3 * n, 0.1 * n), (0.7 * n, 0.1 * n), (0.62 * n, 0.45 * n), (0.8 * n, 0.6 * n), (0.2 * n, 0.6 * n), (0.38 * n, 0.45 * n)], fill=col + (255,)); d.line((0.5 * n, 0.6 * n, 0.5 * n, 0.95 * n), fill=col + (255,), width=int(0.08 * n))
    return im.resize((s, s), Image.LANCZOS)
def chat_row(kind, name, sub, pinned=False, hl=False, w=820):
    c = rrect(w, 140, 30, (236, 253, 245) if hl else WH, 255, outline=(WG + (255,)) if hl else LINE + (255,), ow=4 if hl else 2)
    c.alpha_composite(avatar(kind), (w - 30 - 96, 22))
    n = text_img(name, 800, 46, INK); c.alpha_composite(n, (w - 150 - n.width, 16))
    s = text_img(sub, 600, 34, GRY); c.alpha_composite(s, (w - 150 - s.width, 78))
    if pinned: c.alpha_composite(pin_icon(48, WGD), (36, 46))
    return shadowed(c)

H1 = text_img('تسوي قروب بروحك…', 900, 92, INK); H2 = text_img('عشان تحفظ ملاحظاتك؟', 900, 92, COR)
GROW = chat_row('group', 'ملاحظاتي 📝'.replace(' 📝', ''), 'قروب • عضو واحد: أنت')
def s_1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG); put(fr, H1, W / 2, 300); put(fr, H2, W / 2, 430)
    put(fr, GROW, W / 2, 800 + float_y(t, 0))
    for i in range(3): put(fr, chat_row('p', ['أبو فهد', 'قروب الشغل', 'الأهل'][i], '…'), W / 2, 980 + i * 170, 0.45)
    if t > 0.3 * D: put(fr, pill('في طريقة أسهل!', RED), W / 2, 1520, smooth(prog(t, 0.3 * D, 0.3 * D + 0.3)))
    add_me(fr, t, D, 'R', 0.0); stripl(fr, 5); trans(fr, t, D, tin=False); return fr

def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('واتساب', WGD), W / 2, 280, t, 0.1, 0.4); appear(fr, text_img('محادثة مع نفسك', 900, 86, INK), W / 2, 400, t, 0.2, 0.5)
    a = smooth(prog(t, 0.6, 1.0))
    if a > 0: put(fr, chat_row('me', 'أنت', 'مراسلة نفسك', hl=True), W / 2, 760, a, 0.8 + 0.2 * back(prog(t, 0.6, 1.1)))
    appear(fr, pill('بدون أي قروب!', WGD), W / 2, 1000, t, 0.5 * D, 0.4, kind='pop')
    add_bot(fr, t, D, 'L'); stripl(fr, t); trans(fr, t, D); return fr

def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('واتساب', WGD), W / 2, 280, t, 0.1, 0.4); appear(fr, text_img('3 خطوات بس', 900, 80, INK), W / 2, 390, t, 0.2, 0.5)
    steps2(fr, t, D, ['افتح واتساب', 'اضغط: محادثة جديدة', 'أول اسم في القائمة: أنت'], WGD, 0.05, 0.22, 600)
    if t > 0.75 * D: put(fr, chat_row('me', 'أنت', 'مراسلة نفسك', hl=True), W / 2, 1200, smooth(prog(t, 0.75 * D, 0.75 * D + 0.4)))
    add_bot(fr, t, D, 'L'); stripl(fr, t); trans(fr, t, D); return fr

def bub(kind):
    if kind == 'link':
        c = rrect(560, 130, 28, (220, 248, 198)); t1 = text_img('رابط مهم للشغل', 700, 40, INK); c.alpha_composite(t1, (560 - 30 - t1.width, 18))
        t2 = text_img('www.example.com', 600, 30, (37, 99, 235), rtl=False); c.alpha_composite(t2, (560 - 30 - t2.width, 76))
    elif kind == 'img':
        c = rrect(420, 300, 28, (220, 248, 198)); c.alpha_composite(rrect(380, 260, 20, (191, 219, 254)), (20, 20)); c.alpha_composite(car(200), (110, 50))
    elif kind == 'note':
        c = rrect(560, 110, 28, (220, 248, 198)); t1 = text_img('موعد الاجتماع الأحد 10 ص', 700, 40, INK); c.alpha_composite(t1, (560 - 30 - t1.width, (110 - t1.height) // 2))
    else:
        c = rrect(520, 110, 28, (220, 248, 198)); d = ImageDraw.Draw(c); d.polygon([(470, 35), (470, 75), (500, 55)], fill=WGD + (255,))
        for k in range(26): h = 12 + 30 * abs(math.sin(k * 1.7)); d.rounded_rectangle((60 + k * 15, 55 - h / 2, 68 + k * 15, 55 + h / 2), 4, fill=WGD + (255,))
    return shadowed(c)
BUBS = [bub(k) for k in ('link', 'img', 'note', 'voice')]
LAB = ['الروابط', 'الصور', 'الملاحظات', 'الرسائل الصوتية']
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('احفظ فيها كل شي', 900, 84, INK), W / 2, 300, t, 0.1, 0.5)
    ys = [520, 760, 1010, 1180]
    for i, b in enumerate(BUBS):
        t0 = 0.08 * D + i * 0.2 * D; a = smooth(prog(t, t0, t0 + 0.4))
        if a > 0:
            put(fr, b, W / 2 + 175 + (1 - a) * 100, ys[i], a)
            put(fr, pill(LAB[i], WGD), 195, ys[i], a)
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('ثبّتها فوق…', 900, 90, INK), W / 2, 320, t, 0.1, 0.5)
    appear(fr, text_img('عشان تلقاها على طول!', 900, 90, COR), W / 2, 450, t, 0.5 * D, 0.5)
    q = smooth(prog(t, 0.3 * D, 0.3 * D + 0.6)); names = ['قروب الشغل', 'الأهل', 'أبو فهد']
    for i, nm in enumerate(names): put(fr, chat_row('p', nm, '…'), W / 2, 820 + i * 170 + 170 * q * (1 if True else 0) - 0, smooth(prog(t, 0.2, 0.6)))
    y = 820 + 3 * 170 * (1 - q); put(fr, chat_row('me', 'أنت', 'مراسلة نفسك', pinned=t > 0.3 * D + 0.6, hl=True), W / 2, y, smooth(prog(t, 0.2, 0.6)))
    add_me(fr, t, D, 'L', 0.3); stripl(fr, t); trans(fr, t, D); return fr

CHIPS3 = [('الروابط', (59, 130, 246)), ('الصور', (245, 158, 11)), ('الملاحظات', GRN)]
def s_6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وش أول شي', 900, 92, INK), W / 2, 330, t, 0.1, 0.5); appear(fr, text_img('بتحفظه فيها؟', 900, 92, COR), W / 2, 450, t, 0.3, 0.5)
    for i, (s, c) in enumerate(CHIPS3): appear(fr, pill(s, c), W / 2, 680 + i * 120, t, 0.6 + i * 0.25, 0.4, kind='pop')
    appear(fr, pill('اكتب لي في التعليقات', COR), W / 2, 1100, t, 0.4 * D, 0.5)
    appear(fr, text_img('وتابعنا لحيلة بكرة!', 900, 70, NAV), W / 2, 1270, t, 0.65 * D, 0.5)
    add_bot(fr, t, D, 'R'); add_me(fr, t, D, 'L', 0.5); stripl(fr, t); trans(fr, t, D); return fr

def cover(): return s_1(0.0, 10)
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_6, 's7': s_close}
if sys.argv[1] == 'still':
    n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/sc_{n}_{t}.jpg', quality=85)
elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_self.jpg', quality=92)
else:
    for a in sys.argv[2:]:
        n, D = a.split('='); render(n, SC[n], float(D), out=OUTD)
