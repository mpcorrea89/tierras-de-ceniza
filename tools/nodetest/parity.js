// Paridad entre el parser JS del motor y tools/metalibro_parse.py.
// Uso: node parity.js libro.txt [más libros]   (con ML_ENGINE apuntando al motor extraído)
const {R,ctx}=require('./harness.js');const fs=require('fs'),cp=require('child_process');
const pick=b=>{const o={clock:b.clock||null,events:b.events||[],start:b.start,nodes:{}};
  for(const id in b.nodes){const n=b.nodes[id];o.nodes[id]={zone:n.zone||null,events:n.events||[],safe:!!n.safe,end:n.end||null,npc:n.npc||null,
    choices:n.choices.map(c=>({to:c.to,pay:c.pay||0,label:c.label,req:c.req.map(r=>{const k={};Object.keys(r).sort().forEach(x=>k[x]=r[x]);return k;})})),
    effects:n.effects.filter(e=>['tiempo','afin','rasgo','clue','gold','hp','learn','take'].includes(e.type)).map(e=>{const k={};Object.keys(e).sort().forEach(x=>k[x]=e[x]);return k;})};}
  return o;};
let bad=0;
for(const f0 of process.argv.slice(2)){const f=require('path').resolve(f0);
  const txt=fs.readFileSync(f,'utf8');ctx.__t=txt;
  const js=pick(JSON.parse(R('JSON.stringify(parseBook(__t))')));
  const py=pick(JSON.parse(cp.execFileSync('python3',['-c','import sys,json;sys.path.insert(0,"tools");from metalibro_parse import parse_book;print(json.dumps(parse_book(open(sys.argv[1],encoding="utf-8").read()),ensure_ascii=False))',f],{cwd:__dirname+'/../..',maxBuffer:1<<26}).toString()));
  const diffs=[];const cmp=(a,b,p)=>{const A=JSON.stringify(a),B=JSON.stringify(b);if(A!==B)diffs.push(p+'\n   JS: '+A.slice(0,300)+'\n   PY: '+B.slice(0,300));};
  cmp(js.clock,py.clock,'clock');cmp(js.events,py.events,'events');cmp(js.start,py.start,'start');
  const ids=new Set([...Object.keys(js.nodes),...Object.keys(py.nodes)]);
  ids.forEach(id=>{const a=js.nodes[id],b=py.nodes[id];if(!a||!b){diffs.push('§'+id+' solo en '+(a?'JS':'PY'));return;}for(const k in a)cmp(a[k],b[k],'§'+id+'.'+k);});
  console.log(f+': '+(diffs.length?diffs.length+' diferencias':'paridad OK'));diffs.slice(0,8).forEach(d=>console.log(' - '+d));bad+=diffs.length;}
process.exit(bad?1:0);
