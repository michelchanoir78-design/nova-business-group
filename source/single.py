"""Assemble tout le site dans un seul fichier HTML (aucune décompression nécessaire)."""
import re,base64,json
from pathlib import Path
D=Path(__file__).parent.parent
names=["index","a-propos","services","realisations","devis","contact"]
def links(s): return re.sub(r'href="([a-z-]+)\.html(?:#([a-z]+))?"',lambda m:f'href="#{m[1]}'+(f'/{m[2]}' if m[2] else '')+'"',s)
mains={n:re.search(r'<main id="contenu">(.*)</main>',(D/f"{n}.html").read_text(),re.S)[1] for n in names}
html=(D/"index.html").read_text()
html=html.replace(re.search(r'<main id="contenu">.*</main>',html,re.S)[0],'<main id="contenu"></main>').replace(' aria-current="page"','')
html=links(html).replace('<link rel="stylesheet" href="style.css">',"<style>"+(D/"style.css").read_text()+"</style>")
js=(D/"app.js").read_text().replace("location.hash.slice(1)","location.hash.split('/')[1]")
data=json.dumps({n:links(m) for n,m in mains.items()}).replace("</","<\\/")
router=f'''const PAGES={data};
const route=()=>location.hash.slice(1).split("/");
let [page,part]=route(); if(!PAGES[page]) page="index";
document.getElementById("contenu").innerHTML=PAGES[page];
document.querySelector('#menu a[href="#'+page+'"]')?.setAttribute("aria-current","page");
addEventListener("hashchange",()=>{{ if(PAGES[route()[0]]) location.reload(); }});
history.scrollRestoration="manual";
addEventListener("load",()=>{{ const t=part&&document.getElementById(part); t?t.scrollIntoView():scrollTo(0,0); }});
'''
html=html.replace('<script src="app.js" defer></script>',f"<script>{router}</script>\n<script>{js}</script>")
html=re.sub(r'(src="|href=")img/([\w-]+)\.svg',lambda m:m[1]+"data:image/svg+xml;base64,"+base64.b64encode((D/"img"/f"{m[2]}.svg").read_bytes()).decode(),html)
# images citées à l'intérieur des contenus JSON
html=re.sub(r'(src=\\")img/([\w-]+)\.svg',lambda m:m[1]+"data:image/svg+xml;base64,"+base64.b64encode((D/"img"/f"{m[2]}.svg").read_bytes()).decode(),html)
assert "img/" not in html.replace("data:image/","") 
Path(__file__).with_name("Nova-Business-Group.html").write_text(html)
