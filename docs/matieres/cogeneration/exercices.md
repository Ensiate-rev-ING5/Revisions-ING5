---
matiere: cogeneration
type: exercices
description: "Bilan d'un moteur à gaz de 1 MWe, calcul du PES, récupération sur fumées de turbine, trigénération."
ia: true
---
# Exercices corrigés : cogénération

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! abstract "Temps estimé pour tout faire : environ 1 h 20"
    Temps pour refaire chaque exercice **sans regarder la correction**, calculatrice en main. C'est une estimation : le premier passage prend souvent plus de temps, le deuxième beaucoup moins.

Cherche chaque question avant d'ouvrir la correction.

## Exercice 1 : moteur à gaz pour un réseau de chaleur

:material-timer-outline: Environ 45 min
{ .duree }

**Données**

- Moteur à gaz de puissance électrique 1 MWe.
- $\eta_e = 40\ \%$ et $\eta_{th} = 45\ \%$ (en PCI).
- Fonctionnement : 6 000 h/an.
- Rendements de référence : $\eta_{ref,e} = 53\ \%$, $\eta_{ref,th} = 90\ \%$.

### Question 1 : puissances

Calcule la puissance du combustible, la puissance thermique récupérée et le rendement global.

!!! info "Données utiles"
    - $P_e = 1$ MWe ; $\eta_e = 0{,}40$ ; $\eta_{th} = 0{,}45$ (en PCI)
    - Puissance du combustible : $P_f = \dfrac{P_e}{\eta_e}$

??? success "Correction"

    $$
    P_f = \frac{P_e}{\eta_e} = \frac{1}{0{,}40} = 2{,}5 \text{ MW PCI}
    $$

    $$
    P_{th} = \eta_{th} \times P_f = 0{,}45 \times 2{,}5 = 1{,}125 \text{ MW}
    $$

    $$
    \eta_g = \eta_e + \eta_{th} = 0{,}40 + 0{,}45 = 85\ \%
    $$

### Question 2 : énergies annuelles

!!! note "Valeurs reprises de la question 1"
    - $P_e = 1$ MW ; $P_{th} = 1{,}125$ MW ; $P_f = 2{,}5$ MW PCI
    - Durée de fonctionnement : $t = 6\,000$ h/an

??? success "Correction"

    Formule : énergie annuelle = puissance × durée de fonctionnement, $E = P \times t$.

    |  | Formule | Calcul | Résultat |
    | --- | --- | --- | --- |
    | Électricité | $E_e = P_e \times t$ | 1 × 6 000 | 6 000 MWh |
    | Chaleur | $E_{th} = P_{th} \times t$ | 1,125 × 6 000 | 6 750 MWh |
    | Gaz consommé | $E_f = P_f \times t$ | 2,5 × 6 000 | 15 000 MWh PCI |

### Question 3 : économie d'énergie primaire

La cogénération est-elle « à haut rendement » ?

!!! note "Valeurs reprises des questions 1 et 2"
    - $\eta_e = 0{,}40$ ; $\eta_{th} = 0{,}45$ ; $\eta_{ref,e} = 0{,}53$ ; $\eta_{ref,th} = 0{,}90$
    - $E_e = 6\,000$ MWh ; $E_{th} = 6\,750$ MWh ; $E_f = 15\,000$ MWh PCI
    - Seuil « haut rendement » : $PES \geq 10$ %

??? success "Correction"

    $$
    PES = 1 - \frac{1}{\dfrac{\eta_{th}}{\eta_{ref,th}} + \dfrac{\eta_e}{\eta_{ref,e}}}
    $$

    $$
    PES = 1 - \frac{1}{\dfrac{0{,}45}{0{,}90} + \dfrac{0{,}40}{0{,}53}} = 1 - \frac{1}{0{,}500 + 0{,}755} = 1 - \frac{1}{1{,}255} = 0{,}203
    $$

    PES ≈ 20 % ≥ 10 % : c'est une cogénération à haut rendement.

    **Vérification par la production séparée**

    - Électricité : $E_{f,e} = E_e / \eta_{ref,e}$ = 6 000 / 0,53 = 11 321 MWh de gaz en centrale.
    - Chaleur : $E_{f,th} = E_{th} / \eta_{ref,th}$ = 6 750 / 0,90 = 7 500 MWh de gaz en chaudière.
    - Total séparé : $E_{sép} = E_{f,e} + E_{f,th}$ = 11 321 + 7 500 = 18 821 MWh, contre 15 000 MWh en cogénération.
    - Économie : $PES = (E_{sép} - E_f) / E_{sép}$ = (18 821 − 15 000) / 18 821 = 20,3 %. On retrouve le même résultat.

## Exercice 2 : chaudière de récupération sur turbine à gaz

:material-timer-outline: Environ 20 min
{ .duree }

Une turbine à gaz rejette 20 kg/s de fumées à 500 °C. Une chaudière de récupération les refroidit à 150 °C. On prend $c_p = 1{,}1$ kJ/(kg·K).

!!! info "Données utiles"
    - $\dot m = 20$ kg/s ; $c_p = 1{,}1$ kJ/(kg·K) ; $T_{entrée} = 500$ °C ; $T_{sortie} = 150$ °C
    - Puissance récupérée : $P = \dot m \, c_p \, \Delta T$ (kJ/s = kW)

??? success "Correction"

    $$
    P = \dot m \, c_p \, \Delta T = 20 \times 1{,}1 \times (500 - 150) = 7\,700 \text{ kW} = 7{,}7 \text{ MW}
    $$

    On ne descend pas beaucoup plus bas que 120-150 °C en sortie, pour éviter la condensation acide dans la cheminée (sauf avec un condenseur prévu pour).

## Exercice 3 : passer en trigénération l'été

:material-timer-outline: Environ 15 min
{ .duree }

En été, la chaleur du moteur de l'exercice 1 (1,125 MW) alimente une machine à absorption de COP 0,7. Quelle puissance froid obtient-on ?

!!! note "Valeur reprise de l'exercice 1"
    - Puissance thermique du moteur : $P_{th} = 1{,}125$ MW (question 1)
    - Machine à absorption : $P_{froid} = COP \times P_{th}$ avec $COP = 0{,}7$

??? success "Correction"

    $$
    P_{froid} = COP \times P_{th} = 0{,}7 \times 1{,}125 = 0{,}79 \text{ MW} \approx 790 \text{ kW}
    $$
