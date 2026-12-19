import sys, math, json, random
# soft lemon + green + navy + orange (new palette) — faint "؟ ✓" pattern background
PAL = ((251, 250, 232), (21, 128, 61), (30, 41, 59), (20, 28, 40), (98, 104, 92), (226, 224, 196), (236, 247, 214), (190, 200, 140))
HTAG = 'FOR TEACHERS'; FIRST = 's1'; OUT = 'qzscenes'; CTA_T = [1.2, 2.8, 4.2]
exec(open('/home/claude/work/base.py').read())
TAG = 'للمعلمين'
ORG = (234, 88, 12); RED = (220, 38, 38); BLU = (37, 99, 235)

def make_bg6():
    b = Image.new('RGBA', (W, H), CRM + (255,)); r = random.Random(7)
    q = text_img('؟', 800, 90, COR + (255,));
    for k in range(26):
        x = r.randint(0, W); y = r.randint(0, H); g = q if k % 2 else check(70, ORG)
        g = g.rotate(r.randint(-25, 25), expand=True, resample=Image.BICUBIC); a = g.getchannel('A').point(lambda v: int(v * 0.07)); g = g.copy(); g.putalpha(a)
        b.alpha_composite(g, (x - g.width // 2 if x > g.width else 0, y - g.height // 2 if y > g.height else 0))
    gl = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(gl); gd.ellipse((W - 650, -250, W + 250, 650), fill=255); gd.ellipse((-350, 1250, 550, 2150), fill=230)
    blob = Image.new('RGBA', (W, H), (250, 204, 21, 0)); blob.putalpha(gl.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.22)))
    b.alpha_composite(blob); return b
BGV = make_bg6()

def phone_quiz(t=0, picked=-1, big=False, timer=False, acc=COR, score=None, w=520, h=980):
    c = rrect(w, h, 60, NAV); s = rrect(w - 36, h - 36, 46, WHT); d = ImageDraw.Draw(s)
    sw = w - 36; d.rounded_rectangle((sw / 2 - 60, 16, sw / 2 + 60, 30), 7, fill=(30, 41, 59, 255))
    tx = text_img('السؤال 3 من 10', 700, 30, GRY); s.alpha_composite(tx, (sw - 40 - tx.width, 60))
    d.rounded_rectangle((30, 120, sw - 30, 134), 7, fill=PAL[5] + (255,)); d.rounded_rectangle((sw - 30 - (sw - 60) * 0.3, 120, sw - 30, 134), 7, fill=acc + (255,))
    if timer:
        tm = rrect(130, 56, 28, ORG); tt = text_img('0:45', 800, 30, WHT, rtl=False); tm.alpha_composite(tt, ((130 - tt.width) // 2, (56 - tt.height) // 2)); s.alpha_composite(tm, (30, 52))
    qs = 'كم عدد أضلاع المثلث؟'; q = text_img(qs, 800, 44 if big else 38, INK); s.alpha_composite(q, (sw - 40 - q.width, 180))
    opts = ['4', '3', '5', '6']
    for i, o in enumerate(opts):
        y = 290 + i * 118; good = (i == 1)
        if picked == i: fill, oc, fg = ((220, 252, 231) if good else (254, 226, 226)), (GRN_ if good else RED), INK
        else: fill, oc, fg = WHT, LINE, INK
        d.rounded_rectangle((30, y, sw - 30, y + 96), 24, fill=fill + (255,), outline=oc + (255,), width=4)
        ot = text_img(o, 800, 52 if big else 44, fg, rtl=False); s.alpha_composite(ot, (sw - 70 - ot.width, y + (96 - ot.height) // 2))
        d.ellipse((50, y + 28, 90, y + 68), outline=oc + (255,), width=4)
        if picked == i and good: s.alpha_composite(check(40, GRN_), (50, y + 28))
    if score:
        sc = rrect(sw - 60, 110, 30, acc); st = text_img(score, 900, 54, WHT); sc.alpha_composite(st, ((sw - 60 - st.width) // 2, (110 - st.height) // 2)); s.alpha_composite(sc, (30, h - 36 - 140))
    c.alpha_composite(s, (18, 18)); return shadowed(c, 60, 12, 45)
GRN_ = (22, 163, 74)

def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('اختبار تفاعلي', 900, 110, INK), W / 2, 290, t, 0.2, 0.6)
    appear(fr, text_img('يصحّح نفسه!', 900, 96, COR), W / 2, 420, t, 0.8, 0.6)
    tap = D * 0.38; a = smooth(prog(t, 0.6, 1.3))
    sc = None
    if t > tap + 1.0:
        k = int(clamp((t - tap - 1.0) / 1.2) * 9); sc = f'درجتك {k} من 10'
    put(fr, phone_quiz(picked=1 if t > tap else -1, score=sc), W / 2, 1000, a, 0.92 + 0.08 * a)
    if tap - 0.8 < t < tap + 0.5:
        q = smooth(prog(t, tap - 0.8, tap)); hx = W / 2 + 120 + 80 * (1 - q); hy = 1000 - 120 + 70 * (1 - q) - 100
        r = 26 + (10 * math.sin(math.pi * clamp((t - tap) / 0.4)) if t > tap else 0)
        ImageDraw.Draw(fr).ellipse((hx - r, hy - r, hx + r, hy + r), fill=NAV + (150,), outline=WHT + (255,), width=4)
    appear(fr, pill('بدون ولا سطر برمجة', NAV), W / 2, 1560, t, D * 0.72, 0.5)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

def tool_menu(sel):
    c = rrect(620, 420, 34, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    tx = text_img('الأدوات', 800, 40, GRY); c.alpha_composite(tx, (620 - 40 - tx.width, 26))
    items = [('Deep Research', 'D'), ('Canvas', 'C'), ('Image', 'I')]
    for i, (nm, L) in enumerate(items):
        y = 100 + i * 100; on = (i == 1 and sel)
        if on: d.rounded_rectangle((20, y, 600, y + 86), 24, fill=PAL[6] + (255,), outline=COR + (255,), width=4)
        m = mono(L, COR if i == 1 else GRY, 60); c.alpha_composite(m, (620 - 50 - 60, y + 13))
        nt = text_img(nm, 800 if i == 1 else 600, 40, INK, rtl=False); c.alpha_composite(nt, (620 - 130 - nt.width, y + (86 - nt.height) // 2))
        if on: c.alpha_composite(check(46, GRN_), (40, y + 20))
    return shadowed(c, 34, 8, 30)
TM0 = tool_menu(False); TM1 = tool_menu(True)
GT = tile('G', BLU, 'Gemini', 170)
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('افتح Gemini', 900, 100, INK), W / 2, 290, t, 0.2, 0.6)
    a = smooth(prog(t, 0.3, 0.9)); put(fr, GT, W / 2, 560 + float_y(t, 0), a, 0.9 + 0.1 * a)
    appear(fr, text_img('واختر أداة Canvas', 800, 66, COR), W / 2, 790, t, D * 0.42, 0.6)
    tap = D * 0.62; b = smooth(prog(t, D * 0.45, D * 0.45 + 0.6))
    put(fr, TM1 if t > tap else TM0, W / 2, 1150, b, 1, 30 * (1 - b))
    if tap - 0.8 < t < tap + 0.5:
        q = smooth(prog(t, tap - 0.8, tap)); hx = W / 2 + 60 + 120 * (1 - q); hy = 1150 + 20 + 120 * (1 - q)
        r = 26 + (10 * math.sin(math.pi * clamp((t - tap) / 0.4)) if t > tap else 0)
        ImageDraw.Draw(fr).ellipse((hx - r, hy - r, hx + r, hy + r), fill=NAV + (150,), outline=WHT + (255,), width=4)
    stripl(fr, t); trans(fr, t, D); return fr

def file_chip():
    c = rrect(380, 120, 30, WHT, 255, outline=ORG + (255,), ow=4); d = ImageDraw.Draw(c)
    d.rounded_rectangle((300, 20, 360, 100), 10, fill=ORG + (255,)); pt = text_img('PDF', 800, 22, WHT, rtl=False); c.alpha_composite(pt, (330 - pt.width // 2, 48))
    nt = text_img('درس العلوم', 800, 40, INK); c.alpha_composite(nt, (280 - nt.width, (120 - nt.height) // 2)); return shadowed(c, 30, 6, 25)
FC = file_chip()
P = 'سوّ اختبار تفاعلي من 10 أسئلة اختيار من متعدد، للصف الخامس، يصحّح كل إجابة فورًا، ويعرض الدرجة في النهاية'
def prompt_box(n):
    full = para_img(P, 700, 44, INK, 800); s = P[:max(n, 2)]; p = para_img(s, 700, 44, INK, 800)
    b = rrect(900, full.height + 160, 40, WHT, 255, outline=NAV + (255,), ow=4); b.alpha_composite(p, (900 - 40 - p.width, 36))
    sb = rrect(84, 84, 42, COR); dd = ImageDraw.Draw(sb); dd.polygon([(26, 42), (62, 22), (62, 62)], fill=WHT + (255,)); b.alpha_composite(sb, (30, b.height - 110))
    return shadowed(b, 40, 8, 30)
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('ارفع الدرس واكتب', 900, 96, INK), W / 2, 290, t, 0.2, 0.6)
    q = smooth(prog(t, 0.4, 0.9)); f = smooth(prog(t, 1.3, 2.0))
    put(fr, FC, W / 2 + 220 - 120 * f, 520 + 120 * f, q, 1 - 0.15 * f)
    t0 = D * 0.2; t1 = D * 0.88; n = int(len(P) * clamp((t - t0) / (t1 - t0)))
    put(fr, prompt_box(n), W / 2, 1000, smooth(prog(t, 1.2, 1.8)), 1, 30 * (1 - smooth(prog(t, 1.2, 1.8))))
    stripl(fr, t); trans(fr, t, D); return fr

EDITS = [('كبّر الخط', 'big'), ('أضف مؤقت', 'timer'), ('غيّر الألوان', 'color')]
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('جرّبه وعدّل بكلامك', 900, 92, INK), W / 2, 290, t, 0.2, 0.6)
    T = [D * 0.42, D * 0.6, D * 0.78]
    big = t > T[0] + 0.4; tim = t > T[1] + 0.4; acc = BLU if t > T[2] + 0.4 else COR
    a = smooth(prog(t, 0.5, 1.1)); put(fr, phone_quiz(picked=1, big=big, timer=tim, acc=acc), W / 2 - 170, 1040, a, 0.85)
    for i, (lab, _) in enumerate(EDITS):
        p = smooth(prog(t, T[i], T[i] + 0.45))
        if p <= 0: continue
        done = t > T[i] + 0.4
        bb = bubble(lab, COR if done else WHT, WHT if done else INK); bb = shadowed(bb, 26, 6, 25)
        put(fr, bb, W / 2 + 300, 700 + i * 190, p, 1, 20 * (1 - p))
    stripl(fr, t); trans(fr, t, D); return fr

def share_btn(pressed):
    tx = text_img('مشاركة', 800, 46, WHT if pressed else NAV); b = rrect(tx.width + 170, 100, 50, COR if pressed else WHT, 255, outline=COR + (255,), ow=4)
    b.alpha_composite(share_icon(56, WHT if pressed else COR), (tx.width + 90, 22)); b.alpha_composite(tx, (40, (100 - tx.height) // 2)); return shadowed(b, 50, 6, 25)
SB0 = share_btn(False); SB1 = share_btn(True)
def link_chip(copied):
    tx = text_img('g.co/gemini/share/…', 700, 38, NAV, rtl=False); c = rrect(tx.width + 260, 96, 48, WHT, 255, outline=(GRN_ if copied else LINE) + (255,), ow=4)
    c.alpha_composite(tx, (40, (96 - tx.height) // 2))
    lb = text_img('تم النسخ' if copied else 'نسخ الرابط', 800, 32, WHT); p = rrect(lb.width + 36, 64, 32, GRN_ if copied else NAV); p.alpha_composite(lb, (18, (64 - lb.height) // 2)); c.alpha_composite(p, (c.width - p.width - 16, 16))
    return shadowed(c, 48, 6, 25)
LC0 = link_chip(False); LC1 = link_chip(True)
def boy(col, size=170):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.32 * n, 0.08 * n, 0.68 * n, 0.44 * n), fill=col + (255,)); d.pieslice((0.12 * n, 0.5 * n, 0.88 * n, 1.3 * n), 180, 360, fill=col + (255,))
    return im.resize((size, size), Image.LANCZOS)
STU = [boy(c) for c in (BLU, ORG, COR)]
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('وإذا جهز', 900, 100, INK), W / 2, 290, t, 0.2, 0.6)
    tap = D * 0.25; put(fr, SB1 if t > tap else SB0, W / 2, 500, smooth(prog(t, 0.4, 0.9)))
    cp = D * 0.5; b = smooth(prog(t, tap + 0.3, tap + 0.8)); put(fr, LC1 if t > cp else LC0, W / 2, 700, b, 1, 20 * (1 - b))
    s0 = D * 0.7
    for i, im in enumerate(STU):
        x = W / 2 + 300 - i * 300; p = smooth(prog(t, s0 + i * 0.2, s0 + 0.5 + i * 0.2))
        if p <= 0: continue
        dash_path(fr, [(W / 2, 760), (x, 1000)], p)
        put(fr, im, x, 1130, p, 0.9 + 0.1 * p)
        if t > s0 + 0.8 + i * 0.2: put(fr, check(56, GRN_), x + 60, 1060, smooth(prog(t, s0 + 0.8 + i * 0.2, s0 + 1.1 + i * 0.2)))
    appear(fr, text_img('وأرسله لطلابك', 800, 66, COR), W / 2, 1380, t, s0, 0.6)
    stripl(fr, t); trans(fr, t, D); return fr

def tip_card(icon, title, sub, col):
    c = rrect(920, 280, 36, WHT, 255, outline=col + (255,), ow=4)
    cir = rrect(140, 140, 70, col); cir.alpha_composite(icon, ((140 - icon.width) // 2, (140 - icon.height) // 2)); c.alpha_composite(cir, (920 - 40 - 140, 40))
    a = text_img(title, 800, 50, INK); c.alpha_composite(a, (920 - 210 - a.width, 50))
    sp = para_img(sub, 600, 34, GRY, 640); c.alpha_composite(sp, (920 - 200 - sp.width, 130)); return shadowed(c, 36, 8, 30)
def mag(size=90):
    S = 3; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0.08 * n, 0.08 * n, 0.66 * n, 0.66 * n), outline=WHT + (255,), width=12 * S); d.line((0.58 * n, 0.58 * n, 0.9 * n, 0.9 * n), fill=WHT + (255,), width=16 * S)
    return im.resize((size, size), Image.LANCZOS)
TC1 = tip_card(mag(), 'راجع قبل ما ترسل', 'الأسئلة والإجابات الصحيحة', COR)
TC2 = tip_card(boy(WHT, 100), 'استخدم حسابك الشخصي', 'حسابات المدارس ممكن ما تسمح بالمشاركة', ORG)
def s_6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحة مهمة', 900, 100, INK), W / 2, 300, t, 0.2, 0.6)
    a = smooth(prog(t, 0.6, 1.2)); put(fr, TC1, W / 2 + (1 - a) * 200, 640, a)
    b = smooth(prog(t, D * 0.42, D * 0.42 + 0.6)); put(fr, TC2, W / 2 - (1 - b) * 200, 1000, b)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('معلومة تستاهل تنتشر!', 900, 84, INK); CT2 = text_img('شاركه مع كل معلم', 800, 58, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('اختبار تفاعلي لطلابك', 900, 90, INK), W / 2, 300)
    put(fr, text_img('في دقايق!', 900, 130, COR), W / 2, 440)
    put(fr, phone_quiz(picked=1, score='درجتك 9 من 10').resize((390, 645), Image.LANCZOS), W / 2 + 170, 1010)
    put(fr, GT, W / 2 - 250, 820); put(fr, bubble('يصحّح نفسه', ORG, WHT), W / 2 - 250, 1120)
    put(fr, pill('بدون ولا سطر برمجة', NAV), W / 2, 1500); put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_6, 's7': s_cta, 's8': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/qz_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_qz.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
