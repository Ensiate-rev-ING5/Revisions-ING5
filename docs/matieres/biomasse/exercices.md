---
matiere: biomasse
type: exercices
description: "Les 12 exercices du cours de biomasse-énergie, corrigés pas à pas : bases d'analyse, gazéification, potentiel français, énergie par hectare, choix de procédés."
ia: true
---

# Exercices corrigés : biomasse-énergie

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! abstract "Temps estimé pour tout faire : environ 5 h 30"
    Temps pour refaire chaque exercice **sans regarder la correction**, calculatrice en main. C'est une estimation : le premier passage prend souvent plus de temps, le deuxième beaucoup moins.

Cherche chaque question avant d'ouvrir la correction. Les exercices 1 à 7 sont des calculs, les exercices 8 à 12 sont des études de cas (choisir et justifier un procédé).

!!! info "Corrections rédigées par l'IA"
    Ces exercices n'ont pas été corrigés en cours. Les corrections ont été rédigées et recalculées pour le site. Les données « Phyllis » viennent de la base en ligne phyllis.nl. Si le prof donne une autre correction, c'est la sienne qui compte.

## Exercice 1 : analyses d'un bois

:material-timer-outline: Environ 45 min
{ .duree }

**Données**

- Analyse élémentaire daf (massique) : C 50 %, H 5,5 %, O 44,5 %.
- Matières volatiles daf : 60 % en masse.
- Humidité 35 %, cendres 5 % (base brute).
- PCI daf = 20 MJ/kg, $L_v$ = 2 250 kJ/kg.
- Après pyrolyse, le résidu carboné contient : C 75 %, H 2,5 %, O 22,5 %.

### (a) Analyse élémentaire molaire daf

!!! info "Données utiles"
    - Masses molaires : $M_C = 12$ g/mol, $M_H = 1$ g/mol, $M_O = 16$ g/mol
    - On raisonne sur 100 g de bois daf : $n_i = \dfrac{m_i}{M_i}$ et $y_i = \dfrac{n_i}{\sum n}$

??? success "Correction"
    Pour 100 g de bois daf, $n_i = m_i / M_i$ puis $y_i = n_i / \sum n$ :

    | Élément | Masse (g) | Moles |
    |---|---|---|
    | C | 50 | 50 / 12 = 4,167 |
    | H | 5,5 | 5,5 / 1 = 5,5 |
    | O | 44,5 | 44,5 / 16 = 2,781 |
    | **Total** | 100 | **12,448** |

    Fractions molaires : $y_C = 4{,}167 / 12{,}448$ = **33,5 %**, $y_H = 5{,}5 / 12{,}448$ = **44,2 %**, $y_O = 2{,}781 / 12{,}448$ = **22,3 %**.

    Formule ramenée à un carbone : $\mathrm{CH_{n_H/n_C}O_{n_O/n_C}}$ = $\mathrm{CH_{5,5/4,167}O_{2,781/4,167}}$ = $\mathrm{CH_{1,32}O_{0,67}}$.

### (b) Analyse élémentaire massique brute

!!! info "Données utiles"
    - Humidité $w = 0{,}35$ et cendres $a = 0{,}05$ (base brute)
    - Passage daf → brut : $x_{ar} = x_{daf} \times (1 - w - a)$
    - Analyse daf : C 50 %, H 5,5 %, O 44,5 %

??? success "Correction"
    Pour 100 kg brut : 35 kg d'eau, 5 kg de cendres, donc **60 kg de matière daf**.

    $$
    x_{ar} = x_{daf} \times (1 - w - a) = x_{daf} \times (1 - 0{,}35 - 0{,}05) = x_{daf} \times 0{,}60
    $$

    | | Humidité | Cendres | C | H | O |
    |---|---|---|---|---|---|
    | Calcul | | | 50 × 0,60 | 5,5 × 0,60 | 44,5 × 0,60 |
    | % brut | 35 | 5 | 30 | 3,3 | 26,7 |

    Le total fait bien 100 %. L'H et l'O de l'eau ne sont pas comptés dans H et O : ils sont dans « humidité ».

### (c) Chaleur récupérable sans condensation

!!! info "Données utiles"
    - $PCI_{daf} = 20$ MJ/kg ; $L_v = 2\,250$ kJ/kg $= 2{,}25$ MJ/kg
    - $w = 0{,}35$ ; $a = 0{,}05$ ; $PCI_{ar} = PCI_{daf}\,(1 - w - a) - L_v\,w$

??? success "Correction"
    Sans condensation, c'est le **PCI brut** :

    $$
    PCI_{ar} = PCI_{daf}\,(1 - w - a) - L_v\,w = 20 \times 0{,}60 - 2{,}25 \times 0{,}35 = 12 - 0{,}79 = 11{,}2 \text{ MJ/kg brut}
    $$

    On perd presque la moitié du PCI daf : 40 % de la masse n'est pas combustible, et il faut évaporer l'eau.

### (d) Composition molaire des matières volatiles daf

!!! note "Valeurs reprises de la question (a)"
    - Bois daf pour 100 g : C 50 g, H 5,5 g, O 44,5 g
    - Matières volatiles 60 % daf, donc résidu carboné 40 g ; résidu : C 75 %, H 2,5 %, O 22,5 %
    - $M_C = 12$, $M_H = 1$, $M_O = 16$ g/mol

??? success "Correction"
    Pour 100 g de bois daf : 60 g de matières volatiles et **40 g de résidu carboné**.

    Le résidu carboné contient ($m_i = x_i \times m_{résidu}$) : C = 0,75 × 40 = 30 g, H = 0,025 × 40 = 1 g, O = 0,225 × 40 = 9 g.

    Les matières volatiles, c'est **le bois moins le résidu** : $m_{i,MV} = m_{i,bois} - m_{i,résidu}$, puis $n_i = m_i / M_i$ :

    | Élément | Bois (g) | Résidu (g) | MV (g) | Moles MV |
    |---|---|---|---|---|
    | C | 50 | 30 | 20 | 1,667 |
    | H | 5,5 | 1 | 4,5 | 4,5 |
    | O | 44,5 | 9 | 35,5 | 2,219 |
    | **Total** | 100 | 40 | 60 | **8,385** |

    Fractions molaires des MV ($y_i = n_i / 8{,}385$) : **C 1,667 / 8,385 = 19,9 %, H 4,5 / 8,385 = 53,7 %, O 2,219 / 8,385 = 26,5 %**, soit $\mathrm{CH_{2,7}O_{1,33}}$.

    Les MV sont bien plus riches en O et H que le résidu : la pyrolyse « concentre » le carbone dans le résidu.

## Exercice 2 : chaudière biomasse de 20 MW au chêne

:material-timer-outline: Environ 1 h
{ .duree }

Une chaudière a besoin de **20 MW PCI** au maximum. Le combustible est du chêne (propriétés dans la base Phyllis). $L_v$ = 2 250 kJ/kg.

1. Débit volumique de chêne ?
2. Volume de stockage pour 2 semaines en continu ?
3. Puissance nécessaire pour sécher le bois entrant ?
4. Air stœchiométrique pour brûler le résidu carboné ?
5. Air stœchiométrique pour brûler les matières volatiles ?

**Données retenues** (base Phyllis, fiche n° 2148 « wood, oak », la plus complète pour le chêne) :

| Humidité | Cendres (sec) | Matières volatiles | Carbone fixe | PCI brut |
|---|---|---|---|---|
| 5,3 % | 0,32 % | 80,0 % | 14,4 % | 15,92 MJ/kg |

| C | H | O | N | S |
|---|---|---|---|---|
| 46,8 % | 5,25 % | 41,5 % | 0,77 % | 0,08 % |

Toutes les valeurs sont en % de la masse brute, sauf les cendres.

!!! warning "Hypothèse"
    Phyllis ne donne pas la masse volumique apparente. On prend **300 kg/m³** pour des plaquettes de chêne sèches (ordre de grandeur courant). Si l'énoncé ou le prof donne une autre fiche Phyllis ou une autre masse volumique, refais le calcul avec ses valeurs : la méthode ne change pas.

### 1. Débit volumique

!!! info "Données utiles"
    - $P = 20$ MW $= 20\,000$ kW ; $PCI_{ar} = 15{,}92$ MJ/kg $= 15\,920$ kJ/kg (Phyllis n° 2148)
    - Masse volumique vrac supposée : $\rho_{vrac} = 300$ kg/m³
    - $\dot m = \dfrac{P}{PCI_{ar}}$ et $\dot V = \dfrac{\dot m}{\rho_{vrac}}$ ; 1 h $= 3\,600$ s

??? success "Correction"
    $$
    \dot m = \frac{P}{PCI_{ar}} = \frac{20\,000 \text{ kW}}{15\,920 \text{ kJ/kg}} = 1{,}26 \text{ kg/s}
    $$

    $$
    \dot V = \frac{\dot m}{\rho_{vrac}} = \frac{1{,}26}{300} = 4{,}2 \times 10^{-3} \text{ m³/s} \approx 15 \text{ m³/h}
    $$

### 2. Stockage pour 2 semaines

!!! note "Valeurs reprises de la question 1"
    - $\dot m = 1{,}256$ kg/s ; $\rho_{vrac} = 300$ kg/m³
    - 2 semaines $= 14 \times 86\,400$ s

??? success "Correction"
    $$
    m = \dot m \times t = 1{,}256 \times 14 \times 86\,400 = 1{,}52 \times 10^{6} \text{ kg} \approx 1\,520 \text{ t}
    $$

    $$
    V = \frac{m}{\rho_{vrac}} = \frac{1{,}52 \times 10^{6}}{300} \approx 5\,100 \text{ m³}
    $$

    C'est un silo d'environ 17 m × 17 m × 17 m : le stockage pèse lourd dans une chaufferie biomasse.

### 3. Puissance pour sécher le bois

!!! note "Valeurs reprises de la question 1"
    - $\dot m = 1{,}256$ kg/s ; humidité $w = 0{,}053$ ; $L_v = 2\,250$ kJ/kg

??? success "Correction"
    $$
    P = \dot m \, w \, L_v = 1{,}256 \times 0{,}053 \times 2\,250 = 150 \text{ kW}
    $$

    Soit moins de 1 % de la puissance : ce chêne est déjà très sec. Avec du bois vert (40-50 % d'humidité), ce serait 15 fois plus.

### 4. Air pour le résidu carboné

!!! info "Données utiles"
    - $\dot m = 1{,}256$ kg/s (question 1) ; carbone fixe $x_{CF} = 0{,}1438$ de la masse brute
    - $M_C = 12$ g/mol ; $M_{O_2} = 32$ g/mol $= 0{,}032$ kg/mol
    - Air : 21 % d'O₂ en moles et 23,2 % en masse ; C + O₂ → CO₂

??? success "Correction"
    On assimile le résidu carboné au **carbone fixe**, pris comme du carbone pur :

    $$
    \dot n_C = \frac{\dot m \times x_{CF} \times 1\,000}{M_C} = \frac{1{,}256 \times 0{,}1438 \times 1\,000}{12} = 15{,}1 \text{ mol/s}
    $$

    C + O₂ → CO₂ : il faut 15,1 mol/s d'O₂, soit :

    $$
    \dot n_{air} = \frac{\dot n_{O_2}}{0{,}21} = \frac{15{,}1}{0{,}21} = 71{,}7 \text{ mol/s}
    $$

    $$
    \dot m_{air} = \frac{\dot n_{O_2} \times M_{O_2}}{0{,}232} = \frac{15{,}1 \times 0{,}032}{0{,}232} = 2{,}08 \text{ kg/s} \;(\approx 1{,}6 \text{ Nm³/s})
    $$

### 5. Air pour les matières volatiles

!!! info "Données utiles"
    - Composition pour 1 kg brut : C 468 g, H 52,5 g, O 415,1 g, S 0,8 g ; carbone fixe 143,8 g (question 4)
    - $M_C = 12$, $M_H = 1$, $M_O = 16$, $M_S = 32$, $M_{O_2} = 32$ g/mol
    - $\dot m = 1{,}256$ kg/s (question 1) ; 23,2 % d'O₂ en masse dans l'air

??? success "Correction"
    Matières volatiles = bois − carbone fixe. Pour 1 kg brut : C = 468 − 143,8 = 324,2 g ; H = 52,5 g ; O = 415,1 g ; S = 0,8 g.

    Besoin en O₂ : $n_{O_2} = n_C + \dfrac{n_H}{4} + n_S - \dfrac{n_O}{2}$ (l'oxygène déjà présent dans le combustible réduit le besoin).

    | Élément | Moles par kg brut | O₂ nécessaire (mol) |
    |---|---|---|
    | C → CO₂ | 324,2 / 12 = 27,02 | 27,02 |
    | H → H₂O | 52,5 / 1 = 52,5 | 52,5 / 4 = 13,13 |
    | S → SO₂ | 0,8 / 32 = 0,025 | 0,025 |
    | O déjà présent | 415,1 / 16 = 25,94 | − 25,94 / 2 = − 12,97 |
    | **Total** | | **27,2 mol O₂/kg** |

    $$
    \dot n_{O_2} = n_{O_2/kg} \times \dot m = 27{,}2 \times 1{,}256 = 34{,}2 \text{ mol/s}
    $$

    $$
    \dot m_{air} = \frac{\dot n_{O_2} \times M_{O_2}}{0{,}232} = \frac{34{,}2 \times 0{,}032}{0{,}232} = 4{,}71 \text{ kg/s} \;(\approx 3{,}6 \text{ Nm³/s})
    $$

    **Vérification** : air total = 2,08 + 4,71 = 6,8 kg/s, soit 6,8 / 1,256 = 5,4 kg d'air par kg de bois. C'est l'ordre de grandeur habituel pour le bois. Les matières volatiles demandent **plus des deux tiers** de l'air : c'est pour ça qu'on injecte de l'air secondaire au-dessus de la grille.

## Exercice 3 : gazéification de charbon de bois

:material-timer-outline: Environ 30 min
{ .duree }

On gazéifie **500 g/s** de charbon de bois, assimilé à du carbone pur.

### (a) Débit minimal de vapeur

!!! info "Données utiles"
    - $\dot m_C = 500$ g/s ; $M_C = 12$ g/mol ; $M_{H_2O} = 18$ g/mol
    - Réaction : C + H₂O → CO + H₂

??? success "Correction"
    $$
    \dot n_C = \frac{\dot m_C}{M_C} = \frac{500}{12} = 41{,}67 \text{ mol/s}
    $$

    Avec C + H₂O → CO + H₂, il faut 1 mol d'eau par mol de C :

    $$
    \dot m_{H_2O} = \dot n_{H_2O} \times M_{H_2O} = 41{,}67 \times 18 = 750 \text{ g/s}
    $$

### (b) Puissance thermique nécessaire

!!! info "Données utiles"
    - $\dot n_C = 41{,}67$ mol/s (question a)
    - Enthalpie de la réaction C + H₂O → CO + H₂ : $\Delta H_r = +118{,}5$ kJ/mol
    - Combustion du carbone C + O₂ → CO₂ : $\Delta H = -393{,}5$ kJ/mol

??? success "Correction"
    $$
    P = \dot n_C \times \Delta H_r = 41{,}67 \times 118{,}5 = 4\,938 \text{ kW} \approx 4{,}9 \text{ MW}
    $$

    La réaction est endothermique. En pratique, on brûle une partie du charbon : il en faudrait $n = P / \Delta H_{combustion} = 4\,938 / 393{,}5 = 12{,}5$ mol/s, soit $12{,}5 \times 12 = 150$ g/s de plus.

### (c) Composition et débit du syngaz

!!! note "Valeurs reprises des questions a et b"
    - $\dot n_{CO} = \dot n_{H_2} = 41{,}67$ mol/s ; $\dot m_{H_2O} = 750$ g/s
    - $M_{CO} = 28$ g/mol, $M_{H_2} = 2$ g/mol ; volume molaire $V_m = 22{,}4$ L/mol (conditions normales)

??? success "Correction"
    On obtient 41,67 mol/s de CO et 41,67 mol/s de H₂ :

    - composition : **50 % CO, 50 % H₂** (en moles) ;
    - débit molaire : $\dot n = \dot n_{CO} + \dot n_{H_2} = 41{,}67 + 41{,}67 = 83{,}3$ mol/s ;
    - débit massique : $\dot m = \dot n_{CO} M_{CO} + \dot n_{H_2} M_{H_2}$ = 41,67 × (28 + 2) = **1 250 g/s** (= 500 + 750, la masse se conserve) ;
    - débit volumique : $\dot V = \dot n \times V_m$ = 83,3 × 22,4 L = **1,87 Nm³/s**.

## Exercice 4 : son de riz

:material-timer-outline: Environ 35 min
{ .duree }

Humidité 7 %. Analyse (extrait) : cendres 4,00 % sur sec ; MV 76,20 % sec / 79,38 % daf ; CF 19,80 % sec / 20,63 % daf ; C 47,40 % sec / 49,38 % daf ; H 6,04 % daf ; O 43,13 % daf ; N 1,46 % daf ; S 0,05 % daf. Biochimie (sur sec) : cellulose 48,4 %, hémicellulose 34,6 %, lignine 17,0 %.

### (a) Carbone en fraction massique daf

!!! info "Données utiles"
    - Cendres sur sec $a_{sec} = 0{,}04$ ; $x_{daf} = \dfrac{x_{sec}}{1 - a_{sec}}$

??? success "Correction"
    On le lit dans le tableau : **49,38 %**. Vérification : $x_{daf} = x_{sec} / (1 - a_{sec})$ = 47,40 / (1 − 0,04) = 49,38 %.

### (b) Carbone en fraction molaire daf

!!! info "Données utiles"
    - $M_C = 12$, $M_H = 1$, $M_O = 16$, $M_N = 14$, $M_S = 32$ g/mol
    - Analyse daf : C 49,38 %, H 6,04 %, O 43,13 %, N 1,46 %, S 0,05 %

??? success "Correction"
    Pour 100 g daf, $n_i = m_i / M_i$ :

    | Élément | % masse daf | Moles pour 100 g |
    |---|---|---|
    | C | 49,38 | 4,115 |
    | H | 6,04 | 6,04 |
    | O | 43,13 | 2,696 |
    | N | 1,46 | 0,104 |
    | S | 0,05 | 0,002 |
    | **Total** | | **12,957** |

    $$
    y_C = \frac{n_C}{\sum n_i} = \frac{4{,}115}{12{,}957} = 31{,}8 \%
    $$

### (c) Carbone en fraction massique brute

!!! info "Données utiles"
    - $x_{C,sec} = 47{,}40$ % ; humidité $w = 0{,}07$ ; $x_{ar} = x_{sec} \times (1 - w)$

??? success "Correction"
    $$
    x_{C,ar} = x_{C,sec} \times (1 - w) = 47{,}40 \times 0{,}93 = 44{,}1 \%
    $$

### (d) Effet de l'oxygène sur le PCI

??? success "Correction"
    Plus la biomasse contient d'oxygène, plus son **PCI est faible**. Une partie du carbone et de l'hydrogène est déjà liée à l'oxygène, donc déjà partiellement oxydée : elle ne libérera plus d'énergie en brûlant. C'est pour ça que la biomasse (O ≈ 40 %) a un PCI daf autour de 17-20 MJ/kg, contre plus de 40 MJ/kg pour le gazole.

### (e) Lien entre lignine et carbone fixe

??? success "Correction"
    Pendant la pyrolyse, la cellulose et l'hémicellulose se transforment presque entièrement en gaz. La lignine se dégrade mal : **c'est elle qui forme l'essentiel du résidu carboné**, donc du carbone fixe. Ici, 17 % de lignine pour 20,6 % de carbone fixe daf : les ordres de grandeur sont cohérents.

### (f) Ce combustible convient-il à la gazéification ?

??? success "Éléments de réponse"
    **Plutôt oui** :

    - humidité faible (7 %) : pas de séchage lourd ;
    - beaucoup de matières volatiles (79 % daf) : il se convertit facilement en gaz ;
    - PCI correct (16,7 MJ/kg sec).

    **Points de vigilance** :

    - son de riz : fines particules, donc plutôt un **lit fluidisé** qu'une grille fixe (où les fines colmatent le lit) ;
    - beaucoup de MV, donc des **goudrons** à traiter ;
    - 4 % de cendres et 1,5 % d'azote (NH₃, NOx) ;
    - c'est aussi un aliment pour animaux : concurrence d'usage à vérifier.

## Exercice 5 : la forêt française peut-elle couvrir nos besoins ?

:material-timer-outline: Environ 20 min
{ .duree }

**Données** : besoins 134 Mtep/an. France 644 000 km², 31 % de forêt, 100 arbres/ha, 3 m³ par arbre en 30 ans. Bois sur pied : 1 200 kg/m³, humidité 80 %, cendres négligées. PCI daf = 18 000 kJ/kg. 1 tep = 41 868 MJ.

!!! info "Données utiles"
    - 1 km² $= 100$ ha ; 1 tep $= 41\,868$ MJ ; 1 Mtep $= 10^6$ tep
    - $L_v = 2{,}25$ MJ/kg ; $PCI_{ar} = PCI_{daf}\,(1 - w) - L_v\,w$ (cendres négligées)

??? success "Correction"
    **Surface de forêt** : $S_{forêt} = S_{France} \times 0{,}31$ = 644 000 × 0,31 = 199 640 km² = 19,96 millions d'ha.

    **Production annuelle durable** (on ne prélève que ce qui pousse) :

    $$
    V = \frac{S_{forêt} \times N_{arbres/ha} \times V_{arbre}}{30 \text{ ans}} = \frac{19{,}96 \times 10^6 \times 100 \times 3}{30} = 2{,}0 \times 10^8 \text{ m³/an}
    $$

    **Masse brute** : $m = V \times \rho$ = 2,0 × 10⁸ × 1 200 = 2,4 × 10¹¹ kg/an.

    **PCI brut** (humidité 80 %, cendres nulles) :

    $$
    PCI_{ar} = PCI_{daf}\,(1 - w) - L_v\,w = 18 \times 0{,}20 - 2{,}25 \times 0{,}80 = 3{,}6 - 1{,}8 = 1{,}8 \text{ MJ/kg}
    $$

    **Énergie** : $E = m \times PCI_{ar}$ = 2,4 × 10¹¹ × 1,8 = 4,3 × 10¹¹ MJ, soit 4,3 × 10¹¹ / 41 868 = **10,3 Mtep**. Part des besoins : 10,3 / 134 = **7,7 %**.

    Si on séchait le bois gratuitement (au soleil), on pourrait compter le PCI sec : 20,6 Mtep, soit 15 %.

    **Conclusion** : même en brûlant toute la croissance de la forêt française, on couvre **moins de 10 à 15 %** des besoins. C'est la limite de disponibilité vue en cours. Et la forêt sert aussi au bois d'œuvre, au papier, à la biodiversité.

## Exercice 6 : électricité produite par hectare

:material-timer-outline: Environ 25 min
{ .duree }

Rayonnement solaire : 1 200 kWh/m²/an. 1 ha = 10 000 m², 1 kWh = 3,6 MJ.

!!! info "Données utiles"
    - 1 q (quintal) $= 100$ kg ; 1 t $= 1\,000$ kg ; 1 kWh $= 3{,}6$ MJ
    - PCI utilisés : huile de colza 37 MJ/kg ; miscanthus 18 MJ/kg sec (hypothèse) ; algues 20 MJ/kg sec ; éthanol 29 MJ/kg
    - Algues à 85 % d'eau : masse sèche $= m \times 0{,}15$

??? success "Correction"
    Formules : photovoltaïque $E = G \times S \times \eta \times (1 - \text{pertes})$ ; cultures $E = m \times PCI \times \eta / 3{,}6$ (en MJ → kWh).

    | Filière | Calcul | kWhₑ/ha/an |
    |---|---|---|
    | **Photovoltaïque** (5 %, 20 % de pertes) | 1 200 × 10 000 × 0,05 × 0,80 | **480 000** |
    | **Colza** (34,2 q/ha, 37 % d'huile, moteur 40 %) | 3 420 × 0,37 × 37 × 0,40 / 3,6 | **5 200** |
    | **Miscanthus** (15 t sec/ha, turbine vapeur 30 %) | 15 000 × 18 × 0,30 / 3,6 | **22 500** |
    | **Algues** (100 t/ha à 85 % d'eau, pile 40 %) | 100 000 × 0,15 × 20 × 0,40 / 3,6 | **33 300** |
    | **Éthanol de canne** (35 t/ha, moteur 35 %) | 35 000 × 29 × 0,35 / 3,6 | **98 700** |

    Pour le miscanthus, l'énoncé ne donne pas de PCI : j'ai pris 18 MJ/kg sec, une valeur classique pour la biomasse lignocellulosique.

    **Conclusion** : même avec un rendement de 5 %, le photovoltaïque produit **5 à 90 fois plus** que les cultures énergétiques. Le cours le dit : cultiver de la biomasse pour faire de l'électricité est peu efficace. Il vaut mieux valoriser des déchets, en cogénération.

## Exercice 7 : un vélo à hydrogène nourri au marc de pomme

:material-timer-outline: Environ 40 min
{ .duree }

Autonomie de 145 km = **780 Wh** stockés en H₂ à 300 bar. Chaîne : pulpe de pomme → méthanisation → CH₄ → reformage + CO-shift → H₂. ΔG de la pile = 237 kJ/mol. Données de la pulpe : Phyllis n° 2292.

!!! info "Données utiles"
    - 1 Wh $= 3{,}6$ kJ ; $\Delta G = 237$ kJ/mol H₂ ; $M_{H_2} = 2$ g/mol ; $M_{CH_4} = 16$ g/mol
    - Gaz parfait : $R = 8{,}314$ J/(mol·K) ; $T = 15$ °C $= 288{,}15$ K ; $P = 300$ bar $= 300 \times 10^5$ Pa ; $V_m = 22{,}4$ NL/mol
    - Reformage + CO-shift : CH₄ + 2 H₂O → CO₂ + 4 H₂
    - Potentiel stœchiométrique de méthane (Buswell) pour $\mathrm{C_nH_aO_b}$ : $n_{CH_4} = \dfrac{n}{2} + \dfrac{a}{8} - \dfrac{b}{4}$

??? success "Correction : besoin en hydrogène"
    **Hydrogène** :

    $$
    E = E_{Wh} \times 3{,}6 = 780 \times 3{,}6 = 2\,808 \text{ kJ}
    $$

    $$
    n_{H_2} = \frac{E}{\Delta G} = \frac{2\,808}{237} = 11{,}85 \text{ mol} \approx 23{,}9 \text{ g}
    $$

    **Volume à 300 bar et 15 °C** (gaz parfait) :

    $$
    V = \frac{n\,R\,T}{P} = \frac{11{,}85 \times 8{,}314 \times 288{,}15}{300 \times 10^5} = 9{,}5 \times 10^{-4} \text{ m³} \approx 0{,}95 \text{ L}
    $$

    **Méthane nécessaire** : CH₄ + 2 H₂O → CO₂ + 4 H₂, donc

    $$
    n_{CH_4} = \frac{n_{H_2}}{4} = \frac{11{,}85}{4} = 2{,}96 \text{ mol} \approx 47 \text{ g} \approx 66 \text{ NL}
    $$

??? success "Correction : masse de pulpe"
    **Données Phyllis n° 2292 (pulpe de pomme)** : humidité 5,7 %, cendres 2,64 % (brut). Analyse daf : C 50,99 %, H 8,67 %, O 39,99 %, N 1,00 %.

    Pour 100 g daf ($n_i = m_i / M_i$) : n = 50,99 / 12 = 4,249 ; a = 8,67 ; b = 39,99 / 16 = 2,499 (formule $\mathrm{CH_{2,04}O_{0,59}}$).

    **Méthane stœchiométrique (PSM)** :

    $$
    n_{CH_4} = \frac{n}{2} + \frac{a}{8} - \frac{b}{4} = 2{,}125 + 1{,}084 - 0{,}625 = 2{,}58 \text{ mol pour 100 g daf}
    $$

    **Pulpe nécessaire** :

    $$
    m_{daf} = \frac{n_{CH_4,besoin}}{PSM} \times 100 = \frac{2{,}96}{2{,}58} \times 100 = 115 \text{ g}
    $$

    $$
    m_{brut} = \frac{m_{daf}}{1 - w - a} = \frac{115}{1 - 0{,}057 - 0{,}0264} = 125 \text{ g}
    $$

    Il faut au minimum **environ 125 g de pulpe** pour 145 km. C'est un minimum théorique : le PSM suppose que tout est digéré, et on a pris des rendements de 100 % pour la méthanisation, le reformage et la pile. En réalité, il en faudrait plusieurs fois plus.

## Exercice 8 : un carburant pour chaque biomasse

:material-timer-outline: Environ 15 min
{ .duree }

Trouver au moins un procédé pour faire un carburant automobile, et estimer le rendement.

??? success "Éléments de réponse"
    | Biomasse | Type | Procédé proposé | Carburant | Ordre de grandeur |
    |---|---|---|---|---|
    | Drêches de brasserie | Humide, digestible (protéines, fibres) | Méthanisation + épuration | bioGNV (biométhane) | ~100 Nm³ de CH₄ par tonne brute |
    | Fumier de bovin frais | Très humide, peu méthanogène seul | Méthanisation (en co-digestion) | bioGNV | ~20-30 Nm³ de CH₄ par tonne |
    | Biodéchets ménagers | Humide, digestible | Méthanisation | bioGNV | ~80-100 Nm³ de CH₄ par tonne |
    | Miscanthus | Lignocellulosique sec | Gazéification + Fischer-Tropsch (BtL), ou éthanol cellulosique | Gazole FT, éthanol | ~0,15 t de carburant par t sèche (BtL) |
    | Chêne des Pyrénées | Bois sec, riche en lignine | Gazéification + Fischer-Tropsch, ou gazéification + CO-shift → H₂ | Gazole FT, H₂ | ~40-50 % de l'énergie du bois |

    Les rendements sont des **ordres de grandeur** de la littérature, pas des valeurs du cours. La logique attendue : **humide et digestible → méthanisation**, **sec et lignocellulosique → voie thermique**.

## Exercice 9 : boues de papeterie

:material-timer-outline: Environ 15 min
{ .duree }

1 500 kg de boues sèches par an. On veut un **combustible facile à utiliser**. Analyse : humidité 63,3 %, cendres 40,8 % sur sec, PCI 1,35 MJ/kg brut et 7,9 MJ/kg sec, chlore 630 mg/kg sec.

!!! info "Données utiles"
    - 1 GJ $= 1\,000$ MJ ; 1 MWh $= 3\,600$ MJ ; $E = m_{sec} \times PCI_{sec}$

??? success "Éléments de réponse"
    **Ce que dit l'analyse**

    - Très humide (63 %) et très chargée en cendres (41 % du sec) : PCI brut de 1,35 MJ/kg seulement. Brûlée telle quelle, elle produit à peine de quoi s'évaporer.
    - Chlore : risque de corrosion et de dioxines à la combustion.
    - Le gisement est **minuscule** : 1,5 t sèche/an, soit $E = m_{sec} \times PCI_{sec}$ = 1 500 × 7,9 ≈ 12 GJ (12 000 / 3 600 ≈ 3,3 MWh). Pas d'installation dédiée possible.

    **Procédés possibles**

    1. **Déshydratation mécanique + séchage, puis granulés ou briquettes** : combustible solide stockable, facile à doser. Inconvénients : séchage énergivore, beaucoup de cendres.
    2. **Co-combustion** dans la chaudière de la papeterie (avec ses écorces ou ses déchets de bois) : la solution la plus réaliste vu la quantité. Il faut un traitement des fumées adapté au chlore.
    3. **Méthanisation** : possible sur la fraction de cellulose, mais faible potentiel, beaucoup de minéraux. À envisager en co-digestion avec les effluents de l'usine.
    4. **Torréfaction** : améliore le combustible, mais procédé trop lourd pour 1,5 t/an.

## Exercice 10 : coques de cacao

:material-timer-outline: Environ 15 min
{ .duree }

1 000 à 1 500 t de coques par an. On veut produire de l'**électricité**. Analyse sèche : cendres 8,25 %, MV 68 %, CF 23,8 %, N 3 %, PCI 17,9 MJ/kg sec.

!!! info "Données utiles"
    - 1 MJ/kg $= 1$ GJ/t ; 1 GWh $= 3\,600$ GJ ; on prend le milieu de la fourchette, 1 250 t/an, et 8 000 h de fonctionnement par an

??? success "Éléments de réponse"
    **Ordre de grandeur** : $E = m \times PCI$ = 1 250 t × 17,9 GJ/t ≈ 22 400 GJ/an ≈ 6,2 GWh/an. Puissance $P = E / t$ = 6 200 MWh / 8 000 h ≈ **0,8 MW de combustible**.

    **Procédés possibles**

    1. **Gazéification (grille fixe co-courant) + moteur à gaz** : bien adapté entre 0,1 et quelques MW. Rendement électrique de l'ordre de 20-25 %, soit $P_e = \eta_e \times P$ ≈ 0,2 à 0,25 × 800 kW ≈ **150-200 kWₑ**. Il faut nettoyer le syngaz (goudrons).
    2. **Combustion + cycle vapeur ou ORC**, en **cogénération** : la chaleur sert à la torréfaction des fèves, sur place. Solution robuste, mais une turbine à vapeur est peu efficace à cette taille.
    3. **Méthanisation** : peu adaptée, la biomasse est sèche et ligneuse.

    **Points de vigilance** : beaucoup de cendres (8 %), riches en potassium (risque de mâchefers et d'encrassement) ; 3 % d'azote (NOx) ; stock saisonnier selon les arrivages de fèves.

    **Justification attendue** : petite puissance + chaleur utile sur place = cogénération.

## Exercice 11 : marc de café d'une ville

:material-timer-outline: Environ 15 min
{ .duree }

100 t de marc par an. Humidité 60 %, PCI brut 2,76 MJ/kg, PCI sec 10,6 MJ/kg, cendres très faibles.

!!! info "Données utiles"
    - 1 MJ/kg $= 1$ GJ/t ; 1 MWh $= 3{,}6$ GJ ; 1 an $= 8\,760$ h

??? success "Éléments de réponse"
    **Ordre de grandeur** : $E = m \times PCI_{ar}$ = 100 t × 2,76 GJ/t ≈ 276 GJ ≈ 276 / 3,6 = **77 MWh/an** brut. C'est peu : $P = E / 8\,760$ h ≈ 9 kW en continu.

    **Procédés possibles**

    1. **Méthanisation** (en co-digestion avec les biodéchets de la ville) : le marc est humide et digestible, on garde le digestat comme engrais. Pas besoin de sécher. C'est la solution la plus logique.
    2. **Séchage puis bûches ou granulés de marc** : combustible de chauffage domestique. Mais le séchage consomme une bonne partie de l'énergie.
    3. **Extraction de l'huile** (10-15 % du marc sec) → **biodiesel** par transestérification, le reste en combustible ou en méthanisation.

    **Inconvénients communs** : collecte dispersée (cafés, entreprises), produit qui fermente vite, petite quantité.

## Exercice 12 : effluents d'huilerie d'olive

:material-timer-outline: Environ 15 min
{ .duree }

DCO de 50 000 à 100 000 mg/L, pH 4 à 6, riches en **polyphénols** (inhibent les microbes). Après séchage : cendres 15,7 %, MV 84 % sec, soufre 1,26 %, PCS 19,7 MJ/kg sec.

!!! info "Données utiles"
    - Potentiel maximal : 0,35 Nm³ de CH₄ par kg de DCO éliminée
    - 1 mg/L $= 1$ g/m³, donc 50 000 mg/L $= 50$ kg DCO/m³

??? success "Éléments de réponse"
    **Potentiel en méthane** avec la DCO (maximum théorique, 0,35 Nm³ de CH₄ par kg de DCO) :

    $$
    V_{CH_4} = 0{,}35 \times DCO
    $$

    $$
    0{,}35 \times (50 \text{ à } 100 \text{ kg DCO/m³}) \;\Rightarrow\; 17{,}5 \text{ à } 35 \text{ Nm³ CH₄ par m³ d'effluent}
    $$

    **Procédés possibles**

    1. **Méthanisation** : la voie logique pour un effluent liquide très chargé. Mais les polyphénols et l'acidité inhibent les bactéries. Il faut diluer, corriger le pH, faire de la **co-digestion** (avec du fumier ou des boues) et suivre le **FOS/TAC**. On obtient du biogaz (chaleur, électricité en cogénération) et on dépollue l'effluent.
    2. **Évaporation / séchage puis combustion** : le résidu sec a un bon PCS (~19,7 MJ/kg sec), mais il faut évaporer beaucoup d'eau (à faire au soleil, en saison). Soufre élevé (1,3 %) : SO₂ à traiter. 16 % de cendres.
    3. **Liquéfaction hydrothermale** : adaptée aux biomasses humides, pas de séchage. Procédé encore lourd et coûteux.

    **Justification attendue** : on doit **à la fois** dépolluer et produire de l'énergie. La méthanisation fait les deux, à condition de gérer les inhibiteurs. Le soufre donnera de l'H₂S dans le biogaz : il faut le laver.
