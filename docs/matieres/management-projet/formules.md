---
matiere: management-projet
type: formules
libelle: "Outils et grilles"
description: "Les grilles à savoir remplir : SMART, RACI, cotation des risques, OMOC, NPS et ICAP, Knoster, Maurer, user story, les 5 questions de diagnostic."
ia: true
---
# Outils et grilles : management de projet

<div class="onglets-fiches m-gestion" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Outils et grilles](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-file-document-edit-outline: Partiels blancs](partiels.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }
[:material-clipboard-edit-outline: Fiche de travail](travail.md){ .onglet-fiche }

</div>

Ici, pas de formules de physique : ce sont les **grilles** et les **règles de calcul** qu'il faut savoir appliquer sur un cas.

## 1. Un objectif SMART

| Lettre | Question |
|---|---|
| **S**pécifique | Quoi exactement ? |
| **M**esurable | Avec quel indicateur ? |
| **A**tteignable | Est-ce possible ? |
| **R**éaliste | Avec nos moyens ? |
| **T**emporel | Pour quand ? |

- Flou : « Améliorer la performance énergétique du bâtiment. »
- SMART : « **Réduire de 40 %** la consommation de chauffage **du bâtiment B** **d'ici septembre 2027**, **mesurée aux compteurs**. »

Même règle pour un **KPI** et pour un **critère d'acceptation** de user story.

## 2. Le RACI

| Lettre | Rôle |
|---|---|
| **R** | Réalise |
| **A** | Approuve, rend compte |
| **C** | Consulté (avant) |
| **I** | Informé (après) |

!!! warning "Règle"
    **Un seul A par ligne**, et **au moins un R**.

## 3. Coter un risque

$$
\text{Criticité} = P \times I
$$

avec $P$ la probabilité et $I$ l'impact (sur une même échelle, par exemple de 1 à 9). On traite d'abord les plus fortes criticités.

Cycle : **Identifier → Coter → Agir → Surveiller**. Une action = **un verbe concret, un porteur, une date**.

| Id | Risque | P | I | P×I | Action | Porteur | Délai |
|---|---|---|---|---|---|---|---|
| R1 | Hausse du prix des matériaux | 6 | 9 | 54 | Commander à prix ferme dès la signature | Service achats | 31/03 |
| R2 | Artisans RGE indisponibles | 9 | 6 | 54 | Rencontrer 5 entreprises RGE avant la consultation | Chef de projet | 15/01 |

## 4. Matrice des parties prenantes

Deux axes : **influence** (pouvoir) et **intérêt** pour le projet.

| | Intérêt faible | Intérêt fort |
|---|---|---|
| **Influence forte** | **Satisfaire** : consulter aux jalons | **Gérer étroitement** : associer aux décisions |
| **Influence faible** | **Surveiller** : veille légère | **Informer** : communiquer régulièrement |

Une liste **publique**, un registre **privé** (influence, attitude, stratégie).

## 5. La matrice OMOC

Une ligne par **groupe d'acteurs**, une note de **0 à 4** par axe :

| Acteurs (effectif) | Outils | Métier | Organisation | Culture | Axe prioritaire |
|---|---|---|---|---|---|
| Ingénieurs d'études (120) | **4** | 2 | 1 | 1 | Outils |
| Managers (15) | 1 | 1 | **4** | 2 | Organisation |

Puis le **plan d'accompagnement** : pour chaque axe fort, une action, un porteur, une date.

| Axe | Action | Porteur | Quand |
|---|---|---|---|
| Outils | Formation de 2 jours | Chef de projet | 4 semaines avant la mise en service |
| Organisation | Atelier sur les circuits de validation | Responsable métier | Avant le pilote |

!!! tip "Conseil"
    Pense à l'**effectif** : un impact fort sur 120 personnes ne demande pas le même effort qu'un impact fort sur 15.

## 6. Le NPS

Chaque personne note une affirmation de **0 à 10**.

| Note | Catégorie |
|---|---|
| 0 à 6 | Réfractaires (détracteurs) |
| 7 et 8 | Passifs (ne comptent pas) |
| 9 et 10 | Promoteurs |

$$
NPS = \%\,\text{promoteurs} - \%\,\text{réfractaires} \qquad (-100 \leq NPS \leq +100)
$$

On le calcule **question par question**. La question la plus basse désigne le **point faible** à traiter.

## 7. L'ICAP

Chaque dimension est notée de **1** (non, jamais) à **4** (oui, régulièrement) :

| Dimension | La personne… |
|---|---|
| **I**nformation | a reçu l'information |
| **C**ompréhension | comprend pourquoi on change |
| **A**dhésion | est d'accord avec le changement |
| **P**articipation | agit, contribue |

Les dimensions s'enchaînent : on ne peut pas adhérer à ce qu'on ne comprend pas.

## 8. Diagnostiquer avec Knoster et Maurer

| Symptôme observé | Ce qui manque (Knoster) |
|---|---|
| Confusion | Vision |
| Anxiété | Compétences |
| Résistance | Motivation (incitations) |
| Frustration | Ressources |
| Faux départs | Plan d'action |

| La personne dit… | Niveau (Maurer) | Réponse |
|---|---|---|
| « Je ne comprends pas » | 1 | Informer |
| « Je n'aime pas » | 2 | Rassurer |
| « Je ne vous fais pas confiance » | 3 | Restaurer la relation |

## 9. Une user story

> En tant que **rôle**, je souhaite **besoin**, afin de **bénéfice**.
>
> Critère d'acceptation : lorsque **action**, alors **résultat mesurable**.

## 10. Les 5 questions avant de choisir sa démarche

| Question | Si oui | Si non |
|---|---|---|
| 1. Améliore-t-on un processus existant et mesurable ? | Lean, chantier DMAIC | Création : PMI ou agile |
| 2. Le besoin (le quoi) est-il clair et stable ? | Prédictif possible | Agile : découvrir en livrant |
| 3. La solution (le comment) est-elle maîtrisée ? | Prédictif, planning détaillé | Itérations, prototypes |
| 4. Le périmètre est-il figé par contrat ? | Prédictif, change board | Agile : délai et budget fixes |
| 5. Le projet change-t-il le quotidien de beaucoup de monde ? | **Conduite du changement renforcée** | Plan de communication standard |

Des « oui » et des « non » mélangés ? C'est normal : la plupart des projets sont **hybrides**.
