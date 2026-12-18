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

Clique sur une réponse : la correction et l'explication s'affichent tout de suite. Ton meilleur score est gardé sur cet appareil.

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

</div>
