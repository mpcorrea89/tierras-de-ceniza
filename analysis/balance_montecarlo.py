import random
random.seed(3)
def d2():return random.randint(1,6)+random.randint(1,6)
def fight(php,dbonus,F,wd,wa,af,e,div=2):
    sk,hp,dmg=e
    while hp>0 and php>0:
        pa=d2()+dbonus+wa+af;ea=d2()+sk
        if pa>ea:hp-=wd+F//div
        elif ea>pa:php-=dmg
    return php
E={'Sombra':(5,9,3),'Carroñero':(5,8,2),'Mastín':(6,10,3),'Hollin':(7,12,3)}
B={'Equilibrado F4 D4 A4':(4,4,4,3,0,2),'Guerrero F6 D3 A5':(6,3,5,4,-1,2),'Ágil F2 D6 A4':(2,6,4,2,1,2),'Débil F1 D2 A3':(1,2,3,4,-1,2),'Mixto F3 D5 A4 (espada)':(3,5,4,3,0,2)}
N=3000
def run(title,dfun,adj=0):
    print(title)
    for n,(F,D,A,wd,wa,af) in B.items():
        hp=10+2*A
        print(f'  {n:26s}',' '.join(f"{k[:6]} {sum(fight(hp,dfun(D),F,wd,wa,af,(e[0]+adj,e[1],e[2]))>0 for _ in range(N))/N*100:3.0f}%" for k,e in E.items()))
run('ACTUAL: ataque = Destreza',lambda d:d)
run('A) ataque = Destreza/2 (redondeo arriba)',lambda d:(d+1)//2)
run('A+) ataque = Destreza/2 y enemigos -1 habilidad',lambda d:(d+1)//2,-1)
run('B) ataque = Destreza/2 + 1',lambda d:(d+1)//2+1)
print('--- con ajuste statHalf y Capa (armadura 1: daño enemigo -1, mín 1) ---')
def fight2(php,dbonus,F,wd,wa,af,e,arm,div=2):
    sk,hp,dmg=e
    while hp>0 and php>0:
        pa=d2()+dbonus+wa+af;ea=d2()+sk
        if pa>ea:hp-=wd+F//div
        elif ea>pa:php-=max(1,dmg-arm)
    return php
for arm in (0,1):
    print('armadura',arm)
    for n,(F,D,A,wd,wa,af) in B.items():
        hp=10+2*A
        print(f'  {n:26s}',' '.join(f"{k[:6]} {sum(fight2(hp,(D+1)//2+1,F,wd,wa,af,e,arm)>0 for _ in range(N))/N*100:3.0f}%" for k,e in E.items()))
