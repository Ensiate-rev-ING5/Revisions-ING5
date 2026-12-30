"""Hook MkDocs du site de révisions ING5.

Il lit `matieres.yml` et l'en-tête (front matter) de chaque fiche, puis :
- construit le menu de gauche (nav) dans l'ordre des thèmes ;
- ajoute le bandeau « IA · à vérifier » sous le titre des fiches marquées `ia: true` ;
- remplace les repères <!-- chiffres -->, <!-- matieres-accueil -->, <!-- catalogue -->
  et <!-- liste-matieres --> par les blocs générés ;
- ajoute à chaque page les données du menu déroulant « Matières ».

On n'a normalement rien à modifier ici pour ajouter une fiche ou une matière.
"""
import html
import json
import os

import material
import yaml
from mkdocs.utils import get_relative_url
from mkdocs.utils.meta import get_data

TYPES = {  # type de fiche -> (ordre, libellé par défaut, icône)
    "resume": (0, "Résumé de cours", "material-text-box-outline"),
    "formules": (1, "Formules et calculs", "material-function-variant"),
    "exercices": (2, "Exercices corrigés", "material-pencil-box-outline"),
    "partiels": (3, "Partiels blancs", "material-file-document-edit-outline"),
    "examen": (4, "Pièges et examen", "material-alert-outline"),
    "memo": (5, "Fiche mémo", "material-note-text-outline"),
    "quiz": (6, "Quiz", "material-head-question-outline"),
    "travail": (7, "Fiche de travail", "material-clipboard-edit-outline"),
}

BANDEAU_IA = """
!!! warning "Fiche rédigée avec l'aide d'une IA : à vérifier"

    Les valeurs et les formules ont été relues, mais peuvent contenir des erreurs. Compare toujours avec le support du prof. Une erreur ? Préviens le responsable du site de ta promo.
"""

GROUPES = []   # thèmes, avec leurs matières
FICHES = {}    # slug de matière -> liste des fiches (dict)
_ICONES = {}


def icone(nom):
    """SVG d'une icône Material (ex. « material-leaf »)."""
    if nom not in _ICONES:
        jeu, _, fichier = nom.partition("-")
        chemin = os.path.join(os.path.dirname(material.__file__), "templates", ".icons", jeu, fichier + ".svg")
        with open(chemin, encoding="utf-8") as f:
            _ICONES[nom] = f.read().strip()
    return _ICONES[nom]


def e(texte):
    return html.escape(str(texte))


def nb_fiches(n):
    return f"{n} fiche{'s' if n > 1 else ''}" if n else "Bientôt"


# ---------------------------------------------------------------- configuration

def on_config(config):
    racine = os.path.dirname(config.config_file_path)
    with open(os.path.join(racine, "matieres.yml"), encoding="utf-8") as f:
        GROUPES[:] = yaml.safe_load(f)["groupes"]
    FICHES.clear()
    docs = config.docs_dir
    nav_matieres = ["matieres/index.md"]
    for g in GROUPES:
        for m in g["matieres"]:
            dossier = os.path.join(docs, "matieres", m["slug"])
            fiches = []
            if os.path.isdir(dossier):
                for nom in sorted(os.listdir(dossier)):
                    if not nom.endswith(".md"):
                        continue
                    with open(os.path.join(dossier, nom), encoding="utf-8") as f:
                        _, meta = get_data(f.read())
                    if meta.get("type") not in TYPES:
                        continue
                    ordre, defaut, ico = TYPES[meta["type"]]
                    fiches.append({
                        "src": f"matieres/{m['slug']}/{nom}",
                        "ordre": ordre,
                        "type": meta["type"],
                        "libelle": meta.get("libelle", defaut),
                        "menu": meta.get("menu") or meta.get("libelle", defaut),
                        "description": meta.get("description", ""),
                        "ia": bool(meta.get("ia")),
                        "icone": ico,
                    })
            fiches.sort(key=lambda x: x["ordre"])
            FICHES[m["slug"]] = fiches
            index = f"matieres/{m['slug']}/index.md"
            autres = [{x["menu"]: x["src"]} for x in fiches if x["src"] != index]
            nav_matieres.append({m["nom"]: [index] + autres} if autres else {m["nom"]: index})
    config["nav"] = [
        {"Accueil": "index.md"},
        {"Matières": nav_matieres},
        {"Toutes les fiches": "fiches.md"},
        {"Bien réviser": "reviser.md"},
    ]
    return config


# ---------------------------------------------------------------- blocs générés

def url(page, src):
    return get_relative_url(src[:-3] + ".html", page.file.url)


def bloc_chiffres():
    total = sum(len(g["matieres"]) for g in GROUPES)
    en_ligne = sum(1 for f in FICHES.values() if f)
    fiches = sum(len(f) for f in FICHES.values())
    cases = [(total, "matières en ING5"), (en_ligne, "matières en ligne"),
             (fiches, "fiches de révision"), (2026, "année de lancement")]
    return '<div class="chiffres">' + "".join(
        f"<div><strong>{n}</strong><span>{e(t)}</span></div>" for n, t in cases) + "</div>"


def bloc_accueil(page):
    out = ['<div id="matieres-accueil">']
    for g in GROUPES:
        c = "m-" + g["classe"]
        out.append(f'<section class="groupe-matieres {c}"><h3 class="groupe-titre">{e(g["nom"])}</h3><div class="matieres-grille">')
        for m in g["matieres"]:
            n = len(FICHES[m["slug"]])
            vide = "" if n else " vide"
            desc = f'<span class="desc">{e(m["description"])}</span>' if n and m.get("description") else ""
            etat = f"{nb_fiches(n)} →" if n else "Bientôt"
            out.append(
                f'<a class="matiere-carte {c}{vide}" href="{url(page, "matieres/" + m["slug"] + "/index.md")}">'
                f'<span class="picto">{icone(m["icone"])}</span><span class="titre">{e(m["nom"])}</span>'
                f'{desc}<span class="etat">{etat}</span></a>')
        out.append("</div></section>")
    out.append("</div>")
    return "".join(out)


def bloc_catalogue(page):
    out = ['<div id="catalogue"><div class="catalogue-actions">'
           '<button class="chip" data-action="ouvrir">Tout déplier</button>'
           '<button class="chip" data-action="fermer">Tout replier</button></div>']
    chevron = icone("material-chevron-down")
    for g in GROUPES:
        c = "m-" + g["classe"]
        out.append(f'<h3 class="groupe-titre {c}">{e(g["nom"])}</h3>')
        for m in g["matieres"]:
            fiches = FICHES[m["slug"]]
            vide = "" if fiches else " vide"
            out.append(
                f'<details class="matiere-bloc {c}{vide}" data-matiere="{e(m["slug"])}"><summary>'
                f'<span class="matiere-bloc__picto">{icone(m["icone"])}</span>'
                f'<span class="matiere-bloc__nom">{e(m["nom"])}</span>'
                f'<span class="matiere-bloc__etat">{nb_fiches(len(fiches))}</span>'
                f'<span class="matiere-bloc__chevron">{chevron}</span></summary><div class="matiere-bloc__fiches">')
            if not fiches:
                out.append('<p class="matiere-bloc__vide">Les fiches de cette matière arrivent bientôt.</p>')
            for x in fiches:
                badge = '<span class="badge-ia">IA · à vérifier</span>' if x["ia"] else ""
                out.append(
                    f'<a class="fiche-ligne" href="{url(page, x["src"])}">'
                    f'<span class="fiche-ligne__icone">{icone(x["icone"])}</span><span class="fiche-ligne__texte">'
                    f'<span class="fiche-ligne__titre">{e(x["libelle"])}</span>'
                    f'<span class="fiche-ligne__desc">{e(x["description"])}</span></span>{badge}</a>')
            out.append("</div></details>")
    out.append("</div>")
    return "".join(out)


def bloc_liste(page):
    out = ['<table class="liste-matieres"><thead><tr><th>Matière</th><th>Fiches</th></tr></thead><tbody>']
    for g in GROUPES:
        c = "m-" + g["classe"]
        out.append(f'<tr class="ligne-groupe {c}"><th colspan="2">{e(g["nom"])}</th></tr>')
        for m in g["matieres"]:
            n = len(FICHES[m["slug"]])
            out.append(
                f'<tr class="{c}"><td><span class="liste-picto">{icone(m["icone"])}</span>'
                f'<a href="{url(page, "matieres/" + m["slug"] + "/index.md")}">{e(m["nom"])}</a></td>'
                f'<td class="liste-etat{"" if n else " vide"}">{nb_fiches(n)}</td></tr>')
    out.append("</tbody></table>")
    return "".join(out)


def on_page_markdown(markdown, page, config, files):
    if page.meta.get("ia"):
        lignes = markdown.split("\n")
        for i, ligne in enumerate(lignes):
            if ligne.startswith("# "):
                lignes.insert(i + 1, BANDEAU_IA)
                break
        markdown = "\n".join(lignes)
    remplacements = {
        "<!-- chiffres -->": bloc_chiffres,
        "<!-- matieres-accueil -->": lambda: bloc_accueil(page),
        "<!-- catalogue -->": lambda: bloc_catalogue(page),
        "<!-- liste-matieres -->": lambda: bloc_liste(page),
    }
    for repere, fonction in remplacements.items():
        if repere in markdown:
            markdown = markdown.replace(repere, fonction())
    return markdown


# ---------------------------------------------------------------- menu déroulant

def on_post_page(output, page, config):
    actif = page.file.src_uri.split("/")[1] if page.file.src_uri.startswith("matieres/") and page.file.src_uri.count("/") == 2 else None
    donnees = {
        "groupes": [{
            "nom": g["nom"],
            "classe": g["classe"],
            "matieres": [{
                "nom": m["nom"],
                "url": url(page, "matieres/" + m["slug"] + "/index.md"),
                "fiches": len(FICHES[m["slug"]]),
                "actif": m["slug"] == actif,
            } for m in g["matieres"]],
        } for g in GROUPES],
        "toutes": url(page, "matieres/index.md"),
        "fiches": url(page, "fiches.md"),
    }
    script = ('<script id="menu-matieres-donnees" type="application/json">'
              + json.dumps(donnees, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    return output.replace("</body>", script + "\n</body>", 1)
