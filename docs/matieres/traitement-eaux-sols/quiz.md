---
matiere: traitement-eaux-sols
type: quiz
description: "10 questions sur la décantation, le TH, la filtration, la fluidisation et la phytoremédiation, avec le score et l'explication."
ia: true
---
# Quiz : traitement de l'eau et du sol

<div class="onglets-fiches m-environnement" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

Clique sur une réponse : la correction et l'explication s'affichent tout de suite. Ton meilleur score est gardé sur cet appareil.

<div class="quiz" markdown>

1. La loi de Stokes n'est valable que si…

    - [x] le régime est laminaire ($Re_s < 1$).
    - [ ] le régime est turbulent ($Re_s > 1\,000$).
    - [ ] la particule est plus légère que l'eau.

    > Après avoir trouvé $V_s$, on recalcule $Re_s = V_s\,\rho_f\,d_s / \mu_f$ pour vérifier.

2. Dans la loi de Stokes, comment la vitesse de chute dépend-elle du diamètre ?

    - [ ] Elle est proportionnelle à $d$.
    - [x] Elle est proportionnelle à $d^2$.
    - [ ] Elle est proportionnelle à $d^3$.
    - [ ] Elle n'en dépend pas.

    > $V_s = g\,(\rho_s - \rho_L)\,d^2 / (18\,\mu)$ : diamètre doublé, vitesse multipliée par 4.

3. Un décanteur traite 0,1 m³/s sur 50 m². Quelle vitesse de Hazen ?

    - [ ] 0,02 m/s
    - [x] 0,002 m/s
    - [ ] 5 m/s
    - [ ] 500 m/s

    > $V_{Hazen} = Q / S = 0{,}1 / 50 = 0{,}002$ m/s. Les particules qui chutent plus vite sont retenues.

4. Une eau contient 80 mg/L de Ca²⁺ et 12 mg/L de Mg²⁺. Quel est son TH ?

    - [ ] 9,2 °F
    - [x] environ 25 °F
    - [ ] 92 °F
    - [ ] 2,5 °F

    > $[Ca] = 0{,}080 / 40{,}1 = 0{,}00200$ mol/L ; $[Mg] = 0{,}012 / 24{,}3 = 0{,}00049$ mol/L ; $TH = 0{,}00249 \times 10^4 \approx 25$ °F.

5. Dans le coefficient $a$ de l'équation de filtration, comment apparaît la surface $A$ ?

    - [ ] À la puissance 1
    - [x] Au carré
    - [ ] Elle n'apparaît pas

    > $a = \mu R_G W / (2\,\Delta P\,A^2)$. Dans $b = \mu R_F / (\Delta P\,A)$, elle n'est pas au carré.

6. Quel nombre faut-il connaître **par cœur** pour le partiel de fluidisation ?

    - [ ] $Re_{mf}$
    - [x] Le nombre d'Archimède $Ar$
    - [ ] La porosité $\varepsilon_{mf}$
    - [ ] Les constantes $C_1$ et $C_2$

    > $Ar = \rho_g\,(\rho_p - \rho_g)\,d_p^3\,g / \mu_g^2$. Les autres relations étaient données dans l'énoncé.

7. Dans la formule $\rho_{air} = 3{,}485 \times 10^{-3} \times P / T$, quelle valeur de $T$ pour de l'air à 70 °C ?

    - [ ] 70
    - [x] 343,15
    - [ ] 203,15
    - [ ] 0,07

    > $T$ en kelvins : 70 + 273,15 = 343,15 K. $P$ en Pa.

8. Dans la perte de pression à travers un lit fluidisé, quel terme représente la part de solide ?

    - [ ] $\varepsilon$
    - [x] $1 - \varepsilon$
    - [ ] $\varepsilon^3$

    > $\Delta P_f = \sum (\rho_p - \rho_g)(1 - \varepsilon)\,g\,Z$ : c'est le poids apparent du solide qui est porté par le gaz.

9. On calcule $Re_t = \sqrt{3\,Ar}$ et on trouve une valeur inférieure à 1. Que faire ?

    - [ ] Garder la valeur.
    - [x] Passer en régime de Stokes : $Re_t = Ar / 18$.
    - [ ] Prendre $Re_t = 1$.

    > $\sqrt{3\,Ar}$ vaut pour les grosses particules. Pour les très fines, c'est le régime de Stokes.

10. La constante de décroissance d'un polluant vaut $k$ = 0,05 an⁻¹. Combien de temps pour en éliminer 90 % ?

    - [ ] 2 ans
    - [ ] 18 ans
    - [x] environ 46 ans
    - [ ] 90 ans

    > $t = \ln 10 / k = 2{,}303 / 0{,}05 \approx 46$ ans.

</div>
