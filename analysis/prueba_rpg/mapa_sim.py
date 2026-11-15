import json,sys
from playwright.sync_api import sync_playwright
txt=open('/home/claude/metalibro/books/cenizas.txt',encoding='utf8').read()
F=r"""
async(a)=>{
 rollGroups=async(l,g)=>g.map(x=>Array.from({length:x.n},()=>rollDie()));render=()=>{};saveAuto=()=>{};
 const out={};
 for(const sc of a.sc){let w=0,enc=0,gold=0;
  for(let i=0;i<a.N;i++){
   newGame({name:'T',stats:{...sc.stats},gender:'m',skill:sc.skill,spells:['brasa','aliento','velo'],bond:'discipulo'});
   G.inv.push({type:'armor',name:'Capa',def:1},{type:'food',name:'Cecina'},{type:'food',name:'Poción'},{type:'key',name:'Aceite de ámbar'});
   const eat=()=>{const th=Math.ceil(G.maxHp*0.45);if(G.hp<=th&&G.hp<=G.maxHp-3){const k=G.inv.findIndex(x=>x.type==='food');if(k>=0){useItem(k);return true}}return false};
   const heal=()=>{if(G.healN<4&&G.hp<=G.maxHp-4&&G.hp>2){G.heals.delete(G.node);castSpell('aliento');}};
   // encuentros aleatorios previos: enemigo por terreno
   let dead=false;
   for(let e=0;e<sc.k&&!dead;e++){
     const tab=sc.tab||[{skill:4,hp:6,dmg:2},{skill:5,hp:8,dmg:2},{skill:5,hp:8,dmg:3}];
     const t=tab[Math.floor(Math.random()*tab.length)];
     G.combat={name:'Merodeador',skill:t.skill,hp:t.hp,maxHp:t.hp,dmg:t.dmg,log:[],done:null};G.node=27;G.ended=null;
     let r=0;while(!G.combat.done&&r<100){eat();await attack();r++;}
     if(G.combat.done==='lose'){dead=true;break;}
     enc++;gold+=3;heal();
     if(sc.rest&&G.hp<G.maxHp-5){const k=G.inv.findIndex(x=>x.type==='food');if(k>=0){G.inv.splice(k,1);G.hp=Math.min(G.maxHp,G.hp+sc.rest);}}
   }
   if(dead)continue;
   // jefes
   for(const node of [30,41]){
     G.ended=null;G.node=node;const n=book.nodes[node].combat;
     G.combat={name:n.name,skill:n.skill,hp:n.hp,maxHp:n.hp,dmg:n.dmg,log:[],done:null};
     if(node===41)G.hp=Math.min(G.maxHp,G.hp+4);
     if(node===41&&sc.faro)G.spells.push('llamafaro');
     let r=0;while(!G.combat.done&&r<100){
       const c=G.combat;
       if(node===41&&sc.faro&&(c.strikes||0)<2&&G.hp>1){castSpell('llamafaro');continue;}
       if((c.strikes||0)<2&&G.hp>=8&&c.hp>=5&&r===0&&!(node===41&&sc.faro)){castSpell('brasa');continue;}
       eat();await attack();r++;}
     if(G.combat.done==='lose'){dead=true;break;}
     if(node===30)heal();
   }
   if(!dead)w++;
  }
  out[sc.id]={win:w/a.N,enc:enc/a.N,gold:gold/a.N};}
 return out;}
"""
S=lambda f,d,a,s:dict(fuerza=f,destreza=d,aguante=a,suerte=s)
B={'Guerrero':(S(6,3,5,4),'hacha'),'Equil':(S(4,4,5,5),'espada'),'Ágil':(S(2,7,5,4),'lanza')}
sc=[]
for bn,(st,sk) in B.items():
    for k in (0,2,4,6,8):
        sc.append(dict(id=f'{bn}|k={k}',stats=st,skill=sk,k=k,faro=False))
    sc.append(dict(id=f'{bn}|k=4 + descanso +6 (1 ración)',stats=st,skill=sk,k=4,rest=6))
    sc.append(dict(id=f'{bn}|k=4 enemigos fuertes (6/9/3)',stats=st,skill=sk,k=4,tab=[dict(skill=6,hp=9,dmg=3)]))
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('file:///home/claude/metalibro/dist/MetaLibro_beta_cenizas_v2.html')
    pg.evaluate("t=>{localStorage.clear();setBook(parseBook(t));}",txt)
    r=pg.evaluate(F,{'sc':sc,'N':1500})
for k,v in r.items():print(f"{k:45s} victoria Mastín+Hollin {v['win']*100:5.1f}%  encuentros superados {v['enc']:.2f} oro {v['gold']:.1f}")
