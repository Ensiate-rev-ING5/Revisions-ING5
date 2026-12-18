---
matiere: traitement-eaux-sols
type: resume
description: "Prétraitement physico-chimique, décantation (Stokes, Hazen), adoucissement, filtration sur filtre-presse, désorption thermique, fluidisation et phytoremédiation."
ia: true
---
# Traitement de l'eau et du sol

<div class="matiere-entete m-environnement" markdown>

<span class="picto">:material-water:</span>

<div markdown>

**Ce que couvre le cours**  
La première partie porte sur l'eau : prétraitement, décantation, adoucissement et filtration. La seconde porte sur les sols : désorption thermique, lit fluidisé et phytoremédiation. C'est un cours très orienté calcul : la plupart des séances se terminent par un exercice d'application.

</div>

</div>

<div class="onglets-fiches m-environnement" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Formules et calculs](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! info "D'où vient cette fiche"

    Elle est rédigée à partir de nos notes de cours de 2026-2027 (cours du 1/10, du 16/11, du 14/12 et du 16/12). Les calculs des notes ont été refaits : quand une valeur différait, la correction est signalée dans les [exercices](exercices.md).

## 1. Le prétraitement physico-chimique

On ne peut pas envoyer l'eau brute directement dans le décanteur : les phases physico-chimiques sont obligatoires avant. L'ensemble s'appelle le **prétraitement de l'eau**, ou traitement **physico-chimique**.

Décantation
:   Les particules sont plus lourdes que l'eau : elles tombent au fond.

Flottation
:   Les particules sont plus légères que l'eau : elles remontent à la surface (cas des graisses).

Floculation
:   On ajoute un réactif qui regroupe les petites particules en flocs plus gros, qui se séparent ensuite plus facilement. Dans nos notes, la floculation est décrite comme « l'ajout d'un acide pour faire flotter les graisses » : vérifie la définition exacte donnée par le prof.

### Les forces sur une particule

![Décanteur et forces sur une particule](../../assets/images/decanteur.svg){ .illustration }

Une particule dans l'eau subit trois forces : son **poids** $F_m$, la **poussée d'Archimède** $F_a$ et la **force de frottement** $F_v$. On note $F_T$ la résultante de $F_a$ et $F_v$ :

| Comparaison | Ce qui se passe |
| --- | --- |
| $F_T > F_m$ | Flottation |
| $F_T < F_m$ | Décantation |
| $F_T = F_m$ | La particule reste en suspension |

### Les concentrations en solide

| Endroit | Concentration en solide |
| --- | --- |
| Eau qui arrive dans le décanteur | 1,5 à 3 % |
| Boues extraites en bas du décanteur | 5 à 10 % |
| Boues sorties du filtre-presse (benne à boue) | 30 à 35 % |

## 2. La décantation

Pour calculer la vitesse de chute d'une particule, on regarde d'abord le **régime d'écoulement** avec le nombre de Reynolds de la particule :

$$
Re_s = \frac{V_s \times \rho_f \times d_s}{\mu_f}
$$

L'indice $s$ désigne le solide (la particule) et l'indice $f$ le fluide (le liquide).

| Régime | Écoulement dans une conduite | Particule qui décante |
| --- | --- | --- |
| Laminaire | $Re < 2\,000$ | $Re < 1$ |
| Transitoire | $2\,000 < Re < 4\,000$ | $1 < Re < 1\,000$ |
| Turbulent | $Re > 4\,000$ | $Re > 1\,000$ |

En décantation, on est en général en **régime laminaire**, et on utilise la **loi de Stokes** :

$$
V_s = \frac{g \times (\rho_s - \rho_L) \times d_s^2}{18 \times \mu_L}
$$

Si $\rho_s < \rho_L$, la vitesse est négative : la particule remonte, c'est de la flottation. Pense à vérifier ensuite que $Re_s < 1$ avec la vitesse trouvée.

### Dimensionner le décanteur : la vitesse de Hazen

Une particule qui entre en haut du décanteur doit avoir le temps d'atteindre le fond avant la sortie. Ce temps s'appelle le **temps de séjour**. On obtient la condition :

$$
V_s \ge V_{Hazen} = \frac{Q}{S} = \frac{\text{débit}}{\text{surface horizontale}}
$$

Ce qui compte, c'est donc la **surface** du décanteur, pas sa profondeur.

## 3. L'adoucissement

Un adoucisseur contient une **résine** qui capte le calcium (Ca²⁺) et le magnésium (Mg²⁺) de l'eau. Quand la résine est saturée, on la **régénère** en ajoutant du sel (Na⁺Cl⁻) : c'est pour cela qu'un adoucisseur a deux parties, la résine et le bac à sel.

La dureté de l'eau se mesure par le **titre hydrotimétrique** (TH), en degrés français (°F) :

$$
TH = \left([Ca^{2+}] + [Mg^{2+}]\right) \times 10^4 \qquad \text{(concentrations en mol/L)}
$$

Dans le cours, la valeur à respecter est de 10 à 15 °F. Exemple de la Vittel : 240 mg/L de calcium et 42 mg/L de magnésium donnent un TH de 77 °F, donc une eau très dure (calcul dans les [exercices](exercices.md)).

## 4. La filtration

![Droite t/V = aV + b](../../assets/images/filtration-tv.svg){ .illustration }

Dans un filtre (par exemple un **filtre-presse**), on pousse la suspension à travers un **support filtrant** avec une différence de pression $\Delta P$. Les particules s'accumulent et forment un **gâteau**, qui freine de plus en plus l'écoulement. Deux résistances entrent en jeu :

- $R_F$ (ou $R_S$) : la résistance du **support filtrant**, en m⁻¹ ;
- $R_G$ (ou $\alpha$) : la résistance spécifique du **gâteau**, en m/kg.

À pression constante, le temps de filtration $t$ et le volume de filtrat $V$ sont liés par :

$$
\frac{t}{V} = \underbrace{\frac{\mu \, R_G \, W}{2 \, \Delta P \, A^2}}_{a} \times V + \underbrace{\frac{\mu \, R_F}{\Delta P \, A}}_{b}
$$

avec $A$ la surface filtrante et $W$ la masse de gâteau (de solide sec) par m³ de filtrat, en kg/m³.

En pratique, on fait un essai sur un filtre pilote, on trace $t/V$ en fonction de $V$ et on lit la pente $a$ et l'ordonnée à l'origine $b$. On en déduit $R_G$ et $R_F$, puis on dimensionne le vrai filtre. D'après le cours, $R_G$ doit être grand devant $R_F$ : c'est le signe que le filtre est adapté à l'installation.

Un filtre fonctionne par **cycles** :

$$
t_c = t_F + t_L + N
$$

avec $t_F$ le temps de filtration, $t_L$ le temps de lavage et $N$ le temps de nettoyage. La production journalière est le volume filtré par cycle multiplié par le nombre de cycles dans une journée.

## 5. La dépollution des sols

### La désorption thermique

La **désorption** consiste à chauffer le sol pour faire passer les polluants en phase gazeuse et les extraire. Il ne faut pas la confondre avec l'**adsorption** (les polluants se fixent à la surface d'un solide) ni avec l'**absorption**.

- La température dépend du polluant : on regarde sa température de changement d'état, et on se place au-dessus.
- Elle est toujours supérieure à 100 °C. En France, on travaille vers 550 °C ; en Allemagne, environ 100 °C de plus.
- On chauffe par étapes, la première vers 250 °C.

### Le lit fluidisé

On fait passer de l'air de bas en haut à travers un lit de particules. Selon la vitesse de l'air $U_g$ :

- en dessous de la **vitesse minimale de fluidisation** $U_{mf}$, le lit reste fixe ;
- à partir de $U_{mf}$, le lit se fluidise et des bulles d'air se forment ;
- au-delà de la **vitesse terminale** $U_t$, les particules sont emportées par l'air.

On travaille donc entre $U_{mf}$ et $U_t$. On peut aussi s'en servir pour **trier** des particules : les plus légères montent en haut du lit, les plus lourdes restent en bas.

Tout le calcul passe par le **nombre d'Archimède** (sans unité), **à connaître par cœur** :

$$
Ar = \frac{\rho_g \, (\rho_p - \rho_g) \, d_p^3 \, g}{\mu_g^2}
$$

Les autres formules (Reynolds au seuil, porosité, perte de charge, Ergun) sont dans la [fiche formules](formules.md).

### La phytoremédiation

Des plantes (peupliers, graminées comme l'*Agrostis*) pompent l'eau du sol par leurs racines et accumulent une partie des polluants. La quantité extraite chaque année dépend de la transpiration des arbres, de la concentration du polluant dans l'eau du sol et d'un facteur de concentration propre au polluant. La pollution décroît de façon exponentielle : dans les exercices du cours, il faut 9 à 20 ans pour en éliminer 90 %.

## À retenir

- [x] Prétraitement physico-chimique obligatoire avant le décanteur. Solide : 1,5-3 % → 5-10 % → 30-35 %.
- [x] Stokes en régime laminaire ($Re < 1$), puis vérifier le Reynolds.
- [x] Décanteur : $V_s \ge Q/S$.
- [x] $TH = ([Ca^{2+}] + [Mg^{2+}]) \times 10^4$ en °F.
- [x] Filtration : $t/V = aV + b$, $a$ donne $R_G$, $b$ donne $R_F$, $t_c = t_F + t_L + N$.
- [x] Lit fluidisé : $Ar$ par cœur, puis $Re_{mf}$, $U_{mf}$, $U_t$.
- [x] Phytoremédiation : $U = FC \times T \times C$ et $M = M_0 e^{-kt}$.
