#!/usr/bin/env python3
"""Génère le site statique dans dist/ : composants partagés + contenus + illustrations SVG."""
import shutil, random
from pathlib import Path
ROOT=Path(__file__).parent; DIST=ROOT.parent; IMG=DIST/"img"
IMG.mkdir(parents=True,exist_ok=True)

# ---------- Illustrations originales ----------
INK,INK2,TEAL,GOLD,PALE,WHITE="#0a272c","#12464a","#14706a","#e8a92c","#dcebe8","#ffffff"
def svg(name,body,w=800,h=600):
    (IMG/f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">{body}</svg>')
def R(x,y,w,h,f,r=0,o=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" opacity="{o}"/>'
def C(x,y,r,f,o=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" opacity="{o}"/>'
def P(d,f="none",s="none",sw=0): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'

def skyline():
    rnd=random.Random(7)
    b=('<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a272c"/><stop offset=".65" stop-color="#1d6663"/><stop offset="1" stop-color="#e8a92c"/></linearGradient></defs>'
       +'<rect width="1600" height="900" fill="url(#s)"/>'+C(1180,560,120,"#ffd575",.95))
    for color,base,lo,hi,lit in (("#1a5555",660,80,250,0),("#0d3438",700,110,380,1)):
        x=0
        while x<1600:
            w=rnd.randint(55,120); h=rnd.randint(lo,hi); 
            if 1100<x<1250: h=min(h,150)
            b+=R(x,base-h,w,h,color,3)
            if lit:
                for yy in range(base-h+18,base-15,26):
                    for xx in range(x+12,x+w-14,22):
                        if rnd.random()<.28: b+=R(xx,yy,9,12,"#ffd575",1,.8)
            x+=w+rnd.randint(4,18)
    b+=R(0,700,1600,200,"#0b3b40")
    for i in range(70):
        y=rnd.randint(715,880); x=rnd.randint(1000,1340) if i<35 else rnd.randint(0,1560)
        b+=R(x,y,rnd.randint(20,90),3,"#ffd575" if i<35 else "#5ea39c",2,.55)
    b+=P("M330 790 q110 26 240 0 l-20 -6 h-190z",INK)+P("M450 784 l6 -52 10 4 -8 48",INK)+C(461,724,9,INK)
    svg("hero",b,1600,900)

def person(x,y,shirt,skin="#7a4a2e",s=1):
    return f'<g transform="translate({x} {y}) scale({s})">'+P("M-62 150 Q-62 38 0 38 Q62 38 62 150z",shirt)+R(-13,18,26,30,skin,8)+C(0,-8,34,skin)+P("M-35 -10 Q-38 -52 0 -48 Q38 -52 35 -10 Q20 -32 0 -30 Q-22 -32 -35 -10z","#1c1411")+'</g>'
def room(wall): return R(0,0,800,600,wall)+R(470,60,270,240,WHITE,10)+R(482,72,246,216,"#a9d3d0",4)+R(602,72,8,216,WHITE)+R(482,176,246,8,WHITE)+P("M482 288 V240 h40 v-50 h50 v70 h60 v-40 h40 v30 h56 v38z","#6aa7a2")
def plant(x,y): return R(x-24,y,48,62,GOLD,8)+"".join(f'<ellipse cx="{x+dx}" cy="{y+dy}" rx="17" ry="44" fill="{TEAL}" transform="rotate({a} {x+dx} {y+dy})"/>' for dx,dy,a in ((-24,-30,-35),(0,-48,0),(24,-30,35)))
def desk(): return R(60,410,680,26,"#8a5a3b",8)+R(100,436,22,164,INK)+R(678,436,22,164,INK)
def laptop(x,y): return R(x,y,150,98,INK,10)+R(x+10,y+10,130,76,PALE,4)+R(x+22,y+52,16,26,TEAL)+R(x+48,y+36,16,42,GOLD)+R(x+74,y+24,16,54,TEAL)+R(x-18,y+98,186,12,"#3d5a5e",6)

def scenes():
    svg("about",room("#e4efec")+person(250,270,TEAL,s=1.15)+person(440,285,GOLD,"#94603c")+person(610,290,INK2,"#6a3f27")+desk()+laptop(325,300)+plant(690,348))
    svg("conseil",room("#efe9dc")+person(230,280,INK2,s=1.15)+person(560,285,TEAL,"#94603c",1.1)+desk()+R(330,372,140,40,WHITE,4)+R(345,385,90,5,TEAL)+R(345,397,60,5,GOLD)+plant(700,348))
    svg("admin",room("#e2ecee")+person(300,268,GOLD,s=1.15)+desk()+laptop(225,300)+"".join(R(500,380-i*26,150,22,c,4) for i,c in enumerate((TEAL,INK,GOLD,WHITE,TEAL)))+plant(120,348))
    svg("communication",R(0,0,800,600,"#f3e7cc")+R(70,70,250,340,TEAL,12)+C(195,200,75,GOLD)+R(105,310,180,16,WHITE,6)+R(105,342,130,10,PALE,4)+R(345,110,200,150,WHITE,12)+P("M370 235 l50 -70 35 45 28 -28 42 53z",INK2)+C(495,150,16,GOLD)+R(345,285,200,125,INK,12)+"".join(C(385+i*40,348,17,c) for i,c in enumerate((GOLD,TEAL,PALE,"#d9674a")))+person(660,270,INK2,"#8a5535",1.1)+desk()+laptop(240,300))
    svg("digital",R(0,0,800,600,INK)+R(130,70,540,340,"#04161a",18)+R(146,86,508,308,PALE,8)+R(146,86,508,44,WHITE,8)+"".join(C(172+i*22,108,6,c) for i,c in enumerate(("#d9674a",GOLD,TEAL)))+R(170,154,160,220,WHITE,10)+"".join(R(188,176+i*32,124,12,PALE,6) for i in range(6))+R(348,154,282,100,TEAL,10)+R(372,180,140,14,WHITE,7)+R(372,210,90,24,GOLD,12)+"".join(R(348+i*97,270,88,104,WHITE,10)+C(392+i*97,308,18,GOLD)+R(366+i*97,340,52,8,PALE,4) for i in range(3))+R(360,410,80,60,"#3d5a5e")+R(280,468,240,16,"#3d5a5e",8)+person(690,420,GOLD,s=1.2))
    # Réalisations : maquettes de livrables fictifs
    def site(n,a,b,bg): svg(n,R(0,0,800,600,bg)+R(90,80,620,440,WHITE,16)+R(90,80,620,50,"#eef2f1",16)+C(120,105,7,a)+R(120,160,270,26,INK,6)+R(120,200,220,12,"#9bb3b0",6)+R(120,240,130,40,a,20)+R(430,150,250,170,b,12)+C(620,200,32,GOLD)+P("M430 320 l80 -100 70 80 40 -40 60 60z",INK2)+"".join(R(120+i*195,360,170,120,"#eef2f1",10)+R(140+i*195,384,44,44,a if i%2==0 else b,10)+R(140+i*195,446,110,10,"#9bb3b0",5) for i in range(3)))
    site("p1",TEAL,"#9fd0c9","#0f3a40"); site("p5",GOLD,"#f1dca9","#14706a")
    svg("p2",R(0,0,800,600,"#f3e7cc")+R(110,110,330,200,INK,14)+P("M175 170 l13 30 30 13 -30 13 -13 30 -13 -30 -30 -13 30 -13z",GOLD)+R(240,196,150,18,WHITE,6)+R(240,228,100,10,"#8fb3b0",5)+R(180,330,330,200,WHITE,14)+R(215,375,160,16,INK,6)+R(215,410,220,10,"#9bb3b0",5)+R(215,434,180,10,"#9bb3b0",5)+R(540,90,160,420,TEAL,14)+C(620,200,48,GOLD)+R(570,290,100,14,WHITE,6)+R(570,320,70,10,PALE,5))
    svg("p3",R(0,0,800,600,"#dcebe8")+R(150,60,500,480,WHITE,12)+R(190,100,220,24,INK,6)+"".join(R(190+i*75,300-h,48,h,TEAL if i!=4 else GOLD,6) for i,h in enumerate((60,95,80,130,160,135)))+R(190,310,430,4,INK)+"".join(R(190,345+i*38,420,3,PALE)+R(190,358+i*38,200-i*20,10,"#9bb3b0",5)+R(540,358+i*38,70,10,INK2,5) for i in range(4)))
    svg("p4",R(0,0,800,600,INK2)+R(120,100,260,400,WHITE,12)+R(120,100,260,190,GOLD,12)+C(250,195,55,INK)+R(150,320,200,20,INK,6)+R(150,356,150,10,"#9bb3b0",5)+R(420,100,260,190,PALE,12)+person(550,160,TEAL,s=.85)+R(420,310,260,190,"#d9674a",12)+R(455,350,190,22,WHITE,8)+R(455,390,120,12,WHITE,6,.7)+R(455,430,110,36,INK,18))
    svg("p6",R(0,0,800,600,"#e9efee")+"".join(R(x,y,200,230,c,8)+R(x+24,y+30,100,14,WHITE,6,.85)+R(x+24,y+60,150,8,WHITE,4,.5) for x,y,c in ((90,60,TEAL),(300,60,INK),(510,60,GOLD),(90,310,INK2),(300,310,"#d9674a"),(510,310,TEAL))))
skyline(); scenes()

MARK='<svg width="38" height="38" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#0a272c"/><path d="M20 6l3.6 10.4L34 20l-10.4 3.6L20 34l-3.6-10.4L6 20l10.4-3.6z" fill="#e8a92c"/></svg>'
(IMG/"favicon.svg").write_text(MARK.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '))

# ---------- Contenus (tous fictifs) ----------
SERVICES=[
("conseil","Conseil et création d’entreprise","De l’idée au dossier prêt à déposer, avec un plan d’action clair.",
 "Nous aidons les porteurs de projet et les PME à structurer leur activité : étude du besoin, plan d’affaires et préparation des formalités.",
 ["Un interlocuteur unique pour tout le dossier","Des documents rédigés clairement","Un calendrier réaliste dès le départ"],
 [("Écoute","Entretien sur votre projet et vos contraintes."),("Diagnostic","Analyse du marché et des démarches."),("Préparation","Rédaction du plan et des pièces."),("Suivi","Accompagnement jusqu’au lancement.")]),
("admin","Gestion administrative et comptable","Vos documents classés, vos comptes suivis, votre temps libéré.",
 "Saisie, classement, rapports et suivi des dépenses pour les commerces, associations et bureaux qui veulent y voir clair chaque mois.",
 ["Un rapport mensuel lisible","Des pièces retrouvables en quelques minutes","Une charge de travail allégée pour l’équipe"],
 [("Inventaire","Collecte de vos documents."),("Organisation","Mise en place du classement."),("Traitement","Saisie et contrôle réguliers."),("Restitution","Rapport et recommandations.")]),
("communication","Communication et identité visuelle","Une image cohérente, du logo à l’affiche.",
 "Logo, cartes de visite, affiches, dépliants et contenus pour les réseaux sociaux, avec une charte simple à réutiliser.",
 ["Une identité reconnaissable","Des fichiers prêts pour l’impression","Des modèles que votre équipe peut réutiliser"],
 [("Brief","Votre public, votre ton, vos envies."),("Pistes","Deux directions visuelles."),("Ajustements","Vos retours intégrés."),("Livraison","Fichiers et guide d’usage.")]),
("digital","Solutions informatiques et digitales","Sites web et outils de gestion adaptés à votre quotidien.",
 "Sites vitrines, outils de suivi, installation de postes et formation de vos collaborateurs.",
 ["Des sites lisibles sur téléphone","Une prise en main accompagnée","Une solution dimensionnée selon le besoin"],
 [("Besoin","Vos usages et priorités."),("Maquette","Validation avant développement."),("Réalisation","Construction et essais."),("Formation","Mise en route et assistance.")])]
PROJECTS=[
("p1","digital","Site web","Boutique Mbote Market","Site vitrine d’un commerce de quartier.","Projet fictif : catalogue de produits, horaires et commande par message pour un commerce imaginaire."),
("p2","communication","Identité visuelle","Atelier Lisanga","Logo et papeterie d’un atelier de couture.","Projet fictif : logo, cartes de visite et supports d’accueil déclinés dans une même palette."),
("p3","admin","Gestion","Coopérative Elikya","Tableaux de suivi mensuels.","Projet fictif : modèle de rapport des recettes et dépenses pour une coopérative imaginaire."),
("p4","communication","Campagne","Festival Nzela","Affiches et visuels d’un événement culturel.","Projet fictif : série d’affiches et de publications pour annoncer un festival inventé."),
("p5","digital","Site web","Cabinet Boyokani","Présentation en ligne d’un cabinet de conseil.","Projet fictif : pages de services, équipe et demande de rendez-vous."),
("p6","conseil","Accompagnement","Jeunes entrepreneurs","Kit de lancement pour porteurs de projets.","Projet fictif : livrets de formation et fiches pratiques pour un programme imaginaire.")]

NAV=[("index","Accueil"),("a-propos","À propos"),("services","Services"),("realisations","Réalisations"),("contact","Contact")]
WA_HELLO="Bonjour NOVA BUSINESS GROUP, je souhaite des renseignements sur vos services."

def layout(slug,title,desc,main):
    links="".join(f'<li><a href="{s}.html"{" aria-current=\"page\"" if s==slug else ""}>{n}</a></li>' for s,n in NAV)
    brand=f'<a class="brand" href="index.html">{MARK}<span>NOVA<small>BUSINESS GROUP</small></span></a>'
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:locale" content="fr_CD">
<meta name="theme-color" content="#0a272c">
<link rel="icon" href="img/favicon.svg">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Sora:wght@600;700&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<p class="demo">Démo : entreprise, adresse, e-mail, projets et avis fictifs. Numéro de contact réel.</p>
<header><div class="wrap nav">{brand}
<nav aria-label="Navigation principale"><button class="burger" aria-expanded="false" aria-controls="menu">Menu</button><ul id="menu">{links}<li><a class="btn" href="devis.html">Demander un devis</a></li></ul></nav></div></header>
<main id="contenu">{main}</main>
<footer><div class="wrap"><div class="cols">
<div>{brand}<p>Services aux entreprises et solutions professionnelles à Kinshasa.</p></div>
<div><h3>Navigation</h3><ul>{"".join(f'<li><a href="{s}.html">{n}</a></li>' for s,n in NAV)}<li><a href="devis.html">Devis</a></li></ul></div>
<div><h3>Services</h3><ul>{"".join(f'<li><a href="services.html#{s[0]}">{s[1]}</a></li>' for s in SERVICES)}</ul></div>
<div><h3>Contact</h3><ul><li>Avenue de la Démonstration, Gombe, Kinshasa (fictive)</li><li>+243 826 521 068</li><li>contact@nova-business.example (fictif)</li><li><a data-wa="{WA_HELLO}" href="https://wa.me/">WhatsApp</a></li></ul></div></div>
<p class="legal">© 2026 NOVA BUSINESS GROUP. Entreprise fictive créée à titre d’échantillon de site web.</p></div></footer>
<a class="btn float" data-wa="{WA_HELLO}" href="https://wa.me/">WhatsApp</a>
<script src="app.js" defer></script>
</body>
</html>'''

def head(t,p): return f'<div class="page-head"><div class="wrap"><h1>{t}</h1><p>{p}</p></div></div>'
def title(t,p=""): return f'<div class="head"><h2>{t}</h2>{f"<p class=lead>{p}</p>" if p else ""}</div>'
def pic(n,alt,w=800,h=600,lazy=True): return f'<img src="img/{n}.svg" alt="{alt}" width="{w}" height="{h}"{" loading=\"lazy\"" if lazy else ""}>'
CTA='<section class="cta"><div class="wrap"><div><h2>Un projet à faire avancer ?</h2><p>Décrivez votre besoin en quelques lignes.</p></div><div class="row"><a class="btn dark" href="devis.html">Demander un devis</a><a class="btn ghost" href="contact.html">Prendre rendez-vous</a></div></div></section>'
def scards(): return "".join(f'<a class="card" href="services.html#{s}">{pic(s,"")}<div><h3>{n}</h3><p>{short}</p></div></a>' for s,n,short,*_ in SERVICES)
def pcard(p,button=False):
    k,cat,lab,n,short,long=p
    inner=f'{pic(k,"Illustration du projet fictif "+n)}<div><span class="tag">{lab} · Démo</span><h3>{n}</h3><p>{short}</p></div>'
    return f'<button type="button" class="card shot" data-cat="{cat}" data-long="{long}">{inner}</button>' if button else f'<a class="card" href="realisations.html">{inner}</a>'

pages={}
pages["index"]=("NOVA BUSINESS GROUP | Services aux entreprises à Kinshasa","Conseil, gestion, communication et solutions digitales pour les particuliers et organisations à Kinshasa. Site de démonstration.",
f'''<div class="hero">{pic("hero","",1600,900,False)}<div class="wrap"><h1>Faites grandir votre activité à Kinshasa</h1><p>Conseil, gestion, communication et outils digitaux : une seule équipe pour les particuliers et les organisations.</p><div class="row"><a class="btn" href="devis.html">Demander un devis</a><a class="btn ghost" href="services.html">Voir nos services</a></div></div></div>
<section class="white"><div class="wrap split"><div><h2>Un partenaire proche de vos réalités</h2><p class="lead">NOVA BUSINESS GROUP accompagne commerçants, associations, PME et particuliers. Nous expliquons chaque étape, fixons le périmètre par écrit et restons joignables.</p><p style="margin-top:24px"><a class="btn dark" href="a-propos.html">Découvrir l’entreprise</a></p></div>{pic("about","Illustration d’une équipe en réunion")}</div></section>
<section><div class="wrap">{title("Nos services","Quatre domaines pour couvrir les besoins courants d’une structure.")}<div class="grid g4">{scards()}</div></div></section>
<section class="ink"><div class="wrap">{title("Pourquoi nous choisir")}<div class="points">
<div><h3>Devis écrit</h3><p>Le périmètre, le prix et le délai sont posés avant de commencer.</p></div>
<div><h3>Interlocuteur unique</h3><p>Une même personne suit votre demande du début à la fin.</p></div>
<div><h3>Langage clair</h3><p>Des explications sans jargon et des documents faciles à relire.</p></div>
<div><h3>Suivi après livraison</h3><p>Nous restons disponibles pour les ajustements et la prise en main.</p></div></div></div></section>
<section class="white"><div class="wrap">{title("Quelques réalisations","Projets de démonstration, sans clients réels.")}<div class="grid g3">{"".join(pcard(p) for p in PROJECTS[:3])}</div></div></section>
<section><div class="wrap">{title("Témoignages","Avis inventés pour montrer l’emplacement des retours clients.")}<div class="grid g3">
'''+"".join(f'<figure class="quote"><span class="tag">Témoignage fictif</span><p>« {q} »</p><figcaption>{a}</figcaption></figure>' for q,a in (("Le devis était clair et nous savions à quoi nous attendre.","Client de démonstration, commerce"),("Nos documents sont enfin rangés et faciles à retrouver.","Cliente de démonstration, association"),("Notre nouvelle identité est cohérente sur tous les supports.","Client de démonstration, atelier")))+f'''</div></div></section>{CTA}''')

pages["a-propos"]=("À propos | NOVA BUSINESS GROUP","Histoire, mission, vision et valeurs de NOVA BUSINESS GROUP, entreprise fictive de Kinshasa.",
head("À propos de NOVA","Une histoire inventée pour illustrer la présentation d’une entreprise.")+f'''
<section class="white"><div class="wrap split">{pic("about","Illustration d’une équipe en réunion")}<div><h2>Notre histoire</h2><p class="lead">En 2019, dans ce récit fictif, trois professionnels de Kinshasa constatent que de petites structures perdent du temps à chercher un prestataire pour chaque tâche.</p><p class="lead">Ils créent NOVA BUSINESS GROUP pour réunir conseil, administration, communication et informatique sous un même toit.</p></div></div></section>
<section><div class="wrap grid"><div class="card"><div><h2>Notre mission</h2><p>Donner aux particuliers et aux organisations des services fiables, expliqués simplement et livrés dans les délais convenus.</p></div></div><div class="card"><div><h2>Notre vision</h2><p>Devenir un partenaire de référence pour les entreprises congolaises qui veulent s’organiser et grandir.</p></div></div></div></section>
<section class="ink"><div class="wrap">{title("Nos valeurs")}<div class="points"><div><h3>Rigueur</h3><p>Nous vérifions avant de livrer.</p></div><div><h3>Transparence</h3><p>Pas de frais découverts en cours de route.</p></div><div><h3>Respect</h3><p>Chaque client reçoit la même attention.</p></div><div><h3>Utilité</h3><p>Nous proposons ce qui sert réellement votre activité.</p></div></div></div></section>
<section class="white"><div class="wrap">{title("Notre engagement envers vous")}<ul class="check"><li>Répondre à chaque demande sous deux jours ouvrables</li><li>Remettre un devis détaillé avant tout travail</li><li>Signaler rapidement tout changement de délai</li><li>Traiter vos informations avec discrétion</li></ul></div></section>{CTA}''')

body=head("Nos services","Chaque prestation avec ses avantages et son déroulement.")
for i,(s,n,short,desc,adv,steps) in enumerate(SERVICES):
    img=pic(s,f"Illustration : {n}")
    txt=(f'<div><h2>{n}</h2><p class="lead">{desc}</p><ul class="check">'+"".join(f"<li>{a}</li>" for a in adv)+f'</ul><div class="row"><a class="btn dark" href="devis.html#{s}">Demander un devis</a><a class="btn ghost" data-wa="Bonjour NOVA, je souhaite des renseignements sur : {n}." href="https://wa.me/">Demander des renseignements</a></div></div>')
    body+=f'<section id="{s}" class="{"white" if i%2==0 else ""}"><div class="wrap"><div class="split">{img+txt if i%2==0 else txt+img}</div><ol class="steps">'+"".join(f"<li><b>{a}</b>{b}</li>" for a,b in steps)+'</ol></div></section>'
pages["services"]=("Nos services | NOVA BUSINESS GROUP","Conseil, gestion administrative, communication visuelle et solutions informatiques à Kinshasa.",body+CTA)

filters="".join(f'<button type="button" data-f="{f}" aria-pressed="{"true" if f=="all" else "false"}">{n}</button>' for f,n in (("all","Tout"),("digital","Digital"),("communication","Communication"),("admin","Gestion"),("conseil","Conseil")))
pages["realisations"]=("Nos réalisations | NOVA BUSINESS GROUP","Galerie de projets de démonstration : sites web, identités visuelles, gestion et accompagnement.",
head("Nos réalisations","Tous ces projets sont fictifs et servent à montrer la présentation d’un portfolio.")+f'''<section><div class="wrap"><div class="filters" role="group" aria-label="Filtrer par catégorie">{filters}</div><div class="grid g3">{"".join(pcard(p,True) for p in PROJECTS)}</div></div></section>
<dialog id="viewer" aria-labelledby="vt"><img src="img/p1.svg" alt=""><div class="body"><span class="tag"></span><h2 id="vt">Projet</h2><p></p><div class="row"><button class="btn ghost" data-prev type="button">Précédent</button><button class="btn ghost" data-next type="button">Suivant</button><button class="btn dark" data-close type="button">Fermer</button></div></div></dialog>{CTA}''')

def field(i,label,control,full=False): return f'<div class="field{" full" if full else ""}"><label for="{i}">{label}</label>{control}<span class="err" id="{i}-err" aria-live="polite"></span></div>'
def inp(i,label,type="text",auto="off",mx=80): return field(i,label,f'<input id="{i}" name="{i}" type="{type}" autocomplete="{auto}" maxlength="{mx}" aria-describedby="{i}-err">')
def form(kind,extra):
    return (f'<form data-kind="{kind}" novalidate>'+inp("nom","Nom complet",auto="name")+inp("telephone","Téléphone","tel","tel",25)+inp("email","E-mail","email","email",100)+extra+
     field("message","Description du besoin",'<textarea id="message" name="message" maxlength="1000" aria-describedby="message-err"></textarea>',True)+
     '<div class="full"><button class="btn dark" type="submit">Préparer mon message</button><p class="note" style="margin-top:10px">Aucune donnée n’est enregistrée par ce site. Vous envoyez vous-même le message par WhatsApp.</p></div>'
     '<div class="result full" role="status" hidden><strong>Message prêt, pas encore envoyé.</strong><pre></pre><div class="row"><a class="btn" target="_blank" rel="noopener" href="https://wa.me/">Ouvrir WhatsApp</a><button type="button" class="btn ghost" data-copy>Copier le message</button></div></div>'
     '<noscript class="full">Activez JavaScript pour utiliser ce formulaire.</noscript></form>')
opts='<option value="">Choisir un service</option>'+"".join(f'<option data-slug="{s[0]}">{s[1]}</option>' for s in SERVICES)+'<option data-slug="autre">Autre demande</option>'
pages["devis"]=("Demande de devis | NOVA BUSINESS GROUP","Préparez votre demande de devis et envoyez-la par WhatsApp.",
head("Demande de devis","Remplissez les champs, vérifiez le message, puis envoyez-le.")+'<section><div class="wrap" style="max-width:860px">'+form("Demande de devis",field("service","Service recherché",f'<select id="service" name="service" aria-describedby="service-err">{opts}</select>'))+'</div></section>')
pages["contact"]=("Contact | NOVA BUSINESS GROUP","Coordonnées, WhatsApp, e-mail et demande de rendez-vous à Kinshasa.",
head("Contactez-nous","Une question ou un rendez-vous ? Écrivez-nous.")+f'''<section><div class="wrap split" style="align-items:start"><div class="info">
<div><b>Adresse (fictive)</b>Avenue de la Démonstration, commune de la Gombe, Kinshasa, RDC</div><div><b>Téléphone et WhatsApp (contact réel de la démo)</b>+243 826 521 068</div><div><b>E-mail (fictif)</b>contact@nova-business.example</div><div><b>Horaires (fictifs)</b>Lundi au vendredi, 8 h à 17 h. Samedi, 9 h à 13 h.</div>
<div class="row"><a class="btn dark" data-wa="Bonjour NOVA, je souhaite prendre rendez-vous." href="https://wa.me/">Prendre rendez-vous sur WhatsApp</a><a class="btn ghost" target="_blank" rel="noopener" href="https://www.openstreetmap.org/search?query=Gombe%2C%20Kinshasa">Voir la Gombe sur la carte</a></div></div>
{form("Contact / rendez-vous",field("date","Date souhaitée (facultatif)",'<input id="date" name="date" type="date">'))}</div></section>''')

for slug,(t,d,m) in pages.items(): (DIST/f"{slug}.html").write_text(layout(slug,t,d,m))
(DIST/"404.html").write_text(layout("404","Page introuvable | NOVA BUSINESS GROUP","Cette page n’existe pas.",head("Page introuvable","L’adresse demandée n’existe pas.")+'<section><div class="wrap"><a class="btn dark" href="index.html">Retour à l’accueil</a></div></section>'))
for f in ("style.css","app.js"): shutil.copy(ROOT/"src"/f,DIST/f)
(DIST/"robots.txt").write_text("User-agent: *\nDisallow: /\n")
print("OK",len(list(DIST.glob("*.html"))),"pages")
