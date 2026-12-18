---
matiere: smart-grid
type: examen
description: "Les pièges des données de compteurs et de Power BI, et ce qu'il faut préparer pour le rendu et l'oral."
ia: true
---
# Pièges et examen : Smart Grid

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé](index.md){ .onglet-fiche }
[:material-function-variant: Formules et DAX](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## Les pièges fréquents

!!! danger "Additionner des puissances"

    Une somme de kW n'a pas de sens sur une durée. On additionne l'énergie de chaque quart d'heure (kWh).

!!! danger "Les doublons"

    Une même mesure présente deux fois compte deux fois l'énergie. On les retire dans Power Query, avant tout calcul.

!!! danger "Le changement d'heure"

    Au passage à l'heure d'hiver, une heure apparaît deux fois avec des valeurs différentes : ce ne sont pas des doublons, il faut les garder. Au passage à l'heure d'été, une heure manque.

!!! danger "Les nombres à virgule"

    Un fichier français écrit « 83,9 ». Il faut l'importer avec les paramètres régionaux Français, sinon Power BI lit du texte ou un mauvais nombre.

!!! danger "Le compteur général et les sous-compteurs"

    Le compteur général contient déjà les sous-compteurs. Les additionner tous double la consommation.

!!! danger "Chaleur ou électricité"

    Sur un réseau de chaleur, les compteurs mesurent des kWh thermiques. Ne pas les comparer directement à des kWh électriques.

!!! danger "Table ou Segment"

    Les deux icônes sont côte à côte. Un visuel qui n'a qu'une zone « Champ » est un Segment, pas une Table.

!!! danger "Un indicateur sans décision"

    Un KPI qui n'est relié à aucune action n'apporte rien au client. Chaque indicateur doit mener à « si… alors… qui… sous quel délai ».

## L'évaluation

!!! note "À compléter par la promo"

    Indique ici le format de l'évaluation (rendu du fichier Power BI, oral, durée), ce qui est noté et les conseils pour la promo suivante.

    - Rendu : …
    - Oral : …
    - Critères de notation : …

## Check-list avant le rendu

- [ ] J'ai lu le cahier des charges et le dictionnaire des données.
- [ ] J'ai listé les problèmes des données et ce que j'en ai fait.
- [ ] Le nettoyage est dans Power Query et se rejoue à l'actualisation.
- [ ] Chaque KPI a une définition écrite dans le rapport.
- [ ] Chaque KPI est relié à une décision avec un seuil justifié.
- [ ] J'ai vérifié les chiffres par un calcul indépendant.
- [ ] Le chemin des données est un paramètre, pour qu'un autre PC puisse actualiser.
