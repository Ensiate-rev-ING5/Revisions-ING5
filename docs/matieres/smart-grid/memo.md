---
matiere: smart-grid
type: memo
description: "L'essentiel de la partie Power BI sur une page : calculs d'énergie, DAX, pièges des données, à imprimer."
ia: true
---
# Fiche mémo : Smart Grid (Power BI)

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé](index.md){ .onglet-fiche }
[:material-function-variant: Formules et DAX](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

[:material-printer-outline: Imprimer cette fiche](#){ .bouton-imprimer }

<div class="memo" markdown>

## La logique

**Données de compteurs → indicateurs (KPI) → décisions d'exploitation.**
Étapes : lire le cahier des charges → contrôler les données → nettoyer dans Power Query → modèle et mesures → rapport en pages (synthèse, détail, définitions) → vérifier deux fois.

## Calculs d'énergie

- Quart d'heure : $E = P \times 0{,}25$ h ; une journée = 96 quarts d'heure.
- $E_{produite} = \sum$ production ; $E_{livrée} = \sum$ sous-stations.
- $\text{Part}_{bio} = E_{bio} / (E_{bio} + E_{gaz})$.
- $\text{Pertes} = (E_{produite} - E_{livrée}) / E_{produite}$.
- Plafond : $E_{max/jour} = P_{max} \times 24$ h.
- Heures de marche = quarts d'heure où $P > 0$, divisés par 4.
- Coût : $E_{HP} \times p_{HP} + E_{HC} \times p_{HC}$.

## DAX à savoir lire

- `SUM` additionne une colonne ; `CALCULATE` ajoute un filtre.
- `FILTER` garde certaines lignes ; `SELECTEDVALUE` lit la valeur de la ligne affichée.
- `SWITCH` choisit selon une valeur ; `BLANK()` ne renvoie rien.
- `SUMX` calcule ligne par ligne puis additionne : indispensable pour un coût (le bon prix à chaque quart d'heure).

## Pièges des données

- On additionne des **kWh**, jamais des kW.
- Doublons à retirer dans Power Query ; mais l'heure en double fin octobre est **réelle** : on la garde.
- « 83,9 » : importer avec les paramètres régionaux Français.
- Le compteur général contient déjà les sous-compteurs.
- kWh thermiques ≠ kWh électriques.
- Table ≠ Segment (un visuel avec seulement « Champ » est un Segment).

## Un KPI utile

« **Si** l'indicateur dépasse le seuil, **alors** qui fait quoi, sous quel délai. » Le seuil doit être justifié : référentiel du client, plafond technique, ou valeur habituelle plus une marge.

</div>
