---
matiere: climatisation
type: memo
description: "Le traitement d'air sur une page : air humide, bilans, batteries, air neuf, fluides, CTA, diffusion, à imprimer."
ia: true
---
# Fiche mémo : climatisation et traitement d'air

<div class="onglets-fiches m-batiment" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

[:material-printer-outline: Imprimer cette fiche](#){ .bouton-imprimer }

<div class="memo" markdown>

## Air humide (tout par kg d'air sec)

- $w = 0{,}622\,P_v / (P - P_v)$ en kg/kg (tableaux en g/kg : diviser par 1 000).
- $HR = 100\,P_v / P_{sat}(T)$ ; rosée : $P_v = P_{sat}(T_{rosée})$.
- $h = 1{,}006\,T + w\,(2\,500 + 1{,}826\,T)$, $T$ en **°C**.
- $v = 462\,(0{,}622 + w)\,T / P$, $T$ en **K** ; $\dot m = q_v / v$.
- Cadiergues : $\log_{10} P_{sat} = 7{,}625\,t / (241 + t) + 2{,}7877$ ($P_{sat}(20\ °C) \approx 2\,355$ Pa).

## Évolutions

- Pente : $\gamma = (h_s - h_e) / (w_s - w_e)$ ; $FCS = Q / (Q + \dot m_w L)$, $L = 2\,500$ kJ/kg.
- Soufflage : $\dot m_{sf} = (Q + \dot m_w h_w) / (h_L - h_{sf})$, $h_w \approx 2\,550$ kJ/kg.
- Mélange : $w_m = \sum \dot m_i w_i / \sum \dot m_i$ (idem pour $h$).
- Batterie sèche : $Q = \dot m\,(h_s - h_e)$, $w$ constant.
- Batterie froide humide : $E = (h_1 - h_2)/(h_1 - h_s)$ ; condensats $\dot m\,(w_1 - w_2)$.
- Vapeur : $w_2 = w_1 + \dot m_w / \dot m$ ; adiabatique : $h$ constante.
- Batterie (sensible) : $P = q_v \times 1{,}2 \times \Delta T / 3\,600$ (kW, $q_v$ en m³/h).

## Air neuf et confort

- $Q_{AN} = \max$ des règles (par personne, par m², par local). Bureaux 25 m³/h/pers (Code du travail).
- EN 16798-1 : catégorie II = PMV −0,5 à +0,5, PPD &lt; 10 % ; PPD minimum 5 % à PMV = 0.
- Taux de brassage : $Q = \text{taux} \times V$ (bloc opératoire > 50 vol/h).

## Fluides frigorigènes

- R410A (A1) : $M_{max} = 0{,}42 \times V$, avec $V = S \times HSP + Q_{VMC}/4$.
- R32 (A2L) : $M_{max} = 2{,}5 \times LFL^{5/4} \times h_0 \times A^{1/2}$, $LFL = 0{,}307$ kg/m³.
- Charge totale = charge usine + $\sum L_i f_i$ + forfaits.

## Unités intérieures et diffusion

- Prédimensionnement : 70 W/m² (100 W/m² si forte densité).
- Soufflage froid 12 à 14 °C (eau 7/12) ; écart max 8 K (simple déflexion) à 14 K (bon plafonnier).
- $L_P = L_W - (9 \text{ à } 12)$ dB(A).
- Induction = $(Q_p + Q_s)/Q_p$ (poutre active 3 à 6) ; Coanda : portée × 2.

## CTA

- $SFP = P_{abs} / Q$, max **230 W/(m³/s)** (ErP 2018) ; plus grosse CTA = SFP plus bas.
- Coût global 10 ans = invest + $P_{abs} \times h \times 10 \times$ tarif.
- Récupérateur : $\varepsilon = (T_{22} - T_{21}) / (T_{11} - T_{21})$.
- Siphon en dépression : $H_1 > p + 15$ mm, $H_2 > p/2$ (1 mmCE = 9,81 Pa).

## Pièges

- °C pour $h$, K pour $v$ ; $w$ en kg/kg dans les formules.
- Batterie au-dessus de la rosée = sèche ; en dessous = condensats.
- Le débit soufflé n'est pas le débit d'air neuf.

</div>
