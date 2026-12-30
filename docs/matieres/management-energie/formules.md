---
matiere: management-energie
type: formules
description: "Les calculs du décret tertiaire : Crelat, Cabs avec la modulation USE, ajustement climatique par les degrés-jours, temps de retour, ECS, éclairage et conversions OPERAT."
ia: true
---

# Formules et calculs : décret tertiaire

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-file-document-edit-outline: Partiels blancs](partiels.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## 1. Objectif en valeur relative

!!! formule "Crelat"
    $$
    C_{relat,\,2030} = (1 - 0{,}40) \times C_{ref} \qquad C_{relat,\,2040} = (1 - 0{,}50) \times C_{ref} \qquad C_{relat,\,2050} = (1 - 0{,}60) \times C_{ref}
    $$

    - $C_{ref}$ : consommation d'énergie finale de l'année de référence (≥ 2010), **ajustée du climat**, en kWh/m²/an.
    - Le choix de l'année est libre : on prend en général l'année **la plus consommatrice** (après ajustement), car l'objectif est alors plus facile à atteindre.

Pour passer d'un ratio à une consommation maximale :

$$
C_{max}\ [\text{kWh/an}] = C_{objectif}\ [\text{kWh/m²/an}] \times S\ [\text{m²}]
$$

## 2. Objectif en valeur absolue

!!! formule "Cabs d'une sous-catégorie"
    $$
    C_{abs} = CVC + USE_{modulé}
    $$

    - **CVC** : lue dans le tableau de l'arrêté selon la **zone climatique** et l'**altitude**. Exemple : bureaux, zone H1a (Paris), altitude < 400 m → **57 kWh/m²/an**.
    - **USE étalon** des bureaux : **50** (bureaux standards), **60** (open space), **70** (flex office) kWh/m²/an.

!!! formule "Modulation de la composante USE (bureaux)"
    $$
    \begin{aligned}
    USE_{modulé} = USE_{étalon} \times \Big[\, & 0{,}05 + 0{,}95 \times \frac{T_{occ}}{T_{occ,\,étalon}} \times \frac{Surf_{étalon}}{Surf_{poste}} \times \frac{Nb_h}{DT_{étalon}} \\
    & + 0{,}28 \times \frac{Nb_h - DT_{étalon}}{DT_{étalon}} \,\Big]
    \end{aligned}
    $$

    | Indicateur | Bureaux standards | Open space | Flex office |
    |---|---|---|---|
    | $DT_{étalon}$ (h ouvrées/an) | 3 120 | 3 120 | 3 120 |
    | $Surf_{étalon}$ (m²/poste) | 18 | 15 | 15 |
    | $T_{occ,\,étalon}$ | 70 % | 70 % | 85 % |

    - $DT_{étalon}$ = 52 semaines × 5 jours × 12 h = 3 120 h.
    - $Surf_{poste} = \dfrac{\text{Surface de la zone}}{\text{Nombre de postes}}$ (SDP ou SUB).
    - $T_{occ} = \dfrac{\text{Occupation}}{\text{Capacité}}$ (postes occupés / postes, chambres louées / chambres…).
    - Le terme en 0,28 traduit l'effet des heures ouvrées sur la part CVC.

!!! formule "Cabs d'une EFA à plusieurs sous-catégories (prorata des surfaces)"
    $$
    C_{abs,\,EFA} = \frac{\sum_i C_{abs,\,i} \times S_i}{\sum_i S_i}
    $$

    La même formule donne le **Cabs fictif d'un patrimoine** en cas de mutualisation.

## 3. Ajustement climatique

!!! formule "Chauffage, quand sa consommation est connue (compteur ou facture)"
    $$
    ACef_{Chauf}(n) = \frac{Cef_{Chauf}(n)}{DJ_{Chauf}(T_{base},\,n)} \times \Big[ DJ_{Chauf}(T_{base},\,\text{moyen}) - DJ_{Chauf}(T_{base},\,n) \Big]
    $$

!!! formule "Refroidissement, quand sa consommation est connue"
    $$
    ACef_{Refroid}(n) = \frac{Cef_{Refroid}(n)}{DJ_{Refroid}(T_{base},\,n)} \times \Big[ DJ_{Refroid}(T_{base},\,\text{moyen}) - DJ_{Refroid}(T_{base},\,n) \Big]
    $$

!!! formule "Consommation ajustée"
    $$
    C_{ajustée}(n) = C_{brute}(n) + ACef(n)
    $$

    - $DJ(\text{moyen})$ : moyenne 2001-2020 de la station météo. Paris-Montsouris : **2 214** DJ chauffage (base 16) et **130** DJ refroidissement (base 24).
    - Année **plus froide** que la moyenne → $ACef < 0$ : on retire de la consommation. Année **plus douce** → $ACef > 0$ : on ajoute.
    - Si la consommation de chauffage n'est pas connue, OPERAT utilise la part CVC de la valeur absolue et la surface chauffée.

## 4. Conversions OPERAT

| Énergie | Coefficient vers kWh d'énergie finale |
|---|---|
| Réseau de chaleur | $1 \text{ kWh} \rightarrow 0{,}77 \text{ kWh}$ |
| Réseau de froid | $1 \text{ kWh} \rightarrow 0{,}25 \text{ kWh}$ (COP de 4) |

## 5. Temps de retour

!!! formule "Temps de retour brut d'une action"
    $$
    TRB = \frac{\text{Investissement}}{\text{Économies annuelles}}
    $$

!!! formule "Temps de retour pour la disproportion économique (méthode ADEME)"
    $$
    TRI = \frac{S}{G_e \times C_e} \quad \text{arrondi à l'entier supérieur}
    $$

    - $S$ = coût TTC avec isolation − coût TTC sans isolation − aides publiques (€).
    - $G_e$ : gain d'énergie finale annuel (kWh) ; $C_e$ : prix du kWh (€).
    - Seuils : **30 ans** (enveloppe), **15 ans** (équipements), **10 ans** (gestion active).

Exemple du cours : $S = 617\,198 - 407\,023 - 90\,928 = 119\,247$ € ; $TRI = \dfrac{119\,247}{399\,410{,}4 \times 0{,}0527} = 5{,}66$ → **6 ans**.

## 6. Calculs d'audit

!!! formule "Consommation d'un équipement électrique"
    $$
    E\ [\text{kWh/an}] = n \times P\ [\text{kW}] \times t\ [\text{h/an}]
    $$

    Le cours compte **53 semaines** par an dans l'exercice d'éclairage.

!!! formule "Consommation d'un ballon d'eau chaude"
    $$
    E\ [\text{kWh/an}] = \frac{c \times (\theta_{chaude} - \theta_{froide}) \times V \times n \times 365 \times \tau}{1\,000}
    $$

    - $c = 1{,}162$ Wh/(L·K) : chaleur massique de l'eau.
    - $V$ : volume du ballon (L) ; $n$ : nombre de ballons ; $\tau$ : taux de fonctionnement.

!!! formule "Taux d'occupation sur une période"
    $$
    T_{occ} = \frac{\text{Occupation sur la période}}{\text{Capacité} \times \text{nombre de jours}}
    $$

    Exemple du cours : hôtel de 80 chambres, 1 600 nuitées en juillet → $\dfrac{1\,600}{80 \times 31} = 64{,}52$ %.
