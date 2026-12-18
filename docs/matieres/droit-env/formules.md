---
matiere: droit-env
type: formules
libelle: "Repères, chiffres et sigles"
menu: "Repères, chiffres et sigles"
description: "Les calculs de l'épreuve (Ic construction, écart au seuil, décret tertiaire, DH), les dates et seuils à connaître et le glossaire des sigles."
ia: true
---

# Repères, chiffres et sigles : droit de l'environnement

<div class="onglets-fiches m-environnement" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Repères, chiffres et sigles](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## 1. Les calculs à savoir faire

### Ic construction

!!! formule "Indicateur carbone de la construction"
    $$
    E_{\text{lot}} = Q_{\text{lot}} \times FE_{\text{lot}}
    \qquad
    Ic_{\text{construction}} = \frac{\sum E_{\text{lots}} + E_{\text{chantier}}}{S_{\text{réf}}}
    $$

    - $Q$ : quantité du lot (m³, m², unités), $FE$ : facteur d'émission de la FDES ou du PEP **dans la même unité** (kgCO₂eq/m³, kgCO₂eq/m²…)
    - $E$ en kgCO₂eq, $S_{\text{réf}}$ surface de référence en m², $Ic$ en **kgCO₂eq/m²**

Exemple du cours : béton de fondations 300 m³ × 400 = 120 000 kg ; isolant 800 m² × 15 = 12 000 kg ; chantier 30 000 kg. Total 162 000 kgCO₂eq pour 600 m², soit $Ic = 162\,000 / 600 = 270$ kgCO₂eq/m².

### Écart au seuil et conformité

!!! formule "Diagnostic chiffré"
    $$
    \text{Écart} = Ic - Ic_{\max}
    \qquad
    \text{Écart relatif} = \frac{Ic - Ic_{\max}}{Ic_{\max}} \times 100
    $$

    $$
    \text{Excédent total (kgCO₂eq)} = (Ic - Ic_{\max}) \times S_{\text{réf}}
    $$

    Écart négatif : conforme, avec une marge. Écart positif : non conforme, et l'excédent total dit combien de carbone il faut retirer du projet.

Le seuil $Ic_{\max}$ se lit dans le tableau du **bon usage** et du **bon palier**, et le palier dépend de la **date de dépôt du permis**.

### Part d'un lot

$$
\text{Part du lot} = \frac{E_{\text{lot}}}{E_{\text{total}}} \times 100
$$

### Décret tertiaire

!!! formule "Consommation autorisée"
    $$
    C_{\text{année}} = C_{\text{réf}} \times (1 - r)
    \qquad r = 40\ \% \ (2030),\ 50\ \% \ (2040),\ 60\ \% \ (2050)
    $$

    $$
    \text{Économie annuelle (kWh)} = (C_{\text{réf}} - C_{\text{année}}) \times S
    \qquad
    \text{Économie (€)} = \text{kWh économisés} \times \text{prix du kWh}
    $$

    Objectifs en **énergie finale**, en kWh/m²/an, par rapport à l'année de référence choisie.

### Énergie primaire (DPE, Cep)

!!! formule "Conversion"
    $$
    E_{\text{primaire}} = E_{\text{finale}} \times \text{coef}
    $$

    Électricité : coef = **2,3 jusqu'au 31 décembre 2025**, **1,9 depuis le 1er janvier 2026**. Gaz, fioul, bois : 1.

Exemple : un logement tout électrique qui consomme 200 kWh/m²/an d'énergie finale passait à 200 × 2,3 = 460 kWh/m²/an d'énergie primaire (au-dessus de 420 : classe G sur l'étiquette énergie). Avec 1,9, il passe à 380 kWh/m²/an : il sort de G **sans travaux** (la classe finale dépend aussi de l'étiquette climat).

### Ic énergie (ordre de grandeur, calcul statique simplifié)

$$
\text{Émissions} = \text{consommation (kWh/m²/an)} \times FE\ (\text{kgCO₂eq/kWh}) \times 50\ \text{ans}
$$

Pour 50 kWh/m²/an de chaleur utile pendant 50 ans (illustration, sans rendement de chaudière ni pondération dynamique) :

| Chauffage | Calcul | Émissions sur 50 ans |
|---|---|---|
| Gaz naturel (≈ 0,230) | 50 × 0,230 × 50 | ≈ 575 kgCO₂eq/m² |
| Électrique direct (≈ 0,080) | 50 × 0,080 × 50 | ≈ 200 kgCO₂eq/m² |
| Pompe à chaleur (COP ≈ 3) | (50 / 3) × 0,080 × 50 | ≈ 67 kgCO₂eq/m² |

C'est pour ça que la RE2020 rend le gaz pénalisant sans l'interdire. La vraie méthode RE2020 utilise des coefficients dynamiques et des facteurs réglementaires : ce tableau sert seulement à comprendre l'ordre de grandeur.

### Degrés-heures d'inconfort

!!! formule "DH"
    $$
    DH = \sum_{\text{heures occupées}} \max\left(0,\ T_{\text{int}} - T_{\text{confort}}\right)
    $$

    En °C·h. Exemple : 29 °C pendant 3 h pour un confort à 26 °C : $(29-26)\times 3 = 9$ °C·h. Seuil de l'ordre de 1 250 °C·h (à vérifier dans l'arrêté).

## 2. Les dates à connaître

| Date | Repère |
|---|---|
| 1972 | Stockholm, 1re conférence de l'ONU sur l'environnement, création du PNUE |
| 1987 | Rapport Brundtland (développement durable), protocole de Montréal |
| 1992 | Rio : CCNUCC, biodiversité, principes de précaution et pollueur-payeur |
| 1997 / 2005 | Kyoto signé / en vigueur |
| 2004 | Charte de l'environnement (valeur constitutionnelle) |
| 2015 | Accord de Paris (1,5 °C, NDC tous les 5 ans), en vigueur le 4 nov. 2016 ; LTECV |
| 2016 | Loi biodiversité (ERC, absence de perte nette) |
| 2018 | Loi ELAN (base de la RE2020 et du décret tertiaire) |
| 2019 | Loi énergie-climat (neutralité 2050) ; décret tertiaire n° 2019-771 (23 juillet) ; Pacte vert |
| 2020 | Loi AGEC ; taxonomie (règlement 2020/852) |
| 2021 | Loi européenne sur le climat (−55 % en 2030) ; loi Climat et Résilience (22 août) ; décret RE2020 (29 juillet) et arrêtés (4 août) |
| 1/1/2022 | RE2020 pour les logements |
| 1/7/2022 | RE2020 pour bureaux et enseignement |
| 1/1/2023 | REP PMCB (déchets du bâtiment) |
| 2023 | Premier bilan mondial de l'Accord de Paris |
| 2024 | EPBD IV (directive 2024/1275), en vigueur le 28 mai 2024 |
| 1/1/2025 | Location interdite des logements G ; 2e palier RE2020 |
| 29/5/2026 | Date limite de transposition de l'EPBD 2024 |
| 1/1/2026 | Coefficient électricité 1,9 ; DPE collectif pour les copropriétés de 50 lots ou moins |
| 1/7/2026 | RE2020 pour les autres usages (à vérifier) |
| 1/1/2028 | Location interdite des logements F ; 3e palier RE2020 ; neuf public zéro émission (EPBD) |
| 2030 | Neuf zéro émission (EPBD) ; −40 % décret tertiaire ; −55 % UE |
| 2031 | 4e palier RE2020 ; premier contrôle de l'objectif tertiaire 2030 |
| 1/1/2034 | Location interdite des logements E |
| 2040 / 2050 | Décret tertiaire −50 % / −60 % ; sortie des chaudières fossiles (2040) ; neutralité carbone et parc zéro émission (2050) |

## 3. Les seuils et chiffres clés

| Chiffre | Signification |
|---|---|
| 45 % / 28 % | Part du bâtiment dans l'énergie consommée / les émissions de GES en France |
| 1,5 °C | Objectif visé par l'Accord de Paris (2 °C comme plafond) |
| −55 % | Émissions nettes de l'UE en 2030 par rapport à 1990 |
| −40 % / −50 % | LTECV : GES en 2030 (réf. 1990) / énergie finale en 2050 (réf. 2012) |
| 50 ans | Durée de référence de l'ACV RE2020 |
| 530 → 475 | Ic construction maison individuelle (2025-27 → 2028-30) |
| 650 → 580 | Ic construction logement collectif |
| 810 → 710 | Ic construction bureaux |
| 770 → 680 | Ic construction enseignement |
| 5 à 10 % | Surcoût évoqué pour tenir les seuils renforcés |
| 420 kWh/m²/an | Au-delà : classe G du DPE |
| 10 ans | Validité d'un DPE ; durée de la garantie décennale |
| 2,3 → 1,9 | Coefficient d'énergie primaire de l'électricité au 1er janvier 2026 |
| 1 000 m² | Seuil d'application du décret tertiaire |
| 30 septembre | Échéance annuelle de déclaration sur OPERAT |
| 1 000 salariés et 450 M€ | Seuils CSRD après l'Omnibus |
| 16 % / 26 % | Part des pires bâtiments non résidentiels à rénover d'ici 2030 / 2033 (EPBD) |
| 1 % par an | Taux de rénovation énergétique dans l'UE |
| 565 000 | Logements classés G en France au 1er janvier 2024 |
| ≈ 230 / 80 / 30-100 | gCO₂eq/kWh : gaz / électricité chauffage / bois ou réseau bas carbone |

## 4. Les 8 textes à connaître

| Texte | Niveau | Ce qu'il fait | Date |
|---|---|---|---|
| Accord de Paris | Traité international | 1,5 °C, NDC tous les 5 ans | 2015 |
| Directive EPBD | Droit de l'Union (directive) | Neuf zéro émission, rénovation | 2024 |
| Taxonomie verte | Règlement UE | Définit l'activité « durable » | 2020 |
| Loi énergie-climat | Loi | Neutralité carbone 2050 | 2019 |
| Loi ELAN | Loi | Base de la RE2020 et du décret tertiaire | 2018 |
| Loi Climat et Résilience | Loi | Calendrier des passoires, ZAN | 2021 |
| RE2020 | Décret et arrêtés | Énergie, carbone, confort d'été | 2021-22 |
| Décret tertiaire | Décret | −40 / −50 / −60 % dès 1 000 m² | 2019 |

## 5. Glossaire des sigles

!!! tip "Les 15 sigles prioritaires"
    COP · GIEC · SNBC · EPBD · CSRD · RE2020 · DPE · Bbio · Cep · Ic construction · ACV · FDES · PEP · BACS · GTB

### Climat et accords internationaux

| Sigle | Signification |
|---|---|
| ONU | Organisation des Nations unies |
| PNUE | Programme des Nations unies pour l'environnement |
| GIEC | Groupe d'experts intergouvernemental sur l'évolution du climat |
| CCNUCC | Convention-cadre des Nations unies sur les changements climatiques |
| COP | Conférence des Parties |
| NDC | *Nationally Determined Contribution* : contribution déterminée au niveau national |
| GES / GHG | Gaz à effet de serre / *Greenhouse Gas* |
| SNBC | Stratégie nationale bas-carbone |

### Europe

| Sigle | Signification |
|---|---|
| UE | Union européenne |
| EPBD | *Energy Performance of Buildings Directive* : directive sur la performance énergétique des bâtiments |
| NZEB | *Nearly Zero-Energy Building* : bâtiment à consommation d'énergie quasi nulle |
| ZEB | *Zero-Emission Building* : bâtiment à émissions nulles au sens de l'EPBD |
| CSRD | *Corporate Sustainability Reporting Directive* : directive sur la publication d'informations de durabilité |
| ESG | Environnement, social et gouvernance |
| DNSH | *Do No Significant Harm* : ne pas causer de préjudice important |
| ISO | Organisation internationale de normalisation |

### Lois françaises et organismes

| Sigle | Signification |
|---|---|
| LTECV | Loi relative à la transition énergétique pour la croissance verte (2015) |
| ELAN | Évolution du logement, de l'aménagement et du numérique (2018) |
| AGEC | Anti-gaspillage pour une économie circulaire (2020) |
| CCH | Code de la construction et de l'habitation |
| DGEC | Direction générale de l'énergie et du climat |
| DHUP | Direction de l'habitat, de l'urbanisme et des paysages |
| DREAL | Direction régionale de l'environnement, de l'aménagement et du logement |
| ADEME | Agence de la transition écologique |
| FFB | Fédération française du bâtiment |
| AQC | Agence Qualité Construction |
| ZAN | Zéro artificialisation nette |

### Réglementation thermique et environnementale

| Sigle | Signification |
|---|---|
| RT | Réglementation thermique |
| RE2020 | Réglementation environnementale 2020 |
| BBC | Bâtiment basse consommation |
| E+C− | Énergie positive et réduction carbone (label d'expérimentation) |
| DPE | Diagnostic de performance énergétique |
| Bbio | Besoin bioclimatique |
| Cep | Consommation d'énergie primaire |
| Cep,nr | Consommation d'énergie primaire non renouvelable |
| Ic énergie | Impact sur le changement climatique des consommations d'énergie |
| Ic construction | Impact sur le changement climatique des composants et du chantier |
| DH | Degrés-heures d'inconfort |
| GTB | Gestion technique du bâtiment |
| BACS | *Building Automation and Control Systems* : systèmes d'automatisation et de contrôle des bâtiments |
| OPERAT | Observatoire de la performance énergétique, de la rénovation et des actions du tertiaire |

### ACV et calcul carbone

| Sigle | Signification |
|---|---|
| ACV | Analyse du cycle de vie |
| FDES | Fiche de déclaration environnementale et sanitaire (produits de construction) |
| PEP | Profil environnemental produit (équipements) |
| INIES | Base nationale de référence des données environnementales des produits et équipements |
| BEGES | Bilan d'émissions de gaz à effet de serre |
| CO₂e, CO₂eq | Équivalent dioxyde de carbone |
| CLT | *Cross-Laminated Timber* : bois lamellé-croisé |
| MW | *Mineral Wool* : laine minérale |

### Chantier, déchets, économie circulaire

| Sigle | Signification |
|---|---|
| REP | Responsabilité élargie du producteur |
| PMCB | Produits et matériaux de construction du secteur du bâtiment |
| PEMD | Produits, équipements, matériaux et déchets (diagnostic avant démolition) |
| ERC | Éviter, réduire, compenser |
| DOE | Dossier des ouvrages exécutés |
