# Contribuer au site

## Ajouter une fiche

1. Crée le fichier dans `docs/matieres/<matiere>/` : `index.md` (résumé), `formules.md`, `exercices.md`, `partiels.md` (partiels blancs), `examen.md`, `memo.md` (fiche mémo d'une page, imprimable) ou `quiz.md`.
2. Commence le fichier par cet en-tête :

```
---
matiere: biomasse
type: formules            # resume, formules, exercices, partiels, examen, memo, quiz ou travail
description: "Une phrase qui dit ce que contient la fiche."
ia: true                  # si la fiche a été rédigée avec une IA
---
```

   - Mets toujours la description **entre guillemets** (un « : » non protégé casse l'en-tête).
   - Facultatif : `libelle: "..."` change le nom de la fiche dans « Toutes les fiches », `menu: "..."` son nom dans le menu de gauche.
3. Écris la fiche en Markdown. Formules entre `$...$` (dans le texte) ou `$$...$$` (sur une ligne).
   Correction repliée : `??? success "Correction"` puis le texte indenté de 4 espaces.
4. Le menu, l'accueil et la page « Toutes les fiches » se mettent à jour tout seuls. Pense à ajouter l'onglet de la nouvelle fiche dans le bloc `onglets-fiches` de chaque fiche de la matière.

### Écrire un quiz

Dans `quiz.md`, mets les questions dans `<div class="quiz" markdown>` … `</div>`, sous forme de liste numérotée. Les choix sont une liste à cocher indentée de 4 espaces : `- [x]` pour la bonne réponse, `- [ ]` pour les autres. L'explication est une citation (`>`) sous les choix ; elle s'affiche après la réponse.

La page affiche 10 questions tirées au hasard parmi toutes celles du fichier, et « Recommencer » en tire 10 autres. Vise 30 questions, ajoute les nouvelles **à la fin** de la liste, et écris chaque question pour qu'elle se comprenne seule (pas de « avec les mêmes chiffres »).

```
<div class="quiz" markdown>

1. Quelle est la question ?

    - [ ] Mauvaise réponse
    - [x] Bonne réponse

    > Pourquoi c'est la bonne réponse.

</div>
```

### Partiels blancs

Dans `partiels.md`, mets chaque sujet sous un titre `## Partiel blanc n°1`, avec sa durée, puis un corrigé replié à la fin de chaque partie. Précise que le sujet n'est pas officiel. Les PDF vont dans `docs/assets/partiels/<matiere>/` et se téléchargent avec un bouton :

```
[:material-file-pdf-box: Sujet en PDF](../../assets/partiels/<matiere>/<fichier>.pdf){ .bouton-pdf }
```

### Fiche mémo

Dans `memo.md`, mets le contenu dans `<div class="memo" markdown>` … `</div>` (deux colonnes, une page A4 à l'impression). Préfère les listes aux tableaux. Le bouton d'impression : `[:material-printer-outline: Imprimer cette fiche](#){ .bouton-imprimer }`.

## Ajouter une matière

Ajoute-la dans `matieres.yml` (slug, nom, icône) et crée le dossier `docs/matieres/<slug>/` avec un `index.md`.

## Règles

- Pas de nom d'élève ni de prof sur le site.
- Les fiches faites avec une IA portent `ia: true` : le bandeau « à vérifier » s'affiche tout seul.
- En cas de doute, le support du prof fait foi.

## Passer le site à la promo suivante

Dans les réglages du dépôt GitHub (Settings → Collaborators), ajoute le ou la responsable de la promo suivante,
puis transfère-lui le dépôt (Settings → Transfer) quand tu quittes l'école.
