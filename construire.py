#!/usr/bin/env python3
"""Construit le site dans public/. Aucune dépendance : python3 construire.py"""
import json, shutil, datetime, sys
from html import escape as e
from pathlib import Path
R = Path(__file__).parent; P = R/"public"
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
DOM = {"qualite":"Qualité","hygiene":"Hygiène","securite":"Sécurité","sante-au-travail":"Santé au travail"}
def lire(p, d=None):
    f = R/p
    return json.loads(f.read_text("utf-8")) if f.exists() else d
S = lire("site.json"); F = lire("contenu/fiches.json"); SRC = lire("sources/sources.json"); CIT = lire("newsletter/citation.json")
ANC = lire("ancrages/ancrages.json", []); EX = {a["fiche"]:a for a in ANC}
VERIF = "30 décembre 2026"
auj = datetime.date.today()
def jour(d):
    d = datetime.date.fromisoformat(d); return f"{'1er' if d.day==1 else d.day} {MOIS[d.month-1]} {d.year}"
def lien(u, t):
    if not str(u).startswith(("https://","http://")): sys.exit(f"Adresse refusée : {u}")
    return f'<a href="{e(u)}">{e(t)}</a>'
NAV = [("bonnes-pratiques.html","Bonnes pratiques"),("sources.html","Sources"),("newsletter.html","Newsletter"),("a-propos.html","À propos")]
def page(nom, titre, desc, corps):
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u==nom else ""}>{t}</a>' for u,t in NAV)
    t = S["nom"] if nom=="index.html" else f'{titre} | {S["nom"]}'
    robots = "" if S["editeur"] and S["contact"] else '<meta name="robots" content="noindex">'
    (P/nom).write_text(f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(desc)}">{robots}
<link rel="icon" href="icone.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css"></head>
<body><a class="saut" href="#contenu">Aller au contenu</a>
<header><div class="l"><a class="nom" href="index.html">{e(S["nom"])}</a><nav aria-label="Principale">{nav}</nav></div></header>
<main class="l" id="contenu">{corps}</main>
<footer><div class="l"><span>{e(S["accroche"])}</span><a href="a-propos.html#mentions">Mentions légales</a></div></footer>
</body></html>''', "utf-8")
shutil.rmtree(P, ignore_errors=True); P.mkdir()
for f in (R/"theme").iterdir(): shutil.copy(f, P)
(P/"icone.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#ffc21a"/><path d="M9 17l5 5 10-12" fill="none" stroke="#14213a" stroke-width="4"/></svg>')
par = {d:[f for f in F if f["domaine"]==d] for d in DOM}

TYPES = {"règle de base":"Rappel de la règle","rex réel":"Retour d'expérience réel","cas fictif":"Cas fictif"}
def genre(a): return TYPES[a["type"].lower()]
def exemple(a): return f'<h3>{e(a["titre"])}</h3><p>{e(a["texte"])}</p><p class="retenir">{e(a["retenir"])}</p><p class="note">{genre(a)}. Source : {lien(a["url"],a["source"])}</p>'
anc = ""
if ANC: anc = '<section id="ancrages"><h2>Cinq ancrages sécurité</h2><p class="chapo">Un exemple à partager avec son équipe pour chacun.</p><div class="ancrages">'+"".join(f'<article><div class="nomanc"><a href="{a["fiche"]}.html">{e(a["ancrage"])}</a></div><div>{exemple(a)}</div></article>' for a in ANC)+'</div></section>'

# Accueil
u = next(f for f in F if auj.month in f["mois"])
gestes = "".join(f"<li>{e(x)}</li>" for x in u["pratiques"][:3])
doms = "".join(f'<div class="{d}"><h3>{n}</h3><ul>'+"".join(f'<li><a href="{f["id"]}.html">{e(f["titre"])}</a></li>' for f in par[d])+'</ul></div>' for d,n in DOM.items())
cit = ""
if CIT and CIT.get("texte") and CIT.get("relu") is True:
    qui = ", ".join(e(CIT[k]) for k in ("auteur",) if CIT.get(k))
    ou = lien(CIT["url"], CIT.get("source") or CIT["url"]) if CIT.get("url") else e(CIT.get("source") or "")
    cit = f'<section><h2>Citation du {jour(CIT["date"])}</h2><blockquote style="margin-top:1rem"><p>« {e(CIT["texte"])} »</p><footer>{", ".join(x for x in (qui,ou) if x)}</footer></blockquote></section>'
page("index.html","", "Bonnes pratiques et sources officielles en qualité, hygiène, sécurité et santé au travail.", f'''
<p class="intro">Des bonnes pratiques courtes en qualité, hygiène, sécurité et santé au travail, avec la source officielle derrière chaque règle.</p>
<div class="panneau {u["domaine"]}"><div><h1>{e(u["titre"])}</h1><p>{e(u["resume"])}</p><a class="btn" href="{u["id"]}.html">Lire la fiche de {MOIS[auj.month-1]}</a></div><ul>{gestes}</ul></div>
{anc}
{cit}
<section><h2>Bonnes pratiques par thème</h2><div class="domaines">{doms}</div></section>
<section class="reperes"><h2>Délais et seuils à connaître</h2><dl>
<div><dt>48 h</dt><dd>pour <a href="analyser-un-accident.html">déclarer un accident du travail</a>, hors dimanche et jours fériés</dd></div>
<div><dt>12 h</dt><dd>pour informer l'inspection du travail après un <a href="analyser-un-accident.html">accident mortel</a></dd></div>
<div><dt>40 ans</dt><dd>de conservation pour chaque version du <a href="document-unique.html">document unique</a></dd></div>
<div><dt>3 litres</dt><dd>d'eau par personne et par jour, au minimum, <a href="fortes-chaleurs.html">par forte chaleur</a> sans eau courante</dd></div></dl></section>
<section class="duo"><div><h2>Sources suivies</h2><p>La liste des sites officiels et spécialisés sur lesquels s'appuie cette veille.</p><p><a href="sources.html">Voir les sources</a></p></div>
<div><h2>Newsletter</h2><p>Un message par jour avec l'essentiel de l'actualité et une citation tirée des nouvelles du jour.</p><p><a href="newsletter.html">En savoir plus</a></p></div></section>''')

# Fiches
for f in F:
    cas = '<section class="cas"><h2>Un exemple à partager</h2>'+exemple(EX[f["id"]])+'</section>' if f["id"] in EX else ''
    if f["domaine"] not in DOM: sys.exit("Domaine inconnu : "+f["domaine"])
    b = "ol" if f.get("ordre") else "ul"
    page(f["id"]+".html", f["titre"], f["resume"], f'''
<div class="tete {f["domaine"]}"><p class="dom"><a href="bonnes-pratiques.html#{f["domaine"]}">{DOM[f["domaine"]]}</a></p><h1>{e(f["titre"])}</h1><p>{e(f["resume"])}</p></div>
<div class="fiche"><div><h2>{"Les étapes" if f.get("ordre") else "Bonnes pratiques"}</h2><{b} class="gestes">{"".join(f"<li>{e(x)}</li>" for x in f["pratiques"])}</{b}></div>
<aside class="texte"><h2>Règles et repères</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in f["texte"])}</ul></aside></div>
{cas}
<section><h2>Sources</h2><ul class="refs">{"".join(f"<li>{lien(x[1],x[0])}</li>" for x in f["refs"])}</ul><p class="note">Sources consultées le {f.get("verifie",VERIF)}. Cette fiche informe et ne remplace pas le texte officiel ni l'avis d'un préventeur.</p></section>''')
page("bonnes-pratiques.html","Bonnes pratiques","Toutes les fiches de bonnes pratiques, par thème.",
 '<h1>Bonnes pratiques</h1>'+"".join(f'<div class="groupe {d}" id="{d}"><h2>{n}</h2><div class="cartes">'+"".join(f'<article><h3><a href="{f["id"]}.html">{e(f["titre"])}</a></h3><p>{e(f["resume"])}</p></article>' for f in par[d])+'</div></div>' for d,n in DOM.items()))

# Sources
if SRC and SRC.get("sources"):
    DS = {**DOM, "environnement":"Environnement"}; g = {}
    for s in SRC["sources"]: g.setdefault((s.get("domaines") or ["autre"])[0], []).append(s)
    c = f'<p class="intro" style="margin-top:1rem">Liste mise à jour le {jour(SRC["maj"])}.</p>' if SRC.get("maj") else ""
    for d in [*DS, *[k for k in g if k not in DS]]:
        if d not in g: continue
        c += f'<div class="groupe {d if d in DS else "autre"}"><h2>{e(DS.get(d,"Autres sources"))}</h2><ul class="src">'
        for s in g[d]:
            info = [x for x in (s.get("organisme"), s.get("type")) if x and x != s["nom"]]
            flux = ", "+lien(s["flux"],"Flux RSS") if s.get("flux") else ""
            c += f'<li>{lien(s["url"],s["nom"])}<p>{e(s.get("description") or "")}</p><p class="note" style="margin-top:.2rem">{e(", ".join(info))}{flux}</p></li>'
        c += '</ul></div>'
else: c = '<p class="vide">La liste des sources est en préparation. En attendant, chaque fiche cite les pages officielles dont elle est tirée.</p>'
page("sources.html","Sources","Les sources suivies par la veille.", '<h1>Sources suivies</h1>'+c)

# Newsletter
n = f'<a class="btn" href="{e(S["newsletter_url"])}">S\'inscrire à la newsletter</a>' if S["newsletter_url"] else '<p class="vide">Les inscriptions ne sont pas encore ouvertes.</p>'
page("newsletter.html","Newsletter","La newsletter quotidienne de la veille QHSST.", f'<div class="prose"><h1>La veille QHSST, chaque jour</h1><p class="intro">Un message court avec l\'essentiel de l\'actualité en qualité, hygiène, sécurité et santé au travail, et une citation tirée des nouvelles du jour.</p>{n}</div>')

# À propos
def ou(v): return e(v) if v else '<span class="manque">à compléter</span>'
page("a-propos.html","À propos","Le projet et les mentions légales.", f'''<div class="prose"><h1>À propos</h1>
<p class="intro" style="margin-top:1rem">Ce site rassemble des bonnes pratiques et des sources utiles aux personnes qui s'occupent de qualité, d'hygiène, de sécurité et de santé au travail en France.</p>
<h2>Comment les fiches sont faites</h2><p>Chaque fiche part de pages publiées par des organismes de référence, comme l'INRS, l'AFNOR ou les services de l'État. Les liens et la date de consultation figurent en bas de page. Les textes changent : vérifiez toujours la version en vigueur avant d'agir.</p>
<h2 id="mentions">Mentions légales</h2><p>Site personnel, édité à titre non professionnel par {ou(S["editeur"])}, directeur de la publication.</p><p>Contact : {ou(S["contact"])}</p>
<p>Hébergeur : GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis, téléphone +1 415 735 4488. <a href="https://support.github.com/">support.github.com</a></p>
<h2>Données personnelles</h2><p>Ce site ne dépose pas de cookie et n'utilise pas d'outil de mesure d'audience. L'hébergeur enregistre l'adresse IP des visiteurs pour des raisons de sécurité.</p>
<h2>Crédits</h2><p>Police Overpass, sous licence libre SIL OFL.</p></div>''')
(P/".nojekyll").touch()
if not (S["editeur"] and S["contact"]): print("Attention : éditeur ou contact manquant dans site.json, le site reste masqué aux moteurs de recherche.")
print(len(list(P.glob("*.html"))), "pages dans public/")
