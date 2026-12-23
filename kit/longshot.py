import sys, math
_src = open('/home/claude/work/search.py').read()
exec(_src.split("H1 = text_img(")[0])
_s2 = open('/home/claude/work/search.py').read()
exec(_s2[_s2.index("def row2("):_s2.index("def s_3(")])
HTAG = 'TECH TIP #5'; OUTD = 'longscenes'

def page_img(w=300, h=1400, seed=0):
    c = rrect(w, h, 18, WH, 255, outline=LINE + (255,), ow=3); d = ImageDraw.Draw(c)
    d.rounded_rectangle((16, 16, w - 16, 70), 10, fill=(219, 234, 254, 255))
    y = 90; k = seed
    while y < h - 40:
        if k % 5 == 2: d.rounded_rectangle((16, y, w - 16, y + 120), 12, fill=TH_C[k % 8] + (255,)); y += 136
        else:
            for j in range(3): d.rounded_rectangle((16, y + j * 22, w - 16 - ((k + j) % 3) * 40, y + j * 22 + 12), 6, fill=(226, 232, 240, 255))
            y += 84
        k += 1
    return c
SHOT = page_img(180, 300)
def s_1(t, D):
    fr = BGV.copy(); header(fr, 5, TAG)
    put(fr, text_img('تصوّر الصفحة', 900, 96, INK), W / 2, 290); put(fr, text_img('عشر سكرينات؟', 900, 110, COR), W / 2, 420)
    m = smooth(prog(t, 0.55 * D, 0.55 * D + 0.6))
    if m < 1:
        for i in range(10):
            ang = (i - 4.5) * 7 * (1 - m); x = W / 2 + (i - 4.5) * 46 * (1 - m); y = 900 + abs(i - 4.5) * 10 * (1 - m)
            put(fr, shadowed(SHOT.rotate(ang, expand=True, resample=Image.BICUBIC)), x, y, 1 - m * 0.9)
    if m > 0:
        tall = shadowed(page_img(300, 760, 3)); put(fr, tall, W / 2, 1080, m, 0.8 + 0.2 * back(m))
    if t > 0.3 * D: put(fr, pill('بس…', RED), W / 2, 590, smooth(prog(t, 0.3 * D, 0.3 * D + 0.25)), 1.3)
    if m > 0.3: put(fr, pill('لقطة وحدة للصفحة كاملة!', GRN), W / 2, 1540, smooth(prog(t, 0.6 * D, 0.6 * D + 0.4)))
    add_me(fr, t, D, 'R', 0.0); stripl(fr, 5); trans(fr, t, D, tin=False); return fr

def s_2(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('آيفون', (17, 24, 39)), W / 2, 280, t, 0.1, 0.4); appear(fr, text_img('الصفحة كاملة', 900, 80, INK), W / 2, 390, t, 0.2, 0.5)
    steps2(fr, t, D, ['صوّر الشاشة', 'اضغط الصورة الصغيرة', 'اختر: الصفحة كاملة'], (59, 130, 246), 0.05, 0.2, 600)
    appear(fr, text_img('تشتغل في سفاري والتطبيقات المدعومة', 700, 38, GRY), W / 2, 1110, t, 0.7 * D, 0.5)
    add_bot(fr, t, D, 'L'); stripl(fr, t); trans(fr, t, D); return fr

def s_3(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, pill('أندرويد', GRN), W / 2, 280, t, 0.1, 0.4); appear(fr, text_img('التقاط المزيد', 900, 80, INK), W / 2, 390, t, 0.2, 0.5)
    steps2(fr, t, D, ['صوّر الشاشة', 'اضغط: التقاط المزيد', 'سامسونج: سهم التمرير'], GRN, 0.05, 0.22, 600)
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

LONG = page_img(380, 2200, 1)
def s_4(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('مقال • موقع • محادثة', 900, 70, INK), W / 2, 300, t, 0.1, 0.5)
    a = smooth(prog(t, 0.2, 0.6))
    if a > 0:
        win_h = 860; off = int(clamp((t - 0.4) / (D - 1.2)) * (LONG.height - win_h))
        view = LONG.crop((0, off, LONG.width, off + win_h)); frame = rrect(420, win_h + 40, 40, (17, 24, 39)); frame.alpha_composite(view, (20, 20))
        put(fr, shadowed(frame), W / 2, 920, a)
    appear(fr, text_img('كلها في صورة وحدة!', 900, 84, COR), W / 2, 1460, t, 0.55 * D, 0.5)
    add_me(fr, t, D, 'L', 0.3); stripl(fr, t); trans(fr, t, D); return fr

CH = [('3', (59, 130, 246)), ('5', (245, 158, 11)), ('+10', RED)]
def s_5(t, D):
    fr = BGV.copy(); header(fr, t, TAG)
    appear(fr, text_img('كم سكرين صوّرت', 900, 92, INK), W / 2, 330, t, 0.1, 0.5); appear(fr, text_img('لنفس الصفحة قبل؟', 900, 92, COR), W / 2, 450, t, 0.3, 0.5)
    for i, (s, c) in enumerate(CH): appear(fr, pill(s, c), W / 2 + (i - 1) * 200, 700, t, 0.6 + i * 0.2, 0.4, kind='pop')
    appear(fr, pill('اكتبها في التعليقات', COR), W / 2, 950, t, 0.4 * D, 0.5)
    appear(fr, text_img('وتابعنا لحيلة بكرة!', 900, 70, NAV), W / 2, 1120, t, 0.65 * D, 0.5)
    add_bot(fr, t, D, 'R'); stripl(fr, t); trans(fr, t, D); return fr

def cover(): return s_1(0.0, 10)
SC = {'s1': s_1, 's2': s_2, 's3': s_3, 's4': s_4, 's5': s_5, 's6': s_close}
if sys.argv[1] == 'still':
    n, t, D = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SC[n](t, D).convert('RGB').save(f'chk/ls_{n}_{t}.jpg', quality=85)
elif sys.argv[1] == 'cover': cover().convert('RGB').save('cover_long.jpg', quality=92)
else:
    for a in sys.argv[2:]:
        n, D = a.split('='); render(n, SC[n], float(D), out=OUTD)
