---
matiere: cogeneration
type: quiz
description: "10 questions pour vérifier que tu as compris la cogénération, avec le score et l'explication de chaque réponse."
ia: true
---
# Quiz : cogénération

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

Clique sur une réponse : la correction et l'explication s'affichent tout de suite. « Recommencer » tire 10 nouvelles questions parmi les 40 du quiz. Ton meilleur score est gardé sur cet appareil.

<div class="quiz" markdown>

1. D'où vient l'intérêt énergétique d'une cogénération ?

    - [ ] Elle a un meilleur rendement électrique qu'une centrale classique.
    - [x] Elle récupère la chaleur qu'une production d'électricité seule perdrait.
    - [ ] Elle consomme un combustible moins cher.
    - [ ] Elle fonctionne sans pertes.

    > On produit électricité et chaleur avec le même combustible. Le rendement électrique n'est pas meilleur, mais la chaleur n'est plus jetée.

2. Sur quel pouvoir calorifique les rendements de cogénération sont-ils exprimés ?

    - [x] Le PCI
    - [ ] Le PCS
    - [ ] Indifféremment l'un ou l'autre

    > Les rendements sont donnés sur PCI. Une facture de gaz est en PCS : il faut convertir ($PCS \approx 1{,}11 \times PCI$ pour le gaz naturel).

3. Un moteur consomme 2,5 MW de gaz (PCI) et produit 1 MW d'électricité et 1,125 MW de chaleur utile. Quel est son rendement global ?

    - [ ] 40 %
    - [ ] 45 %
    - [x] 85 %
    - [ ] 113 %

    > $\eta_g = (W_e + Q_{th}) / E_f = (1 + 1{,}125) / 2{,}5 = 0{,}85$, soit 85 %.

4. Un moteur produit 1 MW d'électricité et 1,125 MW de chaleur utile. Quel est son rapport chaleur / électricité $R$ ?

    - [ ] 0,89
    - [x] 1,125
    - [ ] 2,5
    - [ ] 0,4

    > $R = Q_{th} / W_e = 1{,}125 / 1 = 1{,}125$.

5. Quel est l'ordre de grandeur du rendement électrique d'un moteur à gaz ?

    - [ ] 10 à 20 %
    - [x] 35 à 45 %
    - [ ] 60 à 70 %
    - [ ] 80 à 90 %

    > Un moteur à gaz a un rendement électrique de 35 à 45 %, une turbine à gaz de 25 à 40 %. 80 à 90 %, c'est le rendement global.

6. Sur quoi dimensionne-t-on une cogénération ?

    - [ ] Sur la pointe de besoin électrique
    - [ ] Sur la pointe de besoin de chaleur
    - [x] Sur le besoin de chaleur de base, lu sur la monotone de chaleur
    - [ ] Sur la puissance du raccordement électrique

    > Une machine trop grosse tourne peu d'heures ou jette sa chaleur. On vise la chaleur de base pour fonctionner 4 000 à 8 000 h/an.

7. Pourquoi utilise-t-on le PES plutôt que le seul rendement global ?

    - [ ] Parce que le rendement global est toujours faux.
    - [x] Parce que le rendement global compte 1 kWh d'électricité comme 1 kWh de chaleur, alors que l'électricité a plus de valeur.
    - [ ] Parce que le PES ne dépend pas du combustible.

    > Le PES compare à une production séparée, en pondérant chaque production par son rendement de référence.

8. À partir de quel PES une cogénération d'au moins 1 MWe est-elle dite « à haut rendement » ?

    - [ ] PES > 0 %
    - [ ] PES ≥ 5 %
    - [x] PES ≥ 10 %
    - [ ] PES ≥ 25 %

    > 10 % pour 1 MWe et plus. Pour la petite et la micro-cogénération, un PES positif suffit.

9. Une machine à absorption simple effet reçoit 500 kW de chaleur. Quel froid produit-elle environ ?

    - [ ] 150 kW
    - [x] 350 kW
    - [ ] 500 kW
    - [ ] 2 000 kW

    > $P_{froid} = COP_{abs} \times P_{chaleur} \approx 0{,}7 \times 500 = 350$ kW. C'est le principe de la trigénération.

10. Une cogénération de 1 MWe tourne 6 000 h dans l'année. Quelle électricité produit-elle ?

    - [ ] 6 MWh
    - [ ] 600 MWh
    - [x] 6 000 MWh
    - [ ] 1 MW

    > $E = P \times t = 1 \text{ MW} \times 6\,000 \text{ h} = 6\,000$ MWh. Une puissance fois une durée donne une énergie.

11. Une cogénération a un rendement global de 85 % et un rendement électrique de 40 %. Quel est son rendement thermique ?

    - [ ] 34 %
    - [x] 45 %
    - [ ] 47 %
    - [ ] 125 %

    > $\eta_g = \eta_e + \eta_{th}$, donc $\eta_{th} = 85 - 40 = 45$ %.

12. Un moteur de 1 MW électrique a un rendement électrique de 40 %. Quelle puissance de gaz (PCI) consomme-t-il ?

    - [ ] 0,4 MW
    - [ ] 1,4 MW
    - [x] 2,5 MW
    - [ ] 4 MW

    > $E_f = W_e / \eta_e = 1 / 0{,}40 = 2{,}5$ MW.

13. Une facture indique 1 110 MWh PCS de gaz naturel. Quelle énergie prendre pour calculer un rendement ?

    - [x] 1 000 MWh PCI
    - [ ] 1 110 MWh PCI
    - [ ] 1 232 MWh PCI

    > $PCS \approx 1{,}11 \times PCI$, donc $PCI = 1\,110 / 1{,}11 = 1\,000$ MWh.

14. Qu'est-ce que la monotone de chaleur ?

    - [ ] La courbe de température extérieure sur l'année
    - [x] Les puissances de chaleur appelées sur l'année, classées de la plus forte à la plus faible
    - [ ] La production mensuelle de la chaudière
    - [ ] La courbe de rendement de la machine

    > Elle permet de lire la puissance de base, celle qui est appelée un grand nombre d'heures.

15. Qui assure les pointes de besoin de chaleur sur un site équipé d'une cogénération ?

    - [ ] La cogénération, surdimensionnée pour cela
    - [ ] Le réseau électrique
    - [x] Des chaudières d'appoint

    > La cogénération couvre la base. La dimensionner sur la pointe la ferait tourner trop peu d'heures.

16. Qu'est-ce que la trigénération ?

    - [ ] Une cogénération avec trois moteurs
    - [ ] La production d'électricité à partir de trois combustibles
    - [x] La production d'électricité, de chaleur et de froid

    > Le froid vient d'une machine à absorption alimentée par la chaleur de la cogénération, utile en été.

17. Quelle durée annuelle de fonctionnement vise-t-on en général ?

    - [ ] 500 à 1 000 h
    - [ ] 1 500 à 2 500 h
    - [x] 4 000 à 8 000 h

    > Il faut un grand nombre d'heures pour rentabiliser la machine, d'où le dimensionnement sur la base.

18. À partir de quelle puissance une unité n'est-elle **plus** une micro-cogénération au sens européen ?

    - [ ] 5 kWe
    - [x] 50 kWe
    - [ ] 1 MWe
    - [ ] 10 MWe

    > La micro-cogénération est en dessous de 50 kWe : logement, petit tertiaire.

19. Des fumées ($\dot m$ = 2 kg/s, $c_p$ = 1,1 kJ/(kg·K)) passent de 500 à 150 °C. Quelle puissance récupère-t-on ?

    - [ ] 330 kW
    - [x] 770 kW
    - [ ] 1 100 kW
    - [ ] 1 430 kW

    > $P = \dot m \times c_p \times \Delta T = 2 \times 1{,}1 \times (500 - 150) = 770$ kW.

20. Une cogénération a $\eta_e$ = 40 % et $\eta_{th}$ = 45 %. Avec des références de 53 % et 90 %, quel est son PES ?

    - [ ] environ 5 %
    - [ ] environ 15 %
    - [x] environ 20 %
    - [ ] environ 85 %

    > $PES = 1 - 1 / (0{,}45/0{,}90 + 0{,}40/0{,}53) = 1 - 1/1{,}255 \approx 0{,}20$. Elle est donc à haut rendement.

21. Quelle condition de PES s'applique à une **petite** cogénération pour être à haut rendement ?

    - [x] PES > 0
    - [ ] PES ≥ 10 %
    - [ ] PES ≥ 50 %

    > Le seuil de 10 % ne vaut qu'à partir de 1 MWe.

22. Que se passe-t-il si une partie de la chaleur produite n'est pas consommée ?

    - [ ] Rien, elle est injectée sur le réseau électrique.
    - [ ] Le rendement électrique augmente.
    - [x] Le rendement global s'effondre.

    > L'électricité se vend ou s'injecte, mais la chaleur doit être consommée sur place. C'est pour cela qu'on dimensionne sur la chaleur.

23. Quelle technologie a le rendement électrique le plus **faible** parmi celles-ci ?

    - [ ] Le moteur à gaz
    - [ ] Le cycle combiné
    - [x] La turbine à vapeur

    > De 10 à 25 % pour la turbine à vapeur, contre 35 à 45 % pour le moteur à gaz et 40 à 50 % pour le cycle combiné.

24. Un hôpital a besoin d'eau chaude et d'une puissance électrique de quelques centaines de kW. Quelle technologie est la plus adaptée ?

    - [x] Un moteur à gaz
    - [ ] Un cycle combiné
    - [ ] Une turbine à vapeur de 50 MW

    > Le moteur à gaz va de 50 kW à 10 MW et sa chaleur est récupérée en eau chaude. Le cycle combiné se justifie au-delà de 50 MW.

25. Une industrie a besoin de vapeur. Pourquoi une turbine à gaz convient-elle bien ?

    - [ ] Elle a le meilleur rendement électrique de toutes les technologies.
    - [x] Ses fumées sortent vers 450-550 °C et alimentent une chaudière de récupération.
    - [ ] Elle fonctionne sans combustible.

    > Ces fumées très chaudes permettent de produire de la vapeur, ce que l'eau de refroidissement d'un moteur ne permet pas.

26. Quelle technologie est adaptée à la biomasse solide ou à l'incinération ?

    - [ ] La turbine à gaz
    - [ ] Le moteur à gaz
    - [x] La turbine à vapeur

    > Le combustible brûle dans une chaudière et seule la vapeur passe dans la turbine : tout combustible convient.

27. Une cogénération a $\eta_{th}$ = 50 % et $\eta_e$ = 40 %. Que vaut son rapport chaleur / électricité ?

    - [ ] 0,8
    - [x] 1,25
    - [ ] 0,9
    - [ ] 10

    > $R = \eta_{th} / \eta_e = 50 / 40 = 1{,}25$. Il doit correspondre aux besoins du site.

28. Comment se compare le rendement **électrique** d'une cogénération à celui d'une grande centrale ?

    - [ ] Il est toujours bien meilleur.
    - [x] Il est souvent un peu plus faible.
    - [ ] Il est toujours nul en hiver.

    > Le gain vient de la chaleur qui n'est plus jetée, pas d'une meilleure production d'électricité.

29. À quoi servent $\eta_{ref,e}$ et $\eta_{ref,th}$ dans le calcul du PES ?

    - [ ] À corriger l'effet du climat
    - [ ] À convertir le PCS en PCI
    - [x] À représenter une production séparée : une centrale électrique et une chaudière

    > Pour le gaz naturel, de l'ordre de 53 % pour l'électricité et 90 % pour la chaleur.

30. Un étudiant écrit : « rendement = 6 000 MWh d'électricité / 2,5 MW de gaz ». Quelle est l'erreur ?

    - [ ] Il fallait multiplier au lieu de diviser.
    - [x] Il mélange une énergie (MWh) et une puissance (MW).
    - [ ] Il fallait utiliser le PCS.

    > Un rendement compare deux énergies ou deux puissances, jamais l'une avec l'autre.

31. Lequel de ces équipements **n'est pas** un moteur thermique ?

    - [ ] La micro-turbine
    - [ ] Le moteur Stirling
    - [x] La pile à combustible SOFC
    - [ ] La turbine à vapeur

    > Elle convertit directement l'énergie chimique en électricité. Elle n'est donc pas limitée par Carnot.

32. Quelle machine est à **combustion interne** ?

    - [x] La micro-turbine
    - [ ] Le moteur Stirling
    - [ ] L'ORC

    > C'est une petite turbine à combustion. Le Stirling et l'ORC reçoivent leur chaleur d'une source externe.

33. Une verrerie rejette des fumées à 500 °C et ne veut brûler aucun combustible en plus. Quelle technologie ?

    - [ ] Un moteur à gaz
    - [x] Un ORC
    - [ ] Une turbine à combustion

    > L'ORC valorise une chaleur fatale à température moyenne, grâce à un fluide organique qui bout à basse température.

34. Une ferme isolée possède un méthaniseur. Quelle cogénération choisir ?

    - [ ] Une turbine à vapeur à soutirages
    - [ ] Un cycle combiné
    - [x] Un moteur à gaz alimenté au biogaz

    > Le biogaz est traité (H₂S), et la chaleur sert au digesteur et aux bâtiments.

35. Une raffinerie a besoin de 80 MWe et de vapeur à plusieurs pressions. Quelle solution au gaz ?

    - [ ] Un moteur Stirling
    - [x] Une turbine à combustion, une chaudière de récupération et une turbine à vapeur à soutirages
    - [ ] Une micro-turbine

    > Les soutirages délivrent la vapeur à chaque niveau de pression.

36. Pourquoi une turbine à vapeur peut-elle valoriser des ordures ménagères ?

    - [x] Le combustible brûle dans la chaudière, la turbine ne voit que de la vapeur propre.
    - [ ] Ses aubes résistent aux cendres.
    - [ ] Elle fonctionne à plus haute température qu'une turbine à combustion.

    > Dans une turbine à combustion, les gaz brûlés traversent les aubes : il faut un combustible propre.

37. Que vaut l'**exergie** de 500 kW de chaleur à 80 °C, avec une ambiance à 15 °C ?

    - [ ] 0 kW
    - [x] environ 92 kW
    - [ ] environ 406 kW
    - [ ] 500 kW

    > $Ex = Q \times (1 - T_0/T) = 500 \times (1 - 288{,}15 / 353{,}15) \approx 92$ kW. Les températures sont en kelvins. Trouver 406, c'est les laisser en °C.

38. Une cogénération brûle 4 000 kW et produit 1 600 kW d'électricité et 1 800 kW de chaleur, dont 1 000 kW utilisés. Quel est son rendement global **réel** ?

    - [ ] 40 %
    - [x] 65 %
    - [ ] 85 %

    > $(1\,600 + 1\,000) / 4\,000 = 65$ %. Seule la chaleur valorisée compte : 85 % est le rendement annoncé.

39. Une cogénération fournit de l'eau à 90 °C. Peut-elle couvrir un besoin de vapeur à 180 °C ?

    - [ ] Oui, si la puissance suffit.
    - [ ] Oui, en augmentant le débit d'eau.
    - [x] Non, une chaleur moins chaude ne couvre pas un besoin plus chaud.

    > On compare production et besoin pour chaque niveau de température, pas seulement en puissance.

40. Une cogénération brûle 800 kW et produit 300 kW d'électricité et 360 kW de chaleur. Une chaudière à 90 % donnerait la même chaleur. Quel est le rendement électrique **marginal** ?

    - [ ] 37,5 %
    - [ ] 45 %
    - [x] 75 %
    - [ ] 82,5 %

    > La chaudière seule brûlerait $360 / 0{,}90 = 400$ kW. Le supplément est de 400 kW : $300 / 400 = 75$ %.

</div>
