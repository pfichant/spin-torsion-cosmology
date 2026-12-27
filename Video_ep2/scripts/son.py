"""python son.py sortie.wav duree_ouverture duree_fin [voix.wav] : bruitage de l'épisode 2, calé sur les scènes"""
import sys,numpy as np
from bruitage import *
from rythme import livre,TOT
TO,TF=float(sys.argv[2]),float(sys.argv[3]);D=TO+TOT+TF;P=Piste(D,2);V=lambda s:TO+livre(s);r=np.random.default_rng(12)
ACC=[(0,(65.41,130.81,196,261.63)),(V(0),(65.41,98,155.56,196)),(V(21),(73.42,146.83,220,293.66)),(V(29.6),(65.41,130.81,155.56,196)),(V(54.4),(58.27,116.54,174.61,233.08)),(V(71.3),(73.42,146.83,220,329.63)),(V(89.2),(65.41,130.81,196,246.94)),(V(97),(58.27,116.54,174.61)),(V(110),(55,110,164.81)),(V(118),(61.74,123.47,185,246.94)),(V(133),(65.41,130.81,196,329.63)),(V(154.4),(73.42,110,174.61,220)),(V(175.3),(61.74,92.5,185,246.94)),(V(189.9),(65.41,98,196,261.63)),(V(204),(65.41,130.81,196,261.63,329.63)),(D,())]
for (a,n),(b,_) in zip(ACC,ACC[1:]): P.nappe(a,b,n,g=.05)
P.fluide(max(TO-3,0),V(15),.05);P.fluide(V(133),V(153.5),.05)
# cristallisation : cristaux de plus en plus nombreux, puis souffle des membranes
for q in 8.8+11.5*np.sort(r.uniform(0,1,64)**.75): P.cloche(V(q),r.choice([523.25,587.33,783.99,987.77,1174.7,1567.98]),r.uniform(.012,.04),r.uniform(.05,.95),3.5)
P.souffle(V(11.5),V(20.5),220,900,.12)
def tour(a,b,f,g,w):
    """bourdonnement qui tourne autour de l'auditeur"""
    n=int((V(b)-V(a))*S);u=np.arange(n)/S;e=lis(u/1.5)*lis((n/S-u)/1.5);ph=w*u;x=sum(np.sin(2*np.pi*f*h*u*(1+.0008*k)+k)*h**-1.4 for k,h in enumerate((1,2,3,4,5,6)))*(.7+.3*np.sin(ph));P.pose(V(a),x*e,.5+.42*np.cos(ph),g,.4)
P.cloche(V(21.2),293.66,.09,.5,6);tour(21.5,29.2,73.42,.035,1.2)
# nœud à gauche, anti-nœud à droite ; les deux sons se rejoignent puis s'annulent
a,b=V(30),V(47.15);u=np.arange(int((b-a)*S))/S;k=lis((u-(V(42.8)-a))/(V(47.1)-V(42.8)));e=lis(u/2)*lis((u[-1]-u)/.25)*(.6+.8*k)
for p0,f0,sg in((.12,220,1),(.88,233.08,-1)): ph=2*np.pi*np.cumsum(f0*(1-k)+226.5*k+70*k**3)/S;P.pose(a,(np.sin(ph)+.35*np.sin(2*ph)+.15*np.sin(3*ph))*(.8+.2*np.sin(2*np.pi*(1.1+3*k)*u*sg))*e,p0*(1-k)+.5*k,.045,.5)
P.cloche(V(30.4),440,.07,.15,5);P.cloche(V(31.6),466.16,.07,.85,5);P.souffle(V(43.6),V(48.5),150,1400,.16,.72);P.boum(V(47.1),.42)
q=np.random.default_rng(8);PA=q.uniform([170,190],[1750,820],(34,2));q.normal(0,75,(34,2))
for x,tp in zip(PA[:,0],q.uniform(49,52.6,34)): P.cloche(V(tp),r.choice([392,466.16,587.33,783.99]),.03,x/1920,2.2,1.5)
P.boum(V(54.5),.22,38);tour(55,71,58.27,.06,3.2/1.8);tour(60.4,71,116.54,.025,-3.2/1.8)
for i in range(26): t_=V(71.6)+i*.27;P.cloche(t_,[587.33,880,1174.7,1318.5,1760][i%5]*(1+.002*i),.018+.02*np.sin(np.pi*i/26),.1+.8*i/26,3)   # lentille : traversée de gauche à droite
P.souffle(V(71.4),V(77.6),500,2600,.05,.5);P.cloche(V(77.8),349.23,.06,.25);P.cloche(V(79),349.23,.06,.75);P.souffle(V(83),V(88.8),120,420,.13,.3)
for i,s in enumerate(np.linspace(90,96,14)): P.cloche(V(s),r.choice([493.88,587.33,783.99,987.77]),.018,r.uniform(.05,.95),3.5)
P.boum(V(97.4),.38,34,6);tour(98.5,109,58.27,.045,.8);P.cloche(V(104),233.08,.05,.5,6)
# corde : note tenue qui s'éteint, puisque son existence n'est pas établie
a,b=V(110.3),V(117.6);u=np.arange(int((b-a)*S))/S;x=sum(np.sin(2*np.pi*110*h*np.sqrt(1+2e-4*h*h)*u+.004*h*110*np.sin(2*np.pi*4.7*u))*h**-1.2*np.exp(-u*.16*h) for h in range(1,13));P.pose(a,x*lis(u/.5)*lis((b-a-u)/3)*(1-.8*lis((u-(V(113)-a))/4)),.5+.3*np.sin(.7*u),.05,.6)
P.boum(V(118.4),.3,46,5);P.souffle(V(118.2),V(126),110,520,.15,.5);P.souffle(V(125.5),V(133),420,130,.13,.4);tour(119,132.5,61.74,.03,.6)
for s in(133.6,139.9,147): P.cloche(V(s),329.63,.06,.5,6)
# Roman : le son suit l'éclat calculé de l'étoile
a,b=V(155.5),V(166.5);u=np.arange(int((b-a)*S))/S;w=np.hypot(.35,(-16+32*u/(b-a))/6.3);A=(w*w+2)/(w*np.sqrt(w*w+4))-1;P.pose(a,sum(np.sin(2*np.pi*f*u*(1+k*.001))/(k+1) for k,f in enumerate((440,660,880,1320)))*A*lis(u)*lis((b-a-u)),.5-.3*np.linspace(1,-1,len(u)),.04,.6)
for s in(154.5,160.8,167.6,175.3,182.5,189.9,190.4,197): P.cloche(V(s),r.choice([349.23,440,523.25]),.055,r.uniform(.3,.7),4.5)
a,b=V(176.5),V(181.5);u=np.arange(int((b-a)*S))/S;P.pose(a,np.sin(2*np.pi*(246.94*u+40*(u/(b-a))**2))*lis(u)*lis(b-a-u),.5+.4*np.sin(2*np.pi*u/(b-a)),.05,.6);P.souffle(V(190),V(194.4),900,300,.05,.5)
for i in range(6): P.cloche(V(204.8+.35*i),[261.63,329.63,392,493.88,523.25,659.26][i],.06,.2+.12*i,4.5)
P.cloche(V(207),196,.08,.5,6);P.cloche(TO+TOT+.4,261.63,.07,.5,6);P.cloche(TO+TOT+17.4,196,.07,.5,6)
v=None
if len(sys.argv)>4:
    s,v=wavfile.read(sys.argv[4]);assert s==S;v=v/32768.;v=v if v.ndim==1 else v.mean(1);v=np.r_[np.zeros(int(.8*S)),v];v=np.r_[v,np.zeros(P.n-len(v))][:P.n]*1.0
P.fin(sys.argv[1],v)
