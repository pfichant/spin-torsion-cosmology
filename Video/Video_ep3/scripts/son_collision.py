"""Bruitage de la séquence « collisions » : la hauteur du son de fusion suit la fréquence calculée (divisée par 4,4 millions)"""
import sys,numpy as np
sys.argv=[sys.argv[0],sys.argv[1]];import collision as K
from bruitage import *
D=K.TOT;P=Piste(D,4);V=lambda s:float(K.livre(s));r=np.random.default_rng(6)
for a,b,n in((0,15.6,(65.41,98,130.81)),(15.6,34.8,(61.74,92.5,146.83,185)),(34.8,48.5,(65.41,130.81,196,246.94)),(48.5,62,(73.42,110,174.61,220))): P.nappe(V(a),V(b),n,g=.045)
u=np.arange(int(V(15.4)*S))/S;q=K.scenario(u);p=K.tp(q);f=np.interp(p,K.ts,K.fr)/4.4e6;A=np.interp(p,K.ts,K.AM);ph=2*np.pi*np.cumsum(f)/S;env=A**.8*lis(u/2)*lis((u[-1]-u)/1.5);orb=np.interp(p,K.ts,K.PH)/2
P.pose(0,sum(np.sin(h*ph+h)*h**-1.25 for h in range(1,9))*env,.5+.38*np.cos(orb),.11,.4);P.pose(0,np.sin(ph/2)*env,.5,.09,.1)
P.souffle(V(6.2),V(10.8),160,1500,.13,.78);P.boum(V(9.8),.5,40,6);P.souffle(V(9.9),V(15),1100,140,.14,.12)
for i in range(4): P.cloche(V(10.2)+.18*i,[293.66,392,587.33,783.99][i],.05,.25+.17*i,6)
# annihilation : deux sons qui se rapprochent, suivis sur la position calculée des zéros du champ
Z=np.load(__file__.rsplit('/',2)[0]+'/travail/annih.npz');m=np.hypot(Z['A'][:,0],Z['B'][:,0]);z=(np.arange(m.shape[1])-m.shape[1]/2+.5)*float(Z['h']);k=int(36.5/float(Z['dt']));d=np.array([abs(z[m[i].argmin()]) for i in range(k)]);d=np.minimum.accumulate(d)
a,b=V(15.9),V(23.6);u=np.arange(int((b-a)*S))/S;ts=np.interp(K.scenario(a+u),[15.6,22.3,25.5,33],[0,30,46,84]);x=uniform_filter1d(np.interp(ts,np.arange(k)*float(Z['dt']),d)/18,int(.3*S),mode='nearest')
for sg,f0 in((-1,196),(1,207.65)): ph=2*np.pi*np.cumsum(f0*x+(1-x)*330)/S;P.pose(a,sum(np.sin(h*ph)*h**-1.5 for h in(1,2,3,4))*lis(u/1.5)*lis((u[-1]-u)/.2)*(.55+.6*(1-x)),.5+sg*.42*x,.055,.5)
P.souffle(V(20.5),V(24.6),140,1700,.17,.78);P.boum(V(23.6),.6,44,6);P.souffle(V(23.7),V(33.5),1500,120,.2,.08)
for q_ in V(24)+np.sort(r.exponential(2.6,34)): P.cloche(q_,r.choice([739.99,987.77,1108.7,1479.98,1975.5]),r.uniform(.008,.025),r.uniform(0,1),3)
for s,n in((35.8,3),(41.8,5)):
    for i in range(n): P.cloche(V(s)+.22*i,[261.63,329.63,392,493.88,587.33][i],.05,.2+.15*i if s>40 else .15+.1*i,4)
P.cloche(V(49.7),1567.98,.045,.85,5);P.cloche(V(49.7)+.25,2349.3,.02,.9,4);P.boum(V(55.4),.3,36,6);P.cloche(V(55.5),146.83,.07,.5,6);P.fin(sys.argv[1])
