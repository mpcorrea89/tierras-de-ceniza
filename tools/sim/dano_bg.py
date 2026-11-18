"""Simulación del sistema de daño estilo Baldur's Gate (propuesta, no toca el juego).
Daño = dado del arma + bonus de atributo. Táctico: d20 + bonus contra Defensa. Pulso: el dial decide
Flojo (mínimo) / Certero (promedio) / Crítico (máximo + promedio). Tiempo de toque humano ~ N(0, SIGMA ms)."""
import random, math, json, sys
R=random.Random(7)
SIGMA=70
def mod(v): return -1 if v<=2 else 0 if v<=4 else 1 if v<=6 else 2 if v==7 else 3
def P_in(width_ms): # prob. de caer dentro de una zona de ancho width centrada
    return math.erf((width_ms/2)/(SIGMA*math.sqrt(2)))
W={ # dado, usa Des, golpe extra, crit desde (Táctico), alcance, manos, parry (pm), rasgos
 'daga':dict(d=(1,6),des=1,hit=2,cr=19,al=1,m=1,pm=.55),
 'espada_corta':dict(d=(1,6),des=2,hit=1,cr=20,al=1,m=1,pm=.9),
 'hacha':dict(d=(1,8),des=0,hit=0,cr=20,al=2,m=1,pm=.5,ign=1),
 'maza':dict(d=(1,6),des=0,hit=0,cr=20,al=2,m=1,pm=.5,stun=.3),
 'espada_larga':dict(d=(1,8),des=0,hit=0,cr=20,al=3,m=2,pm=1.0),
 'lanza':dict(d=(1,8),des=0,hit=0,cr=20,al=4,m=2,pm=.7,first=1),
 'hacha_guerra':dict(d=(1,10),des=0,hit=0,cr=20,al=3,m=2,pm=.4,ign=1),
 'arco':dict(d=(1,8),des=1,hit=0,cr=19,al=5,m=2,pm=0,ranged=1),
}
AFF={'barbaro':('hacha','hacha_guerra'),'guerrero':('espada_corta','espada_larga'),'arquero':('arco','espada_corta'),'asesino':('daga',)}
ARM={'ninguna':dict(df=12,dg=2,hit=1),'ligera':dict(df=11,dg=2,hit=0),'media':dict(df=12,dg=-1,hit=0),'placa':dict(df=15,dg=-3,hit=-1,red=1)}
H={ # equipo sugerido
 'barbaro':dict(st=(7,5,4,2),w='hacha',sh=0,arm='ligera',eqdg=0),
 'guerrero':dict(st=(6,5,5,2),w='espada_corta',sh=1,arm='media',eqdg=0),
 'arquero':dict(st=(3,7,4,4),w='arco',sh=0,arm='ligera',eqdg=0,swap='espada_corta'),
 'asesino':dict(st=(3,6,4,5),w='daga',sh=0,arm='ninguna',eqdg=2),
}
E={ # vida, Defensa, dado+plus, habilidad, alcance, tipo, especial
 'Sombra':dict(hp=12,df=12,d=(1,6),p=0,sk=5,al=1,st='ceg'),
 'Ballestero':dict(hp=10,df=12,d=(1,6),p=1,sk=5,al=1,proj=1,surp=1),
 'Brujo':dict(hp=11,df=11,d=(2,4),p=0,sk=5,al=2,proj=1),
 'Carroñero':dict(hp=14,df=13,d=(1,6),p=1,sk=5,al=2,st='sang'),
 'Mastín':dict(hp=12,df=12,d=(1,6),p=1,sk=6,al=1,st='sang',hv=5),
 'Hollin':dict(hp=45,df=14,d=(1,8),p=1,sk=7,al=3,hv=3,boss=1,rage=1),
}
DIF={'Fácil':dict(hp=.8,df=-1,atk=-1,za=120,zc=70,zp=1.3),'Normal':dict(hp=1,df=0,atk=0,za=105,zc=50,zp=1.0),'Difícil':dict(hp=1.25,df=1,atk=1,za=100,zc=40,zp=.85)}
TUNE={'Fácil':{'c':[2.6,4],'b':[0.7,2]},'Normal':{'c':[2.9,6],'b':[0.8,-2]},'Difícil':{'c':[3.2,6],'b':[0.9,-2]}}
CFG=dict(tac_hit=2,epar=.45,eparB=.55,parry_base=55,stam_base=3,brasa=4,cap=.5,surp_cap=.4)
def roll(d): n,f=d; return sum(R.randint(1,f) for _ in range(n))
def dmax(d): return d[0]*d[1]
def davg(d): return d[0]*(d[1]+1)/2
def dmin(d): return d[0]
def fight(hk,ek,dn,mode):
    h=H[hk];e=E[ek];D=DIF[dn];F,De,A,S=h.st if False else h['st']
    w=W[h['w']];arm=ARM[h['arm']];sh=h['sh'] and w['m']==1
    hpmax=16+int(1.5*A);hp=hpmax;stam=CFG['stam_base']+A//3;food=1;band=1;velo=1;brasas=2
    boss=e.get('boss',0);T=TUNE[dn]['b' if boss else 'c'];ehp=round(e['hp']*T[0]);edf=e['df']+D['df'];atk=e['sk']-2+T[1];hp0e=ehp
    pdef=arm['df']+(1 if sh else 0);dgb=arm['dg']+min(2,h['eqdg'])+(De-5)//2
    st={};est={};r=0;raged=False;swapped=False;cw=w;stun=0
    def wmod(ww): return mod(max(F,De)) if ww['des']==2 else mod(De if ww['des'] else F)
    def affb(ww): return 2 if (hk in AFF and [k for k,v in W.items() if v is ww][0] in AFF[hk]) else 0
    def p_attack(free=False):
        nonlocal ehp,stun
        ww=cw;m=wmod(ww)
        if mode=='tactico':
            n=R.randint(1,20);crit_at=ww['cr']-(1 if S>=5 else 0)
            hitb=m+affb(ww)+ww['hit']+arm['hit']+CFG['tac_hit']-(3 if st.get('ceg') else 0)
            if n>=crit_at: dmg=roll(ww['d'])+roll(ww['d'])+m
            elif n==1 or n+hitb<edf: return
            else: dmg=roll(ww['d'])+m
        else:
            za=D['za']*(1-.05*(edf-12))*(.7 if st.get('ceg') else 1)*(1+.03*affb(ww)); zc=D['zc']*(1+.08*(S-3))
            pass
            e_=abs(R.gauss(0,SIGMA))
            if e_<zc/2: dmg=2*davg(ww['d'])+m;q=2
            elif e_<za/2: dmg=math.ceil(davg(ww['d']))+m;q=1
            else: return  # fuera de la zona: fallas
            if q<2 and R.random()<(CFG['eparB'] if boss else CFG['epar'])*(1-.1*min(3,ww['al']-1) if not ww.get('ranged') else .7):
                dmg=dmg/2
        dmg=max(1,round(dmg)-(0 if ww.get('ign') else 0))
        ehp-=dmg
        if ww.get('stun') and R.random()<ww['stun'] and stun<=0: stun=1
    def e_attack(surprise=False):
        nonlocal hp,stam,velo,raged
        heavy=e.get('hv') and r%e['hv']==0 and not surprise
        proj=e.get('proj',0)
        if boss and heavy: raw=roll(e['d'])+e['p']+R.randint(1,6)+(1 if raged else 0)
        elif heavy: raw=dmax(e['d'])+e['p']
        else:
            raw=None
            if mode=='tactico':
                n=R.randint(1,20)
                if n==20 and not surprise: raw=roll(e['d'])+roll(e['d'])+e['p']
                elif n==1 or n+atk<pdef: return
                else: raw=roll(e['d'])+e['p']
                # reacción
                if stam>0:
                    dt=10+e['sk']+(6 if surprise else 4 if proj else min(3,e['al']-1))
                    if sh:
                        stam-=1
                        if R.randint(1,20)>=dt: return
                        raw=max(1,raw-2)
                    elif not proj and dgb>=0 and n!=20 and n+atk<pdef+4+dgb:
                        stam-=1; return
                    elif not proj and cw['pm']>0:
                        stam-=1; raw=max(1,raw-2)
            else:
                n=R.randint(1,20)
                if n==1 or (n!=20 and n+atk<pdef): return
                raw=roll(e['d'])+e['p']+(roll(e['d']) if n==20 and not surprise else 0)
                tired=stam<=0
                base=CFG['parry_base']*D['zp']*(1+.1*(F-5))
                if proj: z=(45 if surprise else 70)*D['zp'] if sh else 0
                else: z=base*(1.5 if sh else cw['pm'])*(1-.1*min(3,e['al']-1))
                if tired: z*=(.35 if sh else .7)
                pp=P_in(z) if z>0 else 0
                pd=0
                if not sh and not tired and not proj:
                    pd=sum(1 for a in range(1,7) for b in range(1,7) if a+b>=5 and a+b+dgb>=8+(e['sk']-5))/36
                if pp<=0 and pd<=0: pass
                elif pd>pp:
                    stam-=1
                    if R.random()<pd: return
                    raw=raw*1.25
                else:
                    if not tired: stam-=1
                    if R.random()<pp: return
        if heavy and sh: raw=math.ceil(raw/2)
        if velo and (heavy or r==1 and not boss) and hp>4:
            velo=0;hp-=1
            if heavy: raw=math.ceil(raw/2)
            else: return
        if not boss: raw=min(raw,math.floor(hpmax*CFG['cap']))
        if surprise: raw=min(raw,math.floor(hpmax*CFG['surp_cap']))
        raw=max(1,round(raw)-arm.get('red',0));hp-=raw
        if e.get('st') and R.random()<.3: st[e['st']]=2
    # apertura
    if e.get('surp'): e_attack(surprise=True)
    if w.get('ranged'): p_attack(free=True)
    while hp>0 and ehp>0 and r<30:
        r+=1
        # hechizos sin gastar turno
        if brasas and hp>9: brasas-=1;hp-=3;ehp-=CFG['brasa']
        if ehp<=0: break
        # turno del jugador
        if food and hp<=hpmax*.4: food=0;hp=min(hpmax,hp+4)
        elif h.get('swap') and not swapped: swapped=True;cw=W[h['swap']]
        else: p_attack()
        if ehp<=0: break
        if boss and e.get('rage') and not raged and ehp<=hp0e/2: raged=True
        if stun>0: stun-=1
        else: e_attack()
        if st.get('sang'):
            if band and st['sang']: band=0;st['sang']=0
            else: hp-=1;st['sang']-=1
        if st.get('ceg'): st['ceg']-=1
    return hp>0 and ehp<=0, r
def run(n=1500,heroes=None,enemies=None):
    out={}
    for hk in heroes or H:
        for dn in DIF:
            for md in ('pulso','tactico'):
                for ek in enemies or E:
                    w=0;rr=0
                    for _ in range(n):
                        ok,r=fight(hk,ek,dn,md);w+=ok;rr+=r
                    out[(hk,dn,md,ek)]=(round(100*w/n),round(rr/n,1))
    return out
if __name__=='__main__':
    o=run()
    ens=list(E)
    for dn in DIF:
        print('==',dn)
        for hk in H:
            print('%-8s'%hk,' '.join('%s %3d/%3d'%(ek[:5],o[(hk,dn,'pulso',ek)][0],o[(hk,dn,'tactico',ek)][0]) for ek in ens))
        for md in ('pulso','tactico'):
            c=[o[(hk,dn,md,ek)][0] for hk in H for ek in ens if ek!='Hollin'];b=[o[(hk,dn,md,'Hollin')][0] for hk in H]
            rc=[o[(hk,dn,md,ek)][1] for hk in H for ek in ens]
            print('  %s comunes %d  Hollin %d  rondas %.1f'%(md,sum(c)/len(c),sum(b)/len(b),sum(rc)/len(rc)))
