---
matiere: smart-grid
type: quiz
description: "10 questions sur les calculs d'énergie, le DAX et les pièges des données, avec le score et l'explication de chaque réponse."
ia: true
---
# Quiz : Smart Grid (Power BI)

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé](index.md){ .onglet-fiche }
[:material-function-variant: Formules et DAX](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

Clique sur une réponse : la correction et l'explication s'affichent tout de suite. Ton meilleur score est gardé sur cet appareil. Tous les chiffres sont fictifs.

<div class="quiz" markdown>

1. Un compteur mesure 600 kW sur un quart d'heure. Quelle énergie ?

    - [ ] 600 kWh
    - [x] 150 kWh
    - [ ] 2 400 kWh
    - [ ] 40 kWh

    > $E = P \times \Delta t = 600 \times 0{,}25 = 150$ kWh.

2. Combien de quarts d'heure compte une journée normale ?

    - [ ] 24
    - [ ] 48
    - [x] 96
    - [ ] 144

    > 24 h × 4 = 96. Attention aux jours de changement d'heure : 92 ou 100.

3. Le réseau produit 5 000 MWh et livre 4 600 MWh. Quelles sont ses pertes ?

    - [ ] 4 %
    - [x] 8 %
    - [ ] 8,7 %
    - [ ] 400 %

    > $\text{Pertes} = (E_{produite} - E_{livrée}) / E_{produite} = 400 / 5\,000 = 8$ %. On divise par la chaleur **produite**, pas livrée (8,7 %).

4. Une chaudière de 300 kW peut fournir au maximum, en un jour…

    - [ ] 300 kWh
    - [ ] 1 200 kWh
    - [x] 7 200 kWh
    - [ ] 28 800 kWh

    > $E_{max} = P_{max} \times 24 = 300 \times 24 = 7\,200$ kWh/jour.

5. Pourquoi utiliser `SUMX` plutôt que `SUM(énergie) × prix` pour calculer un coût HP/HC ?

    - [ ] SUMX est plus rapide.
    - [x] Sur la ligne Total, il n'y a pas un prix unique : il faut appliquer le bon prix à chaque quart d'heure, puis additionner.
    - [ ] SUM ne fonctionne pas sur des kWh.

    > SUMX calcule l'expression ligne par ligne, puis additionne.

6. Quelle fonction DAX ajoute un filtre à un calcul, par exemple pour ne garder qu'un compteur ?

    - [ ] SUM
    - [x] CALCULATE
    - [ ] BLANK
    - [ ] SELECTEDVALUE

    > `CALCULATE(calcul, filtre)`. On l'utilise souvent avec `FILTER`.

7. Fin octobre, la même heure apparaît deux fois avec des valeurs différentes. Que fait-on ?

    - [ ] On supprime le doublon.
    - [ ] On fait la moyenne des deux.
    - [x] On garde les deux : c'est le passage à l'heure d'hiver, pas un doublon.

    > Cette heure a vraiment existé deux fois. Au passage à l'heure d'été, au contraire, une heure manque.

8. Un camarade additionne le compteur général et tous les sous-compteurs. Que se passe-t-il ?

    - [ ] Rien, c'est la bonne méthode.
    - [x] Il compte la consommation deux fois.
    - [ ] Il obtient les pertes du réseau.

    > Le compteur général contient déjà les sous-compteurs. On filtre sur le compteur général seulement.

9. Pourquoi faire le nettoyage dans Power Query plutôt qu'à la main dans le fichier source ?

    - [ ] Parce que c'est plus joli.
    - [x] Parce que les étapes sont rejouées automatiquement à chaque actualisation.
    - [ ] Parce que Power Query corrige les erreurs tout seul.

    > Quand de nouvelles données arrivent, le même nettoyage s'applique sans rien refaire.

10. Quelle phrase décrit un bon indicateur ?

    - [ ] Un graphique coloré avec beaucoup de données.
    - [ ] Un chiffre affiché sur la page de synthèse.
    - [x] « Si l'indicateur dépasse un seuil justifié, alors telle personne fait telle action sous tel délai. »

    > Un KPI qui ne mène à aucune décision n'apporte rien au client.

</div>
