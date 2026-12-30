---
matiere: ia-energie
type: quiz
description: "10 questions sur la séance 1 : IA ou pas, familles d'IA, apprentissages et modèles, avec le score et l'explication."
ia: true
---
# Quiz : IA appliquée à l'énergétique

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Repères et méthodes](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

Clique sur une réponse : la correction et l'explication s'affichent tout de suite. « Recommencer » tire 10 nouvelles questions parmi les 30 du quiz. Ton meilleur score est gardé sur cet appareil.

<div class="quiz" markdown>

1. Lequel de ces systèmes est de l'IA ?

    - [ ] Un thermostat programmé pour chauffer de 7 h à 22 h
    - [ ] Le moteur de calcul réglementaire RE2020
    - [x] Un thermostat qui apprend les horaires de présence des occupants
    - [ ] Une minuterie d'éclairage

    > La seule question à se poser : le système apprend-il à partir de données ? Automatiser n'est pas faire de l'IA.

2. Dans quel ordre s'emboîtent ces notions, de la plus large à la plus étroite ?

    - [ ] ML ⊃ IA ⊃ deep learning ⊃ IA générative
    - [x] IA ⊃ ML ⊃ deep learning ⊃ IA générative
    - [ ] IA générative ⊃ deep learning ⊃ ML ⊃ IA

    > Comme des poupées russes : l'IA est le grand ensemble, l'IA générative la plus petite.

3. En machine learning, que donne-t-on à la machine ?

    - [ ] Des données et des règles, pour obtenir des résultats
    - [x] Des données et les résultats attendus, pour obtenir les règles (le modèle)
    - [ ] Seulement des règles

    > C'est l'inverse de la programmation classique : la machine trouve elle-même les règles.

4. Quelle technologie génère des images à partir d'une phrase (Midjourney, DALL·E) ?

    - [ ] Un modèle Transformer de texte
    - [x] Un modèle de diffusion
    - [ ] L'OCR
    - [ ] L'apprentissage par renforcement

    > La diffusion part d'une image pleine de « neige » et la nettoie étape par étape.

5. On photographie un compteur pour lire son index. Quelle famille d'IA ?

    - [x] OCR
    - [ ] Vision
    - [ ] Pilotage
    - [ ] Voix

    > L'OCR lit du texte et des chiffres dans une image. La vision reconnaît des objets ou des défauts (un panneau fissuré).

6. Quelle famille d'IA est la plus utilisée dans l'industrie et l'énergie ?

    - [ ] Image
    - [ ] Texte
    - [x] Prévision
    - [ ] Vidéo

    > Pas spectaculaire, mais partout : consommation de demain, production solaire, pannes.

7. On dispose de 5 000 logements avec leur classe DPE pour apprendre à classer un nouveau logement. Quel apprentissage ?

    - [x] Supervisé
    - [ ] Non supervisé
    - [ ] Par renforcement

    > On a les bonnes réponses (étiquettes) : c'est du supervisé, ici une classification.

8. Une IA règle le chauffage et reçoit un bon point quand elle économise sans dégrader le confort. Quel apprentissage ?

    - [ ] Supervisé
    - [ ] Non supervisé
    - [x] Par renforcement

    > Essais et récompenses, comme pour dresser un chien. C'est la famille « pilotage ».

9. Quel modèle fait voter une centaine d'arbres de décision ?

    - [ ] La régression
    - [x] La forêt aléatoire
    - [ ] Les plus proches voisins
    - [ ] Le Transformer

    > « Demander l'avis de 100 experts » : plus fiable qu'un seul arbre.

10. Laquelle de ces affirmations sur les limites de l'IA est **fausse** ?

    - [ ] Elle peut inventer un chiffre ou une loi.
    - [ ] Elle reproduit les erreurs de ses données.
    - [x] Elle donne une réponse certaine, qu'on n'a pas besoin de vérifier.
    - [ ] Elle consomme de l'énergie et de l'eau.

    > Elle donne une réponse **probable** : un humain doit vérifier.

11. Quelle question permet de savoir si un système est de l'IA ?

    - [ ] Est-il connecté à internet ?
    - [x] Apprend-il à partir de données ?
    - [ ] Remplace-t-il un humain ?
    - [ ] Coûte-t-il cher ?

    > Automatiser n'est pas forcément faire de l'IA : une minuterie remplace un geste humain, mais n'apprend rien.

12. Pourquoi un moteur de calcul RE2020 n'est-il **pas** de l'IA ?

    - [x] Ses règles sont écrites par des humains.
    - [ ] Il fait des calculs trop simples.
    - [ ] Il ne produit pas de texte.

    > Il applique des équations et des règles réglementaires. Il ne les trouve pas à partir d'exemples.

13. L'IA que nous utilisons aujourd'hui est…

    - [ ] une IA générale, capable de tout comme un humain.
    - [x] une IA spécialisée, très forte sur une tâche précise.
    - [ ] une simple automatisation.

    > L'IA générale reste un objectif de recherche.

14. En programmation classique, que donne-t-on à la machine ?

    - [ ] Des données et les résultats attendus
    - [x] Des données et des règles
    - [ ] Seulement des résultats

    > On obtient alors des résultats. En machine learning, c'est l'inverse : on fournit les résultats attendus et on obtient les règles.

15. Qu'est-ce qu'une **étiquette** en machine learning ?

    - [ ] Le nom du modèle
    - [ ] La réponse du modèle sur un cas nouveau
    - [x] La bonne réponse connue pour un exemple

    > Par exemple « ce logement est classé F ». La réponse sur un cas nouveau s'appelle une prédiction.

16. Sur quelle technologie reposent les IA de texte comme ChatGPT ?

    - [ ] La diffusion
    - [ ] L'arbre de décision
    - [x] Le Transformer (grand modèle de langage)
    - [ ] L'apprentissage par renforcement seul

    > Le modèle devine le mot le plus probable, puis le suivant.

17. Un drone repère des panneaux solaires fissurés. Quelle famille d'IA ?

    - [ ] OCR
    - [x] Vision
    - [ ] Prévision
    - [ ] Texte

    > La vision reconnaît des objets et des défauts. L'OCR ne fait que lire du texte dans une image.

18. On veut obtenir le texte d'une réunion de chantier enregistrée. Quelle famille d'IA ?

    - [ ] OCR
    - [ ] Image
    - [ ] Prévision
    - [x] Voix (reconnaissance vocale)

    > Voix → texte. Un modèle de langage peut ensuite rédiger le compte rendu.

19. Une IA décide en continu quand charger une batterie, avec une récompense selon l'argent économisé. Quelle famille ?

    - [ ] Vision
    - [ ] Texte
    - [x] Pilotage
    - [ ] OCR

    > Dès qu'un système décide et agit en continu avec une récompense, c'est du pilotage, par renforcement.

20. On veut regrouper des bâtiments qui consomment de façon semblable, sans catégories définies à l'avance. Quel apprentissage ?

    - [ ] Supervisé
    - [x] Non supervisé
    - [ ] Par renforcement

    > Il n'y a pas de bonne réponse connue : l'IA trouve seule les groupes.

21. Prévoir la consommation de demain en kWh, c'est un problème de…

    - [x] régression.
    - [ ] classification.
    - [ ] regroupement (clustering).
    - [ ] diffusion.

    > On prévoit un nombre. Prévoir une catégorie (classe A à G) serait une classification.

22. Un client veut comprendre pourquoi son logement est classé « passoire ». Quel modèle est le plus facile à expliquer ?

    - [ ] Un réseau de neurones profond
    - [ ] Une forêt aléatoire de 100 arbres
    - [x] Un arbre de décision

    > C'est une suite de questions oui / non que n'importe qui peut lire.

23. Comment fonctionne le modèle des plus proches voisins ?

    - [ ] Il trace la meilleure droite entre les points.
    - [x] Il copie la réponse des cas les plus ressemblants.
    - [ ] Il pose une suite de questions oui / non.
    - [ ] Il fait voter 100 arbres.

    > Exemple : estimer la classe DPE d'un logement d'après des logements similaires.

24. Quelle est la règle d'or pour choisir un modèle ?

    - [ ] Prendre le plus récent
    - [ ] Prendre celui qui demande le plus de données
    - [x] Commencer par l'outil le plus simple

    > On ne complique que si c'est vraiment utile.

25. On veut traiter des photos de factures et expliquer leur contenu au client. Quelle chaîne d'IA ?

    - [ ] Diffusion → vision
    - [x] OCR → modèle de langage
    - [ ] Renforcement → OCR
    - [ ] Synthèse vocale → prévision

    > L'OCR lit le texte, puis le modèle de langage le comprend et l'explique. La sortie d'une étape est l'entrée de la suivante.

26. Quelle est l'erreur typique d'un modèle de langage ?

    - [ ] Dessiner une main à six doigts
    - [x] Inventer un fait ou un chiffre
    - [ ] Refuser de lire du texte

    > La main à six doigts est l'erreur typique d'un générateur d'images.

27. Quel texte protège les données de consommation d'un foyer ?

    - [ ] La loi MOP
    - [ ] La RE2020
    - [x] Le RGPD
    - [ ] La norme ISO 7730

    > Les consommations d'un foyer sont des données personnelles.

28. En quelle année le terme « intelligence artificielle » est-il apparu ?

    - [ ] 1950
    - [x] 1956
    - [ ] 1997
    - [ ] 2022

    > 1950 est la question de Turing, 1997 la victoire de Deep Blue aux échecs, 2022 l'arrivée de ChatGPT.

29. Quelle question **ne fait pas partie** de la fiche en 6 questions pour décrire une IA ?

    - [ ] Quelle est son entrée ?
    - [ ] Avec quelles données a-t-elle appris ?
    - [ ] Quelle est sa précision ?
    - [x] Quel est son prix ?

    > Les six : objectif, données, modèle, précision, entrée, sortie.

30. Un modèle a appris sur des relevés faux et incomplets. Que peut-on attendre de lui ?

    - [x] Des réponses fausses, car il copie ses données.
    - [ ] Des réponses justes, car il corrige seul les erreurs.
    - [ ] Rien : un modèle refuse les données fausses.

    > C'est une des limites de l'IA, avec l'opacité, l'invention et la consommation d'énergie.

</div>
