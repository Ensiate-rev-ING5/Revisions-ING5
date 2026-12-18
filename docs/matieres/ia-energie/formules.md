---
matiere: ia-energie
type: formules
libelle: "Repères et méthodes"
menu: "Repères et méthodes"
description: "Les grilles à savoir utiliser : IA ou pas IA, fiche en 6 questions, quel apprentissage, quel modèle pour quel besoin, construire une chaîne d'IA."
ia: true
---

# Repères et méthodes : IA appliquée à l'énergétique

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Repères et méthodes](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

Il n'y a pas de calcul dans cette séance : les exercices demandent surtout de **classer** et de **justifier**. Voici les grilles qui permettent de répondre à coup sûr.

## 1. IA ou pas IA ?

Une seule question : **le système apprend-il à partir de données ?**

| Indice | Pas d'IA | IA |
|---|---|---|
| D'où viennent les règles ? | Écrites par un humain (horaires, seuils, équations physiques, règles réglementaires) | Trouvées par la machine à partir d'exemples |
| Le comportement change-t-il avec l'usage ? | Non | Oui, il s'adapte |
| Exemples | Thermostat programmé, minuterie, moteur de calcul RE2020 | Thermostat qui apprend vos horaires, prévision solaire, résumé d'un rapport |

## 2. La fiche en 6 questions

Pour décrire n'importe quelle IA :

| Question | À remplir |
|---|---|
| Entrée | Qu'est-ce qu'on lui donne ? |
| Sortie | Qu'est-ce qu'elle rend ? |
| Objectif | Que doit-elle faire ? |
| Données | Avec quels exemples a-t-elle appris ? |
| Modèle | Quelle technologie ? |
| Précision | À quel point est-elle fiable, et quelle est son erreur typique ? |

## 3. Trouver la famille d'IA par l'entrée et la sortie

| Entrée | Sortie | Famille |
|---|---|---|
| Texte | Texte | Texte (LLM) |
| Texte | Image ou vidéo | Image / vidéo (diffusion) |
| Image d'un document | Texte | OCR |
| Image | Objet, défaut, visage, « où » | Vision |
| Voix | Texte | Voix (reconnaissance vocale) |
| Texte | Voix | Voix (synthèse vocale) |
| Tableau de chiffres, historique | Un nombre ou une catégorie | Prévision (ML classique) |
| Situation mesurée en continu | Une action, une décision | Pilotage (renforcement) |

## 4. Quel type d'apprentissage ?

Pose-toi les questions dans cet ordre :

1. **A-t-on la bonne réponse pour les exemples passés ?** Oui → **supervisé**.
    - La réponse est un **nombre** (kWh, €) → régression.
    - La réponse est une **catégorie** (oui/non, A à G) → classification.
2. **Non, et on veut faire des groupes ou repérer l'inhabituel** → **non supervisé**.
3. **Non, et l'IA doit décider puis est récompensée** (économie, confort, argent) → **renforcement**.

Un même système peut en combiner deux : un thermostat intelligent repère seul les heures d'absence (non supervisé), puis apprend à régler le chauffage (renforcement).

## 5. Quel modèle pour quel besoin ?

| Je veux… | J'utilise | Exemple en énergie |
|---|---|---|
| Prévoir un nombre | Régression, forêt aléatoire | Consommation de demain |
| Ranger dans une catégorie | Arbre de décision, forêt aléatoire | Passoire ou non |
| Faire des groupes | Regroupement (clustering) | Familles de bâtiments |
| Lire un document scanné | OCR | Factures, devis, attestations |
| Analyser une image | Vision (réseau de neurones) | Image infrarouge d'une façade |
| Lire ou écrire du texte | Modèle de langage | Résumer un rapport d'audit |
| Créer une image | Modèle de diffusion | Affiche de sensibilisation |
| Décider en continu | Renforcement | Piloter le chauffage |
| **Expliquer simplement** une décision | **Arbre de décision** | Dire à un client pourquoi son logement est une passoire |

**Règle d'or** : l'outil le plus simple d'abord.

## 6. Construire une chaîne d'IA

Méthode : découpe le besoin en étapes, puis pour **chaque étape** donne la famille, l'entrée et la sortie. La sortie d'une étape est l'entrée de la suivante.

| Étape | Famille | Entrée | Sortie |
|---|---|---|---|
| 1 | … | Ce que l'on reçoit (photo, vidéo, voix, tableau) | … |
| 2 | … | Sortie de l'étape 1 | … |
| 3 | … | … | Ce que l'on veut livrer (rapport, alerte, réponse) |

Les combinaisons qui reviennent :

- **OCR + texte** : lire un document, puis le comprendre (« le montant TTC est de 1 250 € »).
- **Voix + texte** : transcrire, puis rédiger.
- **Vision + prévision** : repérer un défaut, puis chiffrer son effet (kWh perdus).
- **… + texte (chatbot)** en fin de chaîne pour répondre à un humain.

## 7. Repères à connaître

| Repère | Valeur |
|---|---|
| Naissance du mot « IA » | 1956 |
| Question de Turing | 1950 |
| Deep Blue / AlphaGo / ChatGPT | 1997 / 2016 / 2022 |
| Technologie de ChatGPT | Transformer (modèle de langage) |
| Technologie de Midjourney | Modèle de diffusion |
| Loi qui protège les données de consommation | RGPD |
