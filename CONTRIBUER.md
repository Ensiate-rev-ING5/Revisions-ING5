# Contribuer au site

## Ajouter une fiche

1. Crée le fichier dans `docs/matieres/<matiere>/` : `index.md` (résumé), `formules.md`, `exercices.md` ou `examen.md`.
2. Commence le fichier par cet en-tête :

```
---
matiere: biomasse
type: formules            # resume, formules, exercices ou examen
description: "Une phrase qui dit ce que contient la fiche."
ia: true                  # si la fiche a été rédigée avec une IA
---
```

   - Mets toujours la description **entre guillemets** (un « : » non protégé casse l'en-tête).
   - Facultatif : `libelle: "..."` change le nom de la fiche dans « Toutes les fiches », `menu: "..."` son nom dans le menu de gauche.
3. Écris la fiche en Markdown. Formules entre `$...$` (dans le texte) ou `$$...$$` (sur une ligne).
   Correction repliée : `??? success "Correction"` puis le texte indenté de 4 espaces.
4. Le menu, l'accueil et la page « Toutes les fiches » se mettent à jour tout seuls.

## Ajouter une matière

Ajoute-la dans `matieres.yml` (slug, nom, icône) et crée le dossier `docs/matieres/<slug>/` avec un `index.md`.

## Règles

- Pas de nom d'élève ni de prof sur le site.
- Les fiches faites avec une IA portent `ia: true` : le bandeau « à vérifier » s'affiche tout seul.
- En cas de doute, le support du prof fait foi.

## Passer le site à la promo suivante

Dans les réglages du dépôt GitHub (Settings → Collaborators), ajoute le ou la responsable de la promo suivante,
puis transfère-lui le dépôt (Settings → Transfer) quand tu quittes l'école.
