---
matiere: ia-energie
type: examen
description: "Les confusions classiques (automatisation et IA, OCR et vision, supervisé ou non), ce qu'il faut savoir justifier et une check-list pour la veille."
ia: true
---

# Pièges et examen : IA appliquée à l'énergétique

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Repères et méthodes](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## Format de l'examen

!!! note "À compléter par la promo"
    Ces fiches couvrent la séance 1. Le format de l'évaluation n'était pas encore connu : si tu sais comment elle se passe (durée, documents, type de questions), préviens le responsable du site.

D'après les exercices de la séance, attends-toi à des questions où il faut **classer puis justifier** : IA ou pas, quelle famille, quel apprentissage, quel modèle, quelle chaîne d'IA. Une réponse sans justification vaut peu.

## Les pièges à éviter

1. **Confondre automatisation et IA.** Un thermostat programmé, une minuterie, un moteur de calcul RE2020 ne sont pas de l'IA : leurs règles sont écrites par un humain. La question est toujours : *le système apprend-il ?*
2. **Confondre OCR et vision.** L'OCR **lit du texte** (index de compteur, facture). La vision **reconnaît des objets** (panneau fissuré, visage, pont thermique).
3. **Mettre la même technologie derrière ChatGPT et Midjourney.** Texte : modèle de langage (Transformer). Image : modèle de diffusion.
4. **Croire que ML et IA sont synonymes.** Le ML est une partie de l'IA ; le deep learning une partie du ML ; l'IA générative une partie du deep learning.
5. **Supervisé ou non supervisé.** S'il existe une bonne réponse connue (classe DPE, production passée, image marquée « sain »), c'est supervisé. S'il n'y a ni étiquette ni catégorie (faire des groupes, repérer une dérive sans historique de panne), c'est non supervisé.
6. **Oublier le renforcement** dès qu'un système **décide et agit en continu** (chauffage, batterie) avec une récompense (économie, confort, argent).
7. **Une seule IA pour un besoin complexe.** Les vrais services combinent plusieurs IA : OCR puis texte, vision puis prévision, voix puis texte.
8. **Choisir trop compliqué.** Règle d'or : le plus simple d'abord. Pour **expliquer** une décision, l'arbre de décision est le meilleur choix.
9. **Faire confiance aveuglément.** Une IA donne une réponse probable, peut inventer un chiffre ou une loi, et copie les défauts de ses données : un humain vérifie.
10. **Oublier le RGPD** quand on parle des consommations d'un foyer, et oublier que l'IA elle-même **consomme de l'énergie**.

## Les questions qui reviennent

- Définir l'IA, le ML, le deep learning, l'IA générative.
- Citer les 8 familles avec un outil réel et un exemple en énergie.
- Remplir la fiche en 6 questions pour une IA donnée.
- Dire quel type d'apprentissage et quel modèle pour une situation.
- Proposer une chaîne de 2 ou 3 IA pour un cas concret.
- Donner les limites de l'IA.

## Check-list pour la veille

- [ ] Je sais dire si un système est de l'IA, en une phrase de justification.
- [ ] Je sais expliquer les poupées russes IA ⊃ ML ⊃ DL ⊃ IA générative.
- [ ] Je connais la différence entre IA générale et IA spécialisée.
- [ ] Je connais les dates 1950, 1956, 1997, 2012, 2016, 2022.
- [ ] Je sais expliquer programmation classique contre machine learning.
- [ ] Je connais les 5 mots : données, étiquette, apprentissage, modèle, prédiction.
- [ ] Je sais citer les 8 familles, leur entrée et leur sortie, un outil réel et un usage en énergie.
- [ ] Je sais remplir la fiche en 6 questions.
- [ ] Je sais distinguer supervisé, non supervisé et renforcement.
- [ ] Je connais les 4 modèles simples et quand les utiliser.
- [ ] Je sais construire une chaîne d'IA étape par étape.
- [ ] Je connais les 6 limites de l'IA.
