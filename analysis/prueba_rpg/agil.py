import json,sys
sys.path.insert(0,'/tmp/rpg')
from run import session,txt
from sim import summ
S=lambda f,d,a,s:dict(fuerza=f,destreza=d,aguante=a,suerte=s)
patch="""()=>{RULES.skills.find(s=>s.id==='hacha').atk=0;RULES.skills.find(s=>s.id==='maza').atk=0;RULES.inventoryLimit=16;}"""
book=txt.replace("@place Base del Faro\n","@place Base del Faro\n@item armor Capote de marinero | 1\n",1).replace("@combat Hollin | 8 | 12 | 3","@combat Hollin | 9 | 12 | 3").replace("@combat Hollin | 7 | 11 | 3","@combat Hollin | 8 | 11 | 3")
for nm,st,sk in [('Ágil F2 D7 lanza',S(2,7,5,4),'lanza'),('Ágil F3 D5 A5 S5 lanza',S(3,5,5,5),'lanza'),('Ágil F3 D5 espada',S(3,5,5,5),'espada'),('F6D3 hacha',S(6,3,5,4),'hacha'),('F4D4 espada',S(4,4,5,5),'espada'),('F4D3 A7 daga',S(4,3,7,4),'daga'),('F3D3 A8 S4 maza',S(3,3,8,4),'maza')]:
    for pn,p in {'B+capa':dict(route='B',buy=['capa','cecina'],orsa=False),'A':dict(route='A',buy=[],orsa=False)}.items():
        o,e=session([dict(stats=st,skill=sk,spells=['brasa','aliento','velo'],**p)],N=600,patch=patch,book_text=book)
        v=summ(o[0][1]);print(nm,pn,round(v['win_first']*100,1),round(v['win_cp']*100,1),flush=True)
