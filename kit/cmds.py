import sys, math
exec(open('/home/claude/work/render.py').read().split("if __name__ == '__main__':")[0])

# ---- light palette: soft ice-blue + teal + navy ----
BGL = (243, 247, 251); NAVYT = (15, 32, 60); TEALC = (13, 148, 136); TEAL2 = (153, 222, 214); CORAL = (249, 115, 22)
CARDL = (255, 255, 255); LINE = (203, 213, 225); GRAYD = (90, 105, 125)

def make_bg():
    b = Image.new('RGB', (W, H), BGL)
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((W / 2 - 750, 250, W / 2 + 750, 1450), fill=150)
    b = Image.composite(Image.new('RGB', (W, H), (226, 242, 240)), b, g.filter(ImageFilter.GaussianBlur(260))).convert('RGBA')
    d = ImageDraw.Draw(b)
    for yy in range(70, H, 80):
        for xx in range(50, W, 80): d.ellipse((xx - 2, yy - 2, xx + 2, yy + 2), fill=(148, 163, 184, 45))
    return b
BGC = make_bg()
def bar(fr): ImageDraw.Draw(fr).rectangle((0, 0, W, 14), fill=TEALC + (255,))

# dark rights strip for light background
_n2 = text_img('MOHAMED ELKHOULI', 700, 30, NAVYT, rtl=False); _s2 = text_img('نبض الذكاء الاصطناعي • AI PULSE', 500, 24, TEALC)
_rw = PHOTO_S.width + 14 + _n2.width
STRIPL = Image.new('RGBA', (max(_rw, _s2.width) + 20, 64 + 8 + _s2.height), (0, 0, 0, 0)); _x = (STRIPL.width - _rw) // 2
STRIPL.alpha_composite(PHOTO_S, (_x, 0)); STRIPL.alpha_composite(_n2, (_x + PHOTO_S.width + 14, (64 - _n2.height) // 2)); STRIPL.alpha_composite(_s2, ((STRIPL.width - _s2.width) // 2, 68))
def stripl(fr, t): p = smooth(prog(t, 0.3, 1.2)); put(fr, STRIPL, W / 2, 1830, p, 1.0, 20 * (1 - p))

def shadowed(im, r=40, off=10, a=40):
    sh = Image.new('RGBA', (im.width + 80, im.height + 80), (0, 0, 0, 0))
    m = Image.new('L', sh.size, 0); ImageDraw.Draw(m).rounded_rectangle((40, 40 + off, 40 + im.width, 40 + im.height + off), r, fill=a)
    sh.putalpha(m.filter(ImageFilter.GaussianBlur(18))); sh2 = Image.new('RGBA', sh.size, (15, 32, 60, 0)); sh2.putalpha(sh.getchannel('A'))
    sh2.alpha_composite(im, (40, 40)); return sh2
def card(w, h, outline=None): return shadowed(rrect(w, h, 36, CARDL, 255, outline=(outline + (255,)) if outline else None, ow=3))

def pill(txt, col=TEALC, fg=WHITE):
    t = text_img(txt, 800, 40, fg); w = t.width + 60; p = rrect(w, 80, 40, col); p.alpha_composite(t, ((w - t.width) // 2, (80 - t.height) // 2)); return p

def clock_icon(size):
    S = 4; n = 240 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = n // 2
    d.ellipse((10 * S, 10 * S, 230 * S, 230 * S), fill=CARDL + (255,), outline=TEALC + (255,), width=14 * S)
    d.pieslice((40 * S, 40 * S, 200 * S, 200 * S), -90, 0, fill=TEAL2 + (255,))
    d.line((c, c, c, c - 70 * S), fill=NAVYT + (255,), width=12 * S); d.line((c, c, c + 55 * S, c), fill=NAVYT + (255,), width=12 * S)
    d.ellipse((c - 12 * S, c - 12 * S, c + 12 * S, c + 12 * S), fill=CORAL + (255,))
    return im.resize((size, size), Image.LANCZOS)

# ---- before -> after mini illustrations ----
def ill_long():
    im = rrect(300, 360, 26, CARDL, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(im)
    for k in range(11): w = 230 if k % 4 != 3 else 150; d.rounded_rectangle((300 - 35 - w, 30 + k * 29, 265, 42 + k * 29), 6, fill=LINE + (255,))
    return im
def ill_bullets():
    im = rrect(300, 360, 26, CARDL, 255, outline=TEALC + (255,), ow=3); d = ImageDraw.Draw(im)
    for k in range(5):
        y = 50 + k * 60; d.ellipse((240, y, 262, y + 22), fill=TEALC + (255,)); d.rounded_rectangle((60, y + 4, 225, y + 18), 7, fill=NAVYT + (200,))
    return im
def ill_notes():
    im = Image.new('RGBA', (300, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for (x, y, c, a) in ((20, 30, (254, 240, 138), -8), (150, 60, (191, 219, 254), 6), (40, 190, (187, 247, 208), 5), (160, 210, (254, 205, 211), -6)):
        n = Image.new('RGBA', (120, 120), c + (255,)); nd = ImageDraw.Draw(n)
        for k in range(3): nd.rounded_rectangle((15, 25 + k * 28, 105, 35 + k * 28), 5, fill=(15, 32, 60, 90))
        n = n.rotate(a, expand=True, resample=Image.BICUBIC); im.alpha_composite(n, (x, y))
    return im
def ill_table():
    im = rrect(300, 360, 26, CARDL, 255, outline=TEALC + (255,), ow=3); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 30, 280, 80), 10, fill=TEALC + (255,))
    for r in range(4):
        y = 100 + r * 60; d.line((20, y + 50, 280, y + 50), fill=LINE + (255,), width=2)
        for cx in (35, 125, 210): d.rounded_rectangle((cx, y + 18, cx + 60, y + 32), 6, fill=NAVYT + (170,))
    for x in (110, 195): d.line((x, 30, x, 340), fill=LINE + (255,), width=2)
    return im
def ill_messy():
    im = rrect(300, 360, 26, CARDL, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(im)
    for k in range(6):
        y0 = 60 + k * 45; pts = [(260 - i * 10, y0 + 8 * math.sin(i * 0.9 + k)) for i in range(22)]
        d.line(pts, fill=(148, 163, 184, 255), width=6)
    return im
def ill_neat():
    im = rrect(300, 360, 26, CARDL, 255, outline=TEALC + (255,), ow=3); d = ImageDraw.Draw(im)
    for k in range(5): w = 220 if k < 4 else 130; d.rounded_rectangle((265 - w, 50 + k * 50, 265, 64 + k * 50), 7, fill=NAVYT + (190,))
    d.ellipse((40, 290, 90, 340), fill=TEALC + (255,)); d.line([(52, 315), (62, 326), (80, 304)], fill=(255, 255, 255, 255), width=6)
    return im
ARROW = Image.new('RGBA', (120, 60), (0, 0, 0, 0)); _d = ImageDraw.Draw(ARROW)
_d.line((110, 30, 25, 30), fill=TEALC + (255,), width=10); _d.polygon([(10, 30), (40, 8), (40, 52)], fill=TEALC + (255,))

def chat(txt, t, t0, speed):
    n = int(max(0, t - t0) * speed); s = txt[:n]; w = 960
    p = para_img(s if s else ' ', 600, 42, NAVYT, w - 170) if s else None
    h = max(150, (p.height if p else 0) + 60)
    box = rrect(w, h, 36, CARDL, 255, outline=TEALC + (160,), ow=3); d = ImageDraw.Draw(box)
    if p: box.alpha_composite(p, (w - 40 - p.width, (h - p.height) // 2))
    d.ellipse((28, h // 2 - 38, 104, h // 2 + 38), fill=TEALC + (255,)); d.polygon([(56, h // 2 - 16), (56, h // 2 + 16), (84, h // 2)], fill=(255, 255, 255, 255))
    return shadowed(box)

H1 = text_img('3 أوامر ذكاء اصطناعي', 900, 84, NAVYT); H2 = text_img('توفّر ساعة من يومك', 900, 96, TEALC)
CHIPS = [pill(x, col, fg) for x, col, fg in (('للمعلم', TEAL2, NAVYT), ('للموظف', TEAL2, NAVYT), ('لأي شخص', TEAL2, NAVYT))]
CLK = clock_icon(280)
def s_hook(t, D):
    fr = BGC.copy(); bar(fr)
    put(fr, CLK, W / 2, 470, smooth(prog(t, 0.3, 1.5)), 0.95 + 0.05 * ease(prog(t, 0.3, 1.5)))
    appear(fr, H1, W / 2, 760, t, 1.0, 1.2); appear(fr, H2, W / 2, 890, t, 1.7, 1.2)
    for i, c in enumerate(CHIPS): appear(fr, c, W - 250 - i * 290, 1060, t, 3.0 + i * 0.5, 1.0, rise=10)
    stripl(fr, t); return fr

def cmd_scene(num, verb, sub, before, after, prompt, t_type, t_after):
    P = pill(num, NAVYT); V = text_img(verb, 900, 120, TEALC); SB = text_img(sub, 700, 48, GRAYD)
    B = shadowed(before) if before.getbbox() and before.getpixel((150, 5))[3] else before
    A = shadowed(after)
    def f(t, D):
        fr = BGC.copy(); bar(fr)
        appear(fr, P, W / 2, 230, t, 0.2, 1.0); appear(fr, V, W / 2, 370, t, 0.5, 1.0); appear(fr, SB, W / 2, 480, t, 0.9, 1.0)
        appear(fr, B, W - 260, 780, t, 1.2, 1.2, rise=14)
        a = smooth(prog(t, t_after, t_after + 1.2))
        put(fr, ARROW, W / 2, 780, a); put(fr, A, 260, 780, a, 0.96 + 0.04 * a)
        if t > t_type - 0.8:
            put(fr, chat(prompt, t, t_type, 14), W / 2, 1270, smooth(prog(t, t_type - 0.8, t_type)))
        stripl(fr, t); return fr
    return f

s_c1 = cmd_scene('الأمر الأول', 'لخّص', 'للتقارير والإيميلات الطويلة', ill_long(), ill_bullets(), 'لخّص لي هذا النص في 5 نقاط واضحة', 5.2, 6.0)
s_c2 = cmd_scene('الأمر الثاني', 'رتّب', 'لملاحظات الاجتماعات', ill_notes(), ill_table(), 'حوّلها إلى خطة عمل في جدول: المهمة، المسؤول، الموعد', 5.4, 6.4)
s_c3 = cmd_scene('الأمر الثالث', 'أعد الصياغة', 'لرسائلك وإيميلاتك', ill_messy(), ill_neat(), 'أعد صياغتها بأسلوب رسمي ومختصر', 4.8, 5.4)

T_tip = text_img('نصيحة مهمة', 900, 96, CORAL); T_tip2 = text_img('راجع النتيجة دائمًا قبل ما ترسلها', 800, 56, NAVYT)
SUMR = []
for v, s in (('لخّص', 'التقارير الطويلة'), ('رتّب', 'ملاحظات الاجتماع'), ('أعد الصياغة', 'رسائلك')):
    im = rrect(820, 120, 34, CARDL, 255); vv = text_img(v, 800, 50, TEALC); ss = text_img(s, 600, 44, GRAYD)
    im.alpha_composite(vv, (820 - 40 - vv.width, (120 - vv.height) // 2)); im.alpha_composite(ss, (820 - 80 - vv.width - ss.width, (120 - ss.height) // 2)); SUMR.append(shadowed(im))
SAVE = text_img('احفظ المقطع وجرّبها بكرة في شغلك', 800, 50, TEALC)
def s_tip(t, D):
    fr = BGC.copy(); bar(fr)
    appear(fr, T_tip, W / 2, 300, t, 0.2, 1.0); appear(fr, T_tip2, W / 2, 420, t, 0.8, 1.0)
    for i, r in enumerate(SUMR): appear(fr, r, W / 2, 640 + i * 170, t, 1.6 + i * 0.5, 1.0, rise=10)
    appear(fr, SAVE, W / 2, 1220, t, max(3.4, D * 0.55), 1.0)
    stripl(fr, t); return fr

def cover():
    fr = BGC.copy()
    put(fr, circle_crop(LOGO_SRC, 469, 372, 300, 130), W / 2, 300)
    put(fr, pill('الذكاء الاصطناعي في شغلك'), W / 2, 450)
    put(fr, CLK, W / 2, 680)
    put(fr, text_img('3 أوامر', 900, 140, NAVYT), W / 2, 950)
    put(fr, text_img('توفّر ساعة من يومك', 900, 96, TEALC), W / 2, 1110)
    for i, c in enumerate(CHIPS): put(fr, c, W - 250 - i * 290, 1280)
    put(fr, STRIPL, W / 2, 1560)
    return fr

SC = {'k1_hook': s_hook, 'k2_c1': s_c1, 'k3_c2': s_c2, 'k4_c3': s_c3, 'k5_tip': s_tip}
def renderl(name, fn, D, out='kscenes'):
    os.makedirs(out, exist_ok=True); base = BG if name == '6_close' else BGC; tmp = f'{out}/{name}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for i in range(int(round(D * 30))):
        t = i / 30; fr = fn(t, D); a = smooth(prog(t, 0, 0.6))
        if name != '6_close': a *= 1 - smooth(prog(t, D - 0.6, D))
        if a < 1: fr = Image.blend(base, fr, a)
        p.stdin.write(fr.convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, f'{out}/{name}.mp4')

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/k_{n}.jpg', quality=85)
    elif sys.argv[1] == 'cover':
        cover().convert('RGB').save('cover_cmds.jpg', quality=92)
    else:
        for a in sys.argv[2:]:
            n, D = a.split('='); renderl(n, SC.get(n, scene_close), float(D))
