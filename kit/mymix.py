# usage: mymix.py vo.wav out.wav "ins_t:ins_d,..." offset dur0 dur1 ...
import numpy as np, wave, sys, subprocess
SR=48000; src,out_name,ins,off=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]); durs=[float(x) for x in sys.argv[5:]]
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af','loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000','-ac','1','/tmp/vo_tmp.wav'],check=True)
w=wave.open('/tmp/vo_tmp.wav'); vo=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
if ins.strip():
    for it in sorted([x.split(':') for x in ins.split(',')], key=lambda p:-float(p[0])):
        i=int(float(it[0])*SR); vo=np.concatenate([vo[:i],np.zeros(int(float(it[1])*SR)),vo[i:]])
T=sum(durs); out=np.zeros(int(T*SR)+SR*2); s=int(off*SR); out[s:s+len(vo)]+=vo
rng=np.random.default_rng(7)
def air(d=0.9,g=0.045):
    n=int(d*SR); x=rng.standard_normal(n); y=np.zeros(n); a=0.04
    for i in range(1,n): y[i]=y[i-1]+a*(x[i]-y[i-1])
    return y/np.abs(y).max()*np.sin(np.pi*np.linspace(0,1,n))**2*g
t=durs[0]
for d in durs[1:-1]:
    t+=d; i=int((t-0.45)*SR); a=air(); out[i:i+len(a)]+=a
out=np.clip(out[:int(T*SR)],-1,1)
w=wave.open(out_name,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print(T)
