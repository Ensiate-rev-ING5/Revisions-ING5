---
matiere: management-projet
type: exercices
description: "Les questions de vérification du cours, des calculs de NPS, des diagnostics Knoster et Maurer, une matrice OMOC et le diagnostic de cas de projets."
ia: true
---
# Exercices corrigés : management de projet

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

!!! abstract "Temps estimé pour tout faire : environ 2 h 35"
    Temps pour refaire chaque exercice **sans regarder la correction**, calculatrice en main. C'est une estimation : le premier passage prend souvent plus de temps, le deuxième beaucoup moins.

Cherche chaque question avant d'ouvrir la correction. Les parties 1 à 3 reprennent les questions posées pendant la séance. Les parties 4 à 6 sont des exercices d'entraînement rédigés pour le site.

## 1. Rappels ING3 : les fondamentaux

:material-timer-outline: Environ 20 min
{ .duree }

### Question 1

Quelle différence entre la charte projet et le plan de management de projet (PMP) ?

??? success "Correction"
    La **charte**, livrable de la phase de définition, est une **synthèse signée par le sponsor** qui **lance** le projet.

    Le **PMP**, livrable de la planification, la **détaille** et fixe la **référence** pour mesurer les écarts pendant l'exécution.

### Question 2

Une tâche a une marge totale nulle. Qu'en conclure ?

??? success "Correction"
    Elle est sur le **chemin critique** : tout retard sur cette tâche décale la date de fin du projet.

### Question 3

Ce RACI est-il correct ?

| Activité | Sponsor | Chef de projet | Bureau d'études |
|---|---|---|---|
| Choisir les entreprises | A | A | R |
| Réaliser l'audit | I | C | C |

??? success "Correction"
    Non, deux erreurs :

    - « Choisir les entreprises » a **deux A** : il n'en faut qu'un (ici le sponsor, qui signe).
    - « Réaliser l'audit » n'a **aucun R** : personne ne fait le travail. Le bureau d'études doit être R.

### Question 4

Rends cet objectif SMART : « Mieux informer les usagers pendant les travaux. »

??? success "Exemple de réponse"
    « Envoyer **une lettre d'information par mois** aux usagers du bâtiment B, **de septembre 2026 jusqu'à la réception**, et obtenir **au moins 70 %** de réponses « bien informé » à l'enquête de fin de chantier. »

    On vérifie : spécifique (qui, quoi), mesurable (nombre de lettres, % de réponses), atteignable et réaliste (une lettre par mois), temporel (dates).

## 2. Rappels ING4 : Lean et DMAIC

:material-timer-outline: Environ 20 min
{ .duree }

### Question 5

Quel est le prérequis d'un chantier DMAIC ?

??? success "Correction"
    Un **processus existant** et une **performance de départ mesurable** (le Y actuel). Pas d'existant, pas de DMAIC.

### Question 6

Remets dans l'ordre du DMAIC : Pareto, matrice gains/efforts, QQOQCP, plan de suivi.

??? success "Correction"
    **QQOQCP** (Définir) → **Pareto** (Analyser) → **gains/efforts** (Innover) → **plan de suivi** (Contrôler).

### Question 7

Un processus est sous contrôle mais pas centré. Que faire ?

??? success "Correction"
    La dispersion est maîtrisée : il faut **recentrer la moyenne** sur la cible client, **sans dégrader la variabilité**.

### Question 8

Classe en VA, NVA ou gaspillage : (a) chauffer trois pièces quand une seule est utilisée ; (b) la signature d'un dossier CEE ; (c) un dossier CEE qui attend trois semaines une signature ; (d) la pose de l'isolant.

??? success "Correction"
    - (a) **Gaspillage** (traitement inutile) : ni utile ni nécessaire.
    - (b) **NVA** : nécessaire (obligation administrative) mais le client ne paie pas pour ça.
    - (c) **Gaspillage** (attente).
    - (d) **VA** : c'est ce que le client paie.

## 3. ING5 : agile

:material-timer-outline: Environ 15 min
{ .duree }

### Question 9

Quelle valeur agile répond à « le suivi d'un plan » ?

??? success "Correction"
    **L'adaptation au changement** (plus que le suivi d'un plan).

### Question 10

Qui priorise le backlog produit ?

??? success "Correction"
    Le **Product Owner**, et lui seul.

### Question 11

Rédige une user story pour un technicien de maintenance de chaudières, avec un critère d'acceptation.

??? success "Exemple de réponse"
    « **En tant que** technicien, **je souhaite** voir l'historique des pannes de la chaudière sur mon téléphone, **afin de** préparer mon intervention avant d'arriver chez le client. »

    Critère d'acceptation : « Lorsque je scanne le QR code de la chaudière, alors l'historique des 12 derniers mois s'affiche en moins de 3 s. »

## 4. ING5 : conduite du changement

:material-timer-outline: Environ 40 min
{ .duree }

### Question 12 : la courbe du deuil

Un mois après l'annonce d'un nouveau logiciel, un technicien dit : « D'accord, mais je garde mon ancien tableur pour les gros dossiers. » Où en est-il sur la courbe ? Que fais-tu ?

??? success "Correction"
    Il **marchande** (étape 4, zone de **résistance**) : il accepte en partie, à condition de garder une part de l'ancien fonctionnement.

    Posture : **informer, expliquer le pourquoi** (pourquoi un seul outil, ce que ça lui apporte) et fixer une date de fin claire pour l'ancien tableur. Il ne faut pas laisser deux outils vivre en parallèle.

### Question 13 : Knoster

Dans chaque cas, qu'est-ce qui manque ?

1. « On ne sait pas trop pourquoi on fait ça, ni où on va. »
2. « On a été formés, on est d'accord, mais il n'y a qu'un poste équipé pour six. »
3. « On a lancé trois fois le déploiement, et à chaque fois on a tout arrêté. »
4. « J'ai peur de ne pas savoir m'en servir. »

??? success "Correction"
    1. **Confusion** → il manque la **vision**.
    2. **Frustration** → il manque des **ressources**.
    3. **Faux départs** → il manque un **plan d'action**.
    4. **Anxiété** → il manque des **compétences** (formation).

### Question 14 : Maurer

Pour chaque phrase, donne le niveau de résistance et ta réponse.

1. « Je ne vois pas ce que ça change pour moi. »
2. « La dernière fois que la direction a promis un outil plus simple, on a doublé notre charge de travail. »
3. « Je suis attaché à notre façon de faire, ça a toujours marché. »

??? success "Correction"
    1. Niveau 1, **je ne comprends pas** → **informer** : expliquer concrètement ce qui change pour son poste.
    2. Niveau 3, **je ne vous fais pas confiance** → **restaurer la relation** : reconnaître l'échec passé, impliquer la personne (pilote, ambassadeur), tenir les engagements pris.
    3. Niveau 2, **je n'aime pas** → **rassurer** : écouter la crainte, montrer ce qui est conservé, accompagner.

### Question 15 : calculer un NPS

20 ingénieurs répondent à « Je me sens formé au nouvel outil » :

| Note | 2 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|
| Nombre | 1 | 3 | 2 | 4 | 3 | 2 | 3 | 2 |

Calcule le NPS. Que fais-tu ?

!!! info "Données utiles"
    - Réfractaires : notes 0 à 6 ; passifs : 7 et 8 (ne comptent pas) ; promoteurs : 9 et 10.
    - $\%\,\text{groupe} = N_{groupe} / N_{total}$ ; $NPS = \%\,\text{promoteurs} - \%\,\text{réfractaires}$, entre −100 et +100.

??? success "Correction"
    - Réfractaires (0 à 6) : 1 + 3 + 2 + 4 = **10**, soit 10 / 20 = 50 %.
    - Passifs (7 et 8) : 3 + 2 = 5, soit 5 / 20 = 25 % (ils ne comptent pas).
    - Promoteurs (9 et 10) : 3 + 2 = **5**, soit 5 / 20 = 25 %.

    $$
    NPS = \%\,\text{promoteurs} - \%\,\text{réfractaires} = 25 - 50 = -25
    $$

    La formation est un **point faible**. Action : une formation complémentaire, avec un porteur et une date, puis **repasser le même questionnaire** un mois après pour vérifier l'effet.

### Question 16 : la matrice OMOC

Une collectivité remplace ses chaudières gaz par un réseau de chaleur et centralise le pilotage dans une GTB. Trois groupes sont concernés : les **techniciens de chaufferie** (12), les **gestionnaires de bâtiments** (6) et les **usagers** des bâtiments (400). Remplis la matrice OMOC et propose une action pour l'axe prioritaire de chaque groupe.

??? success "Exemple de réponse"
    | Acteurs (effectif) | Outils | Métier | Organisation | Culture | Axe prioritaire |
    |---|---|---|---|---|---|
    | Techniciens (12) | 3 | **4** | 2 | 3 | Métier |
    | Gestionnaires (6) | **4** | 2 | 3 | 1 | Outils |
    | Usagers (400) | 0 | 0 | 1 | **2** | Culture |

    | Axe | Action | Porteur | Quand |
    |---|---|---|---|
    | Métier (techniciens) | Formation à l'exploitation des sous-stations et à la GTB, compagnonnage avec l'exploitant du réseau | Chef de projet + exploitant | Avant la mise en service |
    | Outils (gestionnaires) | Prise en main de la GTB sur un bâtiment pilote | Intégrateur GTB | 1 mois avant la bascule |
    | Culture (usagers) | Information sur les nouvelles consignes de température et le confort attendu | Service communication | À l'annonce, puis à la mise en service |

    Il n'y a pas une seule bonne cotation : ce qui compte, c'est de **justifier** chaque note par ce qui change concrètement pour le groupe. Les techniciens changent de métier (ils n'entretiennent plus des chaudières), d'où le 4 en Métier.

### Question 17 : Kotter

Remets dans l'ordre : obtenir des victoires rapides, créer l'urgence, ancrer dans la culture, bâtir la vision, former une coalition, communiquer la vision, consolider, lever les obstacles.

??? success "Correction"
    1. Créer l'urgence
    2. Former une coalition
    3. Bâtir la vision
    4. Communiquer la vision
    5. Lever les obstacles
    6. Obtenir des victoires rapides
    7. Consolider
    8. Ancrer dans la culture

## 5. Choisir sa démarche : diagnostiquer un cas

Pour chaque cas : réponds aux 5 questions de diagnostic, choisis l'approche et justifie-la par une caractéristique du cas, indique le style de management et l'effort de conduite du changement, cite 3 risques et 3 KPI.

### Cas B : CEE Express

:material-timer-outline: Environ 15 min
{ .duree }

Un bureau d'études met **47 jours** à traiter un dossier CEE ; **18 %** reviennent incomplets.

??? success "Éléments de réponse"
    | Question | Réponse |
    |---|---|
    | 1. Processus existant et mesurable ? | **Oui** : 47 jours, 18 % d'incomplets |
    | 2. Besoin clair ? | Oui : traiter plus vite et sans retours |
    | 3. Solution maîtrisée ? | Non : on ne connaît pas encore les causes |
    | 4. Périmètre figé par contrat ? | Non |
    | 5. Change le quotidien de beaucoup de monde ? | Moyennement : l'équipe CEE |

    **Approche** : **Lean, chantier DMAIC**, parce qu'il y a un processus existant et des Y mesurés (délai, taux d'incomplets).

    **Outils** (6 au maximum) : QQOQCP et 6 pack (D), SIPOC et flow chart (M), Pareto des motifs d'incomplétude et 5 pourquoi (A), poka-yoke sur le dossier (check-list obligatoire) (I), plan de suivi (C).

    **Style** : **participatif** (on décide avec le terrain). Conduite du changement **modérée**.

    **Risques** : résistance de l'équipe à changer ses habitudes ; données de départ incomplètes ; gains non tenus dans le temps.

    **KPI** : délai moyen de traitement (cible par exemple 20 jours) ; taux de dossiers incomplets (cible < 5 %) ; nombre de dossiers traités par mois.

### Cas D : Thermo 2.0

:material-timer-outline: Environ 15 min
{ .duree }

Remplacer l'outil de calcul thermique maison par un **logiciel du marché** : 5 agences, **120 ingénieurs**.

??? success "Éléments de réponse"
    | Question | Réponse |
    |---|---|
    | 1. Processus existant ? | Oui, mais on **crée** un nouveau fonctionnement, pas une amélioration mesurée |
    | 2. Besoin clair ? | Oui : un outil du marché qui remplace l'outil maison |
    | 3. Solution maîtrisée ? | Oui : le logiciel existe |
    | 4. Périmètre figé ? | Plutôt oui (contrat de licence, nombre de postes) |
    | 5. Change le quotidien de beaucoup de monde ? | **Oui : 120 ingénieurs dans 5 agences** |

    **Approche** : **prédictif (PMI)** pour le déploiement (charte, jalons, COPIL, planning de bascule par agence), avec une **conduite du changement renforcée**. C'est exactement l'exemple OMOC du cours.

    **Outils** : charte, planning de déploiement agence par agence, matrice **OMOC**, plan de formation, baromètre **NPS / ICAP**, dashboard au COPIL.

    **Style** : **persuasif** (expliquer, convaincre). S'appuyer sur des **adopteurs précoces** dans chaque agence (Rogers) pour un pilote.

    **Risques** : rejet de l'outil (« l'ancien marchait très bien ») ; résultats différents entre l'ancien et le nouvel outil ; agences qui gardent l'ancien outil en parallèle.

    **KPI** : % d'ingénieurs formés ; NPS « je recommanderais l'outil » ; % d'études faites sur le nouvel outil à M+3.

### Cas A : Campus Zéro Carbone

:material-timer-outline: Environ 15 min
{ .duree }

Bâtiment d'enseignement à énergie positive, **6 M€**, inauguration fixée par le ministère.

??? success "Éléments de réponse"
    Création d'un ouvrage, besoin clair (programme), solution techniquement maîtrisée, date et budget contraints : **prédictif (PMI)**. On le reconnaît à la **date imposée** et au **périmètre contractuel** (marchés publics, loi MOP).

    **Outils** : charte, WBS, Gantt avec chemin critique, registre des risques, courbe en S, COPIL. **Style** : directif à persuasif selon les phases. Conduite du changement : modérée (les futurs usagers).

    **Risques** : retard sur le chemin critique avant l'inauguration ; dérive des coûts ; performance énergétique non atteinte à la réception. **KPI** : avancement réel / prévu, écart de coût, respect des jalons.

### Cas C : Watt'App

:material-timer-outline: Environ 15 min
{ .duree }

Une start-up veut une appli pour réduire la facture d'énergie des ménages. **9 mois** de trésorerie.

??? success "Éléments de réponse"
    Besoin **flou** (que veulent vraiment les ménages ?), solution à découvrir, délai et budget fixes (la trésorerie) : **agile (Scrum)**, zone « complexe » de Stacey.

    **Outils** : backlog, user stories, sprints de 2 semaines, revue avec de vrais utilisateurs, rétrospective. **Style** : délégatif (Scrum Master). **KPI** : utilisateurs actifs, économies mesurées, valeur livrée par sprint. **Risques** : construire une appli que personne n'utilise ; fin de trésorerie avant le premier produit utile ; dépendance aux données des fournisseurs d'énergie.

## 6. Fiche de travail : l'analyse du changement

Pour l'exercice noté d'analyse d'un changement massif (contexte, OMOC, analyse d'impact, ICAP, NPS), une fiche à part te guide pas à pas sur un cas fictif complet, avec une trame vierge à reprendre : [Fiche de travail : mener une analyse du changement](travail.md).
