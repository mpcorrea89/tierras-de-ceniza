// Bot de política parametrizable. Devuelve resumen + traza.
async (cfg)=>{
  const fast=!cfg.ui;
  rollGroups=async(label,groups)=>groups.map(g=>Array.from({length:g.n},()=>rollDie()));
  if(fast){render=()=>{};saveAuto=()=>{};}
  const C=Object.assign({route:'B',buy:['capa','cecina'],key:true,carro:true,marinero:'help',fish:true,arpon:false,orsa:true,riddle:'brasa',ending:37,
     brasa:'smart',faro:true,eatFrac:0.45,aliento:true,cp:3,voz:false,trace:false,flee:false},cfg);
  newGame({name:'Prueba',stats:{...C.stats},gender:'m',skill:C.skill||'espada',spells:[...C.spells],bond:C.bond||'discipulo'});
  const T=[];const log=(s)=>{if(C.trace)T.push(`§${G.node} hp${G.hp}/${G.maxHp} o${G.gold} | ${s}`);};
  const out={deaths:[],combats:[],spent:0,startGold:G.gold,healUsed:0,eaten:0,brasaCasts:0,faroCasts:0,attempts:1,firstDeath:null,steps:0,dmgLog:[]};
  const vis=n=>G.visited.has(n), clue=c=>!!G.clues[c], hasI=n=>G.inv.some(i=>i.name===n);
  const food=()=>G.inv.findIndex(i=>i.type==='food');
  const price={capa:[48,8],pocion:[47,5],cecina:[49,2],rumor:[50,3]};
  const bought={};
  const bfs=t=>{const q=[[G.node,null]],seen=new Set([G.node]);while(q.length){const [u,first]=q.shift();if(u===t&&u!==G.node)return first;const nn=book.nodes[u];if(!nn||(u!==G.node&&nn.combat))continue;
      const chs=(nn.test&&u!==G.node)?[{to:nn.test.win,req:[],pay:0}]:nn.choices;
      chs.forEach((c,i)=>{if(seen.has(c.to))return;if(c.pay)return;if(spellCost(c)&&!(C.voz&&c.to===66))return;
        if(u===G.node){if(!canTake(c))return;}else if(!c.req.every(r=>holds(r)!==r.not))return;
        seen.add(c.to);q.push([c.to,u===G.node?i:first]);});}return null;};
  const pickTo=to=>{const n=book.nodes[G.node];const i=n.choices.findIndex(c=>c.to===to&&canTake(c));return i;};
  const goTo=(to,why)=>{const i=pickTo(to);if(i<0)return false;const c=book.nodes[G.node].choices[i];if(c.pay){G.gold>=c.pay;out.spent+=c.pay;}log((why||'')+' -> §'+to+(c.pay?' (paga '+c.pay+')':''));go(i);return true;};
  const post31=()=>{const q=[32];q.push(C.ending>=36?35:35);return q;};
  let Q=[];
  const buildQ=()=>{
    const q=[];
    if(C.route==='B'){ if(C.buy.length)q.push(46); q.push(5,7);} else q.push(8);
    q.push(10);
    if(C.key)q.push(12,14,16,18,19);
    q.push(12,15,20);
    if(C.orsa){q.push(22,23);} else q.push(23);
    return q;
  };
  Q=buildQ();let phase='pre';
  const eatIfLow=(thr)=>{ if(G.hp<=thr&&G.hp<=G.maxHp-3){const k=food();if(k>=0){useItem(k);out.eaten++;return true;}} return false;};
  const tryAliento=()=>{ if(!C.aliento||!G.spells.includes('aliento'))return;
    if(G.healN<4&&!G.heals.has(G.node)&&G.hp<=G.maxHp-4&&G.hp>2&&!(G.combat&&!G.combat.done)){const b=G.hp;castSpell('aliento');if(G.hp>b){out.healUsed++;log('Aliento '+b+'->'+G.hp);}}};
  const fightNode=async()=>{
    const id=G.node,n=book.nodes[id],c=G.combat;const hp0=G.hp;let rounds=0;const rec={id,name:c.name,hp0,res:null,rounds:0};
    while(!c.done&&rounds<120){
      // magia
      const sp=G.spells;
      if(C.faro&&sp.includes('llamafaro')&&(c.strikes||0)<2&&G.hp>1&&(c.name==='Hollin'||c.name.startsWith('Sombra'))){castSpell('llamafaro');out.faroCasts++;if(c.done)break;continue;}
      if(sp.includes('brasa')&&(c.strikes||0)<2&&C.brasa!=='never'){
        let ok=false;
        if(C.brasa==='always')ok=G.hp>3+2;
        else if(C.brasa==='smart')ok=G.hp>=8&&c.hp>=5&&rounds===0&&id!==21;  // al abrir, hasta 2
        if(ok){castSpell('brasa');out.brasaCasts++;if(c.done)break;continue;}
      }
      // comer (acción libre)
      eatIfLow(Math.max(4,Math.ceil(G.maxHp*C.eatFrac)));
      if(C.flee&&n.combat.flee!=null&&G.hp<=3&&food()<0&&id!==33){flee();rec.res='flee';out.fled=(out.fled||0)+1;break;}
      await attack();rounds++;
    }
    rec.rounds=rounds;rec.hp1=G.hp;
    if(rec.res==='flee'){out.combats.push(rec);return 'flee';}
    rec.res=c.done;out.combats.push(rec);
    log(`combate ${c.name}: ${c.done} hp ${hp0}->${G.hp} en ${rounds} rondas`);
    return c.done;
  };
  while(!G.ended||(G.ended==='dead'&&G.cp&&out.attempts<=C.cp)){
    if(++out.steps>600){out.stuck=true;break;}
    if(G.ended){ // muerto con checkpoint
      out.attempts++; toCheckpoint(); log('RETRY desde punto de control'); Q=[32]; phase='post'; continue;}
    const id=G.node,n=book.nodes[id];
    while(Q.length&&Q[0]===id)Q.shift();
    if(n.combat){
      const r=await fightNode();
      if(r==='flee'){continue;}
      if(r==='win'){ if(n.combat.loot&&!G.looted.has('c'+id)){await lootCombat();log(G.msgs.join(' '));}
        // curar antes de salir (el checkpoint guarda el estado de §31)
        tryAliento();
        if(id===30){ while(G.hp<=G.maxHp-4&&food()>=0&&C.preCP!==false){ if(G.hp>=G.maxHp-3)break; /* conserva 1 ración para Hollin */ if(G.inv.filter(i=>i.type==='food').length<=1)break; useItem(food());out.eaten++;} }
        afterCombat(); continue;}
      else { // lose
        if(out.firstDeath==null){out.firstDeath=id;out.deaths.push(id);}else out.deaths.push(id);
        afterCombat(); continue; }
    }
    if(n.corpse&&!G.looted.has('n'+id)){await lootCorpse();log(G.msgs.join(' '));if(G.ended){if(out.firstDeath==null)out.firstDeath='trampa'+id;break;}}
    if(n.test){await doTest();log(`prueba ${n.test.stat} ${n.test.target}: ${G.testRes.total} ${G.testRes.ok?'OK':'FALLA'}`);const ok=G.testRes.ok;afterTest();continue;}
    if(G.ended==='win'){break;}
    if(G.ended){ if(out.firstDeath==null){out.firstDeath=id;} if(G.ended==='dead'&&G.cp&&out.attempts<=C.cp){continue;} break;}
    tryAliento();
    while(Q.length&&Q[0]===id)Q.shift();
    // ---- manejadores especiales
    if(id===46){
      for(const k of C.buy){ if(bought[k])continue; const [to,p]=price[k]; if(G.gold>=p){bought[k]=1; goTo(to,'compra '+k);break;} }
      if(G.node===46){ if(!goTo(2,'sale de tienda'))break; }
      if(Q[0]===46)Q.shift();
      continue;}
    if(price && [47,48,49,50].includes(id)){ goTo(46,'vuelve a tienda'); continue;}
    if(id===42){
      const m=C.marinero;
      if(m==='help'&&hasI('Poción de calor')&&goTo(43,'ayuda al marinero')){}
      else if((m==='pay'||m==='help')&&G.gold>=5&&goTo(64,'paga al marinero')){}
      else if(m==='steal'&&goTo(44,'roba al marinero')){}
      else goTo(25,'deja al marinero');
      continue;}
    if(id===32){ goTo(C.riddle==='brasa'?41:33,'acertijo'); continue;}
    if(id===35){ if(!goTo(C.ending,'final')){ goTo(38,'final (sin llave)');} continue;}
    if(id===15){ if(!goTo(20,'medallón')) goTo(17,'prueba del pedestal'); continue;}
    if(id===24){ goTo(12,'ventila'); continue;}
    if(id===52){ goTo(53,'pesca rocas'); continue;}
    if(id===56){ goTo(57,'pesca muelle'); continue;}
    if([54,55].includes(id)){ goTo(4,'vuelve'); continue;}
    if([58,59].includes(id)){ goTo(7,'vuelve'); continue;}
    if(id===45){ // arpón
      const a=G.inv.findIndex(i=>i.name==='Arpón del náufrago');const s=G.char.skill;
      if(a>=0&&s==='lanza'){ /* equipa si mejora */ }
      goTo(10,'vuelve');continue;}
    if(id===66){ goTo(3,'vuelve'); continue;}
    // ---- planificación
    // desvíos dinámicos
    const need=[];
    while(Q.length&&Q[0]===id)Q.shift();
    // fases
    if(!Q.length){
      if(phase==='pre'){
        // tras 23: visitar a Orsa si procede
        phase='mid';
        if(C.orsa&&(clue('diario_orsa')||clue('rumor_contrabandista'))&&!vis(51)){Q.push(12,51);}
        if(C.orsa&&vis(51)||!C.orsa){}
        Q.push(25);
        if(C.key&&hasI('Llave de latón')&&!vis(26))Q.push(26);
        if(C.carro)Q.push(27);
        continue;}
      if(phase==='mid'){
        phase='fish';
        if(C.arpon&&clue('tesoro')&&!vis(45)){Q.push(10,45);}
        if(C.fish&&hasI('Caña improvisada del marinero')){ if(!clue('pesca_rocas'))Q.push(4,52); if(!clue('pesca_muelle'))Q.push(7,56);}
        Q.push(25);
        continue;}
      if(phase==='fish'){ phase='end'; Q.push(28); if(!hasI('Aceite de ámbar'))Q.push(29); Q.push(30,31,32); continue;}
      if(phase==='end'||phase==='post'){ Q.push(35); continue;}
    }
    let target=Q[0];
    if(G.node===25&&Q[0]===27&&vis(27)&&G.killed.has(27)){ /* ya matado: go(42) directo pasa */ }
    const i=bfs(target);
    if(i==null){
      // reintento: si 51 inaccesible, saltar
      log('SIN CAMINO a '+target);
      Q.shift(); if(!Q.length&&phase==='post'){out.stuck=true;break;} continue;}
    const c=book.nodes[G.node].choices[i];
    if(c.to===3&&id===1&&false){}
    go(i);
    log('-> §'+G.node+' Q='+JSON.stringify(Q)+' ph='+phase);
  }
  out.ended=G.ended;out.node=G.node;out.hp=G.hp;out.gold=G.gold;out.maxHp=G.maxHp;out.inv=G.inv.map(i=>i.name);out.visited=[...G.visited].length;
  out.earned=G.gold-out.startGold+out.spent;out.trace=T;out.clues=Object.keys(G.clues);
  return out;
}
