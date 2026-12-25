/* Lectura en voz alta: compara lo que oye con el texto que ya conoce. No transcribe ni guarda audio.
   const o=Oido(palabras,{marca(i,como),fin()}); o.oye(texto,definitivo). como: 1 oída, 2 perdonada (se saltó o no se entendió) */
const limpiaP=t=>t.toLowerCase().normalize('NFD').replace(/ñ/g,'n').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9 ]+/g,' ').trim();
/* parecido entre dos palabras: tolera acentos, seseo, h muda, b/v, ll/y y s final aspirada */
const suena=w=>w.replace(/h/g,'').replace(/v/g,'b').replace(/ll/g,'y').replace(/z|c(?=[ei])/g,'s').replace(/qu(?=[ei])/g,'k').replace(/c/g,'k').replace(/s$/,'');
function distP(a,b){const n=a.length,m=b.length;let p=Array.from({length:m+1},(_,j)=>j);for(let i=1;i<=n;i++){const q=[i];for(let j=1;j<=m;j++)q[j]=Math.min(p[j]+1,q[j-1]+1,p[j-1]+(a[i-1]!==b[j-1]));p=q;}return p[m];}
function igualP(a,b){a=suena(a);b=suena(b);if(a===b)return 1;const l=Math.max(a.length,b.length);return l>3&&distP(a,b)<=(l>7?3:l>5?2:1)?.7:0;}
function Oido(W,cb){const N=W.map(limpiaP),E=new Uint8Array(W.length);let p=0;
  function oye(t,def){const H=limpiaP(t).split(/\s+/).filter(Boolean).slice(-40);if(!H.length||p>=W.length)return;const a=Math.max(0,p-48),b=Math.min(W.length,p+46),n=b-a,m=H.length;
    /* alineación: mejor cadena común en orden, con castigo por saltar palabras de la página */
    const salto=i=>a+i<p?0:.12;/* saltar lo ya leído no cuesta */const S=Array.from({length:n+1},()=>new Float32Array(m+1));for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--){const g=N[a+i]?igualP(N[a+i],H[j]):0;S[i][j]=Math.max(S[i+1][j]-salto(i),S[i][j+1]-.02,g?g+S[i+1][j+1]:-1,0);}
    let i=0,j=0;const M=[];while(i<n&&j<m&&S[i][j]>0){const g=igualP(N[a+i],H[j]);if(g&&Math.abs(S[i][j]-(g+S[i+1][j+1]))<1e-4){M.push(a+i);i++;j++;}else if(Math.abs(S[i][j]-(S[i+1][j]-salto(i)))<1e-4)i++;else j++;}
    /* el final debe tener apoyo: dos palabras oídas cerca. Así «la» suelta no salta media página */
    while(M.length){const u=M[M.length-1],c=M.filter(x=>x>u-6).length;if(u<=p+1||c>=(u>p+4?3:2))break;M.pop();}
    if(!M.length)return;const f=M[M.length-1]+1;M.forEach(x=>{if(!E[x]||E[x]===2){E[x]=1;cb.marca(x,1);}});if(f>p){for(let x=p;x<f;x++)if(!E[x]){E[x]=2;cb.marca(x,2);}p=f;}
    /* última palabra: si solo queda una o dos y ya se oyó el final de la frase, se cierra al terminar de hablar */
    if(def&&W.length-p<=1&&p<W.length){for(;p<W.length;p++)if(!E[p]){E[p]=2;cb.marca(p,2);}}if(p>=W.length)cb.fin();}
  return {oye,get p(){return p;},E,resumen:()=>({oidas:E.filter(x=>x===1).length,perdonadas:E.filter(x=>x===2).length,total:W.length})};}
/* micrófono: usa el reconocimiento del navegador. En la app se cambia solo esta pieza */
const RecVoz=typeof window!=='undefined'?(window.SpeechRecognition||window.webkitSpeechRecognition):null;
function Micro(cb){if(!RecVoz)return null;let r=null,on=0,fallos=0,t0=0;const abre=()=>{const este=r=new RecVoz();r.lang=/^es/i.test(navigator.language)?navigator.language:'es-CL';r.continuous=true;r.interimResults=true;r.maxAlternatives=1;t0=Date.now();
   r.onstart=()=>cb.estado('oye');r.onresult=e=>{fallos=0;let v='',d=true;for(let i=Math.max(0,e.resultIndex-1);i<e.results.length;i++){v+=' '+e.results[i][0].transcript;d=e.results[i].isFinal;}cb.oye(v,d);};
   r.onerror=e=>{if(['not-allowed','service-not-allowed','audio-capture','language-not-supported'].includes(e.error)){on=0;cb.estado('error',e.error);}else if(e.error==='network'&&++fallos>2){on=0;cb.estado('error',e.error);}};
   r.onend=()=>{if(r!==este)return;/* ya hay otro micrófono abierto */if(!on){cb.estado('fuera');return;}if(Date.now()-t0<400&&++fallos>5){on=0;cb.estado('error','corta');return;}setTimeout(()=>on&&abre(),120);};try{r.start();}catch(e){on=0;cb.estado('error',e.name);}};
  return {enciende(){if(on)return;on=1;fallos=0;abre();},apaga(){on=0;try{r&&r.stop();}catch(e){}},get on(){return !!on;}};}
