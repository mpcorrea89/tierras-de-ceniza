import itertools,sys
sys.path.insert(0,'tools/sim');import dano_bg as M
TG={'Fácil':(80,50),'Normal':(50,30),'Difícil':(30,15)}
com=[e for e in M.E if e!='Hollin']
def score(dn,kind,hpm,atk,n=500):
    M.TUNE[dn][kind]=[hpm,atk];res={}
    for md in ('pulso','tactico'):
        tot=0;k=0
        for hk in M.H:
            for ek in (com if kind=='c' else ['Hollin']):
                w=sum(M.fight(hk,ek,dn,md)[0] for _ in range(n));tot+=100*w/n;k+=1
        res[md]=tot/k
    return res
best={}
for dn in M.DIF:
    for kind,ti in (('c',0),('b',1)):
        t=TG[dn][ti];cands=[]
        for hpm in ([1.0,1.3,1.6,2.0,2.4] if kind=='c' else [1.2,1.4,1.6,1.8,2.0]):
            for atk in ([2,4,6,8] if kind=='c' else [-2,0,2,4]):
                r=score(dn,kind,hpm,atk,250);m=(r['pulso']+r['tactico'])/2
                pen=abs(m-t)+max(0,r['pulso']-r['tactico'])*.5
                cands.append((pen,hpm,atk,round(r['pulso']),round(r['tactico'])))
        cands.sort();best[(dn,kind)]=cands[0];print(dn,kind,cands[:3],flush=True)
