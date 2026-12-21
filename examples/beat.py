import numpy as n,wave
s=48000
t=n.arange(s*10)/s
a=t*0
for j in range(40):
 x=n.maximum(t-j*.25,0)
 if j%2==0:a+=.64*n.sin(6.283*(52*x-2*n.exp(-40*x)))*n.exp(-13*x)
 a+=n.random.default_rng(j).normal(size=len(x))*(x>0)*n.exp(-x*65)*(.15 if j%4==2 else .04)
 if j%8 in (0,3,5,6):
  f=[293.66,440,523.25,659.25,587.33,440,392,329.63][(j//8+j%8)%8]
  a+=.24*n.sin(6.283*f*x)*n.exp(-6*x)*n.minimum(1,x*180)
a*=n.minimum(1,(10-t)*3)
with wave.open('public/music.wav','wb') as w:
 w.setparams((1,2,s,0,'NONE',''));w.writeframes((n.tanh(a)*31000).astype('<i2').tobytes())
