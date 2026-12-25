/* Fondo de cada lugar para las peleas. Cada imagen se cambia sola al reemplazar assets/fondos/<lugar>.webp */
const FON=/*FONDOS*/null,FOI={};if(FON)for(const k in FON){const i=new Image();i.src=FON[k];FOI[k]=i;}
/* dónde estás: dentro de una casa manda la casa; fuera, el sitio con carácter más cercano */
function lugarF(){if(MU.casa)return {faro:'farodentro'}[MU.id]||MU.id;const d=id=>{const s=SITIOS.find(q=>q.id===id);return s?Math.hypot(s.x-yo.x,s.y-yo.y):99;};if(d('faro')<10)return 'faroext';if(d('paso')<6)return 'risco';if(Math.min(d('brena'),d('pozo'),d('garita'),d('ilmo'))<9)return 'pueblo';if(d('choza')<8)return 'chozaext';if(d('hondonada')<7)return 'hondonada';let m=99;CF.forEach(([a,b])=>m=Math.min(m,Math.hypot(a-yo.x,b-yo.y)));return m<5?'costa':'bosque';}
/* la escena muestra un trozo de 1200 x ~850 desde arriba: la imagen se encuadra ahí */
function fondoL(n){const i=FOI[n];if(!ilus||!i||!i.complete||!i.naturalWidth)return null;const c=cnv(1200,1200),x=c.getContext('2d');x.imageSmoothingQuality='high';const h=850,w=h*i.naturalWidth/i.naturalHeight;x.drawImage(i,(1200-w)/2,0,w,h);x.drawImage(i,0,i.naturalHeight-3,i.naturalWidth,2,(1200-w)/2,h-1,w,352);return c;}
