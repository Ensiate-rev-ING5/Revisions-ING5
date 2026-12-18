---
matiere: traitement-eaux-sols
type: examen
description: "Les erreurs de calcul qui reviennent (unités, puissances de 10, 1 − ε) et ce qu'on sait du partiel."
ia: true
---
# Pièges et examen : eaux et sols

<div class="onglets-fiches m-environnement" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## Les pièges fréquents

Ce sont les erreurs que nous avons faites nous-mêmes en cours (voir les encadrés rouges des [exercices](exercices.md)).

!!! danger "Les puissances de 10"

    Un diamètre de 10 µm s'écrit $10 \times 10^{-6}$ m, et il est élevé au cube dans $Ar$. Une erreur d'une puissance de 10 sur $Ar$ fausse tout le reste : $Re_{mf}$, $U_{mf}$, $U_t$ et $\varepsilon_{mf}$. Avant de continuer, vérifie l'ordre de grandeur.

!!! danger "Les densités sans unité"

    Quand l'énoncé donne 2,65 pour le sable, c'est une densité : multiplie par 1 000 pour avoir 2 650 kg/m³.

!!! danger "Les températures en kelvins"

    Dans $\rho_{air} = 3{,}485 \times 10^{-3} \, P/T$ et dans la formule de $\mu_{air}$, $T$ est en **kelvins** (70 °C = 343,15 K). Les pressions sont en Pa (1 bar = 10⁵ Pa).

!!! danger "1 − ε et pas ε"

    Dans la perte de pression, c'est la part de **solide** qui compte : $(1 - \varepsilon)$.

!!! danger "Choisir la bonne formule de Re\_t"

    $Re_t = \sqrt{3\,Ar}$ vaut pour les grosses particules. Si on trouve $Re_t < 1$, on est en régime de Stokes : $Re_t = Ar/18$.

!!! danger "Stokes sans vérifier le régime"

    La loi de Stokes n'est valable qu'en régime laminaire. Calcule le Reynolds avec la vitesse trouvée.

!!! danger "Filtration en deux phases"

    Quand on passe de débit constant à pression constante, le gâteau de la première phase est toujours là : $t_2$ dépend de $V_T^2 - V_1^2$, pas de $(V_T - V_1)^2$.

!!! danger "La surface au carré"

    Dans $a = \mu R_G W / (2\,\Delta P\,A^2)$, la surface est au **carré**. Dans $b = \mu R_F / (\Delta P\,A)$, elle ne l'est pas.

## L'examen

D'après le partiel d'entraînement distribué en cours (« Partiel : Traitement des sols », classe ING5) :

- **Durée** : 2 h.
- **Calculatrice autorisée.**
- **Problème 1** : tri de particules de sol traitées et non traitées dans un lit fluidisé à l'air ($U_{mf}$, $U_t$, perte de pression sur deux couches). Énoncé complet et correction dans l'[exercice 11](exercices.md#exercice-11-partiel-tri-de-particules-en-lit-fluidise).
- **Problème 2** : particules de sol pollué de 1,7 à 2,6 mm, fluidisées par de l'air.
- **À apprendre par cœur** (le prof l'a dit en cours) : le nombre d'Archimède. Les autres relations ($Re_{mf}$, $Re_t$, $\Delta P_f$ et leurs constantes) étaient données dans l'énoncé.

Les exercices 6, 7 et 11 sont le meilleur entraînement pour ce partiel.

!!! note "À compléter par la promo"

    Après l'examen, ajoute ici les documents autorisés et les thèmes qui sont tombés (pas le sujet lui-même).

    - Documents autorisés : …
    - Thèmes tombés en 2026-2027 : …

## Check-list de la veille

- [ ] Je sais expliquer décantation, flottation, floculation et le bilan des forces sur une particule.
- [ ] Je connais les concentrations en solide : 1,5-3 %, 5-10 %, 30-35 %.
- [ ] Je sais appliquer Stokes et vérifier le Reynolds.
- [ ] Je sais calculer un TH à partir de concentrations en mg/L.
- [ ] Je sais tirer $a$ et $b$ d'un tableau t, V, puis $R_G$ et $R_F$.
- [ ] Je sais calculer un temps de cycle et une production journalière.
- [ ] Je connais $Ar$ par cœur et je sais enchaîner $Re_{mf}$, $U_{mf}$, $Re_t$, $U_t$, $\varepsilon_{mf}$, $\Delta P$.
- [ ] Je sais calculer un temps de dépollution par phytoremédiation.
