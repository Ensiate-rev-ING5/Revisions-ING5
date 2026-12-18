---
matiere: smart-grid
type: exercices
description: "Indicateurs d'un réseau de chaleur, saturation d'une chaudière, jours en dépassement, facture HP/HC et questions d'oral, sur des données fictives."
ia: true
---
# Exercices corrigés : Smart Grid

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé](index.md){ .onglet-fiche }
[:material-function-variant: Formules et DAX](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! abstract "Temps estimé pour tout faire : environ 1 h 30"
    Temps pour refaire chaque exercice **sans regarder la correction**, calculatrice en main. C'est une estimation : le premier passage prend souvent plus de temps, le deuxième beaucoup moins.

Les données de ces exercices sont **fictives**. Cherche avant d'ouvrir les corrections.

## Exercice 1 : les indicateurs d'un réseau de chaleur

:material-timer-outline: Environ 20 min
{ .duree }

Sur une année, un réseau de chaleur a enregistré :

| Compteur | Rôle | Énergie annuelle |
| --- | --- | --- |
| PROD-BIO | Chaudière biomasse | 2 150 000 kWh |
| PROD-GAZ | Chaudière gaz d'appoint | 190 000 kWh |
| SST-LOG | Sous-station logements | 1 450 000 kWh |
| SST-COL | Sous-station collège | 380 000 kWh |
| SST-PIS | Sous-station piscine | 330 000 kWh |

Calcule la chaleur produite, la part de la biomasse, la chaleur livrée, les pertes du réseau et la répartition entre les sous-stations.

!!! info "Données utiles"
    - Chaleur produite : somme des compteurs de production, $E_{produite} = E_{bio} + E_{gaz}$.
    - Chaleur livrée : somme des sous-stations, $E_{livrée} = E_{log} + E_{col} + E_{pis}$.
    - Part d'un compteur : $\text{Part}_i = E_i / E_{total}$.
    - Pertes du réseau : $\text{Pertes} = \dfrac{E_{produite} - E_{livrée}}{E_{produite}}$.

??? success "Correction"

    $$
    E_{produite} = E_{bio} + E_{gaz} = 2\,150\,000 + 190\,000 = 2\,340\,000 \text{ kWh}
    $$

    $$
    \text{Part}_{biomasse} = \frac{E_{bio}}{E_{produite}} = \frac{2\,150\,000}{2\,340\,000} = 91{,}9\ \%
    $$

    $$
    E_{livrée} = E_{log} + E_{col} + E_{pis} = 1\,450\,000 + 380\,000 + 330\,000 = 2\,160\,000 \text{ kWh}
    $$

    $$
    \text{Pertes} = \frac{E_{produite} - E_{livrée}}{E_{produite}} = \frac{2\,340\,000 - 2\,160\,000}{2\,340\,000} = \frac{180\,000}{2\,340\,000} = 7{,}7\ \%
    $$

    Répartition : $\text{Part}_i = E_i / E_{livrée}$, soit logements 1 450 000 / 2 160 000 = 67,1 %, collège 380 000 / 2 160 000 = 17,6 %, piscine 330 000 / 2 160 000 = 15,3 %.

## Exercice 2 : énergie et heures de marche

:material-timer-outline: Environ 10 min
{ .duree }

1. Un compteur indique 420 kW sur un quart d'heure. Quelle énergie ?
2. Sur l'année, la chaudière gaz a produit de la chaleur pendant 6 200 quarts d'heure. Combien d'heures de marche ?

!!! info "Données utiles"
    - Énergie sur un pas de temps : $E = P \times \Delta t$ (kW × h = kWh).
    - Un quart d'heure : $\Delta t = 15 \text{ min} = 0{,}25$ h, donc 4 quarts d'heure par heure.

??? success "Correction"

    **1.** $E = P \times \Delta t = 420 \times 0{,}25 = 105$ kWh (un quart d'heure = 0,25 h).

    **2.** $t = N_{quarts} \times 0{,}25 = N_{quarts} / 4 = 6\,200 / 4 = 1\,550$ h de marche.

## Exercice 3 : saturation et jours en dépassement

:material-timer-outline: Environ 15 min
{ .duree }

La chaudière biomasse a une puissance maximale de 450 kW. Le seuil d'alerte est fixé à 10 700 kWh/jour. Voici l'énergie produite sur une semaine froide :

| Lun | Mar | Mer | Jeu | Ven | Sam | Dim |
| --- | --- | --- | --- | --- | --- | --- |
| 10 750 | 10 690 | 10 790 | 9 820 | 10 710 | 8 900 | 10 800 |

1. Quel est le plafond journalier de la chaudière ?
2. Combien de jours en dépassement cette semaine ?
3. Que se passe-t-il ces jours-là, et pourquoi le seuil est-il placé juste sous le plafond ?

!!! info "Données utiles"
    - $P_{max} = 450$ kW ; une journée = 24 h.
    - Énergie maximale en un jour : $E_{max} = P_{max} \times 24$ h.
    - Seuil d'alerte : 10 700 kWh/jour (un jour est « en dépassement » s'il est strictement au-dessus).

??? success "Correction"

    **1.** $E_{max} = P_{max} \times 24\ \text{h} = 450 \times 24 = 10\,800$ kWh/jour.

    **2.** Lundi, mercredi, vendredi et dimanche : **4 jours** au-dessus de 10 700 kWh.

    **3.** La chaudière est presque à son maximum : si le besoin augmente encore, elle ne peut pas suivre et le gaz prend le relais. Un seuil juste sous le plafond signale les jours où la biomasse est saturée, donc les jours où l'on consomme du gaz. C'est là qu'une action sur la demande (consignes, décalage des relances) a de l'intérêt.

## Exercice 4 : un pic de pertes suspect

:material-timer-outline: Environ 10 min
{ .duree }

Un jour, la chaleur produite vaut 9 600 kWh et la chaleur livrée 8 200 kWh, alors que les pertes sont d'habitude autour de 7,5 %. Le seuil d'alerte est à 8 %. Que conclure, et que vérifier en premier ?

!!! note "Valeurs reprises de l'exercice 1"
    - Formule des pertes : $\text{Pertes} = \dfrac{E_{produite} - E_{livrée}}{E_{produite}}$.
    - Ordre de grandeur sur l'année : 7,7 % de pertes (ici, d'habitude autour de 7,5 %, seuil d'alerte 8 %).

??? success "Correction"

    $$
    \text{Pertes} = \frac{E_{produite} - E_{livrée}}{E_{produite}} = \frac{9\,600 - 8\,200}{9\,600} = 14{,}6\ \%
    $$

    C'est bien au-dessus du seuil. Avant d'envoyer quelqu'un chercher une fuite, on vérifie les **données** : un pic isolé vient souvent d'une mesure manquante sur un compteur de sous-station (la chaleur livrée est alors sous-estimée). Si les compteurs sont bons, on inspecte le réseau.

## Exercice 5 : la facture d'un mois en HP / HC

:material-timer-outline: Environ 15 min
{ .duree }

Un bâtiment a un compteur général et plusieurs sous-compteurs. Sur le mois, le compteur général a enregistré 38 400 kWh en heures pleines et 9 600 kWh en heures creuses. Prix : 0,20 €/kWh en HP, 0,15 €/kWh en HC.

1. Calcule le coût de l'énergie du mois.
2. Un camarade trouve un total deux fois plus élevé dans Power BI. Quelle erreur a-t-il probablement faite ?

!!! info "Données utiles"
    - $E_{HP} = 38\,400$ kWh à $p_{HP} = 0{,}20$ €/kWh ; $E_{HC} = 9\,600$ kWh à $p_{HC} = 0{,}15$ €/kWh.
    - Coût de l'énergie : $C = E_{HP} \times p_{HP} + E_{HC} \times p_{HC}$.
    - Seul le compteur général compte : il contient déjà les sous-compteurs.

??? success "Correction"

    **1.**

    $$
    C = E_{HP} \times p_{HP} + E_{HC} \times p_{HC} = 38\,400 \times 0{,}20 + 9\,600 \times 0{,}15 = 7\,680 + 1\,440 = 9\,120 \text{ € HT}
    $$

    Les heures pleines représentent $E_{HP} / (E_{HP} + E_{HC}) = 38\,400 / 48\,000 = 80$ % de l'énergie. C'est un coût d'énergie seul, hors abonnement et hors taxes.

    **2.** Il a additionné **tous les compteurs**. Or le compteur général contient déjà les sous-compteurs : il faut filtrer sur le compteur général seulement (avec `CALCULATE` ou `FILTER`).

## Exercice 6 : les questions de l'oral

:material-timer-outline: Environ 20 min
{ .duree }

Prépare une réponse de deux ou trois phrases à chaque question.

??? question "Pourquoi additionner l'énergie et pas la puissance ?"

    La puissance (kW) est un débit instantané ; l'énergie (kWh) est la quantité réellement produite. Les seuils sont en kWh par jour.

??? question "Avez-vous remplacé les mesures manquantes ?"

    Expliquer le choix fait (suppression ou remplacement) et son effet sur les résultats. Une suppression de quelques quarts d'heure sur des centaines de milliers de lignes change très peu les totaux, mais peut créer un pic sur un indicateur journalier.

??? question "Pourquoi garder deux fois la même heure fin octobre ?"

    C'est le passage à l'heure d'hiver : l'heure de 2 h à 3 h a réellement eu lieu deux fois. Ce ne sont pas des doublons.

??? question "Pourquoi la chaudière d'appoint tourne-t-elle en été ?"

    Le besoin en été est faible, donc la chaudière principale n'est pas saturée : si l'appoint tourne, c'est en général que la chaudière principale est à l'arrêt (maintenance, panne).

??? question "Comment avez-vous choisi vos seuils ?"

    Dire d'où vient chaque seuil (référentiel du client, plafond technique, valeur habituelle plus une marge) et combien de fois il s'est déclenché.

??? question "Comment vérifier que vos chiffres sont justes ?"

    Par un calcul indépendant (tableur ou calcul à la main sur les totaux), et par des contrôles de cohérence : produite ≥ livrée, part ≤ 100 %, total = somme des parties.
