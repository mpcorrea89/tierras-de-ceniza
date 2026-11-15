import random,math,sys,json
d=lambda n:random.randint(1,n)
ENEM={'Carroñero':dict(sk=5,hp=9,dmg=3,arm=0,heavy=0),'Mastín':dict(sk=6,hp=12,dmg=4,arm=0,heavy=4),'Hollin':dict(sk=7,hp=14,dmg=5,arm=1,heavy=3)}
WEAP={'espada':dict(d=2,pm=.85),'daga':dict(d=1,pm=.55,sc=1),'hacha':dict(d=3,pm=.5)}
DIF={'Fácil':dict(sk=-1,hp=.85,al=1),'Normal':dict(sk=0,hp=1,al=0),'Difícil':dict(sk=1,hp=1.15,al=0)}
TOFF=3
ZB=44; P=dict(flojo=.75,cert=1.0,crit=1.5)
def enemy(n,df):
    e=dict(ENEM[n]);e['sk']+=DIF[df]['sk'];e['hp']=round(e['hp']*DIF[df]['hp']);return e
def wd(c):
    w=WEAP[c['w']];return w['d']+(min(2,c['des']//3) if w.get('sc') else 0)
def base(c):return wd(c)+d(3)+c['fue']//3
def aliento(c,df):return 3+c['agu']//3+DIF[df]['al']
def edmg(e,heavy):return max(1,e['dmg']+d(3)-2+(2 if heavy else 0))
def after(c,raw,m):return 0 if m==0 else max(1,round(raw*m)-c['arm'])
def dodge_ok(c,e):
    ex=max(0,c['arm']*2+WEAP[c['w']]['d']+1-c['fue']);b=(c['des']-5)//2-c['arm']-ex//2
    a=d(6)+d(6);return a>=5 and a+b>=8+(e['sk']-5)
def pulso(c,e,hab,df,P=P,pol='p'):
    ph=10+2*c['agu'];eh=e['hp'];r=1;al=aliento(c,df)
    zp=lambda z:min(.95,z/360*hab)
    while ph>0 and eh>0 and r<60:
        z1=max(14,ZB+3*(c['des']-6)-3*(e['sk']-5));z2=max(6,round(z1*.55+1.5*(c['sue']-5)))
        q='flojo';
        if random.random()<zp(z1):
            q='cert'
            if random.random()<zp(z2):q='crit'
        dm=round(base(c)*P[q])-(0 if q=='crit' else e['arm']);eh-=max(1,dm)
        if eh<=0:break
        heavy=e['heavy'] and r%e['heavy']==0;raw=edmg(e,heavy);m=1
        if not heavy:
            tired=al<=0
            if not tired:al-=1
            pz=max(14,ZB+10+2*(c['fue']-6)-3*(e['sk']-5));pz=max(8,round(pz*WEAP[c['w']]['pm']*(1.8 if c['sh'] else 1)*(.7 if tired else 1)))
            k=0
            if random.random()<zp(pz):
                k=1
                if random.random()<zp(max(6,round(pz*.55))):k=2
            m=[1,.5,0][k]
            if k==2:
                hit=random.random()<zp(max(12,round(z1*.8)));eh-=max(1,round(base(c)*(1.25 if hit else .4))-e['arm']);r+=1
                if eh<=0:break
                continue
        ph-=after(c,raw,m);r+=1
    return eh<=0,max(ph,0)
def tactico(c,e,hab,df,pol='a'):
    ph=10+2*c['agu'];eh=e['hp'];al=aliento(c,df);r=1
    B=math.ceil(c['des']/2);Def=7+(e['sk']-3)  # Def enemigo = 9/11/13 (hab 5/6/7 -> 2*(sk)-1)
    Def=2*e['sk']-1
    pdef=10+(c['des']-5)//2+c['arm'];eatk=e['sk']-TOFF
    def roll(adv):
        a=d(20)
        return max(a,d(20)) if adv else a
    adv=False
    while ph>0 and eh>0 and r<60:
        if pol=='a' and al>=2 and not adv and not (e['heavy'] and r%e['heavy']==0):adv=True;al-=1   # Apuntar
        n=roll(adv);adv=False
        if n==20 or (n!=1 and n+B>=Def):
            crit=n==20;dm=round(base(c)*(1.5 if crit else 1))-(0 if crit else e['arm']);eh-=max(1,dm)
        if eh<=0:break
        heavy=e['heavy'] and r%e['heavy']==0;raw=edmg(e,heavy)
        n=d(20);hit=heavy or n==20 or (n!=1 and n+eatk>=pdef)
        if hit:
            if not heavy and al>0:al-=1;raw=max(1,raw-2)   # Parada (reacción)
            ph-=max(1,raw-c['arm'])
        r+=1
    return eh<=0,max(ph,0)
def run(mode,c,n,hab,df,N=4000):
    f=pulso if mode=='pulso' else tactico;w=0;hp=0;e=enemy(n,df)
    for _ in range(N):
        ok,h=f(c,e,hab,df);w+=ok;hp+=h if ok else 0
    return w/N*100,(1-(hp/max(w,1))/(10+2*c['agu']))*100
if __name__=='__main__':
    ARCH={'equil':dict(des=5,fue=5,agu=4,sue=5,w='espada',arm=1,sh=False),'des':dict(des=8,fue=3,agu=4,sue=5,w='daga',arm=1,sh=False),'fue':dict(des=3,fue=8,agu=4,sue=5,w='hacha',arm=1,sh=False)}
    HAB=dict(novato=3,normal=4,experto=5.5)
    for df in ['Normal']:
        for an,c in ARCH.items():
            for hn,h in HAB.items():
                row=[]
                for n in ENEM:
                    p=run('pulso',c,n,h,df);t=run('tactico',c,n,h,df)
                    row.append(f"{n[:4]} P{p[0]:3.0f}% T{t[0]:3.0f}%")
                print(f"{an:5s} {hn:7s} "+' | '.join(row))
