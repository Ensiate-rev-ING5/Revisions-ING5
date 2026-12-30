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

Clique sur une réponse : la correction et l'explication s'affichent tout de suite. « Recommencer » tire 10 nouvelles questions parmi les 30 du quiz. Ton meilleur score est gardé sur cet appareil. Tous les chiffres sont fictifs.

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

11. Quatre mesures successives, au pas de 15 minutes : 100, 200, 300 et 200 kW. Quelle énergie sur l'heure ?

    - [ ] 50 kWh
    - [x] 200 kWh
    - [ ] 800 kWh
    - [ ] 3 200 kWh

    > $(100 + 200 + 300 + 200) \times 0{,}25 = 200$ kWh. On additionne des énergies, pas des puissances.

12. La biomasse produit 800 MWh et le gaz 200 MWh. Quelle est la part de la biomasse ?

    - [ ] 25 %
    - [ ] 60 %
    - [x] 80 %
    - [ ] 400 %

    > $800 / (800 + 200) = 80$ %.

13. Un équipement a une puissance non nulle sur 120 quarts d'heure. Combien d'heures de marche ?

    - [x] 30 h
    - [ ] 60 h
    - [ ] 120 h
    - [ ] 480 h

    > $120 / 4 = 30$ h.

14. On consomme 100 kWh en heures pleines à 0,20 €/kWh et 50 kWh en heures creuses à 0,10 €/kWh. Quel est le coût ?

    - [ ] 15,00 €
    - [ ] 22,50 €
    - [x] 25,00 €
    - [ ] 30,00 €

    > $100 \times 0{,}20 + 50 \times 0{,}10 = 25$ €. Prendre un prix moyen simple (0,15) donnerait 22,50 €, ce qui est faux.

15. Comment calcule-t-on la chaleur **livrée** par un réseau ?

    - [ ] On additionne les compteurs des chaudières.
    - [x] On additionne les compteurs des sous-stations.
    - [ ] On additionne tous les compteurs du réseau.

    > Les compteurs des chaudières donnent la chaleur produite. La différence entre les deux, ce sont les pertes.

16. D'où viennent les pertes d'un réseau de chaleur ?

    - [ ] Des doublons dans les données
    - [ ] De la conversion en électricité
    - [x] Des canalisations : déperditions, fuites, calorifuge abîmé

    > On les exprime en pourcentage de la chaleur produite.

17. Que fait-on quand la chaudière principale est saturée ?

    - [ ] On augmente sa puissance maximale dans Power BI.
    - [x] L'appoint, souvent au gaz, prend le relais.
    - [ ] On coupe les sous-stations.

    > Une chaudière ne peut pas fournir plus que $P_{max} \times 24$ h par jour.

18. À quoi sert Power Query ?

    - [x] À préparer et nettoyer les données
    - [ ] À dessiner les graphiques
    - [ ] À publier le rapport
    - [ ] À lire les compteurs sur le terrain

    > Ses étapes sont enregistrées et rejouées à chaque actualisation.

19. Qu'est-ce qu'une **mesure** dans Power BI ?

    - [ ] Une ligne du fichier de relevés
    - [x] Un calcul écrit en DAX, recalculé selon ce qui est affiché
    - [ ] Un filtre visuel

    > La même mesure donne un résultat différent pour un mois, un compteur ou la ligne Total.

20. Quelle fonction DAX choisit un résultat selon une valeur, par exemple le prix selon HP ou HC ?

    - [ ] SUM
    - [ ] FILTER
    - [x] SWITCH
    - [ ] BLANK

    > SWITCH(valeur, cas1, résultat1, …). FILTER garde certaines lignes, BLANK() ne renvoie rien.

21. Que fait la fonction `SELECTEDVALUE` ?

    - [ ] Elle additionne une colonne.
    - [ ] Elle supprime les doublons.
    - [x] Elle lit la valeur de la ligne affichée, s'il n'y en a qu'une.

    > Utile pour savoir si la ligne affichée est en heures pleines ou en heures creuses.

22. Quelle est la différence entre une Table et un Segment ?

    - [ ] Aucune, ce sont deux noms du même visuel.
    - [x] La Table affiche des lignes et des colonnes, le Segment sert à filtrer.
    - [ ] Le Segment affiche des graphiques, la Table des cartes KPI.

    > Un visuel qui n'a qu'une zone « Champ » est un Segment.

23. Un fichier contient « 83,9 » et Power BI le lit comme du texte. Que faire ?

    - [ ] Remplacer les virgules à la main dans le fichier source
    - [x] L'importer avec les paramètres régionaux Français
    - [ ] Supprimer la colonne

    > Sinon, Power BI lit du texte ou un mauvais nombre.

24. Combien de quarts d'heure compte le jour du passage à l'heure d'**été** ?

    - [x] 92
    - [ ] 95
    - [ ] 96
    - [ ] 100

    > Une heure manque : $23 \times 4 = 92$. Au passage à l'heure d'hiver, il y en a 100.

25. La même mesure (même compteur, même horodatage, même valeur) apparaît deux fois, hors changement d'heure. Que fait-on ?

    - [ ] On garde les deux.
    - [ ] On fait la moyenne et on garde deux lignes.
    - [x] On retire le doublon dans Power Query, avant tout calcul.

    > Sinon, l'énergie correspondante serait comptée deux fois.

26. À quoi sert le **référentiel** des compteurs ?

    - [ ] À stocker les mesures de chaque quart d'heure
    - [x] À décrire chaque compteur : code, rôle, seuil d'alerte
    - [ ] À enregistrer les mots de passe

    > On le relie à la table des mesures dans le modèle de données.

27. Un seuil d'alerte se déclenche tous les jours. Qu'en conclure ?

    - [ ] C'est un bon seuil, il est très réactif.
    - [ ] Il faut supprimer l'indicateur.
    - [x] Il n'aide pas à décider : il faut le revoir et le justifier.

    > Même problème pour un seuil qui ne se déclenche jamais. Un seuil vient du référentiel client, d'un plafond technique ou d'une valeur habituelle plus une marge.

28. Peut-on comparer directement les kWh d'un réseau de chaleur à des kWh électriques ?

    - [ ] Oui, un kWh est toujours un kWh.
    - [x] Non : ce sont des kWh thermiques, il ne faut pas les confondre.
    - [ ] Oui, après les avoir divisés par 4.

    > Sur un réseau de chaleur, les compteurs mesurent de la chaleur, pas de l'électricité.

29. Comment vérifier les chiffres d'un rapport Power BI ?

    - [ ] En actualisant deux fois le rapport
    - [ ] En changeant le type de graphique
    - [x] Par un calcul indépendant, dans un tableur ou à la main sur un total

    > Une actualisation rejoue les mêmes étapes, donc les mêmes erreurs.

30. Que met-on sur la page de **définitions** d'un rapport ?

    - [ ] Les KPI et les décisions
    - [ ] Les graphiques détaillés
    - [x] La façon de calculer chaque KPI et les données retirées

    > La synthèse porte les KPI et les décisions, la page de détail porte les graphiques qui les justifient.

</div>
