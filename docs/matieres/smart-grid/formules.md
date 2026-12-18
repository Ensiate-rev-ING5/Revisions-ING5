---
matiere: smart-grid
type: formules
libelle: "Formules et fonctions DAX"
menu: "Formules et DAX"
description: "Énergie au pas de 15 minutes, part d'une source, pertes, jours en dépassement, heures de marche, coût HP/HC, et les fonctions DAX à savoir lire."
ia: true
---
# Formules et DAX : Smart Grid

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé](index.md){ .onglet-fiche }
[:material-function-variant: Formules et DAX](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

Tous les exemples chiffrés de cette page sont **fictifs**.

## Les calculs d'énergie

!!! formule "Énergie d'un quart d'heure"

    $$
    E\ (\text{kWh}) = P\ (\text{kW}) \times 0{,}25\ \text{h}
    $$

    Exemple : 420 kW pendant 15 minutes donnent 105 kWh.

!!! formule "Énergie d'un jour"

    $$
    E_{jour} = \sum_{96 \text{ quarts d'heure}} E_i
    $$

!!! formule "Chaleur produite et chaleur livrée"

    $$
    E_{produite} = \sum \text{compteurs de production} \qquad E_{livrée} = \sum \text{compteurs des sous-stations}
    $$

!!! formule "Part d'une source"

    $$
    \text{Part}_{biomasse} = \frac{E_{biomasse}}{E_{biomasse} + E_{gaz}}
    $$

!!! formule "Pertes du réseau"

    $$
    \text{Pertes} = \frac{E_{produite} - E_{livrée}}{E_{produite}}
    $$

!!! formule "Plafond d'une chaudière"

    $$
    E_{max/jour} = P_{max} \times 24\ \text{h}
    $$

    Exemple : une chaudière de 450 kW ne peut pas fournir plus de 10 800 kWh par jour.

!!! formule "Jours en dépassement"

    On calcule l'énergie de chaque jour, puis on compte les jours où elle dépasse le seuil (en kWh/jour).

!!! formule "Heures de marche"

    $$
    \text{Heures} = \frac{\text{nombre de quarts d'heure où } P > 0}{4}
    $$

!!! formule "Coût avec deux tarifs (heures pleines / heures creuses)"

    $$
    \text{Coût} = \sum_{\text{quarts d'heure}} E_i \times \text{prix}_i = E_{HP} \times \text{prix}_{HP} + E_{HC} \times \text{prix}_{HC}
    $$

## Les fonctions DAX à savoir lire

Le but n'est pas de les apprendre par cœur, mais de comprendre ce que fait une mesure quand on la lit.

| Fonction | Ce qu'elle fait | Exemple d'usage |
| --- | --- | --- |
| `SUM(table[colonne])` | Additionne une colonne | L'énergie totale |
| `CALCULATE(calcul, filtre)` | Fait un calcul en ajoutant un filtre | L'énergie d'un seul compteur |
| `SELECTEDVALUE(colonne)` | Lit la valeur de la ligne affichée (s'il n'y en a qu'une) | Savoir si la ligne est HP ou HC |
| `SWITCH(valeur, cas1, résultat1, …)` | Choisit un résultat selon une valeur | Le prix selon la période |
| `FILTER(table, condition)` | Garde seulement certaines lignes | Les lignes d'un compteur |
| `SUMX(table, expression)` | Calcule une expression ligne par ligne, puis additionne | Énergie × prix pour chaque quart d'heure |
| `BLANK()` | Ne renvoie rien | Pas de prix sur la ligne Total |

**Pourquoi SUMX pour un coût ?** Sur la ligne Total d'un tableau, il n'y a pas un prix unique : il faut appliquer le bon prix à chaque quart d'heure, puis additionner. Multiplier l'énergie totale par « un » prix donnerait un résultat faux.
