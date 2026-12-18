---
matiere: traitement-eaux-sols
type: formules
description: "Stokes, Reynolds, Hazen, TH, équation de filtration t/V = aV + b, nombre d'Archimède, fluidisation, Ergun, phytoremédiation."
ia: true
---
# Formules et calculs : eaux et sols

<div class="onglets-fiches m-environnement" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## Décantation

!!! formule "Nombre de Reynolds de la particule"

    $$
    Re_s = \frac{V_s \, \rho_f \, d_s}{\mu_f}
    $$

    Particule : laminaire si $Re_s < 1$, turbulent si $Re_s > 1\,000$, transitoire entre les deux.

!!! formule "Loi de Stokes (régime laminaire)"

    $$
    V_s = \frac{g \, (\rho_s - \rho_L) \, d_s^2}{18 \, \mu_L}
    $$

    $V_s$ en m/s, $d_s$ en m, $\rho$ en kg/m³, $\mu$ en Pa·s.

!!! formule "Viscosité dynamique à partir de la viscosité cinématique"

    $$
    \mu = \nu \times \rho
    $$

    Eau à 10 °C : $\nu = 1{,}306 \times 10^{-6}$ m²/s, donc $\mu = 1{,}306 \times 10^{-3}$ Pa·s.

!!! formule "Diamètre de même vitesse de chute"

    Deux particules tombent à la même vitesse si $(\rho_1 - \rho_L)\,d_1^2 = (\rho_2 - \rho_L)\,d_2^2$ :

    $$
    d_2 = \sqrt{\frac{(\rho_1 - \rho_L)\, d_1^2}{\rho_2 - \rho_L}}
    $$

!!! formule "Condition de Hazen"

    $$
    V_s \ge V_{Hazen} = \frac{Q}{S}
    $$

    $Q$ : débit (m³/s), $S$ : surface horizontale du décanteur (m²).

| Matière (cours) | Densité | Masse volumique |
| --- | --- | --- |
| Sable | 2,65 | 2 650 kg/m³ |
| Matière organique | 1,2 | 1 200 kg/m³ |
| Floc | 1,004 | 1 004 kg/m³ |
| Graisse | 0,93 | 930 kg/m³ |
| Eau | 1 | 1 000 kg/m³ |

## Adoucissement

!!! formule "Titre hydrotimétrique"

    $$
    TH\ (°F) = \left([Ca^{2+}] + [Mg^{2+}]\right) \times 10^4
    $$

    Concentrations en mol/L : $[X] = \dfrac{C\ (\text{g/L})}{M\ (\text{g/mol})}$, avec $M_{Ca} = 40{,}1$ g/mol et $M_{Mg} = 24{,}3$ g/mol.

## Filtration

!!! formule "Équation de filtration à pression constante"

    $$
    \frac{t}{V} = a\,V + b \qquad a = \frac{\mu\,R_G\,W}{2\,\Delta P\,A^2} \qquad b = \frac{\mu\,R_F}{\Delta P\,A}
    $$

    $t$ (s), $V$ (m³), $\mu$ (Pa·s), $R_G$ (m/kg), $R_F$ (m⁻¹), $W$ (kg/m³), $\Delta P$ (Pa), $A$ (m²).

!!! formule "Lire a et b sur un essai"

    $$
    a = \frac{t_2/V_2 - t_1/V_1}{V_2 - V_1} \quad (\text{s/m}^6) \qquad b = \frac{t}{V} - a\,V \quad (\text{s/m}^3)
    $$

!!! formule "Résistances"

    $$
    R_G = \frac{a \times 2\,\Delta P\,A^2}{\mu\,W} \qquad R_F = \frac{b\,\Delta P\,A}{\mu}
    $$

!!! formule "Masse de gâteau par m³ de filtrat"

    $$
    W = \frac{m_{gâteau\ sec}}{V_F} = [C_s] \times \rho_F
    $$

    Exemple : 8 g de solide par kg de suspension et $\rho_F = 1\,000$ kg/m³ donnent $W = 8$ kg/m³.

!!! formule "Volume filtré au bout d'un temps t"

    $$
    V = A\left(\sqrt{\left(\frac{R_F}{R_G\,W}\right)^2 + \frac{2\,\Delta P}{\mu\,R_G\,W}\,t} - \frac{R_F}{R_G\,W}\right)
    $$

!!! formule "Débit en fin de filtration (support négligeable, $R_F = 0$)"

    $$
    Q_v = \frac{dV}{dt} = \frac{\Delta P\,A^2}{\mu\,R_G\,W\,V_F}
    $$

    Le lavage se fait à ce débit : $t_L = \dfrac{V_L}{Q_v}$.

!!! formule "Filtration à débit constant ($R_F = 0$)"

    $$
    \Delta P = \frac{\mu\,R_G\,W\,Q_v^2}{A^2}\,t
    $$

    La pression monte avec le temps. Quand elle atteint la pression maximale, on passe à pression constante.

!!! formule "Cycle et production"

    $$
    t_c = t_F + t_L + N \qquad P_j = \frac{24 \times 3\,600}{t_c} \times V_{cycle}
    $$

## Fluidisation

!!! formule "Propriétés de l'air"

    $$
    \rho_{air} = 3{,}485 \times 10^{-3} \times \frac{P}{T} \qquad \mu_{air} = 1{,}46 \times 10^{-6} \times \frac{T^{1{,}504}}{T + 120}
    $$

    $P$ en Pa, $T$ en **kelvins**. À 70 °C et 1 atm : $\rho = 1{,}029$ kg/m³ et $\mu = 2{,}05 \times 10^{-5}$ Pa·s.

!!! formule "Nombre d'Archimède (à connaître par cœur)"

    $$
    Ar = \frac{\rho_g\,(\rho_p - \rho_g)\,d_p^3\,g}{\mu_g^2}
    $$

!!! formule "Seuil de fluidisation"

    $$
    Re_{mf} = \sqrt{C_1^2 + C_2\,Ar} - C_1 \qquad U_{mf} = \frac{Re_{mf}\,\mu_g}{\rho_g\,d_p}
    $$

| Jeu de constantes | $C_1$ | $C_2$ |
| --- | --- | --- |
| Wen et Yu (cas moyen) | 33,7 | 0,0408 |
| Grace (particules fines) | 27,2 | 0,0408 |
| Chitester et al. (particules grossières) | 28,7 | 0,0494 |
| Valeurs données dans certains énoncés | 26 | 0,041 |

!!! formule "Vitesse terminale"

    $$
    U_t = \frac{Re_t\,\mu_g}{\rho_g\,d_p}
    $$

    - Grosses particules (énoncés du cours) : $Re_t = \sqrt{3\,Ar}$.
    - Particules très fines, si $Re_t < 1$ : régime de Stokes, $Re_t = \dfrac{Ar}{18}$, soit $U_t = \dfrac{(\rho_p - \rho_g)\,d_p^2\,g}{18\,\mu_g}$.

!!! formule "Porosité au seuil de fluidisation (Broadhurst et Becker)"

    $$
    \varepsilon_{mf} = 0{,}586 \times \phi^{-0{,}72} \times Ar^{-0{,}029} \times \left(\frac{\rho_g}{\rho_p}\right)^{0{,}021}
    $$

    Valable pour $0{,}85 < \phi < 1$, $Ar < 10^5$ et $500 < \rho_p/\rho_g < 5 \times 10^4$. $\phi$ : facteur de sphéricité (1 pour une sphère).

!!! formule "Perte de pression à travers le lit"

    $$
    \Delta P_f = \sum_i (\rho_{p,i} - \rho_g)\,(1 - \varepsilon_i)\,g\,Z_i
    $$

    Une couche par type de particule : on calcule chaque terme puis on fait la somme.

!!! formule "Équation d'Ergun au seuil de fluidisation"

    $$
    \frac{1{,}75}{\varepsilon_{mf}^3\,\phi_s}\,Re_{mf}^2 + \frac{150\,(1 - \varepsilon_{mf})}{\varepsilon_{mf}^3\,\phi_s^2}\,Re_{mf} = Ar
    $$

    C'est une équation du second degré en $Re_{mf}$ : on garde la racine positive.

## Phytoremédiation

!!! formule "Quantité extraite par les plantes"

    $$
    U = FC \times T \times C
    $$

    $FC$ : facteur de concentration, $T$ : transpiration (L/an, pour tout l'hectare), $C$ : concentration dans l'eau du sol (mg/L). $U$ en mg/an/ha.

!!! formule "Décroissance de la pollution"

    $$
    k = \frac{U}{M_0} \qquad M = M_0\,e^{-k t} \qquad t = -\frac{\ln(M/M_0)}{k}
    $$

    Pour éliminer 90 % de la pollution : $M/M_0 = 0{,}1$, donc $t = \dfrac{\ln 10}{k} = \dfrac{2{,}303}{k}$.
