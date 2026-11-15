import json,sys,re
sys.path.insert(0,'/tmp/rpg')
from run import session,txt
from sim import summ
S=lambda f,d,a,s:dict(fuerza=f,destreza=d,aguante=a,suerte=s)
N=int(sys.argv[2]);mode=sys.argv[1]
builds={'Guerrero F6 D3 A5 S4 · hacha':(S(6,3,5,4),'hacha'),'Ágil F2 D7 A5 S4 · lanza':(S(2,7,5,4),'lanza'),'Equilibrado F4 D4 A5 S5 · espada':(S(4,4,5,5),'espada')}
pols0={'B+capa+Orsa':dict(route='B',buy=['capa','cecina'],orsa=True),'B+capa':dict(route='B',buy=['capa','cecina'],orsa=False),'A (acantilado)':dict(route='A',buy=[],orsa=False),'A+Orsa':dict(route='A',buy=[],orsa=True)}
pols={k:v for k,v in pols0.items() if k in ('B+capa+Orsa','B+capa','A (acantilado)')}
patch=None;book=None
if mode.startswith('mod'):
    patch="""()=>{RULES.skills.find(s=>s.id==='hacha').atk=0;RULES.skills.find(s=>s.id==='maza').atk=0;RULES.inventoryLimit=16;
    toCheckpoint=function(){const cp=G.cp;const g=unsnap(cp);g.cp=cp;g.hp=g.maxHp;g.ended=null;G=g;shownNode=null;render();};}"""
    book=txt.replace("@place Base del Faro\n","@place Base del Faro\n@item armor Capote de marinero | 1\n",1)
    assert book!=txt
    if mode=='mod2':
        book=book.replace("@combat Mastín de ceniza | 6 | 10 | 3","@combat Mastín de ceniza | 7 | 10 | 3").replace("@combat Hollin | 8 | 12 | 3","@combat Hollin | 9 | 12 | 3").replace("@combat Hollin | 7 | 11 | 3","@combat Hollin | 8 | 11 | 3")
    if mode=='mod3':
        book=book.replace("@combat Hollin | 8 | 12 | 3","@combat Hollin | 9 | 12 | 3").replace("@combat Hollin | 7 | 11 | 3","@combat Hollin | 8 | 11 | 3")
    if mode=='mod4':
        book=book.replace("@combat Mastín de ceniza | 6 | 10 | 3","@combat Mastín de ceniza | 7 | 10 | 3").replace("@combat Hollin | 8 | 12 | 3","@combat Hollin | 8 | 13 | 3").replace("@combat Hollin | 7 | 11 | 3","@combat Hollin | 7 | 12 | 3")
out={}
for bn,(st,sk) in builds.items():
    for pn,p in pols.items():
        o,e=session([dict(stats=st,skill=sk,spells=['brasa','aliento','velo'],**p)],N=N,patch=patch,book_text=book)
        v=summ(o[0][1]);out[bn+'|'+pn]=v
        print(f"{mode} {bn:34s} {pn:16s} 1ª {v['win_first']*100:5.1f} cp {v['win_cp']*100:5.1f} muertes1ª {v['deaths']} muertes_tot {v['alld']} oro_fin {v['gold_end']:.1f} gan {v['earned']:.1f} gast {v['spent']:.1f} hp_fin {v['hp_end']:.1f}",e,flush=True)
json.dump(out,open(f'/tmp/rpg/final_{mode}.json','w'),ensure_ascii=False)
