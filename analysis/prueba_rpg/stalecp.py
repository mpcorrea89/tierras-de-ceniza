from playwright.sync_api import sync_playwright
txt=open('/home/claude/metalibro/books/cenizas.txt',encoding='utf8').read()
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':800});pg.goto('file:///home/claude/metalibro/dist/MetaLibro_beta_cenizas_v2.html')
    r=pg.evaluate("""t=>{localStorage.clear();setBook(parseBook(t));
      newGame({name:'Veterano',stats:{fuerza:8,destreza:1,aguante:8,suerte:1},gender:'m',skill:'hacha',spells:['brasa','aliento','velo'],bond:'hijo'});
      G.inv.push({type:'food',name:'Cecina'});enterNode(31);
      const o={};o.cp_guardado=!!localStorage.getItem(bkey()+':cp');
      newGame({name:'Novato',stats:{fuerza:2,destreza:5,aguante:5,suerte:6},gender:'f',skill:'lanza',spells:['brasa','aliento','velo'],bond:'deudor'});
      enterNode(3);o.novato_cp_en_memoria=G.cp;
      loadAuto();o.tras_cargar={nombre:G.char.name,nodo:G.node,cp_stale:!!G.cp};
      G.hp=0;enterNode(62);o.muerto=G.ended;o.boton=document.body.innerText.includes('punto de control');
      toCheckpoint();o.restaurado={nombre:G.char.name,nodo:G.node,hp:G.hp,max:G.maxHp,skill:G.char.skill};
      return o;}""",txt)
    print(r)
