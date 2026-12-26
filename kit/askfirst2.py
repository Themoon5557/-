import sys, math
_src = open('/home/claude/work/search.py').read()
exec(_src.split("H1 = text_img(")[0])
HTAG = 'AI TIP'; OUTD = 'ask2scenes'; TAG = 'حيلة ذكاء اصطناعي'
NAVY = (10, 16, 38); PURP = (124, 58, 237); YEL = (253, 230, 138)

def bpill(txt, col, size=56, fg=WH):
    t = text_img(txt, 900, size, fg); w = t.width + 90; h = t.height + 50
    p = rrect(w, h, h // 2, col); p.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2)); return p
def ai_av(s=110):
    c = rrect(s, s, s // 2, PURP); t = text_img('AI', 900, int(s * 0.42), WH, rtl=False); c.alpha_composite(t, ((s - t.width) // 2, (s - t.height) // 2 - 3)); return c
def bubble(txt, me=False, size=50, col=None, w=None):
    t = text_img(txt, 800, size, INK); bw = w or min(860, t.width + 80); bh = t.height + 56
    c = rrect(bw, bh, 34, col or ((219, 234, 254) if me else WH), 255, outline=None if me else LINE + (255,), ow=3)
    c.alpha_composite(t, (bw - 40 - t.width, (bh - t.height) // 2)); return shadowed(c)
def zoomed(fn, amt=0.04):
    def g(t, D):
        fr = fn(t, D); z = 1 + amt * smooth(clamp(t / D))
        if z <= 1.001: return fr
        w, h = int(W * z), int(H * z); big = fr.resize((w, h), Image.BILINEAR); x, y = (w - W) // 2, (h - H) // 2
        return big.crop((x, y, x + W, y + H))
    return g

# ---- s1a: الهوك — انتظار ممل
Q1 = text_img('تكتب طلبك…', 900, 120, INK); Q2 = text_img('وتنتظر؟', 900, 150, COR)
def s_1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, Q1, W / 2, 330); put(fr, Q2, W / 2, 500)
    put(fr, bubble('اكتب لي خطة درس', me=True, size=54), W / 2 + 110, 780)
    c = rrect(300, 130, 50, WH, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    for k in range(3):
        yy = 65 - 14 * max(0, math.sin(t * 7 - k * 0.8)); d.ellipse((70 + k * 60 - 18, yy - 18, 70 + k * 60 + 18, yy + 18), fill=(148, 163, 184, 255))
    put(fr, ai_av(), W / 2 - 300, 1010); put(fr, shadowed(c), W / 2 - 70, 1010)
    put(fr, text_img('ورد عام… ما يناسبك 😐'.replace(' 😐', ''), 800, 52, GRY), W / 2, 1230, smooth(prog(t, 0.55 * D, 0.55 * D + 0.4)))
    add_me(fr, t, D, 'R', 0.0); stripl(fr, 5); trans(fr, t, D, tin=False); return fr

# ---- s1b: «بس…» قطع مفاجئ
BS = text_img('بس…', 900, 300, WH)
def s_1b(t, D):
    fr = Image.new('RGBA', (W, H), NAVY + (255,)); a = smooth(prog(t, 0, 0.18))
    put(fr, BS, W / 2, H / 2 - 40, a, 0.7 + 0.3 * back(prog(t, 0, 0.35)))
    d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=RED + (255,)); d.rectangle((0, H - 14, W, H), fill=RED + (255,))
    return fr

# ---- s1c: قلب التوقع
S1 = text_img('الأذكى…', 900, 96, INK); S2 = text_img('خلّه يسألك هو أول!', 900, 98, COR)
def s_1c(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, S1, W / 2, 330, t, 0.0, 0.35); appear(fr, S2, W / 2, 490, t, 0.35, 0.45, kind='pop')
    a = smooth(prog(t, 0.2, 0.6)); put(fr, ai_av(240), W / 2, 980 + float_y(t, 0), a, 0.8 + 0.2 * back(prog(t, 0.2, 0.7)))
    for i, (dx, dy, s) in enumerate([(-260, -150, 120), (250, -120, 100), (-200, 170, 90), (240, 180, 110)]):
        b = smooth(prog(t, 0.6 + i * 0.25, 0.9 + i * 0.25))
        if b > 0:
            q = rrect(s, s, s // 2, WH, 255, outline=PURP + (255,), ow=6); qt = text_img('؟', 900, int(s * 0.6), PURP); q.alpha_composite(qt, ((s - qt.width) // 2, (s - qt.height) // 2 - 4))
            put(fr, shadowed(q), W / 2 + dx, 980 + dy + float_y(t, i + 1), b, 0.6 + 0.4 * back(b))
    add_me(fr, t, D, 'L', 0.2); stripl(fr, t); trans(fr, t, D); return fr

# ---- s2: الجملة السحرية
PROMPT = 'قبل ما تبدأ… اسألني 3 أسئلة'
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('اكتب في آخر طلبك:', 900, 92, INK), W / 2, 380, t, 0.05, 0.4)
    n = int(clamp((t - 0.35) / 1.3) * len(PROMPT)); txt = PROMPT[:n]
    CW = 860; c = rrect(CW, 250, 44, WH, 255, outline=COR + (255,), ow=8)
    if txt:
        tt = text_img(txt, 900, 58, INK); x0 = CW - 50 - tt.width
        if n == len(PROMPT) and t > 1.9:
            hl = smooth(prog(t, 1.9, 2.4)); hw = int(tt.width * 0.5 * hl)
            ImageDraw.Draw(c).rounded_rectangle((x0 - 14, 70, x0 + hw, 180), 18, fill=YEL + (255,))
        c.alpha_composite(tt, (x0, (250 - tt.height) // 2))
        if n < len(PROMPT): ImageDraw.Draw(c).rectangle((x0 - 10, 80, x0 - 4, 170), fill=COR + (255,))
    put(fr, shadowed(c), W / 2, 760, smooth(prog(t, 0.15, 0.5)))
    appear(fr, bpill('جملة وحدة… تغيّر النتيجة', COR), W / 2, 1110, t, 0.62 * D, 0.45, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr

# ---- s3: يسألك وأنت تجاوب
QA = [('وش هدفك بالضبط؟', 'درس عن دورة الماء'), ('مين جمهورك؟', 'طلاب ابتدائي'), ('أي أسلوب تبي؟', 'بسيط وممتع')]
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('يسألك… وأنت تجاوب', 900, 88, INK), W / 2, 300, t, 0.05, 0.4)
    for i, (q, a_) in enumerate(QA):
        t0 = 0.06 * D + i * 0.26 * D; y = 520 + i * 300
        a = smooth(prog(t, t0, t0 + 0.35))
        if a > 0:
            put(fr, ai_av(84), W / 2 - 400, y, a); put(fr, bubble(q, size=50), W / 2 - 20 + (1 - a) * 60, y, a)
        b = smooth(prog(t, t0 + 0.12 * D, t0 + 0.12 * D + 0.3))
        if b > 0: put(fr, bubble(a_, me=True, size=44), W / 2 + 150, y + 120, b)
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

# ---- s4: النتيجة
def card(title, col, good):
    c = rrect(420, 560, 44, WH, 255, outline=col + (255,), ow=8); d = ImageDraw.Draw(c)
    tt = text_img(title, 900, 56, col); c.alpha_composite(tt, ((420 - tt.width) // 2, 36))
    for k in range(6): d.rounded_rectangle((40, 150 + k * 58, 380 - (k % 3) * 50, 176 + k * 58), 10, fill=((187, 247, 208) if good else (226, 232, 240)) + (255,))
    return shadowed(c)
CARD_A = card('رد عام', (148, 163, 184), False); CARD_B = card('رد لك أنت', GRN, True)
def xmark(s=110):
    c = rrect(s, s, s // 2, RED); d = ImageDraw.Draw(c); m = s * 0.3
    d.line((m, m, s - m, s - m), fill=WH + (255,), width=12); d.line((s - m, m, m, s - m), fill=WH + (255,), width=12); return c
XM = xmark()
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والنتيجة؟', 900, 110, INK), W / 2, 330, t, 0.05, 0.4)
    put(fr, CARD_A, W / 2 + 225, 880, smooth(prog(t, 0.25, 0.6)))
    if t > 0.3 * D: put(fr, XM, W / 2 + 225, 1180, smooth(prog(t, 0.3 * D, 0.3 * D + 0.3)), 1.0)
    b = smooth(prog(t, 0.42 * D, 0.42 * D + 0.4)); put(fr, CARD_B, W / 2 - 225, 880, b, 0.85 + 0.15 * back(b))
    if t > 0.6 * D: put(fr, CHK, W / 2 - 225, 1180, smooth(prog(t, 0.6 * D, 0.6 * D + 0.3)), 1.8)
    stripl(fr, t); trans(fr, t, D); return fr

# ---- s5: الختام التفاعلي
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('جرّبها اليوم…', 900, 100, INK), W / 2, 360, t, 0.05, 0.4)
    appear(fr, text_img('وش سألك؟', 900, 130, COR), W / 2, 520, t, 0.3, 0.45, kind='pop')
    a = smooth(prog(t, 0.3 * D, 0.3 * D + 0.4))
    if a > 0:
        c = rrect(820, 170, 40, WH, 255, outline=LINE + (255,), ow=3)
        tt = text_img('«سألني عن جمهوري وأسلوبي!»', 700, 46, INK); c.alpha_composite(tt, ((820 - tt.width) // 2, (170 - tt.height) // 2))
        put(fr, shadowed(c), W / 2, 820, a)
    appear(fr, bpill('اكتبها في التعليقات', COR), W / 2, 1040, t, 0.45 * D, 0.45, kind='pop')
    appear(fr, text_img('وتابعنا لحيلة بكرة!', 900, 76, NAV), W / 2, 1220, t, 0.62 * D, 0.45)
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

def cover(): return s_1(0.0, 10)
SC = {'s1': zoomed(s_1), 's2': s_1b, 's3': zoomed(s_1c), 's4': zoomed(s_2, 0.03), 's5': zoomed(s_3, 0.03), 's6': zoomed(s_4), 's7': zoomed(s_5), 's8': s_close}
if sys.argv[1] == 'still':
    n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/a2_{n}_{t}.jpg', quality=85)
elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_ask2.jpg', quality=92)
else:
    for a in sys.argv[2:]:
        n, D = a.split('='); render(n, SC[n], float(D), out=OUTD)
