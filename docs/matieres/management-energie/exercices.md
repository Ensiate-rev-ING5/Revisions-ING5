---
matiere: management-energie
type: exercices
description: "Les exercices des 4 séquences : assujettissement et EFA, surfaces, Crelat, données OPERAT, temps de retour, ajustement climatique, Cabs, ECS, actions et études de cas."
ia: true
---

# Exercices corrigés : décret tertiaire

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-file-document-edit-outline: Partiels blancs](partiels.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! abstract "Temps estimé pour tout faire : environ 6 h 50"
    Les temps sont ceux annoncés sur les diapositives du cours. Ils supposent de refaire l'exercice **sans regarder la correction**, calculatrice en main.

Les énoncés reprennent les exercices des 4 séquences. Quand le support donne un corrigé (exercices 5 et 8, exemple de temps de retour), il est repris tel quel. Pour les autres, la correction a été rédigée pour le site : compare avec ce qui a été dit en classe.

!!! warning "Exercice 6 et étude de cas n°1 : devoir maison noté"
    Ces deux sujets sont à rendre (devoir maison individuel). Le site ne donne donc **pas leur corrigé** : seulement la méthode, avec un exemple sur des chiffres fictifs.

## Exercice 1 : l'assujettissement

:material-timer-outline: Environ 15 min
{ .duree }

Tu es energy manager. Pour chaque cas, dis si le bâtiment est assujetti et combien il y a d'**EFA** (entités fonctionnelles assujetties).

- **Cas 1 :** une tour à La Défense, détenue par le Propriétaire 1, occupée par le seul Locataire Y sur 4 niveaux de 2 000 m². Le rez-de-chaussée abrite les parties communes du propriétaire.
- **Cas 2 :** la même tour, occupée par le Locataire Y (2 niveaux) et le Locataire Z (2 niveaux).
- **Cas 3 :** la même tour avec les Locataires Y (2 niveaux) et Z (1 niveau), plus un niveau de **logements**.
- **Cas 4 :** un centre commercial de 13 commerces exploités par 7 commerçants (A à G), avec un bureau du propriétaire (2 356 m²), un mail (17 589 m²) et 2 niveaux de parking (2 × 10 000 m²).

??? success "Correction proposée"
    **Le critère :** on cherche la surface tertiaire cumulée (≥ 1 000 m² ?), puis on compte **un EFA par établissement** qui exploite des locaux tertiaires. Les parties communes d'un immeuble de bureaux ne sont pas une EFA : leurs consommations sont réparties **aux tantièmes** entre les occupants.

    | Cas | Surface tertiaire | Assujetti ? | EFA |
    |---|---|---|---|
    | 1 | $4 \times 2\,000 = 8\,000$ m² | Oui | **1** : Locataire Y |
    | 2 | $4 \times 2\,000 = 8\,000$ m² | Oui | **2** : Y et Z |
    | 3 | $3 \times 2\,000 = 6\,000$ m² (les logements ne sont pas tertiaires) | Oui, bâtiment mixte | **2** : Y et Z |
    | 4 | voir ci-dessous | Oui | **9** |

    **Cas 4.** Un commerçant qui exploite plusieurs lots dans le même centre forme **un seul** établissement : on cumule ses surfaces.

    | EFA | Lots | Surface |
    |---|---|---|
    | Commerçant A | 1, 6, 7, 13 | $1\,500 + 1\,000 + 900 + 4\,569 = 7\,969$ m² |
    | Commerçant B | 2, 8 | $120 + 589 = 709$ m² |
    | Commerçant C | 3, 12 | $2\,563 + 1\,796 = 4\,359$ m² |
    | Commerçant D | 4 | 1 586 m² |
    | Commerçant E | 5 | 3 568 m² |
    | Commerçant F | 9 | 654 m² |
    | Commerçant G | 10, 11 | $723 + 1\,682 = 2\,405$ m² |
    | Propriétaire | Bureau | 2 356 m² |
    | Exploitant du centre | Espaces communs (mail) et parkings | 17 589 m² (+ 20 000 m² de parking pour les consommations) |

    B (709 m²) et F (654 m²) sont sous 1 000 m², mais ils sont assujettis car ils sont dans un bâtiment dont le cumul tertiaire dépasse le seuil. Dans un centre commercial, les espaces communs forment **une EFA à part**, déclarée par l'exploitant du centre. Les parkings ne comptent pas pour le seuil mais leurs consommations sont déclarées.

## Exercice 2 : identifier les surfaces

:material-timer-outline: Environ 15 min
{ .duree }

Pour chaque unité foncière, donne le nombre d'EFA et les surfaces assujetties.

- **Cas 5 (unité foncière 1) :** bureau 200 m², école 2 000 m², parking 2 000 m².
- **Cas 6 (unité foncière 2) :** logement 100 m², bureau 2 40 m², bureau 1 20 m², commerce en rez-de-chaussée 900 m².
- **Cas 7 (unité foncière 3, Île-de-France, un seul exploitant) :** bâtiment A avec accueil 90 m², deux zones industrielles de 20 000 et 40 000 m², logement 1 000 m² ; bâtiment B avec restaurant 3 900 m², bureau 1 9 560 m², logistique 14 400 m², parking 10 000 m².
- **Unité foncière 4 (PACA) :** parking 900 m², bureau 1 1 200 m², locataire 1 400 m², école 1 000 m².

!!! info "Données utiles"
    - Assujetti si la surface **tertiaire** cumulée de l'unité foncière atteint au moins 1 000 m².
    - Ne comptent pas comme tertiaire : logement, industrie, parking (le parking compte seulement dans la surface de consommations).
    - En principe une EFA par occupant (ou exploitant) tertiaire.

??? success "Correction proposée"
    **Cas 5.** Surface tertiaire pour le seuil : $200 + 2\,000 = 2\,200$ m² (le parking ne compte pas) → **assujetti**, **2 EFA** : le bureau (200 m²) et l'école (2 000 m²). Les consommations du parking sont réparties entre eux.

    **Cas 6.** Surface tertiaire : $40 + 20 + 900 = 960$ m² < 1 000 m² (le logement n'est pas tertiaire) → **pas assujetti**, **0 EFA**.

    **Cas 7.** L'industrie et le logement ne sont pas tertiaires. Le site a un seul exploitant, c'est donc **1 EFA** :

    $$
    S_{tertiaire} = S_{accueil} + S_{restaurant} + S_{bureau} + S_{logistique} = 90 + 3\,900 + 9\,560 + 14\,400 = 27\,950 \text{ m²}
    $$

    Surface de consommations (avec le parking) : $27\,950 + 10\,000 = 37\,950$ m². La logistique est tertiaire si les produits finis sont stockés durablement (pas en flux tendu).

    **Unité foncière 4.** Surface tertiaire : $1\,200 + 400 + 1\,000 = 2\,600$ m² → **assujetti**, **3 EFA** (bureau 1, locataire 1, école). Elle est dans une autre région : ce n'est **pas le même site** que l'unité foncière 3.

## Exercice 3 : déterminer l'objectif Crelat

:material-timer-outline: Environ 15 min
{ .duree }

À partir du cas 7, détermine les objectifs en valeur relative. Les bâtiments sont alimentés en gaz et en électricité. Le schéma de comptage donne :

- **gaz** : un compteur général, des sous-compteurs sur les deux industries, sur le logement et sur le restaurant. L'accueil n'a **pas** de sous-compteur. Le bureau, la logistique et le parking n'ont pas de gaz.
- **électricité** : un compteur général et des sous-compteurs partout, **sauf sur le logement**.

Les consommations 2010-2019 sont celles du tableau du support. Étudie-les et conclus.

!!! note "Valeurs reprises de l'exercice 2 (cas 7)"
    - Surfaces tertiaires : accueil 90 m², restaurant 3 900 m², bureau 1 9 560 m², logistique 14 400 m², soit $S_{tertiaire} = 27\,950$ m².
    - Avec le parking (10 000 m²) : surface de consommations $= 37\,950$ m².
    - 1 seule EFA (un seul exploitant).

!!! info "Données utiles"
    - Zone sans compteur, par différence : $C_{zone} = C_{général} - \sum C_{sous\text{-}compteurs}$.
    - Ratio : $C_{réf} = C_{tertiaire} / S$ (kWh/m²/an) ; $C_{relat} = (1 - r) \times C_{réf}$ avec $r$ = 40 %, 50 %, 60 % en 2030, 2040, 2050.

??? success "Correction proposée"
    **Étape 1 : reconstituer les zones sans compteur par différence.**

    $$
    C_{gaz,\,accueil} = C_{gaz,\,total} - C_{ind\,1} - C_{ind\,2} - C_{logement} - C_{restaurant}
    $$

    Pour 2010 : $12\,237\,646 - 1\,589\,356 - 1\,679\,710 - 15\,712 - 18\,724 = 8\,934\,144$ kWh.

    $$
    \begin{aligned}
    C_{tertiaire} = {} & C_{gaz,\,accueil} + C_{gaz,\,resto} \\
    & + C_{élec,\,accueil} + C_{élec,\,resto} + C_{élec,\,bureau} + C_{élec,\,logistique} + C_{élec,\,parking}
    \end{aligned}
    $$

    | Année | Gaz « accueil » par différence (kWh) | Total tertiaire (kWh) | Ratio sur 37 950 m² (kWh/m²/an) |
    |---|---|---|---|
    | 2010 | 8 934 144 | 16 898 668 | 445,3 |
    | 2012 | 9 992 052 | 18 930 701 | 498,8 |
    | 2015 | 10 373 983 | 18 576 463 | 489,5 |
    | **2017** | 11 011 506 | **20 332 376** | **535,8** |
    | 2019 | 8 023 675 | 16 129 381 | 425,0 |

    **Étape 2 : l'objectif si on prend les chiffres tels quels.** L'année la plus consommatrice est 2017 :

    $$
    C_{relat,\,2030} = (1 - 0{,}40) \times 535{,}8 = 321{,}5 \text{ kWh/m²/an}
    $$

    $$
    C_{relat,\,2040} = (1 - 0{,}50) \times 535{,}8 = 267{,}9 \text{ kWh/m²/an}
    $$

    $$
    C_{relat,\,2050} = (1 - 0{,}60) \times 535{,}8 = 214{,}3 \text{ kWh/m²/an}
    $$

    **Étape 3 : conclure.** Ces chiffres ne tiennent pas. Un accueil de **90 m²** qui consommerait 8 à 11 GWh de gaz par an, c'est impossible. De même, le logement reçoit par différence 2 à 11 GWh d'électricité. La différence entre le compteur général et les sous-compteurs contient des pertes, des usages oubliés ou des compteurs faux. Avant de choisir une année de référence, il faut donc **poser des sous-compteurs** (gaz de l'accueil, électricité du logement) et, faute d'historique fiable, **reconstituer** la consommation de référence comme le prévoit l'article 3 de l'arrêté (campagne de mesures ou sous-comptage, puis comparaison avec l'activité historique). Il ne faut pas les extrapoler.

## Exercice 4 : les données à déclarer

:material-timer-outline: Environ 30 min
{ .duree }

Bâtiment Mira : tu dois définir les consommations brutes à déclarer sur OPERAT pour chaque EFA (année de référence, 2020, 2021 et 2022). Le bâtiment est alimenté par un réseau de froid (Fraîcheur de Paris, compteur C1) et un réseau de chaleur (CPCU, compteur C2), **sans compteurs divisionnaires**. L'électricité est sous-comptée (C3 à C9).

| Occupant | Surface (m²) | Début de location |
|---|---|---|
| EFA 1 (locataire X1) | 10 265 | 01/01/2009 |
| EFA 1 – X1 | 5 465 | 01/01/2009 |
| EFA 2 – X2 (sous-locataire) | 3 899 | 01/01/2012 |
| EFA 3 (locataire Y) | 11 268 | 01/01/2014 |
| EFA 4 (espaces de restauration) | 6 200 | 01/01/2006 |
| Appartement | 900 | 01/01/2009 |
| Parties communes | 15 975 | 01/01/2005 |
| Espaces communs annexes | 1 295 | 01/01/2006 |

!!! info "Données utiles"
    - Année de référence : entre 2010 et 2019, pas avant la première année pleine d'exploitation de l'EFA.
    - Sans compteur divisionnaire, un réseau (chaud ou froid) se répartit à la surface : $C_{EFA} = C_{réseau} \times S_{EFA} / S_{desservie}$.

??? success "Démarche corrigée"
    **1. Quelles années de référence sont possibles ?** Pas avant 2010, et pas avant la première année pleine d'exploitation.

    | EFA | Arrivée | Années de référence possibles |
    |---|---|---|
    | EFA 1, EFA 1 – X1 | 2009 | 2010 à 2019 |
    | EFA 2 – X2 | 01/01/2012 | 2012 à 2019 |
    | EFA 3 | 01/01/2014 | 2014 à 2019 |
    | EFA 4 | 2006 | 2010 à 2019 |

    L'appartement n'est **pas tertiaire** : ce n'est pas une EFA, mais sa consommation doit être retirée.

    **2. Comment répartir les réseaux sans sous-compteur ?** Au prorata des surfaces (ou des tantièmes), pour chaque EFA $i$ :

    $$
    C_{réseau,\,i} = C_{réseau,\,total} \times \frac{S_i}{S_{totale\ desservie}}
    $$

    **3. Remplir le tableau a + b + c + d pour chaque EFA et chaque année :**

    - **a** (individuelles) : le ou les compteurs électriques du lot ;
    - **b** (réparties) : la quote-part de C1 (froid) et de C2 (chaud) ;
    - **c** (espaces communs) : la quote-part de l'électricité des parties communes ;
    - **d** (espaces annexes) : déclarée par le **propriétaire**.

    **4. Déclarer du brut**, dans l'unité d'achat : OPERAT convertit (chaleur × 0,77, froid × 0,25) et ajuste le climat.

## Exercice 5 : calculer un temps de retour

:material-timer-outline: Environ 20 min
{ .duree }

On veut remplacer toutes les lampes par des LED de 18 W. Prix de l'énergie : 100 €/MWh. 53 semaines par an. Achat et pose : 10 € par LED.

| Inventaire | Nombre | Puissance (W) | Fonctionnement |
|---|---|---|---|
| Fluo compact | 120 | 26 | 8 h à 18 h, 5 j/7 |
| Tube fluorescent | 25 | 36 | 7 h à 17 h, 7 j/7 |
| Tube fluorescent | 35 | 58 | 7 h à 17 h, 5 j/7 |
| Fluo compact | 150 | 18 | 8 h à 20 h, 5 j/7 |
| LED | 80 | 24 | 24 h/24, 7 j/7 |

1. Calcule le temps de retour brut.
2. Est-ce rentable ?

!!! info "Données utiles"
    - $E = n \times P \times t$ ; durée annuelle $t = h_{semaine} \times 53$.
    - Prix : 100 €/MWh $= 0{,}1$ €/kWh ; 1 kWh = 1 000 Wh.
    - Temps de retour brut : $TRB = \dfrac{\text{Investissement}}{\text{Économies annuelles}}$, avec investissement $= n_{LED} \times 10$ €.

??? success "Correction (celle du cours)"
    **Durées annuelles :** $t = h_{semaine} \times 53$. Par exemple, $50 \times 53 = 2\,650$ h pour 8 h-18 h sur 5 jours.

    **Consommation actuelle :** $E = n \times P \times t$, puis $\text{Coût} = E \times 0{,}1$ €/kWh.

    | Ligne | Puissance (kW) | h/an | kWh/an | €/an |
    |---|---|---|---|---|
    | Fluo compact 26 W | $120 \times 0{,}026 = 3{,}12$ | 2 650 | 8 268 | 826,80 |
    | Tube 36 W | $25 \times 0{,}036 = 0{,}90$ | 3 710 | 3 339 | 333,90 |
    | Tube 58 W | $35 \times 0{,}058 = 2{,}03$ | 2 650 | 5 379,5 | 537,95 |
    | Fluo compact 18 W | $150 \times 0{,}018 = 2{,}70$ | 3 180 | 8 586 | 858,60 |
    | LED 24 W | $80 \times 0{,}024 = 1{,}92$ | 8 904 | 17 095,68 | 1 709,57 |
    | **Total** | 10,67 | | **42 668** | **4 266,82** |

    **Après passage aux LED de 18 W** (même calcul avec $P = 18$ W) : 30 470,76 kWh/an, soit **3 047,08 €/an**.

    $$
    \text{Investissement} = 410 \times 10 = 4\,100 \text{ €}
    $$

    $$
    TRB = \frac{\text{Investissement}}{\text{Économies}} = \frac{4\,100}{4\,266{,}82 - 3\,047{,}08} = \frac{4\,100}{1\,219{,}74} = 3{,}36 \text{ ans}
    $$

    **Oui, c'est rentable.** Pour aller plus loin, le cours rappelle que les LED durent environ **4 fois plus longtemps**, ce qui réduit aussi la maintenance.

    !!! tip "Remarque"
        Les 150 fluo compactes sont déjà à 18 W : les remplacer ne fait rien gagner. Sans elles, l'investissement tombe à $260 \times 10 = 2\,600$ € et $TRB = \dfrac{2\,600}{1\,219{,}74} = 2{,}13$ ans.

## Exercice 6 : ajuster les consommations (méthode)

:material-timer-outline: Environ 50 min
{ .duree }

Sujet du devoir maison : choisir la meilleure année de référence de l'**EFA 3** du bâtiment Mira après ajustement climatique, puis la comparer à 2020, 2021 et 2022. Station Paris-Montsouris : $DJ_{Chauf,\,moyen} = 2\,214$ et $DJ_{Refroid,\,moyen} = 130$.

!!! note "Valeurs reprises de l'exercice 4"
    - EFA 3 (locataire Y) : 11 268 m², arrivée le 01/01/2014, donc années de référence possibles de 2014 à 2019.
    - Réseaux de chaleur et de froid sans sous-compteur : répartition à la surface.

??? note "La méthode, sur des chiffres fictifs"
    **Étape 1 : la part de l'EFA.** Sans sous-compteur, on répartit le réseau de chaleur et le réseau de froid **à la surface** :

    $$
    C_{EFA} = C_{réseau} \times \frac{S_{EFA}}{S_{desservie}}
    $$

    **Étape 2 : ajuster le chauffage.** Exemple fictif : 1 000 000 kWh de chauffage en 2013, année où $DJ_{Chauf} = 1\,961{,}9$.

    $$
    ACef_{Chauf} = \frac{Cef_{Chauf}}{DJ_{Chauf}(n)} \times \big[ DJ_{moyen} - DJ(n) \big] = \frac{1\,000\,000}{1\,961{,}9} \times (2\,214 - 1\,961{,}9) = +128\,498 \text{ kWh}
    $$

    $$
    C_{ajustée} = C_{brute} + ACef = 1\,000\,000 + 128\,498 = 1\,128\,498 \text{ kWh}
    $$

    2013 a été plus douce que la moyenne : on **ajoute** de la consommation.

    **Étape 3 : ajuster le froid.** Exemple fictif : 100 000 kWh de froid en 2013, $DJ_{Refroid} = 77$.

    $$
    ACef_{Refroid} = \frac{100\,000}{77} \times (130 - 77) = +68\,831 \text{ kWh}
    $$

    **Étape 4 : additionner** chauffage ajusté, froid ajusté et électricité (non ajustée) pour chaque année possible (2014 à 2019 pour l'EFA 3).

    **Étape 5 : choisir** l'année ajustée la plus élevée comme référence, puis comparer 2020, 2021 et 2022 (ajustées elles aussi) à $C_{relat,\,2030} = 0{,}6 \times C_{ref}$.

## Exercice 7 : calculer la valeur absolue Cabs

:material-timer-outline: Environ 35 min
{ .duree }

Le locataire de l'EFA 3 (Paris, altitude 20 m, zone H1a) a réparti ses 11 268 m² en trois zones. Calcule le Cabs de l'EFA, puis compare-le à la consommation 2022.

| Zone | Surface (m²) | Heures ouvrées | Salariés | $T_{occ}$ |
|---|---|---|---|---|
| Bureaux standards | 5 000 | 10 h/j, lundi au vendredi | 250 | 80 % |
| Open space | 3 000 | 8 h/j, lundi au vendredi | 300 | 90 % |
| Flex office | 3 268 | 10 h/j, lundi au samedi | 100 | 50 % |

!!! note "Valeurs reprises de l'exercice 4"
    - EFA 3 : 11 268 m² au total ($5\,000 + 3\,000 + 3\,268$), à Paris, zone H1a, altitude 20 m.

!!! info "Données utiles"
    - Heures ouvrées annuelles : $h_{jour} \times j_{semaine} \times 52$.
    - Surface par poste : $Surf_{poste} = S_{zone} / \text{salariés}$.

??? success "Correction proposée"
    **Données de l'arrêté (H1a, < 400 m) :** $CVC = 57$ kWh/m²/an pour les trois sous-catégories. USE étalon : 50, 60 et 70 kWh/m²/an.

    **Heures ouvrées sur 52 semaines :** bureaux $10 \times 5 \times 52 = 2\,600$ h ; open space $8 \times 5 \times 52 = 2\,080$ h ; flex office $10 \times 6 \times 52 = 3\,120$ h.

    **Surface par poste :** $Surf_{poste} = \dfrac{S_{zone}}{\text{salariés}}$, soit $\dfrac{5\,000}{250} = 20$ ; $\dfrac{3\,000}{300} = 10$ ; $\dfrac{3\,268}{100} = 32{,}68$ m²/poste.

    **Bureaux standards :**

    $$
    USE = 50 \times \left[0{,}05 + 0{,}95 \times \frac{0{,}80}{0{,}70} \times \frac{18}{20} \times \frac{2\,600}{3\,120} + 0{,}28 \times \frac{2\,600 - 3\,120}{3\,120}\right] = 50 \times 0{,}8176 = 40{,}88
    $$

    **Open space :**

    $$
    USE = 60 \times \left[0{,}05 + 0{,}95 \times \frac{0{,}90}{0{,}70} \times \frac{15}{10} \times \frac{2\,080}{3\,120} + 0{,}28 \times \frac{2\,080 - 3\,120}{3\,120}\right] = 60 \times 1{,}1781 = 70{,}69
    $$

    **Flex office :**

    $$
    USE = 70 \times \left[0{,}05 + 0{,}95 \times \frac{0{,}50}{0{,}85} \times \frac{15}{32{,}68} \times \frac{3\,120}{3\,120} + 0\right] = 70 \times 0{,}3065 = 21{,}45
    $$

    | Zone | $C_{abs} = CVC + USE$ | $C_{abs} \times S$ (kWh/an) |
    |---|---|---|
    | Bureaux standards | $57 + 40{,}88 = 97{,}88$ | 489 405 |
    | Open space | $57 + 70{,}69 = 127{,}69$ | 383 057 |
    | Flex office | $57 + 21{,}45 = 78{,}45$ | 256 390 |

    $$
    C_{abs,\,EFA} = \frac{\sum C_{abs,\,i} \times S_i}{\sum S_i} = \frac{489\,405 + 383\,057 + 256\,390}{11\,268} = \frac{1\,128\,852}{11\,268} = 100{,}2 \text{ kWh/m²/an}
    $$

    **Conclusion :** l'EFA 3 ne doit pas dépasser environ **1 129 MWh/an**. Compare avec sa consommation 2022 ajustée (exercice 6) divisée par 11 268 m² : si elle est inférieure à 100,2 kWh/m²/an, l'objectif en valeur absolue est **déjà atteint**. L'open space, très dense (10 m²/poste), relève l'objectif ; le flex office peu occupé l'abaisse.

## Exercice 8 : la consommation d'eau chaude sanitaire

:material-timer-outline: Environ 20 min
{ .duree }

Inventaire des ballons d'ECS d'un site, qui fonctionnent toute l'année. Chaleur massique 1,162 ; réglage 60 °C ; eau froide 15 °C ; 1 kWh = 0,25 € ; taux de fonctionnement 60 %.

| Volume (L) | 15 | 30 | 50 | 100 | 2 000 |
|---|---|---|---|---|---|
| Nombre | 2 | 73 | 1 | 3 | 2 |

Quelle est la consommation de chaque volume ? Combien coûtent les ballons ? Quelles optimisations proposer ?

!!! info "Données utiles"
    - $c = 1{,}162$ Wh/(L·°C) : énergie pour chauffer 1 L d'eau de 1 °C ; diviser par 1 000 pour passer en kWh.
    - $\theta_{chaude} = 60$ °C, $\theta_{froide} = 15$ °C, 365 jours, $\tau = 60$ %, 0,25 €/kWh.

??? success "Correction (celle du cours)"
    $$
    E = \frac{c \times (\theta_{chaude} - \theta_{froide}) \times V \times n \times 365 \times \tau}{1\,000}
    $$

    Pour les ballons de 15 L : $E = \dfrac{1{,}162 \times (60 - 15) \times 15 \times 2 \times 365 \times 0{,}60}{1\,000} = 343{,}55$ kWh/an et $\text{Coût} = 343{,}55 \times 0{,}25 = 85{,}89$ €/an.

    | Volume (L) | Nombre | kWh/an | €/an |
    |---|---|---|---|
    | 15 | 2 | 343,55 | 85,89 |
    | 30 | 73 | 25 078,81 | 6 269,70 |
    | 50 | 1 | 572,58 | 143,14 |
    | 100 | 3 | 3 435,45 | 858,86 |
    | 2 000 | 2 | 45 806,04 | 11 451,51 |
    | **Total** | 81 | **75 236,42** | **18 809,11** |

    **Optimisations :** les 73 ballons de 30 L, sans doute pour les sanitaires, pèsent lourd : on peut les **couper l'été**, voire toute l'année. Les 2 ballons de 15 L peuvent être **arrêtés**. On s'assure enfin que les ballons se rechargent **la nuit en heures creuses**.

## Exercice 9 : inventaire d'actions

:material-timer-outline: Environ 20 min
{ .duree }

Fais l'inventaire des actions d'économies d'énergie que tu connais et classe-les par **importance**, par **usage énergétique** et par **typologie**.

??? success "Exemple de classement"
    | Typologie | Usage | Action | Importance |
    |---|---|---|---|
    | Comportement / exploitation | Chauffage | Abaisser la consigne, réduit la nuit et le week-end | Forte, coût nul |
    | Comportement / exploitation | Éclairage | Éteindre quand il fait jour, sensibiliser | Moyenne, coût nul |
    | Régulation | Chauffage | Robinets thermostatiques, loi d'eau, programmation | Forte |
    | Régulation | Tous | GTB (décret BACS) | Forte, investissement lourd |
    | Équipement | Éclairage | Passage aux LED, détecteurs de présence | Forte, retour rapide |
    | Équipement | ECS | Couper les petits ballons, recharge en heures creuses | Moyenne |
    | Maintenance | Chauffage / froid | Désembouage, nettoyage des échangeurs, calorifugeage | Moyenne |
    | Enveloppe | Chauffage / froid | Isolation, menuiseries, films solaires | Forte, retour long |

## Étude de cas n°1 : préparer les déclarations (méthode)

:material-timer-outline: Environ 2 h
{ .duree }

Sujet du devoir maison : un bâtiment à Biarritz (altitude 0 à 85 m) avec 9 locataires (bureaux, restaurant, garderie, habitations). Il faut préparer les déclarations du propriétaire et des locataires à partir des consommations 2010-2023 par usage (services généraux, ascenseur, éclairage, chaufferie, réseau de chaleur).

??? note "La méthode à suivre"
    1. **Assujettissement :** additionner les surfaces **tertiaires** (les habitations n'en font pas partie) et comparer à 1 000 m².
    2. **EFA :** un par locataire tertiaire.
    3. **Répartition :** ventiler chaque usage commun entre les occupants qui en bénéficient (colonnes « X » du tableau), au prorata des surfaces.
    4. **Conversion :** réseau de chaleur × 0,77.
    5. **Ajustement climatique** du chauffage avec $DJ_{Chauf,\,moyen} = 2\,214$ (et du froid s'il y en a).
    6. **Année de référence** de chaque EFA, puis $C_{relat}$ pour 2030, 2040 et 2050.
    7. **Cabs** de chaque EFA avec ses indicateurs d'intensité d'usage (heures ouvrées, postes, taux d'occupation), et comparaison.
    8. **Conclure** : quel objectif viser, et l'est-il déjà ?

## Étude de cas n°2 : le plan d'actions

:material-timer-outline: Environ 1 h 10
{ .duree }

À partir de l'étude de cas n°1, établis le plan d'actions (montant, planning, scénarios) pour atteindre les objectifs. Actions chiffrées par le support :

| Action | Investissement (€) | Économies (€/an) | Temps de retour annoncé (ans) |
|---|---|---|---|
| Calorifuger les points singuliers | 2 182,56 | 954 | 2,3 |
| Vannes thermostatiques connectées (lot 1) | 1 400 | 380 | 3,61 |
| Vannes thermostatiques connectées (lot 2) | 17 670 | 4 449,06 | 3,99 |
| Optimiseur d'eau | 4 629,50 | 800 | 5,78 |
| Désembouage ponctuel | 3 000 | 667,36 | 4,50 |
| GTB sur les sites éligibles au décret BACS | 30 000 | 3 336,80 | 9 |
| Réflecteur thermique | 1 000 | 190,09 | 5,26 |
| Comptage des réseaux de chaleur | 30 000 | – | – |
| Analyse fonctionnelle de la régulation | 600 | – | – |
| Analyse des échangeurs | 1 500 | – | – |
| Thermodrone | 4 212 | – | – |
| Analyse du réseau d'eau | 575 | – | – |

!!! note "Valeurs reprises de l'étude de cas n°1"
    - Les objectifs viennent de l'étude de cas n°1 : $C_{relat} = (1 - r) \times C_{réf}$ (−40 % en 2030, −50 % en 2040, −60 % en 2050) ou le Cabs de chaque EFA.
    - L'écart à combler est $C_{actuelle} - C_{objectif}$ ; les actions du tableau doivent le couvrir.

!!! info "Données utiles"
    - $TRB = \dfrac{\text{Investissement}}{\text{Économies annuelles}}$.

??? success "Proposition de plan"
    **Vérifier les temps de retour :** $TRB = \dfrac{\text{Investissement}}{\text{Économies}}$. Par exemple, $\dfrac{2\,182{,}56}{954} = 2{,}29$ ans. Pour le lot 1 de vannes, $\dfrac{1\,400}{380} = 3{,}68$ ans (le support affiche 3,61).

    **Le total :**

    $$
    \sum \text{Investissements} = 96\,769{,}06 \text{ €} \qquad \sum \text{Économies} = 10\,777{,}31 \text{ €/an}
    $$

    **Le phasage proposé :**

    1. **Année 1, mesurer et comprendre** (36 887 €) : comptage des réseaux de chaleur, analyse de la régulation, des échangeurs et du réseau d'eau, thermodrone. Sans comptage, on ne peut ni répartir ni prouver les gains sur OPERAT.
    2. **Année 1-2, gains rapides** (TRB < 5 ans) : calorifugeage, vannes thermostatiques, désembouage. Cela fait 24 252,56 € pour 6 450,42 €/an d'économies.
    3. **Années 2-3** : optimiseur d'eau, réflecteur thermique, puis GTB (obligatoire de toute façon pour les sites concernés par le décret BACS).

    **Les scénarios :** compare un scénario « gains rapides seuls » et un scénario « complet » avec les kWh économisés ramenés au m², face à $C_{relat}$ et $C_{abs}$ de chaque EFA. Si l'objectif reste hors d'atteinte avec des actions dont le TRB dépasse 30, 15 ou 10 ans selon le levier, la **modulation pour disproportion économique** peut se justifier.
