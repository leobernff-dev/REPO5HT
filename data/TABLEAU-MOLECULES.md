# Profils réceptoriels des psychotropes — tableau récapitulatif

Compagnon lisible de `data/medicaments.json`. 26 molécules, 33 références.

## Comment lire le tableau

**Action** : `ag` agoniste · `ap` agoniste partiel · `ant` antagoniste · `ai` agoniste inverse · `ind` action indirecte, par la hausse de 5-HT due à l'inhibition du SERT · `—` pas d'action notable (affinité mesurée et négligeable) · case vide : action non caractérisée ou sans portée clinique pour cette molécule.

**Intensité**, occupation relative aux doses cliniques usuelles : `+` faible et inconstante · `++` nette et habituellement visible · `+++` dominante dans le profil.

Une case **entre parenthèses** reprend le profil de classe (ISRS) dont la molécule hérite.

Les Ki ne sont pas affichés : l'échelle est qualitative et relative, et aucune posologie n'est donnée.

## Matrice molécule × récepteur

| Molécule | 1A auto | 1A post | 1B | 2A | 2C | 3 | 7 | Cibles hors modèle |
|---|---|---|---|---|---|---|---|---|
| **ISRS (effet de classe)** | ind +++ | ind ++ | ind ++ | ind ++ | ind ++ | ind ++ | ind + | SERT |
| **Escitalopram** | (ind +++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind +) | SERT |
| **Fluoxétine** | (ind +++) | (ind ++) | (ind ++) | ant + | ant + | (ind ++) | (ind +) | SERT |
| **Paroxétine** | (ind +++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind +) | SERT, NET, M1 |
| **Sertraline** | (ind +++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind +) | SERT, DAT |
| **Venlafaxine** | (ind +++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind +) | SERT, NET |
| **Amitriptyline (antidépresseurs tricycliques)** | ind ++ |  |  | ant ++ |  |  |  | SERT et NET, H1, M1, alpha1 |
| **Mirtazapine** | ind + | ind ++ |  | ant +++ | ant +++ | ant +++ |  | alpha2 (auto et hétérorécepteurs), H1 |
| **Miansérine** |  |  |  | ant +++ | ant ++ |  |  | alpha2, H1 |
| **Vortioxétine** | ag ++ | ag +++ | ap ++ | ind + | ind + | ant +++ | ant ++ | SERT, 5-HT1D |
| **Trazodone** | ind ++ | ind ++ |  | ant +++ | ant ++ |  |  | SERT, H1, alpha1 |
| **Agomélatine** |  |  |  |  | ant +++ |  |  | MT1 et MT2 |
| **Vilazodone** | ap +++ | ap ++ |  |  |  |  |  | SERT |
| **Buspirone** | ag +++ | ap ++ |  |  |  |  |  | — |
| **Quétiapine et norquétiapine** |  | ap ++ |  | ant +++ | ant ++ |  | ant ++ | H1, NET, D2, alpha1 |
| **Aripiprazole** |  | ap ++ |  | ant ++ | ap + |  | ant + | D2 et D3, H1 |
| **Brexpiprazole** |  | ap +++ |  | ant +++ |  |  |  | D2 et D3, alpha1B et alpha2C, H1 |
| **Cariprazine** |  | ap ++ |  | ant + |  |  |  | D3 puis D2, 5-HT2B |
| **Lurasidone** |  | ap ++ |  | ant +++ | ant + |  | ant +++ | D2, alpha2C |
| **Olanzapine** |  | — |  | ant +++ | ant +++ | ant ++ |  | H1, D2, M1 à M5 |
| **Clozapine** |  | ag ++ |  | ant +++ | ai +++ | ant ++ | ant ++ | D4 plus que D2, H1, Muscariniques, alpha1 |
| **Rispéridone et palipéridone** |  |  |  | ant +++ | ant ++ |  | ant ++ | D2, alpha1 et alpha2, H1 |
| **Amisulpride** |  | — |  | — | — | — | ant +++ | D2 et D3, 5-HT2B |
| **Halopéridol** |  |  |  | ant + | — |  |  | D2, H1 |
| **Pimavansérine** |  |  |  | ai +++ | ai + |  |  | — |
| **Cyproheptadine** |  |  |  | ant +++ | ant +++ |  |  | H1 |

## Effets cliniques attendus, par molécule

### ISRS (effet de classe)
*Inhibiteurs sélectifs de la recapture de la sérotonine*

Aucune action directe sur les récepteurs 5-HT : tout passe par la hausse de 5-HT synaptique, qui active indistinctement les récepteurs utiles et ceux qui produisent les effets indésirables.

**Dépendance à la dose.** L'occupation du SERT est déjà forte à la dose minimale efficace ; augmenter la dose change peu le profil réceptoriel et surtout la tolérance.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A auto | ind | +++ | Frein majeur de la phase initiale : la 5-HT accumulée au niveau du raphé active l'autorécepteur somatodendritique, la décharge des neurones 5-HT chute et la libération terminale n'augmente presque pas. La désensibilisation de cet autorécepteur en deux à trois semaines lève le frein : c'est l'explication de référence du délai d'action. |
| 1A post | ind | ++ | Activation corticolimbique, considérée comme le versant thérapeutique (humeur, anxiété). Elle ne devient franche qu'une fois l'autorécepteur désensibilisé. |
| 1B | ind | ++ | Autorécepteur terminal : second frein, sur la libération au niveau de la terminaison. Se désensibilise aussi, mais plus lentement selon les régions. |
| 2A | ind | ++ | Responsable d'une bonne part des effets indésirables : fragmentation du sommeil et baisse du sommeil lent profond, agitation et akathisie du début, anorgasmie. |
| 2C | ind | ++ | Deux conséquences : l'anxiété et la « jitteriness » des premiers jours, et le frein des voies DA et NA préfrontales via les interneurones GABA, qui participe à l'émoussement affectif et à l'apathie sous traitement prolongé. |
| 3 | ind | ++ | Nausées, diarrhée et gêne digestive du début de traitement, par 5-HT3 central et entérique. S'atténue en une à deux semaines. |
| 7 | ind | + | Activation modeste. Le traitement prolongé régule à la baisse les récepteurs 5-HT7 hypothalamiques, ce qui va dans le même sens qu'un antagonisme. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Mécanisme primaire unique ; tout le profil réceptoriel en découle. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur retardé de deux à quatre semaines, le temps que l'autorécepteur 1A se désensibilise. *(démontré chez l'humain)*
- ↑ **anxiete** — Aggravation transitoire de l'anxiété les premiers jours, d'origine 5-HT2C. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Effet anxiolytique à moyen terme, via 5-HT1A postsynaptique. *(démontré chez l'humain)*
- ↓ **sommeil** — Insomnie et baisse du sommeil lent profond par stimulation 5-HT2A. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **digestif** — Nausées initiales par stimulation 5-HT3. *(démontré chez l'humain)*
- ↓ **sexualite** — Baisse de la libido et anorgasmie, attribuées à la stimulation 5-HT2A et à l'inhibition des voies DA. *(démontré chez l'humain)*

> **À retenir.** L'ISRS est un agoniste indirect non sélectif : il ne choisit pas ses récepteurs, et le rétrocontrôle 1A impose le délai d'action.

### Escitalopram
*ISRS*

L'ISRS le plus sélectif du SERT : son profil est presque exactement l'effet de classe, sans action réceptorielle directe notable.

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Très forte sélectivité ; peu d'affinité pour les récepteurs aminergiques. |

**Effets cliniques.**

- ↑ **humeur** — Profil de classe, sans correctif réceptoriel : les effets 5-HT2A, 2C et 3 s'expriment pleinement. *(démontré chez l'humain)*

> **À retenir.** Le profil de référence pour comprendre ce que fait la 5-HT seule, sans modulation réceptorielle.

### Fluoxétine
*ISRS*

ISRS avec une affinité directe pour le 5-HT2A et un antagonisme 5-HT2C, souvent invoqué pour expliquer son profil plus activant et la neutralité pondérale.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2C | ant | + | Antagonisme direct faible qui s'ajoute à la stimulation indirecte. Sa traduction clinique reste discutée : en aigu, l'anxiété induite par la fluoxétine chez le rongeur est bien levée par un antagoniste 5-HT2C sélectif, donc l'effet net précoce reste une stimulation 5-HT2C. |
| 2A | ant | + | Affinité 5-HT2A mesurable mais faible aux doses cliniques. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Demi-vie longue, avec un métabolite actif : pas de syndrome d'arrêt. |

**Effets cliniques.**

- ↓ **appetit** — Plutôt neutre ou amaigrissant, à la différence de la paroxétine. *(démontré chez l'humain)*
- ↑ **anxiete** — Profil activant, avec une anxiété initiale fréquente, médiée par 5-HT2C. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Le plus « activant » des ISRS ; l'antagonisme 5-HT2C est un argument pharmacologique, pas une propriété dominante aux doses usuelles.

### Paroxétine
*ISRS*

ISRS le plus puissant sur le SERT, mais aussi le moins « sélectif » : affinité notable pour le NET et effet antimuscarinique.

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Affinité la plus élevée de la classe. |
| NET | inhibiteur | ++ | Affinité NET modérément élevée, contrairement à l'idée reçue d'une sélectivité pure pour le SERT. Dans le cortex préfrontal, pauvre en DAT, ce transporteur recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| M1 | ant | ++ | Effet anticholinergique : sécheresse buccale, constipation, prise de poids, syndrome d'arrêt marqué. |

**Effets cliniques.**

- ↑ **appetit** — Prise de poids la plus marquée de la classe. *(démontré chez l'humain)*
- ↓ **sexualite** — Dysfonction sexuelle la plus fréquente de la classe. *(démontré chez l'humain)*

> **À retenir.** « ISRS sélectif » est inexact pour la paroxétine : NET et M1 expliquent sa tolérance particulière.

### Sertraline
*ISRS*

ISRS avec une inhibition faible du DAT et une affinité sigma-1, sans action réceptorielle 5-HT directe significative.

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Profil de classe. |
| DAT | inhibiteur | + | Inhibition faible, parfois invoquée pour son profil légèrement activant. |

**Effets cliniques.**

- ↑ **digestif** — Diarrhée plus fréquente qu'avec les autres ISRS. *(démontré chez l'humain)*

> **À retenir.** Profil de classe, bonne tolérance cardiaque, diarrhée caractéristique.

### Venlafaxine
*IRSNa*

ISRS à faible dose ; l'effet noradrénergique n'apparaît qu'aux doses plus élevées.

**Dépendance à la dose.** À faible dose, le profil est celui d'un ISRS pur ; l'inhibition du NET ne devient cliniquement significative qu'aux paliers supérieurs. C'est l'exemple type d'un mécanisme dépendant de la dose.

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Forte affinité. |
| NET | inhibiteur | ++ | Affinité NET faible in vitro : l'effet noradrénergique n'est atteint qu'aux doses hautes. Dans le cortex préfrontal, pauvre en DAT, ce transporteur recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur renforcé aux doses hautes, par ajout du versant noradrénergique. *(démontré chez l'humain)*

> **À retenir.** « Double action » seulement à dose suffisante : en deçà, c'est un ISRS.

### Amitriptyline (antidépresseurs tricycliques)
*Antidépresseur tricyclique*

Inhibition SERT et NET plus un antagonisme 5-HT2A franc : le blocage 5-HT2A explique pourquoi les tricycliques ne donnent ni insomnie ni akathisie, contrairement aux ISRS.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | ++ | Neutralise d'emblée la stimulation 5-HT2A produite par la hausse de 5-HT : sommeil lent profond préservé, pas d'akathisie, moins d'anorgasmie que sous ISRS. |
| 1A auto | ind | ++ | Même rétrocontrôle initial que les ISRS. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT et NET | inhibiteur | +++ | Double inhibition. Dans le cortex préfrontal, pauvre en DAT, ce transporteur recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| H1 | ant | +++ | Sédation et prise de poids. |
| M1 | ant | +++ | Effets anticholinergiques, confusion chez le sujet âgé. |
| alpha1 | ant | +++ | Hypotension orthostatique, chutes. |

**Effets cliniques.**

- ↑ **sommeil** — Sommeil amélioré par le double blocage H1 et 5-HT2A. *(démontré chez l'humain)*
- ↑ **appetit** — Prise de poids, principalement H1. *(démontré chez l'humain)*

> **À retenir.** Un ISRS plus un antagoniste 5-HT2A : même renforcement sérotoninergique, tolérance opposée sur le sommeil et la sexualité, au prix des effets H1, M1 et alpha1.

### Mirtazapine
*Antidépresseur noradrénergique et sérotoninergique spécifique*

L'exemple le plus clair de prescription mécanistique : elle augmente la 5-HT sans toucher au SERT, puis bloque les récepteurs 5-HT2A, 5-HT2C et 5-HT3 pour que la 5-HT disponible n'agisse plus que sur le 5-HT1A.

**Dépendance à la dose.** À faible dose, l'antagonisme H1 domine et la sédation est maximale ; en montant, l'antagonisme alpha2 prend le dessus et la sédation diminue paradoxalement.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A post | ind | ++ | La 5-HT libérée, tous les autres récepteurs étant bloqués, agit de façon quasi sélective sur le 5-HT1A postsynaptique : c'est l'effet « 5-HT1A-like » décrit chez l'animal, bien que l'affinité directe pour le 1A soit faible. |
| 1A auto | ind | + | Pas d'inhibition du SERT, donc pas d'accumulation massive de 5-HT au raphé : le frein autorécepteur est contourné. C'est une explication avancée pour son délai d'action plus court. |
| 2A | ant | +++ | Blocage puissant : augmentation du sommeil lent profond, absence d'akathisie et d'anorgasmie. |
| 2C | ant | +++ | Deux conséquences opposées : levée du frein 5-HT2C sur les voies DA et NA préfrontales, utile sur l'humeur et l'anxiété, et stimulation de l'appétit, qui s'ajoute à l'effet H1. |
| 3 | ant | +++ | Pas de nausées en début de traitement, et effet antiémétique utilisable en pratique. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| alpha2 (auto et hétérorécepteurs) | ant | +++ | Mécanisme primaire : lève le frein alpha2 sur les neurones NA du locus coeruleus et sur les terminaisons 5-HT, augmentant les deux transmissions sans inhiber le moindre transporteur. |
| H1 | ant | +++ | Sédation et prise de poids ; l'affinité H1 est le meilleur prédicteur connu de la prise de poids sous psychotropes. |

**Effets cliniques.**

- ↑ **sommeil** — Endormissement rapide et sommeil lent profond augmenté, par H1 et 5-HT2A. *(démontré chez l'humain)*
- ↑ **appetit** — Augmentation nette de l'appétit et du poids, par H1 et 5-HT2C : un effet recherché en cas d'anorexie ou de dénutrition. *(démontré chez l'humain)*
- ↓ **anxiete** — Anxiolyse, attribuée au blocage 5-HT2 et 5-HT3. *(démontré chez l'humain)*
- ↓ **digestif** — Absence de nausées, et antiémétique par blocage 5-HT3. *(démontré chez l'humain)*
- ↑ **sexualite** — Pas de dysfonction sexuelle, le 5-HT2A étant bloqué : d'où son usage en relais ou en association après un ISRS. *(démontré chez l'humain)*

> **À retenir.** Augmenter la 5-HT puis fermer les mauvaises portes : la démonstration que le profil réceptoriel, et non la quantité de 5-HT, décide de la tolérance.

### Miansérine
*Antidépresseur tétracyclique*

Prédécesseur de la mirtazapine : même antagonisme alpha2, 5-HT2A, 5-HT2C et H1, mais sans blocage 5-HT3 significatif.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | +++ | Sommeil lent profond augmenté. |
| 2C | ant | ++ | Contribue à l'appétit et à la levée du frein DA et NA préfrontal. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| alpha2 | ant | +++ | Mécanisme primaire. |
| H1 | ant | +++ | Sédation marquée. |
| Hématologique | surveillance | — | Risque d'agranulocytose, à la différence de la mirtazapine : surveillance hématologique. |

**Effets cliniques.**

- ↑ **sommeil** — Sédation et amélioration du sommeil. *(démontré chez l'humain)*

> **À retenir.** La mirtazapine sans le 5-HT3 : nausées non prévenues, et surveillance hématologique.

### Vortioxétine
*Antidépresseur multimodal*

Le seul antidépresseur conçu pour agir simultanément sur le SERT et sur cinq récepteurs 5-HT : agoniste 1A, agoniste partiel 1B, antagoniste 1D, 3 et 7.

**Dépendance à la dose.** Au palier bas, seuls le SERT et le 5-HT3 sont occupés de façon notable ; au palier haut, l'ensemble des cibles l'est à un niveau fonctionnellement pertinent. C'est le seul antidépresseur dont le profil réceptoriel change vraiment avec la dose.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A post | ag | +++ | Agonisme direct, qui s'ajoute à la hausse de 5-HT : stimulation corticolimbique plus franche qu'avec un ISRS seul. |
| 1A auto | ag | ++ | L'autorécepteur est occupé lui aussi. L'occupation directe et continue est censée accélérer sa désensibilisation, et donc la levée du rétrocontrôle, mais l'avantage clinique en termes de délai n'est pas démontré. |
| 1B | ap | ++ | Agoniste partiel : quand la 5-HT est élevée, il se comporte en antagoniste fonctionnel de l'autorécepteur terminal et lève le second frein sur la libération. |
| 3 | ant | +++ | Cible probablement centrale du profil : le blocage lève l'excitation 5-HT3 des interneurones GABA, ce qui désinhibe les neurones pyramidaux et augmente l'effet du blocage du SERT sur la 5-HT extracellulaire. Attention : malgré ce blocage, les nausées restent l'effet indésirable le plus fréquent, et elles sont dose-dépendantes. |
| 7 | ant | ++ | Antagonisme 5-HT7, associé chez l'animal à un effet antidépresseur propre et à une normalisation de l'architecture du sommeil. |
| 2A | ind | + | Stimulation indirecte seulement, et modeste : peu de dysfonction sexuelle et peu de troubles du sommeil comparés aux ISRS. |
| 2C | ind | + | Stimulation indirecte modeste. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Occupation forte sur toute la plage de doses cliniques. |
| 5-HT1D | ant | ++ | Hors du périmètre du modèle : autre autorécepteur terminal, même logique de levée de frein. |

**Effets cliniques.**

- ↑ **cognition** — Amélioration de mesures cognitives supérieure au placebo dans deux études contrôlées, en critère prédéfini — le seul antidépresseur à disposer de cette démonstration. *(démontré chez l'humain)*
- ↑ **humeur** — Effet antidépresseur démontré contre placebo dans huit études sur onze. *(démontré chez l'humain)*
- ↑ **digestif** — Nausées, effet indésirable le plus fréquent, dose-dépendant, malgré l'antagonisme 5-HT3. *(démontré chez l'humain)*
- ↓ **sexualite** — Faible incidence de dysfonction sexuelle, rapportée à la modulation réceptorielle. *(démontré chez l'humain)*
- ↑ **sommeil** — Peu de perturbation du sommeil, contrairement aux ISRS. *(démontré chez l'humain)*

> **À retenir.** Un ISRS auquel on a ajouté un agonisme 1A, une levée du frein 1B et un blocage 3 et 7 : le profil le plus « raisonné » de la classe, avec la cognition comme différence démontrée.

### Trazodone
*Antagoniste 5-HT2 et inhibiteur de la recapture*

Le cas d'école de la pharmacologie dépendante de la dose : hypnotique à faible dose par blocage 5-HT2A, H1 et alpha1, antidépresseur seulement quand la dose devient suffisante pour inhiber le SERT.

**Dépendance à la dose.** À faible dose, seuls le 5-HT2A, le H1 et l'alpha1 sont occupés : c'est un hypnotique. L'inhibition du SERT, et donc l'effet antidépresseur, ne s'obtient qu'aux doses nettement plus élevées. Prescrire la dose hypnotique en attendant un effet antidépresseur est l'erreur la plus courante.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | +++ | Occupé dès les doses les plus basses : augmentation du sommeil lent profond sans effet myorelaxant ni dépendance, et absence de dysfonction sexuelle. |
| 2C | ant | ++ | Blocage 5-HT2C, mais à nuancer : le métabolite mCPP est lui-même un agoniste 5-HT2C, ce qui peut produire anxiété ou céphalées, surtout si le métabolisme est ralenti. |
| 1A auto | ind | ++ | Seulement aux doses antidépressives, quand le SERT est réellement inhibé. |
| 1A post | ind | ++ | Idem : versant thérapeutique aux doses hautes. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | ++ | Affinité modérée : il faut une dose élevée pour une occupation utile. |
| H1 | ant | +++ | Sédation, occupé dès les faibles doses. |
| alpha1 | ant | +++ | Hypotension orthostatique et chutes chez le sujet âgé ; priapisme, rare mais caractéristique. |

**Effets cliniques.**

- ↑ **sommeil** — Amélioration de l'insomnie, en particulier associée à la dépression, sans tolérance ni dépendance. *(démontré chez l'humain)*
- ↑ **humeur** — Efficacité antidépresseur comparable aux tricycliques et aux antidépresseurs de seconde génération, aux doses adéquates. *(démontré chez l'humain)*
- ↑ **sexualite** — Pas de dysfonction sexuelle ; risque distinct et rare de priapisme, d'origine alpha1. *(démontré chez l'humain)*
- ↑ **appetit** — Globalement neutre sur le poids, malgré le blocage H1. *(démontré chez l'humain)*

> **À retenir.** Une molécule, deux médicaments : hypnotique à faible dose, antidépresseur à dose haute.

### Agomélatine
*Agoniste mélatoninergique et antagoniste 5-HT2C*

Pas d'action sur le SERT du tout : l'effet antidépresseur est attribué à la synergie entre l'agonisme MT1 et MT2 et le blocage 5-HT2C.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2C | ant | +++ | Seule action 5-HT du profil : lève le frein 5-HT2C sur les voies DA et NA du cortex frontal. Chez l'animal, ni le blocage 5-HT2C seul ni la mélatonine seule ne reproduisent les effets cellulaires de l'agomélatine — la synergie des deux est nécessaire. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| MT1 et MT2 | ag | +++ | Resynchronisation des rythmes circadiens, amélioration du sommeil sans sédation diurne. |
| Hépatique | surveillance | — | Hors pharmacologie réceptorielle : surveillance des transaminases imposée par le RCP. |

**Effets cliniques.**

- ↑ **sommeil** — Sommeil amélioré sans somnolence diurne. *(démontré chez l'humain)*
- ↑ **humeur** — Effet antidépresseur établi contre placebo dans trois essais. *(démontré chez l'humain)*
- ↑ **sexualite** — Pas de dysfonction sexuelle : aucun récepteur 5-HT2A n'est stimulé puisque la 5-HT synaptique n'augmente pas. *(démontré chez l'humain)*
- = **appetit** — Pas de prise de poids, et pas de syndrome d'arrêt. *(démontré chez l'humain)*

> **À retenir.** Un antidépresseur qui ne touche pas au SERT : la preuve qu'on peut traiter la dépression en agissant sur les récepteurs et les rythmes, sans augmenter la 5-HT partout.

### Vilazodone
*ISRS et agoniste partiel 5-HT1A*

Inhibition du SERT plus agonisme partiel 5-HT1A dans la même molécule, pour limiter le rétrocontrôle autorécepteur dès le début du traitement.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A auto | ap | +++ | Logique de conception : occuper l'autorécepteur avec un agoniste partiel limite l'inhibition induite par la 5-HT accumulée, comme le fait l'adjonction de pindolol. |
| 1A post | ap | ++ | Versant thérapeutique attendu. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Profil ISRS. |

**Effets cliniques.**

- ↑ **humeur** — Supériorité sur le placebo démontrée seulement au palier haut, après deux études de phase II négatives. *(démontré chez l'humain)*
- ↑ **digestif** — Effets digestifs limitants, fenêtre thérapeutique étroite ; prise alimentaire indispensable à la biodisponibilité. *(démontré chez l'humain)*

> **À retenir.** Belle idée mécanistique, bénéfice clinique sur les autres antidépresseurs non démontré à ce jour.

### Buspirone
*Anxiolytique agoniste partiel 5-HT1A*

Le seul anxiolytique purement sérotoninergique de pratique courante, et le meilleur outil pédagogique pour séparer autorécepteur et récepteur postsynaptique.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A auto | ag | +++ | Se comporte fonctionnellement comme un agoniste plein sur l'autorécepteur, dont la réserve de récepteurs est grande : en aigu, la décharge des neurones 5-HT baisse. C'est précisément ce qui retarde son effet. |
| 1A post | ap | ++ | Agoniste seulement partiel en postsynaptique : l'effet anxiolytique n'apparaît qu'après désensibilisation de l'autorécepteur, d'où un délai de l'ordre de deux semaines. |

**Effets cliniques.**

- ↓ **anxiete** — Anxiolyse sans sédation, sans myorelaxation et sans dépendance, mais retardée : inutilisable en « si besoin ». *(démontré chez l'humain)*
- ↑ **humeur** — Utilisé en potentialisation d'un antidépresseur dans la dépression résistante. *(démontré chez l'humain)*
- ↑ **digestif** — Effets digestifs liés à l'agonisme 5-HT1A périphérique, qui ont limité le développement de cette classe. *(démontré chez l'humain)*

> **À retenir.** Agoniste plein sur l'autorécepteur, partiel en postsynaptique : la même molécule inhibe puis stimule le système, et c'est tout le sens du délai d'action.

### Quétiapine et norquétiapine
*Antipsychotique de seconde génération*

Trois médicaments en un, selon la dose : hypnotique, antidépresseur puis antipsychotique. Le métabolite norquétiapine porte une part essentielle de l'effet thymique.

**Dépendance à la dose.** Au palier bas, l'antagonisme H1 domine : c'est un hypnotique. Au palier intermédiaire, l'inhibition du NET par la norquétiapine, l'agonisme 5-HT1A et l'antagonisme 5-HT2C et 5-HT7 donnent l'effet antidépresseur. Il faut le palier haut pour une occupation D2 antipsychotique.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | +++ | Antagonisme marqué, bien supérieur au D2 : très peu d'effets extrapyramidaux, sommeil lent profond augmenté. |
| 1A post | ap | ++ | La quétiapine et la norquétiapine sont toutes deux agonistes au 5-HT1A ; chez le rat, l'effet anxiolytique de la norquétiapine est aboli par un antagoniste 5-HT1A sélectif, ce qui désigne ce récepteur comme un médiateur de l'effet anxiolytique. |
| 2C | ant | ++ | Porté par la norquétiapine : levée du frein DA et NA préfrontal, et contribution à la prise de poids. |
| 7 | ant | ++ | Antagonisme 5-HT7, cohérent avec l'efficacité dans la dépression bipolaire. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| H1 | ant | +++ | Sédation, occupée dès le palier le plus bas ; principal moteur de la prise de poids. |
| NET | inhibiteur | +++ | Propriété de la norquétiapine seule, d'une puissance équivalente à celle des antidépresseurs établis, avec une occupation NET significative aux doses comportementalement actives. La quétiapine mère est inactive sur le NET. Dans le cortex préfrontal, pauvre en DAT, ce transporteur recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| D2 | ant | ++ | Affinité D2 faible, avec dissociation rapide : occupation antipsychotique seulement au palier haut. |
| alpha1 | ant | ++ | Hypotension orthostatique, titration nécessaire. |

**Effets cliniques.**

- ↑ **sommeil** — Sédation marquée dès les faibles doses, par H1 et 5-HT2A. *(démontré chez l'humain)*
- ↑ **humeur** — Efficacité en monothérapie dans la dépression bipolaire et la dépression caractérisée, rapportée à l'inhibition du NET par la norquétiapine et à l'agonisme 5-HT1A. *(démontré chez l'humain)*
- ↓ **anxiete** — Effet anxiolytique, 5-HT1A-dépendant chez l'animal ; efficacité établie dans le trouble anxieux généralisé. *(démontré chez l'humain)*
- ↑ **appetit** — Prise de poids et risque métabolique, principalement H1, avec contribution 5-HT2C. *(démontré chez l'humain)*
- = **moteur** — Très peu d'effets extrapyramidaux : rapport 5-HT2A sur D2 élevé et dissociation rapide du D2. *(démontré chez l'humain)*

> **À retenir.** Demander à la quétiapine un effet antipsychotique au palier hypnotique, ou l'inverse, c'est se tromper de médicament.

### Aripiprazole
*Antipsychotique agoniste partiel dopaminergique*

Agoniste partiel D2 fonctionnellement sélectif, agoniste partiel 5-HT1A et antagoniste 5-HT2A : stabilise la dopamine au lieu de la bloquer.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A post | ap | ++ | Contribue à l'effet antidépresseur en adjonction et à l'action sur les symptômes négatifs ; sans doute un facteur du faible taux d'effets extrapyramidaux. |
| 2A | ant | ++ | Blocage qui désinhibe les voies DA nigrostriées, limitant les effets extrapyramidaux. |
| 2C | ap | + | Action faible, cohérente avec sa quasi-neutralité pondérale. |
| 7 | ant | + | Antagonisme modeste. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D2 et D3 | ap | +++ | Pas un simple agoniste partiel : ligand fonctionnellement sélectif, qui active différemment les voies de signalisation du D2 (AMPc, MAPK, acide arachidonique) et n'internalise pas le récepteur. D'où un comportement variable selon la région et le système étudiés. |
| H1 | ant | + | Faible : peu de sédation et peu de prise de poids. |

**Effets cliniques.**

- ↓ **perception** — Effet antipsychotique sans blocage D2 complet. *(démontré chez l'humain)*
- ↑ **moteur** — Akathisie, effet indésirable caractéristique de l'agonisme partiel D2, à distinguer d'un syndrome extrapyramidal classique. *(démontré chez l'humain)*
- = **appetit** — Profil métabolique favorable : faible affinité H1 et action 5-HT2C limitée. *(démontré chez l'humain)*
- ↑ **humeur** — Efficacité démontrée en adjonction dans la dépression. *(démontré chez l'humain)*

> **À retenir.** Agoniste partiel D2, mais surtout ligand fonctionnellement sélectif : l'effet dépend de la voie de signalisation et de la région, pas d'un simple pourcentage d'activité intrinsèque.

### Brexpiprazole
*Modulateur de l'activité sérotonine-dopamine*

Rééquilibrage de l'aripiprazole vers la sérotonine : agonisme partiel 5-HT1A plus marqué et antagonisme 5-HT2A puissant, pour une activité intrinsèque D2 plus faible.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A post | ap | +++ | Composante majeure du profil. Chez le rat, la correction par le brexpiprazole du déficit cognitif induit par la phencyclidine est annulée par un antagoniste 5-HT1A sélectif, ce qui en fait un médiateur direct de l'effet procognitif. |
| 2A | ant | +++ | Antagonisme puissant, qui concourt à l'effet procognitif et au faible risque extrapyramidal. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D2 et D3 | ap | +++ | Activité intrinsèque plus faible que l'aripiprazole : moins d'akathisie. |
| alpha1B et alpha2C | ant | ++ | Antagonisme adrénergique puissant, qui participe au profil. |
| H1 | ant | ++ | Plus sédatif et plus pourvoyeur de poids que l'aripiprazole. |

**Effets cliniques.**

- ↑ **cognition** — Effets procognitifs dans des modèles animaux pertinents, supérieurs à ceux de l'aripiprazole ; la transposition clinique reste à établir. *(mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail)*
- = **moteur** — Catalepsie seulement bien au-delà des occupations D2 cliniquement pertinentes : faible risque extrapyramidal. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **perception** — Effet antipsychotique établi. *(démontré chez l'humain)*

> **À retenir.** Un aripiprazole « adouci » sur la dopamine et renforcé sur la sérotonine : moins d'akathisie, plus de sédation et de poids.

### Cariprazine
*Agoniste partiel D3 préférentiel*

Seule molécule de la classe à privilégier le récepteur D3 sur le D2, avec un agonisme partiel 5-HT1A : d'où l'intérêt sur les symptômes négatifs et l'anhédonie.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A post | ap | ++ | Composante sérotoninergique du profil. |
| 2A | ant | + | Antagonisme faible par rapport aux autres antipsychotiques de seconde génération. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D3 puis D2 | ap | +++ | Mécanisme principal. Chez la souris invalidée pour le D3, l'effet antianhédonique de la cariprazine disparaît, alors qu'il persiste chez l'animal sauvage : la voie D3 est nécessaire. |
| 5-HT2B | ant | ++ | Hors du périmètre du modèle, mais pertinent pour la sécurité valvulaire. |

**Effets cliniques.**

- ↑ **humeur** — Effet antianhédonique et anxiolytique dans le stress chronique chez l'animal, D3-dépendant ; efficacité clinique établie dans la schizophrénie, la manie et la dépression bipolaire. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **moteur** — Akathisie, comme avec les autres agonistes partiels D2. *(démontré chez l'humain)*

> **À retenir.** La seule molécule où l'argument n'est pas 5-HT mais D3 : symptômes négatifs et anhédonie.

### Lurasidone
*Antipsychotique de seconde génération*

Le profil 5-HT7 le plus net de la classe : antagoniste D2, 5-HT2A et 5-HT7 puissant, agoniste partiel 5-HT1A, avec une affinité H1 et muscarinique négligeable.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 7 | ant | +++ | Antagonisme 5-HT7 puissant, démontré dans les tests fonctionnels in vitro : c'est l'explication avancée de son efficacité dans la dépression bipolaire et de ses effets de type antidépresseur et anxiolytique chez l'animal. |
| 2A | ant | +++ | Forte affinité, d'où le faible risque extrapyramidal. |
| 1A post | ap | ++ | Agoniste partiel démontré en test fonctionnel : contribue aux effets sur l'humeur et la cognition. |
| 2C | ant | + | Affinité faible : c'est un des motifs de sa neutralité pondérale. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D2 | ant | +++ | Antagoniste, non agoniste partiel. |
| H1 et muscariniques | — | — | Affinité négligeable : ni sédation marquée, ni effet anticholinergique, ni prise de poids notable. |
| alpha2C | ant | ++ | Contribue à l'augmentation du renouvellement de la dopamine dans le cortex frontal, préférentiellement au striatum. |

**Effets cliniques.**

- ↑ **humeur** — Efficacité dans la dépression bipolaire ; chez l'animal, amélioration dans les modèles d'anxiété et de dépression. *(démontré chez l'humain)*
- = **appetit** — Profil métabolique favorable, cohérent avec l'absence d'affinité H1 et la faible affinité 5-HT2C. *(démontré chez l'humain)*
- = **sommeil** — Peu de sédation ; akathisie en revanche fréquente. *(démontré chez l'humain)*

> **À retenir.** L'antipsychotique à choisir pour illustrer le 5-HT7 : effet thymique sans coût métabolique.

### Olanzapine
*Antipsychotique de seconde génération*

Profil très large, calqué sur celui de la clozapine : forte affinité pour D1, D2, D4, 5-HT2A, 5-HT2C, 5-HT3, alpha1, H1 et cinq sous-types muscariniques.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | +++ | Forte affinité, supérieure au D2 : faible risque extrapyramidal, sommeil lent profond augmenté. |
| 2C | ant | +++ | Forte affinité : facteur majeur de la prise de poids, avec le H1. L'allèle -759C du gène HTR2C, associé à une moindre expression du récepteur, est lié à la prise de poids sous antipsychotique. |
| 3 | ant | ++ | Blocage 5-HT3, qui sous-tend son usage antiémétique hors psychiatrie. |
| 1A post | — | — | Affinité relativement faible pour les récepteurs 5-HT1. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| H1 | ant | +++ | Déterminant principal de la prise de poids : l'affinité H1 classe correctement les antipsychotiques entre ceux qui font prendre du poids et les autres, et l'effet orexigène passe par l'activation de l'AMP-kinase hypothalamique, abolie chez la souris sans récepteur H1. |
| D2 | ant | ++ | Occupation suffisante pour l'effet antipsychotique, avec peu d'effets extrapyramidaux. |
| M1 à M5 | ant | +++ | Effets anticholinergiques, constipation, troubles cognitifs. |

**Effets cliniques.**

- ↑ **appetit** — Prise de poids et syndrome métabolique parmi les plus marqués de la classe : H1 et 5-HT2C. *(démontré chez l'humain)*
- ↓ **perception** — Efficacité antipsychotique élevée. *(démontré chez l'humain)*
- ↑ **sommeil** — Sédation marquée. *(démontré chez l'humain)*

> **À retenir.** Efficace et bien toléré sur le plan moteur, au prix d'un coût métabolique prévisible depuis le profil H1 et 5-HT2C.

### Clozapine
*Antipsychotique de seconde génération, résistance thérapeutique*

Le profil le plus large de la pharmacopée psychiatrique, avec une affinité D2 faible : la référence à laquelle tous les autres ont été comparés.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | +++ | Blocage puissant, avec une affinité D2 faible : rapport 5-HT2A sur D2 très élevé, à l'origine du concept d'antipsychotique « atypique ». |
| 2C | ai | +++ | Au-delà du simple blocage : agoniste inverse au 5-HT2C, c'est-à-dire qu'il abaisse l'activité constitutive du récepteur sous son niveau basal. Contribue à l'effet thymique et à la prise de poids. |
| 1A post | ag | ++ | Malgré une affinité in vitro modérée, la clozapine se comporte in vivo comme un agoniste fonctionnel du 5-HT1A : la stimulation du 5-HT1A cortical active la voie mésocorticale et augmente la dopamine préfrontale, ce qui est une des explications de son effet sur les symptômes négatifs et les déficits cognitifs. |
| 3 | ant | ++ | Blocage 5-HT3. |
| 7 | ant | ++ | Affinité 5-HT7 notable, une des premières décrites pour un antipsychotique. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D4 plus que D2 | ant | ++ | Affinité D4 supérieure à l'affinité D2, et affinité D2 globalement faible. |
| H1 | ant | +++ | Occupation H1 prédominante : sédation et prise de poids majeures. |
| Muscariniques | mixte | +++ | Occupation muscarinique d'une puissance comparable au D2 ; antagonisme M1 et agonisme partiel M4, ce dernier expliquant l'hypersialorrhée paradoxale. |
| alpha1 | ant | +++ | Hypotension, titration lente obligatoire. |
| Hématologique | surveillance | — | Agranulocytose : surveillance de la numération imposée. |

**Effets cliniques.**

- ↓ **perception** — Seul antipsychotique dont la supériorité dans la schizophrénie résistante est établie. *(démontré chez l'humain)*
- ↑ **appetit** — Prise de poids majeure : H1 et 5-HT2C. *(démontré chez l'humain)*
- ↑ **cognition** — Effet sur les symptômes négatifs et la cognition, rapporté à l'agonisme fonctionnel 5-HT1A préfrontal. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- = **moteur** — Pratiquement pas d'effets extrapyramidaux : affinité D2 faible. *(démontré chez l'humain)*

> **À retenir.** Faible blocage D2, blocage 5-HT2A et 5-HT2C massif, agonisme fonctionnel 5-HT1A : l'inverse du modèle dopaminergique pur, et la seule molécule efficace dans la résistance.

### Rispéridone et palipéridone
*Antipsychotique de seconde génération*

Le rapport 5-HT2A sur D2 le plus net après l'ORG-5222, avec une occupation D2 progressive : efficace sur les symptômes positifs, mais hyperprolactinémiant.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | +++ | Affinité subnanomolaire pour le 5-HT2A humain, et rapport de puissance in vivo 5-HT2A sur D2 de l'ordre de vingt. Ce blocage prédominant est considéré comme un facteur de l'effet sur les symptômes négatifs et du faible risque extrapyramidal aux doses modérées. |
| 2C | ant | ++ | Affinité modérée : prise de poids intermédiaire. |
| 7 | ant | ++ | Affinité 5-HT7 notable. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D2 | ant | +++ | Occupation D2 plus graduelle que celle des autres antipsychotiques de l'étude de référence ; au-delà d'un certain palier, les effets extrapyramidaux et l'hyperprolactinémie apparaissent. Le métabolite actif 9-OH-rispéridone, la palipéridone, a le même profil. |
| alpha1 et alpha2 | ant | ++ | Hypotension orthostatique. |
| H1 | ant | ++ | Sédation et poids intermédiaires. |

**Effets cliniques.**

- ↓ **perception** — Efficacité antipsychotique élevée. *(démontré chez l'humain)*
- ↑ **moteur** — Effets extrapyramidaux dose-dépendants : « atypique » seulement en deçà d'un certain palier d'occupation D2. *(démontré chez l'humain)*
- ↓ **sexualite** — Hyperprolactinémie : baisse de libido, galactorrhée, aménorrhée. *(démontré chez l'humain)*

> **À retenir.** Son atypicité est dose-dépendante : au-delà du seuil d'occupation D2, elle se comporte comme un antipsychotique de première génération.

### Amisulpride
*Benzamide, antagoniste D2 et D3*

Réputé antagoniste dopaminergique pur, c'est en réalité un antagoniste 5-HT7 puissant, et c'est cette propriété qui porte son effet antidépresseur.

**Dépendance à la dose.** À faible dose, le blocage préférentiel des autorécepteurs dopaminergiques présynaptiques et l'antagonisme 5-HT7 dominent : c'est le registre antidépresseur et « désinhibiteur ». L'effet antipsychotique demande des doses nettement plus élevées.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 7 | ant | +++ | Antagoniste compétitif réversible du 5-HT7a, avec une affinité du même ordre que celle pour le D2 et le D3. Démonstration décisive : chez la souris invalidée pour le 5-HT7, l'effet de type antidépresseur de l'amisulpride disparaît complètement, alors qu'il est net chez l'animal sauvage. Les autres benzamides (sulpiride, raclopride, rémoxipride, métoclopramide), de profil dopaminergique comparable, ne se lient pas au 5-HT7 et n'ont pas cet effet. |
| 2A | — | — | Affinité 5-HT2A très faible : c'est le paradoxe de l'amisulpride, « typique » sur le papier mais « atypique » en clinique. |
| 2C | — | — | Pas d'affinité mesurable : pas de prise de poids d'origine 5-HT2C. |
| 1A post | — | — | Pas d'affinité mesurable. |
| 3 | — | — | Pas d'affinité mesurable. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D2 et D3 | ant | +++ | Antagoniste sélectif et puissant, avec une préférence limbique par rapport au striatum. |
| 5-HT2B | ant | +++ | Cible non décrite auparavant, mise en évidence dans le même criblage. Antagoniste, donc a priori sans risque valvulaire, contrairement aux agonistes 5-HT2B. |
| H1, muscariniques, alpha1, transporteurs | — | — | Aucune affinité mesurable : pas de sédation, pas d'effet anticholinergique, pas de prise de poids d'origine H1. |

**Effets cliniques.**

- ↑ **humeur** — Efficacité antidépressive établie chez l'humain dans la dysthymie et la dépression caractérisée, à dose basse ; le mécanisme en est l'antagonisme 5-HT7, non le blocage D2 et D3. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **perception** — Efficacité antipsychotique élevée, du niveau de la clozapine, de la rispéridone et de l'olanzapine dans les méta-analyses. *(démontré chez l'humain)*
- ↓ **sexualite** — Hyperprolactinémie importante, liée au blocage D2 et D3. *(démontré chez l'humain)*
- = **appetit** — Pas de prise de poids d'origine réceptorielle : ni H1 ni 5-HT2C. *(démontré chez l'humain)*

> **À retenir.** L'exemple à montrer aux internes : un médicament dit « purement dopaminergique » dont l'effet antidépresseur est en fait sérotoninergique, sur le 5-HT7.

### Halopéridol
*Antipsychotique de première génération*

Comparateur du modèle : forte affinité D2, affinité 5-HT2A faible. C'est l'absence de blocage 5-HT2A qui explique les effets extrapyramidaux.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | + | Affinité 5-HT2A inférieure à l'affinité D2, à l'inverse de tous les antipsychotiques de seconde génération : rien ne vient désinhiber les voies DA nigrostriées. |
| 2C | — | — | Pas d'action notable : pas de prise de poids d'origine 5-HT2C. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D2 | ant | +++ | Blocage D2 puissant, sans contrepoids sérotoninergique. |
| H1 | ant | + | Faible : pas de prise de poids notable. |

**Effets cliniques.**

- ↑ **moteur** — Syndrome extrapyramidal et dyskinésies tardives : le blocage D2 n'est pas compensé par un blocage 5-HT2A. *(démontré chez l'humain)*
- ↓ **perception** — Effet antipsychotique puissant sur les symptômes positifs. *(démontré chez l'humain)*
- ↓ **sexualite** — Hyperprolactinémie marquée. *(démontré chez l'humain)*

> **À retenir.** Le témoin négatif du modèle : sans blocage 5-HT2A, le blocage D2 coûte le système moteur.

### Pimavansérine
*Agoniste inverse sélectif 5-HT2A*

Le seul antipsychotique sans aucune action dopaminergique : il traite la psychose en abaissant l'activité du 5-HT2A sous son niveau basal.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ai | +++ | Agoniste inverse sélectif : il ne se contente pas de bloquer, il réduit l'activité constitutive du récepteur. Démonstration clinique sur six semaines contre placebo dans la psychose de la maladie de Parkinson, sans aggravation de la fonction motrice, alors même qu'aucun traitement antipsychotique concomitant n'était autorisé. |
| 2C | ai | + | Action 5-HT2C accessoire. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D2 | — | — | Aucune action dopaminergique : c'est tout l'intérêt chez le parkinsonien. |

**Effets cliniques.**

- ↓ **perception** — Réduction des hallucinations et des idées délirantes de la maladie de Parkinson, significative contre placebo, avec une taille d'effet moyenne. *(démontré chez l'humain)*
- = **moteur** — Pas d'aggravation motrice : la preuve la plus directe qu'on peut traiter une psychose sans toucher à la dopamine. *(démontré chez l'humain)*

> **À retenir.** La démonstration clinique que le 5-HT2A suffit, à lui seul, à porter un effet antipsychotique.

### Cyproheptadine
*Antagoniste 5-HT2 et antihistaminique*

Antagoniste 5-HT2A et 5-HT2C plus H1 : utilisé comme antidote, pour corriger l'anorgasmie des ISRS et dans le syndrome sérotoninergique.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | +++ | Blocage qui lève l'effet 5-HT2A : base pharmacologique de son usage dans le syndrome sérotoninergique et dans l'anorgasmie induite par les ISRS. |
| 2C | ant | +++ | Blocage qui, avec le H1, stimule l'appétit. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| H1 | ant | +++ | Sédation et stimulation de l'appétit. |

**Effets cliniques.**

- ↑ **sexualite** — Correction de l'anorgasmie induite par les ISRS, par blocage 5-HT2A ; attention, peut aussi lever l'effet antidépresseur. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **appetit** — Stimulation de l'appétit, 5-HT2C et H1. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** L'antidote qui démontre le mécanisme : bloquer le 5-HT2A corrige l'effet sexuel des ISRS.

## Niveaux de preuve

- **prouve** : Démontré chez l'humain (essais contrôlés ou données d'occupation)
- **quasi prouve** : Mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise
- **mecanistique** : Mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail

## Références

Tous les DOI ont été résolus et comparés à l'enregistrement Crossref (titre, premier auteur, année) ; aucun article n'est rétracté. Trois références anciennes n'ont pas de DOI et sont identifiées par leur PMID. Sauf mention contraire, les articles ont été lus au niveau du résumé, pas du texte intégral.

- `abbas2009` Abbas AI, Hedlund PB, Huang XP, Tran TB, Meltzer HY, Roth BL. Amisulpride is a potent 5-HT7 antagonist: relevance for antidepressant actions in vivo. Psychopharmacology (Berl). 2009;205(1):119-28. [DOI](https://doi.org/10.1007/s00213-009-1521-8) *(lu en entier (texte intégral PubMed Central))*
- `bagdy2001` Bagdy G, Graf M, Anheuer ZE, Modos EA, Kantor S. Anxiety-like effects induced by acute fluoxetine, sertraline or m-CPP treatment are reversed by pretreatment with the 5-HT2C receptor antagonist SB-242084 but not the 5-HT1A receptor antagonist WAY-100635. Int J Neuropsychopharmacol. 2001;4(4):399-408. [DOI](https://doi.org/10.1017/S1461145701002632) *(résumé seulement (non lu en entier))*
- `buckland2005` Buckland PR, Hoogendoorn B, Guy CA, et al. Low gene expression conferred by association of an allele of the 5-HT2C receptor gene with antipsychotic-induced weight gain. Am J Psychiatry. 2005;162(3):613-5. [DOI](https://doi.org/10.1176/appi.ajp.162.3.613) *(résumé seulement (non lu en entier))*
- `bymaster1996` Bymaster FP, Calligaro DO, Falcone JF, et al. Radioreceptor binding profile of the atypical antipsychotic olanzapine. Neuropsychopharmacology. 1996;14(2):87-96. [DOI](https://doi.org/10.1016/0893-133X%2894%2900129-N) *(résumé seulement (non lu en entier))*
- `cass1995` Cass WA, Gerhardt GA. In vivo assessment of dopamine uptake in rat medial prefrontal cortex: comparison with dorsal striatum and nucleus accumbens. J Neurochem. 1995;65(1):201-7. [DOI](https://doi.org/10.1046/j.1471-4159.1995.65010201.x) *(résumé seulement (non lu en entier))*
- `celada2013` Celada P, Bortolozzi A, Artigas F. Serotonin 5-HT1A receptors as targets for agents to treat psychiatric disorders: rationale and current status of research. CNS Drugs. 2013;27(9):703-16. [DOI](https://doi.org/10.1007/s40263-013-0071-0) *(résumé seulement (non lu en entier))*
- `chembl2026` ChEMBL v34 (EMBL-EBI), entrées « mechanism of action » curées à partir des notices DailyMed. Consultée le 18/12/2026. *(base de données, non un article)*
- `cross2016` Cross AJ, Widzowski D, Maciag C, et al. Quetiapine and its metabolite norquetiapine: translation from in vitro pharmacology to in vivo efficacy in rodent models. Br J Pharmacol. 2016;173(1):155-66. [DOI](https://doi.org/10.1111/bph.13346) *(résumé seulement (non lu en entier))*
- `cummings2014` Cummings J, Isaacson S, Mills R, et al. Pimavanserin for patients with Parkinson's disease psychosis: a randomised, placebo-controlled phase 3 trial. Lancet. 2014;383(9916):533-40. [DOI](https://doi.org/10.1016/S0140-6736%2813%2962106-6) *(résumé seulement (non lu en entier))* — Une correction est publiée (Lancet. 2014;384(9937):28).
- `cuomo2019` Cuomo A, Ballerini A, Bruni AC, et al. Clinical guidance for the use of trazodone in major depressive disorder and concomitant conditions: pharmacology and clinical practice. Riv Psichiatr. 2019;54(4):137-149. [DOI](https://doi.org/10.1708/3202.31796) *(résumé seulement (non lu en entier))*
- `david2016` David DJ, Tritschler L, Guilloux JP, Gardier AM, Sanchez C, Gaillard R. Propriétés pharmacologiques de la vortioxétine et leurs conséquences précliniques. Encephale. 2016;42(1 Suppl 1):1S12-23. [DOI](https://doi.org/10.1016/S0013-7006%2816%2930015-X) *(résumé seulement (non lu en entier))*
- `deboer1996` de Boer T. The pharmacologic profile of mirtazapine. J Clin Psychiatry. 1996;57 Suppl 4:19-25. [PubMed](https://pubmed.ncbi.nlm.nih.gov/8636062/) *(résumé seulement (non lu en entier) ; sans DOI, identifié par son PMID)*
- `dubovsky2009` Dubovsky SL, Warren C. Agomelatine, a melatonin agonist with antidepressant properties. Expert Opin Investig Drugs. 2009;18(10):1533-40. [DOI](https://doi.org/10.1517/13543780903292634) *(résumé seulement (non lu en entier))*
- `duric2017` Duric V, Banasr M, Franklin T, et al. Cariprazine exhibits anxiolytic and dopamine D3 receptor-dependent antidepressant effects in the chronic stress model. Int J Neuropsychopharmacol. 2017;20(10):788-796. [DOI](https://doi.org/10.1093/ijnp/pyx038) *(résumé seulement (non lu en entier))*
- `ferrescoy2013` Ferrés-Coy A, Santana N, Castañé A, et al. Acute 5-HT1A autoreceptor knockdown increases antidepressant responses and serotonin release in stressful conditions. Psychopharmacology (Berl). 2013;225(1):61-74. [DOI](https://doi.org/10.1007/s00213-012-2795-9) *(résumé seulement (non lu en entier))*
- `guay2012` Guay DR. Vilazodone hydrochloride, a combined SSRI and 5-HT1A receptor agonist for major depressive disorder. Consult Pharm. 2012;27(12):857-67. [DOI](https://doi.org/10.4140/TCP.n.2012.857) *(résumé seulement (non lu en entier))*
- `ishibashi2010` Ishibashi T, Horisawa T, Tokuda K, et al. Pharmacological profile of lurasidone, a novel antipsychotic agent with potent 5-HT7 and 5-HT1A receptor activity. J Pharmacol Exp Ther. 2010;334(1):171-81. [DOI](https://doi.org/10.1124/jpet.110.167346) *(résumé seulement (non lu en entier))*
- `kim2007` Kim SF, Huang AS, Snowman AM, Teuscher C, Snyder SH. Antipsychotic drug-induced weight gain mediated by histamine H1 receptor-linked activation of hypothalamic AMP-kinase. Proc Natl Acad Sci U S A. 2007;104(9):3456-9. [DOI](https://doi.org/10.1073/pnas.0611417104) *(résumé seulement (non lu en entier))*
- `kroeze2003` Kroeze WK, Hufeisen SJ, Popadak BA, et al. H1-histamine receptor affinity predicts short-term weight gain for typical and atypical antipsychotic drugs. Neuropsychopharmacology. 2003;28(3):519-26. [DOI](https://doi.org/10.1038/sj.npp.1300027) *(résumé seulement (non lu en entier))*
- `maeda2014` Maeda K, Lerdrup L, Sugino H, et al. Brexpiprazole II: antipsychotic-like and procognitive effects of a novel serotonin-dopamine activity modulator. J Pharmacol Exp Ther. 2014;350(3):605-14. [DOI](https://doi.org/10.1124/jpet.114.213819) *(résumé seulement (non lu en entier))* — Un erratum est publié (J Pharmacol Exp Ther. 2014;351(3):686-7) : aucune valeur chiffrée de cet article n'est reprise dans la base.
- `owens1997` Owens MJ, Morgan WN, Plott SJ, Nemeroff CB. Neurotransmitter receptor and transporter binding profile of antidepressants and their metabolites. J Pharmacol Exp Ther. 1997;283(3):1305-22. [PubMed](https://pubmed.ncbi.nlm.nih.gov/9400006/) *(résumé seulement (non lu en entier) ; sans DOI, identifié par son PMID)*
- `palvimaki1998` Pälvimäki EP, Majasuo H, Kuoppamäki M, Männistö PT, Syvälahti E, Hietala J. Deramciclane, a putative anxiolytic drug, is a serotonin 5-HT2C receptor inverse agonist but fails to induce 5-HT2C receptor down-regulation. Psychopharmacology (Berl). 1998;136(2):99-104. [DOI](https://doi.org/10.1007/s002130050544) *(résumé seulement (non lu en entier) ; citée pour le concept d'agonisme inverse au 5-HT2C)*
- `prieto2010` Prieto E, Micó JA, Meana JJ, Majadas S. Neurobiological bases of quetiapine antidepressant effect in the bipolar disorder. Actas Esp Psiquiatr. 2010;38(1):22-32. [PubMed](https://pubmed.ncbi.nlm.nih.gov/20931407/) *(résumé seulement (non lu en entier) ; sans DOI, identifié par son PMID)*
- `racagni2011` Racagni G, Riva MA, Molteni R, et al. Mode of action of agomelatine: synergy between melatonergic and 5-HT2C receptors. World J Biol Psychiatry. 2011;12(8):574-87. [DOI](https://doi.org/10.3109/15622975.2011.595823) *(résumé seulement (non lu en entier))*
- `sanchez2015` Sanchez C, Asin KE, Artigas F. Vortioxetine, a novel antidepressant with multimodal activity: review of preclinical and clinical data. Pharmacol Ther. 2015;145:43-57. [DOI](https://doi.org/10.1016/j.pharmthera.2014.07.001) *(résumé seulement (non lu en entier))*
- `schotte1996` Schotte A, Janssen PF, Gommeren W, et al. Risperidone compared with new and reference antipsychotic drugs: in vitro and in vivo receptor binding. Psychopharmacology (Berl). 1996;124(1-2):57-73. [DOI](https://doi.org/10.1007/BF02245606) *(résumé seulement (non lu en entier))*
- `stahl2009` Stahl SM. Mechanism of action of trazodone: a multifunctional drug. CNS Spectr. 2009;14(10):536-46. [DOI](https://doi.org/10.1017/s1092852900024020) *(non lu (résumé non disponible dans la notice PubMed) — citée pour la pharmacologie dose-dépendante de la trazodone, point également couvert par Cuomo 2019)*
- `urban2007` Urban JD, Vargas GA, von Zastrow M, Mailman RB. Aripiprazole has functionally selective actions at dopamine D2 receptor-mediated signaling pathways. Neuropsychopharmacology. 2007;32(1):67-77. [DOI](https://doi.org/10.1038/sj.npp.1301071) *(résumé seulement (non lu en entier))*
- `wayment2001` Wayment HK, Schenk JO, Sorg BA. Characterization of extracellular dopamine clearance in the medial prefrontal cortex: role of monoamine uptake and monoamine oxidase inhibition. J Neurosci. 2001;21(1):35-44. [DOI](https://doi.org/10.1523/JNEUROSCI.21-01-00035.2001) *(résumé seulement (non lu en entier))*
- `wesolowska2006` Wesołowska A, Nikiforuk A, Stachowicz K. Potential anxiolytic and antidepressant effects of the selective 5-HT7 receptor antagonist SB 269970 after intrahippocampal administration to rats. Eur J Pharmacol. 2006;553(1-3):185-90. [DOI](https://doi.org/10.1016/j.ejphar.2006.09.064) *(résumé seulement (non lu en entier))*
- `westenberg1999` Westenberg HG. Pharmacology of antidepressants: selectivity or multiplicity? J Clin Psychiatry. 1999;60 Suppl 17:4-8. [PubMed](https://pubmed.ncbi.nlm.nih.gov/10446734/) *(résumé seulement (non lu en entier) ; sans DOI, identifié par son PMID)*
- `williams2004` Williams JM, Steketee JD. Characterization of dopamine transport in crude synaptosomes prepared from rat medial prefrontal cortex. J Neurosci Methods. 2004;137(2):161-5. [DOI](https://doi.org/10.1016/j.jneumeth.2004.02.022) *(résumé seulement (non lu en entier))*
- `wood2001` Wood MD, Reavill C, Trail B, et al. SB-243213; a selective 5-HT2C receptor inverse agonist with improved anxiolytic profile. Neuropharmacology. 2001;41(2):186-99. [DOI](https://doi.org/10.1016/s0028-3908%2801%2900054-5) *(résumé seulement (non lu en entier))*

Métadonnées et résumés issus de PubMed ; mécanismes d'action recoupés avec ChEMBL v34 (EMBL-EBI).
