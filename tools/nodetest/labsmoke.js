const {R,ctx}=require('./harness.js');const vm=require('vm'),fs=require('fs');
try{vm.runInContext(fs.readFileSync(process.env.ML_MENU||'labmenu.js','utf8'),ctx);console.log('menú sin errores');}catch(e){console.log('MENU ERR',e.message);}
(async()=>{let errs=0;for(const k of R('Object.keys(BOOKS)')){const ends={};
 for(let g=0;g<12;g++){const mode=['relato','pulso','tactico'][g%3];
  R(`loadBundled('${k}');draft=newDraft();newGame({name:'B',gender:'f',stats:{fuerza:5,destreza:5,aguante:4,suerte:4},skill:RULES.skills[0].id,spells:RULES.magic?RULES.magic.spells.filter(s=>!s.hidden).map(s=>s.id):[],bond:null,mode:'${mode}',diff:'Normal'});`);
  for(let i=0;i<40&&!R('G.ended');i++){try{R('render()');const n=R('book.nodes[G.node]');
   if(n.combat||n.test){R('enterNode('+(n.combat?n.combat.win:n.test.win)+')');continue;}
   if(n.lock&&R('lockOn(book.nodes[G.node])')&&Math.random()<.5){R('enterNode('+n.lock.win+')');continue;}
   const ok=R('book.nodes[G.node].choices.map((c,i)=>canTake(c)?i:-1).filter(i=>i>=0)');if(!ok.length)break;
   R('go('+ok[Math.floor(Math.random()*ok.length)]+')');await new Promise(r=>setImmediate(r));}catch(e){errs++;console.log(k,'ERR',e.message);break;}}
  const e=R('G.ended||"-"');ends[e]=(ends[e]||0)+1;}
 console.log(k,JSON.stringify(ends));}
console.log('errores',errs);})();
