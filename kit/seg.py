import sys, re, subprocess
txt, wav = sys.argv[1], sys.argv[2]
paras = [p for p in open(txt).read().split('\n\n')]
paras[0] = '\n'.join(l for l in paras[0].split('\n') if not l.startswith('#'))
L = [len(re.sub(r'[\u064B-\u0652\s]', '', p)) for p in paras]
dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav]))
out = subprocess.run(['ffmpeg','-i',wav,'-af','silencedetect=noise=-38dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
ends=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]; ds=[float(x) for x in re.findall(r'silence_duration: ([\d.]+)',out)]
sil=[(e-d, e) for e, d in zip(ends, ds)]
lead = sil[0][1] if sil and sil[0][0] < 0.05 else 0
speech_end = sil[-1][0] if sil and sil[-1][1] > dur - 0.05 else dur
tot=sum(L); acc=0; bounds=[]
for l in L[:-1]:
    acc += l; est = lead + (speech_end - lead) * acc / tot
    c = min([s for s in sil if 0.05 < s[0] < dur - 0.1], key=lambda s: abs((s[0]+s[1])/2 - est))
    bounds.append(round((c[0]+c[1])/2, 3))
print(' '.join(map(str, [lead] + bounds + [speech_end, dur])))
