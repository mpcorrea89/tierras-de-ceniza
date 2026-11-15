import json,sys
from playwright.sync_api import sync_playwright
txt=open('/home/claude/metalibro/books/cenizas.txt',encoding='utf8').read()
F=r"""
async(a)=>{
 rollGroups=async(l,g)=>g.map(x=>Array.from({length:x.n},()=>rollDie()));render=()=>{};saveAuto=()=>{};
 const res={};
 for(const sc of a.scenarios){
  let w=0,lost=0,hpl=0,rounds=0;
  for(let i=0;i<a.N;i++){
   newGame({name:'T',stats:{...sc.stats},gender:'m',skill:sc.skill,spells:[...sc.spells],bond:'discipulo'});
   if(sc.faro)G.spells.push('llamafaro');
   G.inv=G.inv.filter(x=>x.type!=='food');for(let k=0;k<(sc.food||0);k++)G.inv.push({type:'food',name:'Ración'+k});
   if(sc.capa)G.inv.push({type:'armor',name:'Capa',def:1});
   if(sc.arma)G.inv.forEach(x=>{if(x.type==='weapon'){x.dmg=sc.arma[1];x.atk=sc.arma[0];}});
   if(sc.hp!=null)G.hp=sc.hp===-1?G.maxHp:Math.min(sc.hp,G.maxHp);
   enterNode(sc.node);if(sc.hp!=null){G.hp=sc.hp===-1?G.maxHp:Math.min(sc.hp,G.maxHp);}
   const c=G.combat,h0=G.hp;let r=0;
   if(sc.enemy){Object.assign(c,sc.enemy);c.maxHp=c.hp;}
   while(!c.done&&r<200){
     if(sc.faro&&(c.strikes||0)<2&&G.hp>1&&(c.name==='Hollin'||c.name.startsWith('Sombra'))){castSpell('llamafaro');continue;}
     if(G.spells.includes('brasa')&&sc.brasa!==false&&(c.strikes||0)<2&&G.hp>=8&&c.hp>=5&&r===0){castSpell('brasa');continue;}
     const th=Math.max(4,Math.ceil(G.maxHp*0.45));
     if(G.hp<=th&&G.hp<=G.maxHp-3){const k=G.inv.findIndex(x=>x.type==='food');if(k>=0){useItem(k);continue;}}
     await attack();r++;
   }
   if(c.done==='win'){w++;hpl+=h0-G.hp;rounds+=r;}
  }
  res[sc.id]={win:w/a.N,hpLoss:w?hpl/w:null,rounds:w?rounds/w:null};
 }
 return res;
}
"""
def run(scs,N=2000):
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page();pg.goto('file:///home/claude/metalibro/dist/MetaLibro_beta_cenizas_v2.html')
        pg.evaluate("t=>{localStorage.clear();setBook(parseBook(t));}",txt)
        r=pg.evaluate(F,{'scenarios':scs,'N':N});b.close();return r
if __name__=='__main__':
    S=lambda f,d,a,s:dict(fuerza=f,destreza=d,aguante=a,suerte=s)
    B={'Guerrero F6D3A5 hacha':(S(6,3,5,4),'hacha'),'Ágil F2D7A5 lanza':(S(2,7,5,4),'lanza'),'Equil F4D4A5 espada':(S(4,4,5,5),'espada')}
    scs=[]
    for bn,(st,sk) in B.items():
        for node,nm in [(21,'Sombra'),(27,'Carroñero'),(30,'Mastín'),(33,'Hollin33'),(41,'Hollin41')]:
            for capa in (False,True):
                scs.append(dict(id=f'{bn}|{nm}|capa={capa}|full|brasa',stats=st,skill=sk,spells=['brasa','aliento','velo'],node=node,hp=-1,capa=capa,food=0))
        # sin magia
        for node,nm in [(30,'Mastín'),(41,'Hollin41')]:
            scs.append(dict(id=f'{bn}|{nm}|SIN magia|capa=False|full',stats=st,skill=sk,spells=['llama','voz','ambar'],node=node,hp=-1,capa=False,food=0,brasa=False))
        # checkpoint: hp 10 sin comida / con 1 ración, con y sin Faro
        for node,nm in [(33,'Hollin33'),(41,'Hollin41')]:
            for faro in (False,True):
                scs.append(dict(id=f'{bn}|{nm}|CP hp10 sin comida|faro={faro}',stats=st,skill=sk,spells=['brasa','aliento','velo'],node=node,hp=10,capa=False,food=0,faro=faro))
                scs.append(dict(id=f'{bn}|{nm}|CP hp10 sin comida|faro={faro}|sin brasa',stats=st,skill=sk,spells=['velo','llama','voz'],node=node,hp=10,capa=False,food=0,faro=faro,brasa=False))
        for node,nm in [(33,'Hollin33'),(41,'Hollin41')]:
            for faro in (False,True):
                scs.append(dict(id=f'{bn}|{nm}|hp lleno+capa|faro={faro}',stats=st,skill=sk,spells=['brasa','aliento','velo'],node=node,hp=-1,capa=True,food=1,faro=faro))
    r=run(scs)
    json.dump(r,open('/tmp/rpg/fights.json','w'),ensure_ascii=False)
    for k,v in r.items(): print(f"{k:85s} {v['win']*100:5.1f}%  PV perdidos {v['hpLoss'] if v['hpLoss'] is None else round(v['hpLoss'],1)}  rondas {v['rounds'] if v['rounds'] is None else round(v['rounds'],1)}")
