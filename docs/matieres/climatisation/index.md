---
matiere: climatisation
type: resume
description: "Confort et qualité d'air, architectures (réfrigérant, eau, air), unités intérieures, air humide, CTA, ventilation et diffusion."
ia: true
---
# Qualité et traitement de l'air

<div class="matiere-entete m-batiment" markdown>

<span class="picto">:material-air-conditioner:</span>

<div markdown>

**Ce que couvre le cours**  
Le cours suit un fil logique : définir le besoin (confort, santé, qualité des produits), choisir l'architecture (réfrigérant, eau ou air), sélectionner les équipements (unités intérieures, CTA), puis diffuser l'air dans le local. L'air humide et son diagramme sont au centre des calculs.

</div>

</div>

<div class="onglets-fiches m-batiment" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! info "D'où vient cette fiche"

    Elle est rédigée à partir de nos révisions avec Claude : la fiche de révision « Technologie du traitement d'air », le mémo du podcast de révision « Objectif Partiel » (9 épisodes, 44 min) et notre étude du traitement d'air de deux locaux.

Le module suit un fil logique : **définir le besoin** (confort, santé, qualité produit) → **choisir l'architecture** (vecteur réfrigérant, eau ou air) → **sélectionner les équipements** (unités intérieures, CTA) → **diffuser l'air** dans le local. Chaque chapitre ci-dessous mélange les points de cours à savoir réciter et les formules à savoir appliquer, avec les exemples chiffrés du cours.

**Le triptyque à retenir :** Confort / Santé / Qualité des produits. Moyen : climatisation et conditionnement d'air.

**Les 3 vecteurs de climatisation :** réfrigérant (split, multi-split, DRV/VRV), eau (groupe d'eau glacée ou PAC + unités terminales), air (CTA + réseau de gaines + bouches).

## 1. Confort et qualité d'air

- **Confort physiologique = visuel + thermique + acoustique + qualité de l'air.** Les 3 paramètres thermiques : température, humidité relative (%HR), vitesse résiduelle d'air. À combiner avec l'activité (met) et la vêture (clo).
- **PMV** (vote moyen prévisible, de -3 froid à +3 chaud) et **PPD** (% prévisible d'insatisfaits) — norme ISO 7730. Même au PMV = 0, il reste environ 5 % d'insatisfaits.
- **Polygone hygrothermique** (diagramme de l'air humide) : trop sec = irritations ; trop humide = bactéries, champignons, acariens. La vapeur d'eau n'est pas un polluant, mais l'humidité aggrave.
- **Température de base hiver** (norme NF EN 12831, notée « 18231 » sur la diapo) : plus basse température atteinte au moins 5 jours/an dans le département, HR ≈ 90 %. Ex. : Perpignan -4 °C, Boulogne-sur-Mer -9 °C. **Été** : pas de valeur normalisée (Techniques de l'Ingénieur, météo).
- **Santé = confort + qualité d'air.** 3 familles de polluants : biologiques (bactéries, virus, moisissures, pollens), chimiques (CO2, CO, COV, NOx, ozone, radon), particulaires (PM, poussières, amiante). 3 origines : occupants, air extérieur, bâtiment. Les sources intérieures dominent.
- **ODA** = catégorie de l'air extérieur : ODA (P) pour les particules, ODA (G) pour les gaz (O3, NO2…), de 1 à 3. Méthode : station la plus proche (geodair.fr), valeurs moyennes, nombre de jours de dépassement, indices.
- **SUP** = catégorie de l'air fourni (SUP 1 à 5), sert à choisir la filtration. Ex. Paris, bureaux en occupation permanente : SUP 2, cibles PM2,5 ≤ 5 et PM10 ≤ 10 µg/m³.
- **Débit d'air neuf hygiénique** : 3 réglementations en France — arrêté de 1982/83 (habitat), RSDT (hors habitat, pollution non spécifique), Code du travail (pollution spécifique et non spécifique).

### Catégories de confort EN 16798-1

| Catégorie | PPD | PMV |
| --- | --- | --- |
| I | &lt; 6 % | -0,2 à +0,2 |
| II | &lt; 10 % | -0,5 à +0,5 |
| III | &lt; 15 % | -0,7 à +0,7 |
| IV | &lt; 25 % | -1,0 à +1,0 |

**Températures intérieures de dimensionnement (EN 16798-1), bureaux, activité sédentaire ≈ 1,2 met** :

| Catégorie | Hiver mini (≈ 1,0 clo) | Été maxi (≈ 0,5 clo) | Vitesse d'air maxi hiver / été |
| --- | --- | --- | --- |
| I | 21,0 °C | 25,5 °C | 0,10 / 0,12 m/s |
| II | 20,0 °C | 26,0 °C | 0,16 / 0,19 m/s |
| III | 19,0 °C | 27,0 °C | 0,21 / 0,24 m/s |
| IV | 18,0 °C | 28,0 °C | — |

Méthode : avec la catégorie du bâtiment, relever 1) les températures été/hiver, 2) les vitesses résiduelles d'air.

### Catégories SUP (air fourni, EN 16798)

| SUP | Exemple tertiaire | Facteur × valeurs guides OMS | PM2,5 (µg/m³) | PM10 (µg/m³) |
| --- | --- | --- | --- | --- |
| SUP 1 | Haut niveau d'hygiène (hôpital, salle blanche) | ≤ 0,25 | ≤ 2,5 | ≤ 5 |
| SUP 2 | Occupation permanente (bureaux, hôtels, crèches) | ≤ 0,50 | ≤ 5 | ≤ 10 |
| SUP 3 | Occupation temporaire (commerces) | ≤ 0,75 | ≤ 7,5 | ≤ 15 |
| SUP 4 | Court terme (toilettes, escaliers) | ≤ 1,0 | ≤ 10 | ≤ 20 |
| SUP 5 | Sans occupation (parking, local poubelles) | ≤ 1,5 | ≤ 15 | ≤ 30 |

## 2. Architectures des systèmes de climatisation

| Vecteur | Principe | Avantages | Inconvénients |
| --- | --- | --- | --- |
| Réfrigérant (split, multi-split, DRV/VRV/VRF) | Détente directe du fluide dans chaque unité intérieure ; seul le fluide circule dans les tubes | Débit variable, souplesse ; 3 tubes = récupération d'énergie à l'intersaison ; compacité ; logiciel constructeur unique | Fluide dans le bâtiment ; nombre d'UI/UE limité (surtout A2L) ; maintenance certifiée ; pas de free cooling |
| Eau (GEG ou PAC + boucle d'eau) | Eau chaude/froide pulsée vers les UI ; traitement d'air séparé | Impact environnemental quasi nul ; pas de qualification fluide ; tous fluides au groupe (A1, A2L, R290) ; kW à plusieurs MW ; free cooling | Plusieurs fournisseurs ; acoustique à surveiller ; pas de récupération entre locaux ; plus cher que le VRF ; 2 tubes/2 fils gourmand à l'intersaison |
| Air (CTA + gaines) | L'air couvre chauffage, rafraîchissement, hygrométrie, filtration | Pas d'eau dans les locaux ; free cooling ; filtration et hygrométrie centralisées | Coût et encombrement ; CTA dimensionnée au débit maxi ; consommation ventilateur |

- **DRV** : 1 UE pour 1 à 60 UI, 10 à 150 kW. Froid seul, froid **ou** chaud (vanne 4 voies, bâtiment homogène), froid **et** chaud en **3 tubes** (boîtier de sélection, +30 à 50 % de prix).
- **Vecteur eau** : **2 tubes** (1 circuit, mode hiver puis été, bâtiment homogène), **4 tubes** (2 circuits, bâtiment hétérogène ou intersaison), **2 tubes / 2 fils** (résistance électrique, gestion par zones).
- **Vecteur air** : débit constant mono-gaine (simple, 1 local) ; double gaine (air chaud 35 °C + air froid 16 °C mélangés en boîte de mélange = « destructeur d'énergie ») ; **débit variable** (registres, débit hygiénique mini garanti, ventilateur à vitesse variable à pression constante, ≈ 20 % d'économie). Solution la plus courante : **CTA pour la qualité d'air + boucle d'eau pour le confort**.
- **Roof-top** : tout air, mono-gaine, débit constant, détente directe intégrée ; hypermarchés et ateliers.
- **F-Gas 2015** : contrôle d'étanchéité obligatoire dès 5 t éq. CO2, soit 2,4 kg de R410A ou 7,2 kg de R32.
- Si la charge dépasse le maximum : **détection de fuite** associée à une **alarme sonore et visuelle**, **et** au choix des **vannes sur le réseau** ou une **ventilation additionnelle** (EN 378).

## 3. Unités intérieures (unités de confort)

- **Familles** : ventilo-convecteurs (cassettes, gainables, consoles murales/plafonniers, aérothermes), poutres climatiques (statiques/passives, dynamiques/actives), rayonnants (plafonds, planchers). C'est l'élément le plus visible et audible pour les occupants.
- **Cassette** : 600 × 600 ou 600 × 1200 mm, diffusion 4 voies/360°, pompe de relevage des condensats, filtration standard ou haute efficacité.
- **Gainable** : dans le faux plafond ou le couloir, distribue plusieurs pièces, pression disponible jusqu'à 150 Pa (ventilo-convecteur carrossé : 50 Pa).
- **Poutre passive** : convection naturelle. **Poutre active** : air primaire de la CTA + induction, **taux d'induction entre 3 et 6**. Régime d'eau **14/16 °C** pour éviter la condensation (pas de bac).
- **Plafond rayonnant** : régime ≥ 14/16 °C, environ 80 à 100 W/m² ; version hybride avec stockage dans la dalle béton (charge la nuit, décharge le jour).
- **Aérothermes** : grands volumes et grandes hauteurs, souvent couplés à un déstratificateur ; versions ATEX possibles.
- **Moteurs EC (brushless, 0-10 V)** contre moteurs AC 5 vitesses : puissance absorbée divisée par 4 à 5 environ (ex. 41 W → 8 W pour une cassette).
- **Régulation** : 4 niveaux — individuelle électromécanique, électronique, maître/esclave, communicante GTC (KNX, LON, BACnet).
- **Change-over** : eau plus chaude que l'ambiance de plus de 7 °C = eau « chaude » ; plus froide de plus de 4 °C = eau « froide » ; entre les deux = eau « neutre ».
- **Maître/esclave**, 3 modes : effet miroir de la température mesurée ; autorisation chaud/froid ; effet miroir des actionneurs.
- **Air neuf à la demande** : détecteur de présence (bureaux individuels, 2 débits : mini sanitaire + nominal) ou sonde CO2 (salles de réunion, débit modulé).
- **Hydraulique** : vanne d'équilibrage au primaire ; circulateur EC à débit variable au secondaire, à pression différentielle constante ; vannes 2 voies auto-équilibrées sur les UI.

## 4. L'air humide

C'est le cœur du cours et la plus grosse partie de l'examen (dans le podcast de révision, 10 questions sur 15 du quiz final portent dessus).

**Le modèle.** L'air humide est un mélange d'air sec et de vapeur d'eau, traités comme des gaz parfaits. Loi de Dalton : la pression totale est la somme de la pression partielle de l'air sec et de celle de la vapeur. Toutes les grandeurs sont rapportées au **kg d'air sec** (kg AS), parce que la masse d'air sec ne change pas pendant un traitement.

**Les grandeurs à connaître** (formules dans la [fiche formules](formules.md#lair-humide)) :

- **humidité absolue** $w$ (ou $x$), en g d'eau par kg d'air sec ;
- **humidité relative** HR, rapport entre la pression de vapeur et la pression de vapeur saturante à la même température ;
- **enthalpie** $h$, en kJ/kg AS : la chaleur sensible de l'air sec plus la chaleur latente et sensible de la vapeur ;
- **volume spécifique** $v$, en m³/kg AS, pour passer d'un débit en m³/h à un débit en kg/s ;
- **température de rosée** : la température à laquelle la vapeur commence à condenser. On a toujours T rosée ≤ T humide ≤ T sèche.

**Le diagramme de l'air humide** place ces grandeurs sur un même graphique. Chaque traitement y est un segment caractérisé par sa pente $\gamma = \Delta h / \Delta w$ :

| Traitement | Ce qui change | Pente γ |
| --- | --- | --- |
| Chauffage | T monte, $w$ constant | $+\infty$ |
| Refroidissement sec (surface au-dessus de la rosée) | T baisse, $w$ constant | $-\infty$ |
| Refroidissement avec déshumidification (surface sous la rosée) | T et $w$ baissent, condensats | vers le point de surface saturé |
| Humidification adiabatique | $w$ monte, T baisse, $h$ ≈ constante | ≈ 0 |
| Humidification vapeur | $w$ monte, T ≈ constante | = $h_w$ ≈ 2 550 à 2 676 kJ/kg |
| Mélange de deux airs | Point sur le segment entre les deux airs (règle des moments) | — |

**La droite de soufflage.** Pour tenir un local à l'état L, l'air soufflé doit se trouver sur la droite issue de L dont la pente est le rapport entre les charges totales et les apports d'eau du local. La température de soufflage fixe ensuite le point exact sur cette droite. Le **facteur de chaleur sensible** (FCS) indique la part de sensible dans la charge totale.

**La méthode de l'exercice type** (épisode 6 du podcast) :

1. calculer la pente $\gamma$ de la droite de soufflage ;
2. choisir la température de soufflage (écart limité selon le diffuseur) ;
3. placer le point de soufflage sur la droite ;
4. calculer le débit d'air soufflé par le bilan d'énergie ou le bilan d'eau ;
5. vérifier que le débit d'air neuf est respecté.

## 5. Centrales de traitement d'air (CTA)

- **Conditionnement de l'air** : régler simultanément température, pression, hygrométrie et propreté de l'air d'un local. Deux usages : traiter **uniquement l'air neuf** (le confort est assuré par un autre système) ou assurer **aération + chauffage/rafraîchissement** (la CTA recycle l'air repris).
- **Traitements** : mécaniques (filtration particulaire, pulsion, mélange), thermiques (chauffage, refroidissement, humidification, déshumidification), chimiques (filtration moléculaire, déshydratation), acoustiques (pièges à sons).
- **Classification** : par application, par situation (intérieur/extérieur), par flux (simple flux / double flux), par structure (**compacte** : standard, double flux, régulation intégrée plug & play ; **modulaire** : sur mesure, blocs assemblés sur site).
- **Normes** : Écoconception 2009/125/CE et règlement UE 1253/2014 (SFP, rendement GMV, récupérateur obligatoire en double flux avec by-pass) ; classes énergétiques Eurovent (plus exigeantes que l'ErP) ; **EN 13053** (performances CTA et composants) ; **EN 1886** (enveloppe mécanique).
- **Exigences ErP 2018** : SFPint max = **230 W/(m³/s)** en simple flux (référence filtre F7) ; variation de vitesse ventilateur exigée ; contrôle de la pression différentielle des filtres exigé. Double flux : récupérateur avec by-pass, filtre F7 mini en soufflage, M5 mini en extraction.
- **Enveloppe (EN 1886)** : résistance mécanique D1 à D3 ; étanchéité L1 à L3 ; fuite de dérivation filtre ; transmittance T1 à T5 ; pont thermique TB1 à TB5. Typique tertiaire : T3, TB2, L2, D2. Santé/process : T2, TB2, L1, D1 (+20 à 50 % de coût).
- **Batterie froide sèche** : température de surface > point de rosée, humidité absolue constante. **Avec déshumidification** : surface ≤ point de rosée, humidité absolue baisse, il faut un bac à condensats + séparateur de gouttes (au-delà de 2,5 m/s de vitesse frontale).
- **Hygiène EN 13053** : profondeur d'ailette ≤ 300 mm par batterie, pas d'ailettes ≥ 2 mm (≥ 4 mm si batterie avant le premier filtre). Humidificateur entre 2 étages de filtration (1er étage ISO ePM1 50 %).
- **Dimensionnement d'un échangeur** (calcul itératif) : varier nombre de rangs et de circuits, puis profil tube/ailette, puis taille de CTA.
- **Choix de la taille** : plus la CTA est grande, plus la vitesse d'air baisse, plus les pertes de charge et le SFP baissent, mais plus l'investissement monte. Comparer sur 10 ans : Invest + Pabs × heures × tarif.

### Les récupérateurs de chaleur

| Récupérateur | Efficacité sensible | Perte de charge | Gaines éloignées | Transfert humidité | Mélange air neuf / vicié | Gel |
| --- | --- | --- | --- | --- | --- | --- |
| Batteries eau glycolée | 40–50 % | 200–900 Pa | Oui | Non | Non | Oui |
| Plaques | 50–70 % | 100–250 Pa | Non | Non | Non (≈ 0,5 %) | Oui |
| Caloduc | 40–60 % | 50–150 Pa | Non | Non | Non | Oui |
| Rotatif (roue) | 60–80 % | 75–300 Pa | Non | Oui (hygroscopique) | Oui (secteur de purge) | Non |

Plaques : solution la plus rentable sous 5 000 m³/h, by-pass pour free cooling et anti-givrage. Roue : 5 à 15 tr/min, puissance réglée par la vitesse. Batteries glycolées : 12 à 24 rangs, seule solution si séparation totale des flux (hygiène, air contaminé).

## 6. Ventilation et diffusion de l'air

- **Missions de la ventilation** : confort (air hygiénique, odeurs, humidité, bruit), préservation du bâtiment (feu, humidité), performance (énergie, durabilité).
- **Code du travail / RSDT** : locaux à pollution non spécifique → CO2 &lt; 1 000 ppm (tolérance 1 300 ppm) ; prises d'air neuf à **au moins 8 m** de toute source de pollution ; locaux à pollution spécifique → polluants captés au plus près de l'émission ; recyclage possible sous conditions ; aération par ouvrants seulement si volume minimal par occupant.
- **4 principes de ventilation générale** : naturelle ; simple flux par extraction ; simple flux par insufflation ; double flux. L'air va des locaux « propres » (bureaux, chambres) vers les locaux « humides/viciés » (sanitaires, cuisines) par détalonnage des portes ou grilles de transfert.
- **Régulation** : marche réduite la nuit et le week-end, horloge, sonde CO2 ou COV = ventilation « à la demande ».
- **Zone d'occupation** : du sol jusqu'à 1,80 à 2,00 m. On y veut : pas de stratification, pas de courant d'air, bonne qualité d'air, acoustique confortable.
- **Diffusion par mélange** (isotherme ou anisotherme) : vitesse d'introduction suffisante pour brasser l'air ; concentrations et températures uniformes.
- **Diffusion par déplacement** : air introduit en partie basse à **0,2 à 0,6 m/s** et **0 à 6 °C sous l'ambiance** ; flux quasi unidirectionnel, les polluants traversent une seule fois la zone occupée ; moins de débit et de puissance froide.
- **Effet Coanda** : le jet « colle » à la paroi ou au plafond. Bouche murale si distance au plafond Y entre 0,2 et 0,7 m ; plafonnier si angle ≤ 45°. Sans Coanda, la portée est réduite d'environ 1/3.
- **Anisotherme** : poussée d'Archimède (nombre d'Archimède Ar) — l'air froid tombe (« douche froide »), l'air chaud monte (stratification). Si ΔT soufflage > 8 °C : portée à vitesse terminale ≥ 0,37 m/s à la paroi opposée ; déflexion de 15 à 20° sur grilles murales. Chauffage avec H > 3 m : diffuseur hélicoïdal / soufflage vertical.
- **Grille de reprise** : ne pas la placer dans un jet de soufflage > 0,37 m/s (court-circuit, « by-pass »).
- **Gaines textiles** (grands volumes) : poreuses (déplacement, &lt; 0,2 m/s, H ≤ 4 m, agroalimentaire, salles blanches), à micro-perforations/induction (H 4 à 8 m), à fentes, à buses (portée jusqu'à 40 m). Entretien 1 fois/an (polyester) ou tous les 3 ans (PVC) ; démarrage progressif contre les « coups de bélier ».
- **Ventilation locale par captage** : enveloppant (cabine fermée, sorbonne), inducteur (bouche ou fente près de la source), récepteur (hotte profitant du mouvement naturel du polluant). Le débit extrait doit être compensé par de l'air neuf.

### Repères diffuseurs

| Diffuseur | Veine | Induction | Taux de brassage | Usage |
| --- | --- | --- | --- | --- |
| Grille | Conique | Faible | 4–10 vol/h | Industrie, stockage, salles polyvalentes |
| Simple cône | Radiale | Faible | — | Commerces, petits bureaux |
| Multi-cônes | Radiale | Élevée | 6–20 vol/h | Bureaux, hôtels, restaurants |
| Linéaire | Plate | Élevée | 6–20 vol/h | Hôpitaux, bureaux, écoles |
| Tourbillonnaire | Tourbillon | Élevée | 6–15 vol/h | Grandes hauteurs, grands magasins |

Vitesse terminale usuelle : 0,25 à 0,50 m/s. H &lt; 3 m : grilles, multi-cônes, linéaires. 3 à 5 m : tourbillonnaires, buses. > 5 m : buses longue portée, gaines textiles.
