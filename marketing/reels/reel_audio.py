"""Music bed + sound effects + voice for a TSG reel.
python3 reel_audio.py events.json voice.mp3 out.wav
events.json: {"dur":30, "whoosh":[t..], "pop":[t..], "ping":[t..], "click":[[t0,n,gap]..], "boom":[t..], "chime":[t..], "fail":[t..], "ring":[[t0,dur]..], "riser":[t..]}
"""
import sys, json, subprocess, numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
E=json.load(open(sys.argv[1])); VOICE=sys.argv[2] if len(sys.argv)>2 else None; OUT=sys.argv[3] if len(sys.argv)>3 else 'mix.wav'
SR=48000; DUR=E['dur']; N=int(SR*DUR); rng=np.random.default_rng(7)
T=lambda d: np.arange(int(SR*d))/SR
def add(b,t0,x,g=1.):
    i=int(t0*SR); j=min(N,i+len(x))
    if 0<=i<N: b[i:j]+=x[:j-i]*g
mtof=lambda m:440*2**((m-69)/12)
def ad(n,a,d):
    t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-np.maximum(0,t-a)/d)
def filt(x,kind,f,o=2):
    b,a=sg.butter(o,np.array(f)/(SR/2),kind); return sg.lfilter(b,a,x)
L=np.zeros(N); R=np.zeros(N); D=np.zeros(N)
BPM=110; beat=60/BPM; bar=4*beat
ch=[[45,52,57,60,64],[41,48,53,57,60],[48,55,60,64,67],[43,50,55,59,62]]  # Am F C G
drop=E.get('drop',[])  # [[t0,t1]] quiet sections
quiet=lambda t:any(a<=t<b for a,b in drop)
for b in range(int(DUR/bar)+2):
    c=ch[b%4]; t0=b*bar
    d=bar+.5; t=T(d); e=np.minimum(1,t/.5)*np.minimum(1,np.maximum(0,d-t)/.5)
    for i,m in enumerate(c[1:]):
        f=mtof(m+12); w1=np.sin(2*np.pi*f*1.003*t)+.25*np.sin(4*np.pi*f*t); w2=np.sin(2*np.pi*f*.997*t)+.25*np.sin(4*np.pi*f*t)
        add(L,t0,w1*e,.012); add(R,t0,w2*e,.012)
    # sub bass pulses (8ths, sidechain feel)
    for k in range(8):
        tt=t0+k*beat/2; f=mtof(c[0]-12); t=T(beat/2); e=ad(len(t),.01,.12)*(1-np.exp(-t*40))
        w=np.tanh(2*np.sin(2*np.pi*f*t)); add(L,tt,w*e,.05); add(R,tt,w*e,.05)
    # arp 16ths
    pat=[0,2,3,4,3,2,1,2]
    for k in range(16):
        tt=t0+k*beat/4
        if quiet(tt) and k%2: continue
        m=c[pat[k%8]]+24; f=mtof(m); t=T(.25); e=ad(len(t),.003,.07)
        w=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*e; g=.016 if k%4 else .022
        add(L,tt,w,g*(1.2 if k%2 else .8)); add(R,tt,w,g*(.8 if k%2 else 1.2))
    for k in range(4):
        tt=t0+k*beat
        if tt<bar*.5 or quiet(tt) or tt>DUR-2.2: continue
        t=T(.3); f=110*np.exp(-t*25)+45; ph=2*np.pi*np.cumsum(f)/SR; add(D,tt,np.sin(ph)*ad(len(t),.002,.13),.25)
        if k%2: t=T(.2); add(D,tt,filt(rng.standard_normal(len(t)),'high',1500)*ad(len(t),.001,.07),.07)
        for h in (.5,):
            t=T(.05); add(D,tt+beat*h,filt(rng.standard_normal(len(t)),'high',8000)*ad(len(t),.001,.014),.06)
tt=np.arange(N)/SR; fade=np.minimum(1,tt/.8)*np.clip((DUR-tt)/1.5,0,1)
for r in E.get('riser',[]):
    t=T(1.2); n=filt(rng.standard_normal(len(t)),'band',[500,7000])*(t/1.2)**2.4; add(D,r-1.2,n,.10)
FX=np.zeros(N)
def whoosh(t0,d=.55,g=.2):
    t=T(d); n=rng.standard_normal(len(t)); e=np.sin(np.pi*np.clip(t/d,0,1))**1.5; add(FX,t0-.12,filt(n,'band',[350,4500])*e,g)
def pop(t0,f=760,g=.16,d=.06):
    t=T(d+.05); fr=f*(1+1.0*np.exp(-t*70)); add(FX,t0,np.sin(2*np.pi*np.cumsum(fr)/SR)*ad(len(t),.002,d*.5),g)
def click(t0,g=.1):
    t=T(.02); add(FX,t0,filt(rng.standard_normal(len(t)),'high',2500)*ad(len(t),.0005,.004),g)
def bell(t0,f,g=.1,d=.6):
    t=T(d*1.6); e=ad(len(t),.002,d*.4); add(FX,t0,(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t)+.15*np.sin(2*np.pi*f*3.03*t))*e,g)
def boom(t0,g=.45):
    t=T(.8); f=65*np.exp(-t*3)+36; add(FX,t0,np.sin(2*np.pi*np.cumsum(f)/SR)*ad(len(t),.003,.3),g)
    for k,f in enumerate((1046,1568,2093)): bell(t0+.03+k*.05,f,.05,.7)
for t0 in E.get('whoosh',[]): whoosh(t0)
for t0 in E.get('pop',[]): pop(t0,700+rng.random()*300)
for t0 in E.get('ping',[]): bell(t0,1568,.08,.45); bell(t0+.07,2093,.06,.45)
for t0,n,gap in E.get('click',[]):
    for i in range(n): click(t0+i*gap)
for t0 in E.get('boom',[]): boom(t0)
for t0 in E.get('chime',[]):
    for k,f in enumerate((523,659,784,1046)): bell(t0+k*.08,f,.09,.7)
for t0 in E.get('fail',[]):
    for k,f in enumerate((392,330)): t=T(.3); add(FX,t0+k*.16,np.sign(np.sin(2*np.pi*f*t))*ad(len(t),.003,.08)*.5,.06)
for t0,d in E.get('ring',[]):
    for k in np.arange(t0,t0+d,1.2):
        t=T(.9); w=(np.sin(2*np.pi*440*t)+np.sin(2*np.pi*480*t))*(np.sin(2*np.pi*20*t)>0)*np.minimum(1,(.9-t)/.05); add(FX,k,w,.025)
voice=np.zeros(N)
if VOICE:
    raw=subprocess.run(['ffmpeg','-v','error','-i',VOICE,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    v=np.frombuffer(raw,np.float32).astype(float); voice[:min(N,len(v))]=v[:N]
env=np.sqrt(sg.lfilter(*sg.butter(1,5/(SR/2)),voice**2)); env=np.clip(env/(env.max()+1e-9)*3,0,1); env=sg.lfilter(*sg.butter(1,2/(SR/2)),env)
duck=1-.6*env
def rms(a): return np.sqrt((a**2).mean())+1e-9
mus=np.stack([L+D,R+D],1)*fade[:,None]
vr=rms(voice) if VOICE else .05
mg=vr/rms(mus)*10**(-13/20); fg=vr/rms(FX)*10**(-9/20) if rms(FX)>1e-6 else 0
if not VOICE: mg*=1.8
out=voice[:,None]+mus*duck[:,None]*mg+FX[:,None]*fg
out=out/np.max(np.abs(out))*.95
wf.write(OUT,SR,(out*32767).astype(np.int16)); print('ok',OUT)
