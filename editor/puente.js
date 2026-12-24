/* Va dentro del juego de prueba del editor: recibe el libro y entra directo en una sección. */
(function(){
  const real=enterNode,tell=()=>{if(G&&G.node!=null)parent.postMessage({omni:'at',id:G.node},'*');};
  const wrap=id=>{const r=real(id);tell();return r;};enterNode=wrap;
  addEventListener('message',e=>{const d=e.data;if(e.source!==parent||!d||d.omni!=='play')return;
    const b=parseBook(d.text);if(!b.nodes[d.id])return;setBook(b);introOn=false;
    enterNode=()=>{};newGame({name:'Prueba',stats:{...draft.stats},gender:RULES.genders?RULES.genders[0].id:null,skill:null,spells:[],bond:RULES.bonds?RULES.bonds[0].id:null,mode:draft.mode||'pulso',diff:'Normal'});enterNode=wrap;
    const all=Object.values(b.nodes).flatMap(n=>n.effects.filter(x=>x.type==='item').map(x=>x.item)),g=d.give||{};
    (g.clues||[]).forEach(c=>{G.clues[norm(c)]=G.clues[norm(c)]||'(de prueba)';});
    (g.spells||[]).forEach(s=>applyEffect({type:'learn',name:s}));
    (g.items||[]).forEach(n=>{const it=all.find(x=>norm(x.name)===norm(n))||all.find(x=>norm(x.name).includes(norm(n)));G.inv.push(it?{...it}:{type:'special',name:n});});
    if(g.weapon&&!G.inv.some(i=>i.type==='weapon')){const w=all.find(x=>x.type==='weapon');if(w)G.inv.push({...w,equipped:true});}
    G.evJump=true;enterNode(d.id);G.evJump=false;if(INKV)INKV.page=true;render();});
  parent.postMessage({omni:'ready'},'*');
})();
