---
matiere: climatisation
type: quiz
description: "10 questions sur l'air humide, les batteries, l'air neuf, les fluides et les CTA, avec le score et l'explication."
ia: true
---
# Quiz : climatisation et traitement d'air

<div class="onglets-fiches m-batiment" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

Clique sur une réponse : la correction et l'explication s'affichent tout de suite. « Recommencer » tire 10 nouvelles questions parmi les 30 du quiz. Ton meilleur score est gardé sur cet appareil.

<div class="quiz" markdown>

1. À 101 325 Pa, un air a une pression de vapeur de 1 600 Pa. Quelle est son humidité absolue ?

    - [ ] 1,6 g/kg AS
    - [x] environ 10 g/kg AS
    - [ ] environ 16 g/kg AS
    - [ ] 62 g/kg AS

    > $w = 0{,}622 \times P_v / (P - P_v) = 0{,}622 \times 1\,600 / 99\,725 = 0{,}0100$ kg/kg, soit 10 g/kg.

2. Quelle est l'enthalpie d'un air à 20 °C avec $w$ = 10 g/kg ?

    - [ ] 20,1 kJ/kg AS
    - [x] 45,5 kJ/kg AS
    - [ ] 25 040 kJ/kg AS
    - [ ] 2 540 kJ/kg AS

    > $h = 1{,}006 \times 20 + 0{,}010 \times (2\,500 + 1{,}826 \times 20) = 20{,}1 + 25{,}4 = 45{,}5$ kJ/kg. Attention : $w$ en kg/kg, $T$ en °C.

3. Dans quelle formule faut-il mettre la température en **kelvins** ?

    - [ ] L'enthalpie $h$
    - [x] Le volume spécifique $v$
    - [ ] La formule de Cadiergues
    - [ ] L'humidité absolue $w$

    > $v = 462\,(0{,}622 + w)\,T / P$ vient des gaz parfaits : $T$ en K. L'enthalpie prend $T$ en °C.

4. On mélange 1 kg/s d'air à 4 g/kg et 3 kg/s d'air à 8 g/kg. Quelle humidité absolue du mélange ?

    - [ ] 6 g/kg
    - [x] 7 g/kg
    - [ ] 12 g/kg
    - [ ] 5 g/kg

    > $w_m = (1 \times 4 + 3 \times 8) / (1 + 3) = 28 / 4 = 7$ g/kg : moyenne pondérée par les débits d'air sec.

5. La surface d'une batterie froide est **au-dessus** du point de rosée de l'air. Que se passe-t-il ?

    - [x] Refroidissement sec : $w$ ne change pas.
    - [ ] L'air se déshumidifie et il faut un bac à condensats.
    - [ ] L'air s'humidifie.

    > Pas de condensation au-dessus de la rosée. En dessous, l'air se déshumidifie.

6. Une batterie chauffe 10 000 m³/h d'air de 6 à 26 °C. Quelle puissance environ ?

    - [ ] 20 kW
    - [x] 67 kW
    - [ ] 240 kW
    - [ ] 240 000 kW

    > $P = q_v \times \rho \times c_p \times \Delta T / 3\,600 = 10\,000 \times 1{,}2 \times 1 \times 20 / 3\,600 \approx 67$ kW.

7. Plusieurs règles d'air neuf s'appliquent à un local (par personne, par m²). Quel débit retient-on ?

    - [ ] La moyenne des règles
    - [ ] La plus faible
    - [x] La plus élevée
    - [ ] Le débit soufflé total

    > On calcule chaque règle et on garde le maximum. Le débit soufflé ne remplace pas l'air neuf.

8. Pièce de 30 m² sous 2,7 m, VMC de 120 m³/h, fluide R410A (QLMV = 0,42 kg/m³). Quelle charge maximale ?

    - [ ] 34 kg
    - [x] environ 47 kg
    - [ ] 84 kg
    - [ ] 12,6 kg

    > $V = S \times HSP + Q_{VMC}/4 = 81 + 30 = 111$ m³, puis $M_{max} = 0{,}42 \times 111 \approx 46{,}6$ kg.

9. Quelle est la valeur maximale du SFPint imposée par l'Écoconception (ErP 2018) ?

    - [ ] 23 W/(m³/s)
    - [x] 230 W/(m³/s)
    - [ ] 1 250 W/(m³/s)
    - [ ] 2 300 W/(m³/s)

    > SFP bas = bon. Une CTA plus grosse a moins de pertes de charge, donc un SFP plus bas, mais coûte plus cher à l'achat.

10. Pour un bureau en catégorie II (EN 16798-1), quelle plage de PMV vise-t-on ?

    - [ ] −0,2 à +0,2
    - [x] −0,5 à +0,5
    - [ ] −1 à +1
    - [ ] 0 à +3

    > Catégorie II : PMV −0,5 à +0,5 et PPD inférieur à 10 %. La catégorie I est plus exigeante (±0,2).

11. Quel pourcentage d'insatisfaits reste-t-il quand le PMV vaut 0 ?

    - [ ] 0 %
    - [x] environ 5 %
    - [ ] environ 10 %
    - [ ] environ 25 %

    > Même au confort optimal, le PPD ne descend pas sous 5 %.

12. Quelle catégorie d'air fourni vise-t-on pour des bureaux en occupation permanente ?

    - [ ] SUP 1
    - [x] SUP 2
    - [ ] SUP 4
    - [ ] SUP 5

    > SUP 2 correspond à une occupation permanente : PM2,5 ≤ 5 et PM10 ≤ 10 µg/m³. SUP 1 vise l'hôpital ou la salle blanche.

13. Un bureau accueille 12 personnes. Avec 25 m³/h par personne (Code du travail), quel débit d'air neuf ?

    - [ ] 216 m³/h
    - [ ] 250 m³/h
    - [x] 300 m³/h
    - [ ] 720 m³/h

    > $12 \times 25 = 300$ m³/h. Il faut ensuite comparer aux autres règles applicables et retenir la valeur la plus élevée.

14. Que permet un DRV **3 tubes** par rapport à un 2 tubes ?

    - [ ] De se passer de fluide frigorigène
    - [ ] De faire du free cooling
    - [x] De faire du froid et du chaud en même temps, avec récupération d'énergie
    - [ ] De supprimer les unités intérieures

    > C'est utile à l'intersaison, quand certaines zones demandent du chaud et d'autres du froid. Il coûte 30 à 50 % plus cher.

15. Pourquoi le système à double gaine est-il dit « destructeur d'énergie » ?

    - [x] On mélange de l'air chaud et de l'air froid qu'on a tous les deux payés.
    - [ ] Les deux gaines ont trop de fuites.
    - [ ] Il fonctionne sans régulation.

    > Air chaud à 35 °C et air froid à 16 °C se mélangent dans la boîte de mélange. Le débit variable évite ce gaspillage.

16. Pourquoi alimente-t-on une poutre climatique en eau à 14/16 °C, et pas à 7/12 °C ?

    - [ ] Pour augmenter sa puissance
    - [x] Pour éviter la condensation, car elle n'a pas de bac à condensats
    - [ ] Pour réduire le bruit
    - [ ] Pour pouvoir faire du chauffage

    > Avec une eau plus froide, la surface passerait sous le point de rosée de l'air.

17. Une poutre active reçoit 100 m³/h d'air primaire et entraîne 300 m³/h d'air du local. Quel est son taux d'induction ?

    - [ ] 0,33
    - [ ] 3
    - [x] 4
    - [ ] 400

    > Taux = $(Q_{primaire} + Q_{secondaire}) / Q_{primaire} = (100 + 300) / 100 = 4$. Il est bien entre 3 et 6.

18. À 20 °C, la pression de vapeur vaut 1 200 Pa et la pression saturante 2 400 Pa. Quelle est l'humidité relative ?

    - [ ] 20 %
    - [x] 50 %
    - [ ] 60 %
    - [ ] 200 %

    > $HR = 100 \times P_v / P_{sat} = 100 \times 1\,200 / 2\,400 = 50$ %.

19. Que se passe-t-il lors d'une humidification **adiabatique** ?

    - [ ] La température monte et l'enthalpie aussi.
    - [ ] La température est constante et l'enthalpie monte.
    - [x] La température baisse et l'enthalpie reste à peu près constante.
    - [ ] L'humidité absolue ne change pas.

    > L'eau s'évapore en prenant la chaleur de l'air. À la vapeur, au contraire, la température reste presque constante.

20. Dans quel ordre se rangent toujours ces trois températures d'un air ?

    - [ ] T sèche ≤ T humide ≤ T rosée
    - [x] T rosée ≤ T humide ≤ T sèche
    - [ ] T humide ≤ T rosée ≤ T sèche

    > Les trois sont égales quand l'air est saturé (HR = 100 %).

21. Une CTA absorbe 600 W pour un débit de 2 m³/s. Quel est son SFP ?

    - [ ] 150 W/(m³/s)
    - [x] 300 W/(m³/s)
    - [ ] 1 200 W/(m³/s)
    - [ ] 0,003 W/(m³/s)

    > $SFP = P_{abs} / Q = 600 / 2 = 300$ W/(m³/s). Plus il est bas, mieux c'est.

22. Que se passe-t-il si on choisit une CTA de taille supérieure pour le même débit ?

    - [ ] La vitesse d'air et le SFP augmentent.
    - [x] La vitesse d'air et le SFP baissent, mais l'investissement monte.
    - [ ] Rien ne change, à part l'encombrement.

    > C'est pour cela qu'on compare les tailles sur 10 ans, en coût global.

23. L'air extrait est à 20 °C, l'air neuf entre à 0 °C et sort du récupérateur à 14 °C. Quelle est l'efficacité sensible ?

    - [ ] 30 %
    - [ ] 43 %
    - [x] 70 %
    - [ ] 140 %

    > $\varepsilon = (T_{22} - T_{21}) / (T_{11} - T_{21}) = (14 - 0) / (20 - 0) = 70$ %.

24. Les gaines d'air neuf et d'air extrait sont éloignées l'une de l'autre. Quel récupérateur choisir ?

    - [ ] À plaques
    - [ ] Rotatif (roue)
    - [ ] À caloduc
    - [x] À batteries d'eau glycolée

    > C'est le seul qui accepte des gaines éloignées, et le bon choix si les flux doivent être totalement séparés. Son efficacité est plus faible (40 à 50 %).

25. Quel récupérateur peut transférer aussi l'humidité ?

    - [x] La roue (version hygroscopique)
    - [ ] Les plaques
    - [ ] Le caloduc
    - [ ] Les batteries d'eau glycolée

    > En contrepartie, elle présente un risque de mélange entre air neuf et air vicié, d'où le secteur de purge.

26. Quelle est la concentration de CO₂ à ne pas dépasser dans un local à pollution non spécifique, hors tolérance ?

    - [ ] 400 ppm
    - [x] 1 000 ppm
    - [ ] 2 500 ppm
    - [ ] 5 000 ppm

    > 1 000 ppm, avec une tolérance jusqu'à 1 300 ppm.

27. À quelle distance minimale d'une source de pollution place-t-on une prise d'air neuf ?

    - [ ] 2 m
    - [ ] 4 m
    - [x] 8 m
    - [ ] 20 m

    > Au moins 8 m de toute source de pollution.

28. Comment l'air est-il soufflé en diffusion **par déplacement**, pour rafraîchir ?

    - [ ] Au plafond, à grande vitesse
    - [x] En partie basse, à 0,2-0,6 m/s et un peu sous la température ambiante
    - [ ] Au plafond, plus chaud que l'ambiance
    - [ ] Par des buses à longue portée

    > L'écart est de 0 à 6 °C sous l'ambiance. Les polluants ne traversent la zone occupée qu'une seule fois.

29. Qu'est-ce que l'effet Coanda ?

    - [ ] La chute de l'air froid dans la zone d'occupation
    - [ ] Le bruit d'un jet d'air dans une grille
    - [x] Le jet d'air qui « colle » au plafond ou à la paroi, ce qui augmente sa portée

    > Sans cet effet, la portée est nettement réduite. La chute d'air froid s'appelle la « douche froide ».

30. Quelle est l'estimation rapide de la puissance froide pour 40 m² de bureaux (hors forte densité) ?

    - [ ] 280 W
    - [ ] 1,4 kW
    - [x] 2,8 kW
    - [ ] 7 kW

    > Environ 70 W/m² : $70 \times 40 = 2\,800$ W. On passe à 100 W/m² pour un fort éclairage ou une forte densité humaine.

</div>
