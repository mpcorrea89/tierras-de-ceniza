const fs=require('fs'),vm=require('vm');
const code=fs.readFileSync(process.env.ML_ENGINE||'engine.js','utf8');
const sets=[];
const mk=()=>{const f=function(){};return new Proxy(f,{get:(t,k)=>{if(k===Symbol.toPrimitive)return()=>'';if(k==='then')return undefined;if(k==='length')return 0;if(k==='style'||k==='classList'||k==='dataset')return mk();return mk();},set:(t,k,v)=>{if(k==='innerHTML')sets.push(v);return true;},apply:()=>mk(),construct:()=>mk()});};
const store={};
const ctx={console,Math,JSON,Date,Promise,setTimeout:(f)=>{return 0},clearTimeout(){},setInterval(){return 0},clearInterval(){},requestAnimationFrame(){},
 localStorage:{getItem:k=>store[k]??null,setItem:(k,v)=>store[k]=String(v),removeItem:k=>delete store[k],clear(){}},
 document:mk(),navigator:{vibrate(){},userAgent:''},location:{search:'',hash:''},matchMedia:()=>({matches:false,addEventListener(){}}),
 addEventListener(){},removeEventListener(){},alert(){},confirm:()=>true,AudioContext:undefined,performance:{now:()=>0},Image:function(){},URLSearchParams};
ctx.window=ctx;ctx.self=ctx;ctx.globalThis=ctx;
vm.createContext(ctx);
try{vm.runInContext(code,ctx);}catch(e){console.log('LOAD ERR',e.message);}
const R=s=>vm.runInContext(s,ctx);
module.exports={R,sets,ctx};
if(require.main===module)(async()=>{
 R(`draft=newDraft();newGame({name:'Prueba',gender:'m',stats:{fuerza:5,destreza:5,aguante:4,suerte:3},skill:RULES.skills[0].id,spells:RULES.magic?RULES.magic.spells.filter(s=>!s.hidden).slice(0,RULES.magic.pick).map(s=>s.id):[],bond:null,mode:'pulso',diff:'Normal'});`);
 console.log('book',R('book.title'),'modules',R('JSON.stringify(RULES.modules)'),'start',R('G.node'));
 R('enterNode(18)'); let h=R('lockHTML(book.nodes[18])'); console.log('§18 sin ganzúa:',h.replace(/<[^>]+>/g,' | ').replace(/\s+\|\s+(\|\s+)*/g,' | '));
 R('enterNode(17)'); console.log('inv',R('JSON.stringify(G.inv.map(i=>i.name))'));
 R('enterNode(18)'); h=R('lockHTML(book.nodes[18])'); console.log('§18 con ganzúa:',h.replace(/<[^>]+>/g,' | ').replace(/\s+\|\s+(\|\s+)*/g,' | '));
 // forzar con dados fijos: falla
 R('rollGroups=async()=>[[1,1]]'); const hp0=R('G.hp'); await R("doLock('force')"); console.log('forzar falla:',R('JSON.stringify(G.lockRes)'),'vida',hp0,'->',R('G.hp'),'back?',R('canBack()'));
 R('afterLock()'); console.log('fue a',R('G.node'));
 R('enterNode(18)'); R('rollGroups=async()=>[[6,5]]'); await R("doLock('pick')"); console.log('ganzúa ok:',R('JSON.stringify(G.lockRes)')); R('afterLock()'); console.log('fue a',R('G.node'),'oro',R('G.gold'));
 // relato
 R("G.mode='relato'"); R('enterNode(18)'); console.log('relato:',R('lockHTML(book.nodes[18])').replace(/<[^>]+>/g,' | ').replace(/\s+\|\s+(\|\s+)*/g,' | '));
 // render full
 R("G.mode='pulso'");R('enterNode(18)');R('render()'); const st=sets.filter(x=>typeof x==='string'&&x.includes('Cofre del cerrajero')).pop()||''; console.log('render incluye cerradura:',st.includes('doLock'),'y salida:',st.includes('Déjalo'));
 // módulo apagado
 R('RULES.modules=[]');R('enterNode(18)');sets.length=0;R('render()');const st2=sets.filter(x=>typeof x==='string'&&x.includes('Déjalo')).pop()||'';console.log('apagado: sin botones de cerradura:',!st2.includes('doLock'),'salida visible:',st2.includes('Déjalo'));
 // guardado
 console.log('snap ok',R('typeof snap()'));
})().catch(e=>console.log('ERR',e.stack.slice(0,600)));
