"""segs.py file.mp3 ... : print duration and speech segments (start-end) using an RMS envelope"""
import sys, subprocess, numpy as np
def load(f):
    raw = subprocess.run(["ffmpeg","-v","quiet","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(float)/32768
def segs(x, gap=0.12, hop=0.01):
    n = int(16000*hop); fr = len(x)//n
    rms = np.sqrt(np.mean(x[:fr*n].reshape(fr,n)**2,1)+1e-12)
    db = 20*np.log10(rms); thr = max(db.max()-38, -55)
    on = db > thr
    out=[]; i=0
    while i<fr:
        if on[i]:
            j=i
            while j<fr and on[j]: j+=1
            out.append([i*hop,j*hop]); i=j
        else: i+=1
    m=[]
    for s,e in out:
        if m and s-m[-1][1] < gap: m[-1][1]=e
        else: m.append([s,e])
    return [(round(s,2),round(e,2)) for s,e in m if e-s>0.04], len(x)/16000
if __name__=="__main__":
    for f in sys.argv[1:]:
        sg,d = segs(load(f))
        print(f"{f.split('/')[-1]:55s} dur {d:5.2f}  " + " ".join(f"{s:.2f}-{e:.2f}" for s,e in sg))
