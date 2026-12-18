---
matiere: traitement-eaux-sols
type: exercices
description: "Les exercices d'application du cours, corrigés pas à pas et recalculés : Stokes, TH, filtre-presse, lit fluidisé, phytoremédiation."
ia: true
---
# Exercices corrigés : eaux et sols

<div class="onglets-fiches m-environnement" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! abstract "Temps estimé pour tout faire : environ 4 h 50"
    Temps pour refaire chaque exercice **sans regarder la correction**, calculatrice en main. C'est une estimation : le premier passage prend souvent plus de temps, le deuxième beaucoup moins.

Ce sont les exercices faits en cours, reformulés et recalculés. Cherche chaque question avant d'ouvrir la correction.

!!! bug "Différences avec nos notes"

    En refaisant les calculs, quatre résultats ne correspondent pas à nos notes de cours. Ils sont signalés par un encadré rouge **« Différence avec nos notes »**. Si le prof a donné une autre correction, c'est elle qui compte : corrige cette page.

## Exercice 1 : vitesse de chute de différentes particules

:material-timer-outline: Environ 25 min
{ .duree }

*Cours du 1/10.* Calcule la vitesse de chute de particules de 0,1 mm de diamètre dans une eau à 10 °C ($\nu = 1{,}306 \times 10^{-6}$ m²/s, $\rho_{eau} = 1\,000$ kg/m³) : sable (2,65), matière organique (1,2), floc (1,004), graisse (0,93). Vérifie le régime.

!!! info "Données utiles"
    - $g = 9{,}81$ m/s²
    - Eau à 10 °C : $\nu = 1{,}306 \times 10^{-6}$ m²/s et $\rho_L = 1\,000$ kg/m³, d'où $\mu = \nu \times \rho_L$
    - Une densité se multiplie par 1 000 pour avoir des kg/m³ : sable 2 650, matière organique 1 200, floc 1 004, graisse 930 kg/m³
    - $d = 0{,}1$ mm $= 10^{-4}$ m
    - Loi de Stokes : $V_s = \dfrac{g\,(\rho_p - \rho_L)\,d^2}{18\,\mu}$, valable si $Re_s = \dfrac{V_s\,\rho_L\,d}{\mu} < 1$

??? success "Correction"

    **Viscosité dynamique**

    $$
    \mu = \nu \times \rho = 1{,}306 \times 10^{-6} \times 1\,000 = 1{,}306 \times 10^{-3} \text{ Pa}\cdot\text{s}
    $$

    **Attention aux unités** : les densités sans unité se multiplient par 1 000 pour avoir des kg/m³, et $d = 0{,}1$ mm $= 10^{-4}$ m.

    **Sable**

    $$
    V_s = \frac{g\,(\rho_p - \rho_L)\,d^2}{18\,\mu} = \frac{9{,}81 \times (2\,650 - 1\,000) \times (10^{-4})^2}{18 \times 1{,}306 \times 10^{-3}} = 6{,}9 \times 10^{-3} \text{ m/s}
    $$

    Même formule pour les autres particules, en changeant seulement $\rho_p$ (1 200, 1 004 et 930 kg/m³) :

    | Particule | $V_s$ (m/s) | Ce qui se passe |
    | --- | --- | --- |
    | Sable | $6{,}9 \times 10^{-3}$ | Décante vite |
    | Matière organique | $8{,}3 \times 10^{-4}$ | Décante |
    | Floc | $1{,}7 \times 10^{-5}$ | Décante très lentement |
    | Graisse | $-2{,}9 \times 10^{-4}$ | Vitesse négative : flottation |

    **Vérification du régime (sable, le cas le plus rapide)**

    $$
    Re_s = \frac{V_s\,\rho_L\,d}{\mu} = \frac{6{,}88 \times 10^{-3} \times 1\,000 \times 10^{-4}}{1{,}306 \times 10^{-3}} = 0{,}53 < 1
    $$

    On est bien en régime laminaire : la loi de Stokes s'applique.

## Exercice 2 : diamètre équivalent

:material-timer-outline: Environ 15 min
{ .duree }

*Cours du 1/10, exemple 2.* Quel diamètre doit avoir une particule de matière organique pour tomber à la même vitesse qu'un grain de sable de 0,1 mm ?

!!! note "Valeurs reprises de l'exercice 1"
    - $\rho_{sable} = 2\,650$ kg/m³, $\rho_{MO} = 1\,200$ kg/m³, $\rho_L = 1\,000$ kg/m³
    - $d_{sable} = 0{,}1$ mm
    - Loi de Stokes : $V_s = \dfrac{g\,(\rho_p - \rho_L)\,d^2}{18\,\mu}$

??? success "Correction"

    Même vitesse dans la loi de Stokes : $g$, 18 et $\mu_L$ se simplifient.

    $$
    (\rho_{sable} - \rho_L)\,d_{sable}^2 = (\rho_{MO} - \rho_L)\,d_{MO}^2
    $$

    $$
    d_{MO} = d_{sable}\sqrt{\frac{\rho_{sable} - \rho_L}{\rho_{MO} - \rho_L}} = \sqrt{\frac{(2\,650 - 1\,000) \times (0{,}1)^2}{1\,200 - 1\,000}} = \sqrt{\frac{1\,650 \times 0{,}01}{200}} = 0{,}29 \text{ mm}
    $$

    Une particule organique doit être presque 3 fois plus grosse que le sable pour décanter aussi vite.

## Exercice 3 : dureté de la Vittel

:material-timer-outline: Environ 10 min
{ .duree }

La Vittel contient 240 mg/L de Ca²⁺ et 42 mg/L de Mg²⁺. Calcule son TH.

!!! info "Données utiles"
    - Masses molaires : $M_{Ca} = 40{,}1$ g/mol et $M_{Mg} = 24{,}3$ g/mol
    - Conversion : 240 mg/L $= 0{,}240$ g/L et 42 mg/L $= 0{,}042$ g/L
    - Concentration molaire : $[X] = \dfrac{C_m}{M}$ (mol/L)
    - Titre hydrotimétrique : $TH\ (°F) = ([Ca^{2+}] + [Mg^{2+}]) \times 10^4$, car 1 °F $= 10^{-4}$ mol/L de Ca²⁺ + Mg²⁺
    - Repère du cours : une eau « normale » est entre 10 et 15 °F

??? success "Correction"

    $$
    [Ca^{2+}] = \frac{C_m}{M_{Ca}} = \frac{0{,}240}{40{,}1} = 0{,}0060 \text{ mol/L}
    $$

    $$
    [Mg^{2+}] = \frac{C_m}{M_{Mg}} = \frac{0{,}042}{24{,}3} = 0{,}0017 \text{ mol/L}
    $$

    $$
    TH = ([Ca^{2+}] + [Mg^{2+}]) \times 10^4 = (0{,}0060 + 0{,}0017) \times 10^4 = 77 \text{ °F}
    $$

    C'est bien au-dessus des 10 à 15 °F du cours : la Vittel est une eau très dure.

## Exercice 4 : du filtre pilote au filtre-presse

:material-timer-outline: Environ 35 min
{ .duree }

*Cours du 16/11, exemple d'application 1.* Un filtre pilote de 0,1 m² filtre sous 0,8 bar une suspension à 20 °C ($\mu = 10^{-3}$ Pa·s) contenant 8 g de solide par kg de suspension. On relève notamment : 1,5 × 10⁻² m³ de filtrat à 20 s et 4 × 10⁻² m³ à 100 s (points de la partie droite de la courbe).

1. Calcule $a$, $b$, $R_G$ et $R_F$.
2. On passe à un filtre-presse de 6 cadres de 800 × 800 mm, avec les mêmes toiles, sous 0,7 bar. Quel volume de filtrat obtient-on au bout de 20 s, 349,5 s et 3 h ?

!!! info "Données utiles"
    - 1 bar $= 10^5$ Pa ; filtre pilote $A = 0{,}1$ m², $\Delta P = 0{,}8 \times 10^5$ Pa ; filtre-presse $\Delta P = 0{,}7 \times 10^5$ Pa
    - $\mu = 10^{-3}$ Pa·s
    - Masse de solide par m³ de filtrat : $W = c \times \rho_{suspension}$ avec $c = 8$ g/kg et $\rho_{suspension} \approx 1\,000$ kg/m³
    - Droite de filtration : $\dfrac{t}{V} = a\,V + b$, avec $a = \dfrac{\mu\,R_G\,W}{2\,\Delta P\,A^2}$ et $b = \dfrac{\mu\,R_F}{\Delta P\,A}$
    - Filtre-presse : un cadre filtre sur ses **2 faces**

??? success "Correction"

    **1. Pente et ordonnée à l'origine**

    $$
    \frac{t_1}{V_1} = \frac{20}{1{,}5 \times 10^{-2}} = 1\,333 \text{ s/m}^3
    $$

    $$
    \frac{t_2}{V_2} = \frac{100}{4 \times 10^{-2}} = 2\,500 \text{ s/m}^3
    $$

    $$
    a = \frac{t_2/V_2 - t_1/V_1}{V_2 - V_1} = \frac{2\,500 - 1\,333}{0{,}04 - 0{,}015} = 46\,667 \text{ s/m}^6
    $$

    $$
    b = \frac{t_2}{V_2} - a\,V_2 = 2\,500 - 46\,667 \times 0{,}04 = 633 \text{ s/m}^3
    $$

    **Masse de gâteau par m³** : $W = c \times \rho_{suspension} = 8$ g/kg $\times\ 1\,000$ kg/m³ $= 8$ kg/m³.

    **Résistances**

    $$
    R_G = \frac{2\,a\,\Delta P\,A^2}{\mu\,W} = \frac{46\,667 \times 2 \times 0{,}8 \times 10^5 \times 0{,}1^2}{10^{-3} \times 8} = 9{,}33 \times 10^9 \text{ m/kg}
    $$

    $$
    R_F = \frac{b\,\Delta P\,A}{\mu} = \frac{633 \times 0{,}8 \times 10^5 \times 0{,}1}{10^{-3}} = 5{,}07 \times 10^9 \text{ m}^{-1}
    $$

    **2. Filtre-presse**

    Surface : chaque cadre filtre sur ses 2 faces, $A = N_{cadres} \times 2 \times L \times l = 6 \times 2 \times 0{,}8 \times 0{,}8 = 7{,}68$ m².

    $$
    V = A\left(\sqrt{\left(\frac{R_F}{R_G W}\right)^2 + \frac{2\,\Delta P}{\mu\,R_G\,W}\,t} - \frac{R_F}{R_G W}\right)
    $$

    avec $\Delta P = 0{,}7 \times 10^5$ Pa, $\dfrac{R_F}{R_G W} = 0{,}0679$ m et $\dfrac{2\,\Delta P}{\mu R_G W} = 1{,}875 \times 10^{-3}$ m²/s.

    Par exemple à $t = 20$ s : $V = 7{,}68 \times \left(\sqrt{0{,}0679^2 + 1{,}875 \times 10^{-3} \times 20} - 0{,}0679\right) = 1{,}05$ m³.

    | $t$ | $V$ |
    | --- | --- |
    | 20 s | 1,05 m³ |
    | 349,5 s | 5,72 m³ |
    | 3 h (10 800 s) | 34 m³ |

    Dans nos notes, la formule est écrite avec 0,8 × 10⁵ Pa, mais les résultats correspondent bien à 0,7 bar, la pression du filtre-presse.

## Exercice 5 : filtration de CaCO₃ sur filtre à plateaux

:material-timer-outline: Environ 40 min
{ .duree }

*Cours du 14/12.* On filtre une suspension de carbonate de calcium à 20 °C ($\mu = 1{,}1 \times 10^{-3}$ Pa·s) sous $\Delta P = 5{,}5$ bar. La résistance du support est négligeable ($R_F = 0$), $\alpha = R_G = 1{,}33 \times 10^{11}$ m/kg et $W = 48$ kg/m³.

1. Quelle surface faut-il pour obtenir 6 m³ de filtrat en une heure ?
2. Le volume de lavage est égal au tiers du filtrat. Quelle est la durée du lavage ?
3. Le nettoyage dure 1/2 heure. Quelle est la production journalière ?
4. Le filtre fonctionne d'abord à débit constant (vitesse de filtration $3{,}4 \times 10^{-4}$ m/s) jusqu'à atteindre 5,5 bar, puis à pression constante. Combien de temps faut-il pour obtenir 6 m³, et quelle est alors la production journalière ?

!!! info "Données utiles"
    - $\Delta P = 5{,}5$ bar $= 5{,}5 \times 10^5$ Pa ; $t_F = 1$ h $= 3\,600$ s ; $V_F = 6$ m³
    - Volume de lavage : $V_L = V_F / 3 = 2$ m³ ; nettoyage $t_N = 0{,}5$ h $= 1\,800$ s
    - Une journée $= 24 \times 3\,600 = 86\,400$ s
    - Avec $R_F = 0$ : $\dfrac{t}{V} = \dfrac{\mu\,R_G\,W}{2\,\Delta P\,A^2}\,V$

??? success "Correction"

    **1. Surface**

    Avec $R_F = 0$ : $\dfrac{t}{V} = \dfrac{\mu\,R_G\,W}{2\,\Delta P\,A^2}\,V$, donc

    $$
    A = \sqrt{\frac{\mu\,R_G\,W\,V^2}{2\,\Delta P\,t}} = \sqrt{\frac{1{,}1 \times 10^{-3} \times 1{,}33 \times 10^{11} \times 48 \times 6^2}{2 \times 5{,}5 \times 10^5 \times 3\,600}} = 7{,}99 \text{ m}^2 \approx 8 \text{ m}^2
    $$

    **2. Lavage**

    On lave au débit de fin de filtration :

    $$
    Q_v = \frac{\Delta P\,A^2}{\mu\,R_G\,W\,V_F} = \frac{5{,}5 \times 10^5 \times 7{,}99^2}{1{,}1 \times 10^{-3} \times 1{,}33 \times 10^{11} \times 48 \times 6} = 8{,}33 \times 10^{-4} \text{ m}^3/\text{s}
    $$

    $$
    t_L = \frac{V_L}{Q_v} = \frac{6/3}{8{,}33 \times 10^{-4}} = 2\,400 \text{ s}
    $$

    **3. Production journalière**

    $$
    t_c = t_F + t_L + t_N = 3\,600 + 2\,400 + 1\,800 = 7\,800 \text{ s}
    $$

    $$
    P_j = \frac{86\,400}{t_c} \times V_F = \frac{24 \times 3\,600}{7\,800} \times 6 = 66{,}5 \text{ m}^3/\text{j}
    $$

    **4. Débit constant puis pression constante** (avec $A = 8$ m²)

    *Phase 1, débit constant*

    $$
    Q_v = u \times A = 3{,}4 \times 10^{-4} \times 8 = 2{,}72 \times 10^{-3} \text{ m}^3/\text{s}
    $$

    La pression monte : $\Delta P = \dfrac{\mu\,R_G\,W\,Q_v^2}{A^2}\,t$. Elle atteint 5,5 bar au bout de

    $$
    t_1 = \frac{\Delta P\,A^2}{\mu\,R_G\,W\,Q_v^2} = \frac{5{,}5 \times 10^5 \times 8^2}{1{,}1 \times 10^{-3} \times 1{,}33 \times 10^{11} \times 48 \times (2{,}72 \times 10^{-3})^2} = 678 \text{ s}
    $$

    $$
    V_1 = Q_v \times t_1 = 2{,}72 \times 10^{-3} \times 678 = 1{,}84 \text{ m}^3
    $$

    *Phase 2, pression constante, de $V_1 = 1{,}84$ à $6$ m³*

    Le gâteau formé pendant la phase 1 est toujours là : on intègre $dt = \dfrac{\mu\,R_G\,W}{\Delta P\,A^2}\,V\,dV$ entre $V_1$ et $V_T$ :

    $$
    t_2 = \frac{\mu\,R_G\,W}{2\,\Delta P\,A^2}\,(V_T^2 - V_1^2) = \frac{1{,}1 \times 10^{-3} \times 1{,}33 \times 10^{11} \times 48}{2 \times 5{,}5 \times 10^5 \times 8^2} \times (6^2 - 1{,}84^2) = 3\,252 \text{ s}
    $$

    $$
    t_F = t_1 + t_2 = 678 + 3\,252 = 3\,930 \text{ s}
    $$

    *Production* (lavage au débit de fin de filtration, $t_L = V_L / Q_v$ avec $Q_v = \dfrac{\Delta P\,A^2}{\mu\,R_G\,W\,V_F}$, soit $t_L = 2\,394$ s pour $A = 8$ m²)

    $$
    t_c = t_F + t_L + t_N = 3\,930 + 2\,394 + 1\,800 = 8\,124 \text{ s}
    $$

    $$
    P_j = \frac{86\,400}{t_c} \times V_F = \frac{86\,400}{8\,124} \times 6 = 63{,}8 \text{ m}^3/\text{j}
    $$

    Le démarrage à débit constant protège le gâteau et la toile, mais il allonge un peu le cycle.

    !!! failure "Différence avec nos notes"

        Dans nos notes, la phase 2 est calculée avec $(V_T - V_1)^2 = 4{,}16^2$ au lieu de $V_T^2 - V_1^2$. On trouve alors $t_2 = 1\,726$ s, $t_F = 2\,404$ s et $P_j = 78{,}5$ m³/j. Ce calcul revient à repartir d'un filtre sans gâteau au début de la phase 2, ce qui n'est pas le cas. À vérifier avec la correction du prof.

## Exercice 6 : lit fluidisé de particules fines

:material-timer-outline: Environ 30 min
{ .duree }

*Cours du 16/12, problème 1.* Un lit de particules de sol quasi sphériques ($\phi = 0{,}999$, $d_p = 10$ µm, $\rho_p = 2\,560$ kg/m³) est fluidisé par de l'air à 70 °C et à pression atmosphérique.

1. Calcule $U_{mf}$ (prendre $C_1 = 27{,}2$ et $C_2 = 0{,}0408$, constantes de Grace pour les particules fines).
2. Calcule la perte de pression de l'air à travers un lit de 1,5 m.
3. Calcule la vitesse terminale $U_t$.

!!! info "Données utiles"
    - $g = 9{,}81$ m/s² ; $P = 101\,325$ Pa ; $T = 70 + 273{,}15 = 343{,}15$ K
    - Masse volumique de l'air : $\rho_g = 3{,}485 \times 10^{-3} \times \dfrac{P}{T}$
    - Viscosité de l'air (Sutherland) : $\mu_g = 1{,}46 \times 10^{-6} \times \dfrac{T^{1{,}504}}{T + 120}$
    - $d_p = 10$ µm $= 10^{-5}$ m ; $\rho_p = 2\,560$ kg/m³ ; $\phi = 0{,}999$ ; $H = 1{,}5$ m
    - Porosité (Broadhurst) : $\varepsilon_{mf} = 0{,}586\,\phi^{-0{,}72}\,Ar^{-0{,}029}\left(\dfrac{\rho_g}{\rho_p}\right)^{0{,}021}$

??? success "Correction"

    **Propriétés de l'air** ($T = 343{,}15$ K, $P = 101\,325$ Pa)

    $$
    \rho_g = 3{,}485 \times 10^{-3} \times \frac{P}{T} = 3{,}485 \times 10^{-3} \times \frac{101\,325}{343{,}15} = 1{,}029 \text{ kg/m}^3
    $$

    $$
    \mu_g = 1{,}46 \times 10^{-6} \times \frac{T^{1{,}504}}{T + 120} = 1{,}46 \times 10^{-6} \times \frac{343{,}15^{1{,}504}}{343{,}15 + 120} = 2{,}05 \times 10^{-5} \text{ Pa}\cdot\text{s}
    $$

    **Nombre d'Archimède** ($d_p = 10 \times 10^{-6}$ m : attention à la puissance)

    $$
    Ar = \frac{\rho_g\,(\rho_p - \rho_g)\,d_p^3\,g}{\mu_g^2} = \frac{1{,}029 \times (2\,560 - 1{,}029) \times (10^{-5})^3 \times 9{,}81}{(2{,}05 \times 10^{-5})^2} = 6{,}14 \times 10^{-2}
    $$

    **1. Vitesse minimale de fluidisation**

    $$
    Re_{mf} = \sqrt{C_1^2 + C_2\,Ar} - C_1 = \sqrt{27{,}2^2 + 0{,}0408 \times 0{,}0614} - 27{,}2 = 4{,}6 \times 10^{-5}
    $$

    $$
    U_{mf} = \frac{Re_{mf}\,\mu_g}{\rho_g\,d_p} = \frac{4{,}6 \times 10^{-5} \times 2{,}05 \times 10^{-5}}{1{,}029 \times 10^{-5}} = 9{,}2 \times 10^{-5} \text{ m/s}
    $$

    Nos notes donnent $8{,}98 \times 10^{-5}$ m/s avec $C_2 = 0{,}04$ arrondi : l'écart vient de là.

    **2. Perte de pression**

    $$
    \varepsilon_{mf} = 0{,}586\,\phi^{-0{,}72}\,Ar^{-0{,}029}\left(\frac{\rho_g}{\rho_p}\right)^{0{,}021} = 0{,}586 \times 0{,}999^{-0{,}72} \times 0{,}0614^{-0{,}029} \times \left(\frac{1{,}029}{2\,560}\right)^{0{,}021} = 0{,}539
    $$

    $$
    \Delta P = (\rho_p - \rho_g)\,(1 - \varepsilon_{mf})\,g\,H = (2\,560 - 1{,}029) \times (1 - 0{,}539) \times 9{,}81 \times 1{,}5 = 17\,340 \text{ Pa} \approx 17{,}3 \text{ kPa}
    $$

    **3. Vitesse terminale**

    $Ar$ est très petit : on est en régime de Stokes, $Re_t = Ar/18 = 3{,}4 \times 10^{-3} < 1$.

    $$
    U_t = \frac{(\rho_p - \rho_g)\,d_p^2\,g}{18\,\mu_g} = \frac{(2\,560 - 1{,}029) \times (10^{-5})^2 \times 9{,}81}{18 \times 2{,}05 \times 10^{-5}} = 6{,}8 \times 10^{-3} \text{ m/s}
    $$

    On travaille donc entre $9{,}2 \times 10^{-5}$ et $6{,}8 \times 10^{-3}$ m/s.

    !!! failure "Différence avec nos notes"

        Nos notes utilisent $Re_t = \sqrt{3\,Ar} = 0{,}429$ et trouvent $U_t = 0{,}85$ m/s. Mais $\sqrt{3\,Ar}$ correspond aux grosses particules (régime turbulent). Ici $Re_t$ est très inférieur à 1 et la loi de Stokes donne $6{,}8 \times 10^{-3}$ m/s. Le calcul de Stokes des notes (670,31) a aussi oublié le carré du diamètre. À vérifier avec la correction du prof.

## Exercice 7 : séparer deux types de particules en lit fluidisé

:material-timer-outline: Environ 30 min
{ .duree }

*Traitement du sol, TD 2.* On veut trier des particules de sol traitées sèches et non traitées dans un lit fluidisé à l'air à 80 °C. Particules sphériques : $d_{p1} = 1{,}2$ mm, $\rho_{p1} = 250$ kg/m³ ; $d_{p2} = 2{,}8$ mm, $\rho_{p2} = 420$ kg/m³. $C_1 = 27{,}2$ et $C_2 = 0{,}041$, $Re_t = \sqrt{3\,Ar}$. Hauteurs : $Z_1 = 1{,}2$ m, $Z_2 = 0{,}8$ m.

1. Calcule $U_{mf}$ pour les deux types de particules.
2. Calcule les vitesses terminales.
3. Évalue la perte de pression à travers le lit.

!!! info "Données utiles"
    - $g = 9{,}81$ m/s² ; $P = 101\,325$ Pa ; $T = 80 + 273{,}15 = 353{,}15$ K
    - Sphères : $\phi = 1$ ; $d_{p1} = 1{,}2 \times 10^{-3}$ m et $d_{p2} = 2{,}8 \times 10^{-3}$ m

!!! note "Valeurs reprises de l'exercice 6"
    - $\rho_g = 3{,}485 \times 10^{-3} \times \dfrac{P}{T}$ et $\mu_g = 1{,}46 \times 10^{-6} \times \dfrac{T^{1{,}504}}{T + 120}$
    - $\varepsilon_{mf} = 0{,}586\,\phi^{-0{,}72}\,Ar^{-0{,}029}\left(\dfrac{\rho_g}{\rho_p}\right)^{0{,}021}$

??? success "Correction"

    **Air à 80 °C** ($T = 353{,}15$ K), avec les mêmes formules qu'à l'exercice 6 : $\rho_g = 3{,}485 \times 10^{-3} \times 101\,325 / 353{,}15 = 0{,}999$ kg/m³ et $\mu_g = 1{,}46 \times 10^{-6} \times 353{,}15^{1{,}504} / (353{,}15 + 120) = 2{,}1 \times 10^{-5}$ Pa·s.

    |  | Particule 1 (1,2 mm, 250 kg/m³) | Particule 2 (2,8 mm, 420 kg/m³) |
    | --- | --- | --- |
    | $Ar = \rho_g(\rho_p - \rho_g)d_p^3 g/\mu_g^2$ | $9{,}6 \times 10^3$ | $2{,}05 \times 10^5$ |
    | $Re_{mf} = \sqrt{C_1^2 + C_2 Ar} - C_1$ | 6,47 | 68,5 |
    | $U_{mf} = Re_{mf}\,\mu_g / (\rho_g\,d_p)$ | 0,11 m/s | 0,51 m/s |
    | $Re_t = \sqrt{3\,Ar}$ | 170 | 785 |
    | $U_t = Re_t\,\mu_g / (\rho_g\,d_p)$ | 2,97 m/s | 5,88 m/s |
    | $\varepsilon_{mf}$ (Broadhurst, $\phi = 1$) | 0,400 | 0,362 |

    **Détail pour la particule 2**

    $$
    Ar_2 = \frac{\rho_g\,(\rho_{p2} - \rho_g)\,d_{p2}^3\,g}{\mu_g^2} = \frac{0{,}999 \times (420 - 0{,}999) \times (2{,}8 \times 10^{-3})^3 \times 9{,}81}{(2{,}1 \times 10^{-5})^2} = 2{,}05 \times 10^5
    $$

    **3. Perte de pression** : $\Delta P_f = \sum_i (\rho_{p,i} - \rho_g)\,(1 - \varepsilon_i)\,g\,Z_i$

    $$
    \Delta P_1 = (250 - 0{,}999) \times (1 - 0{,}400) \times 9{,}81 \times 1{,}2 = 1\,759 \text{ Pa}
    $$

    $$
    \Delta P_2 = (420 - 0{,}999) \times (1 - 0{,}362) \times 9{,}81 \times 0{,}8 = 2\,098 \text{ Pa}
    $$

    $$
    \Delta P_f = \Delta P_1 + \Delta P_2 = 1\,759 + 2\,098 = 3\,857 \text{ Pa}
    $$

    !!! failure "Différence avec nos notes"

        Deux erreurs se sont glissées dans nos notes :

        - $Ar_2$ est écrit $2{,}04 \times 10^3$ au lieu de $2{,}04 \times 10^5$. On trouvait alors $U_{mf,2} = 0{,}051$ m/s et $U_{t,2} = 0{,}59$ m/s, soit 10 fois trop peu.
        - Dans la perte de pression, on a multiplié par $\varepsilon$ au lieu de $(1 - \varepsilon)$, et $\varepsilon_2 = 0{,}706$ ne correspond pas à la formule. Résultat des notes : 3 494 Pa au lieu de 3 857 Pa.

## Exercice 8 : Umf avec l'équation d'Ergun

:material-timer-outline: Environ 20 min
{ .duree }

*Traitement du sol, TD 2, question 5.* On fluidise des particules sphériques de 0,22 mm et de 2 400 kg/m³ avec de l'air ($\rho = 1{,}2$ kg/m³, $\mu = 1{,}9 \times 10^{-5}$ Pa·s). Calcule $U_{mf}$ pour une porosité de 0,48 en utilisant l'équation d'Ergun.

!!! info "Données utiles"
    - $g = 9{,}81$ m/s² ; $d_p = 0{,}22$ mm $= 0{,}22 \times 10^{-3}$ m ; $\phi_s = 1$ (sphères) ; $\varepsilon_{mf} = 0{,}48$
    - Équation d'Ergun : $\dfrac{1{,}75}{\varepsilon_{mf}^3\,\phi_s}\,Re_{mf}^2 + \dfrac{150\,(1 - \varepsilon_{mf})}{\varepsilon_{mf}^3\,\phi_s^2}\,Re_{mf} = Ar$
    - Racine positive de $a\,x^2 + b\,x + c = 0$ : $x = \dfrac{-b + \sqrt{b^2 - 4ac}}{2a}$

??? success "Correction (non corrigée en cours)"

    $$
    Ar = \frac{\rho\,(\rho_p - \rho)\,d_p^3\,g}{\mu^2} = \frac{1{,}2 \times (2\,400 - 1{,}2) \times (0{,}22 \times 10^{-3})^3 \times 9{,}81}{(1{,}9 \times 10^{-5})^2} = 833
    $$

    Équation d'Ergun à la fluidisation minimale :

    $$
    \frac{1{,}75}{\varepsilon_{mf}^3\,\phi_s}\,Re_{mf}^2 + \frac{150\,(1 - \varepsilon_{mf})}{\varepsilon_{mf}^3\,\phi_s^2}\,Re_{mf} = Ar
    $$

    Avec $\phi_s = 1$ et $\varepsilon_{mf} = 0{,}48$ :

    $$
    \frac{1{,}75}{0{,}48^3} = 15{,}8
    $$

    $$
    \frac{150 \times (1 - 0{,}48)}{0{,}48^3} = 705
    $$

    $$
    15{,}8\,Re_{mf}^2 + 705\,Re_{mf} - 833 = 0 \quad \Rightarrow \quad Re_{mf} = \frac{-705 + \sqrt{705^2 + 4 \times 15{,}8 \times 833}}{2 \times 15{,}8} = 1{,}15
    $$

    $$
    U_{mf} = \frac{Re_{mf}\,\mu}{\rho\,d_p} = \frac{1{,}15 \times 1{,}9 \times 10^{-5}}{1{,}2 \times 0{,}22 \times 10^{-3}} = 0{,}083 \text{ m/s}
    $$

## Exercice 9 : phytoremédiation d'un sol pollué au TCE

:material-timer-outline: Environ 20 min
{ .duree }

*Cours du 14/12.* Un sol contient 2,47 t/ha de trichloroéthylène (TCE). La concentration dans l'eau du sol est de 100 mg/L. On plante 3 700 peupliers/ha, qui transpirent 2 274 L/arbre/an après 2-3 ans. Facteur de concentration : $FC = 0{,}74$.

1. Quelle quantité de TCE les plantes extraient-elles par an ?
2. Combien de temps faut-il pour éliminer 90 % de la pollution ?

!!! info "Données utiles"
    - $M_0 = 2{,}47$ t/ha ; $C = 100$ mg/L ; 3 700 arbres/ha ; 2 274 L/arbre/an ; $FC = 0{,}74$
    - 1 t $= 10^9$ mg
    - Quantité extraite : $U = FC \times T \times C$, avec $T$ la transpiration totale (L/ha/an)
    - Cinétique du 1er ordre : $k = \dfrac{U}{M_0}$ et $t = -\dfrac{\ln(1 - \text{taux})}{k}$

??? success "Correction"

    **1. Quantité extraite**

    $$
    T = \text{transpiration par arbre} \times N_{arbres} = 2\,274 \times 3\,700 = 8\,413\,800 \text{ L/ha/an}
    $$

    $$
    U = FC \times T \times C = 0{,}74 \times 8\,413\,800 \times 100 = 622\,621\,200 \text{ mg/ha/an} = 0{,}623 \text{ t/ha/an}
    $$

    **2. Temps pour éliminer 90 %**

    $$
    k = \frac{U}{M_0} = \frac{0{,}623}{2{,}47} = 0{,}252 \text{ an}^{-1}
    $$

    $$
    t = -\frac{\ln(1 - 0{,}90)}{k} = -\frac{\ln(0{,}1)}{0{,}252} = 9{,}1 \text{ ans}
    $$

## Exercice 10 : phytoremédiation d'un sol pollué aux métaux lourds

:material-timer-outline: Environ 20 min
{ .duree }

*Traitement du sol, TD 1.* Quantité initiale de métaux lourds : 5,2 t/ha. Concentration dans l'eau du sol : 95 mg/L. 3 000 peupliers/ha, transpiration 2 800 L/arbre/an, $FC = 0{,}75$.

1. Quantité extraite par an ?
2. Temps pour éliminer 90 % de la pollution ?
3. Même question avec 4 500 et 5 500 arbres/ha.
4. Quelles sont les limites de la phytoremédiation et les risques liés à la biomasse contaminée ?

!!! info "Données utiles"
    - $M_0 = 5{,}2$ t/ha ; $C = 95$ mg/L ; 2 800 L/arbre/an ; $FC = 0{,}75$
    - 1 kg $= 10^6$ mg ; $-\ln(0{,}1) = 2{,}303$

!!! note "Méthode reprise de l'exercice 9"
    $U = FC \times T \times C$, puis $k = \dfrac{U}{M_0}$ et $t = -\dfrac{\ln(1 - 0{,}90)}{k}$

??? success "Correction (non corrigée en cours)"

    **1.** $U = FC \times T \times C = FC \times (\text{transpiration} \times N_{arbres}) \times C = 0{,}75 \times 2\,800 \times 3\,000 \times 95 = 598{,}5 \times 10^6$ mg/ha/an $= 598{,}5$ kg/ha/an.

    **2.** $k = U / M_0 = 0{,}5985 / 5{,}2 = 0{,}115$ an⁻¹, donc $t = -\ln(0{,}1) / k = 2{,}303 / 0{,}115 = 20$ ans.

    **3.** $U$ est proportionnel au nombre d'arbres : $U_N = U_{3000} \times N / 3\,000$, puis $k = U_N / M_0$ et $t = 2{,}303 / k$.

    | Arbres/ha | $U$ (kg/ha/an) | $k$ (an⁻¹) | Temps pour 90 % |
    | --- | --- | --- | --- |
    | 3 000 | 598,5 | 0,115 | 20,0 ans |
    | 4 500 | 897,8 | 0,173 | 13,3 ans |
    | 5 500 | 1 097,3 | 0,211 | 10,9 ans |

    **4. Pistes de réponse**

    - Limites : c'est lent (10 à 20 ans), les racines ne traitent que la profondeur qu'elles atteignent, une pollution trop forte peut tuer les plantes, et le rendement dépend du climat et de la saison.
    - Biomasse : les feuilles et le bois contiennent les métaux. Il ne faut pas les valoriser comme bois de chauffage ou compost ; ils doivent suivre une filière de déchets adaptée. La chute des feuilles peut aussi redéposer une partie des polluants en surface.

## Exercice 11 : partiel, tri de particules en lit fluidisé

:material-timer-outline: Environ 45 min
{ .duree }

*Partiel d'entraînement « Traitement des sols » (2 h, calculatrice autorisée), problème 1.*

On veut trier, avant stockage, des particules de sol traitées sèches (indice 2) et des particules non traitées (indice 1) dans un lit fluidisé à l'air. Au bout d'un certain temps, les deux espèces se séparent : les particules non traitées, plus lourdes, restent au fond du lit, et les particules traitées sèches, plus légères, montent vers le haut. On prélève les particules traitées en surface et les non traitées dans la couche du bas. La taille des particules est assez uniforme pour que la fluidisation soit homogène, au moins pour des vitesses pas trop élevées.

**Données**

- Particules sphériques de diamètre $d_p = 2{,}6$ cm.
- Masses volumiques : $\rho_{p1} = 400$ kg/m³ et $\rho_{p2} = 200$ kg/m³.
- Air de fluidisation : $\rho_G = 1{,}2$ kg/m³ et $\mu_G = 1{,}8 \times 10^{-5}$ Pa·s.
- $Re_{mf,i} = \sqrt{C_1^2 + C_2\,Ar_i} - C_1$ avec $C_1 = 26$ et $C_2 = 0{,}041$.
- $Re_{t,i} = \sqrt{3\,Ar_i}$.
- Perte de pression : $\Delta P_f = \sum_{i=1}^{2} (\rho_{p,i} - \rho_G)\,(1 - \varepsilon_i)\,g\,Z_i$ avec $Z_1 = 1{,}75$ m, $Z_2 = 0{,}25$ m, $\varepsilon_1 = 0{,}445$ et $\varepsilon_2 = 0{,}560$.

**Questions**

1. Détermine $U_{mf1}$ et $U_{mf2}$.
2. Détermine les vitesses terminales de chute $U_{t1}$ et $U_{t2}$.
3. Évalue la perte de pression de l'air à travers le lit.

!!! info "Données utiles (en plus de l'énoncé)"
    - $g = 9{,}81$ m/s² ; $d_p = 2{,}6$ cm $= 0{,}026$ m
    - $Ar_i = \dfrac{\rho_G\,(\rho_{p,i} - \rho_G)\,d_p^3\,g}{\mu_G^2}$ et $U = \dfrac{Re\,\mu_G}{\rho_G\,d_p}$

??? success "Correction"

    **Nombres d'Archimède** ($d_p = 0{,}026$ m)

    $$
    Ar_i = \frac{\rho_G\,(\rho_{p,i} - \rho_G)\,d_p^3\,g}{\mu_G^2}
    $$

    $$
    Ar_1 = \frac{1{,}2 \times (400 - 1{,}2) \times 0{,}026^3 \times 9{,}81}{(1{,}8 \times 10^{-5})^2} = 2{,}55 \times 10^8
    $$

    $$
    Ar_2 = \frac{1{,}2 \times (200 - 1{,}2) \times 0{,}026^3 \times 9{,}81}{(1{,}8 \times 10^{-5})^2} = 1{,}27 \times 10^8
    $$

    **1. Vitesses minimales de fluidisation**

    $$
    Re_{mf1} = \sqrt{26^2 + 0{,}041 \times 2{,}55 \times 10^8} - 26 = 3\,205
    $$

    $$
    U_{mf1} = \frac{Re_{mf1}\,\mu_G}{\rho_G\,d_p} = \frac{3\,205 \times 1{,}8 \times 10^{-5}}{1{,}2 \times 0{,}026} = 1{,}85 \text{ m/s}
    $$

    $$
    Re_{mf2} = \sqrt{26^2 + 0{,}041 \times 1{,}27 \times 10^8} - 26 = 2\,256
    $$

    $$
    U_{mf2} = \frac{2\,256 \times 1{,}8 \times 10^{-5}}{1{,}2 \times 0{,}026} = 1{,}30 \text{ m/s}
    $$

    **2. Vitesses terminales**

    $$
    Re_{t1} = \sqrt{3 \times 2{,}55 \times 10^8} = 27\,640
    $$

    $$
    U_{t1} = \frac{Re_{t1}\,\mu_G}{\rho_G\,d_p} = \frac{27\,640 \times 1{,}8 \times 10^{-5}}{1{,}2 \times 0{,}026} = 15{,}9 \text{ m/s}
    $$

    $$
    Re_{t2} = \sqrt{3 \times 1{,}27 \times 10^8} = 19\,516
    $$

    $$
    U_{t2} = \frac{19\,516 \times 1{,}8 \times 10^{-5}}{1{,}2 \times 0{,}026} = 11{,}3 \text{ m/s}
    $$

    En cours, on a aussi calculé la vitesse moyenne de la plage de fonctionnement de chaque particule :

    $$
    \bar U_1 = \frac{U_{t1} + U_{mf1}}{2} = \frac{15{,}9 + 1{,}85}{2} = 8{,}9 \text{ m/s}
    $$

    $$
    \bar U_2 = \frac{11{,}3 + 1{,}30}{2} = 6{,}3 \text{ m/s}
    $$

    **3. Perte de pression** : on calcule les deux couches avec $\Delta P_{f,i} = (\rho_{p,i} - \rho_G)\,(1 - \varepsilon_i)\,g\,Z_i$, puis on fait la somme $\Delta P_f = \Delta P_{f1} + \Delta P_{f2}$.

    $$
    \Delta P_{f1} = (400 - 1{,}2) \times (1 - 0{,}445) \times 9{,}81 \times 1{,}75 = 3\,800 \text{ Pa}
    $$

    $$
    \Delta P_{f2} = (200 - 1{,}2) \times (1 - 0{,}560) \times 9{,}81 \times 0{,}25 = 215 \text{ Pa}
    $$

    $$
    \Delta P_f = 3\,800 + 215 = 4\,014 \text{ Pa} \approx 4{,}0 \text{ kPa}
    $$

    Nos notes donnent les mêmes résultats.

!!! note "Problème 2 du partiel"

    Le problème 2 porte sur des particules sphériques de sol pollué, de diamètre compris entre 1,7 et 2,6 mm et de masse volumique comprise entre 1 010 et 1 050 kg/m³, fluidisées par de l'air. Les questions ne figurent pas sur nos captures : ajoute-les si tu as la copie complète.
