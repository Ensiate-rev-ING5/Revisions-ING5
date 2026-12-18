---
matiere: cogeneration
type: resume
description: "Principe, technologies (moteur, turbine à gaz, turbine à vapeur), rendements, dimensionnement sur le besoin de chaleur."
ia: true
---
# Cogénération

<div class="matiere-entete m-energie" markdown>

<span class="picto">:material-fire:</span>

<div markdown>

**Ce que couvre le cours**  
Produire en même temps de l'électricité et de la chaleur utile à partir d'un seul combustible. Le cours tourne autour des rendements, du choix de la technologie et du dimensionnement.

</div>

</div>

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## 1. Le principe

Une centrale électrique classique rejette plus de la moitié de l'énergie du combustible sous forme de chaleur perdue (fumées, condenseur). En cogénération, on **récupère cette chaleur** pour un besoin réel : chauffage d'un réseau de chaleur, d'un hôpital, eau chaude, vapeur industrielle.

![Bilan énergétique cogénération / production séparée](../../assets/images/cogen-bilan.svg){ .illustration }

Le gain ne vient pas d'un meilleur rendement électrique (il est souvent un peu plus faible qu'une grande centrale), mais du fait que la chaleur n'est plus jetée.

## 2. Les technologies

| Technologie | Rendement électrique | Chaleur récupérée | Puissance typique | Usage |
| --- | --- | --- | --- | --- |
| **Moteur à gaz** | 35 à 45 % | Eau chaude (circuit moteur + fumées) | 50 kW à 10 MW | Réseaux de chaleur, hôpitaux, serres |
| **Turbine à gaz** | 25 à 40 % | Fumées vers 450-550 °C, chaudière de récupération | 1 à 100 MW et plus | Industrie (vapeur) |
| **Turbine à vapeur** | 10 à 25 % | Vapeur en sortie (contre-pression) ou soutirée | 1 à 100 MW et plus | Biomasse, incinération, industrie |
| **Cycle combiné** | 40 à 50 % | Vapeur | > 50 MW | Grosse industrie |
| **Micro-cogénération** | 10 à 30 % | Eau chaude | &lt; 50 kW | Logement, petit tertiaire |

*Ordres de grandeur : compare avec les valeurs du cours.*

## 3. Les indicateurs

- **Rendement électrique** $\eta_e$ et **rendement thermique** $\eta_{th}$, rapportés à l'énergie du combustible (en PCI).
- **Rendement global** $\eta_g = \eta_e + \eta_{th}$, souvent entre 80 et 90 %.
- **Rapport chaleur/électricité** : il faut qu'il corresponde aux besoins du site.
- **Économie d'énergie primaire (PES)** : compare la cogénération à une production séparée de référence. C'est ce critère qui définit une cogénération « à haut rendement » au sens de la directive européenne sur l'efficacité énergétique.

Les formules sont dans la [fiche formules](formules.md).

## 4. Le dimensionnement

La règle de base : **on dimensionne sur la chaleur, pas sur l'électricité**. L'électricité se vend ou s'injecte sur le réseau ; la chaleur, elle, doit être consommée sur place, sinon le rendement global s'effondre.

1. On trace la **monotone de chaleur** du site : les puissances appelées sur l'année, classées de la plus forte à la plus faible.
2. On choisit une puissance thermique qui couvre la **base** du besoin, pour que la machine tourne un grand nombre d'heures (souvent 4 000 à 8 000 h/an).
3. Les pointes sont assurées par des **chaudières d'appoint**.

## 5. La trigénération

En été, le besoin de chaleur baisse. On peut alimenter une **machine frigorifique à absorption** avec la chaleur de la cogénération pour produire du froid (COP d'environ 0,7 pour une machine simple effet). On parle alors de trigénération : électricité, chaleur et froid.

## À retenir en 5 lignes

- [x] Cogénération = électricité + chaleur utile avec un seul combustible.
- [x] Le gain vient de la chaleur récupérée, pas du rendement électrique.
- [x] Moteur à gaz pour l'eau chaude, turbine à gaz ou à vapeur pour la vapeur.
- [x] On dimensionne sur le besoin de chaleur de base (monotone), avec appoint chaudière.
- [x] Haut rendement = PES ≥ 10 % (au-dessus de 1 MWe).
