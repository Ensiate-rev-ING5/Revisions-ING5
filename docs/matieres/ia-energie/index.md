---
matiere: ia-energie
type: resume
description: "Résumé de la séance 1 : définitions de l'IA et du machine learning, les 8 familles d'IA, les 3 façons d'apprendre, les modèles simples et les limites."
ia: true
---

# IA appliquée à l'énergétique

<div class="matiere-entete m-energie" markdown>

<span class="picto">:material-robot-outline:</span>

<div markdown>

**Ce que couvre le cours**  
Comprendre ce qu'est l'intelligence artificielle, reconnaître quelle famille d'IA fait quoi (texte, image, OCR, vision, voix, prévision, pilotage), choisir un modèle pour un besoin en énergie et combiner plusieurs IA. Ces fiches couvrent la **séance 1** ; la séance suivante portera sur la façon dont une machine apprend.

</div>

</div>

<div class="onglets-fiches m-energie" markdown>

[:material-text-box-outline: Résumé du cours](index.md){ .onglet-fiche }
[:material-function-variant: Repères et méthodes](formules.md){ .onglet-fiche }
[:material-pencil-box-outline: Exercices corrigés](exercices.md){ .onglet-fiche }
[:material-alert-outline: Pièges et examen](examen.md){ .onglet-fiche }
[:material-note-text-outline: Fiche mémo](memo.md){ .onglet-fiche }
[:material-head-question-outline: Quiz](quiz.md){ .onglet-fiche }

</div>

## 1. Définitions

**L'intelligence artificielle** : un programme capable de faire une tâche qui demande normalement l'intelligence d'un humain.

| Capacité | Exemple en énergie |
|---|---|
| **Voir** | Lire l'index d'un compteur sur une photo |
| **Comprendre** | Lire et résumer un rapport d'audit |
| **Prévoir** | Estimer la consommation de demain |
| **Repérer** | Détecter une fuite dans les relevés |
| **Décider** | Allumer ou couper le chauffage |

!!! tip "La vraie question pour savoir si c'est de l'IA"
    **Le système apprend-il ?** Automatiser n'est pas forcément faire de l'IA. Un thermostat programmé ou une minuterie ne sont pas de l'IA ; un thermostat qui apprend vos horaires de présence en est.

### Des poupées russes : IA ⊃ ML ⊃ DL ⊃ IA générative

| Terme | Définition |
|---|---|
| **Intelligence artificielle** | Le grand ensemble : toute machine qui imite une capacité humaine |
| **Machine learning (ML)** | La machine apprend seule à partir d'exemples, au lieu qu'on lui écrive toutes les règles |
| **Deep learning (DL)** | Un ML plus puissant, inspiré du cerveau (réseaux de neurones). Très fort pour les images, le son et le texte |
| **IA générative** | Elle crée du contenu nouveau : texte, image, vidéo (ex. ChatGPT) |

### IA générale ou IA spécialisée

- **IA générale** : capable de tout, comme un humain. C'est l'IA des films ; elle reste un objectif de recherche.
- **IA spécialisée** : très forte sur une tâche précise. **C'est toute l'IA que nous utilisons.**

Les trois grandes tâches des IA spécialisées (d'après le cours *AI 101* du MIT) : **voir**, **comprendre la langue**, **planifier**.

### 70 ans d'histoire

| Année | Repère |
|---|---|
| 1950 | Alan Turing : « Une machine peut-elle penser ? » |
| 1956 | Invention du mot « intelligence artificielle » |
| 1997 | Deep Blue (IBM) bat le champion du monde d'échecs |
| 2012 | Les IA reconnaissent les images presque aussi bien qu'un humain |
| 2016 | AlphaGo bat le champion du monde de go |
| 2022 | Arrivée de ChatGPT : tout le monde peut parler à une IA |

Pourquoi l'IA explose maintenant : **énormément de données**, des **ordinateurs beaucoup plus puissants**, de **meilleures méthodes**.

### Écrire les règles, ou laisser la machine apprendre

| | Programmation classique | Machine learning |
|---|---|---|
| On donne | Des **données** + des **règles** | Des **données** + les **résultats attendus** |
| On obtient | Des **résultats** | Les **règles**, c'est-à-dire le **modèle** |
| Exemple | « SI T < 19 °C ALORS allumer le chauffage » | On montre des années de relevés étiquetés « normal » ou « fuite » : le modèle trouve seul les signes d'une fuite |
| Points forts | Simple, facile à expliquer | Gère des cas très complexes (pont thermique sur une image infrarouge) |
| Limites | Impossible d'écrire toutes les règles d'un problème complexe | Il faut beaucoup d'exemples, et il peut se tromper |

### Les 5 mots à connaître

| Mot | En clair | Exemple |
|---|---|---|
| **Données** | Les exemples donnés à la machine | 3 ans de factures d'électricité d'un lycée |
| **Étiquette** | La bonne réponse connue pour un exemple | « Ce logement est classé F » |
| **Apprentissage** | Le moment où la machine étudie les exemples | Elle observe le lien entre le froid et la consommation |
| **Modèle** | Ce que la machine a retenu, son « cerveau » | La règle qui relie le froid à la consommation |
| **Prédiction** | La réponse du modèle sur un cas nouveau | « Demain, le lycée consommera 850 kWh » |

## 2. Les 8 familles d'IA

| Famille | Entrée → sortie | Technologie | Outils réels | En énergie |
|---|---|---|---|---|
| **Texte** | Texte → texte | Grand modèle de langage (LLM), technologie **Transformer** : il devine le mot le plus probable, puis le suivant | ChatGPT, Claude, Gemini, Le Chat (Mistral), DeepL | Résumer un audit, rédiger un compte rendu, répondre aux clients |
| **Image** | Phrase (prompt) → image | **Modèle de diffusion** : part d'une image pleine de « neige » et la nettoie étape par étape | Midjourney, DALL·E, Stable Diffusion, Adobe Firefly | Affiche de sensibilisation, image d'un bâtiment rénové |
| **Vidéo** | Phrase → vidéo | Diffusion | Sora, Veo, Runway | Vidéo d'écogestes |
| **OCR** | Photo d'un document → texte | Repérer les zones de texte, puis reconnaître chaque lettre et chiffre | Google Lens, Adobe Acrobat, Tesseract | Lire un index de compteur, numériser factures et attestations |
| **Vision** | Image → ce qu'elle contient, et où | Réseau de neurones spécialisé dans les images, entraîné sur des images annotées | Face ID, voitures autonomes (Waymo), Google Lens | Panneaux solaires cassés vus par drone, ponts thermiques sur image infrarouge |
| **Voix** | Voix → texte (reconnaissance) ; texte → voix (synthèse) | Reconnaissance et synthèse vocales | Whisper, dictée Siri ou Google ; ElevenLabs, voix du GPS | Transcrire une réunion de chantier, voix off d'une vidéo |
| **Prévision** | Tableau de chiffres → un nombre (combien ?) ou une catégorie (lequel ?) | ML « classique » : régression, arbre de décision, forêt aléatoire | Netflix, Spotify, détection de fraude bancaire, temps de trajet Google Maps | Consommation de demain, production solaire, panne d'une pompe à chaleur |
| **Pilotage** | Situation → décision | **Apprentissage par renforcement** : essais et récompenses | AlphaGo, robots | Régler le chauffage, charger une batterie au bon moment, refroidir un data center |

Les IA de prévision n'ont rien de spectaculaire, mais ce sont **les plus utilisées dans l'industrie et l'énergie**.

!!! warning "OCR ou vision ?"
    L'**OCR lit du texte** dans une image. La **vision reconnaît des objets** et des défauts.

### ChatGPT et Midjourney : deux IA très différentes

| | ChatGPT | Midjourney |
|---|---|---|
| Entrée | Du texte | Une description en texte |
| Sortie | Du texte | Une image |
| Technologie | Modèle de langage (Transformer) | Modèle de diffusion |
| Données d'apprentissage | Des textes | Des images avec leur légende |
| Erreur typique | Inventer un fait ou un chiffre | Une main à six doigts, un texte illisible |

Une même application peut cacher plusieurs IA : ChatGPT fait appel à un modèle d'images quand on lui demande une image.

### Les IA se combinent

Un service « intelligent » assemble souvent plusieurs IA spécialisées. Exemple, traiter une facture d'énergie :

1. **Photo** de la facture (smartphone)
2. **OCR** : lit le texte
3. **Modèle de langage** : trouve les kWh et le prix
4. **Prévision** : estime la facture du mois prochain
5. **Chatbot** (famille texte) : explique au client

Autre exemple : un assistant vocal comme Siri combine **voix → texte**, un **modèle de langage**, puis **texte → voix**.

## 3. Décrire n'importe quelle IA : la fiche en 6 questions

D'après le cours *AI 101* du MIT, 4 questions, plus 2 ajoutées en cours :

1. **Objectif** : que doit-elle faire ?
2. **Données** : avec quels exemples a-t-elle appris ?
3. **Modèle** : quelle technologie, quel « cerveau » ?
4. **Précision** : à quel point est-elle fiable ?
5. **Entrée** : qu'est-ce qu'on lui donne ?
6. **Sortie** : qu'est-ce qu'elle rend ?

## 4. Trois façons d'apprendre

| Apprentissage | Principe | Exemple en énergie |
|---|---|---|
| **Supervisé** | « Avec un professeur » : on donne les exemples **et les bonnes réponses** (étiquettes) | 5 000 logements avec leur classe DPE : l'IA apprend à classer un nouveau logement |
| **Non supervisé** | « Sans professeur » : exemples sans réponse, l'IA trouve seule des **groupes** ou l'**inhabituel** | Regrouper les bâtiments qui consomment de la même façon |
| **Par renforcement** | « Par récompenses », comme pour dresser un chien | Piloter le chauffage : économie et confort = bon point |

Le supervisé sert à **prévoir un nombre** (régression) ou **ranger dans une catégorie** (classification).

## 5. Quatre modèles simples pour les tableaux de chiffres

| Modèle | L'image | Exemple |
|---|---|---|
| **Régression** | « Tracer la meilleure droite » qui passe au plus près des points, puis la prolonger | Gaz consommé selon le froid du mois |
| **Arbre de décision** | « Un jeu de questions oui / non » jusqu'à la réponse | Passoire thermique ou non |
| **Forêt aléatoire** | « Demander l'avis de 100 experts » : 100 arbres votent, la majorité l'emporte. Plus fiable qu'un seul arbre | Panne d'une pompe à chaleur à partir de ses capteurs |
| **Plus proches voisins** | « Dis-moi qui te ressemble » : on copie la réponse des cas les plus ressemblants | Classe DPE d'un logement d'après des logements similaires |

**L'arbre « passoire ou pas ? »** du cours :

- Murs et combles isolés ? **Oui** → pas une passoire.
- **Non** → construit avant 1975 ? **Oui** → passoire probable ; **Non** → à vérifier (DPE).

L'IA construit l'arbre seule, en choisissant les questions qui séparent le mieux les passoires des autres. Avantage : **n'importe qui peut lire sa décision**.

**Règle d'or** : commencer par l'outil le plus simple, ne compliquer que si c'est vraiment utile.

## 6. Les grands rôles de l'IA

| Rôle | Exemples en énergie |
|---|---|
| Chatbot | Répondre 24 h/24 aux clients d'un fournisseur ; guider un particulier sur les aides |
| Analyse de données | Expliquer un pic de consommation ; commenter un tableau de bord |
| Audit et contrôle | Vérifier qu'un dossier de travaux est complet ; repérer une facture incohérente |
| Multimédia | Affiche, vidéo avec voix off ; transcrire une réunion |
| Vision | Lire un compteur en photo ; inspecter des panneaux par drone |
| Rédaction et synthèse | Résumer un audit ; rédiger un compte rendu ; traduire une notice |
| Prévision | Production solaire de demain ; pointe de 19 h ; prix de l'électricité |
| Pilotage | Régler le chauffage ; charger une batterie ; planifier la maintenance |

## 7. Les limites de l'IA

- **Elle peut se tromper** : elle donne une réponse probable, pas une certitude. Un humain doit vérifier.
- **Elle peut inventer** : un chiffre ou une loi qui n'existe pas.
- **Elle copie ses données** : exemples faux ou incomplets, réponses fausses.
- **Elle est parfois opaque** : certains modèles ne savent pas expliquer leur décision.
- **Données personnelles** : les consommations d'un foyer sont protégées par le **RGPD**.
- **Elle consomme de l'énergie** : data centers gourmands en électricité et en eau.

## À retenir

1. L'IA d'aujourd'hui est **spécialisée** : chaque IA est forte sur une seule tâche.
2. Chaque famille a sa technologie : **modèle de langage** pour le texte, **diffusion** pour les images, **OCR** pour lire un document, **vision** pour comprendre une image.
3. Pour décrire une IA : **objectif, données, modèle, précision, entrée et sortie**.
4. Les vrais services **combinent plusieurs IA**, chacune dans son métier.
