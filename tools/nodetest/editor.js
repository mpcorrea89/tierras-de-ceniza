/* Modelo del editor: ida y vuelta exacta, edición por partes y combinación de cambios. */
const fs=require('fs'),R=__dirname+'/../../',t=fs.readFileSync(R+'template.html','utf8'),e=fs.readFileSync(R+'editor/editor.html','utf8');
const cut=(s,a)=>s.split('//#'+a+'-start')[1].split('//#'+a+'-end')[0];
const RS=JSON.stringify({ashlands:JSON.parse(fs.readFileSync(R+'rulesets/ashlands.json','utf8'))});
const M=new Function('const RULESETS='+RS+';'+cut(t,'parser')+cut(e,'modelo')+';return {splitBook,joinBook,linesOf,setLines,optParse,optBuild,merge,checks,parseBook,GOTO,COND,nodeEdges,slot};')();
let bad=0;const ok=(c,m)=>{console.log((c?'✓ ':'✗ ')+m);if(!c)bad++;};
for(const f of fs.readdirSync(R+'books').filter(f=>/\.txt$/.test(f))){const s=fs.readFileSync(R+'books/'+f,'utf8').replace(/\r/g,'');ok(M.joinBook(M.splitBook(s))===s,f+': abrir y guardar no cambia nada');}
const b=fs.readFileSync(R+'books/cenizas.txt','utf8').replace(/\r/g,''),D=M.splitBook(b);
const g=x=>{const n=M.parseBook(x).nodes;return JSON.stringify(n);};
let d=0;D.secs.forEach(s=>{let r=s.raw;['d','t','o'].forEach(k=>r=M.setLines(r,k,M.linesOf(r,k)));if(g(r)!==g(s.raw))d++;});ok(d===0,'reescribir cada parte conserva las '+D.secs.length+' secciones');
let o=0,n=0;D.secs.forEach(s=>M.linesOf(s.raw,'o').forEach(l=>{n++;const p=x=>JSON.stringify(M.parseBook('§ 1\n'+x).nodes[1].choices);if(p(l)!==p(M.optBuild(M.optParse(l)))){o++;if(o<6)console.log('  ',l,'→',M.optBuild(M.optParse(l)));}}));ok(o===0,n+' opciones se rearman igual');
const ed=(x,id,a,c)=>{const q=M.splitBook(x),s=q.secs.find(s=>s.id===id);s.raw=s.raw.replace(a,c);return M.joinBook(q);};
const mine=ed(b,400,'Te descuelgas','Te dejas caer'),th=ed(b,401,'La galería','La cueva');let r=M.merge(b,mine,th);
ok(r.conf.length===0&&r.text.includes('Te dejas caer')&&r.text.includes('La cueva baja'),'combina cambios de los dos');
ok(M.merge(b,b,th).text===th&&M.merge(b,mine,b).text===mine,'si cambió uno solo, queda exacto');
r=M.merge(b,mine,ed(b,400,'Te descuelgas','Saltas'));ok(r.conf.length===1&&r.conf[0].id===400&&r.text===mine,'si chocan, queda lo tuyo y se avisa');
r=M.merge(b,mine,b+'\n§ 900\nNueva.\n@end win\n');ok(r.text.includes('§ 900')&&r.text.includes('Te dejas caer'),'entra una sección nueva');
const W=M.checks(b);ok(W.length===0,'el libro actual no da falsos avisos');W.slice(0,8).forEach(w=>console.log('  ',w.m));
ok(M.checks(ed(b,400,'ve al 401','ve al 999')).some(w=>w.id===400),'detecta un destino que no existe');
ok(M.checks(ed(b,400,'Sigue la galería','Si tienes Cuchara de plomo, sigue la galería')).some(w=>/Cuchara/.test(w.m)),'detecta un objeto imposible');
const nt=ed(b,400,'@place','@nota hazlo más triste\n@place');ok(M.parseBook(nt).warnings.length===0&&g(nt)===g(b),'@nota no cambia el juego');
{const q=M.splitBook(b);const i=M.slot(q.secs,106);q.secs.splice(i,0,{id:106,raw:'§ 106\nNueva.\n@end win\n\n'});ok(i>0&&M.parseBook(M.joinBook(q)).start===M.parseBook(b).start,'una sección nueva no cambia el inicio');
 const mg=M.merge(b,M.joinBook(q),th);ok(M.parseBook(mg.text).start===M.parseBook(b).start&&mg.text.includes('§ 106'),'tampoco al combinar');}
process.exit(bad?1:0);
