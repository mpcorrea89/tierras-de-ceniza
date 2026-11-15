import json,sys,time,collections
sys.path.insert(0,'/tmp/rpg')
from run import session
def summ(rs):
    n=len(rs);w1=sum(1 for r in rs if r['ended']=='win' and r['attempts']==1)
    wcp=sum(1 for r in rs if r['ended']=='win')
    deaths=collections.Counter(r['firstDeath'] for r in rs if r['firstDeath'] is not None)
    # muertes totales (todas las caídas, incl. reintentos)
    alld=collections.Counter(d for r in rs for d in r['deaths'])
    g=lambda k:sum(r[k] for r in rs)/n
    # stats por combate
    cs=collections.defaultdict(lambda:[0,0,0.0])
    for r in rs:
        for c in r['combats']:
            if c['res'] in('win','lose'):
                x=cs[c['id']];x[0]+=1;x[1]+=(c['res']=='win');x[2]+=c['hp0']-c['hp1'] if c['res']=='win' else 0
    return dict(n=n,win_first=w1/n,win_cp=wcp/n,deaths=dict(deaths),alld=dict(alld),
        gold_end=g('gold'),earned=g('earned'),spent=g('spent'),eaten=g('eaten'),heal=g('healUsed'),brasa=g('brasaCasts'),faro=g('faroCasts'),
        stuck=sum(1 for r in rs if r.get('stuck')),
        combats={k:dict(n=v[0],win=v[1]/v[0],hploss=(v[2]/v[1] if v[1] else 0)) for k,v in cs.items()},
        hp_end=sum(r['hp'] for r in rs if r['ended']=='win')/max(1,wcp))
if __name__=='__main__':
    t=time.time()
    cfg=dict(stats=dict(fuerza=4,destreza=4,aguante=5,suerte=5),skill='espada',spells=['brasa','aliento','velo'])
    o,e=session([cfg],N=100)
    print(time.time()-t); print(json.dumps(summ(o[0][1]),ensure_ascii=False)[:1500]);print(e)
