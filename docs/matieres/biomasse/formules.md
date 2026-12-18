---
matiere: biomasse
type: formules
description: "Changements de base (ar, sec, daf), passage massique-molaire, PCI, air stœchiométrique, gazéification, PMB et DCO, hydrogène."
ia: true
---

# Formules et calculs : biomasse-énergie

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

Notations : $w$ = humidité (fraction massique, base brute), $a$ = cendres (base brute), $a_{sec}$ = cendres sur sec. Indices : ar = brut, sec, daf = sec cendres exclues.

## 1. Changer de base

$$
x_{sec} = \frac{x_{ar}}{1 - w}
\qquad
x_{daf} = \frac{x_{ar}}{1 - w - a}
\qquad
x_{daf} = \frac{x_{sec}}{1 - a_{sec}}
$$

Et dans l'autre sens : $x_{ar} = x_{daf}\,(1 - w - a)$.

!!! tip "Méthode sûre"
    Raisonne sur **100 kg de biomasse brute** : $w$ kg d'eau, $a$ kg de cendres, et le reste ($100 - w - a$ kg) est la matière daf. Ça évite de se tromper de base.

## 2. Passer du massique au molaire

Pour 100 g, le nombre de moles de chaque élément est :

$$
n_i = \frac{x_i}{M_i} \qquad y_i = \frac{n_i}{\sum_j n_j}
$$

avec $M_C = 12$, $M_H = 1$, $M_O = 16$, $M_N = 14$, $M_S = 32$ g/mol.

On écrit souvent la formule ramenée à un carbone : $\mathrm{CH_xO_y}$ avec $x = n_H / n_C$ et $y = n_O / n_C$.

!!! warning "Piège"
    En molaire, l'**hydrogène** pèse lourd : un bois à 5,5 % de H en masse contient environ 44 % de H en moles.

## 3. Pouvoir calorifique

**PCI brut à partir du PCI daf** (eau vaporisée, non condensée) :

$$
PCI_{ar} = PCI_{daf}\,(1 - w - a) - L_v\, w
\qquad L_v \approx 2{,}25 \text{ MJ/kg}
$$

- L'humidité fait baisser le PCI deux fois : elle « dilue » le combustible et il faut l'évaporer.
- L'**oxygène** de la biomasse fait baisser le PCI : une partie du carbone et de l'hydrogène est déjà oxydée.
- PCS − PCI = chaleur de condensation de l'eau des fumées (eau d'humidité + eau formée par l'hydrogène).

**Énergie en tep** : $1 \text{ tep} = 41\,868 \text{ MJ}$.

## 4. Débit de combustible et stockage

$$
\dot m = \frac{P_{PCI}}{PCI_{ar}}
\qquad
\dot V = \frac{\dot m}{\rho_{vrac}}
\qquad
V_{stock} = \dot V \times \Delta t
$$

**Puissance pour sécher** (eau évaporée) : $P_{séchage} = \dot m\, w\, L_v$ (on peut ajouter l'échauffement de l'eau, $c_p \Delta T$, si l'énoncé le demande).

## 5. Air stœchiométrique

Pour un combustible $\mathrm{C H_x O_y}$ (par mole de carbone) :

$$
\mathrm{CH_xO_y} + \left(1 + \frac{x}{4} - \frac{y}{2}\right) \mathrm{O_2} \rightarrow \mathrm{CO_2} + \frac{x}{2}\,\mathrm{H_2O}
$$

- Moles d'air : $n_{air} = n_{O_2} / 0{,}21$.
- Masse d'air : $m_{air} = m_{O_2} / 0{,}232$ (fraction massique de O₂ dans l'air).
- Volume d'air : 22,4 L/mol aux conditions normales (0 °C, 1 atm).
- Pour le **charbon** (résidu carboné) ou les **matières volatiles**, on applique la même formule à **leur** composition.

## 6. Gazéification

| Réaction | ΔH (kJ/mol) |
|---|---|
| C + H₂O → CO + H₂ | +118,5 |
| C + CO₂ → 2 CO | +159,5 |
| C + O₂ → CO₂ | −393,5 |
| CO + H₂O → CO₂ + H₂ | −41,1 |
| CH₄ + H₂O → CO + 3 H₂ | +206 |
| CH₄ + CO₂ → 2 CO + 2 H₂ | +247 |

**Puissance thermique à fournir** : $P = \dot n \times \Delta H$ (avec $\dot n$ en mol/s, $\Delta H$ en kJ/mol, $P$ en kW).

**Bilan de l'hydrogène d'un méthane** : reformage + CO-shift donnent

$$
\mathrm{CH_4 + 2\,H_2O \rightarrow CO_2 + 4\,H_2}
$$

soit **4 H₂ par CH₄**.

## 7. Méthanisation : potentiel de méthane

**Potentiel stœchiométrique (PSM)**, très optimiste (tout est supposé biodégradable) :

$$
\mathrm{C_nH_aO_b} + \left(n - \frac{a}{4} - \frac{b}{2}\right)\mathrm{H_2O} \rightarrow \left(\frac{n}{2} - \frac{a}{8} + \frac{b}{4}\right)\mathrm{CO_2} + \left(\frac{n}{2} + \frac{a}{8} - \frac{b}{4}\right)\mathrm{CH_4}
$$

**Lien avec la DCO** :

$$
\mathrm{C_nH_aO_b} + \left(n + \frac{a}{4} - \frac{b}{2}\right)\mathrm{O_2} \rightarrow n\,\mathrm{CO_2} + \frac{a}{2}\,\mathrm{H_2O}
\qquad \Rightarrow \qquad
n_{CH_4} = \frac{n_{O_2}(DCO)}{2}
$$

Valeur à connaître : 1 kg de DCO = 31,25 mol d'O₂ → 15,6 mol de CH₄ → **0,35 Nm³ de CH₄ par kg de DCO** éliminée (maximum théorique).

!!! note "Rappel"
    La **lignine** n'est pas digérée sans prétraitement : le PSM la compte quand même, d'où la surestimation. Le test de laboratoire (PMB) reste la référence.

## 8. Hydrogène et pile à combustible

$$
n_{H_2} = \frac{E_{électrique}}{\Delta G} \qquad \Delta G = 237 \text{ kJ/mol}
\qquad
V = \frac{n R T}{P}
$$

avec $R = 8{,}314$ J/(mol·K), $T$ en K, $P$ en Pa. Rappel : 1 Wh = 3,6 kJ.

## 9. Énergie par hectare

$$
E_{élec} = \text{productivité (kg/ha/an)} \times PCI \times \eta
\qquad 1 \text{ kWh} = 3{,}6 \text{ MJ}
$$

Pour le photovoltaïque : $E = G \times S \times \eta \times (1 - \text{pertes})$, avec $S = 10\,000$ m² pour 1 ha.
