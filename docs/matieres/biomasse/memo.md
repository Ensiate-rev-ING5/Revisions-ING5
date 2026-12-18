---
matiere: biomasse
type: memo
description: "L'essentiel de la biomasse sur une page : bases, PCI, air, gazéification, méthanisation, pièges, à imprimer."
ia: true
---
# Fiche mémo : biomasse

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

## Les bases

- ar = brut, sec, daf = sec cendres exclues ; $w$ = humidité, $a$ = cendres (base brute).
- $x_{sec} = x_{ar} / (1 - w)$ ; $x_{daf} = x_{ar} / (1 - w - a)$ ; $x_{daf} = x_{sec} / (1 - a_{sec})$.
- Réflexe : raisonner sur **100 kg brut** ($w$ kg d'eau, $a$ kg de cendres, le reste en daf).

## Massique → molaire

- $n_i = x_i / M_i$ avec $M_C = 12$, $M_H = 1$, $M_O = 16$, $M_N = 14$, $M_S = 32$ g/mol.
- Formule $\mathrm{CH_xO_y}$ : $x = n_H / n_C$, $y = n_O / n_C$.
- En moles, H pèse lourd (≈ 45 % des moles) : c'est normal.

## PCI et débit

- $PCI_{ar} = PCI_{daf}\,(1 - w - a) - L_v\,w$, avec $L_v \approx 2{,}25$ MJ/kg.
- $\dot m = P / PCI_{ar}$ ; $\dot V = \dot m / \rho_{vrac}$ ; $V_{stock} = \dot V \times \Delta t$.
- Séchage : $P = \dot m\,w\,L_v$. 1 tep = 41 868 MJ ; 1 kWh = 3,6 MJ.

## Air stœchiométrique

- $\mathrm{CH_xO_y} + (1 + x/4 - y/2)\,\mathrm{O_2} \rightarrow \mathrm{CO_2} + (x/2)\,\mathrm{H_2O}$
- $n_{air} = n_{O_2} / 0{,}21$ ; $m_{air} = m_{O_2} / 0{,}232$ ; 22,4 L/mol (0 °C, 1 atm).

## Gazéification

- Endothermiques : C + H₂O (+118,5 kJ/mol), C + CO₂ (+159,5), reformage du CH₄ (+206).
- Exothermiques : C + O₂ (−393,5), CO-shift CO + H₂O → CO₂ + H₂ (−41,1).
- $P = \dot n \times \Delta H$ ; **4 H₂ par CH₄** (reformage + CO-shift).
- Co-courant : moins de goudrons. Contre-courant : accepte l'humide, plus de goudrons.

## Méthanisation

- 1 kg de DCO → **0,35 Nm³ de CH₄** au maximum ; $n_{CH_4} = n_{O_2}(DCO) / 2$.
- PSM optimiste (compte la lignine, non digérée) ; la référence est le test PMB.
- Mésophile 30-40 °C (le plus utilisé), thermophile 50-65 °C.
- FOS/TAC trop haut = acidification ; soufre → H₂S ; siloxanes → silice.

## Hydrogène et hectare

- $n_{H_2} = E_{élec} / \Delta G$, $\Delta G = 237$ kJ/mol ; $V = nRT/P$.
- $E = \text{productivité} \times PCI \times \eta$ ; PV : $E = G \times S \times \eta \times (1 - \text{pertes})$.

## Pièges

- Écrire la base (ar, sec, daf) à côté de chaque valeur.
- Ne pas oublier $-L_v\,w$ dans le PCI brut.
- Silo : masse volumique **vrac**, pas celle du bois massif.
- Bois sec et ligneux → voie **thermique**, pas méthanisation.
- Huile végétale pure : à estérifier ou hydrotraiter avant un moteur.
- Étude de cas : classer la biomasse, chiffrer le gisement (masse × PCI), 2 ou 3 procédés argumentés, conclure.

</div>
