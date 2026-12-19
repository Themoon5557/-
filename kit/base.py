import sys, math, json
src = open('/home/claude/work/cmds.py').read()
exec(src.split("H1 = text_img(")[0])

CRM, COR, NAV, INK, GRY, LINE, SOFT, GRIDC = PAL; WHT = (255, 255, 255)
def make_bg():
    b = Image.new('RGBA', (W, H), CRM + (255,)); d = ImageDraw.Draw(b)
    for y in range(0, H, 60): d.line((0, y, W, y), fill=GRIDC + (18,))
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=GRIDC + (18,))
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((-300, 1300, 700, 2200), fill=255); ImageDraw.Draw(g).ellipse((W - 400, -300, W + 300, 400), fill=200)
    blob = Image.new('RGBA', (W, H), COR + (0,)); blob.putalpha(g.filter(ImageFilter.GaussianBlur(160)).point(lambda v: int(v * 0.10)))
    b.alpha_composite(blob); return b
BGV = make_bg()
_n2 = text_img('MOHAMED ELKHOULI', 700, 30, INK, rtl=False); _s2 = text_img('نبض الذكاء الاصطناعي • AI PULSE', 500, 24, COR)
_rw = PHOTO_S.width + 14 + _n2.width
STRIPL = Image.new('RGBA', (max(_rw, _s2.width) + 20, 64 + 8 + _s2.height), (0, 0, 0, 0)); _x = (STRIPL.width - _rw) // 2
STRIPL.alpha_composite(PHOTO_S, (_x, 0)); STRIPL.alpha_composite(_n2, (_x + PHOTO_S.width + 14, (64 - _n2.height) // 2)); STRIPL.alpha_composite(_s2, ((STRIPL.width - _s2.width) // 2, 68))
def stripl(fr, t): p = smooth(prog(t, 0.3, 1.2)); put(fr, STRIPL, W / 2, 1830, p, 1.0, 20 * (1 - p))
LOGO_S = circle_crop(LOGO_SRC, 469, 372, 300, 70)
def header(fr, t, tag):
    ImageDraw.Draw(fr).rectangle((0, 0, W, 12), fill=COR + (255,))
    a = smooth(prog(t, 0.1, 0.8))
    tg = text_img(tag, 700, 30, NAV); put(fr, tg, W - 60 - tg.width / 2, 92, a)
    put(fr, LOGO_S, W - 60 - tg.width - 55, 92, a)
    at = text_img(HTAG, 700, 28, GRY, rtl=False); put(fr, at, 60 + at.width / 2, 92, a)

def mono(letter, col, size=150):
    im = rrect(size, size, int(size * 0.28), col); t = text_img(letter, 800, int(size * 0.55), WHT, rtl=False)
    im.alpha_composite(t, ((size - t.width) // 2, (size - t.height) // 2 - 4)); return im
def tile(letter, col, name, size=150):
    box = rrect(size + 40, size + 40, 40, WHT, 255, outline=LINE + (255,), ow=3); box.alpha_composite(mono(letter, col, size), (20, 20))
    nm = text_img(name, 700, 34, INK, rtl=False)
    im = Image.new('RGBA', (max(box.width, nm.width) + 60, box.height + 70), (0, 0, 0, 0))
    im.alpha_composite(shadowed(box, 30, 8, 30), ((im.width - box.width - 60) // 2, 0)) if False else None
    sb = shadowed(box, 30, 8, 30); im = Image.new('RGBA', (max(sb.width, nm.width), sb.height + 50), (0, 0, 0, 0))
    im.alpha_composite(sb, ((im.width - sb.width) // 2, 0)); im.alpha_composite(nm, ((im.width - nm.width) // 2, sb.height - 10)); return im

TOOLS = [('M', (30, 30, 30), 'MANUS'), ('H', (99, 102, 241), 'HOLOTAB'), ('P', (17, 17, 17), 'POKE'),
         ('P', (219, 39, 119), 'PALLY'), ('S', (59, 130, 246), 'SPARK'), ('f', (13, 148, 136), 'FOLK')]
TILES = [tile(*x) for x in TOOLS]

def band(fr, s):
    if s <= -1 or s >= 1: return
    L = -350 + (-s) * (W + 760)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.polygon([(L + 300 + 140, 0), (L + W + 700 + 140, 0), (L + W + 400 + 140, H), (L + 140, H)], fill=COR + (255,))
    d.polygon([(L + 300, 0), (L + W + 700, 0), (L + W + 400, H), (L, H)], fill=NAV + (255,))
    fr.alpha_composite(ov)
    if abs(s) < 0.25: put(fr, circle_crop(LOGO_SRC, 469, 372, 300, 160), W / 2 + (-s) * 400, H / 2, 1 - abs(s) * 4)
def trans(fr, t, D, tin=True, tout=True):
    if tin and t < 0.45: band(fr, smooth(prog(t, 0, 0.45)))
    if tout and t > D - 0.45: band(fr, -1 + smooth(prog(t, D - 0.45, D)))

def float_y(t, ph): return 8 * math.sin(t * 1.3 + ph)
def dash_path(fr, pts, frac, col=COR):
    d = ImageDraw.Draw(fr); total = poly_len(pts); n = int(total / 22)
    for k in range(int(n * frac)):
        L = k * 22; acc = 0
        for i in range(len(pts) - 1):
            seg = math.dist(pts[i], pts[i + 1])
            if acc + seg >= L:
                u = (L - acc) / seg; x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u
                d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=col + (230,)); break
            acc += seg

def bubble(txt, col, fg, w=None):
    tx = text_img(txt, 700, 32, fg); b = rrect(tx.width + 50, tx.height + 34, 26, col); b.alpha_composite(tx, (25, 17)); return b
def check(size=46, col=(22, 150, 100)):
    S = 4; n = 60 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.ellipse((0, 0, n - 1, n - 1), fill=col + (255,))
    d.line([(16 * S, 31 * S), (26 * S, 41 * S), (45 * S, 20 * S)], fill=(255, 255, 255, 255), width=7 * S, joint='curve'); return im.resize((size, size), Image.LANCZOS)
CHK = check()
# ---------- illustrations (380x300)
IW, IH = 400, 300
def win(title_dots=True):
    im = rrect(IW, IH, 24, WHT, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, IW, 46), 24, fill=(244, 240, 233, 255)); d.rectangle((0, 24, IW, 46), fill=(244, 240, 233, 255))
    for k, c in enumerate([(239, 68, 68), (245, 158, 11), (34, 197, 94)]): d.ellipse((20 + k * 26, 16, 34 + k * 26, 30), fill=c + (255,))
    return im
def phone():
    im = rrect(240, IH, 36, NAV); scr = rrect(216, IH - 24, 26, WHT); im.alpha_composite(scr, (12, 12)); return im
def pad(ph):
    im = Image.new('RGBA', (IW, IH), (0, 0, 0, 0)); im.alpha_composite(ph, ((IW - ph.width) // 2, 0)); return im
def small_bubble(txt, col, fg):
    tx = text_img(txt, 600, 22, fg); b = rrect(tx.width + 28, tx.height + 20, 16, col); b.alpha_composite(tx, (14, 10)); return b
# ---------- CTA
def share_icon(size=110, col=WHT):
    S = 4; n = 100 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(55 * S, 15 * S), (90 * S, 45 * S), (55 * S, 75 * S), (55 * S, 58 * S), (25 * S, 60 * S), (12 * S, 85 * S), (14 * S, 55 * S), (28 * S, 36 * S), (55 * S, 32 * S)], fill=col + (255,))
    return im.resize((size, size), Image.LANCZOS)
def bell_icon(size=110, col=WHT):
    S = 4; n = 100 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.pieslice((22 * S, 14 * S, 78 * S, 80 * S), 180, 360, fill=col + (255,)); d.rectangle((22 * S, 46 * S, 78 * S, 72 * S), fill=col + (255,))
    d.polygon([(22 * S, 70 * S), (78 * S, 70 * S), (88 * S, 80 * S), (12 * S, 80 * S)], fill=col + (255,))
    d.ellipse((42 * S, 80 * S, 58 * S, 94 * S), fill=col + (255,)); d.ellipse((45 * S, 6 * S, 55 * S, 16 * S), fill=col + (255,))
    return im.resize((size, size), Image.LANCZOS)
def plus_icon(size=110, col=WHT):
    S = 4; n = 100 * S; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((42 * S, 15 * S, 58 * S, 85 * S), 8 * S, fill=col + (255,)); d.rounded_rectangle((15 * S, 42 * S, 85 * S, 58 * S), 8 * S, fill=col + (255,))
    return im.resize((size, size), Image.LANCZOS)
CT1 = text_img('استفدت؟', 900, 110, INK); CT2 = text_img('خلّك معنا', 800, 64, COR)
BTN = [('شارك المقطع', 'مع أصحابك وزملائك', share_icon, (59, 130, 246)), ('تابع الحساب', 'نبض الذكاء الاصطناعي', plus_icon, COR), ('فعّل التنبيهات', 'ليصلك كل جديد', bell_icon, NAV)]
def ctacard(lab, sub, ic, col, done):
    c = rrect(920, 210, 40, WHT, 255, outline=(col + (255,)) if done else LINE + (255,), ow=4)
    cir = rrect(130, 130, 65, col); cir.alpha_composite(ic(80), (25, 25)); c.alpha_composite(cir, (920 - 40 - 130, 40))
    a = text_img(lab, 800, 54, INK); b = text_img(sub, 600, 34, GRY); c.alpha_composite(a, (920 - 200 - a.width, 42)); c.alpha_composite(b, (920 - 200 - b.width, 120))
    if done: c.alpha_composite(check(70), (50, 70))
    return shadowed(c)
CC = [(ctacard(*b, False), ctacard(*b, True)) for b in BTN]
def s_cta(t, D):
    fr = BGV.copy(); header(fr, t, 'شاركنا')
    appear(fr, CT1, W / 2, 330, t, 0.2, 0.8); appear(fr, CT2, W / 2, 470, t, 0.7, 0.8)
    T = CTA_T
    for i, (c0, c1) in enumerate(CC):
        t0 = T[i]; a = smooth(prog(t, t0, t0 + 0.6)); y = 760 + i * 290
        if a <= 0: continue
        tap = t0 + 1.0; pressed = t > tap
        sc = 1 - 0.04 * math.sin(math.pi * clamp((t - tap) / 0.3)) if pressed else 1
        if i == 2 and pressed: pass
        put(fr, c1 if pressed else c0, W / 2 + (1 - a) * 220, y, a, sc)
        if t0 + 0.4 < t < tap + 0.5:
            q = smooth(prog(t, t0 + 0.4, tap)); hx = W / 2 - 300 + 400 * (1 - q); hy = y + 160 - 140 * q
            r = 26 + (12 * math.sin(math.pi * clamp((t - tap) / 0.4)) if pressed else 0)
            d = ImageDraw.Draw(fr); d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=NAV + (150,), outline=WHT + (255,), width=4)
    stripl(fr, t); trans(fr, t, D); return fr

def _soc_pill(label, handle, col):
    a = text_img(label, 800, 30, (255, 255, 255)); b = text_img(handle, 800, 34, (255, 255, 255), rtl=False)
    w = a.width + b.width + 70; h = 74; p = rrect(w, h, 37, col)
    p.alpha_composite(a, (w - 25 - a.width, (h - a.height) // 2)); p.alpha_composite(b, (25, (h - b.height) // 2)); return p
SOC = [_soc_pill('يوتيوب', '@elkholytech', (220, 38, 38)), _soc_pill('تيك توك', '@mohamed_elkholy010', (17, 17, 17))]
def s_close(t, D):
    fr = scene_close(t, D)
    appear(fr, SOC[0], W / 2, 1715, t, 2.4, 0.5); appear(fr, SOC[1], W / 2, 1805, t, 2.6, 0.5)
    trans(fr, t, D, tout=False); return fr

def render(name, fn, D, out=OUT):
    os.makedirs(out, exist_ok=True); tmp = f'{out}/{name}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for i in range(int(round(D * 30))):
        t = i / 30; fr = fn(t, D)
        if name == FIRST and t < 0.5: fr = Image.blend(BGV, fr, smooth(prog(t, 0, 0.5)))
        p.stdin.write(fr.convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, f'{out}/{name}.mp4')

