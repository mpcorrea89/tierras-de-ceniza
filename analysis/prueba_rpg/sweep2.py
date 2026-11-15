import json,sys
sys.path.insert(0,'/tmp/rpg')
from run import session
from sim import summ
S=lambda f,d,a,s:dict(fuerza=f,destreza=d,aguante=a,suerte=s)
N=300
out={}
# 1) armas con stats Equilibrado, política P2
cfgs=[];keys=[]
for sk in ['espada','hacha','lanza','arco','maza','daga']:
    cfgs.append(dict(stats=S(4,4,5,5),skill=sk,spells=['brasa','aliento','velo'],route='B',buy=['capa','cecina'],orsa=False));keys.append(('arma '+sk,))
# 2) hechizos, tres builds, P2
bl={'Guerrero hacha':(S(6,3,5,4),'hacha'),'Ágil lanza':(S(2,7,5,4),'lanza'),'Equil espada':(S(4,4,5,5),'espada')}
sets={'brasa+aliento+velo':['brasa','aliento','velo'],'brasa+aliento+llama(inútil)':['brasa','aliento','llama'],'aliento+velo+voz (sin ataque)':['aliento','velo','voz'],'brasa+velo+llama (sin curar)':['brasa','velo','llama'],'llama+voz+ambar (nada útil)':['llama','voz','ambar'],'brasa+aliento+voz':['brasa','aliento','voz']}
for bn,(st,sk) in bl.items():
    for sn,sp in sets.items():
        cfgs.append(dict(stats=st,skill=sk,spells=sp,route='B',buy=['capa','cecina'],orsa=False));keys.append(('hechizos '+bn+' | '+sn,))
# 3) tienda, Equil espada sin orsa
for pn,b in {'nada':[],'capa':['capa'],'capa+cecina':['capa','cecina'],'poción+cecina':['pocion','cecina'],'poción+capa(13)':['pocion','capa'],'cecina+rumor':['cecina','rumor']}.items():
    for bn,(st,sk) in bl.items():
        cfgs.append(dict(stats=st,skill=sk,spells=['brasa','aliento','velo'],route='B',buy=b,orsa=False));keys.append(('tienda '+bn+' | '+pn,))
o,e=session(cfgs,N=N)
for k,(c,rs) in zip(keys,o):
    v=summ(rs);out[k[0]]=v
    print(f"{k[0]:75s} 1ª {v['win_first']*100:5.1f}% cp {v['win_cp']*100:5.1f}% gold_fin {v['gold_end']:.1f} ")
json.dump(out,open('/tmp/rpg/sweep2.json','w'),ensure_ascii=False)
print(e)
