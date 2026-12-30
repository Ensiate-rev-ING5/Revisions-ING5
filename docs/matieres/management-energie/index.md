---
matiere: management-energie
type: resume
description: "Résumé du cours sur le décret tertiaire (Éco Énergie Tertiaire) : assujettissement, EFA, objectifs Crelat et Cabs, données, modulations, OPERAT, sanctions et audit énergétique."
ia: true
---

# Management de l'énergie et décret tertiaire

<div class="matiere-entete m-energie" markdown>

<span class="picto">:material-home-lightning-bolt-outline:</span>

<div markdown>

**Ce que couvre le cours**  
Le dispositif Éco Énergie Tertiaire, dit « décret tertiaire », en 4 séquences : qui est assujetti et comment compter les EFA, comment fixer les objectifs (valeur relative et valeur absolue), quelles consommations déclarer sur OPERAT, comment moduler ou ajuster, puis comment mener un audit énergétique pour construire le plan d'actions.

</div>

</div>

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-file-document-edit-outline: Partiels blancs](partiels.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## 1. Le cadre réglementaire

**L'idée :** réduire la consommation d'**énergie finale** des bâtiments tertiaires d'au moins **40 % en 2030, 50 % en 2040 et 60 % en 2050**, par rapport à une année de référence qui ne peut pas être antérieure à **2010**.

| Texte | Ce qu'il apporte |
|---|---|
| Loi ELAN, art. 175 (23 novembre 2018) | Crée l'obligation (art. L. 174-1 du CCH) avec les paliers −40 / −50 / −60 % |
| Décret du 23 juillet 2019 | Conditions d'application, codifiées aux art. R. 174-22 à R. 174-32 du CCH. En vigueur le **1er octobre 2019** |
| Arrêté « méthode » du 10 avril 2020 | Méthode de calcul, catégories d'activités, ajustement climatique, modulations |
| Arrêtés « valeurs absolues » I (24/11/2020) et II (13/04/2022), puis suivants | Fixent les valeurs absolues par catégorie d'activité |
| Loi Climat et résilience, art. 176 (22 août 2021) | Supprime la date de la loi ELAN : les **bâtiments neufs** entrent aussi dans le dispositif |

Le secteur tertiaire se définit **par complémentarité** : tout ce qui n'est ni primaire (agriculture, pêche, mines) ni secondaire (industrie, construction). Il recouvre le tertiaire marchand (commerce, transport, banque, hôtellerie…) et non marchand (administration, enseignement, santé, action sociale).

!!! warning "Les actions ne doivent pas dégrader le climat"
    Elles ne peuvent conduire **ni** à une hausse du recours aux énergies non renouvelables, **ni** à une hausse des émissions de gaz à effet de serre. Un changement d'énergie se contrôle en énergie primaire.

## 2. Qui est assujetti ?

### Les 3 configurations (seuil de 1 000 m²)

| Configuration | Condition |
|---|---|
| 1. Un bâtiment | Surface ≥ 1 000 m² **exclusivement** tertiaire |
| 2. Des parties d'un bâtiment mixte | Cumul des surfaces tertiaires ≥ 1 000 m² |
| 3. Un ensemble de bâtiments | Sur une même **unité foncière** ou un même **site**, cumul tertiaire ≥ 1 000 m² |

La surface qui compte pour le seuil est la **surface de plancher (SDP)** du code de l'urbanisme (art. R. 111-22). La **SUB** (surface utile brute, bureaux) ou la **SCU / GLA** (surface commerciale utile, commerces) sont des références acceptées quand la SDP manque.

!!! tip "Seuil et consommation : deux surfaces différentes"
    Les **parkings couverts et les locaux techniques** ne comptent **pas** pour atteindre le seuil (ils sont exclus de la SDP). Mais une fois le bâtiment assujetti, **leurs consommations sont déclarées**.  
    Exemple du cours : 800 m² de bureaux + 400 m² de parking → **pas assujetti**. 1 100 m² de bureaux + 400 m² de parking → **assujetti**, avec une surface de consommations de **1 500 m²**.

### L'entité fonctionnelle assujettie (EFA)

Les obligations se jugent au niveau de l'**entité fonctionnelle**, c'est-à-dire l'**établissement** au sens de l'INSEE (un SIRET, une activité géographiquement individualisée). Chaque exploitant est responsable de ses locaux, et on peut comparer les établissements d'une même catégorie.

- Un établissement avec des surfaces **dispersées** dans un même bâtiment : on **cumule** ses surfaces.
- Plusieurs EFA possibles pour un même SIRET (ex. extension neuve et bâtiment historique).
- **Une fois assujetti, on le reste** tant que l'activité tertiaire continue, même si la surface tombe sous 1 000 m². Toute nouvelle activité tertiaire dans le bâtiment devient assujettie.
- Les bâtiments **non chauffés** sont assujettis (logistique, patinoire, data center…).

### Ce qui n'est pas assujetti

Seulement 3 cas (III de l'art. R. 174-22) :

1. Les constructions avec un **permis de construire précaire** (ne pas confondre avec les bâtiments modulaires, eux assujettis).
2. Les **lieux de culte**.
3. Les locaux d'**activité opérationnelle** de défense, de sécurité civile ou de sûreté intérieure (postes de commandement, casernes de pompiers, tours de contrôle…). Lecture restrictive : seule l'activité opérationnelle est exclue, les bureaux, mess, hôpitaux militaires ou data centers non opérationnels restent assujettis.

| Exemples assujettis | Exemples non assujettis |
|---|---|
| Ateliers municipaux, concessions auto, data centers | Logement (y compris de fonction), résidences étudiantes, EHPA |
| EHPAD, hôtels et appart'hôtels | Laboratoires de R&D et d'essais |
| Piscines et équipements sportifs (bâtiments ≥ 1 000 m²) | Stockage de matières premières et de produits finis en flux tendu |
| Parkings publics couverts, logistique | Parkings à ciel ouvert, silos |
| Bureaux et restaurant d'un site industriel | Vestiaires et bureaux de contremaître dans un bâtiment industriel |

### Qui déclare ?

- **L'exploitant** (propriétaire occupant ou preneur à bail, délégataire de service public) : responsable des équipements qu'il gère.
- **Le propriétaire bailleur** : responsable du bâti et des équipements communs qu'il met à disposition.
- **Sous-location** : boutique éphémère → le bailleur déclare ; coworking → la société qui vend le service ; vraie sous-location → le sous-locataire ; franchisé → c'est une EFA à part entière.
- Le **syndicat de copropriétaires** est concerné mais **pas assujetti**. Le syndic non plus.

## 3. Les deux objectifs

Il suffit d'atteindre **l'un des deux** à chaque échéance (2030, 2040, 2050).

| | Objectif en valeur relative **Crelat** | Objectif en valeur absolue **Cabs** |
|---|---|---|
| Base | Consommation de référence **Cref** de l'EFA (année ≥ 2010, au choix) | Consommation des bâtiments neufs de la catégorie et meilleures techniques disponibles |
| Calcul | $C_{relat} = (1 - r) \times C_{ref}$ avec r = 40, 50, 60 % | $C_{abs} = CVC + USE$, au prorata des surfaces de chaque sous-catégorie |
| Pour qui ? | Bâtiments qui n'ont encore rien fait | Bâtiments récents ou déjà rénovés (BBC rénovation) |
| Unité | kWh/m²/an d'énergie finale | kWh/m²/an d'énergie finale |

- **CVC** : chauffage, refroidissement et ventilation, selon la **zone climatique** (H1a… H3) et l'**altitude**.
- **USE** : usages spécifiques (process, éclairage, ECS…), donnés pour une **intensité d'usage étalon** puis modulés selon les **indicateurs d'intensité d'usage** de l'EFA : nombre d'heures ouvrées, surface par poste, taux d'occupation.
- L'objectif Cabs sert aussi à la **notation Éco Énergie Tertiaire**.
- **Entrée en cours de route** : OPERAT vérifie que la baisse demandée reste cohérente avec le temps restant avant 2030 (par exemple −20 % pour une entrée en 2025).
- **Mutualisation** : un groupe peut compenser les résultats de ses EFA sur tout ou partie de son patrimoine **assujetti**. C'est une mutualisation des résultats, pas un objectif de patrimoine.

## 4. Les données de consommation

- On déclare des consommations **brutes**, issues des factures ou de compteurs, **par énergie et dans l'unité d'achat**. OPERAT convertit en kWh PCI.
- Conversions OPERAT : **1 kWh de réseau de chaleur = 0,77 kWh** ; **1 kWh de réseau de froid = 0,25 kWh** (COP de 4).
- La **recharge des véhicules électriques (IRVE)** est **déduite**, à condition d'avoir un comptage (pas d'estimation).
- Les **énergies renouvelables produites et autoconsommées** sur site ne sont pas comptées (elles ne sont pas facturées).
- **Année de référence** : entre 2010 et 2019 (2020 par défaut) pour les assujettis d'origine, sinon la première année pleine d'exploitation. Données sur **12 mois consécutifs** : la consommation est affectée à l'année qui compte **le plus de mois**.
- Justificatifs à fournir en **3 mois** sur demande. Une STD ne suffit pas, sauf pour reconstituer une référence quand le tertiaire et le non-tertiaire étaient mélangés.

### Les 4 types de consommations en multi-occupation

| Type | Contenu | Qui déclare (cas général) |
|---|---|---|
| a. Individuelles | Équipements gérés par l'exploitant du local | L'exploitant |
| b. Réparties | Équipements du propriétaire qui servent le lot (chauffage, froid, ECS collectifs) | L'exploitant, avec la quote-part transmise |
| c. Espaces communs | Ascenseurs, éclairage des communs | L'exploitant, aux **tantièmes** |
| d. Espaces annexes | Auditorium, salle louée à des extérieurs | Le propriétaire |

Dans un **centre commercial**, les espaces communs (mail, sanitaires, sécurité) forment **une EFA à part**, déclarée par l'exploitant du centre.

## 5. Ajustement et modulation : ne pas confondre

| Ajustement | Modulation |
|---|---|
| Corrige les consommations selon le **climat** (facteur subi) | Adapte l'**objectif** selon des critères que l'assujetti maîtrise |
| Fait automatiquement par OPERAT avec les **degrés-jours** (DJ chauffage et refroidissement, moyenne 2001-2020) | Volume d'activité : automatique via les indicateurs d'intensité d'usage |
| On déclare toujours les données **brutes** | Contraintes techniques, architecturales, patrimoniales ou **disproportion économique** : dossier technique obligatoire |

**Disproportion économique** : possible si le temps de retour brut d'un levier dépasse **30 ans** (enveloppe), **15 ans** (équipements) ou **10 ans** (gestion active, GTB). Chaque levier se calcule séparément. Le dossier se dépose au plus tard **5 ans** après la première échéance de remontée de la décennie (30 septembre 2026 pour la première).

On module d'abord **Cabs**, puis **Crelat** suit par une règle de trois.

## 6. OPERAT, calendrier et sanctions

- **OPERAT** est la plateforme de l'ADEME. Chaque structure crée son compte (un mandataire ne peut pas le créer à sa place) et peut déclarer ses EFA une par une, par fichier CSV ou par API. L'**IUB** (identifiant unique bâtimentaire) reprend la référence cadastrale : code INSEE, préfixe, section, parcelle, nom du bâtiment.
- Chaque année, **avant le 30 septembre**, on déclare les consommations de l'année précédente. OPERAT délivre une **attestation annuelle** et calcule la notation.
- **Affichage** : les consommations et objectifs sont publiés (affichage visible ou tout moyen adapté). L'attestation est annexée aux ventes et aux baux.
- **Contrôle** par le **préfet** : mise en demeure de déclarer sous **3 mois**, puis **« name & shame »** (publication sur un site de l'État) et sanctions financières (art. R. 185-2 du CCH). Une fausse déclaration relève du code pénal : **2 ans d'emprisonnement et 30 000 € d'amende**.

## 7. L'audit énergétique (séquence 4)

Un audit doit suivre la norme **NF EN 16247-1** (exigences générales) et **-5** (compétences), plus les parties **2** (bâtiments), **3** (procédés) ou **4** (transport) selon le cas. Il doit être exhaustif, représentatif, traçable, utile et vérifiable : c'est **une photo à un instant t**.

**Les 7 étapes :** contact préliminaire → réunion de démarrage → recueil des données → travail sur place → analyse → rapport → réunion de clôture.

Sur place, on passe en revue l'**enveloppe**, le **chauffage** (production, distribution, émetteurs, régulation), le **renouvellement d'air**, l'**ECS**, l'**éclairage** et les **équipements électriques**. À l'analyse, on répartit les flux par usage, on calcule des **IPÉ** (kWh/m², kWh/DJU, kWh/salarié…) et on trace la **signature énergétique** (consommation en fonction du climat) pour repérer les dérives.

## À retenir

1. −40 % en 2030, −50 % en 2040, −60 % en 2050 **ou** la valeur absolue Cabs de la catégorie.
2. Seuil de 1 000 m² en surface de plancher, en 3 configurations, apprécié **par entité fonctionnelle**.
3. On déclare du **brut** sur OPERAT avant le 30 septembre. OPERAT **ajuste** le climat et **module** l'objectif.
4. Disproportion économique au-delà de 30 / 15 / 10 ans de temps de retour.
5. Un audit suit la NF EN 16247 et ses 7 étapes.
