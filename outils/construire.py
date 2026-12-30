# -*- coding: utf-8 -*-
"""
Construit le site à partir des fichiers du dossier « donnees ».

Vous n'avez pas besoin de lancer ce script : GitHub le fait tout seul à
chaque modification (voir .github/workflows/site.yml). Pour voir le site
sur votre ordinateur avant de le publier :

    pip install jinja2 pyyaml
    python outils/construire.py
    puis ouvrez le fichier _site/index.html dans votre navigateur.
"""
import datetime
import pathlib
import re
import shutil
import sys

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup, escape

RACINE = pathlib.Path(__file__).resolve().parent.parent
SORTIE = RACINE / "_site"
MOIS = {
    "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
           "août", "septembre", "octobre", "novembre", "décembre"],
    "en": ["January", "February", "March", "April", "May", "June", "July",
           "August", "September", "October", "November", "December"],
}


def lire(nom, dossier="donnees"):
    chemin = RACINE / dossier / nom
    try:
        with open(chemin, encoding="utf-8") as f:
            return yaml.safe_load(f)
    except yaml.YAMLError as err:
        sys.exit(f"\nERREUR dans le fichier {dossier}/{nom} :\n{err}\n"
                 "Vérifiez l'alignement (espaces) et les guillemets autour de la ligne indiquée.")


def souligner_nom(auteurs):
    """Met votre nom en gras dans la liste des auteurs."""
    txt = escape(auteurs)
    return Markup(re.sub(r"B\. ?O\. ?Boidje", r"<strong>\g<0></strong>", str(txt)))


def h_index(cits):
    cits = sorted((int(c) for c in cits if str(c).strip() != ""), reverse=True)
    return sum(1 for i, c in enumerate(cits, 1) if c >= i)


def main():
    p = lire("profil.yml")
    pubs = lire("publications.yml")
    ens = lire("enseignement.yml")
    cv = lire("cv.yml")
    rech = lire("recherche.yml")
    ui = lire("textes.yml", "outils")

    # Vérifications simples, pour un message clair en cas d'oubli
    for i, a in enumerate(pubs["articles"], 1):
        for champ in ("titre", "auteurs", "publication", "annee", "type"):
            if not a.get(champ):
                sys.exit(f"ERREUR : l'article n° {i} de publications.yml n'a pas de « {champ} ».")
        if a["type"] not in ("revue", "conference", "rapport"):
            sys.exit(f"ERREUR : article n° {i} : type « {a['type']} » inconnu (revue, conference ou rapport).")
    for th in rech["themes"]:
        for n in th["publications"]:
            if not 1 <= n <= len(pubs["articles"]):
                sys.exit(f"ERREUR : recherche.yml cite l'article n° {n}, qui n'existe pas.")
    supports = [s for c in ens["universite"] for s in (c.get("supports") or [])]
    for s in supports:
        if not (RACINE / s["fichier"]).exists():
            sys.exit(f"ERREUR : le fichier de cours « {s['fichier']} » est introuvable. "
                     "Déposez-le d'abord dans le dossier assets/cours/.")

    cits = [a.get("citations", "") for a in pubs["articles"]]
    total = sum(int(c) for c in cits if str(c).strip() != "")
    auj = datetime.date.today()
    date_maj = {lg: f"{auj.day} {MOIS[lg][auj.month - 1]} {auj.year}" for lg in ("fr", "en")}
    scholar = next((l["url"] for l in p["liens"] if "scholar" in l["url"]), "")

    env = Environment(loader=FileSystemLoader(RACINE / "outils" / "gabarits"),
                      autoescape=True, undefined=StrictUndefined,
                      trim_blocks=True, lstrip_blocks=True)
    env.filters["souligner_nom"] = souligner_nom

    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    shutil.copytree(RACINE / "assets", SORTIE / "assets")
    (SORTIE / ".nojekyll").write_text("")

    gabarits = {"accueil": "accueil.html", "recherche": "recherche.html",
                "publications": "publications.html", "enseignement": "enseignement.html",
                "cv": "cv.html", "contact": "contact.html"}
    for lang in ("fr", "en"):
        autre = "en" if lang == "fr" else "fr"
        dossier = SORTIE if lang == "fr" else SORTIE / "en"
        dossier.mkdir(parents=True, exist_ok=True)
        racine = "" if lang == "fr" else "../"
        for m in ui["menu"]:
            fichier = m["fichier"]
            lien_fr = ("" if lang == "fr" else "../") + fichier
            lien_en = ("en/" if lang == "fr" else "") + fichier
            html = env.get_template(gabarits[m["cle"]]).render(
                lang=lang, autre=autre, page=m["cle"],
                titre_page=m[lang] if m["cle"] != "accueil" else p["titre"][lang],
                p=p, pubs=pubs, e=ens, c=cv, r=rech, t=ui["t"], menu=ui["menu"],
                racine=racine, prefixe="", lien_fr=lien_fr, lien_en=lien_en,
                lien_autre=lien_en if lang == "fr" else lien_fr,
                total_citations=total, h_index=h_index(cits), scholar=scholar,
                supports_existent=bool(supports), date_maj=date_maj,
                annee_courante=auj.year)
            (dossier / fichier).write_text(html, encoding="utf-8")
    print(f"Site construit dans {SORTIE} : {len(ui['menu'])} pages × 2 langues.")


if __name__ == "__main__":
    main()
