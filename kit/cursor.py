import sys, math
_src = open('/home/claude/work/search.py').read()
exec(_src.split("H1 = text_img(")[0])
_s2 = open('/home/claude/work/search.py').read()
exec(_s2[_s2.index("def row2("):_s2.index("def s_3(")])
HTAG = 'TECH TIP #4'; OUTD = 'cursorscenes'

TXT = 'موعدنا بكرة الساعة 9 الصبح'
TXI = text_img(TXT, 700, 50, INK)
def textbox(frac, hl=None, w=860):
    c = rrect(w, 170, 30, WH, 255, outline=LINE + (255,), ow=3)
    x0 = w - 40 - TXI.width
    if hl: ImageDraw.Draw(c).rounded_rectangle((x0 + hl[0] * TXI.width, 40, x0 + hl[1] * TXI.width, 130), 12, fill=(253, 230, 138, 255))
    c.alpha_composite(TXI, (x0, (170 - TXI.height) // 2))
    cx = x0 + TXI.width * (1 - frac); ImageDraw.Draw(c).rectangle((cx - 3, 36, cx + 3, 134), fill=(37, 99, 235, 255))
    return shadowed(c)
def keyboard(blank=False, hot=0.0, arrows=False, w=900, h=440):
    c = rrect(w, h, 30, (209, 213, 219)); d = ImageDraw.Draw(c)
    kc = (229, 231, 235, 255) if blank else (255, 255, 255, 255)
    for r, n in enumerate([10, 9, 9]):
        kw = (w - 40 - (n - 1) * 12) / max(n, 10) if r == 0 else (w - 40 - 9 * 12) / 10; ox = (w - (n * kw + (n - 1) * 12)) / 2
        for k in range(n): d.rounded_rectangle((ox + k * (kw + 12), 24 + r * 96, ox + k * (kw + 12) + kw, 24 + r * 96 + 80), 12, fill=kc)
    sp = (w * 0.25, 24 + 3 * 96, w * 0.75, 24 + 3 * 96 + 80)
    col = tuple(int(255 * (1 - hot) + c_ * hot) for c_ in COR)
    d.rounded_rectangle(sp, 12, fill=(col if not blank else (229, 231, 235)) + (255,), outline=COR + (255,) if hot > 0.3 else None, width=5)
    if not blank:
        t = text_img('مسافة', 700, 34, WH if hot > 0.5 else GRY); c.alpha_composite(t, (int((sp[0] + sp[2]) / 2 - t.width / 2), int(sp[1] + 40 - t.height / 2)))
    if arrows:
        for s in (-1, 1):
            x = (sp[0] + sp[2]) / 2 + s * 150; y = sp[1] + 40
            d.polygon([(x + s * 26, y), (x - s * 6, y - 22), (x - s * 6, y + 22)], fill=WH + (255,))
    return shadowed(c), sp
def finger(fr, x, y, press=False):
    d = ImageDraw.Draw(fr); r = 40 if press else 34
    d.ellipse((x - r, y - r, x + r, y + r), fill=NAV + (130,), outline=WH + (255,), width=5)

H1 = text_img('تبي تعدّل حرف في نص طويل…', 900, 66, INK); H2 = text_img('والمؤشر مو راضي يضبط؟', 900, 76, COR)
KB0, SP0 = keyboard()
def s_1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG); put(fr, H1, W / 2, 300); put(fr, H2, W / 2, 420)
    jumps = [0.1, 0.95, 0.4, 0.8, 0.15, 0.6]; j = jumps[int(t / 0.35) % 6] if t > 0.2 else 0.5
    put(fr, textbox(j), W / 2, 700)
    if t > 0.2: finger(fr, W / 2 - 430 + (860 - 40 - TXI.width) + TXI.width * (1 - j), 700, True)
    put(fr, KB0, W / 2, 1120)
    if t > 0.35 * D: put(fr, pill('يجنّن!', RED), W / 2, 1480, smooth(prog(t, 0.35 * D, 0.35 * D + 0.3)))
    add_me(fr, t, D, 'R', 0.0); stripl(fr, 5); trans(fr, t, D, tin=False); return fr

def mouse_icon(s=150, col=COR):
    S = 3; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0.25 * n, 0.08 * n, 0.75 * n, 0.92 * n), 0.25 * n, outline=col + (255,), width=int(0.07 * n)); d.line((0.5 * n, 0.12 * n, 0.5 * n, 0.4 * n), fill=col + (255,), width=int(0.06 * n))
    return im.resize((s, s), Image.LANCZOS)
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('كيبورد جوالك فيه', 900, 84, INK), W / 2, 330, t, 0.1, 0.5)
    appear(fr, text_img('ماوس مخفي!', 900, 110, COR), W / 2, 470, t, 0.4, 0.5, kind='pop')
    hot = 0.5 + 0.5 * math.sin(t * 6) if t > 0.8 else 0
    kb, sp = keyboard(hot=hot); put(fr, kb, W / 2, 1050, smooth(prog(t, 0.3, 0.7)))
    a = smooth(prog(t, 0.9, 1.3))
    if a > 0: put(fr, mouse_icon(170), W / 2, 760, a, 0.7 + 0.3 * back(prog(t, 0.9, 1.4)))
    add_bot(fr, t, D, 'L'); stripl(fr, t); trans(fr, t, D); return fr

def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('آيفون', (17, 24, 39)), W / 2, 260, t, 0.1, 0.4)
    appear(fr, text_img('اضغط مطوّل على المسافة', 900, 66, INK), W / 2, 370, t, 0.2, 0.5)
    hold = 0.3 * D; blank = t > hold + 0.5
    m = clamp((t - hold - 0.7) / (0.45 * D)); frac = 0.5 + 0.45 * math.sin(m * math.pi * 1.5) if blank else 0.5
    put(fr, textbox(frac), W / 2, 620, smooth(prog(t, 0.2, 0.6)))
    kb, sp = keyboard(blank=blank, hot=smooth(prog(t, hold, hold + 0.5)) if not blank else 0)
    put(fr, kb, W / 2, 1080, smooth(prog(t, 0.3, 0.7)))
    if t > hold:
        fx = W / 2 + (frac - 0.5) * -600 if blank else W / 2; fy = 1080 - 220 + (sp[1] + sp[3]) / 2 if not blank else 1080 + 20 * math.sin(m * 9)
        finger(fr, fx, fy, True)
    if blank: put(fr, pill('صار ماوس! حرّك إصبعك', COR), W / 2, 1440, smooth(prog(t, hold + 0.5, hold + 0.9)))
    add_bot(fr, t, D, 'L'); stripl(fr, t); trans(fr, t, D); return fr

def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('أندرويد • كيبورد جوجل', GRN), W / 2, 260, t, 0.1, 0.4)
    appear(fr, text_img('اسحب على المسافة', 900, 70, INK), W / 2, 370, t, 0.2, 0.5)
    m = clamp((t - 0.25 * D) / (0.6 * D)); frac = 0.5 + 0.42 * math.sin(m * math.pi * 2) if t > 0.25 * D else 0.5
    put(fr, textbox(frac), W / 2, 620, smooth(prog(t, 0.2, 0.6)))
    kb, sp = keyboard(hot=0.8 if t > 0.25 * D else 0, arrows=True); put(fr, kb, W / 2, 1080, smooth(prog(t, 0.3, 0.7)))
    if t > 0.25 * D: finger(fr, W / 2 + (frac - 0.5) * -420, 1080 - 220 + (sp[1] + sp[3]) / 2, True)
    appear(fr, pill('يمين ويسار ← →'.replace(' ← →', ''), GRN), W / 2, 1440, t, 0.3 * D, 0.4)
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('تعديل دقيق…', 900, 96, INK), W / 2, 360, t, 0.1, 0.5)
    appear(fr, text_img('بدون ما تتعب!', 900, 110, COR), W / 2, 500, t, 0.45 * D, 0.5)
    put(fr, textbox(0.62, hl=(0.3, 0.62) if t > 0.3 * D else None), W / 2, 820, smooth(prog(t, 0.2, 0.6)))
    if t > 0.6 * D: put(fr, CHK, W / 2, 1100, smooth(prog(t, 0.6 * D, 0.6 * D + 0.3)), 2.0)
    add_me(fr, t, D, 'L', 0.3); stripl(fr, t); trans(fr, t, D); return fr

def opt(txt, col):
    c = rrect(400, 200, 44, WH, 255, outline=col + (255,), ow=6); tx = text_img(txt, 900, 56, col); c.alpha_composite(tx, ((400 - tx.width) // 2, (200 - tx.height) // 2)); return shadowed(c)
OA = opt('أيوه أعرفها', GRN); OB = opt('أول مرة!', COR)
def s_6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('كنت تعرف هالحيلة؟', 900, 96, INK), W / 2, 380, t, 0.1, 0.5)
    put(fr, OA, W / 2 + 225, 720 + float_y(t, 0), smooth(prog(t, 0.4, 0.8)), 0.8 + 0.2 * back(prog(t, 0.4, 0.9)))
    put(fr, OB, W / 2 - 225, 720 + float_y(t, 1), smooth(prog(t, 0.6, 1.0)), 0.8 + 0.2 * back(prog(t, 0.6, 1.1)))
    appear(fr, pill('اكتب لي في التعليقات', COR), W / 2, 1020, t, 0.35 * D, 0.5)
    appear(fr, text_img('وتابعنا لحيلة بكرة!', 900, 70, NAV), W / 2, 1200, t, 0.65 * D, 0.5)
    add_bot(fr, t, D, 'R'); add_me(fr, t, D, 'L', 0.5); stripl(fr, t); trans(fr, t, D); return fr

def cover(): return s_1(0.0, 10)
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_6, 's7': s_close}
if sys.argv[1] == 'still':
    n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/cu_{n}_{t}.jpg', quality=85)
elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_cursor.jpg', quality=92)
else:
    for a in sys.argv[2:]:
        n, D = a.split('='); render(n, SC[n], float(D), out=OUTD)
