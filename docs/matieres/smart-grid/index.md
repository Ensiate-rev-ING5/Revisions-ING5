---
matiere: smart-grid
type: resume
libelle: "Résumé : Power BI et réseau de chaleur"
description: "Suivre un réseau de chaleur avec Power BI : données de compteurs, nettoyage, mesures, indicateurs et décisions d'exploitation."
ia: true
---
# Réseaux Smart Grid

<div class="matiere-entete m-energie" markdown>

<span class="picto">:material-transmission-tower:</span>

<div markdown>

**Ce que couvre cette fiche**  
La partie projet du cours : analyser les relevés de compteurs d'un réseau de chaleur avec Power BI, en tirer des indicateurs et proposer des décisions d'exploitation. C'est une fiche de révision sur les notions, pas un mode d'emploi du logiciel : la prise en main se fait en cours.

</div>

</div>

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé](index.md){ .onglet-fiche }
[:material-function-variant: Formules et DAX](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! info "D'où vient cette fiche"

    Elle est rédigée à partir de notre projet Power BI sur un réseau de chaleur et de l'exercice guidé sur une facture d'électricité. **Tous les chiffres de la fiche sont fictifs** : ils servent à illustrer la méthode et ne correspondent pas aux données du projet.

!!! note "Partie cours à compléter"

    Cette fiche couvre la partie Power BI. La partie cours sur les réseaux intelligents (Smart Grid) sera ajoutée plus tard.

## 1. À quoi sert Power BI dans ce cours

Un réseau de chaleur produit de la chaleur dans une chaufferie (par exemple une chaudière biomasse et une chaudière gaz d'appoint) et la livre à des bâtiments par des **sous-stations**. Chaque équipement a un **compteur** qui enregistre une mesure toutes les 15 minutes : sur un an, on obtient des centaines de milliers de lignes.

Power BI sert à passer de ces relevés bruts à une information qu'un exploitant peut utiliser :

**données de compteurs → indicateurs (KPI) → décisions d'exploitation**

Le rapport final doit permettre de répondre à des questions concrètes : quelle part de la chaleur vient de la biomasse ? Combien de jours la chaudière principale a-t-elle saturé ? Quelle part de la chaleur se perd dans le réseau ?

## 2. Le vocabulaire à connaître

| Terme | Ce que c'est |
| --- | --- |
| **Power Query** | L'outil de préparation des données intégré à Power BI. Les étapes de nettoyage y sont enregistrées et rejouées à chaque actualisation. |
| **Modèle de données** | Les tables chargées et les relations entre elles (par exemple la table des mesures et le référentiel des compteurs). |
| **Mesure** | Un calcul écrit en DAX, recalculé selon ce qui est affiché (un mois, un compteur, la ligne Total…). |
| **DAX** | Le langage des formules de Power BI (SUM, CALCULATE, SUMX…). |
| **Visuel** | Un graphique, une carte KPI ou un tableau sur une page du rapport. |
| **Table / Segment** | Une Table affiche des lignes et des colonnes ; un Segment sert seulement à filtrer. Deux icônes voisines, faciles à confondre. |
| **Actualisation** | Recharger les données sources ; les étapes Power Query sont rejouées automatiquement. |
| **Paramètre** | Une valeur réglable, par exemple le dossier où se trouvent les fichiers de données. |
| **Référentiel** | La table qui décrit les compteurs (code, rôle, seuil d'alerte). |

## 3. Les étapes d'une étude

1. **Lire le cahier des charges et le dictionnaire des données** : ce que mesure chaque colonne, dans quelle unité, et ce que le client veut suivre.
2. **Contrôler les données** avant tout calcul : lignes vides, mesures manquantes, doublons, format des nombres, codes de compteurs mal saisis, changements d'heure.
3. **Nettoyer dans Power Query**, pour que le nettoyage soit rejoué automatiquement à chaque nouvelle donnée.
4. **Construire le modèle et les mesures** : énergie par compteur, chaleur produite, chaleur livrée, pertes, jours en dépassement…
5. **Organiser le rapport en pages** : une page de synthèse (KPI et décisions), une page de détail (les graphiques qui justifient les décisions), une page de définitions (comment chaque KPI est calculé, quelles données ont été retirées).
6. **Vérifier les chiffres deux fois** : dans Power BI et par un calcul indépendant (tableur, calcul à la main sur un total).

## 4. Les notions d'énergie à maîtriser

- **Puissance et énergie.** La puissance (kW) est un débit instantané ; l'énergie (kWh) est la quantité produite. Au pas de 15 minutes, chaque mesure de puissance correspond à une énergie de $P \times 0{,}25$ h. On additionne toujours des **énergies**, jamais des puissances.
- **Une journée = 96 quarts d'heure.** L'énergie d'un jour est la somme de ses 96 valeurs, à comparer à un seuil en kWh par jour.
- **Chaleur produite** : la somme des compteurs de production (chaudières). **Chaleur livrée** : la somme des compteurs des sous-stations.
- **Pertes du réseau** : la différence entre produite et livrée, en pourcentage de la produite. Elles viennent des canalisations (déperditions, fuites, calorifuge abîmé).
- **Saturation.** Une chaudière ne peut pas fournir plus que sa puissance maximale × 24 h par jour. Quand le besoin dépasse ce plafond, l'appoint (souvent le gaz) prend le relais.
- **kWh thermiques.** Sur un réseau de chaleur, les compteurs mesurent de la chaleur, pas de l'électricité.

## 5. Passer d'un indicateur à une décision

Un bon indicateur est relié à une décision. On l'écrit sous la forme :

> **Si** \[indicateur\] dépasse \[seuil\], **alors** \[qui\] fait \[quelle action\] sous \[quel délai\].

Exemple fictif : *si l'énergie journalière de la chaudière gaz dépasse 1 200 kWh, alors le responsable d'exploitation contrôle la chaudière biomasse sous 24 h (panne, encrassement, alimentation en bois).*

Pour chaque seuil, il faut pouvoir expliquer **d'où il vient** (référentiel du client, plafond technique de l'équipement, valeur habituelle plus une marge) et **combien de fois il s'est déclenché** sur la période étudiée. Un seuil qui se déclenche tous les jours ou jamais n'aide pas à décider.

## À retenir

- [x] Données de compteurs → KPI → décisions.
- [x] Nettoyer avant de calculer, dans Power Query, pour que ce soit rejoué à chaque actualisation.
- [x] Énergie = puissance × 0,25 h au pas de 15 min ; on additionne des énergies.
- [x] Pertes = (produite − livrée) / produite.
- [x] Une décision = si… alors… qui… sous quel délai, avec un seuil justifié.
