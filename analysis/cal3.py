import calib as C,cal2
E={'Carroñero':dict(sk=5,hp=10,dmg=4,arm=0,heavy=0),'Mastín':dict(sk=6,hp=14,dmg=5,arm=0,heavy=4),'Hollin':dict(sk=7,hp=15,dmg=6,arm=1,heavy=3)}
C.ENEM.clear();C.ENEM.update(E);C.TOFF=2
for df in ('Fácil','Normal','Difícil'):
    print(df)
    for an,c in cal2.ARCH.items():
        row=[]
        for n in E:
            p=C.run('pulso',c,n,4,df);t=C.run('tactico',c,n,4,df)
            row.append(f"{n[:4]} P{p[0]:3.0f}% T{t[0]:3.0f}%")
        print(f" {an:5s} "+' | '.join(row))
