// Simulación del libro con el motor real: jugadores al azar recorren la isla de principio a fin.
// Busca errores de JavaScript, callejones sin salida, secciones que nunca se pisan, finales que
// no llegan a la barcaza y números desequilibrados (monedas, vida, días, confianza).
// Uso: ML_ENGINE=../../dist/engine_cenizas.js node cenizas_sim.js [partidas=600] [semilla=1]
const {R,ctx}=require('./harness.js');
const N=+(process.argv[2]||600);const CAP=+(process.env.CAP||2000);const KEY=[133,134,136,137,183,186,198,138,189,190,191,139,184,185,179,180,181,188];let seed=+(process.argv[3]||1);
const rnd=()=>{seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};
ctx.Math=Object.create(Math);ctx.Math.random=rnd;R('Math.random=Math.random');
R('fishGame=async()=>({ok:Math.random()<.6,perfect:Math.random()<.2,why:"slip"})');
R('rollGroups=async(l,gs)=>gs.map(g=>Array.from({length:g.n},()=>1+Math.floor(Math.random()*6)))');
const ids=R('Object.keys(book.nodes).map(Number)'),endings=R('JSON.stringify(Object.values(book.nodes).filter(n=>n.end).map(n=>[n.id,n.end]))');
const barge=new Set(JSON.parse(R('JSON.stringify((RULES.barge||[]))')));
const out={key:{},nightDay:[],runs:0,errors:{},stuck:{},endings:{},deaths:{},capped:{},seen:new Set(),days:[],gold:[],hpEnd:[],combats:{},aff:{},spells:0,chars:{}};
const statIds=R('JSON.stringify(RULES.stats.map(s=>s.id))');
function newChar(i){
  const mode=['relato','pulso','tactico'][i%3],arch=['fuerza','destreza','equilibrado','carisma','temple'][Math.floor(i/3)%5];
  R('draft=newDraft()');
  const ids=JSON.parse(statIds),cr=R('JSON.stringify(RULES.creation)');const C=JSON.parse(cr);
  const st={};ids.forEach(k=>st[k]=C.base);let left=C.mode==='fixed'?0:C.pool;
  const pref={fuerza:['fuerza','aguante','destreza'],destreza:['destreza','aguante','suerte'],equilibrado:ids,carisma:['carisma','inteligencia','aguante'],temple:['temple','inteligencia','aguante']}[arch];
  while(left>0){const k=(rnd()<.6?pref:ids)[Math.floor(rnd()*(rnd()<.6?pref.length:ids.length))];if(st[k]<C.max){st[k]++;left--;}}
  const sp=R('JSON.stringify(RULES.magic&&RULES.magic.atCreation!==false?RULES.magic.spells.filter(s=>!s.hidden).map(s=>s.id):[])');
  const spells=JSON.parse(sp).sort(()=>rnd()-.5).slice(0,R('RULES.magic&&RULES.magic.atCreation!==false?RULES.magic.pick:0'));
  const bonds=JSON.parse(R('JSON.stringify(RULES.bonds&&RULES.bondsAtCreation!==false?RULES.bonds.map(b=>b.id):[])'));
  const ch={name:'Bot',gender:rnd()<.5?'f':'m',stats:st,skill:R('RULES.weaponAtCreation!==false')&&R('JSON.stringify(RULES.skills?RULES.skills.map(s=>s.id):[])')&&JSON.parse(R('JSON.stringify(RULES.skills?RULES.skills.map(s=>s.id):[])'))[Math.floor(rnd()*3)]||null,spells,bond:bonds.length?bonds[Math.floor(rnd()*bonds.length)]:null,mode,diff:'Normal'};
  ctx.__c=ch;R('newGame(__c)');out.chars[arch+'/'+mode]=(out.chars[arch+'/'+mode]||0)+1;ctx.__pref=pref;return arch+'/'+mode;}
// combate rápido: modelo simple por rondas (la calibración fina la hace tools/balance_check.py)
function quickCombat(){const c=R('JSON.stringify({n:G.combat.name,s:G.combat.skill,hp:G.combat.hp,d:G.combat.dmg,adv:hasAdv(G.combat),mode:G.mode})');const C=JSON.parse(c);
  if(C.mode==='relato'){R('resRelato(G.combat)');return 'win';}
  const des=R('typeof dS==="function"?dS("destreza"):stv("destreza")'),fu=R('typeof dS==="function"?dS("fuerza"):stv("fuerza")'),w=R('weapon().dmg'),arm=R('armorDef()');let eh=C.hp,ph=R('G.hp'),r=0;
  const pHit=Math.max(.3,Math.min(.9,.6+.05*(des-C.s)+(C.adv?.1:0))),eHit=Math.max(.25,Math.min(.85,.5+.05*(C.s-des)));
  while(eh>0&&ph>0&&r++<40){if(rnd()<pHit)eh-=Math.max(1,w-1+1+Math.floor(rnd()*3)+Math.floor(fu/3));if(eh<=0)break;if(rnd()<eHit)ph-=Math.max(1,C.d+1+Math.floor(rnd()*3)-2-arm);}
  ctx.__ph=Math.max(0,ph);R('G.hp=__ph');const res=eh<=0?'win':'lose';R('G.combat.done='+JSON.stringify(res));
  const k=C.n;out.combats[k]=out.combats[k]||{w:0,l:0,hp:0};out.combats[k][res[0]]++;out.combats[k].hp+=Math.max(0,ph);return res;}
async function play(i){
  const who=newChar(i);let steps=0,last=-1,same=0;
  while(steps++<CAP){
    const st=JSON.parse(R('JSON.stringify({node:G.node,ended:G.ended,cb:!!(G.combat&&!G.combat.done),cbd:!!(G.combat&&G.combat.done),test:!!(book.nodes[G.node].test&&!G.testRes),tres:!!G.testRes,corpse:!!(book.nodes[G.node].corpse&&!G.looted.has("n"+G.node)),wait:typeof canWait==="function"&&canWait(book.nodes[G.node]),ph:G.phase,pick:!!G.pickOpen})'));
    out.seen.add(st.node);
    if(st.ended){(out.lv=out.lv||[]).push(R('G.lvl||1'));if(st.ended==='win')(out.lvWin=out.lvWin||[]).push(R('G.lvl||1'));(out.xp=out.xp||[]).push(R('G.xp||0'));const vis=JSON.parse(R('JSON.stringify([...G.visited])'));if(st.ended==='win'){const w=R('[...G.visited].reduce((t,id)=>t+tx(book.nodes[id].text.join(" ")).split(/\\s+/).length+book.nodes[id].choices.map(c=>c.label).join(" ").split(/\\s+/).length,0)');(out.words=out.words||[]).push(w);(out.uniq=out.uniq||[]).push(vis.length);(out.steps=out.steps||[]).push(steps);}vis.forEach(v=>out.seen.add(v));KEY.forEach(k=>{if(vis.includes(k))out.key[k]=(out.key[k]||0)+1;});if(vis.includes(133))out.nightDay.push(R('G.clueDay&&G.clueDay.m_luz_roja!=null?G.clueDay.m_luz_roja:-1'));const k=st.node+':'+st.ended;out.endings[k]=(out.endings[k]||0)+1;if(st.ended==='dead')out.deaths[st.node]=(out.deaths[st.node]||0)+1;
      out.days.push(R('G.day||0'));out.gold.push(R('G.gold'));out.hpEnd.push(R('G.hp'));
      const a=JSON.parse(R('JSON.stringify(G.aff||{})'));for(const p in a)(out.aff[p]=out.aff[p]||[]).push(a[p]);out.spells+=R('G.spells.length');return;}
    if(st.pick){R('pickAuto()');continue;}
    if(R('typeof canSpend==="function"&&canSpend()')){const p=ctx.__pref;ctx.__k=rnd()<.7?p[Math.floor(rnd()*p.length)]:'aguante';R('(function(){const mx=RULES.levels.max||10;let k=__k;if(G.stats[k]>=mx)k=RULES.stats.map(x=>x.id).find(i=>G.stats[i]<mx);if(k)spendPt(k);else{G.pts=0;G.diaryOpen=false;}})()');out.spent=(out.spent||0)+1;continue;}
    if(st.cb){quickCombat();if(R('G.combat.done==="win"&&book.nodes[G.node].combat.loot&&!G.looted.has("c"+G.node)')&&rnd()<.7)await R('lootCombat()');R('afterCombat()');continue;}
    if(st.cbd){R('afterCombat()');continue;}
    if(st.test){await R('doTest()');R('afterTest()');continue;}
    if(st.tres){R('afterTest()');continue;}
    // módulos: examinar, combinar y trampas (el bot los usa como un jugador medio)
    if(R('typeof exOn==="function"&&exOn(book.nodes[G.node])')&&rnd()<.7){const k=R('(function(){const S=exSt(),n=book.nodes[G.node];return n.spots.findIndex((s,i)=>!S[i]&&exVis(s)&&!exLock(s));})()');if(k>=0){ctx.__s=k;await R('exLook(__s)');continue;}}
    if(R('typeof cmbOn==="function"&&cmbOn()')&&rnd()<.5){const k=R('cmbList().findIndex((r,i)=>cmbKnown(i)&&!r.donde&&cmbFind(i))');if(k>=0){ctx.__s=k;R('cmbPrep(__s)');}}
    if(R('typeof pzOn==="function"&&pzOn(book.nodes[G.node],"disarm")')){const r=R('pzSt("disarm").res');if(r){if(rnd()<.7){R('pzGo("disarm")');continue;}}
      else if(R('G.mode==="relato"||!book.nodes[G.node].disarm.herramienta||has(norm(book.nodes[G.node].disarm.herramienta))')&&rnd()<.8){R(rnd()<.7?'pzWin("disarm","")':'pzFail("disarm","")');continue;}}
    if(st.corpse&&rnd()<.7){await R('lootCorpse()');continue;}
    if(st.wait&&rnd()<.35){R(st.ph===2?'sleepNight()':'waitNight()');continue;}
    const ch=JSON.parse(R('JSON.stringify(book.nodes[G.node].choices.map((c,i)=>({i,ok:canTake(c),to:c.to,seen:G.visited.has(c.to)})).filter(c=>c.ok))'));
    const back=R('canBack()');
    if(!ch.length){if(back){R('goBack()');continue;}out.stuck[st.node]=(out.stuck[st.node]||0)+1;return;}
    if(back&&rnd()<.08){R('goBack()');continue;}
    const fresh=ch.filter(c=>!c.seen);const pool=fresh.length&&rnd()<.75?fresh:ch;R('go('+pool[Math.floor(rnd()*pool.length)].i+')');
    if(R('G.node')===last)same++;else{same=0;last=R('G.node');}
  }
  JSON.parse(R('JSON.stringify([...G.visited])')).forEach(v=>out.seen.add(v));
  if(process.env.DEBUG)console.error('CAP',who,R('G.node'),R('JSON.stringify(Object.keys(G.clues))'),R('JSON.stringify(G.inv.map(i=>i.name))'),'oro',R('G.gold'),'vida',R('G.hp'));
  const n=R('G.node');out.capped[n]=(out.capped[n]||0)+1;
}
(async()=>{
  for(let i=0;i<N;i++){try{await play(i);}catch(e){const k=(e.message||String(e)).slice(0,120)+' @§'+R('G&&G.node');out.errors[k]=(out.errors[k]||0)+1;}out.runs++;}
  const unseen=ids.filter(x=>!out.seen.has(x));const med=a=>a.length?[...a].sort((x,y)=>x-y)[Math.floor(a.length/2)]:0;
  const E=JSON.parse(endings),win=E.filter(e=>e[1]==='win').map(e=>e[0]);
  console.log('Partidas:',out.runs,'· secciones pisadas',out.seen.size+'/'+ids.length);
  console.log('Errores de JS:',Object.keys(out.errors).length?out.errors:'ninguno');
  console.log('Atascos (sin salida):',Object.keys(out.stuck).length?out.stuck:'ninguno');
  console.log('Sin final tras '+CAP+' pasos:',Object.keys(out.capped).length?out.capped:'ninguno');
  console.log('Nunca pisadas:',unseen.length?unseen.join(', '):'ninguna');
  console.log('Finales:',out.endings);
  console.log('Finales de victoria nunca alcanzados:',win.filter(w=>!Object.keys(out.endings).some(k=>k.startsWith(w+':'))).join(', ')||'ninguno');
  console.log('Muertes por sección:',out.deaths);
  console.log('Combates (victorias/derrotas, vida media al terminar):',Object.fromEntries(Object.entries(out.combats).map(([k,v])=>[k,v.w+'/'+v.l+' · '+(v.hp/Math.max(1,v.w+v.l)).toFixed(1)])));
  if(out.lv){const c={};out.lv.forEach(l=>c[l]=(c[l]||0)+1);console.log('Nivel al terminar:',JSON.stringify(c),'· mediano',med(out.lv),'· en finales de victoria',med(out.lvWin||[0]),'· experiencia mediana',med(out.xp),'· puntos repartidos',out.spent||0);}
  console.log('Al final · día mediano',med(out.days),'· monedas medianas',med(out.gold),'(máx '+Math.max(0,...out.gold)+') · vida mediana',med(out.hpEnd),'· hechizos medios',(out.spells/Math.max(1,out.days.length)).toFixed(1));
  if(out.words){const q=(a,p)=>[...a].sort((x,y)=>x-y)[Math.floor(a.length*p)];console.log('Lectura en victorias (p10/mediana/p90): palabras',q(out.words,.1),med(out.words),q(out.words,.9),'· secciones distintas',q(out.uniq,.1),med(out.uniq),q(out.uniq,.9),'· pasos',med(out.steps));}
  console.log('Confianza al final (mediana):',Object.fromEntries(Object.entries(out.aff).map(([k,v])=>[k,med(v)])));
  console.log('Escenas clave (partidas que pasaron):',out.key);
  console.log('Día en que se ve la luz roja (mediana):',med(out.nightDay),'· mín',Math.min(...out.nightDay,99),'· máx',Math.max(...out.nightDay,-1));
  const bad=Object.keys(out.errors).length+Object.keys(out.stuck).length;  // las partidas largas se informan, no fallan: la isla es abierta
  process.exit(bad?1:0);
})();
