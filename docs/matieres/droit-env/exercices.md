---
matiere: droit-env
type: exercices
description: "Les épreuves du cours corrigées : diagnostics réglementaires A à D, bilan carbone guidé, décret tertiaire, quiz et « Quel texte s'applique ? »."
ia: true
---

# Exercices corrigés : droit de l'environnement

<div class="onglets-fiches m-environnement" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Repères, chiffres et sigles](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

!!! abstract "Temps estimé pour tout faire : environ 3 h 30"
    Temps pour refaire chaque exercice **sans regarder la correction**, calculatrice en main. C'est une estimation : le premier passage prend souvent plus de temps, le deuxième beaucoup moins.

Les exercices reprennent les épreuves et les jeux du support de cours, avec des cas **fictifs**. Les corrections ont été rédigées pour le site (le corrigé officiel était un document séparé) : compare avec ce qui a été dit en classe.

## 1. Épreuve 1 : diagnostic réglementaire (8 points)

### Les consignes

Pour la fiche tirée au sort, réponds à 5 questions. Aide-mémoire autorisé.

| Question | Points | Ce qu'on attend |
|---|---|---|
| Q1 · Textes | 2 | Quels textes s'appliquent ? Leur **niveau dans la pyramide** et la **date qui compte** |
| Q2 · Valeur | 2 | Quel seuil ou quelle échéance s'applique ? |
| Q3 · Diagnostic | 2 | Le projet est-il en règle ? **Écart en valeur et en %** |
| Q4 · Conseil | 1 | Deux actions concrètes, **dans l'ordre de priorité** |
| Q5 · Sensibilité | 1 | Que change un décalage de date ou de donnée ? |

??? info "L'aide-mémoire fourni"
    | Usage | Ic construction 2025–27 | 2028–30 |
    |---|---|---|
    | Maison | 530 | 475 |
    | Collectif | 650 | 580 |
    | Bureaux | 810 | 710 |
    | Enseignement | 770 | 680 |

    kgCO₂eq/m². Le palier dépend de la date de dépôt du permis.

    - RE2020 : logements 1er janv. 2022, bureaux et enseignement 1er juil. 2022. Paliers 2022, 2025, 2028, 2031.
    - Location : G interdit 1er janv. 2025, F 1er janv. 2028, E 1er janv. 2034.
    - EPBD 2024 : neuf zéro émission 2030 (public 2028), transposition au 29 mai 2026.
    - Pyramide : Constitution > traités et droit UE > lois > décrets > arrêtés. Directive : à transposer. Règlement : direct.
    - Décret tertiaire : 1 000 m² et plus, −40 % 2030, −50 % 2040, −60 % 2050. DPE valable 10 ans.

!!! tip "Les 5 réflexes du diagnostic (donnés à la correction)"
    1. **Qualifier** : neuf ou existant ? Quel usage ? Quelle surface ?
    2. **Dater** : quelle date compte (dépôt du permis, échéance légale, livraison) ?
    3. **Trouver le texte** : niveau dans la pyramide, code concerné.
    4. **Lire la valeur** : seuil ou échéance dans le bon tableau, avec la bonne unité.
    5. **Conclure** : écart chiffré, conformité, action possible.

### Fiche A : immeuble de bureaux neuf

:material-timer-outline: Environ 30 min
{ .duree }

Maître d'ouvrage privé, immeuble de bureaux à Nantes. Permis déposé le **18 octobre 2027** avec l'attestation RE2020. Surface de référence **2 500 m²**, Ic construction calculé **790 kgCO₂eq/m²**.

Q5 : et si le permis avait été déposé le **10 janvier 2028** ?

??? success "Correction"
    **Q1 · Textes.** Bâtiment **neuf**, usage **bureaux** : la RE2020 s'applique (bureaux depuis le 1er juillet 2022).

    - **Loi ELAN (2018)**, niveau loi : base légale de la RE2020.
    - **Décret du 29 juillet 2021**, niveau décret : exigences de la RE2020, codifiées dans la partie réglementaire du CCH (articles R.).
    - **Arrêté du 4 août 2021**, niveau arrêté : méthode de calcul et seuils.
    - En toile de fond : **EPBD 2024/1275** (directive, à transposer), qui ne s'applique au projet qu'à travers le droit français.

    Date qui compte : le **dépôt du permis, 18 octobre 2027**.

    **Q2 · Valeur.** Permis en 2027 → palier **2025-2027**. Bureaux : $Ic_{\max} = 810$ kgCO₂eq/m².

    **Q3 · Diagnostic.**

    $$
    \text{Écart} = Ic - Ic_{\max} = 790 - 810 = -20 \text{ kgCO₂eq/m²}
    $$

    $$
    \frac{Ic - Ic_{\max}}{Ic_{\max}} = \frac{-20}{810} = -2{,}5\ \%
    $$

    Le projet est **conforme**, avec une marge de 20 kgCO₂eq/m², soit $(Ic - Ic_{\max}) \times S_{réf} = 20 \times 2\,500 = 50\,000$ kgCO₂eq (50 t) au total. La marge est faible : un changement de produit en cours d'études peut la faire disparaître.

    **Q4 · Conseil.**

    1. **Sécuriser la marge** en remplaçant les données par défaut (majorées) par de vraies FDES, et en figeant les choix de produits dans les pièces du marché.
    2. **Travailler la structure**, poste dominant en général : béton bas carbone ou plancher bois/mixte, pour garder de la marge face aux aléas.

    **Q5 · Sensibilité.** Permis le 10 janvier 2028 → palier **2028-2030**, $Ic_{\max} = 710$.

    $$
    \text{Écart} = Ic - Ic_{\max} = 790 - 710 = +80 \text{ kgCO₂eq/m²}
    $$

    $$
    \frac{Ic - Ic_{\max}}{Ic_{\max}} = \frac{80}{710} = +11{,}3\ \%
    $$

    Le projet devient **non conforme**. Il faudrait retirer $(Ic - Ic_{\max}) \times S_{réf} = 80 \times 2\,500 = 200\,000$ kgCO₂eq (200 t). Message au maître d'ouvrage : **déposer le permis avant le 1er janvier 2028** vaut 200 t de carbone et une reprise de conception.

### Fiche B : résidence locative de 1974

:material-timer-outline: Environ 30 min
{ .duree }

Propriétaire unique d'une résidence de **24 logements** construite en 1974. Nous sommes en **octobre 2026** : il veut relouer les 24 logements. DPE : **3 en G, 5 en F, 6 en E, 10 en D**. Loyer mensuel moyen **600 €**.

Q5 : un logement classé F, chauffé à l'électricité, devient E après un nouveau DPE réalisé en 2026 : qu'est-ce que cela change ?

??? success "Correction"
    **Q1 · Textes.** Bâtiment **existant**, usage **logement**, mise en location.

    - **Loi Climat et Résilience** (n° 2021-1104 du 22 août 2021), niveau loi : calendrier d'interdiction de louer les passoires (critère de décence énergétique) et gel des loyers F et G.
    - Ses **décrets d'application** (niveau décret) et les règles du **DPE** dans le CCH.
    - Pas de RE2020 : elle ne concerne que le neuf.

    Date qui compte : la **date de signature du nouveau bail** (octobre 2026), puis les échéances légales du 1er janvier 2028 et du 1er janvier 2034.

    **Q2 · Valeur.** G interdit depuis le **1er janvier 2025**, F au **1er janvier 2028**, E au **1er janvier 2034**. DPE valable 10 ans (vérifier que chaque DPE est encore valide).

    **Q3 · Diagnostic.**

    Formules : part du parc = logements non louables / 24 ; loyers perdus = logements non louables × loyer mensuel (× 12 pour l'année).

    | Échéance | Logements non louables | Part du parc | Loyers perdus |
    |---|---|---|---|
    | Octobre 2026 | 3 (G) | 3/24 = 12,5 % | 3 × 600 = 1 800 €/mois, soit 21 600 €/an |
    | 1er janvier 2028 | 3 + 5 = 8 (G + F) | 8/24 = 33,3 % | 4 800 €/mois, soit 57 600 €/an |
    | 1er janvier 2034 | 8 + 6 = 14 (G + F + E) | 14/24 = 58,3 % | 8 400 €/mois, soit 100 800 €/an |

    Aujourd'hui, le propriétaire **n'est pas en règle s'il reloue les 3 logements G**. Les 5 logements F peuvent être reloués, mais leur loyer est gelé et ils sortent du marché locatif dans 15 mois sans travaux.

    **Q4 · Conseil.**

    1. **Rénover en priorité les 3 logements G**, qui ne peuvent pas être reloués, puis les 5 F avant fin 2027. Faire un **audit énergétique** du bâtiment pour programmer des travaux par étapes (isolation, menuiseries, chauffage) plutôt qu'au coup par coup.
    2. **Faire refaire les DPE des logements chauffés à l'électricité** : avec le coefficient 1,9 de 2026, certains changent de classe sans travaux (voir Q5).

    **Q5 · Sensibilité.** Le passage de F à E vient du **coefficient de l'électricité** (2,3 → 1,9 au 1er janvier 2026), pas de travaux. Conséquences :

    - le logement reste **louable jusqu'au 1er janvier 2034** au lieu du 1er janvier 2028 : 6 ans de plus ;
    - il sort du **gel des loyers** réservé aux F et G ;
    - le confort et la facture du locataire ne changent pas : le problème est repoussé, pas réglé. En 2034, la classe E sera à son tour interdite.

### Fiche C : groupe scolaire neuf

:material-timer-outline: Environ 30 min
{ .duree }

Commune de 15 000 habitants, groupe scolaire de **1 800 m²**, maître d'ouvrage **public**. Permis déposé le **9 mars 2027**, livraison prévue en 2029. Ic construction calculé **800 kgCO₂eq/m²**.

Q5 : et si le permis avait été déposé le **15 février 2028** ?

??? success "Correction"
    **Q1 · Textes.** Bâtiment **neuf**, usage **enseignement** (RE2020 depuis le 1er juillet 2022) : loi ELAN (loi), décret du 29 juillet 2021 (décret), arrêté du 4 août 2021 (arrêté). Maître d'ouvrage public : l'**EPBD 2024** prévoit le zéro émission pour le **neuf public dès 2028**, à travers sa transposition. Date qui compte : **dépôt du permis le 9 mars 2027** (la livraison en 2029 ne change pas le palier).

    **Q2 · Valeur.** Palier 2025-2027, enseignement : $Ic_{\max} = 770$ kgCO₂eq/m².

    **Q3 · Diagnostic.**

    $$
    \text{Écart} = Ic - Ic_{\max} = 800 - 770 = +30 \text{ kgCO₂eq/m²}
    $$

    $$
    \frac{Ic - Ic_{\max}}{Ic_{\max}} = \frac{30}{770} = +3{,}9\ \%
    $$

    **Non conforme.** Excédent : $(Ic - Ic_{\max}) \times S_{réf} = 30 \times 1\,800 = 54\,000$ kgCO₂eq (54 t). L'écart est faible : il se rattrape en conception, sans tout reprendre.

    **Q4 · Conseil.**

    1. **Agir sur la structure** (béton bas carbone, plancher bois ou mixte) : c'est le poste qui pèse le plus, il suffit d'y gagner 54 t.
    2. **Remplacer les données par défaut par de vraies FDES** et choisir des isolants biosourcés. Pour une école, garder de l'inertie pour le confort d'été (DH).

    **Q5 · Sensibilité.** Permis le 15 février 2028 → palier **2028-2030**, $Ic_{\max} = 680$.

    $$
    \text{Écart} = Ic - Ic_{\max} = 800 - 680 = +120 \text{ kgCO₂eq/m²}
    $$

    $$
    \frac{Ic - Ic_{\max}}{Ic_{\max}} = \frac{120}{680} = +17{,}6\ \%
    $$

    Excédent : $(Ic - Ic_{\max}) \times S_{réf} = 120 \times 1\,800 = 216\,000$ kgCO₂eq (216 t), quatre fois plus. Il faut une vraie reprise de conception (structure bois ou mixte). Et en 2028, le neuf public entre dans le calendrier **zéro émission** de l'EPBD (selon la transposition française) : à vérifier dans les textes en vigueur.

### Fiche D : résidence collective neuve

:material-timer-outline: Environ 30 min
{ .duree }

Promoteur privé, résidence de **42 logements** en collectif. Permis déposé le **28 février 2028**. Surface de référence **3 100 m²**, Ic construction **610 kgCO₂eq/m²**.

Q5 : et si le permis avait été déposé le **14 décembre 2027** ?

??? success "Correction"
    **Q1 · Textes.** Bâtiment **neuf**, **logement collectif** (RE2020 depuis le 1er janvier 2022) : loi ELAN, décret du 29 juillet 2021, arrêté du 4 août 2021. Date qui compte : **dépôt du permis, 28 février 2028**.

    **Q2 · Valeur.** Palier 2028-2030, collectif : $Ic_{\max} = 580$ kgCO₂eq/m².

    **Q3 · Diagnostic.**

    $$
    \text{Écart} = Ic - Ic_{\max} = 610 - 580 = +30 \text{ kgCO₂eq/m²}
    $$

    $$
    \frac{Ic - Ic_{\max}}{Ic_{\max}} = \frac{30}{580} = +5{,}2\ \%
    $$

    **Non conforme.** Excédent : $(Ic - Ic_{\max}) \times S_{réf} = 30 \times 3\,100 = 93\,000$ kgCO₂eq (93 t).

    **Q4 · Conseil.**

    1. **Structure et sous-sols** : limiter le parking enterré (béton lourd), passer en béton bas carbone ou en mixte bois-béton.
    2. **Façades et isolants** : ossature bois, isolants biosourcés, vraies FDES à la place des données par défaut.

    **Q5 · Sensibilité.** Permis le 14 décembre 2027 → palier **2025-2027**, $Ic_{\max} = 650$.

    $$
    \text{Écart} = Ic - Ic_{\max} = 610 - 650 = -40 \text{ kgCO₂eq/m²}
    $$

    $$
    \frac{Ic - Ic_{\max}}{Ic_{\max}} = \frac{-40}{650} = -6{,}2\ \%
    $$

    Le même projet serait **conforme**, avec $(Ic_{\max} - Ic) \times S_{réf}$ = 40 × 3 100 = 124 000 kgCO₂eq de marge. Deux mois et demi de décalage du dépôt font basculer le diagnostic.

## 2. Épreuve 2 : bilan carbone guidé (6 points)

:material-timer-outline: Environ 30 min
{ .duree }

Bâtiment de **bureaux de 2 000 m²**, permis déposé en **juin 2027**. Facteurs d'émission fictifs.

| Lot | Quantité | Facteur d'émission |
|---|---|---|
| Structure et fondations (béton armé) | 1 800 m³ | 400 kgCO₂eq/m³ |
| Façades | 1 500 m² | 120 kgCO₂eq/m² |
| Toiture et étanchéité | 700 m² | 100 kgCO₂eq/m² |
| Menuiseries | 400 m² | 250 kgCO₂eq/m² |
| Équipements techniques | forfait | 330 000 kgCO₂eq |
| Second œuvre | 2 000 m² | 150 kgCO₂eq/m² |
| Chantier | forfait | 100 000 kgCO₂eq |

1. (1,5 pt) Calcule les émissions de chaque lot, puis le total en kgCO₂eq.
2. (1 pt) Calcule l'Ic construction et compare-le au seuil de 810. Le bâtiment est-il conforme ? Quel écart ?
3. (1 pt) Quel lot pèse le plus ? Donne sa part du total en %.
4. (1,5 pt) Variante : la structure émet 30 % de moins. Recalcule le total, l'Ic, et conclus.
5. (1 pt) Et si le permis était déposé en 2028 (seuil 710) ? La variante suffit-elle ? Propose deux autres leviers.

!!! info "Données utiles"
    - Émissions d'un lot : $E_{lot} = Q_{lot} \times FE_{lot}$ (vérifier que les unités de $Q$ et de $FE$ collent) ; total $E_{total} = \sum E_{lots}$.
    - Indicateur carbone construction : $Ic = E_{total} / S_{réf}$, en kgCO₂eq/m², avec $S_{réf} = 2\,000$ m².
    - Seuils $Ic_{construction}$ RE2020 pour les bureaux : **810** pour un permis déposé en 2025-2027, **710** en 2028-2030.
    - Part d'un lot : $E_{lot} / E_{total}$.

??? success "Correction"
    **Q1.** $E_{lot} = Q_{lot} \times FE_{lot}$ (quantité × facteur), en vérifiant l'unité, puis $E_{total} = \sum E_{lots}$ :

    | Lot | Calcul | Émissions (kgCO₂eq) |
    |---|---|---|
    | Structure et fondations | 1 800 × 400 | 720 000 |
    | Façades | 1 500 × 120 | 180 000 |
    | Toiture et étanchéité | 700 × 100 | 70 000 |
    | Menuiseries | 400 × 250 | 100 000 |
    | Équipements techniques | forfait | 330 000 |
    | Second œuvre | 2 000 × 150 | 300 000 |
    | Chantier | forfait | 100 000 |
    | **Total** | | **1 800 000** |

    **Q2.**

    $$
    Ic = \frac{E_{total}}{S_{réf}} = \frac{1\,800\,000}{2\,000} = 900 \text{ kgCO₂eq/m²}
    $$

    Permis en 2027, bureaux : seuil 810. Écart $Ic - Ic_{\max} = 900 - 810 = +90$ kgCO₂eq/m², soit $(Ic - Ic_{\max}) / Ic_{\max} = 90 / 810 = +11{,}1\ \%$. **Non conforme** : il faut retirer $(Ic - Ic_{\max}) \times S_{réf} = 90 \times 2\,000 = 180\,000$ kgCO₂eq.

    **Q3.** La **structure** pèse le plus :

    $$
    \text{Part} = \frac{E_{structure}}{E_{total}} = \frac{720\,000}{1\,800\,000} = 40\ \%
    $$

    Viennent ensuite les équipements (330 000 / 1 800 000 = 18,3 %) et le second œuvre (300 000 / 1 800 000 = 16,7 %).

    **Q4.** Structure −30 % : $E'_{structure} = E_{structure} \times (1 - 0{,}30) = 720\,000 \times 0{,}7 = 504\,000$ kgCO₂eq, soit 216 000 de moins.

    $$
    E'_{total} = E_{total} - \Delta E = 1\,800\,000 - 216\,000 = 1\,584\,000
    $$

    $$
    Ic' = \frac{E'_{total}}{S_{réf}} = \frac{1\,584\,000}{2\,000} = 792 \text{ kgCO₂eq/m²}
    $$

    $792 < 810$ : **conforme**, avec une marge de $810 - 792 = 18$ kgCO₂eq/m² ($18 / 810 = 2{,}2$ %). Le levier structure suffit à lui seul pour le palier 2025-2027, mais la marge est mince. On recalcule **tout le total**, pas seulement le lot modifié.

    **Q5.** Seuil 710 : $Ic' - Ic_{\max} = 792 - 710 = +82$ kgCO₂eq/m² ($82 / 710 = +11{,}5$ %). La variante **ne suffit pas**. Il faut descendre à $E_{max} = Ic_{\max} \times S_{réf} = 710 \times 2\,000 = 1\,420\,000$ kgCO₂eq, donc retirer encore $E'_{total} - E_{max} = 1\,584\,000 - 1\,420\,000 = 164\,000$ kgCO₂eq.

    Deux autres leviers, par exemple :

    - **Second œuvre et façades** : produits biosourcés ou réemployés, vraies FDES. Passer le second œuvre de 150 à 100 kgCO₂eq/m² retire $\Delta FE \times Q$ = (150 − 100) × 2 000 = 100 000 kg ; une façade à ossature bois à 80 kgCO₂eq/m² retire (120 − 80) × 1 500 = 60 000 kg. À eux deux : 160 000 kg, presque le compte.
    - **Équipements** : PEP spécifiques au lieu des forfaits, équipements dimensionnés au juste besoin (un Bbio bas réduit la taille des installations), ou **structure plus ambitieuse** (mixte bois-béton plutôt que −30 %).
    - Et toujours : réduire les quantités (moins de sous-sols, surfaces adaptées), limiter déblais et transports de chantier.

    Le message du cours : **le palier dépend de la date de dépôt du permis**. Anticiper ce dépôt peut valoir des centaines de tonnes.

## 3. Atelier 3 : un bâtiment face au décret tertiaire

:material-timer-outline: Environ 15 min
{ .duree }

Bureaux existants de **4 000 m²**, consommation de référence **200 kWh/m²/an** en énergie finale, prix de l'énergie **0,18 €/kWh**.

1. Quelle consommation autorisée en 2030, 2040 et 2050, en kWh/m²/an ?
2. Quelle consommation totale en 2030 ? Quelle économie par rapport à la référence, en kWh et en euros ?
3. Quels deux leviers actionner en premier ?

!!! info "Données utiles"
    - Décret tertiaire : bâtiments tertiaires de plus de 1 000 m².
    - Objectifs de réduction par rapport à la référence : −40 % en 2030, −50 % en 2040, −60 % en 2050.
    - Consommation autorisée : $C_{année} = C_{réf} \times (1 - r)$ ; consommation totale : $C \times S$ ; gain : économie × prix.

??? success "Correction"
    **1.** Le bâtiment dépasse 1 000 m² : le décret tertiaire s'applique. Formule : $C_{année} = C_{réf} \times (1 - r)$.

    | Année | Réduction | Consommation autorisée |
    |---|---|---|
    | 2030 | −40 % | 200 × 0,60 = **120 kWh/m²/an** |
    | 2040 | −50 % | 200 × 0,50 = **100 kWh/m²/an** |
    | 2050 | −60 % | 200 × 0,40 = **80 kWh/m²/an** |

    **2.** En 2030 : $C_{2030,tot} = C_{2030} \times S = 120 \times 4\,000 = 480\,000$ kWh/an. Référence : $C_{réf,tot} = C_{réf} \times S = 200 \times 4\,000 = 800\,000$ kWh/an.

    $$
    \text{Économie} = C_{réf,tot} - C_{2030,tot} = 800\,000 - 480\,000 = 320\,000 \text{ kWh/an}
    $$

    $$
    \text{Gain} = \text{Économie} \times \text{prix} = 320\,000 \times 0{,}18 = 57\,600\ \text{€/an}
    $$

    **3.** Commencer par ce qui coûte peu et rapporte vite :

    1. **L'exploitation** : pilotage par GTB, réglages des consignes et des horaires, maintenance. C'est souvent le levier le moins cher.
    2. **Les équipements** : éclairage LED, ventilation et chauffage performants.

    Puis le bâti (isolation, fenêtres) pour 2040-2050, et les usages (sensibilisation). Avec un locataire, prévoir un **bail vert** : sans partage des données et des efforts, personne ne tient l'objectif seul. Ne pas oublier la **déclaration annuelle sur OPERAT** avant le 30 septembre.

## 4. Quiz du cours

:material-timer-outline: Environ 15 min
{ .duree }

??? question "Quiz 3 : la France en 4 questions"
    1. Quelle loi de 2018 pose la base légale de la RE2020 ? A · ELAN · B · Grenelle 2 · C · AGEC
    2. Dans quel code trouve-t-on le permis de construire ? A · Code de l'urbanisme · B · Code civil · C · Code de l'énergie
    3. La neutralité carbone en 2050 est inscrite dans la loi… A · de 2015 · B · de 2019 · C · de 2021
    4. À quoi correspond la lettre « R. » devant un numéro d'article ? A · À une loi · B · À la partie réglementaire · C · À un règlement européen

    ??? success "Réponses"
        1. **A**, ELAN. Grenelle 2 (2010) a préparé la RT2012, AGEC (2020) porte sur les déchets.
        2. **A**, Code de l'urbanisme.
        3. **B**, la loi énergie-climat de 2019. La LTECV de 2015 fixait −40 % en 2030.
        4. **B**, partie réglementaire (décret en Conseil d'État). L. = loi, D. = décret simple.

??? question "Quiz 4 : la RE2020 en 4 questions"
    1. Quel indicateur mesure le confort d'été ? A · Bbio · B · DH · C · Ic énergie
    2. Quelle est la durée de référence de l'ACV ? A · 20 ans · B · 50 ans · C · 100 ans
    3. La phase D (réemploi, recyclage) entre-t-elle dans le seuil ? A · Oui · B · Non, elle est informative · C · Seulement pour les bureaux
    4. Que signifie FDES ? A · Fiche de déclaration environnementale et sanitaire · B · Facteur de dépense énergétique · C · Fonds de développement de l'énergie solaire

    ??? success "Réponses"
        1. **B**, DH (degrés-heures d'inconfort).
        2. **B**, 50 ans.
        3. **B**, le module D est informatif, hors seuil.
        4. **A**.

??? question "Quiz 5 : la RE2020 en détail"
    1. Que mesure le Bbio ? A · La sobriété du bâti · B · Les émissions du chantier · C · Le confort d'été
    2. Le gaz comme chauffage principal est… A · Interdit par décret · B · Quasi exclu par l'Ic énergie · C · Obligatoire en collectif
    3. L'énergie primaire est… A · Celle du compteur · B · Celle prélevée dans la nature avant conversion · C · Uniquement renouvelable
    4. Quel levier limite le plus vite la surchauffe ? A · Les protections solaires extérieures · B · Un climatiseur · C · Un double vitrage

    ??? success "Réponses"
        1. **A**, la sobriété du bâti (besoins avant toute machine).
        2. **B**, aucun texte ne l'interdit, mais l'Ic énergie le rend très pénalisant.
        3. **B**. Celle du compteur, c'est l'énergie finale.
        4. **A**. Le climatiseur est justement ce que le DH cherche à éviter.

??? question "Quiz 7 : l'existant sans stress"
    1. Quelle plateforme sert aux déclarations du tertiaire ? A · OPERAT · B · OPENDATA · C · ADEMETRIC
    2. Depuis janvier 2026, le coefficient de l'électricité dans le DPE est de… A · 2,3 · B · 1,9 · C · 1,0
    3. Depuis quand les logements F sont-ils interdits à la location ? A · Depuis 2025 · B · À partir du 1er janvier 2028 · C · Jamais
    4. Après l'Omnibus, la CSRD concerne les entreprises de plus de… A · 250 salariés · B · 500 salariés · C · 1 000 salariés (et 450 M€ de CA)

    ??? success "Réponses"
        1. **A**, OPERAT (ADEME).
        2. **B**, 1,9.
        3. **B**, au 1er janvier 2028 (G depuis 2025, E en 2034).
        4. **C**.

## 5. « Quel texte s'applique ? » (bonus oral, 2e manche)

:material-timer-outline: Environ 10 min
{ .duree }

Pour chaque situation, donne le texte, son niveau et ce qu'il impose.

1. Un immeuble de bureaux existant de 2 000 m² : doit-on déclarer ses consommations ? Où ?
2. Une copropriété de 40 lots doit faire établir un DPE du bâtiment entier.
3. Un groupe de 1 200 salariés et 600 M€ de chiffre d'affaires doit publier un rapport de durabilité.
4. Avant de démolir un bâtiment, il faut inventorier les produits, équipements et déchets réemployables.
5. Un propriétaire veut démontrer à sa banque que son immeuble est « aligné » avec la finance verte.

??? success "Correction"
    1. **Décret tertiaire** (n° 2019-771, issu de la loi ELAN) : 2 000 m² ≥ 1 000 m², donc oui. Déclaration annuelle sur **OPERAT** avant le 30 septembre.
    2. **DPE collectif**, renforcé par la loi **Climat et Résilience** : obligatoire pour les copropriétés de 50 lots ou moins depuis le 1er janvier 2026.
    3. **CSRD** (directive européenne, transposée en droit français) : 1 200 > 1 000 salariés et 600 > 450 M€, le groupe est dans le champ après l'Omnibus.
    4. **Diagnostic PEMD** (Code de l'environnement, renforcé par la loi AGEC) : obligatoire avant démolition ou réhabilitation lourde.
    5. **Taxonomie verte**, règlement (UE) 2020/852 (directement applicable) : contribution substantielle, DNSH, garanties sociales minimales.

## 6. Vrai ou faux : 4 idées reçues sur la RE2020

:material-timer-outline: Environ 5 min
{ .duree }

1. « La RE2020 interdit le chauffage au gaz. »
2. « Un bâtiment bien isolé est forcément bas carbone. »
3. « Le bois est toujours meilleur que le béton. »
4. « La RE2020 règle le problème du parc existant. »

??? success "Correction"
    Les quatre sont **fausses**.

    1. Elle ne l'interdit pas : elle plafonne l'Ic énergie, ce qui rend le gaz pénalisant dans le neuf.
    2. L'isolation réduit le chauffage, mais sa fabrication émet : il faut regarder l'ensemble du cycle de vie.
    3. Il est souvent meilleur sur le carbone, mais cela dépend des portées, de la provenance et de la fin de vie.
    4. Elle ne concerne que le neuf. L'existant relève du DPE, du calendrier locatif et du décret tertiaire.

## 7. Petits exercices de réflexe

:material-timer-outline: Environ 15 min
{ .duree }

??? question "Réveil express : 3 questions sans notes"
    1. Cite deux étages de la pyramide des normes et ce que chacun produit.
    2. Quels sont les trois objectifs de la RE2020 et leurs indicateurs ?
    3. Qu'est-ce qui fixe le palier d'une RE2020 : la date de livraison ou une autre date ?

    ??? success "Réponses"
        1. Par exemple : la **loi** (votée par le Parlement, ex. ELAN) et le **décret** (pris par le gouvernement, ex. décret RE2020 du 29 juillet 2021). Ou l'arrêté (ministre, ex. méthode de calcul du 4 août 2021).
        2. **Énergie** (Bbio, Cep, Cep,nr), **carbone** (Ic énergie, Ic construction), **confort d'été** (DH).
        3. La **date de dépôt du permis de construire**.

??? question "Rénover le parc à 1 % par an"
    À 1 % de rénovation par an, combien de temps faut-il pour rénover tout le parc ? Compare avec 2050.

    ??? success "Réponse"
        Durée = 100 % / taux annuel = 100 / 1 = 100 ans. Depuis 2026, il reste 2050 − 2026 = 24 ans : il faudrait un taux de 100 / 24 ≈ 4 % par an, environ 4 fois plus vite. D'où les obligations sur l'existant.

??? question "Trier 6 déchets de chantier"
    Palette, béton, plâtre, câbles, laine de verre, fenêtres : dans quel étage de la pyramide des déchets les range-t-on en priorité ?

    ??? success "Proposition de correction"
        | Déchet | Étage prioritaire |
        |---|---|
        | Palette | **Réemploi** (consignée, reprise par le fournisseur) |
        | Fenêtres | **Réemploi** si elles sont en bon état, sinon recyclage (verre, aluminium, PVC) |
        | Béton | **Recyclage** (béton concassé, granulats) |
        | Câbles | **Recyclage** (cuivre, métaux) |
        | Plâtre | **Recyclage** (filière plâtre, à condition de le trier propre) |
        | Laine de verre | **Recyclage** si une filière la reprend, sinon élimination |

        Au-dessus de tout : **prévenir**, en concevant pour produire moins de déchets. La REP PMCB fait financer la reprise par les fabricants.

??? question "Calculer des degrés-heures"
    Une salle de classe occupée est à 28 °C de 14 h à 16 h, puis à 30 °C de 16 h à 17 h. Le confort est fixé à 26 °C. Combien de degrés-heures cette journée ajoute-t-elle ?

    ??? success "Réponse"
        $DH = \sum (T_{int} - T_{confort}) \times \Delta t = (28 - 26) \times 2 + (30 - 26) \times 1 = 4 + 4 = 8$ °C·h.
