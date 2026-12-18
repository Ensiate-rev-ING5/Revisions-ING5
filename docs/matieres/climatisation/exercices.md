---
matiere: climatisation
type: exercices
description: "13 exercices : air humide, exercice type de soufflage, charge de fluide d'un hôtel, régime d'eau, récupération, siphon, captage et un cas complet de CTA en air mélangé."
ia: true
---
# Exercices corrigés : traitement d'air

<div class="onglets-fiches m-batiment" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! abstract "Temps estimé pour tout faire : environ 3 h 45"
    Temps pour refaire chaque exercice **sans regarder la correction**, calculatrice en main. C'est une estimation : le premier passage prend souvent plus de temps, le deuxième beaucoup moins.

Cherche chaque question avant d'ouvrir la correction. Les exercices 1 à 6 viennent du podcast de révision, les exercices 7 à 12 de la fiche de cours, et l'exercice 13 est un cas complet tiré de notre étude de CTA.

## Exercice 1 : les grandeurs d'un air à 20 °C et 50 % HR

:material-timer-outline: Environ 20 min
{ .duree }

À pression atmosphérique (101 325 Pa), calcule pour un air à 20 °C et 50 % HR : $P_{sat}$, $P_v$, $w$, $h$, $v$ et la température de rosée.

!!! info "Données utiles"
    - $P = 101\,325$ Pa ; $T = 20$ °C ($T_K = 293$ K) ; $HR = 0{,}5$
    - Cadiergues : $\log_{10} P_{sat} = \dfrac{7{,}625\,T}{241 + T} + 2{,}7877$ ($T$ en °C, $P_{sat}$ en Pa)
    - $P_v = HR \times P_{sat}$ ; $w = 0{,}622 \times \dfrac{P_v}{P - P_v}$
    - $h = 1{,}006\,T + w\,(2\,500 + 1{,}826\,T)$ ; $v = 462 \times (0{,}622 + w) \times \dfrac{T_K}{P}$
    - Rosée : température où $P_{sat}(T) = P_v$

??? success "Correction"

    **Pression de vapeur saturante** (Cadiergues)

    $$
    \log_{10} P_{sat} = \frac{7{,}625\,T}{241 + T} + 2{,}7877 = \frac{7{,}625 \times 20}{241 + 20} + 2{,}7877 = 3{,}372 \quad \Rightarrow \quad P_{sat} \approx 2\,355 \text{ Pa}
    $$

    **Pression de vapeur** : $P_v = HR \times P_{sat} = 0{,}5 \times 2\,355 \approx 1\,178$ Pa.

    **Humidité absolue**

    $$
    w = 0{,}622 \times \frac{P_v}{P - P_v} = 0{,}622 \times \frac{1\,178}{101\,325 - 1\,178} \approx 0{,}0073 \text{ kg/kg AS} = 7{,}3 \text{ g/kg AS}
    $$

    **Enthalpie**

    $$
    h = 1{,}006\,T + w\,(2\,500 + 1{,}826\,T) = 1{,}006 \times 20 + 0{,}0073 \times (2\,500 + 1{,}826 \times 20) \approx 38{,}7 \text{ kJ/kg AS}
    $$

    **Volume spécifique**

    $$
    v = 462 \times (0{,}622 + w) \times \frac{T_K}{P} = 462 \times (0{,}622 + 0{,}0073) \times \frac{293}{101\,325} \approx 0{,}84 \text{ m}^3/\text{kg AS}
    $$

    **Rosée** : on cherche $T$ tel que $P_{sat}(T) = 1\,178$ Pa, ce qui donne $T_{rosée} \approx 9$ °C.

## Exercice 2 : mélange de deux airs

:material-timer-outline: Environ 10 min
{ .duree }

On mélange 1 kg/s d'air à 0 °C (3,0 g/kg ; 7,6 kJ/kg) avec 3 kg/s d'air à 20 °C (7,3 g/kg ; 38,7 kJ/kg). Quel est l'état du mélange ?

!!! note "Valeurs reprises de l'exercice 1"
    - L'air à 20 °C / 50 % HR a $w = 7{,}3$ g/kg et $h = 38{,}7$ kJ/kg AS

??? success "Correction"

    $$
    w_m = \frac{\dot m_1 w_1 + \dot m_2 w_2}{\dot m_1 + \dot m_2} = \frac{1 \times 3{,}0 + 3 \times 7{,}3}{4} = 6{,}2 \text{ g/kg}
    $$

    $$
    h_m = \frac{\dot m_1 h_1 + \dot m_2 h_2}{\dot m_1 + \dot m_2} = \frac{1 \times 7{,}6 + 3 \times 38{,}7}{4} = 30{,}9 \text{ kJ/kg}
    $$

    Sur le diagramme, le point de mélange est aux 3/4 du segment en partant de l'air froid, vers 15 °C.

## Exercice 3 : batterie chaude et batterie froide

:material-timer-outline: Environ 15 min
{ .duree }

1. On chauffe 4 kg/s de ce mélange de 30,9 à 51,2 kJ/kg. Puissance de la batterie ?
2. Une batterie froide traite 2 kg/s d'air à 30 °C / 50 % (13,4 g/kg ; 64,5 kJ/kg). Sa surface est à 10 °C (point saturé : 7,7 g/kg ; 29,4 kJ/kg) et son efficacité vaut 80 %. État de sortie, puissance et débit de condensats ?

!!! note "Valeurs reprises de l'exercice 2"
    - Le mélange : $\dot m = 1 + 3 = 4$ kg/s ; $h_1 = 30{,}9$ kJ/kg (point de mélange)
    - Efficacité d'une batterie froide : $x_2 = x_1 - E\,(x_1 - x_{bat})$ pour $x = w$ ou $h$

??? success "Correction"

    **1.** $Q = \dot m\,(h_2 - h_1) = 4 \times (51{,}2 - 30{,}9) \approx 81$ kW, à $w$ constant.

    **2.** Avec $E = 0{,}8$ :

    $$
    w_2 = w_1 - E\,(w_1 - w_{bat}) = 13{,}4 - 0{,}8 \times (13{,}4 - 7{,}7) \approx 8{,}8 \text{ g/kg}
    $$

    $$
    h_2 = h_1 - E\,(h_1 - h_{bat}) = 64{,}5 - 0{,}8 \times (64{,}5 - 29{,}4) \approx 36{,}4 \text{ kJ/kg}
    $$

    Sortie vers 14 °C.

    $$
    Q = \dot m\,(h_1 - h_2) = 2 \times (64{,}5 - 36{,}4) \approx 56 \text{ kW}
    $$

    $$
    \dot m_{cond} = \dot m\,(w_1 - w_2) = 2 \times (13{,}4 - 8{,}8) \approx 9 \text{ g/s}
    $$

## Exercice 4 : humidification

:material-timer-outline: Environ 10 min
{ .duree }

1. On injecte 2 g/kg de vapeur dans un air. Comment évoluent $h$ et $T$ ?
2. Un humidificateur adiabatique d'efficacité 80 % traite un air à 30 °C / 30 % (8,0 g/kg). Sur la droite d'enthalpie constante, la saturation est atteinte vers 17,8 °C et 12,9 g/kg. État de sortie ?

!!! info "Données utiles"
    - Enthalpie de la vapeur injectée : $h_{vapeur} \approx 2\,675$ kJ/kg ; 2 g/kg $= 0{,}002$ kg/kg
    - Humidificateur adiabatique : $w_2 = w_1 + E\,(w_{sat} - w_1)$, à $h$ constant

??? success "Correction"

    **1.** $\Delta h = \Delta w \times h_{vapeur} = 0{,}002 \times 2\,675 \approx +5{,}4$ kJ/kg. La température reste quasi constante : c'est une humidification isotherme.

    **2.** $w_2 = w_1 + E\,(w_{sat} - w_1) = 8{,}0 + 0{,}8 \times (12{,}9 - 8{,}0) \approx 11{,}9$ g/kg, à enthalpie constante. L'air sort vers 20 °C : il s'est refroidi de 10 K en s'humidifiant.

## Exercice 5 : l'exercice type, soufflage d'été

:material-timer-outline: Environ 25 min
{ .duree }

Un local est maintenu à 26 °C / 50 % HR ($w_L \approx 10{,}6$ g/kg ; $h_L \approx 53{,}1$ kJ/kg). Charges sensibles : $Q = 10$ kW. Apports d'eau : $\dot m_w = 2$ g/s. Température de soufflage : 16 °C. Calcule la pente de la droite de soufflage, le FCS, le point de soufflage et le débit soufflé.

!!! info "Données utiles"
    - $Q = 10$ kW ; $\dot m_w = 2$ g/s $= 0{,}002$ kg/s
    - Enthalpie de la vapeur apportée : $h_w \approx 2\,550$ kJ/kg ; chaleur latente $L_v \approx 2\,500$ kJ/kg
    - Volume spécifique de l'air : $v \approx 0{,}84$ m³/kg ; 1 h $= 3\,600$ s
    - Écarts de soufflage admis : ≤ 12 K (diffuseur plafonnier), &lt; 8 K (bouche murale)

??? success "Correction"

    **1. Pente de la droite de soufflage**

    $$
    \gamma = \frac{Q + \dot m_w\,h_w}{\dot m_w} = \frac{10 + 0{,}002 \times 2\,550}{0{,}002} = 7\,550 \text{ kJ/kg}
    $$

    **2. Facteur de chaleur sensible** : la charge latente vaut $Q_L = \dot m_w \times L_v = 0{,}002 \times 2\,500 = 5$ kW, donc

    $$
    FCS = \frac{Q_S}{Q_S + Q_L} = \frac{10}{10 + 5} = 0{,}67
    $$

    **3. Point de soufflage** : sur la droite issue du local, à 16 °C : $w_{sf} \approx 8{,}5$ g/kg et $h_{sf} \approx 37{,}7$ kJ/kg (environ 75 % HR).

    **4. Débit soufflé**

    $$
    \dot m_{sf} = \frac{Q + \dot m_w\,h_w}{h_L - h_{sf}} = \frac{15{,}1}{53{,}1 - 37{,}7} \approx 0{,}98 \text{ kg/s}
    $$

    $$
    q_v = \dot m_{sf} \times v \times 3\,600 \approx 0{,}98 \times 0{,}84 \times 3\,600 \approx 3\,000 \text{ m}^3/\text{h}
    $$

    **5. Vérification** : l'écart de soufflage de 10 K convient à un diffuseur plafonnier (≤ 12 K), pas à une bouche murale (&lt; 8 K). Il reste à vérifier que le débit d'air neuf réglementaire est assuré.

## Exercice 6 : batterie chaude en hiver

:material-timer-outline: Environ 10 min
{ .duree }

On souffle 2 000 m³/h d'air neuf, à réchauffer de 35 K. Puissance de la batterie chaude ?

!!! info "Données utiles"
    - $\rho_{air} = 1{,}2$ kg/m³ ; $c_p = 1{,}006$ kJ/(kg·K) ; $q_v$ en m³/h à diviser par 3 600

??? success "Correction"

    $$
    Q_{bc} = \rho \times \frac{q_v}{3\,600} \times c_p \times \Delta T = 1{,}2 \times \frac{2\,000}{3\,600} \times 1{,}006 \times 35 \approx 23{,}5 \text{ kW}
    $$

## Exercice 7 : charge de fluide d'un hôtel de 60 chambres

:material-timer-outline: Environ 20 min
{ .duree }

Chambre la plus petite : 12 m², hauteur sous plafond 2,5 m, VMC 60 m³/h. 1 500 W de froid par chambre, 100 m de ligne liquide. QLMV du R410A : 0,42 kg/m³ ; LFL du R32 : 0,307 kg/m³ (unité intérieure prise à 2,5 m).

Compare trois solutions : 1 VRV en R410A, 3 VRV en R410A, plusieurs VRV en R32. Faut-il des sécurités supplémentaires ?

!!! info "Données utiles"
    - R410A : $M_{max} = QLMV \times \left(V_{local} + \dfrac{q_{VMC}}{4}\right)$
    - R32 : $M_{max} = 2{,}5 \times LFL^{1{,}25} \times h_0 \times \sqrt{S}$, avec $h_0 = 2{,}5$ m
    - Charge totale = charge de l'unité + longueur de ligne × charge par mètre + charges des unités intérieures (valeurs du catalogue)
    - Puissance totale : 60 chambres × 1,5 kW = 90 kW

??? success "Correction"

    Formules utilisées : $M_{max} = QLMV \times (V_{local} + q_{VMC}/4)$ pour le R410A (où $q_{VMC}/4$ compte le renouvellement d'air), $M_{max} = 2{,}5 \times LFL^{1{,}25} \times h_0 \times \sqrt{S}$ pour le R32, et charge totale = charge usine + charge de la ligne liquide (longueur × charge par mètre) + compléments. On compare la charge totale à $M_{max}$.

    | Cas | Mmax | Puissance et modèle | Charge totale | Conclusion |
    | --- | --- | --- | --- | --- |
    | R410A, 1 VRV | 0,42 × (12 × 2,5 + 60/4) = 0,42 × 45 = 18,9 kg | 90 kW, RXY32U (2 × 16U), 20,8 kg | 20,8 + (100 × 0,26 + 3 + 0 + 6) = 55,8 kg | > 18,9 kg → sécurités obligatoires |
    | R410A, 3 VRV | 18,9 kg | 3 × 30 kW, RXY12U, 6,3 kg | 6,3 + (100/3 × 0,12 + 1 + 2) ≈ 13,3 kg | &lt; 18,9 kg → pas de sécurité additionnelle |
    | R32, multi-VRV | 2,5 × 0,307^1,25 × 2,5 × 12^0,5 ≈ 4,9 kg | RXYSA6 limité à 15,5 kW → 6 VRV, 3,4 kg | 3,4 + 100 × 0,053 = 8,7 kg | > 4,9 kg → détection + alarme + vannes + ventilation |

    À retenir : **fractionner l'installation en plusieurs VRV** fait baisser la charge par circuit sous le seuil.

    !!! note "Arrondi"

        Le calcul exact pour le R32 donne 4,9 kg (la fiche d'origine indiquait 4,8 kg). La conclusion ne change pas.

## Exercice 8 : bureaux, régime d'eau 6/12 °C ou 10/16 °C

:material-timer-outline: Environ 20 min
{ .duree }

Un immeuble compte 40 bureaux de 3 trames de 1,35 m sur 4 m de profondeur. On dimensionne avec le ratio de 70 W/m².

Compare les régimes d'eau 6/12 °C et 10/16 °C (EER 3, 900 h/an, 0,18 €/kWh) : puissance installée, puissance absorbée, investissement et temps de retour. Les puissances et les prix des unités viennent du catalogue utilisé en cours.

!!! info "Données utiles"
    - Trame de 1,35 m, 3 trames, profondeur 4 m ; ratio 70 W/m² ; 40 bureaux
    - Catalogue : 6/12 °C → unité de 1 440 W à 829 €, groupe à 15 289 € ; 10/16 °C → unité de 1 260 W à 864 €, groupe à 14 756 €
    - EER 3 ; 900 h/an ; 0,18 €/kWh

??? success "Correction"

    **Besoin par bureau** : $S = (3 \times 1{,}35) \times 4 = 16{,}2$ m², donc $P = S \times \text{ratio} = 16{,}2 \times 70 = 1\,134$ W. On choisit dans le catalogue l'unité qui couvre ce besoin dans chaque régime d'eau.

    Formules : $P_{inst} = N \times P_{unité}$, $P_{abs} = P_{inst} / EER$, investissement $= N \times \text{prix unité} + \text{groupe}$.

    | Régime d'eau | Puissance froid installée | Pabs groupe (EER 3) | Investissement |
    | --- | --- | --- | --- |
    | 6/12 °C | 1 440 W × 40 = 57,6 kW | 57,6 / 3 = 19,2 kW | 40 × 829 € + 15 289 € = 48 449 € |
    | 10/16 °C | 1 260 W × 40 = 50,4 kW | 50,4 / 3 = 16,8 kW | 40 × 864 € + 14 756 € = 49 316 € |

    Économie $= \Delta P_{abs} \times t \times \text{prix}$ = (19,2 − 16,8) × 900 h × 0,18 €/kWh = **389 €/an** ; RSI $= \Delta\text{investissement} / \text{économie}$ = (49 316 − 48 449) / 389 ≈ **2,2 ans**. Le régime 10/16 °C (sans déshumidification) consomme moins.

## Exercice 9 : récupération de chaleur sur 10 000 m³/h

:material-timer-outline: Environ 15 min
{ .duree }

Air extrait à 22 °C, air extérieur à 6 °C, soufflage à 26 °C. Puissance de la batterie chaude sans récupérateur, puis avec un récupérateur à plaques d'efficacité 50 % ?

!!! info "Données utiles"
    - $q_v = 10\,000$ m³/h ; $\rho = 1{,}2$ kg/m³ ; $c_p \approx 1$ kJ/(kg·K) ; 1 h $= 3\,600$ s
    - Récupérateur : $\Delta T = \varepsilon\,(T_{extrait} - T_{ext})$ avec $\varepsilon = 0{,}5$

??? success "Correction"

    **Sans récupération** : $P = \dfrac{q_v \times \rho \times (T_{sf} - T_{ext})}{3\,600} = 10\,000 \times 1{,}2 \times (26 - 6) / 3\,600 \approx 66$ kW.

    **Avec récupération à 50 %** : l'air neuf gagne $\Delta T = \varepsilon\,(T_{extrait} - T_{ext}) = 0{,}5 \times (22 - 6) = 8$ K et sort à 14 °C.

    $$
    P = \frac{q_v \times \rho \times (T_{sf} - T_{récup})}{3\,600} = \frac{10\,000 \times 1{,}2 \times (26 - 14)}{3\,600} = 40 \text{ kW}
    $$

    Économie : $66 - 40 = 26$ kWh par heure de fonctionnement, soit $26 / 66 \approx 39$ %.

## Exercice 10 : distance d'absorption d'un humidificateur

:material-timer-outline: Environ 10 min
{ .duree }

Vitesse d'air 2 m/s, humidité relative après traitement 60 %. Quelle longueur de caisson faut-il ?

!!! info "Données utiles"
    - Distance d'absorption : $D = v \times \left[0{,}15 + 0{,}18 \times \dfrac{100}{100 - HR}\right]$ ($v$ en m/s, $HR$ en %)

??? success "Correction"

    $$
    D = v \times \left[0{,}15 + 0{,}18 \times \frac{100}{100 - HR}\right] = 2 \times \left[0{,}15 + 0{,}18 \times \frac{100}{100 - 60}\right] = 2 \times (0{,}15 + 0{,}45) = 1{,}2 \text{ m}
    $$

    Si le caisson est plus court, il faut un séparateur de gouttes.

## Exercice 11 : hauteur de siphon

:material-timer-outline: Environ 10 min
{ .duree }

La batterie est en dépression. Pression totale 1 196 Pa, pression dynamique 83 Pa. Hauteurs H1 et H2 du siphon ?

!!! info "Données utiles"
    - $p_{statique} = p_{totale} - p_{dynamique}$ ; 1 mmCE $= 9{,}81$ Pa
    - Siphon en dépression : $H_1 > p_{statique} + 15$ mm et $H_2 > p_{statique} / 2$

??? success "Correction"

    $$
    p_{statique} = p_{totale} - p_{dynamique} = 1\,196 - 83 = 1\,113 \text{ Pa} = \frac{1\,113}{9{,}81} \approx 113 \text{ mmCE}
    $$

    $H_1 > p_{statique} + 15$ mm $= 113 + 15 = 128$ mm, et $H_2 > p_{statique}/2 = 57$ mm : on retient **H1 = 130 mm** et **H2 = 65 mm** ($> p/2$). Prendre la pression avec les filtres encrassés.

## Exercice 12 : captage sur un poste de brasage

:material-timer-outline: Environ 15 min
{ .duree }

Brasage à l'argent : vitesse de captage 0,5 m/s, distance source/capteur 0,2 m. Compare une fente de 0,6 m avec collerette posée sur un plan et une bouche de 0,3 × 0,1 m sans collerette posée sur un plan.

!!! info "Données utiles"
    - $V = 0{,}5$ m/s ; $X = 0{,}2$ m ; 1 m³/s $= 3\,600$ m³/h
    - Fente avec collerette posée sur un plan : $Q = 1{,}6\,L\,X\,V$
    - Bouche sans collerette posée sur un plan : $Q = 0{,}75\,V\,(5X^2 + A)$

??? success "Correction"

    **Fente avec collerette sur un plan** : $Q = 1{,}6\,L\,X\,V = 1{,}6 \times 0{,}6 \times 0{,}2 \times 0{,}5 = 0{,}096$ m³/s ≈ **346 m³/h**.

    **Bouche sans collerette sur un plan** : $Q = 0{,}75\,V\,(5X^2 + A)$ avec $A = 0{,}3 \times 0{,}1 = 0{,}03$ m², soit $Q = 0{,}75 \times (5 \times 0{,}2^2 + 0{,}03) \times 0{,}5 \approx 0{,}086$ m³/s ≈ **310 m³/h**.

    Le débit croît avec $X^2$ : rapprocher le capteur de la source est le moyen le plus efficace de réduire le débit.

## Exercice 13 : cas complet, CTA en air mélangé

:material-timer-outline: Environ 45 min
{ .duree }

*Tiré de notre étude de traitement d'air (projet ING5).* Un local de bureaux est traité par une CTA en air mélangé. Pression : 100 000 Pa.

- Été : intérieur 25 °C / 50 % (9,99 g/kg ; 50,6 kJ/kg), extérieur 32 °C / 50 % (15,13 g/kg ; 70,9 kJ/kg). Charges totales $H = 4$ kW, apports d'eau 0,2 g/s, écart de soufflage 8 K.
- Hiver : intérieur 20 °C / 50 % (7,34 g/kg ; 38,8 kJ/kg), extérieur −5 °C / 90 % (2,26 g/kg ; 0,6 kJ/kg). Déperditions $H = -2$ kW, mêmes apports d'eau.

- Débit d'air neuf : 0,1 kg/s (300 m³/h). Sortie de batterie froide prise à 95 % HR.

- Point de soufflage et débit soufflé en été.
- Part d'air neuf.
- Point de soufflage en hiver (même débit) et état du mélange.
- Puissances de la batterie froide, du réchauffage d'été, de la batterie chaude, débit de condensats et de vapeur.

!!! info "Données utiles"
    - Pente de la droite de soufflage : $\gamma = \dfrac{H}{\dot m_w}$ ; $\dot m_w = 0{,}2$ g/s $= 0{,}2 \times 10^{-3}$ kg/s
    - Débit soufflé : $q_m = \dfrac{H}{h_A - h_S}$ ; part d'air neuf $x = \dfrac{q_{m,AN}}{q_m}$
    - Mélange : $h_M = x\,h_E + (1 - x)\,h_A$ et $w_M = x\,w_E + (1 - x)\,w_A$
    - Batterie : $P = q_m\,|\Delta h|$ ; eau : $\dot m = q_m\,|\Delta w|$

??? success "Correction"

    **1. Été**

    $$
    \gamma = \frac{H}{\dot m_w} = \frac{4}{0{,}2 \times 10^{-3}} = 20\,000 \text{ kJ/kg}
    $$

    $$
    t_S = t_A - \Delta T_{sf} = 25 - 8 = 17 \text{ °C}
    $$

    Sur la droite de soufflage à 17 °C : $w_S = 9{,}52$ g/kg, $h_S = 41{,}2$ kJ/kg (78 % HR).

    $$
    q_m = \frac{H}{h_A - h_S} = \frac{4}{50{,}59 - 41{,}21} = 0{,}426 \text{ kg/s} \approx 1\,300 \text{ m}^3/\text{h}
    $$

    Vérification : $\dot m_w = q_m\,(w_A - w_S) = 0{,}426 \times (9{,}99 - 9{,}52) = 0{,}20$ g/s.

    **2. Air neuf** : $x = q_{m,AN} / q_m = 0{,}1 / 0{,}426 = 23{,}5$ %. C'est ce débit, et pas le débit total, qui fixe la qualité de l'air : il ne doit jamais être réduit.

    **3. Hiver**

    $$
    h_S = h_A - \frac{H}{q_m} = 38{,}75 - \frac{-2}{0{,}426} = 43{,}4 \text{ kJ/kg}
    $$

    $$
    w_S = w_A - \frac{\dot m_w}{q_m} = 7{,}34 - \frac{0{,}2}{0{,}426} = 6{,}87 \text{ g/kg}
    $$

    Soufflage à 25,8 °C, 33 % HR. Mélange :

    $$
    w_M = x\,w_E + (1 - x)\,w_A = 0{,}235 \times 2{,}26 + 0{,}765 \times 7{,}34 = 6{,}15 \text{ g/kg}
    $$

    $$
    h_M = x\,h_E + (1 - x)\,h_A = 0{,}235 \times 0{,}6 + 0{,}765 \times 38{,}75 = 29{,}8 \text{ kJ/kg}
    $$

    Le mélange est à 14,2 °C et 61 % HR. Le segment entre l'air extérieur et l'air intérieur reste sous la courbe de saturation : pas de brouillard dans le caisson.

    **4. Puissances**

    Formules : puissance d'une batterie $P = q_m\,|\Delta h|$, débit d'eau (condensats ou vapeur) $\dot m = q_m\,|\Delta w|$, mélange $h_M = x\,h_E + (1-x)\,h_A$.

    | Élément | Calcul | Résultat |
    | --- | --- | --- |
    | Mélange d'été | 26,7 °C ; 11,20 g/kg ; 55,4 kJ/kg |  |
    | Batterie froide | $0{,}426 \times (55{,}36 - 38{,}06)$ | 7,4 kW |
    | Réchauffage d'été (13,9 → 17 °C) | $0{,}426 \times (41{,}21 - 38{,}06)$ | 1,3 kW |
    | Condensats | $0{,}426 \times (11{,}20 - 9{,}52)$ | 0,71 g/s = 2,6 kg/h |
    | Batterie chaude d'hiver | $0{,}426 \times (41{,}51 - 29{,}80)$ | 5,0 kW |
    | Vapeur | $0{,}426 \times (6{,}87 - 6{,}15)$ | 0,31 g/s = 1,1 kg/h |

    On retient une batterie froide de 8 kW, une batterie chaude de 5 kW (qui sert aussi au réchauffage d'été) et un humidificateur vapeur de 1,5 kg/h. La vapeur, produite à 100 °C, évite le risque de légionelle des humidificateurs adiabatiques.
