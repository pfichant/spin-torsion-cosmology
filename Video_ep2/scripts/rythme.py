"""Ralenti par scène (temps du scénario -> temps livré). Chaque légende, étiquette comprise, se lit à 15 caractères/s au plus."""
import numpy as np
SEG=[(0,21,1.25),(21,29.6,1.4),(29.6,54.4,1.4),(54.4,71.2,1.8),(71.2,77.4,1.3),(77.4,89.2,1.6),(89.2,133.2,1.3),(133.2,154.2,1.82),(154.2,204,1.5),(204,213,2.2)]
q=np.array([0]+[b for _,b,_ in SEG],float);d=np.cumsum([0]+[(b-a)*r for a,b,r in SEG])
TOT=float(d[-1]);N=int(round(TOT*30))
scenario=lambda t:float(np.interp(t,d,q))   # livré -> scénario
livre=lambda s:float(np.interp(s,q,d))      # scénario -> livré
if __name__=='__main__':
    from textes import CAP
    v=[((len(s)+len(g[0]))/(livre(b)-livre(a)),len(s)/(livre(b)-livre(a)),livre(b)-livre(a),s) for a,b,s,g in CAP]
    print('durée',round(TOT,1),'s');print('max phrase+étiquette %.1f, phrase %.1f, durée mini %.1f s'%(max(x[0] for x in v),max(x[1] for x in v),min(x[2] for x in v)))
    assert max(x[0] for x in v)<=15
