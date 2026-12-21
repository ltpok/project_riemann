import numpy as np
exec(open('a2_sweep.py').read().split('rng=np.random')[0])
rng=np.random.default_rng(SEED)
for r in [0.5,0.1,0.025,0.005]:
    f,x=search(3,r,rng); x=np.sort(x)
    roots,cq,cp=certify(x,3,r)
    print(r,f,np.round(x,4),cq,cp)
