import sys, math, json
# warm cream + coral + deep navy — "concentric sound arcs" background, pipeline tracker
PAL = ((253, 247, 238), (232, 90, 60), (22, 36, 72), (20, 26, 48), (110, 100, 92), (236, 222, 205), (250, 236, 220), (225, 150, 110))
HTAG = 'HOW IT WORKS'; FIRST = 's1'; OUT = 'vascenes'; CTA_T = [1.1, 2.6, 4.0]
exec(open('/home/claude/work/base.py').read())
TAG = 'كيف يفهم كلامك؟'
AMB = (245, 158, 11); RED = (220, 38, 38); GRN = (22, 150, 100); BLU = (37, 99, 235)

def make_bg8():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for k in range(1, 12):
        r = k * 120; d.arc((W - r, H - r, W + r, H + r), 180, 270, fill=GRIDC + (20,), width=3)
        r2 = k * 95; d.arc((-r2, -r2 + 200, r2, r2 + 200), 0, 90, fill=GRIDC + (14,), width=2)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-300, 900, 600, 1800), fill=200); gd.ellipse((W - 380, -200, W + 300, 500), fill=210)
    blob = Image.new('RGBA', (W, H), COR + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.10)))
    b.alpha_composite(blob); return b
BGV = make_bg8()

def chip(txt, col, fg=WHT, size=36, w=800):
    tx = text_img(txt, w, size, fg); c = rrect(tx.width + 50, tx.height + 34, (tx.height + 34) // 2, col); c.alpha_composite(tx, (25, 17)); return shadowed(c, 38, 6, 25)
STAGES = ['التنبيه', 'صوت إلى نص', 'فهم المعنى', 'التنفيذ والرد']
def tracker(fr, t, active):
    # RTL pipeline: station 0 on the right
    d = ImageDraw.Draw(fr); y = 230; xs = [W - 150 - i * 260 for i in range(4)]
    d.line((xs[-1], y, xs[0], y), fill=LINE + (255,), width=8)
    q = smooth(prog(t, 0.2, 0.9)); xa = xs[max(0, active - 1)] + (xs[active] - xs[max(0, active - 1)]) * q
    d.line((xa, y, xs[0], y), fill=COR + (255,), width=8)
    for i, x in enumerate(xs):
        on = i < active or (i == active and q > 0.6); col = COR if on else LINE
        r = 26 if i != active else 30
        d.ellipse((x - r, y - r, x + r, y + r), fill=(col if on else WHT) + (255,), outline=col + (255,), width=6)
        if i < active: fr.alpha_composite(check(36, COR), (int(x - 18), int(y - 18)))
        tx = text_img(STAGES[i], 800 if i == active else 600, 28, INK if i == active else GRY); fr.alpha_composite(tx, (int(x - tx.width / 2), y + 42))

def phone_frame(w=380, h=700, scr=WHT):
    im = rrect(w, h, 56, NAV); s = rrect(w - 28, h - 28, 44, scr); im.alpha_composite(s, (14, 14))
    ImageDraw.Draw(im).rounded_rectangle((w / 2 - 50, 28, w / 2 + 50, 44), 8, fill=NAV + (255,)); return im
def wave(fr, cx, cy, t, a, n=15, gap=40, hmax=50, col=None, still=False):
    d = ImageDraw.Draw(fr); col = col or COR
    for k in range(n):
        h = 12 + hmax * abs(math.sin((0 if still else t * 2.0) + k * 0.7)) * (0.6 + 0.4 * math.sin(k * 1.3)); x = cx - (n - 1) * gap / 2 + k * gap
        d.rounded_rectangle((x - 8, cy - h, x + 8, cy + h), 8, fill=col + (int(220 * a),))
def rings(fr, cx, cy, t, a, r0=120, span=180, col=None):
    d = ImageDraw.Draw(fr); col = col or COR
    for k in range(3):
        q = (t * 0.35 + k / 3) % 1.0; r = r0 + span * q
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col + (int(110 * (1 - q) * a),), width=5)
def sbub(txt, col, fg=WHT, size=40, maxw=700):
    p = para_img(txt, 700, size, fg, maxw); b = rrect(p.width + 56, p.height + 44, 34, col); b.alpha_composite(p, (28, 22)); return shadowed(b, 34, 6, 25)
REQ = 'ذكّرني بكرة الساعة 7 بالاجتماع'
def bell(size=90, col=None):
    col = col or COR; S = 4; n = 100 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.pieslice((22 * S, 14 * S, 78 * S, 80 * S), 180, 360, fill=col + (255,)); d.rectangle((22 * S, 46 * S, 78 * S, 72 * S), fill=col + (255,))
    d.polygon([(22 * S, 70 * S), (78 * S, 70 * S), (88 * S, 80 * S), (12 * S, 80 * S)], fill=col + (255,)); d.ellipse((42 * S, 80 * S, 58 * S, 94 * S), fill=col + (255,))
    return im.resize((size, size), Image.LANCZOS)
def reminder_card(w=320):
    c = rrect(w, 190, 28, (255, 241, 236), 255, outline=COR + (255,), ow=3)
    c.alpha_composite(bell(64), (w - 84, 22)); a = text_img('تذكير', 800, 36, COR); c.alpha_composite(a, (w - 100 - a.width, 30))
    b = text_img('الاجتماع', 800, 40, INK); c.alpha_composite(b, (w - 30 - b.width, 92)); e = text_img('بكرة 7:00', 600, 30, GRY); c.alpha_composite(e, (w - 30 - e.width, 140))
    return c
REM = reminder_card()
def phone_with(t, rem_a):
    im = phone_frame()
    if rem_a > 0:
        r = REM.copy(); r.putalpha(r.getchannel('A').point(lambda v: int(v * rem_a))); im.alpha_composite(r, ((380 - r.width) // 2, 250))
    return shadowed(im, 56, 10, 35)

def s_1(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('تكلّم… ويفهمك!', 900, 100, INK), W / 2, 290, t, 0.2, 0.6)
    a = smooth(prog(t, 0.4, 1.0)); px = W / 2 - 200
    put(fr, phone_with(t, smooth(prog(t, D * 0.45, D * 0.45 + 0.6))), px, 1000, a, 0.95)
    b = smooth(prog(t, 0.8, 1.3)); put(fr, sbub(REQ, NAV, size=40, maxw=420), W / 2 + 230, 640, b, 1, 18 * (1 - b))
    if b > 0: wave(fr, W / 2 + 230, 820, t, b * (1 - smooth(prog(t, D * 0.45, D * 0.5))), n=9, gap=34, hmax=30)
    if t > D * 0.5 + 0.4: put(fr, check(80, GRN), px + 150, 760, smooth(prog(t, D * 0.5 + 0.4, D * 0.5 + 0.8)))
    appear(fr, text_img('طيب… كيف؟', 900, 92, COR), W / 2, 1520, t, D * 0.68, 0.6)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr

def ear_dot(fr, cx, cy, t, on):
    d = ImageDraw.Draw(fr); r = 18 + (4 * math.sin(t * 2) if not on else 0)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=((RED if on else (180, 170, 160)) + (255,)))
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG); tracker(fr, t, 0)
    appear(fr, text_img('عبارة التنبيه', 900, 100, INK), W / 2, 420, t, 0.3, 0.6)
    a = smooth(prog(t, 0.5, 1.1)); px = W / 2 + 190; on = t > D * 0.62
    ph = phone_frame(scr=(245, 240, 232) if not on else WHT); put(fr, shadowed(ph, 56, 10, 35), px, 1080, a, 0.9)
    if a > 0.5:
        ear_dot(fr, px, 960, t, on)
        lab = text_img('يسجّل…' if on else 'ينتظر', 700, 36, RED if on else GRY); put(fr, lab, px, 1150, a)
        if on: rings(fr, px, 960, t, smooth(prog(t, D * 0.62, D * 0.62 + 0.4)), 40, 120, RED)
    appear(fr, chip('عبارة وحدة بس', NAV), W / 2 - 230, 760, t, D * 0.18, 0.5)
    appear(fr, chip('مثل اسم المساعد', COR), W / 2 - 230, 900, t, D * 0.28, 0.5)
    appear(fr, chip('تتعرّف داخل الجهاز', GRN), W / 2 - 230, 1040, t, D * 0.42, 0.5)
    appear(fr, text_img('أول ما يسمعها… يبدأ يسجّل طلبك', 800, 52, COR), W / 2, 1560, t, D * 0.62, 0.5)
    stripl(fr, t); trans(fr, t, D); return fr

def ai_box(size=260):
    c = rrect(size, size, 50, NAV); d = ImageDraw.Draw(c)
    for k in range(5):
        y = 60 + k * 36; d.line((40, y, size - 40, y), fill=(255, 255, 255, 40), width=2)
    nodes = [(80, 90), (80, 170), (130, 70), (130, 130), (130, 190), (180, 100), (180, 160)]
    for (x1, y1) in nodes[:2]:
        for (x2, y2) in nodes[2:5]: d.line((x1, y1, x2, y2), fill=(255, 255, 255, 120), width=3)
    for (x1, y1) in nodes[2:5]:
        for (x2, y2) in nodes[5:]: d.line((x1, y1, x2, y2), fill=(255, 255, 255, 120), width=3)
    for (x, y) in nodes: d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=COR + (255,))
    tx = text_img('AI', 900, 40, WHT, rtl=False); c.alpha_composite(tx, ((size - tx.width) // 2, size - 58)); return shadowed(c, 50, 8, 30)
AIB = ai_box()
def arrow_d(col, h=100):
    im = Image.new('RGBA', (60, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((30, 6, 30, h - 34), fill=col + (255,), width=10); d.polygon([(30, h), (6, h - 38), (54, h - 38)], fill=col + (255,)); return im
ARD = arrow_d(COR)
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG); tracker(fr, t, 1)
    appear(fr, text_img('صوتك يتحوّل لكلمات', 900, 92, INK), W / 2, 420, t, 0.3, 0.6)
    a = smooth(prog(t, 0.5, 1.0))
    if a > 0:
        c = rrect(860, 200, 40, WHT, 255, outline=LINE + (255,), ow=3); put(fr, shadowed(c, 40, 8, 25), W / 2, 640, a)
        wave(fr, W / 2, 640, t, a, n=19, gap=40, hmax=60)
    appear(fr, chip('موجات صوتية', NAV), W / 2, 790, t, 0.9, 0.5)
    b = smooth(prog(t, D * 0.3, D * 0.3 + 0.5))
    if b > 0: put(fr, ARD, W / 2, 900, b)
    c2 = smooth(prog(t, D * 0.32, D * 0.32 + 0.6))
    if c2 > 0:
        put(fr, AIB, W / 2, 1110, c2, 0.9 + 0.1 * c2)
        rings(fr, W / 2, 1110, t, c2 * 0.6, 150, 90)
    appear(fr, chip('متدرّب على آلاف الساعات من الكلام', COR, size=32), W / 2, 1300, t, D * 0.42, 0.5)
    b2 = smooth(prog(t, D * 0.62, D * 0.62 + 0.4))
    if b2 > 0:
        n = int(len(REQ) * clamp((t - D * 0.64) / 1.6)); s = REQ[:max(1, n)]
        c = rrect(860, 130, 34, WHT, 255, outline=COR + (255,), ow=4); tx = text_img(s, 800, 46, INK); c.alpha_composite(tx, (860 - 40 - tx.width, (130 - tx.height) // 2))
        put(fr, shadowed(c, 34, 8, 25), W / 2, 1490, b2)
    stripl(fr, t); trans(fr, t, D); return fr

PARTS = [('ذكّرني', 'وش تبي؟', 'تذكير', COR), ('بكرة الساعة 7', 'متى؟', 'بكرة 7:00', BLU), ('بالاجتماع', 'عن وش؟', 'الاجتماع', GRN)]
def slot(q, a, col, fill):
    w = 300; c = rrect(w, 230, 34, WHT, 255, outline=col + (255,), ow=4)
    qt = text_img(q, 800, 40, col); c.alpha_composite(qt, ((w - qt.width) // 2, 24))
    ImageDraw.Draw(c).line((30, 92, w - 30, 92), fill=LINE + (255,), width=3)
    if fill > 0:
        at = text_img(a, 800, 42, INK); at.putalpha(at.getchannel('A').point(lambda v: int(v * fill))); c.alpha_composite(at, ((w - at.width) // 2, 130))
    return shadowed(c, 34, 8, 25)
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG); tracker(fr, t, 2)
    appear(fr, text_img('الأهم: فهم المعنى!', 900, 96, INK), W / 2, 420, t, 0.3, 0.6)
    # sentence pieces (RTL order right->left)
    xs0 = [W / 2 + 290, W / 2 - 10, W / 2 - 320]; xs1 = [W / 2 + 320, W / 2, W / 2 - 320]
    for i, (w, q, a, col) in enumerate(PARTS):
        t0 = D * 0.22 + i * D * 0.2
        m = smooth(prog(t, t0, t0 + 0.8)); x = xs0[i] + (xs1[i] - xs0[i]) * m; y = 650 + (920 - 650) * m
        tx = text_img(w, 800, 42, WHT); c = rrect(tx.width + 40, tx.height + 30, 26, col if m > 0 else NAV); c.alpha_composite(tx, (20, 15))
        put(fr, shadowed(c, 26, 6, 20), x, y, smooth(prog(t, 0.6, 1.1)) * (1 - smooth(prog(t, t0 + 0.6, t0 + 0.9))))
        put(fr, slot(q, a, col, smooth(prog(t, t0 + 0.6, t0 + 1.0))), xs1[i], 1160, smooth(prog(t, 0.9 + i * 0.15, 1.4 + i * 0.15)))
    appear(fr, chip('من جملة عادية… لأمر واضح', NAV), W / 2, 1450, t, D * 0.8, 0.5)
    stripl(fr, t); trans(fr, t, D); return fr

def spk(size=120, col=None):
    col = col or NAV; S = 4; n = size * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0.1 * n, 0.36 * n, 0.32 * n, 0.64 * n), fill=col + (255,)); d.polygon([(0.3 * n, 0.36 * n), (0.56 * n, 0.14 * n), (0.56 * n, 0.86 * n), (0.3 * n, 0.64 * n)], fill=col + (255,))
    for k, r in enumerate((0.18, 0.3)): d.arc((0.56 * n - r * n, 0.5 * n - r * n, 0.56 * n + r * n, 0.5 * n + r * n), -45, 45, fill=col + (255,), width=int(0.05 * n))
    return im.resize((size, size), Image.LANCZOS)
SPK = spk()
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG); tracker(fr, t, 3)
    appear(fr, text_img('ينفّذ… ويرد عليك', 900, 96, INK), W / 2, 420, t, 0.3, 0.6)
    a = smooth(prog(t, 0.5, 1.1)); px = W / 2 + 210
    put(fr, phone_with(t, smooth(prog(t, 0.9, 1.5))), px, 1000, a, 0.85)
    if t > 1.7: put(fr, check(70, GRN), px + 130, 790, smooth(prog(t, 1.7, 2.1)))
    b = smooth(prog(t, D * 0.25, D * 0.25 + 0.5))
    if b > 0:
        put(fr, SPK, W / 2 - 250, 700, b); wave(fr, W / 2 - 250, 860, t, b, n=7, gap=32, hmax=28, col=NAV)
        put(fr, sbub('تم! بذكّرك بكرة الساعة 7', COR, size=36, maxw=380), W / 2 - 250, 1010, b, 1, 14 * (1 - b))
    appear(fr, chip('صوت مولّد من النص', NAV, size=32), W / 2 - 250, 1180, t, D * 0.38, 0.5)
    c = smooth(prog(t, D * 0.62, D * 0.62 + 0.6))
    if c > 0:
        tx = text_img('كل هذا في ثانية أو ثانيتين!', 900, 62, COR); put(fr, tx, W / 2, 1530, c, 0.9 + 0.1 * c)
    side_photo(fr, t, 1370, D * 0.45, x=110)
    stripl(fr, t); trans(fr, t, D); return fr

def toggle(on, w=120, h=66):
    c = rrect(w, h, h // 2, GRN if on else (200, 196, 190)); d = ImageDraw.Draw(c); x = w - h + 6 if on else 6
    d.ellipse((x, 6, x + h - 12, h - 6), fill=WHT + (255,)); return c
def setting_row(label, ctrl, w=860):
    c = rrect(w, 130, 28, WHT, 255, outline=LINE + (255,), ow=3); tx = text_img(label, 700, 40, INK); c.alpha_composite(tx, (w - 40 - tx.width, (130 - tx.height) // 2))
    c.alpha_composite(ctrl, (40, (130 - ctrl.height) // 2)); return shadowed(c, 28, 6, 22)
def del_btn():
    tx = text_img('مسح', 800, 34, WHT); c = rrect(tx.width + 60, 66, 33, RED); c.alpha_composite(tx, (30, (66 - tx.height) // 2)); return c
def s_6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('نصيحة خصوصية', AMB, INK), W / 2, 280, t, 0.15, 0.5)
    appear(fr, text_img('أنت المتحكّم', 900, 100, INK), W / 2, 420, t, 0.3, 0.6)
    appear(fr, text_img('إعدادات الخصوصية', 800, 50, GRY), W / 2, 560, t, 0.6, 0.5)
    appear(fr, setting_row('سجل تسجيلاتك الصوتية', del_btn()), W / 2, 720, t, D * 0.15, 0.5)
    if t > D * 0.38:
        q = smooth(prog(t, D * 0.38, D * 0.38 + 0.4)); put(fr, check(60, GRN), W / 2 - 230, 720, q)
    apps = ['تطبيق ألعاب', 'تطبيق تسوق', 'آلة حاسبة']
    for i, s in enumerate(apps):
        t0 = D * 0.5 + i * 0.4; off = t > t0 + 0.7
        appear(fr, setting_row('المايك: ' + s, toggle(not off)), W / 2, 930 + i * 165, t, t0, 0.5)
    side_photo(fr, t, 1520, 1.2, x=W - 120)
    stripl(fr, t); trans(fr, t, D); return fr

CT1 = text_img('عرفت السر؟', 900, 110, INK); CT2 = text_img('شاركه مع أصحابك وخلّهم يعرفونه', 800, 52, COR)
def cover():
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('كيف يفهم جوالك كلامك؟', 900, 86, INK), W / 2, 300)
    put(fr, text_img('4 مراحل في ثانية واحدة', 800, 62, COR), W / 2, 430)
    put(fr, sbub(REQ, NAV, size=40, maxw=420), W / 2 + 230, 700); wave(fr, W / 2 + 230, 880, 1.0, 1, n=9, gap=34, hmax=30, still=True)
    put(fr, phone_with(0, 1.0), W / 2 - 200, 1060, 1, 0.9)
    put(fr, AIB, W / 2 + 230, 1170, 1, 0.8)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_6, 's7': s_cta, 's8': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/va_{n}_{t}.jpg', quality=85)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_va.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
