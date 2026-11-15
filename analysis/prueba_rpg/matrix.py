import json,sys,time
sys.path.insert(0,'/tmp/rpg')
from run import session
from sim import summ
S=lambda f,d,a,s:dict(fuerza=f,destreza=d,aguante=a,suerte=s)
builds={
 'Guerrero F6 D3 A5 S4 hacha':(S(6,3,5,4),'hacha'),
 'Guerrero F6 D3 A5 S4 espada':(S(6,3,5,4),'espada'),
 'Ágil F2 D7 A5 S4 lanza':(S(2,7,5,4),'lanza'),
 'Ágil F2 D7 A5 S4 espada':(S(2,7,5,4),'espada'),
 'Equilibrado F4 D4 A5 S5 espada':(S(4,4,5,5),'espada'),
 'Equilibrado F4 D4 A5 S5 lanza':(S(4,4,5,5),'lanza'),
 'Tanque F3 D3 A8 S4 espada':(S(3,3,8,4),'espada'),
 'Suertudo F3 D3 A4 S8 espada':(S(3,3,4,8),'espada'),
 'Mínimo F1 D1 A1 S15->max8: F1 D1 A8 S8 espada':(S(1,1,8,8),'espada'),
}
pols={
 'P1 bosque+capa+Orsa':dict(route='B',buy=['capa','cecina'],orsa=True),
 'P2 bosque+capa, sin Orsa':dict(route='B',buy=['capa','cecina'],orsa=False),
 'P3 bosque sin capa (poción+cecina), sin Orsa':dict(route='B',buy=['pocion','cecina'],orsa=False),
 'P4 acantilado, sin Orsa':dict(route='A',buy=[],orsa=False),
 'P5 acantilado + Orsa':dict(route='A',buy=[],orsa=True),
}
N=int(sys.argv[1]) if len(sys.argv)>1 else 300
spells=['brasa','aliento','velo']
res={}
cfgs=[];keys=[]
for bn,(st,sk) in builds.items():
    for pn,p in pols.items():
        cfgs.append(dict(stats=st,skill=sk,spells=spells,**p));keys.append((bn,pn))
t=time.time()
o,e=session(cfgs,N=N)
for k,(c,rs) in zip(keys,o):
    res[k[0]+' || '+k[1]]=summ(rs)
print(time.time()-t,e)
json.dump(res,open('/tmp/rpg/matrix.json','w'),ensure_ascii=False)
for k,v in res.items():
    print(f"{k:90s} 1ª {v['win_first']*100:5.1f}% cp {v['win_cp']*100:5.1f}% muertes1ª {v['deaths']} stuck{v['stuck']}")
