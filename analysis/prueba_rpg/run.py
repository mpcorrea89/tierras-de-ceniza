import json,sys
from playwright.sync_api import sync_playwright
BOT=open('/tmp/rpg/bot.js').read()
txt=open('/home/claude/metalibro/books/cenizas.txt',encoding='utf8').read()
def session(cfgs,N=1,fn=None,ui=False,patch=None,book_text=None):
    out=[]
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':800});errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file:///home/claude/metalibro/dist/MetaLibro_beta_cenizas_v2.html')
        pg.evaluate("t=>{localStorage.clear();setBook(parseBook(t));render();}",book_text or txt)
        if patch: pg.evaluate(patch)
        for cfg in cfgs:
            rs=[]
            for k in range(N):
                pg.evaluate("()=>{G=null;draft=newDraft();}")
                rs.append(pg.evaluate(BOT,cfg))
            out.append((cfg,rs))
        b.close()
    return out,errs
if __name__=='__main__':
    cfg=json.loads(sys.argv[1])
    o,e=session([cfg])
    r=o[0][1][0]
    print("\n".join(r["trace"][:140]));
    r.pop('trace');print(json.dumps(r,ensure_ascii=False));print(e)
