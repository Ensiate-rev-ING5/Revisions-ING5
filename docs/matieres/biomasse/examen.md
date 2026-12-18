---
matiere: biomasse
type: examen
description: "Les confusions classiques en biomasse-énergie (bases ar/sec/daf, massique/molaire, PCI) et une check-list pour la veille."
ia: true
---

# Pièges et examen : biomasse-énergie

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## Format de l'examen

!!! note "À compléter par la promo"
    Le cours n'a compté qu'une séance et nous n'avons pas d'information sûre sur l'examen. Si tu sais comment il se passe (durée, documents, calculatrice, type de questions), préviens le responsable du site.

D'après les exercices donnés, attends-toi à deux types de questions :

- **des calculs** sur les analyses de biomasse (changer de base, passer en molaire, PCI, air, gazéification, énergie par hectare) ;
- **des études de cas** : une biomasse et son analyse, et il faut proposer un procédé, le décrire, dire quelle énergie il produit et donner avantages et inconvénients. **Les justifications comptent.**

## Les pièges à éviter

1. **Se tromper de base.** Avant tout calcul, écris en face de chaque valeur : ar, sec ou daf. Un PCI daf n'est pas un PCI brut. Raisonne sur 100 kg brut.
2. **Confondre massique et molaire.** L'analyse immédiate est toujours en masse. En molaire, l'hydrogène paraît énorme (≈ 45 % des moles) : c'est normal.
3. **Compter l'eau dans H et O.** L'analyse élémentaire ne compte pas l'H et l'O de l'humidité : l'eau est une ligne à part.
4. **Oublier l'évaporation dans le PCI brut.** $PCI_{ar} = PCI_{daf}(1-w-a) - L_v\,w$ : le terme $- L_v\,w$ est souvent oublié.
5. **Composition des matières volatiles.** MV = biomasse daf − résidu carboné, en masse **d'abord**, puis passage en moles. Ne pas soustraire des pourcentages qui n'ont pas la même base.
6. **Gazéification exothermique ?** Non : C + H₂O et C + CO₂ sont **endothermiques**. Il faut fournir de la chaleur (en brûlant une partie du combustible). Seuls la combustion et le CO-shift dégagent de la chaleur.
7. **4 H₂ par CH₄**, pas 3 : reformage (3 H₂) **plus** CO-shift (1 H₂).
8. **Masse volumique du stockage.** Pour un silo, on prend la masse volumique **apparente** (vrac), bien plus faible que celle du bois massif.
9. **Méthaniser du bois.** La lignine n'est pas digérée sans prétraitement : une biomasse sèche et ligneuse va en voie **thermique**.
10. **Électricité à partir d'une culture dédiée.** C'est moins efficace que le photovoltaïque par hectare. Le bon réflexe : déchets + cogénération.
11. **Oublier l'ordre de grandeur du gisement.** Dans une étude de cas, calcule toujours l'énergie disponible par an (masse × PCI) : elle décide de la taille de l'installation et donc du procédé.
12. **Huile végétale pure dans un moteur.** Déconseillée (viscosité, cétane, élastomères, froid) : il faut l'estérifier ou l'hydrotraiter.

## Répondre à une étude de cas

Une trame qui marche pour les exercices 8 à 12 :

1. **Lire l'analyse** : humidité, cendres, MV, PCI, éléments gênants (N, S, Cl).
2. **Classer la biomasse** : sèche lignocellulosique, humide digestible ou oléagineuse.
3. **Chiffrer le gisement** : énergie par an et puissance moyenne.
4. **Proposer 2 ou 3 procédés**, du plus logique au moins adapté.
5. **Pour chacun** : principe, énergie obtenue (chaleur, électricité, carburant, gaz), avantages, inconvénients.
6. **Conclure** sur un choix justifié.

## Check-list pour la veille

- [ ] Je sais définir la biomasse et expliquer pourquoi son CO₂ est dit « neutre », et à quelles conditions.
- [ ] Je connais les 4 étapes de l'analyse immédiate et les 4 bases (ar, sec, cendres exclues, daf).
- [ ] Je sais passer d'une base à l'autre et du massique au molaire.
- [ ] Je connais les températures de décomposition de la cellulose, de l'hémicellulose et de la lignine.
- [ ] Je connais les 6 réactions de gazéification et le signe de leur ΔH.
- [ ] Je sais comparer gazéifieurs co-courant, contre-courant et lits fluidisés.
- [ ] Je connais les 4 étapes biologiques de la méthanisation et les 3 régimes de température.
- [ ] Je sais ce que surveillent FOS/TAC, l'ammonium, le soufre et les siloxanes.
- [ ] Je sais écrire le PSM et relier DCO et méthane (0,35 Nm³ CH₄/kg DCO).
- [ ] Je connais les étapes de production de l'éthanol et le problème de l'azéotrope.
- [ ] Je sais comparer huile pure, ester, huile hydrotraitée et Fischer-Tropsch.
- [ ] Je sais citer une filière hydrogène pour chaque type de biomasse.
