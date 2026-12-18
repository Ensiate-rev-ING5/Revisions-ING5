---
matiere: climatisation
type: formules
description: "Air humide (w, h, HR, rosée, droite de soufflage, mélange, batteries), charge de fluide, SFP, récupération, humidification, siphon, diffusion et captage."
ia: true
---
# Formules et calculs : traitement d'air

<div class="onglets-fiches m-batiment" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## Confort et qualité d'air

**Formule du PMV (ISO 7730)** — à reconnaître et savoir légender plutôt qu'à calculer à la main :

$$
PMV = (0{,}303\, e^{-0{,}036 M} + 0{,}028)\,\{ M - W - 3{,}05\cdot10^{-3}[5733 - 6{,}99(M-W) - p_v] - 0{,}42[M - W - 58{,}15] - 1{,}7\cdot10^{-5} M (5867 - p_v) - 0{,}0014 M (34 - \theta_a) - 3{,}96\cdot10^{-8} f_{cl}[(\theta_{cl}+273)^4 - (\theta_r+273)^4] - f_{cl} h_c (\theta_{cl} - \theta_a) \}
$$

M = métabolisme (W), W = travail externe (W), Icl = résistance thermique des habits (m².K/W), fcl = fraction couverte par les habits, θcl = température de surface des habits, θa = température de l'air, θr = température radiante moyenne (°C), pv = pression partielle de vapeur (Pa), hc = coefficient convectif (W/(m².K)), va = vitesse d'air (m/s).

Le PPD se lit sur la courbe en fonction du PMV (minimum 5 % à PMV = 0). La formule ISO 7730, PPD = 100 − 95 × exp(−0,03353 PMV⁴ − 0,2179 PMV²), n'est pas sur les diapos : à connaître en bonus seulement.

**Débit d'air neuf réglementaire** : calculer le débit pour chaque règle applicable (par personne, par m², par local, par réglementation) et **retenir la valeur la plus élevée**.

$$
Q_{AN} = \max\left( n_{pers} \times q_{/pers}\;;\; S \times q_{/m^2}\;;\; q_{/local} \right)
$$

Valeurs repères (annexe France Air) : bureaux 25 m³/h/pers (Code du travail) ou 18 (RSDT) ; salle de réunion 30 ; restauration 30 ; atelier physique léger 45 ; autres ateliers 60.

**Taux de brassage** (applications exigeantes : hôpital, agroalimentaire, pharmacie, microélectronique) : nombre de fois par heure où le volume du local passe dans les filtres.

$$
Q_{air}\ [m^3/h] = \text{Taux de brassage}\ [vol/h] \times V_{local}\ [m^3]
$$

Repères : bloc opératoire (ISO 5) > 50 vol/h ; urgences/réa (ISO 7) 25 à 30 vol/h ; chambres (ISO 8) 15 à 20 vol/h ; flux laminaire 0,35 à 0,45 m/s ; surpression 15 Pa en hôpital.

## Charge maximale de fluide frigorigène

**Fluide A1 (R410A)**, EN 378 :

$$
M_{max} = QLMV_{fluide} \times V_{pièce}
$$

QLMV du R410A = 0,42 kg/m³. Le volume de la pièce inclut le faux plafond non étanche **et le débit VMC sur 1/4 d'heure**.

$$
V_{pièce} = S \times HSP + \frac{Q_{VMC}}{4}
$$

**Fluide A2L (R32)** :

$$
M_{max} = 2{,}5 \times LFL^{5/4} \times h_0 \times A^{1/2}
$$

LFL = limite inférieure d'inflammabilité (R32 : 0,307 kg/m³), h0 = hauteur de l'unité intérieure (m), A = surface du local (m²).

**Charge additionnelle** (manuel Daikin) : somme des longueurs de ligne liquide × facteur par diamètre, plus des forfaits A, B, C.

$$
R = \sum (L_i \times f_{\varnothing i}) + A + B + C
$$

Facteurs R410A : Ø22,2 → 0,37 ; Ø19,1 → 0,26 ; Ø15,9 → 0,18 ; Ø12,7 → 0,12 ; Ø9,5 → 0,059 ; Ø6,4 → 0,022 kg/m. R32 (VRV 5S) : Ø9,5 → 0,053 ; Ø6,4 → 0,020 kg/m.

**Charge totale = charge initiale de l'UE + R.** On la compare à Mmax.

## Unités intérieures

$$
P_{froid} \approx 70\ W/m^2 \times S_{plancher}
$$

100 W/m² si fort éclairage ou forte densité humaine (magasins). Sinon, bilan thermique.

$$
N_{UI} = \frac{P_{local}}{P_{unitaire}}
$$

Ex. : local de 6 kW → 3 unités de 2 000 W. Distance entre UI : 2 trames de façade (2 × 1,35 m ≈ 2,7 à 3 m).

**Températures de soufflage** :

- Froid, eau 7/12 °C : reprise 27 °C − 13 = **soufflage 12 à 14 °C** (écart d'environ 13 K).
- Chaud, eau 45/40 °C : reprise 20 °C + 15 à 20 = **35 à 40 °C**. Eau 65/55 °C : 40 à 45 °C.
- Régimes standards de sélection : froid eau 7/12 °C, air 27 °C / 19 °C humide ; chaud eau 45/40 °C, air 20 °C.

**Acoustique** :

$$
L_P = L_W - \text{Atténuation} \qquad (\text{Atténuation} \approx 9 \text{ à } 12\ dB(A))
$$

Repères : 3 dB ≈ 1 taille d'appareil ; 1 K de stratification ≈ 1 taille ; 20 à 30 Pa de pression disponible ≈ 1 taille ; perte de charge eau 10 à 70 kPa, cible 40 kPa. Si l'HR n'est pas donnée, prendre 50 % (27 °C/50 % ≈ 25 °C/55 % ≈ 23 °C/60 %). Il y a souvent 1 taille d'écart entre puissance sensible et puissance totale.

**Écart de soufflage maximal selon le diffuseur** : 8 K (grille simple déflexion, plafonnier basique), 10 à 12 K (grille double déflexion), jusqu'à 14 K (bon diffuseur plafonnier).

**Bilan énergétique et retour sur investissement** :

$$
P_{abs} = \frac{P_{froid}}{EER} \qquad \text{Économie} = \Delta P_{abs} \times h_{/an} \times \text{tarif} \qquad RSI = \frac{\Delta \text{Invest}}{\text{Économie annuelle}}
$$

## L'air humide

!!! info "Source"

    Ces formules viennent du mémo du podcast de révision « Objectif Partiel » (épisodes 2 à 6).

!!! formule "Dalton et gaz parfaits"

    $$
    P = P_{as} + P_v \qquad P_{as}\,V = m_{as}\,r_{as}\,T \qquad P_v\,V = m_v\,r_v\,T \qquad r = \frac{R}{M}
    $$

    $r_{as} = 287$ J/(kg·K) ($M = 29$ g/mol) ; $r_v = 462$ J/(kg·K) ($M = 18$ g/mol).

!!! formule "Humidité absolue"

    $$
    w = \frac{m_v}{m_{as}} = 0{,}622\,\frac{P_v}{P - P_v} \qquad [\text{kg eau / kg AS}]
    $$

!!! formule "Humidité relative et degré de saturation"

    $$
    HR = 100 \times \frac{P_v}{P_{sat}(T)} \qquad r_s = 100 \times \frac{w}{w_{sat}}
    $$

!!! formule "Pression de vapeur saturante (Cadiergues)"

    $$
    \log_{10} P_{sat} = \frac{7{,}625\,t}{241 + t} + 2{,}7877 \quad \text{(eau liquide, 0 à 100 °C, } P_{sat}\text{ en Pa, } t \text{ en °C)}
    $$

    $$
    \log_{10} P_{sat} = \frac{9{,}756\,t}{272{,}7 + t} + 2{,}7877 \quad \text{(glace, −100 à 0 °C)}
    $$

    À 20 °C : $\log_{10} P_{sat} \approx 3{,}37$, donc $P_{sat} \approx 2\,355$ Pa. Sur les diapos, le nom est écrit « Cardiergues » ; le nom habituel est Roger Cadiergues.

!!! formule "Enthalpie"

    $$
    h = 1{,}006\,T + w\,(2\,500 + 1{,}826\,T) \qquad [\text{kJ/kg AS}, T \text{ en °C}]
    $$

    Air sursaturé : on ajoute $4{,}18 \times \Delta w \times T$ avec $\Delta w = w - w_{sat}$.

!!! formule "Volume spécifique et débit d'air sec"

    $$
    v = 462 \times (0{,}622 + w)\,\frac{T}{P} \qquad \dot m = \frac{q_v}{v}
    $$

    $T$ en kelvins, $P$ en Pa, $v$ en m³/kg AS.

!!! formule "Température de rosée"

    $$
    P_v = P_{sat}(T_{rosée})
    $$

!!! formule "Pression et température en altitude"

    $$
    p = 101\,325 \times (1 - 2{,}25577 \cdot 10^{-5}\,z)^{5{,}2559} \qquad t = 15 - 0{,}00625\,z
    $$

!!! formule "Pente d'une évolution"

    $$
    \gamma = \frac{h_s - h_e}{w_s - w_e}
    $$

!!! formule "Bilans d'un local (air sec, eau, énergie)"

    $$
    \dot m_{sf} + \dot m_e + \dot m_i = 0
    $$

    $$
    \dot m_{sf}\,w_{sf} + \dot m_e\,w_L + \dot m_i\,w_i + \dot m_w + \dot m_{liq} = 0
    $$

    $$
    Q_{app} + Q_p + \sum \dot m\,h + \dot m_w\,h_w + \dot m_{liq}\,h_{liq} = 0
    $$

!!! formule "Droite de soufflage"

    $$
    \gamma = \frac{Q + \dot m_i\,(h_i - h_L) + \dot m_w\,h_w}{\dot m_i\,(w_i - w_L) + \dot m_w} \qquad \text{sans infiltration : } \gamma = \frac{Q + \dot m_w\,h_w}{\dot m_w}
    $$

    $h_w \approx 2\,550$ kJ/kg d'eau.

!!! formule "Facteur de chaleur sensible"

    $$
    FCS = \frac{Q}{Q + \dot m_w\,L} \qquad L = 2\,500 \text{ kJ/kg}
    $$

!!! formule "Débit de soufflage"

    $$
    \dot m_{sf} = \frac{Q + \dot m_w\,h_w + \dot m_i\,(h_i - h_L)}{h_L - h_{sf}} = \frac{\dot m_w + \dot m_i\,(w_i - w_L)}{w_L - w_{sf}}
    $$

!!! formule "Mélange de deux airs"

    $$
    w_m = \frac{\dot m_1 w_1 + \dot m_2 w_2}{\dot m_1 + \dot m_2} \qquad h_m = \frac{\dot m_1 h_1 + \dot m_2 h_2}{\dot m_1 + \dot m_2}
    $$

    Sur le diagramme (Thalès) : distance 1-m = distance 1-2 × $\dot m_2 / (\dot m_1 + \dot m_2)$.

!!! formule "Chauffage, refroidissement sec"

    $$
    Q = \dot m\,(h_s - h_e) \qquad w \text{ constant}
    $$

    Efficacité d'une batterie : $E = P / P_{max} = \max(\Delta T_1, \Delta T_2) / \Delta T_{max}$.

!!! formule "Batterie froide avec déshumidification"

    $$
    E = \frac{h_1 - h_2}{h_1 - h_s} = \frac{w_1 - w_2}{w_1 - w_s}
    $$

    $s$ = point de surface (saturé). Condensats : $\dot m\,(w_1 - w_2)$.

!!! formule "Humidification vapeur et adiabatique"

    $$
    w_2 = w_1 + \frac{\dot m_w}{\dot m} \qquad h_2 = h_1 + \frac{\dot m_w\,h_w}{\dot m} \qquad \text{adiabatique : } h \approx \text{constante}, \; E = \frac{w_1 - w_2}{w_1 - w_s}
    $$

!!! formule "Batterie chaude en hiver"

    $$
    Q_{bc} = \rho\,\dot V_{AN}\,c_p\,(T_s - T_{AN}) \qquad \text{avec mélange : } (T_s - T_m)
    $$

    Soufflage chaud : 40 à 60 °C en industrie, 30 à 45 °C en tertiaire. Écart de soufflage en été : ≤ 12 K plafonnier, &lt; 8 K mural, 5 à 7 K allège.

## CTA : ventilateur et Écoconception

$$
SFP = \frac{P_{abs}}{Q} \quad [W/(m^3/s)]
$$

$$
P_{abs} = \frac{Q_{extraction} \times \Delta P_{extraction}}{\eta_{vent,extraction}} + \frac{Q_{soufflage} \times \Delta P_{soufflage}}{\eta_{vent,soufflage}}
$$

SFP bas = bon. SFPint ne compte que les pertes de charge internes de la CTA.

$$
\eta_{s,min} = 6{,}2 \times \ln(P_M) + 42 \ (\%) \quad \text{si } P_M \le 30\ kW \qquad ; \qquad 63{,}1\ \% \text{ si } P_M > 30\ kW
$$

Exemple du cours (6 000 m³/h, filtre F9) : SFPint 145 (T15), 85 (T20), 48 (T25), tous sous 230. Avec un HEPA 14, la T15 n'est plus possible (débit limité à 5 500 m³/h).

**Comparer les tailles de CTA sur 10 ans** (choisir la moins chère en coût global, pas seulement à l'achat) :

$$
\text{Coût global}_{10\ ans} = \text{Invest} + P_{abs} \times h_{/an} \times 10 \times \text{tarif}
$$

## CTA : enveloppe

$$
U = \frac{P_{elec}}{20\ K \times S} \qquad K_b = \frac{\Delta T}{20} = \frac{T_{S,max} - T_{int}}{20}
$$

S = surface externe de l'enveloppe. Classes : T1 si U ≤ 0,5 W/(m².K) ; TB1 si 0,75 &lt; Kb &lt; 1.

## CTA : récupération de chaleur

**Énergie contenue dans l'air rejeté** :

$$
Q = m \times c_p \times \Delta T \qquad (\rho_{air} = 1{,}2\ kg/m^3 ;\ c_p = 1\ kJ/(kg.K))
$$

$$
Q = m \times \Delta h \quad (\text{avec l'humidité, en enthalpie})
$$

**Puissance d'une batterie (chaleur sensible)** :

$$
P\ [kW] = \frac{q_v\ [m^3/h] \times 1{,}2 \times 1 \times \Delta T}{3600}
$$

**Exemple du cours, 10 000 m³/h** : air extrait à 22 °C, air extérieur à 6 °C, soufflage à 26 °C.

- Énergie d'1 m³ rejeté : 1,2 × 1 × (22 − 6) = 19,2 kJ/m³ = 5,4 Wh/m³, soit environ 54 kWh perdus par heure.
- **Sans récupération**, batterie chaude de 6 à 26 °C : P = 10 000 × 1,2 × 20 / 3 600 ≈ **66 kW** (66 kWh par heure de fonctionnement).
- **Avec un récupérateur à 50 %** : l'air neuf gagne 50 % × (22 − 6) = 8 K et sort à 14 °C. La batterie chauffe de 14 à 26 °C : P = 10 000 × 1,2 × 12 / 3 600 = **40 kW**.
- Économie : 26 kWh par heure (≈ 39 %).
- Avec l'humidité, on compare les enthalpies : air extrait 22 °C/50 % HR = 43 kJ/kg ; extérieur 6 °C/90 % HR = 19 kJ/kg → Q = 1,2 × (43 − 19,1) = 28,7 kJ/m³ récupérables au maximum.

**Efficacité d'un récupérateur** (débits soufflé et repris identiques) :

$$
\varepsilon_{sensible} = \frac{\Delta T_1}{\Delta T_2} = \frac{T_{22} - T_{21}}{T_{11} - T_{21}}
$$

$$
\varepsilon_{enthalpique} = \frac{H_{22} - H_{21}}{H_{11} - H_{21}}
$$

Indice 1 = air extrait (11 entrée), indice 2 = air neuf (21 entrée, 22 sortie). Énergie récupérée plus forte si l'air extrait est chaud et humide et l'air extérieur froid.

## CTA : humidification

$$
\eta_{adiabatique} = \frac{x_B - x_A}{x_{sat} - x_A}
$$

(La diapo écrit (xA − xB)/(xA − xsat), ce qui revient au même.)

$$
Q_{eau\ ou\ vapeur} = \frac{q_v}{v''_A} \times (x_B - x_A)
$$

$$
P_{vapeur}\ [kW] = \frac{q_v}{v''_A \times 3600} \times (h_B - h_A) \qquad ; \qquad P_{adiabatique} = 0
$$

qv en m³/h, v″A = volume spécifique de l'air (m³/kg), x en kg d'eau/kg d'air sec, h en kJ/kg.

- **Adiabatique** (ruissellement ou pulvérisation) : l'eau s'évapore en prenant la chaleur de l'air, qui se refroidit à enthalpie constante. Il faut 2 batteries chaudes en hiver. Le ruissellement peut aussi servir de refroidisseur adiabatique sur l'air repris, avant le récupérateur.
- **Isotherme à vapeur** (générateur autonome à électrodes ou réseau vapeur centralisé) : température quasi constante, pas besoin de 2 batteries chaudes, mais consommation électrique.

**Distance d'absorption** (pulvérisation) :

$$
D\ [m] = V \times \left[ K_1 + K_2 \times \frac{100}{100 - \%HR} \right]
$$

K1 = 0,15 (temps d'atomisation), K2 = 0,18 (rendement), V = vitesse d'air (m/s), %HR après traitement. Exemple : V = 2 m/s, 60 % → D = 2 × (0,15 + 0,18 × 2,5) = **1,2 m**. Si le caisson est trop court : séparateur de gouttes.

## CTA : siphon de bac à condensats

$$
p_{statique} = p_{totale} - p_{dynamique} \qquad 1\ mmCE = 9{,}81\ Pa
$$

- **Dépression** (batterie avant ventilateur, côté aspiration) : H1 > p (mmCE) + 15 mm de sécurité ; H2 > p/2.
- **Surpression** (côté refoulement) : H3 > p ; H4 ≥ 0.

Exemple : ptot = 1 196 Pa, pdyn = 83 Pa → pstat = 1 113 Pa → 1 113 / 9,81 = 115 mm → **H1 = 130 mm**, H2 = 65 mm. Prendre la pression avec filtres encrassés ; mise à l'air libre à moins de 1 m de la sortie du siphon.

## Ventilation : induction et portée

$$
\text{Taux d'induction} = \frac{Q_{primaire} + Q_{secondaire}}{Q_{primaire}}
$$

Poutre active : taux entre 3 et 6. Induction élevée = meilleur mélange, meilleur confort.

**Portée** = distance entre l'UTD (diffuseur) et le point où la vitesse du jet tombe à la vitesse terminale Vt (souvent 0,25 m/s).

- H ≤ 3 m : Lt = distance du diffuseur à la paroi opposée, ou mi-distance entre 2 diffuseurs opposés.
- H > 3 m : on ajoute la différence entre la hauteur sous plafond et 3 m.

$$
L_t = L_h + L_v \quad \text{avec} \quad L_v \le \frac{L_h}{2}
$$

**Local profond** (profondeur &lt; 4 × H) — pénétration maximale du jet :

$$
X_{max} = 0{,}40\, K_1 \sqrt{A}\, H \ (\text{veine conique}) \qquad X_{max} = 0{,}24\, K_2\, H \ (\text{plate}) \qquad X_{max} = 1{,}50\, K_3^2\, H \ (\text{radiale})
$$

**Obstacle au plafond** — hauteur critique au-delà de laquelle la veine se décroche :

$$
f_C = X \times (0{,}08 - 0{,}005 \times \Delta t_0)
$$

**Effet Coanda sur la portée** (bouche murale à 0,2 m ≤ Y ≤ 0,7 m du plafond, ou plafonnier avec angle ≤ 45°) :

$$
X_{Coanda} = 2 \times X_{libre}
$$

## Ventilation : captage par bouche ou fente

Méthode : 1) choisir la vitesse de captage selon le procédé ; 2) avec la distance X source/capteur, calculer Q ; 3) dimensionner capteur, gaines et ventilateur.

| Dispersion du polluant | Exemples | Vitesse de captage |
| --- | --- | --- |
| Sans vitesse initiale, air calme | Évaporation de réservoirs, dégraissage | 0,25 – 0,5 m/s |
| Faible vitesse, air modérément calme | Soudage, **brasage à l'argent**, décapage | 0,5 – 1,0 m/s |
| Génération active, zone agitée | Remplissage de fûts, ensachage | 1,0 – 2,5 m/s |
| Grande vitesse initiale | Meulage, décapage à l'abrasif | 2,5 – 10 m/s |

**Bouches** (L/l &lt; 5) — A = L × l (m²), X en m, V en m/s, Q en m³/s :

| Configuration | Débit |
| --- | --- |
| Bouche isolée sans collerette | Q = (10 X² + A) × V |
| Bouche isolée avec collerette | Q = 0,75 × (10 X² + A) × V |
| Bouche sans collerette posée sur un plan | Q = 0,75 × (5 X² + A) × V |
| Bouche avec collerette posée sur un plan | Q = (5 X² + A) × V ; X grand : Q = 3,14 X² V |
| Hotte en dôme | 4 côtés ouverts : Q = 1,4 P H V ; 2 côtés : Q = (l + L) H V |

**Fentes** (formules valables pour X > 0,4 l) :

| Configuration | Débit |
| --- | --- |
| Fente isolée sans collerette | Q = 3,7 L X V |
| Fente isolée avec collerette | Q = 2,8 L X V |
| Fente sans collerette posée sur un plan | Q = 2,8 L X V |
| Fente avec collerette posée sur un plan | Q = 1,6 L X V |

Exemple (poste de brasage, V = 0,5 m/s, X = 0,2 m, fente L = 0,6 m avec collerette sur plan) : Q = 1,6 × 0,6 × 0,2 × 0,5 = 0,096 m³/s ≈ **346 m³/h**. Même X avec une bouche 0,3 × 0,1 m sans collerette sur plan : Q = 0,75 × (5 × 0,04 + 0,03) × 0,5 ≈ 0,086 m³/s ≈ 310 m³/h. Le débit croît avec X², d'où l'intérêt de rapprocher le capteur de la source.

## Formulaire récapitulatif

À relire juste avant l'épreuve : une ligne par formule, avec ses unités.

| Thème | Formule | Unités / repères |
| --- | --- | --- |
| Air neuf | Q = max(par personne ; par m² ; par local ; chaque règlement) | m³/h ; bureaux 25 m³/h/pers (CdT) |
| Brassage | Q = taux de brassage × V local | vol/h × m³ = m³/h |
| Charge fluide A1 | Mmax = QLMV × (S × HSP + Q VMC / 4) | R410A : QLMV 0,42 kg/m³ |
| Charge fluide A2L | Mmax = 2,5 × LFL^(5/4) × h0 × A^(1/2) | R32 : LFL 0,307 kg/m³ |
| Charge additionnelle | R = Σ (longueur × facteur Ø) + A + B + C | kg ; R410A Ø12,7 → 0,12 kg/m |
| Puissance rapide | P = 70 W/m² × S (100 W/m² commerces) | W |
| Acoustique | Lp = Lw − atténuation (9 à 12 dB) | dB(A) |
| Soufflage froid | Ts ≈ T reprise − 13 K (eau 7/12 °C) | 27 °C → 14 °C |
| Soufflage chaud | Ts ≈ T reprise + 15 à 20 K (eau 45/40 °C) | 20 °C → 35 à 40 °C |
| Énergie électrique | Pabs = P froid / EER | kW |
| Retour sur investissement | RSI = Δ invest / économie annuelle | ans |
| SFP | SFP = Pabs / Q | W/(m³/s) ; max 230 (UVSF) |
| Puissance ventilateurs | Pabs = Q × ΔP / η (extraction + soufflage) | m³/s × Pa = W |
| Rendement GMV mini | ηs = 6,2 × ln(PM) + 42 si PM ≤ 30 kW ; sinon 63,1 % | % |
| Transmittance enveloppe | U = P élec / (20 K × S) | W/(m².K) |
| Pont thermique | Kb = (Ts max − T int) / 20 | sans unité |
| Énergie air rejeté | Q = m × cp × ΔT ou m × Δh | 1,2 kg/m³ ; cp 1 kJ/(kg.K) |
| Efficacité récupérateur | ε = (T22 − T21) / (T11 − T21) | % ; enthalpique : avec H |
| Rendement humidificateur | η = (xB − xA) / (xsat − xA) | % |
| Débit d'eau humidificateur | Q = (qv / v″A) × (xB − xA) | kg/h |
| Puissance humidif. vapeur | P = qv / (v″A × 3600) × (hB − hA) | kW (adiabatique : 0) |
| Distance d'absorption | D = V × \[0,15 + 0,18 × 100 / (100 − %HR)\] | m |
| Siphon | H1 > p statique (mmCE) + 15 mm ; H2 > p/2 ; 1 mmCE = 9,81 Pa | mm |
| Induction | τ = (Q primaire + Q secondaire) / Q primaire | poutre active : 3 à 6 |
| Portée H > 3 m | Lt = Lh + Lv avec Lv ≤ Lh / 2 | m ; Vt ≈ 0,25 m/s |
| Local profond | Xmax = 0,40 K1 √A H (conique) ; 0,24 K2 H (plate) ; 1,50 K3² H (radiale) | m |
| Obstacle | fC = X × (0,08 − 0,005 × Δt0) | m |
| Captage bouche | Q = (10 X² + A) V, ×0,75 avec collerette ; sur plan (5 X² + A) V | m³/s |
| Captage fente | Q = 3,7 / 2,8 / 2,8 / 1,6 × L X V | m³/s ; X > 0,4 l |
| Hotte en dôme | Q = 1,4 P H V (4 côtés) ; (l + L) H V (2 côtés) | m³/s |

**Compléments au formulaire** :

| Thème | Formule | Unités / repères |
| --- | --- | --- |
| Puissance batterie | P = qv × 1,2 × 1 × ΔT / 3 600 | qv en m³/h → kW ; 10 000 m³/h, 6 → 26 °C = 66 kW |
| Coût global CTA | Invest + Pabs × heures/an × 10 ans × tarif | € |
| Effet Coanda | X Coanda = 2 × X libre | m |
| PMV / PPD | PMV = f(M, W, Icl, θa, θr, pv, va) ; PPD mini 5 % à PMV = 0 | ISO 7730 ; catégories I à IV |

**Conversions utiles** : 1 m³/s = 3 600 m³/h ; 1 kWh = 3 600 kJ ; 1 mmCE = 9,81 Pa ; 1 pouce = 25,4 mm.
