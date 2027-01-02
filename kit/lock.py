import sys, math
_w = open('/home/claude/work/wifi.py').read()
exec(_w.split("def pwcard(")[0])
OUTD = 'lockscenes'; WA = (37, 211, 102)

def lock_icon(s=120, col=INK):
    c = Image.new('RGBA', (s, int(s * 1.2))); d = ImageDraw.Draw(c); w = int(s * 0.12)
    d.arc((s * 0.22, 0, s * 0.78, s * 0.62), 180, 360, fill=col + (255,), width=w)
    d.line((s * 0.22 + w / 2, s * 0.31, s * 0.22 + w / 2, s * 0.5), fill=col + (255,), width=w)
    d.line((s * 0.78 - w / 2, s * 0.31, s * 0.78 - w / 2, s * 0.5), fill=col + (255,), width=w)
    d.rounded_rectangle((0, s * 0.48, s, s * 1.2), int(s * 0.16), fill=col + (255,))
    d.ellipse((s * 0.42, s * 0.7, s * 0.58, s * 0.86), fill=WH + (255,)); d.rectangle((s * 0.47, s * 0.8, s * 0.53, s * 1.0), fill=WH + (255,))
    return c

def toggle(on):
    c = rrect(150, 84, 42, tuple(int(LINE[i] + (GRN[i] - LINE[i]) * on) for i in range(3)))
    ImageDraw.Draw(c).ellipse((8 + 66 * on, 8, 76 + 66 * on, 76), fill=WH + (255,)); return c

def rowcard(title, sub, locked=0.0, w=820):
    c = rrect(w, 150, 34, WH, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.ellipse((w - 130, 25, w - 30, 125), fill=(203, 213, 225, 255))
    t = text_img(title, 800, 48, INK); c.alpha_composite(t, (w - 160 - t.width, 30))
    s = text_img(sub, 700, 36, GRY); c.alpha_composite(s, (w - 160 - s.width, 90))
    if locked > 0: put(c, lock_icon(56, GRN), 70, 75, locked)
    return shadowed(c)

def s_steps(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, bpill('واتساب', (22, 163, 74), 60), W / 2, 300, t, 0.05, 0.4, kind='pop')
    steps2(fr, t, D, ['افتح المحادثة', 'اضغط على اسم الشخص فوق', 'قفل المحادثة', 'فعّله ببصمتك أو بصمة الوجه'], GRN, 0.02, 0.2, 520)
    a = smooth(prog(t, 0.72 * D, 0.72 * D + 0.35))
    if a > 0:
        c = rrect(820, 150, 34, WH, 255, outline=GRN + (255,), ow=5); lb = text_img('قفل المحادثة', 800, 50, INK)
        c.alpha_composite(lb, (820 - 40 - lb.width, (150 - lb.height) // 2)); c.alpha_composite(toggle(smooth(prog(t, 0.8 * D, 0.88 * D))), (40, 33))
        put(fr, shadowed(c), W / 2, 1300, a)
    appear(fr, text_img('نفس الخطوات في آيفون وأندرويد', 700, 44, GRY), W / 2, 1440, t, 0.85 * D, 0.4)
    me(fr, t, D, 'R', 1620); stripl(fr, t); trans(fr, t, D); return fr

def s_folder(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('تختفي من القائمة…', 900, 88, INK), W / 2, 320, t, 0.05, 0.4)
    f = smooth(prog(t, 0.3 * D, 0.45 * D))
    if f > 0:
        c = rrect(820, 130, 34, (236, 253, 243), 255, outline=GRN + (255,), ow=4); lb = text_img('المحادثات المقفلة', 800, 48, (21, 128, 61))
        c.alpha_composite(lb, (820 - 40 - lb.width, (130 - lb.height) // 2)); put(c, lock_icon(50, GRN), 70, 65, 1)
        put(fr, shadowed(c), W / 2, 520, f, 0.8 + 0.2 * back(f))
    rows = [('جروب الشغل', 'اجتماع بكرة الساعة ٨'), ('محادثة مهمة', '••••••••••'), ('الأهل', 'وصلت بالسلامة')]
    g = smooth(prog(t, 0.18 * D, 0.4 * D))
    for i, (ti, su) in enumerate(rows):
        y = 760 + i * 190
        if i == 1:
            yy = y + (520 - y) * g; a = 1 - smooth(prog(t, 0.36 * D, 0.45 * D))
            if a > 0: put(fr, rowcard(ti, su, smooth(prog(t, 0.1 * D, 0.2 * D))), W / 2, yy, a * smooth(prog(t, 0.05, 0.4)), 1 - 0.2 * g)
        else:
            yy = y - (190 * g if i == 2 else 0); put(fr, rowcard(ti, su), W / 2, yy, smooth(prog(t, 0.05 + 0.1 * i, 0.45 + 0.1 * i)))
    appear(fr, bpill('ما يفتحه غيرك!', GRN), W / 2, 1380, t, 0.74 * D, 0.45, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr

def s_code(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وتقدر تحط له', 800, 80, INK), W / 2, 340, t, 0.05, 0.4)
    appear(fr, text_img('رمز سري خاص', 900, 120, NAV), W / 2, 490, t, 0.2, 0.45, kind='pop')
    a = smooth(prog(t, 0.3, 0.7)); put(fr, lock_icon(200, NAV), W / 2, 820, a, 0.8 + 0.2 * back(a))
    n = int(4 * smooth(prog(t, 0.25 * D, 0.6 * D)) + 0.001)
    for i in range(4):
        x = W / 2 + (1.5 - i) * 120; d = ImageDraw.Draw(fr); r = 34
        d.ellipse((x - r, 1080 - r, x + r, 1080 + r), fill=(NAV if i < n else LINE) + (255,))
    appear(fr, bpill('غير قفل جوالك', COR), W / 2, 1290, t, 0.62 * D, 0.45, kind='pop')
    me(fr, t, D, 'L', 1560); stripl(fr, t); trans(fr, t, D); return fr

def s_cta(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('عندك محادثة', 900, 96, INK), W / 2, 380, t, 0.05, 0.4)
    appear(fr, text_img('تبي تقفلها؟', 900, 110, GRN), W / 2, 530, t, 0.25, 0.45, kind='pop')
    appear(fr, bpill('جرّبها الحين', GRN), W / 2, 800, t, 0.33 * D, 0.45, kind='pop')
    appear(fr, text_img('وتابعنا لحيلة بكرة!', 900, 76, NAV), W / 2, 1000, t, 0.55 * D, 0.45)
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

def assets(d='/home/claude/hf/lock'):
    fr = BGV.copy(); header(fr, 5, TAG); stripl(fr, 5); fr.convert('RGB').save(f'{d}/chrome.png'); PH_S.save(f'{d}/me.png')

SC = {'s4': zoomed(s_steps, 0.03), 's5': zoomed(s_folder, 0.03), 's6': zoomed(s_code), 's7': zoomed(s_cta), 's8': s_close}
if sys.argv[1] == 'still':
    n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/l_{n}_{t}.jpg', quality=85)
elif sys.argv[1] == 'assets': assets()
else:
    for a in sys.argv[2:]:
        n, D = a.split('='); render(n, SC[n], float(D), out=OUTD)
