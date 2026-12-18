---
matiere: ia-energie
type: exercices
description: "Les exercices de la séance 1 corrigés : IA ou pas IA, quelle famille, chaînes d'IA, type d'apprentissage, choix du modèle, rôles de l'IA, quiz final."
ia: true
---

# Exercices corrigés : IA appliquée à l'énergétique

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Repères et méthodes](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! abstract "Temps estimé pour tout faire : environ 1 h 50"
    Temps pour refaire chaque exercice **sans regarder la correction**. Ce sont les durées données en cours, plus l'exercice bonus. Le premier passage prend souvent plus de temps, le deuxième beaucoup moins.

Les exercices 0 à 5 et le quiz viennent du support de cours, avec leur corrigé. L'exercice 6 a été ajouté pour le site. Pour chaque réponse, **justifie** : c'est ce qui est attendu.

## Exercice 0 : IA ou pas IA ?

:material-timer-outline: Environ 10 min
{ .duree }

Pour chaque système, dis s'il utilise de l'IA et justifie.

1. Un thermostat programmé pour chauffer à 19 °C de 7 h à 22 h
2. Un thermostat connecté qui apprend seul vos horaires de présence
3. Le moteur de calcul réglementaire RE2020 d'un bâtiment neuf
4. La prévision de production d'une centrale solaire à partir de la météo
5. Une minuterie qui éteint l'éclairage d'un couloir après 5 minutes
6. Un outil qui résume un rapport d'audit énergétique de 80 pages

??? success "Correction"
    Méthode : **le système apprend-il à partir de données ?**

    | Système | IA ? | Pourquoi |
    |---|---|---|
    | 1. Thermostat programmé | Non | Horaires fixes réglés par un humain |
    | 2. Thermostat connecté | **Oui** | Apprend vos habitudes à partir des données de présence et de température |
    | 3. Moteur de calcul RE2020 | Non | Équations physiques et règles réglementaires, aucun apprentissage |
    | 4. Prévision solaire | **Oui** | Modèle entraîné sur l'historique de météo et de production |
    | 5. Minuterie | Non | Simple temporisation |
    | 6. Résumé du rapport | **Oui** | Grand modèle de langage : de l'IA générative |

    À retenir : automatiser n'est pas forcément faire de l'IA.

## Exercice 1 : quelle IA se cache derrière ?

:material-timer-outline: Environ 15 min
{ .duree }

Pour chaque situation : quelle famille d'IA ? Que reçoit-elle, que rend-elle ? Bonus : cite un outil réel.

1. Tu photographies un menu en japonais et il s'affiche en français.
2. Tu demandes une affiche pour la semaine de l'énergie.
3. Ton téléphone se déverrouille en voyant ton visage.
4. Tu dictes un message vocal qui s'écrit tout seul.
5. Une application te propose la série qui va te plaire.
6. Tu colles un rapport d'audit de 60 pages et demandes un résumé.
7. Une application lit l'index de ton compteur sur une photo.
8. Un système règle seul le chauffage d'un immeuble chaque heure.

??? success "Correction"
    Méthode : identifier l'**entrée** et la **sortie**, la famille en découle.

    | # | Famille | Reçoit → rend | Outil réel |
    |---|---|---|---|
    | 1 | OCR + texte (traduction) | Photo → texte traduit | Google Lens |
    | 2 | Image | Phrase → image | Midjourney, Adobe Firefly |
    | 3 | Vision | Image du visage → « c'est bien vous » | Face ID (Apple) |
    | 4 | Voix | Voix → texte | Dictée Siri ou Google, Whisper |
    | 5 | Prévision (recommandation) | Ton historique → suggestions | Netflix |
    | 6 | Texte | Long texte → résumé | ChatGPT, Claude, Le Chat |
    | 7 | OCR | Photo → chiffres de l'index | Google Lens ou une appli de relevé |
    | 8 | Pilotage | Mesures du bâtiment → réglage | GTB intelligente |

## Exercice 2 : construis une chaîne d'IA

:material-timer-outline: Environ 15 min
{ .duree }

Enchaîne plusieurs IA. Pour chaque étape : quelle famille, quelle entrée, quelle sortie ?

- **Cas A, le dossier de travaux** : un client envoie en photo ses devis et factures de travaux. On veut vérifier que le dossier est complet et lui répondre.
- **Cas B, la visite de chaufferie** : un technicien filme une chaufferie en commentant à voix haute. On veut un rapport écrit avec les défauts repérés.
- **Cas C, la centrale solaire** : un drone photographie 2 000 panneaux. On veut trouver les panneaux abîmés et estimer la production perdue.

??? success "Correction"
    **Cas A, dossier de travaux**

    1. **OCR** : photos des devis et factures → texte.
    2. **Texte** : texte → dates, montants, entreprise, liste des pièces vérifiées.
    3. **Texte (chatbot)** : liste des pièces → réponse au client (« il manque l'attestation »).

    **Cas B, chaufferie**

    1. **Vision** : vidéo → fuites et rouille repérées.
    2. **Voix** : commentaires du technicien → texte.
    3. **Texte** : défauts + transcription → rapport complet.

    **Cas C, centrale solaire**

    1. **Vision** : photos du drone → panneaux abîmés.
    2. **Prévision** : panneaux abîmés + météo → kWh perdus.
    3. **Texte** : résultats → alerte rédigée pour l'exploitant.

    Il n'y a pas une seule bonne réponse : l'important est de choisir la bonne famille pour chaque étape, et que la sortie d'une étape soit l'entrée de la suivante.

## Exercice 3 : quel type d'apprentissage ?

:material-timer-outline: Environ 10 min
{ .duree }

Supervisé, non supervisé ou par renforcement ? Justifie.

1. Prévoir la production de demain d'une centrale solaire selon la météo
2. Regrouper 10 000 logements selon leur courbe de charge électrique, sans catégories prédéfinies
3. Apprendre à piloter une batterie domestique pour charger quand l'électricité est la moins chère
4. Détecter un pont thermique sur une image infrarouge (oui ou non)
5. Estimer la consommation de gaz d'un collège le mois prochain
6. Repérer une dérive anormale sur un compteur, sans historique de pannes
7. Attribuer une classe DPE (A à G) à partir des caractéristiques d'un logement
8. Régler en continu le chauffage pour baisser la facture sans perdre en confort

??? success "Correction"
    Méthode : a-t-on la bonne réponse pour les exemples passés ? Si oui, supervisé. Sinon : groupes ou inhabituel → non supervisé ; décisions récompensées → renforcement.

    | # | Réponse | Pourquoi |
    |---|---|---|
    | 1 | Supervisé (prévoir un nombre) | On connaît la production des jours passés |
    | 2 | Non supervisé (faire des groupes) | Aucune catégorie n'est donnée |
    | 3 | Renforcement | Elle décide, puis gagne ou perd de l'argent |
    | 4 | Supervisé (ranger : oui ou non) | On a des images marquées « pont thermique » ou « sain » |
    | 5 | Supervisé (prévoir un nombre) | On connaît la consommation des mois passés |
    | 6 | Non supervisé (repérer l'inhabituel) | On n'a aucun exemple de panne |
    | 7 | Supervisé (ranger de A à G) | On a des logements déjà classés |
    | 8 | Non supervisé **puis** renforcement | Il repère seul les heures d'absence (sans étiquettes), puis essaie des réglages et gagne des points (confort + économies) |

## Exercice 4 : quel modèle choisir ?

:material-timer-outline: Environ 10 min
{ .duree }

Choisis un modèle et explique pourquoi.

1. Prévoir la production de demain d'une toiture solaire
2. Trouver les fissures sur 5 000 photos de panneaux solaires
3. Répondre aux questions des clients sur leur facture
4. Ranger 3 000 logements en familles selon leur façon de consommer
5. Prévenir qu'une pompe à chaleur risque de tomber en panne
6. Transformer en texte l'enregistrement d'une réunion de chantier
7. Créer l'affiche d'une campagne « Éteignez la lumière »
8. Expliquer à un client, simplement, pourquoi son logement est une passoire

??? success "Correction"
    | # | Modèle | Pourquoi |
    |---|---|---|
    | 1 | Régression ou forêt aléatoire | On prévoit un nombre (des kWh) à partir de la météo |
    | 2 | Réseau de neurones (vision) | Il faut analyser des images |
    | 3 | Modèle de langage (chatbot) | Il faut comprendre et écrire du texte |
    | 4 | Regroupement (clustering) | Aucune catégorie n'est donnée au départ |
    | 5 | Forêt aléatoire | On range en « panne bientôt » ou « tout va bien » à partir des capteurs |
    | 6 | Reconnaissance vocale | On passe de la voix au texte |
    | 7 | Générateur d'images (diffusion) | On crée une image à partir d'une phrase |
    | 8 | Arbre de décision | Ses questions oui / non se lisent et s'expliquent facilement |

## Exercice 5 : quel rôle de l'IA pour quel besoin ?

:material-timer-outline: Environ 15 min
{ .duree }

Pour chaque situation : le rôle de l'IA, les données d'entrée, ce que l'IA produit.

1. Un bailleur reçoit 300 appels par jour sur les factures de chauffage.
2. Un bureau d'études doit contrôler 500 dossiers de travaux avant dépôt.
3. Une mairie veut une vidéo de sensibilisation aux écogestes avec voix off.
4. La consommation d'un lycée a bondi de 30 % : il faut comprendre pourquoi.
5. Un drone photographie 2 000 panneaux solaires d'une centrale.
6. Le gestionnaire du réseau doit anticiper la pointe de demain soir.
7. Un ingénieur doit résumer un rapport d'audit de 120 pages pour son client.
8. Une copropriété veut charger sa batterie au moment le plus rentable.

??? success "Correction"
    | # | Rôle | Entrée | Ce que l'IA produit |
    |---|---|---|---|
    | 1 | Chatbot | Questions des locataires, factures | Réponses automatiques (modèle de langage) |
    | 2 | Audit et contrôle | Devis, factures, attestations en PDF | Liste des pièces manquantes ou incohérentes |
    | 3 | Multimédia | Un script et des consignes | Images, vidéo et voix de synthèse (IA générative) |
    | 4 | Analyse de données | Courbes de charge, météo, occupation | Anomalies détectées et explication |
    | 5 | Vision | Photos ou images thermiques | Panneaux défectueux repérés (réseau de neurones) |
    | 6 | Prévision | Historique de consommation, météo, calendrier | Puissance attendue heure par heure (régression) |
    | 7 | Rédaction et synthèse | Le rapport complet | Un résumé de deux pages (modèle de langage), **à relire** |
    | 8 | Pilotage | Prix de l'électricité, état de charge | Décision charger ou décharger (renforcement) |

## Exercice 6 : la fiche en 6 questions (exercice ajouté)

:material-timer-outline: Environ 15 min
{ .duree }

Un fournisseur d'énergie propose une application qui **prévoit la consommation électrique d'un logement pour le lendemain**, heure par heure, à partir de son compteur communicant et de la météo. Remplis la fiche en 6 questions, puis cite deux limites.

??? success "Correction"
    | Question | Réponse |
    |---|---|
    | Entrée | Historique de consommation du compteur, prévision météo, jour de la semaine |
    | Sortie | Un nombre par heure : les kWh attendus demain |
    | Objectif | Prévoir la consommation pour conseiller le client ou décaler ses usages |
    | Données | Des mois ou des années de relevés du logement, avec la météo et la consommation réellement mesurée (les étiquettes) |
    | Modèle | Apprentissage supervisé, famille prévision : régression ou forêt aléatoire |
    | Précision | Bonne tant que l'avenir ressemble au passé ; se trompe si les habitudes changent (vacances, nouvel occupant, nouvel équipement) |

    Deux limites, par exemple : les relevés d'un foyer sont des **données personnelles** protégées par le RGPD (consentement, sécurité) ; la prévision reste **probable**, pas certaine, et doit être vérifiée avant de prendre une décision importante.

## Quiz final

:material-timer-outline: Environ 10 min
{ .duree }

1. Quelle différence entre l'IA et le machine learning ?
2. IA générale ou spécialisée : laquelle utilise-t-on aujourd'hui ?
3. Quelle technologie derrière ChatGPT ? Et derrière Midjourney ?
4. Que fait un OCR ? Donne un exemple en énergie.
5. Quelle différence entre l'OCR et la vision ?
6. Un assistant vocal combine quelles IA ?
7. Prévoir la consommation de demain : quelle famille d'IA ?
8. ChatGPT peut-il se tromper ? Pourquoi ?

??? success "Correction"
    1. Le machine learning est une **partie** de l'IA : la machine apprend à partir d'exemples.
    2. **Spécialisée** : chaque IA est forte sur une tâche précise.
    3. ChatGPT : **modèle de langage (Transformer)**. Midjourney : **modèle de diffusion**.
    4. Il lit le texte d'une image : l'index d'un compteur, une facture scannée.
    5. L'OCR **lit du texte** ; la vision **reconnaît des objets** et des défauts.
    6. Voix → texte, puis un modèle de langage, puis texte → voix.
    7. **Prévision** : machine learning sur l'historique et la météo.
    8. Oui : il écrit la réponse **la plus probable**, pas forcément la vraie.
