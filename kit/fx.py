import sys, math
# mint notebook + emerald + deep green ink
PAL = ((239, 249, 244), (5, 150, 105), (6, 78, 59), (17, 34, 28), (88, 108, 98), (204, 230, 218), (228, 244, 236), (140, 196, 176))
HTAG = 'AI SKILL'; FIRST = 'f1'; OUT = 'fscenes'; CTA_T = [1.6, 3.0, 4.2]
exec(open('/home/claude/work/base.py').read())
_ms = open('/home/claude/work/minutes.py').read(); exec(_ms[_ms.index('def zoomed'):_ms.index('# ---------- icons')])
_cv = open('/home/claude/work/cv.py').read(); exec(_cv[_cv.index('def chatbox2'):_cv.index('# ---------- p3')])
TAG = 'صحّح نصك'; AMB = (217, 119, 6); GRN = (22, 150, 100); RED = (220, 38, 38); BLU = (37, 99, 235); TEAL = (13, 148, 136)
_ex = open('/home/claude/work/explain.py').read(); exec(_ex[_ex.index('def bulb'):_ex.index('def make_bgx')]); exec(_ex[_ex.index('def shield'):_ex.index('def replybtn')])
CT1 = text_img('وش أكثر غلطة تشوفها؟', 900, 78, INK); CT2 = text_img('اكتبها في التعليقات', 800, 60, COR)
def make_bgf():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for y in range(180, H, 64): d.line((0, y, W, y), fill=GRIDC + (60,), width=2)
    d.line((W - 70, 0, W - 70, H), fill=(240, 150, 150, 255), width=3)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((-420, -300, 560, 640), fill=255); gd.ellipse((W - 420, 1400, W + 380, 2200), fill=220)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.12))); b.alpha_composite(bl); return b
BGV = make_bgf()
def squig(w, col=RED):
    im = Image.new('RGBA', (w, 22), (0, 0, 0, 0)); d = ImageDraw.Draw(im); pts = [(x, 11 + 6 * math.sin(x / 7)) for x in range(0, w, 3)]
    d.line(pts, fill=col + (255,), width=4); return im
def seg_line(segs, size, rev=None):
    """segs: list of (text, kind) right-to-left; kind 0 normal, 1 wrong, 2 fixed. returns (image, boxes)"""
    ims = [text_img(s, 800, size, RED if k == 1 else (GRN if k == 2 else INK)) for s, k in segs]; gap = int(size * 0.32)
    w = sum(i.width for i in ims) + gap * (len(ims) - 1); h = max(i.height for i in ims) + 26
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0)); x = w; boxes = []
    for im, (s, k) in zip(ims, segs):
        x -= im.width; out.alpha_composite(im, (x, 0)); boxes.append((x, im.width, im.height, k)); x -= gap
    return out, boxes
L1 = [('انشاء الله', 1), ('نخلص التقرير اليوم،', 0)]; L2 = [('لاكن', 1), ('هاذا', 1), ('يحتاج وقت', 0)]
F1 = [('إن شاء الله', 2), ('نخلص التقرير اليوم،', 0)]; F2 = [('لكن', 2), ('هذا', 2), ('يحتاج وقت', 0)]
def doc(lines, t, t_sq, fixed=False, w=940):
    c = rrect(w, 420, 36, WHT, 255, outline=((GRN if fixed else LINE) + (255,)), ow=4 if fixed else 3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((w - 240, 34, w - 40, 62), 14, fill=(NAV if not fixed else GRN) + (255,))
    for j, segs in enumerate(lines):
        im, boxes = seg_line(segs, 56); x0 = w - 50 - im.width; y0 = 110 + j * 140; c.alpha_composite(im, (x0, y0))
        for n, (bx, bw, bh, k) in enumerate(boxes):
            if k == 1:
                q = clamp((t - t_sq[min(n + j * 2, len(t_sq) - 1)]) / 0.4)
                if q > 0: sq = squig(int(bw * q)); c.alpha_composite(sq, (x0 + bx + bw - sq.width, y0 + bh - 4))
            if k == 2: d.rounded_rectangle((x0 + bx - 8, y0 - 4, x0 + bx + bw + 8, y0 + bh + 4), 12, outline=GRN + (255,), width=3)
    return shadowed(c, 36, 8, 30)
def s_f1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('نصك فيه أخطاء؟', 900, 104, INK), W / 2, 310)
    put(fr, doc([L1, L2], t, [0.6, 2.3, 3.3, 3.3]), W / 2, 820 + float_y(t, 0) * 0.5)
    for i, (lab, x, t0) in enumerate((('كلمة وحدة؟', W / 2 + 230, 1.0), ('بألف؟', W / 2 - 230, 2.6))):
        put(fr, pillc(lab, RED, 50), x, 1170, smooth(prog(t, t0, t0 + 0.4)))
    appear(fr, text_img('وانت ما تدري!', 900, 96, NAV), W / 2, 1420, t, 4.8, 0.5, kind='pop')
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
CMD = 'صحّح هذا النص إملائيًا ونحويًا، ولا تغيّر أسلوبي، وأعطني جدول بالأخطاء وتصحيحها'
CH = [('إملائي ونحوي', COR, 0.3), ('بأسلوبك نفسه', AMB, 0.6), ('جدول بالأخطاء', NAV, 0.9)]
def s_f2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('الحل بأمر واحد!', 900, 100, INK), W / 2, 300, t, 0.05, 0.4)
    appear(fr, text_img('اكتب للذكاء الاصطناعي', 800, 60, GRY), W / 2, 420, t, 1.2, 0.4)
    T0 = 1.8; n = int(clamp((t - T0) / (D - 3.2)) * len(CMD))
    put(fr, chatbox2(CMD[:n], caret=n < len(CMD), size=50), W / 2, 760, smooth(prog(t, 1.4, 1.8)))
    for i, (lab, col, m) in enumerate(CH):
        t0 = T0 + (D - 3.2) * m; a = smooth(prog(t, t0, t0 + 0.35)); x = W / 2 + 250 - i * 250 if i < 2 else W / 2
        put(fr, pillc(lab, col, 50), [W / 2 + 230, W / 2 - 230, W / 2][i], [1150, 1150, 1320][i] + 20 * (1 - a), a)
    side_photo(fr, t, 1560, D * 0.75, 140)
    stripl(fr, t); trans(fr, t, D); return fr
ROWS = [('انشاء الله', 'إن شاء الله', 'إن منفصلة'), ('لاكن', 'لكن', 'بدون ألف'), ('هاذا', 'هذا', 'بدون ألف')]
def trow(r, head=False, w=960):
    h = 104; c = rrect(w, h, 24, NAV if head else WHT, 255, outline=None if head else LINE + (255,), ow=3)
    cols = [w - 20, w * 2 // 3 - 10, w // 3 - 10]
    for k, txt in enumerate(r):
        col = WHT if head else [RED, GRN, GRY][k]; tt = text_img(txt, 800, 44 if k < 2 else 38, col)
        cx = [w * 5 // 6, w // 2, w // 6][k]; c.alpha_composite(tt, (cx - tt.width // 2, (h - tt.height) // 2 - 2))
    return shadowed(c, 24, 5, 22)
TH = trow(('الغلطة', 'التصحيح', 'السبب'), True); TR = [trow(r) for r in ROWS]
def s_f3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('خلال ثواني…', 900, 96, INK), W / 2, 290, t, 0.05, 0.4)
    a = smooth(prog(t, 0.3, 0.8)); put(fr, doc([F1, F2], t, [99], True), W / 2, 700 + 30 * (1 - a), a)
    appear(fr, pillc('نص نظيف', GRN, 46), W / 2 + 300, 445, t, 0.9, 0.4, kind='pop')
    appear(fr, TH, W / 2, 1060, t, 2.4, 0.4)
    for i in range(3):
        t0 = 3.0 + i * 0.6; q = smooth(prog(t, t0, t0 + 0.4)); put(fr, TR[i], W / 2 + 120 * (1 - q), 1180 + i * 122, q)
    stripl(fr, t); trans(fr, t, D); return fr
CMD4 = 'اشرح لي القاعدة باختصار، عشان ما أكرر الغلطة'
def s_f4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والأقوى؟', 900, 104, INK), W / 2, 290, t, 0.03, 0.4)
    T0 = 0.7; n = int(clamp((t - T0) / 2.6) * len(CMD4))
    put(fr, chatbox2(CMD4[:n], caret=n < len(CMD4), size=50), W / 2, 590, smooth(prog(t, 0.4, 0.7)))
    q = smooth(prog(t, 3.4, 4.0))
    if q > 0:
        c = rrect(960, 330, 40, (255, 248, 230), 255, outline=AMB + (255,), ow=4); c.alpha_composite(bulb(150), (960 - 40 - 150, 90))
        a1 = text_img('لكن • هذا • ذلك', 900, 60, INK); a2 = text_img('ألف تُنطق… ولا تُكتب', 800, 52, AMB)
        c.alpha_composite(a1, (960 - 220 - a1.width, 80)); c.alpha_composite(a2, (960 - 220 - a2.width, 185))
        put(fr, shadowed(c, 40, 8, 28), W / 2, 1020 + 30 * (1 - q), q, 0.92 + 0.08 * back(q))
    appear(fr, pillc('تتعلم… مو بس تصحح!', COR, 58), W / 2, 1400, t, 4.9, 0.4, kind='pop')
    stripl(fr, t); trans(fr, t, D); return fr
def lockic(s=130, col=NAV):
    S = 4; n = s * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc((0.28 * n, 0.08 * n, 0.72 * n, 0.56 * n), 180, 360, fill=col + (255,), width=int(0.09 * n)); d.line((0.28 * n + 0.045 * n, 0.32 * n, 0.28 * n + 0.045 * n, 0.46 * n), fill=col + (255,), width=int(0.09 * n)); d.line((0.72 * n - 0.045 * n, 0.32 * n, 0.72 * n - 0.045 * n, 0.46 * n), fill=col + (255,), width=int(0.09 * n))
    d.rounded_rectangle((0.16 * n, 0.42 * n, 0.84 * n, 0.94 * n), int(0.08 * n), fill=col + (255,)); d.ellipse((0.44 * n, 0.58 * n, 0.56 * n, 0.7 * n), fill=WHT + (255,))
    return im.resize((s, s), Image.LANCZOS)
def tipcard(ic, a, b, col):
    c = rrect(960, 250, 40, WHT, 255, outline=col + (255,), ow=4); c.alpha_composite(ic, (960 - 50 - 130, 60))
    x = text_img(a, 800, 54, INK); y = text_img(b, 700, 42, col); c.alpha_composite(x, (960 - 220 - x.width, 55)); c.alpha_composite(y, (960 - 220 - y.width, 145)); return shadowed(c, 40, 8, 28)
TC = [tipcard(shield(), 'راجع التصحيح بنفسك', 'خصوصًا الأسماء والأرقام', TEAL), tipcard(lockic(), 'لا تلصق بيانات سرية', 'خصوصيتك أولًا', RED)]
def s_f5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحة', 900, 120, INK), W / 2, 300, t, 0.03, 0.4)
    appear(fr, TC[0], W / 2, 700, t, 0.4, 0.5); appear(fr, TC[1], W / 2, 1020, t, 3.3, 0.5)
    side_photo(fr, t, 1320, 1.5, 140)
    stripl(fr, t); trans(fr, t, D); return fr
def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, text_img('صحّح أي نص عربي', 900, 104, INK), W / 2, 330); put(fr, text_img('بأمر واحد للذكاء الاصطناعي', 900, 68, COR), W / 2, 480)
    for i, (w_, r_) in enumerate((('لاكن', 'لكن'), ('هاذا', 'هذا'), ('انشاء الله', 'إن شاء الله'))):
        y = 820 + i * 230; a = pillc(w_, RED, 64); b = pillc(r_, GRN, 64)
        put(fr, a, W / 2 + 80 + a.width / 2, y); put(fr, b, W / 2 - 80 - b.width / 2, y)
        dd = ImageDraw.Draw(fr); dd.line((W / 2 + 60, y, W / 2 - 30, y), fill=NAV + (255,), width=10); dd.polygon([(W / 2 - 64, y), (W / 2 - 24, y - 26), (W / 2 - 24, y + 26)], fill=NAV + (255,))
    put(fr, pillc('+ جدول بالأخطاء', NAV, 56), W / 2, 1530)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'f1': s_f1, 'f2': zoomed(s_f2), 'f3': zoomed(s_f3, 0.02), 'f4': zoomed(s_f4, 0.02), 'f5': zoomed(s_f5), 'f6': s_cta, 'f7': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/f_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_f.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
