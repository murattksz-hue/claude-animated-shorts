import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=48000;SEG=3.8;DUR=SEG;N=int(SR*DUR);rng=np.random.default_rng(4)
def bp(x,lo,hi):return sosfilt(butter(2,[lo,hi],'bandpass',fs=SR,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,'lowpass',fs=SR,output='sos'),x)
L=np.zeros(N);R=np.zeros(N)
def add(s,t0,pan=0.5,g=1.):
    i=int(t0*SR);s=s[:N-i]*g;L[i:i+len(s)]+=s*np.sqrt(1-pan);R[i:i+len(s)]+=s*np.sqrt(pan)
def whoosh(d,lo,hi,up=True):
    n=int(SR*d);k=np.arange(n)/n;e=(k**2 if up else (1-k)**2)*np.sin(np.pi*np.minimum(k*1.1,1))**0.5;return bp(rng.standard_normal(n),lo,hi)*e
def boom(f0=55,d=1.2):
    n=int(SR*d);k=np.arange(n)/SR;return (np.sin(2*np.pi*(f0*k+20*(1-np.exp(-k/0.06))*0.06))*np.exp(-k/0.35)+lp(rng.standard_normal(n),400)*np.exp(-k/0.12)*0.6)
def ping(f,d,g=1):
    n=int(SR*d*5);k=np.arange(n)/SR;return (np.sin(2*np.pi*f*k)+0.35*np.sin(2*np.pi*f*2.76*k)*np.exp(-k/(d*0.4)))*np.exp(-k/d)*np.minimum(1,k/0.002)*g
def chord(t0,fs,d=2.0,g=0.12):
    for j,f in enumerate(fs):add(ping(f,d*0.5,g),t0+0.02*j,0.3+0.1*j)
# 2: ring
o=0;add(whoosh(1.3,300,3000)*0.45,o);add(boom(70,0.8)*0.5,o+1.15);chord(o+1.2,[329.6,493.9,659.3,987.8]);add(whoosh(0.8,2000,9000,False)*0.2,o+2.1);add(ping(1318.5,0.15,0.2),o+2.15);add(ping(1568,0.12,0.18),o+2.3);add(ping(1760,0.15,0.2),o+3.05);add(ping(2093,0.15,0.18),o+3.12)
ir=rng.standard_normal(int(SR*1.4))*np.exp(-np.arange(int(SR*1.4))/SR/0.35)*0.05;ir[0]=1
L=fftconvolve(L,ir)[:N];R=fftconvolve(R,np.roll(ir,29))[:N]
st=np.stack([L,R],1);st=np.tanh(st/(np.percentile(np.abs(st),99.95)*1.1))*0.9;st*=0.89/np.max(np.abs(st))
st*=np.minimum(1,(DUR-np.arange(N)/SR)/0.25)[:,None];wavfile.write('outro.wav',SR,(st*32767).astype(np.int16));print('ok')
