import json,sys,itertools
sys.path.insert(0,'/tmp/rpg')
from run import session
sk=sys.argv[1];N=int(sys.argv[2])
al=[(f,d,a,s) for f in range(1,9) for d in range(1,9) for a in range(1,9) for s in range(1,9) if f+d+a+s==18]
print(len(al))
cfgs=[dict(stats=dict(fuerza=f,destreza=d,aguante=a,suerte=s),skill=sk,spells=['brasa','aliento','velo'],route='B',buy=['capa','cecina'],orsa=False) for f,d,a,s in al]
o,e=session(cfgs,N=N)
rows=[]
for (f,d,a,s),(c,rs) in zip(al,o):
    w=sum(1 for r in rs if r['ended']=='win' and r['attempts']==1)/N
    rows.append((f,d,a,s,w))
json.dump(rows,open(f'/tmp/rpg/grid_{sk}.json','w'))
import numpy as np
R=np.array(rows)
print('media global',R[:,4].mean())
for j,nm in enumerate('FDAS'):
    print(nm,[round(R[R[:,j]==v][:,4].mean()*100,1) for v in range(1,9)])
rows.sort(key=lambda x:-x[4]);print('top',rows[:8]);print('bottom',rows[-8:])
print(e)
