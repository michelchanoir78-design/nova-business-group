import re,functools,threading,http.server
from pathlib import Path
from playwright.sync_api import sync_playwright
D=Path(__file__).parent.parent
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",8765),functools.partial(H,directory=str(D)))
threading.Thread(target=s.serve_forever,daemon=True).start()
for f in D.glob("*.html"):
    for u in re.findall(r'(?:href|src)="([^"#:]+)(?=["#])',f.read_text()): assert (D/u).exists(),(f.name,u)
print("liens OK")
B="http://127.0.0.1:8765/"
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    for w in (360,1280):
        pg=b.new_page(viewport={"width":w,"height":800}); pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.route(re.compile(r"fonts\.g"),lambda r:r.abort())
        for n in ("index","a-propos","services","realisations","devis","contact","404"):
            pg.goto(B+n+".html")
            o=pg.evaluate("document.documentElement.scrollWidth-innerWidth"); assert o<=0,(n,w,o)
            pg.add_style_tag(content=".js .reveal{opacity:1!important;transform:none!important}")
            pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); pg.wait_for_load_state("networkidle")
            if n in("index","services","realisations","devis"): pg.screenshot(path=f"/tmp/{n}-{w}.png",full_page=True)
        if w==360:
            pg.goto(B+"index.html"); pg.click(".burger"); assert pg.is_visible("#menu a"); print("menu mobile OK")
        pg.goto(B+"devis.html#digital"); assert "digitales" in pg.input_value("#service")
        pg.click("button[type=submit]"); assert pg.locator(".err:not(:empty)").count()==4
        pg.fill("#nom","Jean Test");pg.fill("#telephone","+243 810 000 000");pg.fill("#email","a@b.cd");pg.fill("#message","Je veux un site pour ma boutique.")
        pg.click("button[type=submit]"); assert pg.is_visible(".result"); assert pg.get_attribute(".result a","href").startswith("https://wa.me/243826521068?text=Demande")
        pg.goto(B+"realisations.html"); pg.click("[data-f=digital]"); assert pg.locator(".shot:visible").count()==2
        pg.click(".shot:visible >> nth=0"); pg.click("[data-next]"); assert "Boyokani" in pg.inner_text("#vt"); pg.keyboard.press("Escape")
        print(w,"formulaire + galerie OK")
    assert not errs,errs
s.shutdown()
