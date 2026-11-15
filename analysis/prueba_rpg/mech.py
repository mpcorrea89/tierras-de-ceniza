import json,sys
sys.path.insert(0,'.')
from run import session,txt
from sim import summ
S=lambda f,d,a,s:dict(fuerza=f,destreza=d,aguante=a,suerte=s)
N=int(sys.argv[1]) if len(sys.argv)>1 else 600
BASE="""
window.MECH={timing:null,relato:null,insp:false,rescues:0,insUsed:0};
const _orig=attack;
window.ZONES=(z)=>z;
attack=async function(){
 const c=G&&G.combat;if(!c||c.done||busy)return;busy=true;
 try{
  const w=weapon(),aff=affOf(w),cb=RULES.combat;let z={atk:0,dmg:0,guard:0,name:'n'};
  const T=MECH.timing;
  if(T){ // zonas sobre barra 0..1
    let u=Math.random();
    if(T.q&&Math.random()<T.q)u=T.aim(); // jugador hábil apunta a zona objetivo
    let guardWant=T.guardAt!=null&&G.hp<=G.maxHp*T.guardAt;
    if(guardWant&&T.q&&Math.random()<T.q)u=T.gpos*0.5; // apunta a guardia
    let acc=0;for(const zz of T.zones){acc+=zz.w;if(u<acc){z=zz;break;}}
  }
  let r=await rollGroups('Asalto',[{name:'Tú',n:2},{name:c.name,n:2}]);
  let pa=r[0][0]+r[0][1]+pv('destreza',cb)+(w.atk||0)+aff+z.atk,ea=r[1][0]+r[1][1]+c.skill;
  if(MECH.insp&&pa<=ea&&G.insp>0&&G.hp<=G.maxHp*0.6){G.insp--;MECH.insUsed++;r=await rollGroups('x',[{name:'Tú',n:2},{name:c.name,n:2}]);pa=r[0][0]+r[0][1]+pv('destreza',cb)+(w.atk||0)+aff+z.atk;ea=r[1][0]+r[1][1]+c.skill;}
  if(pa>ea){const d=w.dmg+Math.floor((G.stats.fuerza||0)/2)+z.dmg;c.hp=Math.max(0,c.hp-d);}
  else if(ea>pa){let d=Math.max(1,c.dmg-armorDef()-z.guard);if(MECH.relato)d=Math.max(1,Math.floor(d*MECH.relato.mult));if(c.ward){c.ward=false;}else G.hp=Math.max(0,G.hp-d);}
  if(c.hp<=0)c.done='win';else if(G.hp<=0){
    if(MECH.relato&&MECH.relato.rescue){MECH.rescues++;G.hp=Math.ceil(G.maxHp*MECH.relato.rescue);}else c.done='lose';}
 }finally{busy=false;}
};
"""
def cfg(st,sk,**k): return dict(stats=st,skill=sk,spells=['brasa','aliento','velo'],route='B',buy=['capa','cecina'],orsa=False,**k)
B={'Guerrero F6D3 hacha':(S(6,3,5,4),'hacha'),'Equil F4D4 espada':(S(4,4,5,5),'espada'),'Ágil F2D7 lanza':(S(2,7,5,4),'lanza')}
V={}
Z4=[dict(w=.20,atk=-2,dmg=0,guard=0,name='flojo'),dict(w=.40,atk=0,dmg=0,guard=0,name='normal'),dict(w=.22,atk=2,dmg=0,guard=0,name='certero'),dict(w=.08,atk=3,dmg=2,guard=0,name='critico'),dict(w=.10,atk=-2,dmg=0,guard=1,name='guardia')]
def js(x):return json.dumps(x)
def timing(q,guardAt=None):
    # aim: centro de certero/critico = 0.20+0.40+0.11=.71..; guardia al final (.9-1)
    return "MECH.timing={zones:%s,q:%s,guardAt:%s,gpos:1.0,aim:()=>0.62+Math.random()*0.28};"%(js(Z4),q,'null' if guardAt is None else guardAt)
patches={
 'base (dados)':"",
 'relato A: daño enemigo x0.5 (mín1), sin rescate':"MECH.relato={mult:.5,rescue:0};",
 'relato B: x0.5 + rescate (vuelves con 50% PV, sin perder progreso)':"MECH.relato={mult:.5,rescue:.5};",
 'relato C: solo rescate (daño normal)':"MECH.relato={mult:1,rescue:.5};",
 'barra: aguja al azar (sin habilidad)':timing(0),
 'barra: jugador medio (q=.35 apunta a zona alta)':timing(.35),
 'barra: jugador hábil (q=.7)':timing(.7),
 'barra: hábil + guardia con PV<=35%':timing(.7,.35),
 'barra: torpe (q=0, siempre toca tarde: aguja al azar) + guardia':timing(0,.35),
 'inspiración: 1 relanzar por partida (PV<=60%)':"MECH.insp=true;",
}
res={}
for pn,pt in patches.items():
  for bn,(st,sk) in B.items():
    patch="()=>{"+BASE+pt+"}"
    # inspiración: dar carga en newGame
    if 'inspir' in pn: patch=patch.replace("window.MECH=","window.MECH=")+""
    cf=cfg(st,sk)
    o,e=session([cf],N=N,patch="()=>{"+BASE+pt+"; const _ng=newGame; newGame=function(c){_ng(c);G.insp=%d;MECH.rescues=0;}}"%(1 if 'inspir' in pn else 0))
    rs=o[0][1];v=summ(rs)
    res[pn+'|'+bn]=dict(w1=v['win_first'],wcp=v['win_cp'],deaths=v['deaths'])
    print(f"{pn[:62]:62s} {bn:20s} 1ª {v['win_first']*100:5.1f} cp {v['win_cp']*100:5.1f}",flush=True)
json.dump(res,open('mech.json','w'),ensure_ascii=False)
