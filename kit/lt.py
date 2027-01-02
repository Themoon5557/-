import sys, math
# mint paper + teal + deep navy ink, warm orange accent
PAL = ((237, 248, 243), (13, 148, 136), (15, 52, 77), (16, 32, 40), (84, 104, 110), (203, 230, 221), (222, 242, 234), (110, 185, 168))
HTAG = 'AI TOOL'; FIRST = 't1'; OUT = 'tscenes'; CTA_T = [1.4, 2.8, 4.0]
exec(open('/home/claude/work/base.py').read())
_ms = open('/home/claude/work/minutes.py').read(); exec(_ms[_ms.index('def zoomed'):_ms.index('# ---------- icons')])
_cv = open('/home/claude/work/cv.py').read(); exec(_cv[_cv.index('def chatbox2'):_cv.index('# ---------- p3')])
_ex = open('/home/claude/work/explain.py').read(); exec(_ex[_ex.index('def shield'):_ex.index('def replybtn')])
TAG = 'مترجم فوري'; AMB = (234, 120, 30); GRN = (22, 150, 100); BLU = (37, 99, 235); RED = (220, 38, 38)
CT1 = text_img('أي لغة ودّك تترجم لها؟', 900, 76, INK); CT2 = text_img('اكتبها في التعليقات', 800, 60, COR)

def make_bgt():  # faint globe meridians + soft glows
    b = Image.new('RGBA', (W, H), CRM + (255,)); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for cx, cy, R in ((W + 60, 380, 520), (-80, 1560, 560)):
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=GRIDC + (40,), width=3)
        for k in range(1, 4):
            rx = R * k / 4; d.ellipse((cx - rx, cy - R, cx + rx, cy + R), outline=GRIDC + (30,), width=2)
            ry = R * k / 4; d.ellipse((cx - R, cy - ry, cx + R, cy + ry), outline=GRIDC + (22,), width=2)
    b.alpha_composite(ov)
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g); gd.ellipse((W - 540, -280, W + 320, 580), fill=255); gd.ellipse((-400, 1350, 480, 2250), fill=220)
    bl = Image.new('RGBA', (W, H), COR + (0,)); bl.putalpha(g.filter(ImageFilter.GaussianBlur(180)).point(lambda v: int(v * 0.12))); b.alpha_composite(bl)
    g2 = Image.new('L', (W, H), 0); ImageDraw.Draw(g2).ellipse((-260, 500, 300, 1060), fill=255)
    b2 = Image.new('RGBA', (W, H), AMB + (0,)); b2.putalpha(g2.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.07))); b.alpha_composite(b2); return b
BGV = make_bgt()

def wave(w, h, t, col, n=13, amp=1.0):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); bw = w / (n * 1.7)
    for i in range(n):
        x = (i + 0.5) * w / n; v = 0.25 + 0.75 * amp * (0.5 + 0.5 * math.sin(t * 2.4 + i * 0.9)) * math.sin(math.pi * (i + 0.5) / n)
        hh = max(bw, h * v); d.rounded_rectangle((x - bw / 2, h / 2 - hh / 2, x + bw / 2, h / 2 + hh / 2), bw / 2, fill=col + (255,))
    return im
def langbubble(txt, col, fg, lang, rtl=True, size=46, side='r'):
    tt = text_img(txt, 800 if rtl else 700, size, fg, rtl=rtl); w = tt.width + 90; h = tt.height + 60
    c = rrect(w, h, 36, col); c.alpha_composite(tt, ((w - tt.width) // 2, 30))
    lb = text_img(lang, 800, 26, col if col != WHT else COR, rtl=lang != 'EN'); chip = rrect(lb.width + 30, lb.height + 14, 20, WHT, 255, outline=(col if col != WHT else COR) + (255,), ow=3)
    chip.alpha_composite(lb, (15, 7)); out = Image.new('RGBA', (w + 20, h + 28), (0, 0, 0, 0)); out.alpha_composite(c, (10, 24))
    out.alpha_composite(chip, ((w - chip.width - 10) if side == 'r' else 20, 0)); return shadowed(out, 36, 6, 24)
def phone_big(t, lit=1.0):
    w, h = 360, 640; im = rrect(w, h, 56, NAV); scr = rrect(w - 30, h - 30, 44, WHT); im.alpha_composite(scr, (15, 15)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((w / 2 - 50, 30, w / 2 + 50, 48), 9, fill=NAV + (255,))
    orb = Image.new('RGBA', (220, 220), (0, 0, 0, 0)); od = ImageDraw.Draw(orb); od.ellipse((10, 10, 210, 210), fill=SOFT + (255,)); od.ellipse((40, 40, 180, 180), fill=COR + (255,))
    im.alpha_composite(orb.rotate(t * 10), (w // 2 - 110, 150)); im.alpha_composite(wave(200, 90, t, COR, 11, lit), (w // 2 - 100, 420))
    lb = text_img('وضع الصوت', 800, 34, NAV); im.alpha_composite(lb, (w // 2 - lb.width // 2, 540)); return shadowed(im, 56, 10, 36)
def qmark(col, s=90):
    q = text_img('؟', 900, s, col); return q

# ---------- t1 hook ----------
def s_t1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('ضيف قدامك', 900, 110, INK), W / 2, 300); put(fr, text_img('ما يتكلم عربي؟', 900, 110, COR), W / 2, 440)
    a = smooth(prog(t, 0.2, 0.9)); put(fr, langbubble('Hello! Where is the office?', NAV, WHT, 'EN', False, 48, 'l'), W / 2 - 90, 780 + 20 * (1 - a) + float_y(t, 0) * 0.5, a)
    b = smooth(prog(t, D * 0.45, D * 0.45 + 0.6))
    if b > 0:
        put(fr, langbubble('وش يقول؟', WHT, INK, 'أنت', True, 50), W / 2 + 200, 1090 + 20 * (1 - b), b)
        for i, (x, y) in enumerate(((W / 2 + 40, 1010), (W / 2 + 370, 990), (W / 2 + 420, 1170))):
            c = smooth(prog(t, D * 0.45 + 0.3 + i * 0.25, D * 0.45 + 0.7 + i * 0.25)); put(fr, qmark([AMB, RED, AMB][i], [90, 70, 60][i]), x, y + 6 * math.sin(t * 1.2 + i), c)
    c = smooth(prog(t, D - 1.4, D - 0.9))
    if c > 0: put(fr, pillc('وأنت ما تعرف لغته', AMB, 56), W / 2, 1400 + 20 * (1 - c), c)
    stripl(fr, t); trans(fr, t, D, tin=False); return fr
# ---------- t2 phone becomes translator ----------
def s_t2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('جوالك يصير', 900, 96, INK), W / 2, 280, t, 0.05, 0.4); appear(fr, text_img('مترجم فوري!', 900, 110, COR), W / 2, 410, t, 0.4, 0.4)
    q = smooth(prog(t, 0.6, 1.4)); put(fr, phone_big(t, q), W / 2, 960 + 40 * (1 - q), q, 0.92 + 0.08 * q)
    appear(fr, langbubble('عربي', COR, WHT, 'AR', True, 44), W / 2 + 330, 760, t, 1.3, 0.5, kind='pop')
    appear(fr, langbubble('English', NAV, WHT, 'EN', False, 44, 'l'), W / 2 - 330, 1140, t, 1.6, 0.5, kind='pop')
    p = smooth(prog(t, 1.6, 2.4))
    if p > 0: dash_path(fr, [(W / 2 + 300, 840), (W / 2 + 200, 940)], p, COR); dash_path(fr, [(W / 2 - 200, 980), (W / 2 - 300, 1070)], p, NAV)
    c = smooth(prog(t, D * 0.55, D * 0.55 + 0.5))
    if c > 0:
        row = Image.new('RGBA', (620, 130), (0, 0, 0, 0)); tl = mono('C', (16, 163, 127), 110); nm = text_img('ChatGPT', 800, 52, INK, rtl=False)
        row.alpha_composite(tl, (620 - 110, 10)); row.alpha_composite(nm, (620 - 140 - nm.width, 65 - nm.height // 2)); put(fr, row, W / 2 + 40, 1440 + 20 * (1 - c), c)
    side_photo(fr, t, 1200, D * 0.6, W - 110)
    stripl(fr, t); trans(fr, t, D); return fr
# ---------- t3 the command ----------
CMD = 'أنت مترجم فوري بيني وبين ضيف يتكلم الإنجليزية: أي كلام عربي ترجمه للإنجليزية، وأي كلام إنجليزي ترجمه للعربي، بدون أي إضافات'
def s_t3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('قل له', 900, 110, INK), W / 2, 290, t, 0.05, 0.4)
    T0 = 0.7; n = int(clamp((t - T0) / max(1, D - 2.2)) * len(CMD))
    put(fr, chatbox2(CMD[:n], caret=n < len(CMD), size=50), W / 2, 760, smooth(prog(t, 0.3, 0.7)))
    for i, (lab, col, m) in enumerate((('من العربي للإنجليزي', COR, 0.42), ('ومن الإنجليزي للعربي', NAV, 0.72), ('بدون إضافات', AMB, 0.95))):
        t0 = T0 + (D - 2.2) * m; a = smooth(prog(t, t0, t0 + 0.4))
        put(fr, pillc(lab, col, 50), W / 2, 1190 + i * 150 + 20 * (1 - a), a)
    stripl(fr, t); trans(fr, t, D); return fr
# ---------- t4 the demo ----------
def s_t4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('شوف كيف', 900, 104, INK), W / 2, 280, t, 0.05, 0.4)
    put(fr, phone_big(t, 1.0).resize((216, 384), Image.LANCZOS), W / 2, 960, smooth(prog(t, 0.2, 0.8)))
    seq = [('وين تبي نوصلك؟', COR, WHT, 'أنت', True, 'r', W / 2 + 170, 520, 0.6),
           ('Where would you like to go?', NAV, WHT, 'EN', False, 'l', W / 2 - 150, 700, 0.35 * D),
           ('To the hotel, please ', NAV, WHT, 'الضيف', False, 'l', W / 2 - 180, 1230, 0.55 * D),
           ('للفندق لو سمحت', COR, WHT, 'عربي', True, 'r', W / 2 + 190, 1410, 0.78 * D)]
    for txt, col, fg, lang, rtl, side, x, y, t0 in seq:
        a = smooth(prog(t, t0, t0 + 0.55)); put(fr, langbubble(txt, col, fg, lang, rtl, 44, side), x + (40 if side == 'l' else -40) * (1 - a), y, a)
    p1 = smooth(prog(t, 0.35 * D - 0.6, 0.35 * D)); p2 = smooth(prog(t, 0.78 * D - 0.6, 0.78 * D))
    side_photo(fr, t, 960, 1.2, W - 110) if False else None
    stripl(fr, t); trans(fr, t, D); return fr
# ---------- t5 any language + uses ----------
LANGS = [('أوردو', COR), ('إندونيسي', NAV), ('فرنسي', AMB), ('تركي', BLU), ('بنغالي', GRN), ('إنجليزي', RED)]
def usecard(lab, col, kind):
    c = rrect(300, 250, 36, WHT, 255, outline=col + (255,), ow=4); d = ImageDraw.Draw(c); cx = 150
    if kind == 0:  # briefcase
        d.rounded_rectangle((cx - 60, 60, cx + 60, 140), 14, fill=col + (255,)); d.rounded_rectangle((cx - 25, 42, cx + 25, 66), 8, outline=col + (255,), width=8)
    elif kind == 1:  # plane
        d.polygon([(cx - 70, 100), (cx + 70, 80), (cx + 80, 92), (cx - 60, 112)], fill=col + (255,)); d.polygon([(cx - 10, 95), (cx + 20, 45), (cx + 35, 50), (cx + 20, 98)], fill=col + (255,)); d.polygon([(cx - 10, 105), (cx + 20, 145), (cx + 35, 140), (cx + 20, 100)], fill=col + (255,))
    else:  # school
        d.polygon([(cx - 75, 80), (cx, 40), (cx + 75, 80)], fill=col + (255,)); d.rectangle((cx - 60, 80, cx + 60, 140), fill=col + (255,)); d.rectangle((cx - 14, 104, cx + 14, 140), fill=WHT + (255,))
    tx = text_img(lab, 800, 40, INK); c.alpha_composite(tx, (cx - tx.width // 2, 170)); return shadowed(c, 36, 6, 24)
UC = [usecard('الشغل', COR, 0), usecard('السفر', AMB, 1), usecard('أولياء الأمور', NAV, 2)]
def s_t5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('والأقوى؟', 900, 110, INK), W / 2, 280, t, 0.05, 0.4)
    appear(fr, text_img('غيّر اللغة لأي لغة تبيها', 800, 60, COR), W / 2, 410, t, 0.4, 0.4)
    for i, (lab, col) in enumerate(LANGS):
        t0 = 0.9 + i * 0.35; a = smooth(prog(t, t0, t0 + 0.4)); x = [W / 2 + 300, W / 2, W / 2 - 300][i % 3]; y = 600 + (i // 3) * 150
        put(fr, pillc(lab, col, 50), x, y + 20 * (1 - a) + 4 * math.sin(t * 1.1 + i), a)
    for i, c in enumerate(UC):
        t0 = D * 0.55 + i * 0.5; put(fr, c, [W / 2 + 330, W / 2, W / 2 - 330][i], 1130 + 30 * (1 - smooth(prog(t, t0, t0 + 0.5))), smooth(prog(t, t0, t0 + 0.5)))
    side_photo(fr, t, 1440, D * 0.75, 140)
    stripl(fr, t); trans(fr, t, D); return fr
# ---------- t6 tip ----------
def tipcard(ic, a, b, col):
    c = rrect(960, 250, 40, WHT, 255, outline=col + (255,), ow=4); c.alpha_composite(ic, (960 - 50 - 130, 60))
    x = text_img(a, 800, 52, INK); y = text_img(b, 700, 40, col); c.alpha_composite(x, (960 - 220 - x.width, 55)); c.alpha_composite(y, (960 - 220 - y.width, 145)); return shadowed(c, 40, 8, 28)
def chatic(s=130, col=COR):
    im = rrect(s, s, s // 2, col); w = wave(80, 50, 1.0, WHT, 7); im.alpha_composite(w, ((s - 80) // 2, (s - 50) // 2)); return im
TC = [tipcard(chatic(130, COR), 'جمل قصيرة وواضحة', 'عشان تطلع الترجمة أدق', COR), tipcard(shield(), 'العقود والأمور الرسمية', 'اعتمد على مترجم معتمد', NAV)]
def s_t6(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('نصيحة', 900, 120, INK), W / 2, 300, t, 0.03, 0.4)
    appear(fr, TC[0], W / 2, 680, t, 0.4, 0.5); appear(fr, TC[1], W / 2, 1000, t, D * 0.45, 0.5)
    side_photo(fr, t, 1320, 1.4, 140)
    stripl(fr, t); trans(fr, t, D); return fr
def cover():
    fr = BGV.copy(); d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 14), fill=COR + (255,))
    put(fr, text_img('مترجم فوري', 900, 130, INK), W / 2, 320); put(fr, text_img('في جوالك بالذكاء الاصطناعي', 900, 66, COR), W / 2, 480)
    put(fr, phone_big(1.2), W / 2, 1000, 1, 0.9)
    put(fr, langbubble('مرحبًا', COR, WHT, 'AR', True, 54), W / 2 + 330, 760); put(fr, langbubble('Hello', NAV, WHT, 'EN', False, 54, 'l'), W / 2 - 330, 1220)
    put(fr, pillc('أمر واحد + وضع الصوت', AMB, 56), W / 2, 1480)
    put(fr, STRIPL, W / 2, 1830); return fr
SC = {'t1': s_t1, 't2': zoomed(s_t2), 't3': zoomed(s_t3, 0.02), 't4': zoomed(s_t4, 0.02), 't5': zoomed(s_t5), 't6': zoomed(s_t6), 't7': s_cta, 't8': s_close}
if __name__ == '__main__':
    os.makedirs('chk', exist_ok=True)
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/t_{n}_{t}.jpg', quality=80)
    elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_t.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); render(n, SC[n], float(D))
