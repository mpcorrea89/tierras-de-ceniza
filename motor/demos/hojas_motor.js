/* Hojas que se dañan: dibujo por WebGL sobre <canvas id="c">. Usa hojas_trazo.js y personajes.js */
/* ---------- la hoja: todo el deterioro se calcula encima del dibujo ---------- */
const cv=$('#c'),gl=cv.getContext('webgl',{alpha:false,antialias:true,preserveDrawingBuffer:true});
const NOISE=`precision highp float;varying vec2 v;uniform float T;
float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
vec2 h2(vec2 p){return vec2(h(p),h(p+17.3));}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+7.1;a*=.5;}return s;}
float cell(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y);float d=length(g+h2(i+g)-f);if(d<a){b=a;a=d;}else if(d<b)b=d;}return b-a;}
`;
const FS=NOISE+`uniform sampler2D A;uniform float D,seed,shadow,stk;uniform vec3 cab;uniform vec4 S,K[10];uniform vec2 M;uniform vec3 L;uniform float asp;
void main(){vec2 u=v,q=vec2(u.x,u.y/asp),k=q+seed;
 float poison=S.x,burn=S.y,cold=S.z,fear=S.w;
 /* borde roto, agujeros y final en ceniza */
 float e=min(min(u.x,1.-u.x),min(u.y,1.-u.y)/asp),big=fb(k*5.),fine=fb(k*22.);
 float tear=smoothstep(.12,.95,D);
 float f=e+(big-.5)*(.03+.22*tear)+(fine-.5)*(.012+.05*tear)-tear*.075;
 /* pegatina: no hay hoja. El borde es la silueta del personaje; el alfa trae cuánto falta para llegar a él */
 float ta=1.-texture2D(A,u).a,mas=clamp(ta/.2,0.,1.),dn=clamp((ta-.2)/.8,0.,1.)*.0667;
 if(stk>.5){e=dn;float mor=smoothstep(.12,1.,D);f=dn+.004+(big-.5)*.115*mor+(fine-.5)*.036*mor-.013*mor;f=mix(.05,f,step(.02,D));}
 float holes=.80-smoothstep(.62,1.,D)*.2-fb(k*4.3+9.)-(fine-.5)*.10;
 f=min(f,mix(1.,holes+stk*.05,step(.6,D)));
 float gone=step(1.001,D);
 /* marcas de golpes: se suman una sobre otra */
 float cut=0.,cutE=1.;for(int i=0;i<10;i++){if(K[i].z<.01)continue;vec2 c=q-K[i].xy;float a=K[i].w,l=K[i].z;c=vec2(c.x*cos(a)+c.y*sin(a),-c.x*sin(a)+c.y*cos(a));c.y+=(n(q*24.+float(i))-.5)*.012+c.x*c.x*.5;
  for(int j=-1;j<=1;j++){float o=float(j);float half_=.17*l*(1.-.22*abs(o));float wd=.0075*l*(1.+.25*stk)*max(0.,1.-pow(abs(c.x+o*.02)/half_,2.));float d=abs(c.y-o*.042)-wd;cutE=min(cutE,abs(c.x+o*.02)<half_?d:1.);}}
 f=min(f,mix(1.,cutE+.0006,step(.01,D)));
 float pit=fb(k*6.5+21.)-(.74-.20*M.y);f=min(f,mix(1.,.125-.05*M.y-pit,step(.25,M.y)*step(0.,D)));
 burn=max(burn,M.y*.35);float bn=burn*(.35+.65*D);f=min(f,e+(big-.5)*.16*burn*(1.-.45*stk)-.030*burn*(1.-.6*stk)-.03*bn*(1.-.5*stk)+stk*.004);
 float end=clamp((D-1.)/.6,0.,1.);float ff=(1.-u.y)*.95+(big-.5)*.55+(fine-.5)*.22+.16-end*1.62;f=mix(f,min(f,ff),gone);
 /* la cara aguanta hasta el final */if(stk>.5&&gone<.5)f=mix(f,max(f,dn*.8+.012),smoothstep(cab.z,cab.z*.72,distance(q,cab.xy)));
 float al=smoothstep(0.,.004,f)*mix(1.,mas,stk);
 /* llamas y chispas de la hoja al morir */
 vec3 fire=vec3(0.);if(gone>.5){vec2 w=vec2(q.x*7.+(n(q*6.+T)-.5),q.y*4.6+T*2.4);float t1=fb(w),z=ff+.10;float body=smoothstep(-.20,.02,z-.10+(t1-.5)*.34)*smoothstep(.20,.02,z-.10+(t1-.5)*.22);float live=smoothstep(0.,.08,end)*smoothstep(1.,.88,end);
  fire=mix(vec3(1.,.22,.03),vec3(1.,.82,.34),smoothstep(.45,.95,body))*body*1.25*live*smoothstep(0.,.07,u.x)*smoothstep(1.,.93,u.x)*smoothstep(0.,.05,u.y)*smoothstep(1.,.97,u.y);
  if(stk>.5){float lam=mas;for(int i=1;i<=4;i++)lam=max(lam,clamp((1.-texture2D(A,u+vec2((n(q*8.+T)-.5)*.03,float(i)*.022)).a)/.2,0.,1.)*(1.-float(i)*.2));fire*=lam*1.15;}
  vec2 g=vec2(u.x*16.+sin(u.y*9.+T)*.5,u.y*18.+T*3.);vec2 ci=floor(g);float sp=step(.93,h(ci))*smoothstep(.20,.05,length(fract(g)-.5));fire+=sp*vec3(1.,.5,.12)*live*smoothstep(.5,-.1,ff)*smoothstep(1.,.9,u.y);}
 if(shadow>1.5){float m=length((v-.5)*2.);gl_FragColor=vec4(.03,.02,.01,1.)*(.62*(1.-smoothstep(.1,1.,m))*(1.-gone));return;}/* sombra en el suelo: la silueta tumbada, que se pierde al alejarse */if(shadow>.5){float bl=0.;for(int i=-2;i<=2;i++)for(int j=-1;j<=1;j++)bl+=clamp((1.-texture2D(A,u+vec2(float(i)*.007,float(j)*.012)).a)*5.,0.,1.);gl_FragColor=vec4(.03,.02,.01,1.)*(bl/15.*.52*smoothstep(.05,.95,u.y)*(1.-gone));return;}
 /* tinta: el miedo la hace temblar, el veneno la corre */
 vec2 a=u;float tk=floor(T*9.);
 a+=fear*(vec2(n(q*13.+tk*3.7),n(q*13.+50.+tk*2.9))-.5)*.026;
 float run=pow(n(vec2(q.x*26.+seed*9.,3.)),2.)*poison;
 vec4 im4=texture2D(A,a);vec3 im=im4.rgb;float il=mix(clamp((1.-im4.a)*2.,0.,1.),1.,stk);/* il: figura ilustrada, conserva sus colores */
 for(int i=1;i<=7;i++){vec3 s=texture2D(A,a-vec2((n(q*9.+float(i))-.5)*.004,run*.024*float(i))).rgb;im=min(im,mix(vec3(1.),s,(1.-float(i)/9.)*poison*.9));}
 float fib=n(vec2(q.x*160.,q.y*30.)+seed)*.5+n(q*220.)*.5;
 vec3 pap=vec3(.86,.735,.54)*(.9+.12*fb(k*3.)+.07*fib);
 /* pliegues y manchas */
 float w1=smoothstep(.22,.5,D),fo=0.,lt=0.;
 for(int i=0;i<4;i++){float r=float(i);float an=.5+r*1.1+seed*2.;vec2 di=vec2(cos(an),sin(an));float d=dot(q-vec2(.5,.62)-vec2(sin(r*7.+seed),cos(r*5.))*.24,di)+(n(q*7.+r)-.5)*.03;fo+=smoothstep(.007,0.,abs(d));lt+=sign(d)*smoothstep(.09,0.,abs(d));}
 pap*=1.+w1*(lt*.08-fo*.13);
 float sta=smoothstep(.55,.62,fb(k*2.6+4.))*w1;float rim=smoothstep(.05,0.,abs(fb(k*2.6+4.)-.56))*w1;pap*=1.-sta*.13-rim*.16;
 vec3 col=mix(pap*im,im*vec3(1.12,1.04,.94)*(1.-.10*w1*fo),il*.94);
 /* tinta que se descascara */
 float cr=smoothstep(.055*smoothstep(.45,1.,D),0.,cell(k*7.+fine*.7))*smoothstep(.42,.55,D);col=mix(col,pap*1.05,cr*.85);
 col=mix(col,pap*.97,smoothstep(.60,.66,fb(k*11.+2.))*w1*.75);
 /* veneno */
 float lum=dot(im,vec3(.333));float spot=smoothstep(.62-.25*D,.70-.18*D,fb(k*4.+vec2(0.,T*.03)));
 col=mix(col,vec3(.10,.27,.07)*(1.+fine*.7),poison*(1.-lum)*.85);col=mix(col,col*vec3(.50,.86,.34),poison*(.45+.55*spot));col=mix(col,col*vec3(.44,.70,.26),M.x*.95*smoothstep(.62-.22*M.x,.66-.20*M.x,fb(k*3.4+31.)));col=mix(col,vec3(.20,.33,.08),M.x*.55*smoothstep(.022,0.,abs(fb(k*3.4+31.)-(.63-.21*M.x))));
 col+=poison*vec3(.10,.22,.02)*smoothstep(.06,0.,abs(fb(k*4.+vec2(0.,T*.03))-(.64-.2*D)))*lum;
 /* frío */
 float fr=cold*smoothstep(.62,.0,e+(big-.5)*.5-.15*D);float g=cell(q*15.+seed)*.6+cell(q*37.)*.4;
 col=mix(col,vec3(dot(col,vec3(.36)))*vec3(.80,.98,1.18)+.10,cold*.62);col=mix(col,vec3(.86,.95,1.),fr*(.30+.70*smoothstep(.16,.0,g)));
 /* miedo: la hoja se oscurece desde los bordes */
 col*=1.-fear*.55*smoothstep(.36,.02,e+(fb(q*4.+T*.25)-.5)*.3);
 /* fuego en el borde: por quemadura, por vida baja o al morir */
 float hot=max(max(max(S.y,M.y*.55),smoothstep(.74,.86,D))*(1.-.75*cold),gone);
 float fl=.6+.4*n(vec2(q.x*20.,q.y*20.-T*1.6));
 float ch=smoothstep(.09,.012,f)*hot*.96;ch=max(ch,M.y*.85*smoothstep(-.16,-.02,pit));ch=max(ch,gone*smoothstep(.34,.0,ff));col=mix(col,vec3(.10,.055,.04),ch);
 col=mix(col,vec3(1.,.36,.06)*(1.+.7*fl),smoothstep(.020*fl+.004,.002,f)*hot*fl);
 col=mix(col,pap*1.22,smoothstep(.012,.0,f)*(1.-hot)*smoothstep(.4,.5,D)*(1.-stk));
 /* papel vivo en cada rasgón: fibra clara y un filo de sombra */
 if(stk>.5){float r1=smoothstep(.0085+.004*fine,.0025,f)*step(.02,D)*(1.-hot);col=mix(col,vec3(.97,.91,.78)*(.88+.2*fib),r1);col*=1.-.45*smoothstep(.0045,.0,f)*step(.02,D);float bo=smoothstep(.016,.009,f)*(1.-smoothstep(.009,.007,f))*step(.02,D);col*=1.-.35*bo;}
 float glow=max(smoothstep(.3,.0,lum)*0.,smoothstep(.45,.75,im.r-im.b));
 col*=mix(L,vec3(1.),max(glow,smoothstep(.022,.0,f)*hot));col+=glow*vec3(.35,.10,0.)*(.6+.4*sin(T*3.+q.y*20.))*(1.-cold);
 /* la hoja sana casi no se ve: es una piel sobre el paisaje. Donde hay golpe, quemadura o rotura se vuelve papel de verdad */
 float ve=smoothstep(.0,.16,e+(big-.5)*.10);float da=max(max(smoothstep(.10,.75,D)*.55,M.y*.5),max(S.x*.4,gone));float her=max(smoothstep(.030,.0,f)*step(.02,D),smoothstep(.055,.0,cutE)*step(.01,D));
 float pa=mix(max(max(il,her*.95),mix(.05*ve,.92,da)),1.,stk);al*=pa;
 gl_FragColor=vec4(col*al+fire,al);}`;
const BG=NOISE+`uniform sampler2D A;uniform vec4 B,G;void main(){vec2 u=v;vec3 c=texture2D(A,u).rgb;c*=.95+.08*n(u*180.);
 float y=u.y;vec3 day=c*vec3(1.,.955,.86),eve=c*mix(vec3(1.02,.80,.60),vec3(.86,.64,.52),y),nig=c*vec3(.30,.35,.50);
 
 float m=fb(vec2(u.x*2.4-T*.05,u.y*5.))*.7+fb(vec2(u.x*4.+T*.04,u.y*9.+4.))*.3;vec3 fog=mix(c*.78,vec3(.70,.70,.67),clamp(.30+m*1.1-abs(u.y-.5)*.35,0.,.95));
 vec3 o=day*B.x+eve*B.y+nig*B.z+fog*B.w;/* fuego del lugar: G es x, y, radio y fuerza; negativa late despacio */if(G.z>0.){float d=distance(u,G.xy)/G.z,la=G.w>0.?.55+.30*sin(T*7.)*sin(T*4.3)+.15*n(vec2(T*5.,1.)):.5+.5*sin(T*1.15);o+=c*vec3(1.35,.62,.20)*abs(G.w)*la*exp(-d*d*2.2);}
 gl_FragColor=vec4(o,1.);}`;
const VS=`attribute vec2 p;varying vec2 v;uniform vec4 R;uniform float rot;void main(){v=vec2(p.x,1.-p.y);vec2 q=(p-.5)*R.zw;float c=cos(rot),s=sin(rot);q=vec2(q.x*c-q.y*s,q.x*s+q.y*c);gl_Position=vec4(R.xy+q,0.,1.);}`;
function prog(fs){if(!gl)return {u:()=>null};const p=gl.createProgram();[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,fs]].forEach(([t,s])=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(o));gl.attachShader(p,o);});gl.bindAttribLocation(p,0,'p');gl.linkProgram(p);const c={};return {p,u:k=>k in c?c[k]:(c[k]=gl.getUniformLocation(p,k))};}
function tex(src,t){if(!gl)return null;t=t||gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,src);[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]].forEach(a=>gl.texParameteri(gl.TEXTURE_2D,...a));return t;}
let PS,PB,buf;function armaGL(){if(!gl)return;PS=prog(FS);PB=prog(BG);buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);}armaGL();
/* ---------- estado ---------- */
const mk=(name,art,max,R,rot,seed)=>({name,art,tex:tex(art()),max,hp:max,d:0,st:[0,0,0,0],s:[0,0,0,0],R,rot,seed,jolt:0,v:1,on:1,marks:[],m:[0,0],ms:[0,0]});
const ART=(id,k)=>()=>render(CH.find(c=>c.id===id),k);
const U=[mk('Perro de ceniza',ART('perro','cuerpo'),20,[.46,.30,.80,1.067],-.035,1.3),mk('Tú',ART('viajero','cuerpo'),24,[-.47,-.32,.84,1.12],.03,4.7)];
U[0].id='perro';U[1].id='viajero';let mode='cuerpo';
const RR={cuerpo:[[.46,.30,.80,1.067],[-.47,-.32,.84,1.12]],busto:[[.44,.34,1,1],[-.44,-.38,.94,.94]]};
function setArt(){U.forEach((o,i)=>{o.art=ART(o.id,mode);o.R=RR[mode][i];o.asp=mode==='busto'?1:.75;tex(o.art(),o.tex);});}
const NM=['Veneno','Quemadura','Frío','Miedo'],LT=[[1,1,1],[1,.86,.74],[.62,.66,.80],[.93,.94,.94]];
let w=0,bg=0,B=[1,0,0,0],Lg=[1,1,1];const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const stage=p=>p<=0?'quemada entera':p<=25?'quemada y con agujeros':p<=50?'rota en los bordes':p<=75?'doblada y manchada':'sana';
/* todo daño pasa por aquí: tipo 'golpe' | 'veneno' | 'fuego'. La marca queda en la hoja. */
const SPOT=[[.62,.42,.5],[.34,.86,-.6],[.70,.92,.35],[.30,.38,-.4],[.52,.64,.75],[.22,.64,.2],[.80,.66,-.7],[.50,1.08,-.2],[.46,.24,.3],[.74,.24,-.5]];
const PTS={};/* puntos de adentro de cada figura: ahí caen los golpes */
function hurt(o,n,type='golpe'){n=Math.min(n,o.hp);if(!n)return;o.hp-=n;o.jolt=1;
  if(type==='golpe'){if(o.marks.length<10){const P=o.pers&&PTS[o.id]&&PTS[o.id].filter(p=>!o.cab||Math.hypot(p[0]-o.cab[0],p[1]-o.cab[1])>o.cab[2]+.09),s0=SPOT[(o.marks.length+(o===U[1]?3:0))%10],q=P&&P.length?[...P[Math.floor(Math.random()*P.length)],s0[2]]:s0;o.marks.push([q[0],q[1],0,q[2],.65+Math.min(.5,n/o.max*1.6)]);}}
  else{const i=type==='veneno'?0:1;o.m[i]=Math.min(1,o.m[i]+n/o.max*2.2);}}
function heal(o,n){const f=n/o.max;o.hp=Math.min(o.max,o.hp+n);o.marks.splice(-Math.ceil(f*4));if(o.hp===o.max)o.marks=[];o.m=o.m.map(x=>o.hp===o.max?0:Math.max(0,x-f*1.3));}
/* ---------- cuadro ---------- */
let FIT=()=>1;   /* cada página puede achicar las hojas según la forma de la escena */
/* un solo bucle de dibujo: anima() lo enciende y SIGUE() decide cuándo se apaga */let enM=0,SIGUE=()=>true;function anima(){if(!gl||enM)return;enM=1;requestAnimationFrame(draw);}
let last=0;function draw(t,snap){if(!gl)return;if(!snap&&!SIGUE()){enM=0;return;}if(!cv.clientHeight){last=t;if(!snap)requestAnimationFrame(draw);return;}const dt=Math.min(.05,(t-last)/1000);last=t;const T=calm?1:t/1000,k=snap?1:1-Math.exp(-dt*5);
  const W=Math.min(1100,Math.round(cv.clientWidth*Math.min(devicePixelRatio||1,2)));const H=Math.max(1,Math.round(W*cv.clientHeight/cv.clientWidth)),A=W/H;if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H;}gl.viewport(0,0,W,H);
  B=B.map((x,i)=>x+((i===bg)-x)*k);Lg=Lg.map((x,i)=>x+(LT[bg][i]-x)*k);
  gl.disable(gl.BLEND);gl.useProgram(PB.p);gl.bindTexture(gl.TEXTURE_2D,BT);A>=1?gl.uniform4f(PB.u('R'),0,1-A,2,2*A):gl.uniform4f(PB.u('R'),0,0,2/A,2);gl.uniform1f(PB.u('rot'),0);gl.uniform4f(PB.u('B'),...B);gl.uniform4f(PB.u('G'),...LUZF);gl.uniform1f(PB.u('T'),T%600);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.useProgram(PS.p);
  U.forEach((o,ix)=>{o.v+=((o.on===0?0:1)-o.v)*(snap||calm?1:1-Math.exp(-dt*5));if(o.v<.004)return;const sx=(1-o.v)*(ix?-1.5:1.5);const to=o.hp<=0?1.6:1-o.hp/o.max;if(snap)o.d=to;else if(o.hp<=0)o.d=o.d<1?Math.min(1.001,o.d+dt*1.6):Math.min(1.6,o.d+dt*.2);else o.d+=(to-o.d)*(1-Math.exp(-dt*4));
    o.ms=o.ms.map((x,i)=>x+(o.m[i]-x)*(snap?1:1-Math.exp(-dt*3)));o.marks.forEach(q=>q[2]+=(q[4]-q[2])*(snap?1:1-Math.exp(-dt*14)));const KK=new Float32Array(40);o.marks.forEach((q,i)=>KK.set(q.slice(0,4),i*4));
    o.s=o.s.map((x,i)=>x+(o.st[i]-x)*(snap?1:1-Math.exp(-dt*3)));o.jolt*=Math.exp(-dt*7);const j=calm?0:o.jolt*Math.sin(t*.06)*.03;
    gl.bindTexture(gl.TEXTURE_2D,o.tex);gl.uniform1f(PS.u('D'),o.d);gl.uniform4fv(PS.u('K'),KK);gl.uniform2f(PS.u('M'),...o.ms);gl.uniform1f(PS.u('seed'),o.seed);gl.uniform1f(PS.u('stk'),o.pers?1:0);gl.uniform3f(PS.u('cab'),...(o.cab||[0,0,0]));gl.uniform4f(PS.u('S'),...o.s);gl.uniform1f(PS.u('T'),T%600);gl.uniform1f(PS.u('asp'),o.asp||.75);gl.uniform3f(PS.u('L'),...Lg);gl.uniform1f(PS.u('rot'),o.rot+j*.8);
    const wq=o.R[2]/A*FIT(A),hq=o.R[3]*FIT(A),pie=o.R[1]-.4417*hq;gl.uniform1f(PS.u('rot'),0);[[2,pie+hq*.008,wq*(o.som||.55),hq*.10],[1,pie-.4417*hq*.26+hq*.022,wq,-hq*.26]].forEach(([s,b,ww,hh])=>{gl.uniform1f(PS.u('shadow'),s);gl.uniform4f(PS.u('R'),o.R[0]+sx,b,ww,hh);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);});gl.uniform1f(PS.u('rot'),o.pers?j*.8:o.rot+j*.8);gl.uniform1f(PS.u('shadow'),0);gl.uniform4f(PS.u('R'),o.R[0]+j+sx,o.R[1],wq,hq);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);});
  if(!snap)requestAnimationFrame(draw);}
let LUZF=[0,0,0,0];let BT=tex(fondo()),FONC=null;const ponFondo=c=>{FONC=c;BT=tex(c,BT);};
/* el teléfono puede quitarnos el dibujo si le falta memoria: se arma todo de nuevo */
cv.addEventListener('webglcontextlost',e=>e.preventDefault());cv.addEventListener('webglcontextrestored',()=>{armaGL();U.forEach(o=>{o.vk='';o.tex=tex(ART(o.id,mode)());});BT=tex(FONC||fondo());});
/* las figuras guardan en su alfa la distancia al borde: aquí se vuelve un recorte común */function plana(g){if(!(g instanceof ImageData))return g;const c=document.createElement('canvas');c.width=g.width;c.height=g.height;const d=g.data;for(let i=3;i<d.length;i+=4)d[i]=Math.min(255,(255-d[i])*5);c.getContext('2d').putImageData(g,0,0);return c;}
/* sin WebGL: las mismas figuras, quietas, en un lienzo común */
function quieto(c){const w=c.clientWidth,h=c.clientHeight,A=w/h;if(!w)return;c.width=w*2;c.height=h*2;const x=c.getContext('2d');x.scale(2,2);const m=Math.max(w,h);x.drawImage(FONC||fondo(),(w-m)/2,0,m,m);U.forEach(o=>{if(o.hp<=0)return;const g=plana(ART(o.id,mode)()),W=o.R[2]/A*FIT(A)*w/2,H=o.R[3]*FIT(A)*h/2;x.globalAlpha=.45+.55*o.hp/o.max;x.drawImage(g,(o.R[0]+1)/2*w-W/2,(1-o.R[1])/2*h-H/2,W,H);});x.globalAlpha=1;}
