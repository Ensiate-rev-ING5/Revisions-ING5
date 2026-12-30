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

Clique sur une réponse : la correction et l'explication s'affichent tout de suite. « Recommencer » tire 10 nouvelles questions parmi les 30 du quiz. Ton meilleur score est gardé sur cet appareil.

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

11. $F_T$ est la somme de la poussée d'Archimède et du frottement, $F_m$ le poids. Quand y a-t-il **flottation** ?

    - [x] $F_T > F_m$
    - [ ] $F_T < F_m$
    - [ ] $F_T = F_m$

    > Si le poids l'emporte, la particule décante. À l'égalité, elle reste en suspension.

12. Quelle est la concentration en solide des boues à la **sortie du filtre-presse** ?

    - [ ] 1,5 à 3 %
    - [ ] 5 à 10 %
    - [x] 30 à 35 %
    - [ ] 80 à 90 %

    > 1,5 à 3 % à l'entrée du décanteur, 5 à 10 % au fond du décanteur, 30 à 35 % après le filtre-presse.

13. Pour qu'un décanteur retienne une particule, quelle dimension compte ?

    - [ ] Sa profondeur
    - [x] Sa surface horizontale
    - [ ] Son volume uniquement

    > La condition de Hazen est $V_s \ge Q / S$ : la profondeur n'y apparaît pas.

14. La loi de Stokes donne une vitesse **négative** pour une goutte de graisse. Qu'est-ce que ça veut dire ?

    - [ ] Il y a forcément une erreur de calcul.
    - [ ] La goutte reste immobile.
    - [x] La goutte est plus légère que l'eau et remonte.

    > $\rho_s < \rho_L$ : c'est de la flottation. La graisse a une densité de 0,93 environ.

15. Avec quoi régénère-t-on la résine d'un adoucisseur ?

    - [ ] De la chaux
    - [x] Du sel (NaCl)
    - [ ] Un acide
    - [ ] Du chlore

    > La résine saturée en calcium et magnésium est régénérée par le sel, d'où le bac à sel.

16. Quelle plage de TH faut-il respecter selon le cours ?

    - [ ] 0 à 5 °F
    - [x] 10 à 15 °F
    - [ ] 30 à 40 °F
    - [ ] 70 à 80 °F

    > La Vittel, avec environ 77 °F, est une eau très dure.

17. Dans $t/V = aV + b$, que permet de calculer la **pente** $a$ ?

    - [x] La résistance spécifique du gâteau $R_G$
    - [ ] La résistance du support $R_F$
    - [ ] Le volume de lavage

    > L'ordonnée à l'origine $b$ donne la résistance du support $R_F$.

18. Comment $R_G$ et $R_F$ doivent-ils se comparer pour un filtre bien adapté, selon le cours ?

    - [x] $R_G$ est grand devant $R_F$.
    - [ ] $R_F$ est grand devant $R_G$.
    - [ ] Les deux sont nuls.

    > C'est le signe que le filtre est adapté à l'installation : le support ne freine presque pas.

19. Un cycle compte 40 min de filtration, 10 min de lavage et 10 min de nettoyage, pour 2 m³ filtrés. Quelle production par jour ?

    - [ ] 24 m³
    - [x] 48 m³
    - [ ] 72 m³
    - [ ] 120 m³

    > $t_c = 60$ min, donc 24 cycles par jour : $24 \times 2 = 48$ m³. Ne compter que la filtration donnerait 72 m³.

20. Une suspension contient 12 g de solide par kg, avec $\rho_F$ = 1 000 kg/m³. Que vaut $W$ ?

    - [ ] 0,012 kg/m³
    - [ ] 1,2 kg/m³
    - [x] 12 kg/m³
    - [ ] 12 000 kg/m³

    > $W = 0{,}012 \times 1\,000 = 12$ kg de solide sec par m³ de filtrat.

21. En filtration à **débit constant**, que devient la différence de pression au cours du temps ?

    - [ ] Elle baisse.
    - [ ] Elle reste constante.
    - [x] Elle augmente.

    > Le gâteau s'épaissit et freine l'écoulement. Quand on atteint la pression maximale, on passe à pression constante.

22. L'eau à 10 °C a une viscosité cinématique de 1,306 × 10⁻⁶ m²/s. Quelle est sa viscosité dynamique ?

    - [ ] 1,306 × 10⁻⁹ Pa·s
    - [ ] 1,306 × 10⁻⁶ Pa·s
    - [x] 1,306 × 10⁻³ Pa·s
    - [ ] 1,306 Pa·s

    > $\mu = \nu \times \rho = 1{,}306 \times 10^{-6} \times 1\,000 = 1{,}306 \times 10^{-3}$ Pa·s.

23. Qu'est-ce que la **désorption** thermique ?

    - [ ] Fixer les polluants à la surface d'un solide
    - [x] Chauffer le sol pour faire passer les polluants en phase gazeuse
    - [ ] Faire pomper les polluants par des plantes
    - [ ] Dissoudre les polluants dans l'eau

    > Se fixer à la surface d'un solide, c'est l'adsorption. Les plantes, c'est la phytoremédiation.

24. Vers quelle température travaille-t-on en désorption thermique en France, selon le cours ?

    - [ ] 100 °C
    - [ ] 250 °C
    - [x] 550 °C
    - [ ] 1 200 °C

    > On chauffe par étapes, la première vers 250 °C. En Allemagne, c'est environ 100 °C de plus.

25. Entre quelles vitesses d'air fait-on fonctionner un lit fluidisé ?

    - [ ] En dessous de $U_{mf}$
    - [x] Entre $U_{mf}$ et $U_t$
    - [ ] Au-dessus de $U_t$

    > Sous $U_{mf}$, le lit reste fixe. Au-delà de $U_t$, les particules sont emportées.

26. On double le diamètre des particules. Par combien le nombre d'Archimède est-il multiplié ?

    - [ ] 2
    - [ ] 4
    - [x] 8
    - [ ] 16

    > $Ar$ dépend de $d_p^3$ : $2^3 = 8$. Une erreur sur le diamètre fausse donc tout le calcul.

27. Pour des particules très fines, en régime de Stokes, $Ar$ = 9. Que vaut $Re_t$ ?

    - [x] 0,5
    - [ ] 2
    - [ ] 5,2
    - [ ] 162

    > $Re_t = Ar / 18 = 9 / 18 = 0{,}5$, bien inférieur à 1. La formule $\sqrt{3\,Ar}$ (5,2) vaut pour les grosses particules.

28. Dans un lit fluidisé qui sert à **trier** des particules, où vont les plus légères ?

    - [x] En haut du lit
    - [ ] En bas du lit
    - [ ] Elles se répartissent partout de façon égale.

    > Les plus lourdes restent en bas.

29. Des arbres transpirent 5 000 000 L/an par hectare, l'eau du sol contient 2 mg/L de polluant et $FC$ = 0,8. Quelle quantité extraite par an ?

    - [ ] 0,8 kg/ha
    - [x] 8 kg/ha
    - [ ] 10 kg/ha
    - [ ] 8 000 kg/ha

    > $U = FC \times T \times C = 0{,}8 \times 5 \times 10^6 \times 2 = 8 \times 10^6$ mg, soit 8 kg/an/ha.

30. Les plantes extraient 8 kg/an d'un polluant dont le sol contient 100 kg au départ. Que vaut $k$ ?

    - [ ] 0,008 an⁻¹
    - [x] 0,08 an⁻¹
    - [ ] 12,5 an⁻¹
    - [ ] 800 an⁻¹

    > $k = U / M_0 = 8 / 100 = 0{,}08$ an⁻¹.

</div>
