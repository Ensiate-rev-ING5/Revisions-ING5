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

Clique sur une réponse : la correction et l'explication s'affichent tout de suite. Ton meilleur score est gardé sur cet appareil.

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

4. Avec les mêmes chiffres, quel est le rapport chaleur / électricité $R$ ?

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

</div>
