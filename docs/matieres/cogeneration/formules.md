---
matiere: cogeneration
type: formules
description: "Rendements électrique, thermique et global, économie d'énergie primaire (PES), récupération sur les fumées."
ia: true
---
# Formules et calculs : cogénération

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## Rendements

!!! formule "Rendement électrique et thermique"

    $$
    \eta_e = \frac{W_e}{E_f} \qquad \eta_{th} = \frac{Q_{th}}{E_f}
    $$

    $E_f$ : énergie du combustible en **PCI**, $W_e$ : électricité produite, $Q_{th}$ : chaleur utile récupérée.

!!! formule "Rendement global"

    $$
    \eta_g = \frac{W_e + Q_{th}}{E_f} = \eta_e + \eta_{th}
    $$

!!! formule "Rapport chaleur / électricité"

    $$
    R = \frac{Q_{th}}{W_e} = \frac{\eta_{th}}{\eta_e}
    $$

## Économie d'énergie primaire

!!! formule "PES (Primary Energy Savings)"

    $$
    PES = 1 - \frac{1}{\dfrac{\eta_{th}}{\eta_{ref,th}} + \dfrac{\eta_e}{\eta_{ref,e}}}
    $$

    $\eta_{ref,e}$ et $\eta_{ref,th}$ : rendements de référence d'une production séparée (centrale électrique et chaudière).
    Pour le gaz naturel, de l'ordre de 53 % pour l'électricité et 90 % pour la chaleur. Les valeurs officielles sont fixées par le règlement délégué (UE) 2015/2402 : vérifie celles utilisées en cours.

**Cogénération à haut rendement** : PES ≥ 10 % pour une unité de 1 MWe ou plus ; PES > 0 pour la petite cogénération et la micro-cogénération.

## Récupération de chaleur

!!! formule "Chaleur récupérable sur des fumées ou un fluide"

    $$
    P = \dot m \times c_p \times (T_{entrée} - T_{sortie})
    $$

    $\dot m$ en kg/s, $c_p$ en kJ/(kg·K) → $P$ en kW. Pour des fumées, $c_p \approx 1{,}1$ kJ/(kg·K).

!!! formule "Froid produit par absorption"

    $$
    P_{froid} = COP_{abs} \times P_{chaleur}
    $$

## Énergies annuelles

!!! formule "Passer de la puissance à l'énergie"

    $$
    E\ (\text{MWh}) = P\ (\text{MW}) \times \text{durée de fonctionnement (h)}
    $$

## Valeurs à connaître

| Grandeur | Ordre de grandeur |
| --- | --- |
| Rendement global d'une cogénération | 80 à 90 % |
| $\eta_e$ moteur à gaz | 35 à 45 % |
| $\eta_e$ turbine à gaz | 25 à 40 % |
| Durée de fonctionnement visée | 4 000 à 8 000 h/an |
| COP machine à absorption simple effet | ≈ 0,7 |
| Seuil micro-cogénération (UE) | &lt; 50 kWe |
