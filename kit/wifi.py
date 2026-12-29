import sys, math, random
_src = open('/home/claude/work/askfirst2.py').read()
exec(_src.split("# ---- s1a")[0])
_ss = open('/home/claude/work/search.py').read(); exec(_ss[_ss.index("def row2("):_ss.index("def s_3(")])
HTAG = 'TECH TIP'; OUTD = 'wifiscenes'; TAG = 'حيلة اليوم'; BLU = (59, 130, 246); DRK = (17, 24, 39)

def qr(s=360, seed=7):
    r = random.Random(seed); n = 25; c = rrect(s, s, 24, WH, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c); m = 24; u = (s - 2 * m) / n
    for i in range(n):
        for j in range(n):
            fz = (i < 7 and j < 7) or (i < 7 and j > n - 8) or (i > n - 8 and j < 7)
            if not fz and r.random() < 0.5: d.rectangle((m + j * u, m + i * u, m + (j + 1) * u - 1, m + (i + 1) * u - 1), fill=INK + (255,))
    for (i, j) in [(0, 0), (0, n - 7), (n - 7, 0)]:
        x, y = m + j * u, m + i * u
        d.rectangle((x, y, x + 7 * u, y + 7 * u), fill=INK + (255,)); d.rectangle((x + u, y + u, x + 6 * u, y + 6 * u), fill=WH + (255,)); d.rectangle((x + 2 * u, y + 2 * u, x + 5 * u, y + 5 * u), fill=INK + (255,))
    return c
QR = qr()
add_me(Image.new('RGBA', (W, H)), 5, 10, 'R', 0.0)
def me(fr, t, D, side, y, t0=0.3):
    a = smooth(prog(t, t0, t0 + 0.6)) * (1 - smooth(prog(t, D - 0.5, D)))
    if a <= 0: return
    off = (1 - a) * 170; x = (78 - off) if side == 'L' else (W - 78 + off)
    put(fr, PH_S, x, y + math.sin(t * 2.0) * 14, a)

def pwcard(reveal):
    c = rrect(820, 150, 34, WH, 255, outline=(GRN if reveal > 0.99 else LINE) + (255,), ow=5)
    lb = text_img('كلمة السر', 800, 44, GRY); c.alpha_composite(lb, (820 - 40 - lb.width, (150 - lb.height) // 2))
    pw = 'Salam@2027'; k = int(reveal * len(pw)); txt = pw[:k] + '•' * (len(pw) - k)
    tt = text_img(txt, 800, 50, INK, rtl=False); c.alpha_composite(tt, (40, (150 - tt.height) // 2)); return shadowed(c)

def platform(t, D, name, col, items, gap, y0):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, bpill(name, col, 60), W / 2, 300, t, 0.1, 0.4, kind='pop')
    steps2(fr, t, D, items, col, 0.06, gap, y0)
    return fr

def s_ios(t, D):
    fr = platform(t, D, 'آيفون', DRK, ['الإعدادات', 'الواي فاي (Wi-Fi)', 'اضغط علامة ⓘ'.replace(' ⓘ', ' (i)'), 'كلمة السر + بصمة الوجه'], 0.15, 520)
    a = smooth(prog(t, 0.68 * D, 0.68 * D + 0.4))
    if a > 0: put(fr, pwcard(smooth(prog(t, 0.74 * D, 0.9 * D))), W / 2, 1300, a)
    me(fr, t, D, 'R', 1560); stripl(fr, t); trans(fr, t, D); return fr

def s_and(t, D):
    fr = platform(t, D, 'أندرويد', (22, 163, 74), ['إعدادات الواي فاي', 'اضغط على الشبكة', 'مشاركة'], 0.17, 520)
    a = smooth(prog(t, 0.62 * D, 0.62 * D + 0.45))
    if a > 0:
        put(fr, shadowed(QR), W / 2, 1130, a, 0.85 + 0.15 * back(a))
        put(fr, pwcard(smooth(prog(t, 0.7 * D, 0.85 * D))), W / 2, 1450, a)
    me(fr, t, D, 'L', 1660); stripl(fr, t); trans(fr, t, D); return fr

def phone(w=330, h=600):
    c = rrect(w, h, 50, DRK); ImageDraw.Draw(c).rounded_rectangle((16, 16, w - 16, h - 16), 38, fill=WH + (255,)); return c
def s_qr(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('ضيفك يصوّر الرمز…', 900, 92, INK), W / 2, 330, t, 0.05, 0.4)
    p1 = phone(); p1.alpha_composite(QR.resize((260, 260), Image.LANCZOS), (35, 170)); put(fr, shadowed(p1), W / 2 + 230, 900, smooth(prog(t, 0.15, 0.5)))
    p2 = phone(); d = ImageDraw.Draw(p2); s = 0.5 + 0.5 * math.sin(t * 5)
    for (x, y) in [(60, 170), (270, 170), (60, 430), (270, 430)]:
        dx = 1 if x < 165 else -1; dy = 1 if y < 300 else -1
        d.line((x, y, x + 50 * dx, y), fill=BLU + (255,), width=10); d.line((x, y, x, y + 50 * dy), fill=BLU + (255,), width=10)
    sc = smooth(prog(t, 0.3 * D, 0.55 * D)); yy = 180 + 240 * (0.5 + 0.5 * math.sin(t * 4));
    if sc < 1: d.line((70, yy, 260, yy), fill=COR + (int(220 * (1 - sc)),), width=6)
    put(fr, shadowed(p2), W / 2 - 230, 900, smooth(prog(t, 0.3, 0.7)))
    b = smooth(prog(t, 0.5 * D, 0.5 * D + 0.35))
    if b > 0: put(fr, CHK, W / 2 - 230, 900, b, 1.6 * (0.7 + 0.3 * back(b)))
    appear(fr, bpill('ويتصل على طول ✓'.replace(' ✓', '!'), GRN), W / 2, 1360, t, 0.55 * D, 0.45, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr

def s_cta(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('مين أكثر واحد', 900, 96, INK), W / 2, 380, t, 0.05, 0.4)
    appear(fr, text_img('يسألك عن الواي فاي؟', 900, 88, COR), W / 2, 530, t, 0.3, 0.45, kind='pop')
    appear(fr, bpill('منشنه في التعليقات', COR), W / 2, 820, t, 0.3 * D, 0.45, kind='pop')
    appear(fr, text_img('وتابعنا لحيلة بكرة!', 900, 76, NAV), W / 2, 1010, t, 0.5 * D, 0.45)
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

def assets():
    fr = BGV.copy(); header(fr, 5, TAG); stripl(fr, 5); fr.convert('RGB').save('/home/claude/hf/wifi/chrome.png')
    d = Image.new('RGBA', (W, H)); add_me(d, 5, 10, 'R', 0.0); PH_S.save('/home/claude/hf/wifi/me.png')

SC = {'s4': zoomed(s_ios, 0.03), 's5': zoomed(s_and, 0.03), 's6': zoomed(s_qr), 's7': zoomed(s_cta), 's8': s_close}
if sys.argv[1] == 'still':
    n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/w_{n}_{t}.jpg', quality=85)
elif sys.argv[1] == 'assets': assets()
else:
    for a in sys.argv[2:]:
        n, D = a.split('='); render(n, SC[n], float(D), out=OUTD)
