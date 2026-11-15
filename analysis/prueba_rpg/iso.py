import json,sys
sys.path.insert(0,'/tmp/rpg')
from run import session
from sim import summ
S=lambda f,d,a,s:dict(fuerza=f,destreza=d,aguante=a,suerte=s)
N=1000
tests={'F2 D5 A5 S6':S(2,5,5,6),'F6 D5 A5 S2':S(6,5,5,2),'F4 D5 A5 S4':S(4,5,5,4),'F8 D5 A3 S2':S(8,5,3,2),'F2 D5 A8 S3':S(2,5,8,3),'F4 D3 A5 S6':S(4,3,5,6),'F4 D4 A5 S5 (D par)':S(4,4,5,5),'F4 D3 A5 S6 (D impar)':S(4,3,5,6),'F4 D5 A5 S4':S(4,5,5,4),'F4 D6 A5 S3':S(4,6,5,3),'F4 D7 A4 S3':S(4,7,4,3),'F1 D8 A5 S4':S(1,8,5,4),'F2 D8 A8 S0?':S(1,8,8,1)}
cf=[dict(stats=st,skill='espada',spells=['brasa','aliento','velo'],route='B',buy=['capa','cecina'],orsa=False) for st in tests.values()]
o,e=session(cf,N=N)
for k,(c,rs) in zip(tests,o):
    v=summ(rs);print(f"{k:28s} 1ª {v['win_first']*100:5.1f}  cp {v['win_cp']*100:5.1f}")
print(e)
