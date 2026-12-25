/* Fondo de cada lugar para las peleas. Cada imagen se cambia sola al reemplazar assets/fondos/<lugar>.webp */
const FON=/*FONDOS*/null,FOI={};if(FON)for(const k in FON){const i=new Image();i.src=FON[k];FOI[k]=i;}
/* dónde estás: dentro de una casa manda la casa; fuera, el sitio con carácter más cercano */
function lugarF(){if(MU.casa)return {faro:'farodentro'}[MU.id]||MU.id;const d=id=>{const s=SITIOS.find(q=>q.id===id);return s?Math.hypot(s.x-yo.x,s.y-yo.y):99;};if(d('faro')<10)return 'faroext';if(d('paso')<6)return 'risco';if(Math.min(d('brena'),d('pozo'),d('garita'),d('ilmo'))<9)return 'pueblo';if(d('choza')<8)return 'chozaext';if(d('hondonada')<7)return 'hondonada';let m=99;CF.forEach(([a,b])=>m=Math.min(m,Math.hypot(a-yo.x,b-yo.y)));return m<5?'costa':'bosque';}
/* la escena muestra un trozo de 1200 x ~850 desde arriba: la imagen se encuadra ahí */
function fondoL(n){const i=FOI[n];if(!ilus||!i||!i.complete||!i.naturalWidth)return null;const c=cnv(1200,1200),x=c.getContext('2d');x.imageSmoothingQuality='high';const z=(FP[n]||{}).z||1,h=850*z,w=h*i.naturalWidth/i.naturalHeight;x.drawImage(i,(1200-w)/2,850-h,w,h);x.drawImage(i,0,i.naturalHeight-3,i.naturalWidth,2,(1200-w)/2,849,w,352);return c;}
/* perspectiva: h es la altura del horizonte en la imagen (0 arriba, 1 abajo); z acerca el fondo desde el suelo; t fija el alto de una persona cuando las puertas mandan más que el horizonte.
   Una persona de pie tiene los ojos en el horizonte: de ahí sale su tamaño según dónde pisa. */
const FP={bosque:{h:.575,z:1.16},pueblo:{h:.385,z:1.24,t:.43},costa:{h:.45},risco:{h:.50},hondonada:{h:.47},faroext:{h:.50},chozaext:{h:.50},madriguera:{h:.46},farodentro:{h:.42},choza:{h:.42},brena:{h:.42},ilmo:{h:.42},cuartel:{h:.42},cueva:{h:.46}},
 TALLA={perro:.82,ciego:.60,madre:1.24,marana:1.12,mastin:.95,carronero:1.12,ahogado:1.02,espantajo:1.1,sombra:1.28,hollin:1.1},SOMB={perro:.80,ciego:.62,madre:.86,marana:.5};
function ubica(l,id){if(!ilus||!viOk()||!hayG(id))return;const p=FP[l]||{h:.45},z=p.z||1,hz=1-(1-p.h)*z,pon=(o,x,yf,al,hc,s)=>{const Hf=(p.t?p.t*(1-(.905-yf)*1.6):Math.max(.44,(yf-hz)/.93))*al,Rh=2*Hf*1200/hc;o.R=[x,1-2*yf+.4417*Rh,Rh*.75,Rh];o.som=s;o.pers=1;};
 pon(U[1],-.46,.905,1,920,.42);const h=GEN.p[id][3]*escF(id),t=TALLA[id]||1;pon(U[0],id==='madre'?.36:.42,id==='madre'?.90:.875,t,h,SOMB[id]||.5);}
