---
matiere: traitement-eaux-sols
type: memo
description: "Le traitement de l'eau et du sol sur une page : décantation, TH, filtration, fluidisation, phytoremédiation, à imprimer."
ia: true
---
# Fiche mémo : traitement de l'eau et du sol

<div class="onglets-fiches m-environnement" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

[:material-printer-outline: Imprimer cette fiche](#){ .bouton-imprimer }

<div class="memo" markdown>

## Décantation

- $Re_s = V_s\,\rho_f\,d_s / \mu_f$ : laminaire si $Re_s < 1$, turbulent au-delà de 1 000.
- Stokes (laminaire) : $V_s = g\,(\rho_s - \rho_L)\,d_s^2 / (18\,\mu_L)$, puis **vérifier le Reynolds**.
- Même vitesse : $(\rho_1 - \rho_L)\,d_1^2 = (\rho_2 - \rho_L)\,d_2^2$.
- Hazen : $V_s \ge Q / S$.
- $\mu = \nu \times \rho$ ; eau à 10 °C : $\mu = 1{,}306 \times 10^{-3}$ Pa·s.
- Masses volumiques : sable 2 650, matière organique 1 200, floc 1 004, graisse 930 kg/m³.
- Concentrations en solide : 1,5-3 %, 5-10 %, 30-35 %.

## Dureté (TH)

- $[X] = C\ (\text{g/L}) / M$ ; $M_{Ca} = 40{,}1$, $M_{Mg} = 24{,}3$ g/mol.
- $TH\ (°F) = ([Ca^{2+}] + [Mg^{2+}]) \times 10^4$ (1 °F = 10⁻⁴ mol/L).

## Filtration

- $t/V = a\,V + b$ ; $a = \mu R_G W / (2\,\Delta P\,A^2)$ (A **au carré**) ; $b = \mu R_F / (\Delta P\,A)$.
- Sur un essai : $a = (t_2/V_2 - t_1/V_1)/(V_2 - V_1)$ ; $b = t/V - aV$.
- $W = [C_s] \times \rho_F$ (8 g/kg → 8 kg/m³).
- Fin de filtration ($R_F = 0$) : $Q_v = \Delta P\,A^2 / (\mu R_G W V_F)$ ; lavage $t_L = V_L / Q_v$.
- Débit constant : $\Delta P = \mu R_G W Q_v^2\,t / A^2$.
- Cycle : $t_c = t_F + t_L + N$ ; $P_j = 86\,400 / t_c \times V_{cycle}$.

## Fluidisation

- **Par cœur** : $Ar = \rho_g\,(\rho_p - \rho_g)\,d_p^3\,g / \mu_g^2$.
- $Re_{mf} = \sqrt{C_1^2 + C_2 Ar} - C_1$ ; $U_{mf} = Re_{mf}\,\mu_g / (\rho_g d_p)$.
- $Re_t = \sqrt{3\,Ar}$ (grosses particules) ou $Ar/18$ si $Re_t < 1$ ; $U_t = Re_t\,\mu_g / (\rho_g d_p)$.
- $\Delta P_f = \sum (\rho_p - \rho_g)(1 - \varepsilon)\,g\,Z$.
- Air : $\rho = 3{,}485 \times 10^{-3} P/T$ ; $\mu = 1{,}46 \times 10^{-6}\,T^{1{,}504}/(T + 120)$, $T$ en **K**.

## Phytoremédiation

- $U = FC \times T \times C$ ; $k = U / M_0$ ; $M = M_0\,e^{-kt}$.
- 90 % éliminés : $t = \ln 10 / k = 2{,}303 / k$.

## Pièges

- 10 µm = $10 \times 10^{-6}$ m, et il est **au cube** dans $Ar$.
- Densité 2,65 → 2 650 kg/m³ ; 70 °C = 343,15 K ; 1 bar = 10⁵ Pa.
- $(1 - \varepsilon)$ dans la perte de pression : c'est la part de solide.
- Filtration en deux phases : $V_T^2 - V_1^2$, pas $(V_T - V_1)^2$.

</div>
