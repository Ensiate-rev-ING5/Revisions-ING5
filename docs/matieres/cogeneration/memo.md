---
matiere: cogeneration
type: memo
description: "L'essentiel de la cogénération sur une page : rendements, PES, ordres de grandeur et pièges, à imprimer."
ia: true
---
# Fiche mémo : cogénération

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

[:material-printer-outline: Imprimer cette fiche](#){ .bouton-imprimer }

<div class="memo" markdown>

## L'idée

Produire **électricité et chaleur avec un seul combustible**. La chaleur qu'une centrale jetterait est récupérée : on économise de l'énergie primaire par rapport à une production séparée.

## Rendements (sur PCI)

- $\eta_e = W_e / E_f$ et $\eta_{th} = Q_{th} / E_f$
- $\eta_g = (W_e + Q_{th}) / E_f = \eta_e + \eta_{th}$
- $R = Q_{th} / W_e = \eta_{th} / \eta_e$

## Économie d'énergie primaire

$$
PES = 1 - \frac{1}{\dfrac{\eta_{th}}{\eta_{ref,th}} + \dfrac{\eta_e}{\eta_{ref,e}}}
$$

- Références gaz naturel : environ 53 % (électricité) et 90 % (chaleur).
- Haut rendement : PES ≥ 10 % dès 1 MWe ; PES > 0 en petite et micro-cogénération.

## Autres calculs

- Chaleur récupérée : $P = \dot m \times c_p \times (T_{entrée} - T_{sortie})$, avec $c_p \approx 1{,}1$ kJ/(kg·K) pour des fumées.
- Froid par absorption : $P_{froid} = COP_{abs} \times P_{chaleur}$, avec $COP \approx 0{,}7$ en simple effet.
- Énergie : $E\ (\text{MWh}) = P\ (\text{MW}) \times t\ (\text{h})$.

## Ordres de grandeur

- $\eta_g$ : 80 à 90 %
- $\eta_e$ moteur à gaz : 35 à 45 % ; turbine à gaz : 25 à 40 %
- Durée de fonctionnement visée : 4 000 à 8 000 h/an
- Micro-cogénération : moins de 50 kWe

## Pièges

- Facture de gaz en **PCS** : $PCS \approx 1{,}11 \times PCI$, à convertir avant tout rendement.
- Ne pas mélanger **MW** et **MWh** dans un même rapport.
- On dimensionne sur la **chaleur de base** (monotone de chaleur), pas sur l'électricité.
- $\eta_g$ met 1 kWh d'électricité au même niveau que 1 kWh de chaleur : c'est le PES qui juge vraiment.

</div>
