import base64,json,pathlib
R=pathlib.Path(__file__).resolve().parent.parent;b=lambda f:'data:image/webp;base64,'+base64.b64encode((R/'assets'/f).read_bytes()).decode()
s=(R/'motor/demos/libro3d.html').read_text('utf-8').replace('<script src="libro3d.js"></script>','<script>'+(R/'motor/demos/libro3d.js').read_text('utf-8')+'</script>')
for k,f in(('/*BG*/','omnibook/fondo.webp'),('/*TAPA*/','libro3d/tapa.webp'),('/*PAPEL*/','libro3d/papel.webp'),('/*TAPAR*/','libro3d/tapa_r.webp'),('/*PAPELR*/','libro3d/papel_r.webp')):s=s.replace(k,b(f))
s=s.replace('/*LETRA*/null',json.dumps(["data:font/woff2;base64," + base64.b64encode((R / "assets/letras" / f).read_bytes()).decode() for f in ("fondamento-latin-400-normal.woff2", "fondamento-latin-400-italic.woff2", "milonga-numeros.woff2")]));(R/'dist/libro3d.html').write_text(s,'utf-8');print(len(s)//1024,'KB')
