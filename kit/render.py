import math, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = '/home/claude/fonts/'
NAVY = (11, 21, 48); CARD = (20, 34, 74); CYAN = (34, 211, 238); AMBER = (245, 158, 11)
WHITE = (255, 255, 255); MUTED = (148, 163, 184); TEAL = (14, 116, 144)
RAQM = ImageFont.Layout.RAQM
_fc = {}
def font(w, s):
    k = (w, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(f'{FD}cairo-{w}.ttf', s, layout_engine=RAQM)
    return _fc[k]
EMOJI = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)

def clamp(x, a=0, b=1): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def ease(x): return 1 - (1 - x) ** 3
def back(x, s=1.7):
    return 1 - (1 - x) ** 4  # gentle, no overshoot
def smooth(x): return x * x * (3 - 2 * x)

# ---------- element builders (RGBA layers) ----------
def text_img(txt, w, size, color, rtl=True):
    f = font(w, size)
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    kw = {'direction': 'rtl'} if rtl else {}
    bb = d.textbbox((0, 0), txt, font=f, **kw)
    pad = 10
    im = Image.new('RGBA', (bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - bb[0], pad - bb[1]), txt, font=f, fill=color, **kw)
    return im

def emoji_img(ch, size):
    im = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((80, 80), ch, font=EMOJI, embedded_color=True, anchor='mm')
    im = im.crop(im.getbbox())
    r = size / max(im.size)
    return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)

def line_with_emoji(txt, emo, w, size, color, gap=18):
    t = text_img(txt, w, size, color); e = emoji_img(emo, int(size * 0.95))
    im = Image.new('RGBA', (t.width + e.width + gap, max(t.height, e.height)), (0, 0, 0, 0))
    # RTL: text on right, emoji on left (end of sentence)
    im.alpha_composite(e, (0, (im.height - e.height) // 2))
    im.alpha_composite(t, (e.width + gap, (im.height - t.height) // 2))
    return im

def wrap_rtl(txt, w, size, maxw):
    f = font(w, size); words = txt.split(); lines = []; cur = ''
    for wd in words:
        test = (cur + ' ' + wd).strip()
        if f.getlength(test, direction='rtl') <= maxw: cur = test
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def para_img(txt, w, size, color, maxw, lh=1.55, align='right'):
    lines = wrap_rtl(txt, w, size, maxw)
    imgs = [text_img(l, w, size, color) for l in lines]
    step = int(size * lh)
    im = Image.new('RGBA', (maxw + 20, step * (len(lines) - 1) + imgs[-1].height), (0, 0, 0, 0))
    for i, li in enumerate(imgs):
        x = im.width - li.width if align == 'right' else (im.width - li.width) // 2
        im.alpha_composite(li, (x, i * step))
    return im

def rrect(w, h, r, color, alpha=255, outline=None, ow=0):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=color + (alpha,), outline=outline, width=ow)
    return im

def circle_crop(src, cx, cy, r, out):
    im = Image.open(src).convert('RGBA').crop((cx - r, cy - r, cx + r, cy + r)).resize((out * 4, out * 4), Image.LANCZOS)
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse((0, 0, im.width - 1, im.height - 1), 255)
    im.putalpha(m); return im.resize((out, out), Image.LANCZOS)

LOGO_SRC = '/home/claude/work/logo_src_tp.png'; PHOTO_SRC = '/home/claude/work/photo_src.png'  # 26 ديسمبر: شعار Tech Pulse بدل AI PULSE

# ---------- background ----------
def make_bg(base=NAVY):
    bg = Image.new('RGB', (W, H), base)
    glow = Image.new('L', (W, H), 0); g = ImageDraw.Draw(glow)
    g.ellipse((W / 2 - 700, 500, W / 2 + 700, 1500), fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(220))
    bg = Image.composite(Image.new('RGB', (W, H), (25, 60, 120)), bg, glow)
    d = ImageDraw.Draw(bg, 'RGBA')
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=(80, 140, 220, 14))
    for y in range(0, H, 60): d.line((0, y, W, y), fill=(80, 140, 220, 14))
    return bg.convert('RGBA')
BG = make_bg()

def put(frame, im, cx, cy, alpha=1.0, scale=1.0, dy=0):
    if alpha <= 0.003 or scale <= 0.01: return
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if alpha < 1:
        a = im.getchannel('A').point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    frame.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2 + dy)))

def appear(frame, im, cx, cy, t, t0, dur=0.8, rise=22, kind='rise', t_out=None):
    p = prog(t, t0, t0 + dur)
    if p <= 0: return
    a = smooth(p)
    if t_out is not None: a *= 1 - prog(t, t_out, t_out + 0.35)
    if kind == 'pop': put(frame, im, cx, cy, a, 0.94 + 0.06 * ease(p))
    else: put(frame, im, cx, cy, a, 1.0, rise * (1 - ease(p)))

# ---------- heartbeat line ----------
def hb_points(y, cx, logo_r):
    pts = []
    def beat(x0, s=1):
        return [(x0, y), (x0 + 18 * s, y), (x0 + 30 * s, y - 70), (x0 + 46 * s, y + 110), (x0 + 62 * s, y - 150), (x0 + 78 * s, y + 40), (x0 + 92 * s, y)]
    left = [(0, y), (150, y)] + beat(150) + [(cx - logo_r - 10, y)]
    right = [(cx + logo_r + 10, y)] + [(p[0], p[1]) for p in beat(cx + logo_r + 120)] + [(W, y)]
    return left, right

def poly_len(pts): return sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
def partial(pts, frac):
    tot = poly_len(pts) * frac; out = [pts[0]]
    for i in range(len(pts) - 1):
        L = math.dist(pts[i], pts[i + 1])
        if tot >= L: out.append(pts[i + 1]); tot -= L
        else:
            f = tot / L if L else 0
            out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)); break
    return out

def draw_glow_line(frame, pts, dot=True):
    if len(pts) < 2: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.line(pts, fill=CYAN + (255,), width=14, joint='curve')
    lay = lay.filter(ImageFilter.GaussianBlur(14))
    frame.alpha_composite(lay)
    d = ImageDraw.Draw(frame); d.line(pts, fill=(160, 240, 255, 255), width=5, joint='curve')
    if dot:
        x, y = pts[-1]; d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(255, 255, 255, 255))

# ---------- rights strip ----------
PHOTO_S = circle_crop(PHOTO_SRC, 285, 285, 278, 64)
_n = text_img('MOHAMED ELKHOULI', 700, 30, WHITE, rtl=False)
_s = text_img('Tech Pulse • نبض التقنية', 500, 24, (125, 211, 252))
_row_w = PHOTO_S.width + 14 + _n.width
STRIP = Image.new('RGBA', (max(_row_w, _s.width) + 20, 64 + 8 + _s.height), (0, 0, 0, 0))
_x0 = (STRIP.width - _row_w) // 2
STRIP.alpha_composite(PHOTO_S, (_x0, 0))
STRIP.alpha_composite(_n, (_x0 + PHOTO_S.width + 14, (64 - _n.height) // 2))
STRIP.alpha_composite(_s, ((STRIP.width - _s.width) // 2, 64 + 4))
def strip(frame, t, t0=0.3):
    p = smooth(prog(t, t0, t0 + 0.9)); put(frame, STRIP, W / 2, 1830, p * 0.9, 1.0, 20 * (1 - p))

def topbar(frame, color):
    ImageDraw.Draw(frame).rectangle((0, 0, W, 14), fill=color + (255,))

# ---------- scenes ----------
LOGO_BIG = circle_crop(LOGO_SRC, 469, 372, 300, 440)
TITLE = text_img('نبض التقنية', 900, 96, WHITE)
AIP = text_img('AI ⚡ PULSE'.replace('⚡', '•'), 800, 54, CYAN, rtl=False)
PHOTO_M = circle_crop(PHOTO_SRC, 285, 285, 278, 190)
NAME_I = text_img('MOHAMED ELKHOULI', 700, 40, MUTED, rtl=False)

def scene_intro(t, D):
    fr = BG.copy(); cy = 720; R = 220
    L, Rt = hb_points(cy, W / 2, R)
    draw_glow_line(fr, partial(L, ease(prog(t, 0.2, 1.4))), dot=t < 1.4)
    if t > 1.3: draw_glow_line(fr, partial(Rt, ease(prog(t, 1.4, 2.3))), dot=t < 2.3)
    p = prog(t, 1.2, 1.9)
    if p > 0:
        rr = int(R + 260 * ease(prog(t, 1.2, 2.2))); ra = int(140 * (1 - prog(t, 1.2, 2.2)))
        if ra > 0:
            ImageDraw.Draw(fr).ellipse((W / 2 - rr, cy - rr, W / 2 + rr, cy + rr), outline=(160, 220, 255, ra), width=4)
        put(fr, LOGO_BIG, W / 2, cy, ease(p), 0.9 + 0.1 * ease(p))
    # title wipe right->left
    pt = ease(prog(t, 2.5, 3.5))
    if pt > 0:
        w = int(TITLE.width * pt); crop = TITLE.crop((TITLE.width - w, 0, TITLE.width, TITLE.height))
        fr.alpha_composite(crop, (int(W / 2 + TITLE.width / 2 - w), int(1060 - TITLE.height / 2)))
    pa = ease(prog(t, 3.5, 4.1))
    if pa > 0:
        put(fr, AIP, W / 2, 1170, pa)
        d = ImageDraw.Draw(fr); lw = int(200 * pa)
        d.line((W / 2 - 170 - lw, 1172, W / 2 - 170, 1172), fill=CYAN + (180,), width=3)
        d.line((W / 2 + 170, 1172, W / 2 + 170 + lw, 1172), fill=CYAN + (180,), width=3)
    appear(fr, PHOTO_M, W / 2, 1390, t, 4.2, 0.5, kind='pop')
    appear(fr, NAME_I, W / 2, 1530, t, 4.6, 0.5)
    return fr

PILL = rrect(420, 96, 48, AMBER); _pt = text_img('معلومة سريعة', 800, 44, NAVY)
PILL.alpha_composite(_pt, ((420 - _pt.width) // 2 + 30, (96 - _pt.height) // 2))
_pe = emoji_img('⚡', 46); PILL.alpha_composite(_pe, (50, 25))
C1 = text_img('جوالك فيه', 800, 110, WHITE)
C2 = text_img('8 جيجا رام', 900, 130, CYAN)
C3 = text_img('و 256 تخزين…', 900, 130, AMBER)
C4 = line_with_emoji('وش الفرق؟', '🤔', 900, 110, WHITE)
C5 = text_img('تابع للنهاية ⬅', 700, 52, MUTED)
C5 = text_img('تابع للنهاية', 700, 54, MUTED)
def scene_cover(t, D):
    fr = BG.copy(); topbar(fr, CYAN)
    appear(fr, PILL, W / 2, 330, t, 0.1, kind='pop')
    appear(fr, C1, W / 2, 560, t, 0.4)
    appear(fr, C2, W / 2, 730, t, 0.8, kind='pop')
    appear(fr, C3, W / 2, 900, t, 1.3, kind='pop')
    appear(fr, C4, W / 2, 1150, t, 2.0, kind='pop')
    if t > 2.8:
        a = 0.8 + 0.2 * math.sin((t - 2.8) * 2.2)
        put(fr, C5, W / 2, 1400, ease(prog(t, 2.8, 3.2)) * a)
    strip(fr, t); return fr

def card_scene(icon, title, title_c, sub, bullets, bar):
    ICON = emoji_img(icon, 200); T = text_img(title, 900, 116, title_c); S = text_img(sub, 800, 80, WHITE)
    BUL = []
    for mark, txt in bullets:
        p = para_img(txt, 600, 50, WHITE, 760)
        m = emoji_img(mark, 46)
        im = Image.new('RGBA', (p.width + 70, p.height), (0, 0, 0, 0))
        im.alpha_composite(p, (0, 0)); im.alpha_composite(m, (p.width + 14, 18)); BUL.append(im)
    CARDH = sum(b.height for b in BUL) + 60 * (len(BUL) - 1) + 120
    CARD_I = rrect(960, CARDH, 50, CARD, outline=bar + (120,), ow=3)
    def f(t, D):
        fr = BG.copy(); topbar(fr, bar)
        p = prog(t, 0.1, 0.7)
        if p > 0: put(fr, ICON, W / 2, 300 + 5 * math.sin(t * 1.6), ease(p), 0.9 + 0.1 * ease(p))
        appear(fr, T, W / 2, 530, t, 0.5)
        appear(fr, S, W / 2, 680, t, 0.9)
        top = 830
        cp = ease(prog(t, 1.2, 1.7))
        put(fr, CARD_I, W / 2, top + CARDH / 2, cp, 1.0, 25 * (1 - cp))
        y = top + 60
        for i, b in enumerate(BUL):
            appear(fr, b, W / 2, y + b.height / 2, t, 1.7 + i * 1.1, 0.8, rise=18)
            y += b.height + 60
        strip(fr, t); return fr
    return f

scene_ram = card_scene('⚡', 'الرام RAM', CYAN, '= طاولة المكتب',
    [('✅', 'ذاكرة سريعة يشتغل عليها جوالك الحين'), ('✅', 'كل ما كبرت: تفتح تطبيقات أكثر بدون تعليق'), ('⚠️', 'مؤقتة: تنمسح لما تطفي الجوال')], CYAN)
scene_sto = card_scene('📦', 'التخزين Storage', AMBER, '= الأرشيف',
    [('✅', 'مكان حفظ صورك وتطبيقاتك وملفاتك'), ('✅', 'كل ما كبر: تحفظ أكثر وتبعد عن «المساحة ممتلئة»'), ('✅', 'دائم: يبقى محفوظ حتى لو طفيت الجوال')], AMBER)

CMP_T = line_with_emoji('مقارنة سريعة', '🔍', 900, 100, WHITE)
H1 = line_with_emoji('الرام', '⚡', 900, 76, CYAN); H2 = line_with_emoji('التخزين', '📦', 900, 76, AMBER)
ROWS = [('السرعة', 'أسرع بكثير', 'أبطأ'), ('السعة', 'أصغر (مثل 8 جيجا)', 'أكبر (مثل 256 جيجا)'), ('لما تطفي الجوال', 'تنمسح', 'تبقى محفوظة')]
ROW_I = []
for lab, a, b in ROWS:
    im = rrect(960, 250, 40, CARD)
    l = text_img(lab, 600, 42, MUTED); im.alpha_composite(l, ((960 - l.width) // 2, 18))
    ta = text_img(a, 800, 52, CYAN); tb = text_img(b, 800, 50, AMBER)
    im.alpha_composite(ta, (720 - ta.width // 2, 140 - ta.height // 2)); im.alpha_composite(tb, (240 - tb.width // 2, 140 - tb.height // 2))
    ImageDraw.Draw(im).line((480, 95, 480, 215), fill=(255, 255, 255, 40), width=2)
    ROW_I.append(im)
def scene_cmp(t, D):
    fr = BG.copy(); topbar(fr, CYAN)
    appear(fr, CMP_T, W / 2, 260, t, 0.1, kind='pop')
    appear(fr, H1, 780, 470, t, 0.6); appear(fr, H2, 300, 470, t, 0.8)
    for i, r in enumerate(ROW_I):
        p = smooth(prog(t, 1.2 + i * 1.2, 2.1 + i * 1.2))
        put(fr, r, W / 2 + 60 * (1 - p), 680 + i * 300, p)
    strip(fr, t); return fr

TIP_T = text_img('نصيحة قبل الشراء', 900, 100, AMBER); TIP_I = emoji_img('💡', 190)
TIPS = [('📱', 'استخدام عادي (تواصل ويوتيوب): 8 جيجا رام تكفي غالبًا'), ('🎮', 'ألعاب ومهام ثقيلة: كل ما زاد الرام كان أريح'), ('📸', 'تصوّر كثير؟ لا تنزل عن 256 جيجا تخزين')]
TIP_B = []
for e, txt in TIPS:
    p = para_img(txt, 600, 48, WHITE, 760); m = emoji_img(e, 50)
    im = Image.new('RGBA', (p.width + 76, p.height), (0, 0, 0, 0)); im.alpha_composite(p, (0, 0)); im.alpha_composite(m, (p.width + 16, 14)); TIP_B.append(im)
TCARDH = sum(b.height for b in TIP_B) + 60 * 2 + 120
TCARD = rrect(960, TCARDH, 50, CARD, outline=AMBER + (120,), ow=3)
SAVE = line_with_emoji('احفظ المقطع لوقت الشراء', '📲', 900, 64, CYAN)
def scene_tip(t, D):
    fr = BG.copy(); topbar(fr, AMBER)
    p = prog(t, 0.1, 0.7)
    if p > 0: put(fr, TIP_I, W / 2, 270 + 5 * math.sin(t * 1.6), ease(p), 0.9 + 0.1 * ease(p))
    appear(fr, TIP_T, W / 2, 490, t, 0.5)
    top = 640; cp = ease(prog(t, 0.9, 1.4))
    put(fr, TCARD, W / 2, top + TCARDH / 2, cp, 1.0, 25 * (1 - cp))
    y = top + 60
    for i, b in enumerate(TIP_B):
        appear(fr, b, W / 2, y + b.height / 2, t, 1.4 + i * 1.2, 0.8, rise=18); y += b.height + 60
    if t > 5.0:
        put(fr, SAVE, W / 2, top + TCARDH + 110, ease(prog(t, 5.0, 5.4)), 1 + 0.015 * math.sin((t - 5) * 2.2))
    strip(fr, t); return fr

WHITE_BG = Image.new('RGBA', (W, H), WHITE + (255,))
LOGO_C = circle_crop(LOGO_SRC, 469, 372, 300, 420)
CT = text_img('نبض التقنية', 900, 84, NAVY); CA = text_img('TECH PULSE', 800, 54, TEAL, rtl=False)
CF = rrect(800, 140, 70, NAVY); _cf = text_img('تابعنا ليصلك كل جديد', 800, 62, WHITE); CF.alpha_composite(_cf, ((800 - _cf.width) // 2, (140 - _cf.height) // 2))
PH_C = circle_crop(PHOTO_SRC, 285, 285, 278, 170); NM_C = text_img('MOHAMED ELKHOLY', 700, 36, NAVY, rtl=False)
def scene_close(t, D):
    fr = BG.copy()
    put(fr, WHITE_BG, W / 2, H / 2, smooth(prog(t, 0, 0.7)))
    d = ImageDraw.Draw(fr); d.rectangle((0, 0, W, 18), fill=CYAN + (255,)); d.rectangle((0, H - 18, W, H), fill=AMBER + (255,))
    p = prog(t, 0.3, 0.9)
    if p > 0: put(fr, LOGO_C, W / 2, 560, ease(p), 0.9 + 0.1 * ease(p))
    appear(fr, CT, W / 2, 870, t, 0.8); appear(fr, CA, W / 2, 975, t, 1.0)
    appear(fr, CF, W / 2, 1180, t, 1.3, kind='pop')
    appear(fr, PH_C, W / 2, 1450, t, 1.8, kind='pop'); appear(fr, NM_C, W / 2, 1600, t, 2.1)
    return fr

SCENES = {'0_intro': (scene_intro, 7.0), '1_cover': (scene_cover, 4.5), '2_ram': (scene_ram, 6.0), '3_sto': (scene_sto, 6.0),
          '4_cmp': (scene_cmp, 6.0), '5_tip': (scene_tip, 6.6), '6_close': (scene_close, 4.0)}

def fade_mult(name, t, D):
    a = 1.0
    if name not in ('0_intro',): a *= smooth(prog(t, 0, 0.5))
    if name != '6_close': a *= 1 - smooth(prog(t, D - 0.5, D))
    return a

def render(name, out_dir='scenes'):
    fn, D = SCENES[name]; os.makedirs(out_dir, exist_ok=True)
    tmp = f'{out_dir}/{name}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    n = int(round(D * FPS))
    for i in range(n):
        t = i / FPS; fr = fn(t, D)
        a = fade_mult(name, t, D)
        if a < 1: fr = Image.blend(BG, fr, a)
        p.stdin.write(fr.convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, f'{out_dir}/{name}.mp4')

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        name = sys.argv[2]; t = float(sys.argv[3]); fn, D = SCENES[name]
        fn(t, D).convert('RGB').save(f'still_{name}_{t}.jpg', quality=90)
    else:
        for n in sys.argv[1:]: render(n)
