import calib as C,sys
ARCH={'equil':dict(des=5,fue=5,agu=4,sue=5,w='espada',arm=1,sh=False),'des':dict(des=8,fue=3,agu=4,sue=5,w='daga',arm=1,sh=False),'fue':dict(des=3,fue=8,agu=4,sue=5,w='hacha',arm=1,sh=False)}
def show(tag=''):
    print(tag)
    for df in ['Normal']:
        for an,c in ARCH.items():
            row=[]
            for n in C.ENEM:
                p=C.run('pulso',c,n,4,df);t=C.run('tactico',c,n,4,df)
                row.append(f"{n[:4]} P{p[0]:3.0f}%/-{p[1]:2.0f}%PV T{t[0]:3.0f}%/-{t[1]:2.0f}%PV")
            print(f"{an:5s} "+' | '.join(row))
if __name__=='__main__':
    show('base')
