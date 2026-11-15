import json,sys
sys.path.insert(0,'/tmp/rpg')
from run import session
from sim import summ
S=lambda f,d,a,s:dict(fuerza=f,destreza=d,aguante=a,suerte=s)
base=dict(stats=S(4,4,5,5),skill='espada',spells=['brasa','aliento','velo'],route='B',orsa=True,fish=True)
V={'acaparador: capa+poción+cecina, paga 5 al marinero, pesca':dict(buy=['capa','pocion','cecina'],marinero='pay'),
 'acaparador + arpón':dict(buy=['capa','pocion','cecina'],marinero='pay',arpon=True),
 'normal: capa+cecina, ayuda con poción':dict(buy=['capa','cecina'],marinero='help'),
 'ruta A acaparador (arpón, pesca)':dict(route='A',buy=[],marinero='pay',arpon=True),
 'bosque: capa+pocion+cecina+rumor, ayuda':dict(buy=['capa','pocion','cecina'],marinero='help',arpon=True)}
cf=[{**base,**v} for v in V.values()]
o,e=session(cf,N=300)
for k,(c,rs) in zip(V,o):
    stuck=sum(1 for r in rs if r.get('stuck'))
    noacei=sum(1 for r in rs if 'Aceite de ámbar' not in r['inv'] and r['ended']!='win')
    nollave=sum(1 for r in rs if r['ended']=='win' and 'Llave de Orsa' not in r['inv'])
    maxinv=max(len(r['inv']) for r in rs)
    pesc=sum(1 for r in rs if 'Pescado fresco' in r['inv'])
    print(f"{k:60s} atascadas(sin aceite) {stuck}/300 sin_aceite_no_gana {noacei} maxinv_final {maxinv}",e)
