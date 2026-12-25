import sys, math
_src = open('/home/claude/work/search.py').read()
exec(_src.split("H1 = text_img(")[0])
HTAG = 'AI TIP'; OUTD = 'askscenes'; TAG = 'حيلة ذكاء اصطناعي'

def ai_av(s=80):
    c = rrect(s, s, s // 2, (124, 58, 237)); t = text_img('AI', 900, 34, WH, rtl=False); c.alpha_composite(t, ((s - t.width) // 2, (s - t.height) // 2 - 2)); return c
def bubble(txt, me=False, w=None, size=44, col=None):
    t = text_img(txt, 700, size, INK); bw = w or min(720, t.width + 70); bh = t.height + 50
    c = rrect(bw, bh, 30, col or ((219, 234, 254) if me else WH), 255, outline=None if me else LINE + (255,), ow=2)
    c.alpha_composite(t, (bw - 35 - t.width, (bh - t.height) // 2)); return shadowed(c)
def gray_reply(w=640, n=4):
    c = rrect(w, 60 + n * 40, 30, WH, 255, outline=LINE + (255,), ow=2); d = ImageDraw.Draw(c)
    for k in range(n): d.rounded_rectangle((30, 34 + k * 40, w - 30 - (k % 2) * 120, 56 + k * 40), 8, fill=(226, 232, 240, 255))
    return shadowed(c)

def s_1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('تكتب طلبك… وتنتظر؟', 900, 92, INK), W / 2, 300)
    put(fr, bubble('اكتب لي خطة درس', me=True), W / 2 + 120, 560)
    put(fr, ai_av(), W / 2 - 330, 720); put(fr, gray_reply(), W / 2 + 30, 760)
    if t > 0.32 * D: put(fr, pill('بس…', RED), W / 2, 1010, smooth(prog(t, 0.32 * D, 0.32 * D + 0.25)), 1.3)
    if t > 0.5 * D:
        a = smooth(prog(t, 0.5 * D, 0.5 * D + 0.4)); put(fr, text_img('خلّه يسألك هو أول!', 900, 96, COR), W / 2, 1200, a, 0.8 + 0.2 * back(a))
    add_me(fr, t, D, 'R', 0.0); stripl(fr, 5); trans(fr, t, D, tin=False); return fr

PROMPT = 'قبل ما تبدأ… اسألني 3 أسئلة'
def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('اكتب في آخر طلبك:', 900, 80, INK), W / 2, 330, t, 0.1, 0.5)
    n = int(clamp((t - 0.6) / (0.4 * D)) * len(PROMPT)); txt = PROMPT[:n]
    c = rrect(760, 200, 36, WH, 255, outline=COR + (255,), ow=6)
    if txt:
        tt = text_img(txt, 800, 52, INK); c.alpha_composite(tt, (760 - 40 - tt.width, (200 - tt.height) // 2))
    put(fr, shadowed(c), W / 2, 640, smooth(prog(t, 0.3, 0.7)))
    appear(fr, pill('جملة وحدة تغيّر النتيجة', COR), W / 2, 900, t, 0.7 * D, 0.4, kind='pop')
    add_bot(fr, t, D, 'L'); stripl(fr, t); trans(fr, t, D); return fr

QS = ['1. وش هدفك بالضبط؟', '2. مين جمهورك؟', '3. أي أسلوب تبي؟']
def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('بيسألك هو…', 900, 84, INK), W / 2, 300, t, 0.1, 0.5)
    for i, q in enumerate(QS):
        t0 = 0.08 * D + i * 0.2 * D; a = smooth(prog(t, t0, t0 + 0.4))
        if a > 0:
            put(fr, ai_av(70), W / 2 - 340, 520 + i * 190, a); put(fr, bubble(q, size=46), W / 2 + 40 + (1 - a) * 80, 520 + i * 190, a)
    appear(fr, pill('وأنت جاوب باختصار', GRN), W / 2, 1150, t, 0.75 * D, 0.4)
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

def card(title, col, good):
    c = rrect(330, 420, 36, WH, 255, outline=col + (255,), ow=6); d = ImageDraw.Draw(c)
    tt = text_img(title, 900, 46, col); c.alpha_composite(tt, ((330 - tt.width) // 2, 30))
    for k in range(5): d.rounded_rectangle((30, 120 + k * 50, 300 - (k % 3) * 40, 142 + k * 50), 8, fill=((187, 247, 208) if good else (226, 232, 240)) + (255,))
    return shadowed(c)
CA = card('رد عام', (148, 163, 184), False); CB = card('رد لك أنت', GRN, True)
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والنتيجة؟', 900, 96, INK), W / 2, 320, t, 0.1, 0.5)
    put(fr, CA, W / 2 + 175, 760, smooth(prog(t, 0.3, 0.7)))
    b = smooth(prog(t, 0.4 * D, 0.4 * D + 0.4)); put(fr, CB, W / 2 - 175, 760, b, 0.85 + 0.15 * back(b))
    if t > 0.6 * D: put(fr, CHK, W / 2 - 175, 1020, smooth(prog(t, 0.6 * D, 0.6 * D + 0.3)), 1.4)
    add_me(fr, t, D, 'L', 0.2); stripl(fr, t); trans(fr, t, D); return fr

def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('جرّبها اليوم…', 900, 92, INK), W / 2, 340, t, 0.1, 0.5)
    appear(fr, text_img('وقل لي وش سألك؟', 900, 92, COR), W / 2, 470, t, 0.3, 0.5)
    appear(fr, pill('اكتبها في التعليقات', COR), W / 2, 720, t, 0.35 * D, 0.5)
    appear(fr, text_img('وتابعنا لحيلة بكرة!', 900, 70, NAV), W / 2, 900, t, 0.6 * D, 0.5)
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

def cover(): return s_1(0.0, 10)
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_close}
if sys.argv[1] == 'still':
    n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/af_{n}_{t}.jpg', quality=85)
elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_ask.jpg', quality=92)
else:
    for a in sys.argv[2:]:
        n, D = a.split('='); render(n, SC[n], float(D), out=OUTD)
