import json,sys
from playwright.sync_api import sync_playwright
BOT=r"""
async (cfg)=>{
  window.GV=window.GV||{};
  rollGroups=async(label,groups)=>{ if(label.startsWith('Prueba')&&G.node===17&&!G.visited.has(21)) return groups.map(g=>Array.from({length:g.n},()=>1)); return groups.map(g=>Array.from({length:g.n},()=>1+Math.floor(Math.random()*6)));};
  const sleep=()=>new Promise(r=>setTimeout(r,0));
  draft.name=cfg.name;draft.gender=cfg.gender;draft.skill=cfg.skill;
  draft.stats={fuerza:cfg.stats[0],destreza:cfg.stats[1],aguante:cfg.stats[2],suerte:cfg.stats[3]};
  newGame({name:cfg.name,stats:{...draft.stats},gender:cfg.gender,skill:cfg.skill,spells:['brasa','velo','aliento']});
  const T=[];let steps=0;const txt=id=>personalize?personalize(book.nodes[id].text):book.nodes[id].text;
  const snap=()=>({hp:G.hp,max:G.maxHp,gold:G.gold,inv:G.inv.map(i=>i.name)});
  while(!G.ended&&steps++<400){
    const id=G.node,n=book.nodes[id];window.GV[id]=(window.GV[id]||0)+1;if(G.poison>0){const k=G.inv.findIndex(i=>i.type==='potion'&&i.cure==='veneno');if(k>=0)useItem(k);}
    const rec={id,place:n.place,text:n.text,notes:[],msgs:[...G.msgs]};
    if(n.combat){
      rec.notes.push('combate contra '+n.combat.name);
      let rounds=0;
      while(G.combat&&!G.combat.done&&rounds++<60){
        if(G.hp<=G.maxHp*0.4){const k=G.inv.findIndex(i=>i.type==='food');if(k>=0){useItem(k);rec.notes.push('comes algo (vida '+G.hp+')');}}
        if(((G.hp<=Math.ceil(G.maxHp*0.25)&&Math.random()<0.5)||(id===21&&!G.visited.has(24)&&Math.random()<0.7))&&n.combat.flee!=null&&n.combat.flee!==40){flee();rec.notes.push('huye');rec.fled=true;break;}
        if(G.spells.includes('brasa')&&G.hp>4&&G.combat.hp>3&&!G.combat._b){castSpell('brasa');G.combat._b=1;rec.notes.push('lanza Brasa');}
        await attack();
      }
      if(rec.fled){T.push(rec);continue;}
      rec.log=[...G.combat.log];rec.result=G.combat.done;rec.foehp=G.combat.hp;
      if(G.combat.done==='win'&&n.combat.loot){await lootCombat();rec.notes.push(G.msgs.join(' '));}
      rec.after=snap();T.push(rec);
      if(G.combat.done){afterCombat();}
      continue;
    }
    if(n.corpse&&!G.looted.has('n'+id)){await lootCorpse();rec.notes.push(G.msgs.join(' '));}
    if(n.test){await doTest();rec.test={...G.testRes,target:n.test.target,stat:n.test.stat};rec.after=snap();T.push(rec);afterTest();continue;}
    const opts=n.choices.map((c,i)=>({c,i})).filter(o=>canTake(o.c));
    if(!opts.length){rec.notes.push('sin salida');T.push(rec);break;}
    // preferir lo menos visitado globalmente, con algo de azar
    opts.forEach(o=>o.w=(1/(1+Math.pow(window.GV[o.c.to]||0,1.5)*3))*(0.4+Math.random())*((o.c.req&&o.c.req.length)?4:1));
    if(G.hp<=G.maxHp*0.5){const k=G.inv.findIndex(i=>i.type==='food');if(k>=0){useItem(k);rec.notes.push('come para recuperarse');}}
    const bfs=t=>{const q=[[G.node,null]],seen=new Set([G.node]);while(q.length){const [u,first]=q.shift();if(u===t)return first;const nn=book.nodes[u];if(!nn||nn.combat||nn.test)continue;nn.choices.forEach((c,i)=>{if(seen.has(c.to))return;if(u===G.node&&!canTake(c))return;if(u!==G.node&&!c.req.every(r=>holds(r)!==r.not))return;seen.add(c.to);q.push([c.to,u===G.node?i:first]);});}return null;};
    const late=new Set([30,31,32,33,41,34,35,36,37,38,39,40]);
    const bfs2=()=>{const q=[[G.node,null]],seen=new Set([G.node]);while(q.length){const [u,first]=q.shift();if(u!==G.node&&!G.visited.has(u)&&!late.has(u)&&!(book.nodes[u]&&book.nodes[u].end))return first;const nn=book.nodes[u];if(!nn||nn.combat||nn.test)continue;nn.choices.forEach((c,i)=>{if(seen.has(c.to))return;if(u===G.node&&!canTake(c))return;if(u!==G.node&&!c.req.every(r=>holds(r)!==r.not))return;seen.add(c.to);q.push([c.to,u===G.node?i:first]);});}return null;};
    let f=bfs2(); if(f==null){const ql=[[G.node,null]],sn=new Set([G.node]);const tgt=[30,31,32,41,34,35];while(ql.length){const [u,fi]=ql.shift();if(u!==G.node&&tgt.includes(u)&&!G.visited.has(u)){f=fi;break;}const nn=book.nodes[u];if(!nn||nn.combat||nn.test)continue;nn.choices.forEach((c,i)=>{if(sn.has(c.to))return;if(u===G.node&&!canTake(c))return;if(u!==G.node&&!c.req.every(r=>holds(r)!==r.not))return;sn.add(c.to);ql.push([c.to,u===G.node?i:fi]);});}}
    if(f!=null&&f>=0){const o=opts.find(o=>o.i===f);if(o)o.w=1e9;}
    if(id===1){const o=opts.find(o=>o.c.to===3);if(o)o.w=2e9;}
    opts.sort((a,b)=>b.w-a.w);const pick=opts[0];
    rec.choice=pick.c.label;rec.to=pick.c.to;rec.after=snap();T.push(rec);
    go(pick.i);
  }
  return {trace:T,ended:G.ended,hp:G.hp,visited:[...G.visited],clues:Object.keys(G.clues),inv:G.inv.map(i=>i.name),gold:G.gold,gv:window.GV,steps};
}
"""
txt=open('/home/claude/metalibro/books/cenizas.txt',encoding='utf-8').read()
CH=[dict(name='Brenna',gender='f',skill='espada',stats=[4,4,4,3]),dict(name='Tomás',gender='m',skill='espada',stats=[6,3,5,3]),dict(name='Ilse',gender='f',skill='espada',stats=[2,6,4,3]),dict(name='Garrit',gender='m',skill='espada',stats=[3,5,4,4])]
runs=[];seen=set()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':800}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/metalibro/dist/index.html')
    pg.evaluate("t=>{setBook(parseBook(t));render();}",txt)
    N=int(sys.argv[1]) if len(sys.argv)>1 else 40
    for r in range(N):
        pg.evaluate("()=>{G=null;draft=newDraft();render();}")
        cfg=CH[r%4]
        res=pg.evaluate(BOT,cfg); res['cfg']=cfg; runs.append(res); seen|=set(res['visited'])
        pass
    print('errs',errs); b.close()
json.dump(runs,open('/tmp/runs.json','w',encoding='utf-8'),ensure_ascii=False)
print('partidas',len(runs),'cobertura',len(seen),'/65','faltan',sorted(set(range(1,67))-seen))
from collections import Counter
print(Counter((r['ended'],r['cfg']['name']) for r in runs))
