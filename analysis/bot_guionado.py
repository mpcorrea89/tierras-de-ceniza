import json,sys
from playwright.sync_api import sync_playwright
BOT=r"""
async (cfg)=>{
  const forced=cfg.forced||{};
  rollGroups=async(label,groups)=>{
    const f=forced[G.node];
    if(label.startsWith('Prueba')&&f){const t=book.nodes[G.node].test;
      // ganar: 6+6 ; perder: 1+1
      return groups.map(g=>Array.from({length:g.n},()=>f==='win'?6:1));}
    return groups.map(g=>Array.from({length:g.n},()=>1+Math.floor(Math.random()*6)));};
  newGame({name:cfg.name,stats:{...cfg.stats},gender:cfg.gender,skill:'espada',spells:['brasa','velo','aliento']});
  if(cfg.state)Object.assign(G,cfg.state);
  const W=[...cfg.route];const T=[];let steps=0;
  const snap=()=>({hp:G.hp,max:G.maxHp,gold:G.gold,inv:G.inv.map(i=>i.name)});
  const bfs=t=>{const q=[[G.node,null]],seen=new Set([G.node]);while(q.length){const [u,first]=q.shift();if(u===t&&u!==G.node)return first;const nn=book.nodes[u];if(!nn||nn.combat||nn.test)continue;nn.choices.forEach((c,i)=>{if(seen.has(c.to))return;if(u===G.node&&!canTake(c))return;if(u!==G.node&&!c.req.every(r=>holds(r)!==r.not))return;seen.add(c.to);q.push([c.to,u===G.node?i:first]);});}return null;};
  while(!G.ended&&steps++<300){
    const id=G.node,n=book.nodes[id];
    while(W.length&&W[0]===id)W.shift();
    const rec={id,place:n.place,text:(Array.isArray(n.text)?n.text:[n.text]).map(tx).join(' '),msgs:[...G.msgs],notes:[],before:snap()};
    if(n.combat){
      let rounds=0,fled=false;
      while(G.combat&&!G.combat.done&&rounds++<60){
        if(G.hp<=G.maxHp*0.4){const k=(()=>{const j=G.inv.findIndex(i=>i.type==='food'&&i.name!=='Poción de calor');return j>=0?j:(G.hp<=Math.ceil(G.maxHp*0.25)&&!(G.node===27||G.node===42)?G.inv.findIndex(i=>i.type==='food'):-1);})();if(k>=0){useItem(k);rec.notes.push('come y se recupera ('+G.hp+' de vida)');}}
        if(cfg.fleeOnce&&id===cfg.fleeOnce&&!G.visited.has(24)&&rounds===2&&n.combat.flee!=null){flee();rec.notes.push('huye');fled=true;break;}
        if(!G.combat._b&&G.hp>4&&G.combat.hp>3&&G.spells.includes('brasa')&&id!==21){castSpell('brasa');G.combat._b=1;rec.notes.push('lanza Brasa');}
        await attack();
      }
      if(fled){rec.after=snap();T.push(rec);continue;}
      rec.log=[...G.combat.log];rec.result=G.combat.done;rec.foe=n.combat.name;
      if(G.combat.done==='win'&&n.combat.loot){await lootCombat();rec.notes.push(G.msgs.join(' '));}
      rec.after=snap();T.push(rec);afterCombat();continue;
    }
    if(n.corpse&&!G.looted.has('n'+id)){await lootCorpse();rec.notes.push(G.msgs.join(' '));}
    if(n.test){await doTest();rec.test={...G.testRes,target:n.test.target,stat:n.test.stat};rec.after=snap();T.push(rec);afterTest();continue;}
    if(!W.length){rec.after=snap();T.push(rec);break;}
    let f=bfs(W[0]);
    if(f==null){rec.notes.push('SIN CAMINO a '+W[0]);T.push(rec);break;}
    if(G.hp<=G.maxHp*0.5){const k=(()=>{const j=G.inv.findIndex(i=>i.type==='food'&&i.name!=='Poción de calor');return j>=0?j:(G.hp<=Math.ceil(G.maxHp*0.25)&&!(G.node===27||G.node===42)?G.inv.findIndex(i=>i.type==='food'):-1);})();if(k>=0){useItem(k);rec.notes.push('come para recuperarse');}}
    const c=n.choices[f];rec.choice=c.label;rec.to=c.to;rec.after=snap();T.push(rec);go(f);
  }
  return {trace:T,ended:G.ended,node:G.node,hp:G.hp,gold:G.gold,inv:G.inv.map(i=>i.name),clues:Object.keys(G.clues),visited:[...G.visited].sort((a,b)=>a-b),steps};
}
"""
txt=open('/home/claude/metalibro/books/cenizas.txt',encoding='utf-8').read()
cfgs=json.load(open(sys.argv[1]))
out=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':800}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///home/claude/metalibro/dist/index.html')
    pg.evaluate("t=>{setBook(parseBook(t));render();}",txt)
    for cfg in cfgs:
        best=None
        for a in range(int(cfg.get('tries',60))):
            pg.evaluate("()=>{G=null;draft=newDraft();render();}")
            r=pg.evaluate(BOT,cfg)
            ok=(r['ended']!='dead') and not any('SIN CAMINO' in ' '.join(s['notes']) for s in r['trace'])
            if ok or cfg.get('allowdead'): best=r;break
            best=best or r
        best['cfg']=cfg;out.append(best)
        print(cfg['id'],'ended',best['ended'],'nodo',best['node'],'pasos',best['steps'],'visitadas',len(best['visited']),[s['notes'] for s in best['trace'] if any('SIN CAMINO' in x for x in s['notes'])])
    print('errs',errs);b.close()
json.dump(out,open('/tmp/stories.json','w'),ensure_ascii=False)
