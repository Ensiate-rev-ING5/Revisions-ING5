# Révisions ING5 (ENSIATE)

Site de révisions de l'ING5 : résumés de cours, formules, exercices corrigés et pièges d'examen, une page par matière.
Site statique fait avec MkDocs Material. Le contenu est écrit en Markdown, un fichier par fiche.

## Voir le site sur son ordinateur

```
pip install -r requirements.txt
mkdocs serve
```

Puis ouvrir http://127.0.0.1:8000.

## Où est quoi

- `matieres.yml` : la liste des matières, rangées par thème (nom, icône, phrase de l'accueil).
- `docs/matieres/<matiere>/` : les fiches d'une matière (`index.md`, `formules.md`, `exercices.md`, `examen.md`).
- `hooks/catalogue.py` : construit automatiquement le menu, l'accueil, la page « Toutes les fiches » et le bandeau « IA · à vérifier ».
- `docs/stylesheets/ensiate.css` : la charte graphique.
- `CONTRIBUER.md` : comment ajouter une fiche et passer le site à la promo suivante.

## Mise en ligne

Le fichier `.github/workflows/deploy.yml` publie le site sur GitHub Pages à chaque modification de la branche `main`
(dans les réglages du dépôt : Pages → Source : branche `gh-pages`).
