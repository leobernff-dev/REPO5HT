# Profils réceptoriels des psychotropes — tableau récapitulatif

Compagnon lisible de `data/medicaments.json`. 40 molécules, 77 références.

## Comment lire le tableau

**Action** : `ag` agoniste · `ap` agoniste partiel · `ant` antagoniste · `ai` agoniste inverse · `ind` action indirecte, par la hausse de 5-HT due à l'inhibition du SERT · `—` pas d'action notable (affinité mesurée et négligeable) · case vide : action non caractérisée ou sans portée clinique pour cette molécule. La colonne des cibles hors modèle ne liste que celles dont l'occupation compte aux doses cliniques ; une cible mesurée mais négligeable, comme le SERT sous bupropion, figure seulement dans la fiche.

**Intensité**, occupation relative aux doses cliniques usuelles : `+` faible et inconstante · `++` nette et habituellement visible · `+++` dominante dans le profil.

Une case **entre parenthèses** reprend le profil de classe (ISRS) dont la molécule hérite.

Les Ki ne sont pas affichés : l'échelle est qualitative et relative.

**Posologies** : les trois crans (faible, moyenne, haute) viennent de la rubrique 4.2 du RCP français, ou de la rubrique *Dosage and Administration* de la notice FDA pour les molécules non commercialisées en France. Ils situent le curseur de dose de la page et ne remplacent ni le RCP ni le jugement clinique.

## Matrice molécule × récepteur

| Molécule | 1A auto | 1A post | 1B | 2A | 2C | 3 | 7 | Cibles hors modèle |
|---|---|---|---|---|---|---|---|---|
| **ISRS (effet de classe)** | ind +++ | ind ++ | ind ++ | ind ++ | ind ++ | ind ++ | ind + | SERT |
| **Escitalopram** | (ind +++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind +) | SERT |
| **Fluoxétine** | (ind +++) | (ind ++) | (ind ++) | ant + | ant + | (ind ++) | (ind +) | SERT |
| **Paroxétine** | (ind +++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind +) | SERT, NET, M1 |
| **Sertraline** | (ind +++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind +) | SERT, DAT |
| **Venlafaxine** | (ind +++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind +) | SERT, NET |
| **Duloxétine** | (ind +++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind +) | SERT, NET |
| **Milnacipran** | (ind +++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind ++) | (ind +) | SERT, NET |
| **Amitriptyline (antidépresseurs tricycliques)** | ind ++ | ind ++ |  | ant ++ |  |  |  | SERT, NET, H1, M1, alpha1 |
| **Mirtazapine** | ind + | ind ++ |  | ant +++ | ant +++ | ant +++ |  | alpha2 (auto et hétérorécepteurs), H1 |
| **Miansérine** |  |  |  | ant +++ | ant ++ |  |  | alpha2, H1 |
| **Vortioxétine** | ag ++ | ag +++ | ap ++ | ind + | ind + | ant +++ | ant ++ | SERT, 5-HT1D |
| **Trazodone** | ind ++ | ind ++ |  | ant +++ | ant ++ |  |  | SERT, H1, alpha1 |
| **Agomélatine** |  |  |  |  | ant +++ |  |  | MT1 et MT2 |
| **Vilazodone** | ap +++ | ap ++ |  |  |  |  |  | SERT |
| **Buspirone** | ag +++ | ap ++ |  |  |  |  |  | — |
| **Quétiapine et norquétiapine** |  | ap ++ |  | ant +++ | ant ++ |  | ant ++ | H1, NET, D2, alpha1 |
| **Aripiprazole** |  | ap ++ |  | ant ++ | ap + |  | ant + | D2 et D3, H1 |
| **Brexpiprazole** |  | ap +++ |  | ant +++ |  |  |  | D2 et D3, alpha1B, alpha2C, H1 |
| **Cariprazine** |  | ap ++ |  | ant + |  |  |  | D3 puis D2, 5-HT2B |
| **Lurasidone** |  | ap ++ |  | ant +++ | ant + |  | ant +++ | D2, alpha2C |
| **Olanzapine** |  | — |  | ant +++ | ant +++ | ant ++ |  | H1, D2, M1 à M5 |
| **Clozapine** |  | ag ++ |  | ant +++ | ai +++ | ant ++ | ant ++ | D4 plus que D2, H1, Muscariniques, alpha1 |
| **Rispéridone et palipéridone** |  |  |  | ant +++ | ant ++ |  | ant ++ | D2, alpha1, alpha2, H1 |
| **Amisulpride** |  | — |  | — | — | — | ant +++ | D2 et D3, 5-HT2B |
| **Halopéridol** |  |  |  | ant + | — |  |  | D2, H1 |
| **Pimavansérine** |  |  |  | ai +++ | ai + |  |  | — |
| **Cyproheptadine** |  |  |  | ant +++ | ant +++ |  |  | H1 |
| **Clomipramine** | ind +++ | ind +++ |  | ant ++ |  |  |  | SERT, NET, H1, M1, alpha1 |
| **Imipramine** | ind ++ | ind ++ |  | ant ++ |  |  |  | SERT, NET, H1, M1, alpha1 |
| **Trimipramine** | ind + |  |  | ant ++ |  |  |  | SERT, NET, H1, M1, D2, alpha1 |
| **Doxépine** | ind + |  |  | ant ++ |  |  |  | SERT, NET, H1, M1, alpha1 |
| **Maprotiline** |  |  |  | ant + |  |  |  | NET, H1, alpha1, M1 |
| **Dosulépine** | ind ++ | ind ++ |  | ant ++ |  |  |  | SERT, NET, H1, M1 |
| **Cyamémazine** |  | — |  | ant +++ | ant +++ | — | ant ++ | D2, H1, alpha1, M1 |
| **Méthylphénidate** |  | — |  |  |  |  |  | NET, DAT |
| **Lisdexamfétamine** |  |  |  |  |  |  |  | DAT, NET, SERT |
| **Bupropion** |  | — |  | — |  |  |  | NET, DAT, nicotiniques |
| **Tianeptine** |  | — |  |  |  |  |  | mu-opioïde |
| **Clonidine** |  | — |  |  |  |  |  | Alpha2, Imidazoline I1 |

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
- ↑ **anxiete** — Aggravation transitoire de l'anxiété les premiers jours. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Effet anxiolytique à moyen terme, qui s'installe en quelques semaines. *(démontré chez l'humain)*
- ↓ **sommeil** — Insomnie et baisse du sommeil lent profond par stimulation 5-HT2A. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **digestif** — Nausées initiales par stimulation 5-HT3. *(démontré chez l'humain)*
- ↓ **sexualite** — Baisse de la libido et anorgasmie, attribuées à la stimulation 5-HT2A et à l'inhibition des voies DA. *(démontré chez l'humain)*

> **À retenir.** L'ISRS est un agoniste indirect non sélectif : il ne choisit pas ses récepteurs, et le rétrocontrôle 1A impose le délai d'action.

### Escitalopram
*ISRS*

L'ISRS le plus sélectif du SERT : son profil est presque exactement l'effet de classe, sans action réceptorielle directe notable.

**France.** Commercialisé.

**Posologie.** Dose faible 5 mg/j · dose moyenne 10 mg/j · dose haute 20 mg/j. *Source : RCP escitalopram 10 mg, rubrique 4.2 (CIS 65988086) : 10 mg/j usuels, au plus 20 mg/j.*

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

**France.** Commercialisée.

**Posologie.** Dose faible 10 mg/j · dose moyenne 20 mg/j · dose haute 40 à 60 mg/j. *Source : RCP fluoxétine 20 mg, rubrique 4.2 (CIS 63686057) : 20 mg/j usuels, 60 mg/j dans la boulimie, au plus 60 mg/j.*

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2C | ant | + | Antagonisme direct faible qui se retranche de la stimulation indirecte sans l'annuler : l'effet NET reste une stimulation, moitié moindre que sous un autre ISRS. C'est pour cela que la fluoxétine est la seule du groupe dont la dopamine corticale est déjà à son niveau de base au premier jour, quand elle est en baisse sous les autres. En aigu, l'anxiété qu'elle induit chez le rongeur est bien levée par un antagoniste 5-HT2C sélectif, donc l'effet net précoce est bien une stimulation ; et la concentration atteinte dans le cortex suffit en même temps à en bloquer une part, ce qui monte noradrénaline et dopamine. |
| 2A | ant | + | Affinité 5-HT2A mesurable mais faible aux doses cliniques. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Demi-vie longue, avec un métabolite actif : pas de syndrome d'arrêt. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur retardé de deux à quatre semaines comme pour toute la classe, mais une activation d'emblée qui lui est propre : c'est le SEUL des cinq ISRS comparés dans la même expérience à faire monter, en aigu et de façon soutenue, la noradrénaline ET la dopamine du cortex préfrontal, alors que les cinq montent la sérotonine de deux à quatre fois. Ce n'est pas le NET, qu'elle ne bloque pas à cette dose ; la concentration atteinte dans le cortex, 242 nM, suffit en revanche à bloquer une partie des 5-HT2C. Le R-énantiomère est un antagoniste 5-HT2A et 5-HT2C confirmé, et c'est lui qui monte le plus les catécholamines, dans le cortex et l'hypothalamus mais PAS dans le noyau accumbens ni le striatum : la hausse est corticale, pas limbique. Chez un patient bipolaire, risque de virage maniaque, mais à ne PAS rapporter à la fluoxétine en particulier : les virages sont rapportés avec toutes les grandes classes, chez environ un quart à un tiers des patients bipolaires, et les facteurs de risque tiennent au patient — virage antérieur sous antidépresseur, antécédents familiaux, antidépresseurs successifs. L'association olanzapine + fluoxétine est elle validée dans la dépression bipolaire, et chez le rat elle monte la dopamine à 361 % et la noradrénaline à 272 % du niveau de base, bien plus que chaque produit seul. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **appetit** — Plutôt neutre ou amaigrissante, à la différence de la paroxétine. Attention au sens : ce qui coupe la faim est le 5-HT2C STIMULÉ par l'excès de sérotonine, comme le fait la lorcasérine. Son propre antagonisme 5-HT2C pousserait dans l'autre sens, vers la prise de poids des bloqueurs du 2C, et il est trop faible pour y parvenir. *(démontré chez l'humain)*
- ↑ **anxiete** — Profil activant, avec une anxiété initiale fréquente, le plus activant des ISRS. Les deux faits coexistent et ne se contredisent pas : le 5-HT2C reste NET STIMULÉ par l'excès de sérotonine, ce qui porte l'anxiété, et le blocage partiel du même récepteur lève une part du frein sur les catécholamines corticales, ce qui porte l'activation. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Le plus activant des ISRS, et le seul atypique sur les catécholamines : son antagonisme 5-HT2C ne renverse pas la stimulation du récepteur, il la rabote, et c'est assez pour lever une part du frein sur la dopamine et la noradrénaline corticales dès le premier jour. Les quatre autres ISRS ne le font pas.

### Paroxétine
*ISRS*

ISRS le plus puissant sur le SERT, mais aussi le moins « sélectif » : affinité notable pour le NET et effet antimuscarinique.

**France.** Commercialisée.

**Posologie.** Dose faible 10 mg/j · dose moyenne 20 mg/j · dose haute 40 à 60 mg/j. *Source : RCP DEROXAT 20 mg, rubrique 4.2 (CIS 60160707) : 20 mg/j, 40 mg/j dans le TOC et au plus 60 mg/j, au plus 40 mg/j chez le sujet âgé.*

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Affinité la plus élevée de la classe. |
| NET | inhibiteur | ++ | Affinité NET modérément élevée, contrairement à l'idée reçue d'une sélectivité pure pour le SERT. Dans le cortex préfrontal, pauvre en DAT, ce transporteur recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| M1 | ant | ++ | Effet anticholinergique le plus marqué de la classe, coté ++ : au-dessus de la maprotiline et de la cyamémazine, en dessous des tricycliques qui sont à +++. Sécheresse buccale, constipation, prise de poids, syndrome d'arrêt marqué, et c'est à lui qu'on rapporte sa sédation. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur retardé de deux à quatre semaines, le temps que l'autorécepteur 1A se désensibilise, comme pour toute la classe. Elle y ajoute, seule parmi les ISRS, une inhibition du NET à ++ qui monte aussi la dopamine préfrontale. *(démontré chez l'humain)*
- ↑ **sommeil** — Plutôt sédative, à la différence des autres ISRS, ce qui justifie la prise du soir. Elle reste soumise à l'insomnie de classe des premiers jours : les deux coexistent. *(mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail)*
- ↓ **anxiete** — Effet anxiolytique à moyen terme, qui s'installe en quelques semaines comme pour toute la classe. Ce qui lui est propre est l'étendue de ses indications : TOC, trouble panique, TAG, état de stress post-traumatique et phobie sociale, soit plus que tout autre antidépresseur. Son efficacité dans la dépression reste en revanche comparable à celle des autres ISRS. *(démontré chez l'humain)*
- ↑ **appetit** — Prise de poids la plus marquée de la classe. *(démontré chez l'humain)*
- ↓ **sexualite** — Dysfonction sexuelle la plus fréquente de la classe. *(démontré chez l'humain)*

> **À retenir.** « ISRS sélectif » est inexact pour la paroxétine : NET et M1 expliquent sa tolérance particulière.

### Sertraline
*ISRS*

ISRS avec une inhibition faible du DAT et une affinité sigma-1, sans action réceptorielle 5-HT directe significative.

**France.** Commercialisée.

**Posologie.** Dose faible 25 à 50 mg/j · dose moyenne 50 à 100 mg/j · dose haute 150 à 200 mg/j. *Source : RCP sertraline 50 mg, rubrique 4.2 (CIS 68728154) : début 50 mg/j (25 mg dans le trouble panique), paliers de 50 mg, au plus 200 mg/j.*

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

**France.** Commercialisée.

**Posologie.** Dose faible 37,5 mg/j · dose moyenne 75 à 150 mg/j · dose haute 225 mg/j. *Source : RCP venlafaxine LP, rubrique 4.2 (CIS 66430942) : 75 mg/j d'emblée (37,5 mg les 7 premiers jours), au plus 225 mg/j.*

**Dépendance à la dose.** À faible dose, le profil est celui d'un ISRS pur ; l'inhibition du NET ne devient cliniquement significative qu'aux paliers supérieurs. C'est l'exemple type d'un mécanisme dépendant de la dose.

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Forte affinité. |
| NET | inhibiteur | + | Affinité NET trente fois plus faible que l'affinité SERT, d'où une intensité cotée + et non ++ : à 37,5 mg la pastille s'éteint, l'effet noradrénergique n'apparaissant qu'aux paliers supérieurs. C'est la différence avec la duloxétine, dont le rapport n'est que de 9. Dans le cortex préfrontal, pauvre en DAT, ce transporteur recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur renforcé aux doses hautes, par ajout du versant noradrénergique. *(démontré chez l'humain)*

> **À retenir.** « Double action » seulement à dose suffisante : en deçà, c'est un ISRS.

### Duloxétine
*IRSNa*

Inhibiteur équilibré du SERT et du NET, avec un rapport d'affinité de 9 contre 30 pour la venlafaxine : le versant noradrénergique est présent dès la dose usuelle et n'attend pas un palier haut. Aucune affinité pour H1, les muscariniques, l'alpha1 ni le D2.

**France.** Commercialisée (CYMBALTA et génériques).

**Posologie.** Dose faible 30 mg/j · dose moyenne 60 mg/j · dose haute 90 à 120 mg/j. *Source : RCP DULOXETINE ACCORD 30 mg, rubrique 4.2 (CIS 60457719) : dépression 60 mg/j, jusqu'à 120 mg/j ; trouble anxieux généralisé 30 mg/j en initiation puis 60 mg/j, jusqu'à 90 ou 120 mg/j.*

**Dépendance à la dose.** À la différence de la venlafaxine, la double action ne dépend pas de la dose : le rapport SERT/NET de 9 fait que les deux transporteurs sont engagés ensemble dès 60 mg. Monter au-delà ajoute surtout des effets indésirables noradrénergiques, et dans la douleur neuropathique 120 mg ne fait pas mieux que 60 mg.

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Ki 0,8 nM : affinité très élevée, du même ordre que les ISRS les plus puissants. |
| NET | inhibiteur | ++ | Ki 7,5 nM, soit un rapport SERT/NET de 9. La venlafaxine est à 2 480 nM pour un rapport de 30 : c'est toute la différence entre les deux molécules, et la raison pour laquelle la duloxétine n'a pas besoin d'un palier haut pour être noradrénergique. Dans le cortex préfrontal, pauvre en DAT, le NET recapte aussi la dopamine. |
| H1 | ant | — | Affinité négligeable : pas de sédation ni de prise de poids d'origine histaminergique. |
| Muscariniques | ant | — | Affinité négligeable : pas de bouche sèche, de constipation ni de trouble de l'accommodation d'origine anticholinergique. |
| Alpha1 | ant | — | Affinité négligeable. Conséquence importante : rien ne verrouille la noradrénaline libérée, contrairement à un tricyclique. La poussée noradrénergique arrive donc entière sur l'alpha1, d'où la nervosité et la hausse tensionnelle du début. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur, de rang comparable aux autres antidépresseurs de seconde génération dans la méta-analyse en réseau des 21 molécules. *(démontré chez l'humain)*
- ↓ **anxiete** — Effet anxiolytique établi dans le trouble anxieux généralisé, qui est une indication à part entière et non une extrapolation. *(démontré chez l'humain)*
- ↑ **anxiete** — Nervosité, agitation et hausse tensionnelle des premiers jours : la poussée noradrénergique arrive entière, puisque rien ne bloque l'alpha1. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **douleur** — Action antalgique propre, indépendante de l'effet thymique : dans la neuropathie diabétique douloureuse, 60 mg/j donnent un risque relatif de 1,73 d'obtenir au moins 50 % de soulagement à douze semaines, soit un NNT de 5 ; 120 mg ne font pas mieux et les doses inférieures sont inefficaces. Effet plus modeste dans la fibromyalgie, NNT de 8, et la revue Cochrane souligne que presque tous les essais sont financés par le fabricant. *(démontré chez l'humain)*
- ↑ **digestif** — Nausées des premiers jours, l'effet indésirable le plus fréquent, et première cause d'arrêt. *(démontré chez l'humain)*
- ↓ **sexualite** — Baisse de la libido et anorgasmie, comme sous ISRS. *(démontré chez l'humain)*

> **À retenir.** La molécule à retenir quand la dépression s'accompagne de douleur. Double action dès 60 mg, sans palier à franchir, et un profil propre de toute cible accessoire : ce qu'elle fait vient entièrement des deux transporteurs.

### Milnacipran
*IRSNa*

Le plus propre des IRSNa : il inhibe la recapture de la sérotonine et de la noradrénaline de façon pratiquement équipotente, et n'a d'affinité pour aucun récepteur connu ni aucun canal ionique. Pas de recapture de la dopamine, pas de cible noradrénergique, muscarinique ou histaminergique.

**France.** Commercialisé (IXEL et génériques).

**Posologie.** Dose faible 50 mg/j · dose moyenne 100 mg/j en deux prises de 50 mg · dose haute 100 mg/j, dose maximale du RCP. *Source : RCP MILNACIPRAN EG 50 mg, rubrique 4.2 (CIS 68707039) : 100 mg/j en deux prises de 50 mg, matin et soir ; 25 mg deux fois par jour en cas d'insuffisance rénale. Aucun palier supérieur n'est prévu..*

**Dépendance à la dose.** C'est la seule molécule du modèle dont le RCP ne prévoit aucune dose haute : le troisième cran du curseur ne correspond à rien en pratique et reproduit la dose maximale. L'équipotence sur les deux transporteurs est vraie à toutes les doses, in vitro comme in vivo : il n'y a pas de bascule sérotoninergique puis noradrénergique comme sous venlafaxine.

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Inhibition pratiquement équipotente de celle du NET, vérifiée in vitro et in vivo par microdialyse intracérébrale : les deux monoamines montent ensemble dès l'administration aiguë. |
| NET | inhibiteur | +++ | Même intensité que le SERT, et c'est la définition de la molécule. Aucune action sur la recapture de la dopamine. |
| H1 | ant | — | Aucune interaction mesurable : ni sédation, ni prise de poids d'origine histaminergique. |
| Muscariniques | ant | — | Aucune interaction mesurable, confirmée in vivo : le milnacipran ne modifie pas le syndrome comportemental induit par l'oxotrémorine. |
| Alpha1 | ant | — | Aucune activité alpha1-adrénolytique, vérifiée in vivo. La poussée noradrénergique est donc à nu, comme sous duloxétine : c'est l'explication de la dysurie et de la nervosité initiale. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur, retenu dans la méta-analyse en réseau des 21 antidépresseurs, dans la moyenne du groupe. *(démontré chez l'humain)*
- ↑ **anxiete** — Nervosité, sueurs et bouffées de chaleur des premiers jours : la poussée noradrénergique arrive sans verrou alpha1. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Anxiolyse différée attendue de tout inhibiteur de la recapture, mais le milnacipran n'a pas d'indication dans les troubles anxieux et n'a pas été étudié dans le trouble anxieux généralisé : c'est une extrapolation de classe, à distinguer de la duloxétine qui y a une indication. *(mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail)*
- ↓ **sommeil** — Molécule plutôt activatrice, sans aucune composante sédative : les deux prises se font le matin et le soir au repas, et une prise trop tardive gêne l'endormissement. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **digestif** — Nausées des premiers jours, par la hausse de sérotonine. *(démontré chez l'humain)*
- ↓ **sexualite** — Dysurie et gêne mictionnelle chez l'homme, effet noradrénergique sur le col vésical, plus particulier à cette molécule que la baisse de libido des ISRS. *(démontré chez l'humain)*

> **À retenir.** Le témoin du modèle : deux transporteurs et rien d'autre. Ce qu'il ne fait pas enseigne autant que ce qu'il fait — pas de sédation, pas de prise de poids, pas d'effet anticholinergique, mais la poussée noradrénergique à nu, d'où la dysurie et la nervosité du début.

### Amitriptyline (antidépresseurs tricycliques)
*Antidépresseur tricyclique*

Inhibition SERT et NET plus un antagonisme 5-HT2A franc : le blocage 5-HT2A explique pourquoi les tricycliques ne donnent ni insomnie ni akathisie, contrairement aux ISRS.

**France.** Commercialisée.

**Posologie.** Dose faible 10 à 25 mg/j · dose moyenne 50 à 100 mg/j · dose haute 150 mg/j. *Source : RCP amitriptyline 40 mg/mL, rubrique 4.2 (CIS 67100659) : dépression 50 mg/j puis 150 mg/j ; douleurs 10 à 25 mg/j puis 75 mg/j le soir.*

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | ++ | Neutralise d'emblée la stimulation 5-HT2A produite par la hausse de 5-HT : sommeil lent profond préservé, pas d'akathisie, moins d'anorgasmie que sous ISRS. |
| 1A post | ind | ++ | La sérotonine accumulée par le blocage du SERT atteint le 5-HT1A postsynaptique, une fois l'autorécepteur désensibilisé : c'est la même voie que sous ISRS, et c'est elle qui porte l'effet antidépresseur. Le blocage 5-HT2A ne s'y oppose pas, il retire seulement l'insomnie et l'akathisie. |
| 1A auto | ind | ++ | Même rétrocontrôle initial que les ISRS. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Double inhibition. Dans le cortex préfrontal, pauvre en DAT, ce transporteur recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| NET | inhibiteur | +++ | Double inhibition. Dans le cortex préfrontal, pauvre en DAT, ce transporteur recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| H1 | ant | +++ | Sédation et prise de poids. |
| M1 | ant | +++ | Effets anticholinergiques, confusion chez le sujet âgé. |
| alpha1 | ant | +++ | Hypotension orthostatique, chutes. |

**Effets cliniques.**

- ↑ **sommeil** — Sommeil amélioré par le double blocage H1 et 5-HT2A. *(démontré chez l'humain)*
- ↑ **appetit** — Prise de poids, principalement H1. *(démontré chez l'humain)*
- ↑ **humeur** — Efficacité antidépressive la plus élevée du réseau de Cipriani (OR 2,13 contre placebo), au prix de la tolérance. La voie est la même que sous ISRS : le blocage du SERT accumule la sérotonine, qui atteint le 5-HT1A postsynaptique une fois l'autorécepteur désensibilisé. S'y ajoute la dopamine préfrontale, que le blocage du NET fait monter là où il n'y a pas de DAT. *(démontré chez l'humain)*
- ↓ **anxiete** — Anxiolyse dès les premiers jours, par les blocages H1, alpha1 et 5-HT2A : la noradrénaline libérée monte, mais le signal alpha1 ne passe pas. Les tricycliques sont efficaces dans le TAG, démontré pour l'imipramine. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Un ISRS plus un antagoniste 5-HT2A : même renforcement sérotoninergique, tolérance opposée sur le sommeil et la sexualité, au prix des effets H1, M1 et alpha1.

### Mirtazapine
*Antidépresseur noradrénergique et sérotoninergique spécifique*

L'exemple le plus clair de prescription mécanistique : elle augmente la 5-HT sans toucher au SERT, puis bloque les récepteurs 5-HT2A, 5-HT2C et 5-HT3 pour que la 5-HT disponible n'agisse plus que sur le 5-HT1A.

**France.** Commercialisée.

**Posologie.** Dose faible 15 mg/j · dose moyenne 30 mg/j · dose haute 45 mg/j. *Source : RCP mirtazapine 15 mg, rubrique 4.2 (CIS 65512856) : 15 à 45 mg/j, début à 15 ou 30 mg/j.*

**Dépendance à la dose.** La sédation n'augmente pas avec la dose, et c'est une affaire d'affinités comparées. Le H1 est de très haute affinité : en TEP, une dose unique de 15 mg occupe déjà 80 à 90 % des récepteurs H1 du néocortex. L'alpha2 est d'affinité bien moindre et reste loin de la saturation à ces doses. En montant de 15 à 45 mg on ajoute donc peu de blocage H1 et beaucoup d'effet noradrénergique : c'est le rapport entre les deux qui bascule, et le patient rapporte l'activation plutôt que la sédation. Ce qui est mesuré et ce qui est déduit : l'occupation H1 n'a été mesurée qu'à 15 mg, où la somnolence subjective suit l'occupation, et aucun essai n'a comparé 7,5 à 15 mg sur la sédation. Que le demi-comprimé sède davantage se déduit des affinités, ce n'est pas démontré.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A post | ind | ++ | La 5-HT libérée, tous les autres récepteurs étant bloqués, agit de façon quasi sélective sur le 5-HT1A postsynaptique : c'est l'effet « 5-HT1A-like » décrit chez l'animal, bien que l'affinité directe pour le 1A soit faible. |
| 1A auto | ind | + | Pas d'inhibition du SERT, donc pas d'accumulation massive de 5-HT au raphé : le frein autorécepteur est contourné. C'est une explication avancée pour son délai d'action plus court. |
| 2A | ant | +++ | Blocage puissant : augmentation du sommeil lent profond, absence d'anorgasmie, et correction de l'akathisie (si associée à un anti-D2 : seule, la mirtazapine n'en provoque pas, faute de blocage D2). |
| 2C | ant | +++ | Deux conséquences opposées : levée du frein 5-HT2C sur les voies DA et NA préfrontales, utile sur l'humeur et l'anxiété, et stimulation de l'appétit, qui s'ajoute à l'effet H1. |
| 3 | ant | +++ | Pas de nausées en début de traitement, et effet antiémétique utilisable en pratique. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| alpha2 (auto et hétérorécepteurs) | ant | +++ | Mécanisme primaire : lève le frein alpha2 sur les neurones NA du locus coeruleus et sur les terminaisons 5-HT, augmentant les deux transmissions sans inhiber le moindre transporteur. |
| H1 | ant | +++ | Sédation et prise de poids ; l'affinité H1 est le meilleur prédicteur connu de la prise de poids sous psychotropes. |

**Effets cliniques.**

- ↑ **sommeil** — Endormissement rapide et sommeil lent profond augmenté, par H1 et 5-HT2A. Le blocage H1 est quasi complet dès 15 mg, ce qui lui donne un plafond que la dopamine et la noradrénaline, elles, n'ont pas. *(démontré chez l'humain)*
- ↑ **appetit** — Augmentation nette de l'appétit et du poids, par H1 et 5-HT2C : un effet recherché en cas d'anorexie ou de dénutrition. *(démontré chez l'humain)*
- ↓ **anxiete** — Anxiolyse, attribuée au blocage 5-HT2 et 5-HT3. *(démontré chez l'humain)*
- ↓ **digestif** — Absence de nausées, et antiémétique par blocage 5-HT3. *(démontré chez l'humain)*
- ↑ **sexualite** — Pas de dysfonction sexuelle, le 5-HT2A étant bloqué : d'où son usage en relais ou en association après un ISRS. *(démontré chez l'humain)*
- ↑ **humeur** — Parmi les antidépresseurs les plus efficaces en comparaison directe (Cipriani 2018). *(démontré chez l'humain)*
- ↓ **moteur** — Traitement de l'akathisie, à 15 mg, par l'antagonisme 5-HT2A (si associée à un anti-D2 : seule, la mirtazapine ne provoque pas d'akathisie et n'a rien à corriger). Essai contrôlé sur 90 patients sous antipsychotique, sept jours : 43 % de répondeurs contre 30 % sous propranolol 80 mg et 7 % sous placebo, et aucun arrêt pour hypotension ou bradycardie, contre cinq sur trente sous propranolol. *(démontré chez l'humain)*

> **À retenir.** Augmenter la 5-HT puis fermer les mauvaises portes : la démonstration que le profil réceptoriel, et non la quantité de 5-HT, décide de la tolérance.

### Miansérine
*Antidépresseur tétracyclique*

Prédécesseur de la mirtazapine : même antagonisme alpha2, 5-HT2A, 5-HT2C et H1, mais sans blocage 5-HT3 significatif.

**France.** Commercialisée.

**Posologie.** Dose faible 30 mg/j · dose moyenne 60 mg/j · dose haute 90 mg/j. *Source : RCP miansérine 30 mg, rubrique 4.2 (CIS 62667488) : 30 à 90 mg/j.*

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
- ↑ **humeur** — Effet antidépresseur par blocage alpha2 présynaptique, même mécanisme que la mirtazapine. Données comparatives plus pauvres : absente du réseau de Cipriani. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Anxiolyse et sédation d'emblée, par H1 plus 5-HT2A et 5-HT2C. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** La mirtazapine sans le 5-HT3 : nausées non prévenues, et surveillance hématologique.

### Vortioxétine
*Antidépresseur multimodal*

Le seul antidépresseur conçu pour agir simultanément sur le SERT et sur cinq récepteurs 5-HT : agoniste 1A, agoniste partiel 1B, antagoniste 1D, 3 et 7.

**France.** Commercialisée (BRINTELLIX).

**Posologie.** Dose faible 5 mg/j · dose moyenne 10 mg/j · dose haute 20 mg/j. *Source : Notice professionnelle FDA de la vortioxétine, rubrique Dosage and Administration : début 10 mg/j, puis 20 mg/j, 5 mg/j si mauvaise tolérance, au plus 10 mg/j chez le métaboliseur lent du CYP2D6 (le RCP européen retient le même intervalle).*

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
- ↓ **anxiete** — Effet anxiolytique inconstant : les essais dans le trouble anxieux généralisé ont divergé et il n'y a pas d'indication anxieuse. L'agonisme 5-HT1A le rend attendu sur le mécanisme. *(mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail)*

> **À retenir.** Un ISRS auquel on a ajouté un agonisme 1A, une levée du frein 1B et un blocage 3 et 7 : le profil le plus « raisonné » de la classe, avec la cognition comme différence démontrée.

### Trazodone
*Antagoniste 5-HT2 et inhibiteur de la recapture*

Le cas d'école de la pharmacologie dépendante de la dose : hypnotique à faible dose par blocage 5-HT2A, H1 et alpha1, antidépresseur seulement quand la dose devient suffisante pour inhiber le SERT.

**France.** Non commercialisée en France.

**Posologie.** Dose faible 150 mg/j · dose moyenne 200 à 300 mg/j · dose haute 400 à 600 mg/j. *Source : Notice professionnelle FDA de la trazodone, rubrique Dosage and Administration : début 150 mg/j en doses fractionnées, paliers de 50 mg, au plus 400 mg/j en ambulatoire et 600 mg/j en hospitalisation. Les doses hypnotiques de 25 à 100 mg/j employées ailleurs ne figurent dans aucune notice.*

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
- ↓ **anxiete** — Anxiolytique dans le TAG : à huit semaines, 69 % d'amélioration modérée à marquée contre 47 % sous placebo, à égalité avec la diazépam à partir de la troisième semaine. *(démontré chez l'humain)*

> **À retenir.** Une molécule, deux médicaments : hypnotique à faible dose, antidépresseur à dose haute.

### Agomélatine
*Agoniste mélatoninergique et antagoniste 5-HT2C*

Pas d'action sur le SERT du tout : l'effet antidépresseur est attribué à la synergie entre l'agonisme MT1 et MT2 et le blocage 5-HT2C.

**France.** Commercialisée.

**Posologie.** Dose faible 25 mg/j · dose moyenne 25 mg/j · dose haute 50 mg/j. *Source : RCP agomélatine 25 mg, rubrique 4.2 (CIS 64798333) : 25 mg/j le soir, augmentation possible à 50 mg/j.*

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
- ↓ **anxiete** — Efficacité dans le trouble anxieux généralisé, rattachée au blocage 5-HT2C. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Un antidépresseur qui ne touche pas au SERT : la preuve qu'on peut traiter la dépression en agissant sur les récepteurs et les rythmes, sans augmenter la 5-HT partout.

### Vilazodone
*ISRS et agoniste partiel 5-HT1A*

Inhibition du SERT plus agonisme partiel 5-HT1A dans la même molécule, pour limiter le rétrocontrôle autorécepteur dès le début du traitement.

**France.** Non commercialisée en France.

**Posologie.** Dose faible 10 mg/j · dose moyenne 20 mg/j · dose haute 40 mg/j. *Source : Notice professionnelle FDA de la vilazodone, rubrique Dosage and Administration : 10 mg/j pendant 7 jours, puis 20 mg/j, jusqu'à 40 mg/j.*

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
- ↓ **anxiete** — Anxiolyse attendue de l'agonisme partiel 5-HT1A, mais les essais dans le TAG n'ont pas convaincu. *(mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail)*

> **À retenir.** Belle idée mécanistique, bénéfice clinique sur les autres antidépresseurs non démontré à ce jour.

### Buspirone
*Anxiolytique agoniste partiel 5-HT1A*

Le seul anxiolytique purement sérotoninergique de pratique courante, et le meilleur outil pédagogique pour séparer autorécepteur et récepteur postsynaptique.

**France.** Commercialisée.

**Posologie.** Dose faible 10 mg/j · dose moyenne 15 à 20 mg/j · dose haute 30 à 60 mg/j. *Source : RCP buspirone 10 mg, rubrique 4.2 (CIS 63305905) : 15 à 20 mg/j usuels, paliers de 5 mg, au plus 60 mg/j.*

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

**France.** Commercialisée.

**Posologie.** Dose faible 50 à 150 mg/j · dose moyenne 300 mg/j · dose haute 600 à 800 mg/j. *Source : RCP quétiapine LP 300 mg, rubrique 4.2 (CIS 62650834) : dépression bipolaire 50 puis 300 mg/j ; schizophrénie 300 puis 600 mg/j, intervalle efficace 400 à 800 mg/j.*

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

**France.** Commercialisé.

**Posologie.** Dose faible 2 à 5 mg/j · dose moyenne 10 à 15 mg/j · dose haute 30 mg/j. *Source : Notice professionnelle FDA de l'aripiprazole, rubrique Dosage and Administration : dose cible 10 ou 15 mg/j, intervalle évalué 10 à 30 mg/j, sans gain démontré au-delà de 15 mg/j (le RCP européen retient le même intervalle).*

**Dépendance à la dose.** L'occupation D2 va de 40 à 95 % entre 0,5 et 30 mg par jour, donc le registre utile est atteint très bas : en adjonction dans la dépression, 2 à 5 mg suffisent. Deux pièges de cinétique. La demi-vie est de trois jours, celle du métabolite actif de quatre : l'équilibre demande deux semaines, et une titration rapide fait dépasser la cible longtemps avant qu'on s'en aperçoive. Et l'akathisie, qui cède habituellement à la baisse de dose, met le même temps à céder.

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
- ↑ **moteur** — Akathisie fréquente, et c'est le paradoxe de la molécule : tout son profil devrait la protéger, agonisme partiel D2, 5-HT2A bloqué, 5-HT1A partiellement stimulé. L'explication tient à ce que l'akathisie n'est pas un syndrome extrapyramidal : en TEP, l'aripiprazole occupe 40 à 95 % des D2 selon la dose, et au-delà de 90 % aucun syndrome extrapyramidal n'apparaît. C'est donc la rigidité nigrostriée qui est évitée, pas l'akathisie. À cette occupation, la dopamine endogène ne commande plus rien : elle est remplacée par une activité intrinsèque fixe et faible, que rien ne module. L'hypothèse est que l'akathisie est le prix d'un tonus verrouillé, non d'un tonus bloqué. Elle n'est pas démontrée. *(démontré chez l'humain)*
- = **appetit** — Profil métabolique favorable : faible affinité H1 et action 5-HT2C limitée. *(démontré chez l'humain)*
- ↑ **humeur** — Efficacité démontrée en adjonction dans la dépression. *(démontré chez l'humain)*
- ↑ **anxiete** — Akathisie fréquente les premières semaines, vécue comme une anxiété motrice et souvent confondue avec elle. Elle cède à la baisse de dose. *(démontré chez l'humain)*

> **À retenir.** Agoniste partiel D2, mais surtout ligand fonctionnellement sélectif : l'effet dépend de la voie de signalisation et de la région, pas d'un simple pourcentage d'activité intrinsèque. L'expérience naturelle qui éclaire son akathisie est le brexpiprazole, bâti sur le même squelette avec une activité intrinsèque D2 plus basse et plus de 5-HT1A : moins d'akathisie, ce qui désigne l'activité intrinsèque plutôt que l'occupation.

### Brexpiprazole
*Modulateur de l'activité sérotonine-dopamine*

Rééquilibrage de l'aripiprazole vers la sérotonine : agonisme partiel 5-HT1A plus marqué et antagonisme 5-HT2A puissant, pour une activité intrinsèque D2 plus faible.

**France.** Non commercialisé en France.

**Posologie.** Dose faible 0,5 à 1 mg/j · dose moyenne 2 mg/j · dose haute 3 à 4 mg/j. *Source : Notice professionnelle FDA du brexpiprazole (REXULTI), rubrique Dosage and Administration : dépression 0,5 à 1 mg/j puis 2 mg/j, au plus 3 mg/j ; schizophrénie 2 à 4 mg/j, au plus 4 mg/j.*

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A post | ap | +++ | Composante majeure du profil. Chez le rat, la correction par le brexpiprazole du déficit cognitif induit par la phencyclidine est annulée par un antagoniste 5-HT1A sélectif, ce qui en fait un médiateur direct de l'effet procognitif. |
| 2A | ant | +++ | Antagonisme puissant, qui concourt à l'effet procognitif et au faible risque extrapyramidal. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D2 et D3 | ap | +++ | Activité intrinsèque plus faible que l'aripiprazole : moins d'akathisie. |
| alpha1B | ant | ++ | Antagonisme adrénergique puissant, qui participe au profil. |
| alpha2C | ant | ++ | Antagonisme adrénergique puissant, qui participe au profil. |
| H1 | ant | ++ | Plus sédatif et plus pourvoyeur de poids que l'aripiprazole. |

**Effets cliniques.**

- ↑ **cognition** — Effets procognitifs dans des modèles animaux pertinents, supérieurs à ceux de l'aripiprazole ; la transposition clinique reste à établir. *(mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail)*
- = **moteur** — Catalepsie seulement bien au-delà des occupations D2 cliniquement pertinentes : faible risque extrapyramidal. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **perception** — Effet antipsychotique établi. *(démontré chez l'humain)*
- ↑ **humeur** — Efficace en appoint d'un antidépresseur après réponse insuffisante : MADRS −8,4 contre −5,2 sous placebo à six semaines. *(démontré chez l'humain)*
- ↑ **anxiete** — Akathisie chez 7,4 % contre 1,0 % sous placebo, moins qu'avec l'aripiprazole mais présente. *(démontré chez l'humain)*

> **À retenir.** Un aripiprazole « adouci » sur la dopamine et renforcé sur la sérotonine : moins d'akathisie, plus de sédation et de poids.

### Cariprazine
*Agoniste partiel D3 préférentiel*

Seule molécule de la classe à privilégier le récepteur D3 sur le D2, avec un agonisme partiel 5-HT1A : d'où l'intérêt sur les symptômes négatifs et l'anhédonie.

**France.** Non commercialisée en France.

**Posologie.** Dose faible 1,5 mg/j · dose moyenne 3 mg/j · dose haute 6 mg/j. *Source : Notice professionnelle FDA de la cariprazine (VRAYLAR), rubrique Dosage and Administration : début 1,5 mg/j, 1,5 à 6 mg/j dans la schizophrénie, au plus 3 mg/j dans la dépression bipolaire et en association.*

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
- ↑ **anxiete** — Akathisie dose-dépendante, l'effet indésirable qui limite la montée de dose. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** La seule molécule où l'argument n'est pas 5-HT mais D3 : symptômes négatifs et anhédonie.

### Lurasidone
*Antipsychotique de seconde génération*

Le profil 5-HT7 le plus net de la classe : antagoniste D2, 5-HT2A et 5-HT7 puissant, agoniste partiel 5-HT1A, avec une affinité H1 et muscarinique négligeable.

**France.** Non commercialisée en France.

**Posologie.** Dose faible 20 mg/j · dose moyenne 40 à 80 mg/j · dose haute 120 à 160 mg/j. *Source : Notice professionnelle FDA de la lurasidone, rubrique Dosage and Administration : schizophrénie 40 mg/j puis 40 à 160 mg/j ; dépression bipolaire 20 mg/j puis 20 à 120 mg/j.*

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
| H1 | — | — | Affinité négligeable : ni sédation marquée, ni effet anticholinergique, ni prise de poids notable. |
| Muscariniques | — | — | Affinité négligeable : ni sédation marquée, ni effet anticholinergique, ni prise de poids notable. |
| alpha2C | ant | ++ | Contribue à l'augmentation du renouvellement de la dopamine dans le cortex frontal, préférentiellement au striatum. |

**Effets cliniques.**

- ↑ **humeur** — Efficacité dans la dépression bipolaire ; chez l'animal, amélioration dans les modèles d'anxiété et de dépression. *(démontré chez l'humain)*
- = **appetit** — Profil métabolique favorable, cohérent avec l'absence d'affinité H1 et la faible affinité 5-HT2C. *(démontré chez l'humain)*
- = **sommeil** — Peu de sédation ; akathisie en revanche fréquente. *(démontré chez l'humain)*
- ↓ **anxiete** — Pas d'effet anxiolytique propre démontré ; l'anxiété s'améliore avec l'épisode dépressif bipolaire traité. *(mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail)*

> **À retenir.** L'antipsychotique à choisir pour illustrer le 5-HT7 : effet thymique sans coût métabolique.

### Olanzapine
*Antipsychotique de seconde génération*

Profil très large, calqué sur celui de la clozapine : forte affinité pour D1, D2, D4, 5-HT2A, 5-HT2C, 5-HT3, alpha1, H1 et cinq sous-types muscariniques.

**France.** Commercialisée.

**Posologie.** Dose faible 5 mg/j · dose moyenne 10 mg/j · dose haute 20 mg/j. *Source : RCP olanzapine 10 mg, rubrique 4.2 (CIS 63202499) : 10 mg/j d'emblée, adaptation entre 5 et 20 mg/j, 5 mg/j chez le sujet âgé.*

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
- ↑ **humeur** — Efficace dans la dépression bipolaire, surtout associée à la fluoxétine ; traitement de deuxième intention des recommandations CANMAT 2018. *(démontré chez l'humain)*
- ↓ **anxiete** — Anxiolyse marquée par les blocages H1, 5-HT2A et 5-HT2C, au prix du poids et de la sédation. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Efficace et bien toléré sur le plan moteur, au prix d'un coût métabolique prévisible depuis le profil H1 et 5-HT2C.

### Clozapine
*Antipsychotique de seconde génération, résistance thérapeutique*

Le profil le plus large de la pharmacopée psychiatrique, avec une affinité D2 faible : la référence à laquelle tous les autres ont été comparés.

**France.** Commercialisée.

**Posologie.** Dose faible 12,5 à 50 mg/j · dose moyenne 200 à 450 mg/j · dose haute 600 à 900 mg/j. *Source : RCP clozapine 100 mg, rubrique 4.2 (CIS 68735825) : début 12,5 mg, 200 à 450 mg/j usuels, au plus 900 mg/j ; 25 à 37,5 mg/j et au plus 100 mg/j dans la maladie de Parkinson.*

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
- ↑ **humeur** — Seul antipsychotique à avoir réduit les conduites suicidaires dans un essai dédié : 34 tentatives contre 55 sous olanzapine sur deux ans (InterSePT). *(démontré chez l'humain)*
- ↓ **anxiete** — Anxiolyse par l'ensemble H1, 5-HT2A, 5-HT2C et alpha1, mais la clinique est dominée par la sédation. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Faible blocage D2, blocage 5-HT2A et 5-HT2C massif, agonisme fonctionnel 5-HT1A : l'inverse du modèle dopaminergique pur, et la seule molécule efficace dans la résistance.

### Rispéridone et palipéridone
*Antipsychotique de seconde génération*

Le rapport 5-HT2A sur D2 le plus net après l'ORG-5222, avec une occupation D2 progressive : efficace sur les symptômes positifs, mais hyperprolactinémiant.

**France.** Commercialisée.

**Posologie.** Dose faible 1 mg/j · dose moyenne 2 à 6 mg/j · dose haute 8 à 10 mg/j. *Source : RCP RISPERDAL 1 mg, rubrique 4.2 (CIS 63605525) : 1 à 2 mg deux fois par jour ; pas de bénéfice au-delà de 10 mg/j, tolérance non évaluée au-delà de 16 mg/j.*

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | +++ | Affinité subnanomolaire pour le 5-HT2A humain, et rapport de puissance in vivo 5-HT2A sur D2 de l'ordre de vingt. Ce blocage prédominant est considéré comme un facteur de l'effet sur les symptômes négatifs et du faible risque extrapyramidal aux doses modérées. |
| 2C | ant | ++ | Affinité modérée : prise de poids intermédiaire. |
| 7 | ant | ++ | Affinité 5-HT7 notable. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D2 | ant | +++ | Occupation D2 plus graduelle que celle des autres antipsychotiques de l'étude de référence ; au-delà d'un certain palier, les effets extrapyramidaux et l'hyperprolactinémie apparaissent. Le métabolite actif 9-OH-rispéridone, la palipéridone, a le même profil. |
| alpha1 | ant | ++ | Hypotension orthostatique. |
| alpha2 | ant | ++ | Hypotension orthostatique. |
| H1 | ant | ++ | Sédation et poids intermédiaires. |

**Effets cliniques.**

- ↓ **perception** — Efficacité antipsychotique élevée. *(démontré chez l'humain)*
- ↑ **moteur** — Effets extrapyramidaux dose-dépendants : « atypique » seulement en deçà d'un certain palier d'occupation D2. *(démontré chez l'humain)*
- ↓ **sexualite** — Hyperprolactinémie : baisse de libido, galactorrhée, aménorrhée. *(démontré chez l'humain)*
- ↓ **humeur** — Risque de dysphorie neuroleptique : le blocage D2 du noyau accumbens, distinct de celui du striatum qui donne les effets extrapyramidaux, émousse la motivation et l'humeur. Apparaît dès les premières heures. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **anxiete** — Akathisie dose-dépendante, souvent prise pour une anxiété. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Son atypicité est dose-dépendante : au-delà du seuil d'occupation D2, elle se comporte comme un antipsychotique de première génération.

### Amisulpride
*Benzamide, antagoniste D2 et D3*

Réputé antagoniste dopaminergique pur, c'est aussi un antagoniste 5-HT7 puissant. Son effet antidépresseur ne s'obtient qu'à 50 mg par jour : au-delà, le blocage D2 postsynaptique l'efface.

**France.** Commercialisé.

**Posologie.** Dose faible 50 à 150 mg/j · dose moyenne 400 à 800 mg/j · dose haute 800 à 1200 mg/j. *Source : RCP amisulpride 400 mg, rubrique 4.2 (CIS 67781613) : 50 à 300 mg/j sur les symptômes négatifs, 400 à 800 mg/j dans les états psychotiques aigus, jusqu'à 1200 mg/j.*

**Dépendance à la dose.** À 50 mg par jour, le blocage préférentiel des autorécepteurs dopaminergiques présynaptiques et l'antagonisme 5-HT7 dominent : c'est le registre antidépresseur et désinhibiteur, et c'est la dose des deux essais contrôlés. L'effet antipsychotique demande 400 à 800 mg. Attention au piège du curseur : l'occupation du 5-HT7 ne fait que monter avec la dose, l'effet antidépresseur, lui, se perd, parce que le blocage D2 postsynaptique monte plus vite et produit l'inverse.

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
| H1 | — | — | Aucune affinité mesurable : ni sédation ni prise de poids d'origine histaminergique. |
| Muscariniques | — | — | Aucune affinité mesurable : pas d'effet anticholinergique, ce qui le distingue nettement des tricycliques et de la clozapine. |
| alpha1 | — | — | Aucune affinité mesurable : pas d'hypotension orthostatique, ce qui est rare pour un antipsychotique. |
| SERT | — | — | Aucune affinité pour les transporteurs : son effet antidépresseur à dose basse ne passe par aucune recapture. |

**Effets cliniques.**

- ↑ **humeur** — Efficacité antidépressive établie chez l'humain à 50 mg par jour, contre placebo, dans la dysthymie et la dépression caractérisée : 63 % de répondeurs contre 33 % sous placebo, à égalité avec l'amineptine. Deux mécanismes sont en concurrence pour l'expliquer, le blocage préférentiel des autorécepteurs dopaminergiques présynaptiques, retenu par les auteurs des essais, et l'antagonisme 5-HT7, établi plus tard chez la souris. *(démontré chez l'humain)*
- ↓ **perception** — Efficacité antipsychotique élevée, du niveau de la clozapine, de la rispéridone et de l'olanzapine dans les méta-analyses. *(démontré chez l'humain)*
- ↓ **sexualite** — Hyperprolactinémie importante, liée au blocage D2 et D3. *(démontré chez l'humain)*
- = **appetit** — Pas de prise de poids d'origine réceptorielle : ni H1 ni 5-HT2C. *(démontré chez l'humain)*
- ↑ **anxiete** — Akathisie et émoussement, au-dessus de 400 mg par jour, quand le blocage D2 postsynaptique prend le dessus. C'est ce qui efface le bénéfice thymique des doses basses. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** L'exemple à montrer aux internes, pour deux raisons : un médicament dit purement dopaminergique dont l'effet antidépresseur est peut-être sérotoninergique, et une molécule dont l'effet recherché ne grandit pas avec la dose mais s'efface.

### Halopéridol
*Antipsychotique de première génération*

Comparateur du modèle : forte affinité D2, affinité 5-HT2A faible. C'est l'absence de blocage 5-HT2A qui explique les effets extrapyramidaux.

**France.** Commercialisé.

**Posologie.** Dose faible 1 à 2 mg/j · dose moyenne 2 à 10 mg/j · dose haute 10 à 20 mg/j. *Source : RCP HALDOL 1 mg, rubrique 4.2 (CIS 61490049) : 2 à 10 mg/j, au plus 20 mg/j selon l'indication, au plus 5 mg/j chez le sujet âgé.*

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
- ↓ **humeur** — Dysphorie neuroleptique franche : c'est l'antipsychotique où le blocage D2 est le plus pur, sans contrepartie 5-HT2A ni alpha1. *(démontré chez l'humain)*
- ↑ **anxiete** — Akathisie fréquente et précoce, premier motif d'arrêt. *(démontré chez l'humain)*

> **À retenir.** Le témoin négatif du modèle : sans blocage 5-HT2A, le blocage D2 coûte le système moteur.

### Pimavansérine
*Agoniste inverse sélectif 5-HT2A*

Le seul antipsychotique sans aucune action dopaminergique : il traite la psychose en abaissant l'activité du 5-HT2A sous son niveau basal.

**France.** Non commercialisée en France.

**Posologie.** Dose faible 10 mg/j · dose moyenne 34 mg/j · dose haute 34 mg/j (pas de titration). *Source : Notice professionnelle FDA de la pimavansérine (NUPLAZID), rubrique Dosage and Administration : 34 mg/j en une prise sans titration, 10 mg/j en cas d'association à un inhibiteur puissant du CYP3A4.*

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
- = **humeur** — Pas d'effet antidépresseur établi : l'appoint dans la dépression résistante a été exploré sans conclusion. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- = **anxiete** — Pas d'effet anxiolytique établi, malgré l'agonisme inverse 5-HT2A : sans blocage D2 ni H1, le profil ne porte pas l'anxiolyse. *(mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail)*

> **À retenir.** La démonstration clinique que le 5-HT2A suffit, à lui seul, à porter un effet antipsychotique.

### Cyproheptadine
*Antagoniste 5-HT2 et antihistaminique*

Antagoniste 5-HT2A et 5-HT2C plus H1 : utilisé comme antidote, pour corriger l'anorgasmie des ISRS et dans le syndrome sérotoninergique.

**France.** Commercialisée (PERIACTINE).

**Posologie.** Dose faible 4 mg/j · dose moyenne 12 mg/j · dose haute 20 mg/j. *Source : Notice PERIACTINE 4 mg (CIS 67231270) : 1 à 5 comprimés par jour au maximum chez l'adulte, en général 3 comprimés répartis dans la journée.*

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
- = **humeur** — Aucun effet thymique : ce n'est pas un antidépresseur, et son blocage 5-HT2 est utilisé pour corriger un effet indésirable, pas pour traiter l'humeur. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Sédation antihistaminique, qui n'est pas une anxiolyse spécifique. *(mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail)*

> **À retenir.** L'antidote qui démontre le mécanisme : bloquer le 5-HT2A corrige l'effet sexuel des ISRS.

### Clomipramine
*Antidépresseur tricyclique, le plus sérotoninergique*

Le tricyclique qui se rapproche le plus d'un ISRS puissant : l'inhibition du SERT est la plus forte de la classe. Son métabolite déméthylé est, lui, noradrénergique, de sorte que le profil réel du patient traité est mixte.

**France.** Commercialisée (ANAFRANIL et génériques).

**Posologie.** Dose faible 25 mg/j · dose moyenne 75 à 150 mg/j · dose haute 150 à 250 mg/j (TOC). *Source : RCP ANAFRANIL 25 mg, rubrique 4.2 (CIS 69235342).*

**Dépendance à la dose.** L'occupation du SERT est déjà presque complète à 75 mg : au-delà, ce sont surtout le métabolite noradrénergique et les effets anticholinergiques et quinidine-like qui montent. C'est pourquoi les doses du TOC (jusqu'à 250 mg/j) se paient en tolérance plus qu'en gain sérotoninergique.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A auto | ind | +++ | Même frein initial que sous ISRS : la 5-HT s'accumule d'abord au niveau du raphé et ralentit la décharge sérotoninergique, d'où le délai d'action. |
| 1A post | ind | +++ | Une fois l'autorécepteur désensibilisé, la 5-HT monte dans le cortex et l'hippocampe et stimule le 5-HT1A postsynaptique. |
| 2A | ant | ++ | Affinité nette pour le 5-HT2A sur cortex frontal humain, mais second par rapport à l'inhibition du SERT : contribue à la sédation et explique l'absence d'akathisie. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | +++ | Inhibition la plus puissante des imipraminiques, du même ordre que celle des ISRS. |
| NET | inhibiteur | ++ | Essentiellement par la N-desméthylclomipramine, qui s'accumule et devient majoritaire en traitement prolongé. Dans le cortex préfrontal, pauvre en DAT, le NET recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| H1 | ant | ++ | Sédation et prise de poids, moindres que sous amitriptyline. |
| M1 | ant | +++ | Bouche sèche, constipation, troubles de l'accommodation, confusion chez le sujet âgé. |
| alpha1 | ant | ++ | Hypotension orthostatique. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur retardé de deux à quatre semaines, comme sous ISRS. *(démontré chez l'humain)*
- ↓ **anxiete** — Référence historique du trouble obsessionnel compulsif, à des doses plus fortes que dans la dépression. *(démontré chez l'humain)*
- ↓ **sexualite** — Anorgasmie très fréquente, directement liée à l'intensité de l'inhibition du SERT : c'est la molécule qui a servi à décrire cet effet. *(démontré chez l'humain)*
- ↓ **digestif** — Constipation anticholinergique, souvent limitante. *(démontré chez l'humain)*
- ↓ **cognition** — Trouble attentionnel et risque confusionnel chez le sujet âgé, d'origine muscarinique. *(démontré chez l'humain)*
- ↑ **sommeil** — Sédation modérée, surtout en début de traitement. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Si l'on veut une inhibition forte du SERT avec un tricyclique, c'est celle-là ; mais on prend en même temps un blocage muscarinique de rang 3 et, au fil des semaines, un métabolite noradrénergique qui change le profil.

### Imipramine
*Antidépresseur tricyclique, inhibition mixte*

La molécule fondatrice. Inhibition mixte du SERT et du NET, l'équilibre se déplaçant vers la noradrénaline par la désipramine, son métabolite.

**France.** Commercialisée (TOFRANIL).

**Posologie.** Dose faible 10 à 25 mg/j · dose moyenne 75 à 150 mg/j · dose haute jusqu'à 300 mg/j (douleurs neuropathiques). *Source : RCP TOFRANIL 25 mg, rubrique 4.2 (CIS 67117128) : 75 à 150 mg/j dans la dépression, 25 à 300 mg/j dans les douleurs neuropathiques.*

**Dépendance à la dose.** Dans la dépression le RCP ne dépasse pas 150 mg/j ; la fourchette haute n'existe que pour les douleurs neuropathiques, où l'on vise d'abord l'effet noradrénergique spinal.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A auto | ind | ++ | Le frein autorécepteur existe mais est moins marqué que sous clomipramine, l'inhibition du SERT étant plus modérée. |
| 1A post | ind | ++ | Hausse de 5-HT corticale après adaptation, à laquelle s'ajoute l'effet noradrénergique du métabolite. |
| 2A | ant | ++ | Affinité mesurée sur cortex frontal humain, du même ordre que celle de l'amitriptyline. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | ++ | Inhibition modérée, nettement inférieure à celle de la clomipramine. |
| NET | inhibiteur | +++ | Forte, et renforcée par la désipramine qui est un inhibiteur sélectif du NET. Dans le cortex préfrontal, pauvre en DAT, le NET recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| H1 | ant | ++ | Sédation modérée. |
| M1 | ant | +++ | Effets anticholinergiques marqués. |
| alpha1 | ant | ++ | Hypotension orthostatique. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur de référence historique, retardé de deux à quatre semaines. *(démontré chez l'humain)*
- ↓ **digestif** — Constipation et bouche sèche anticholinergiques. *(démontré chez l'humain)*
- ↓ **cognition** — Risque confusionnel chez le sujet âgé. *(démontré chez l'humain)*
- ↑ **sommeil** — Sédation modérée en début de traitement. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Le tricyclique le mieux démontré dans le TAG : 73 % d'amélioration modérée à marquée contre 47 % sous placebo, et il devance la diazépam à partir de la troisième semaine sur les symptômes psychiques, tension et rumination. *(démontré chez l'humain)*

> **À retenir.** Le profil noradrénergique l'emporte au fil du traitement, par la désipramine ; c'est un antidépresseur mixte qui devient surtout noradrénergique.

### Trimipramine
*Antidépresseur tricyclique atypique*

Le tricyclique qui n'inhibe presque pas la recapture. Son action tient au blocage H1, muscarinique, 5-HT2A et, fait rare pour un antidépresseur, D2 : en pratique un sédatif d'architecture presque neuroleptique, dont l'effet thymique reste inexpliqué.

**France.** Commercialisée (SURMONTIL).

**Posologie.** Dose faible 25 mg/j · dose moyenne 75 à 150 mg/j · dose haute 150 mg/j. *Source : RCP SURMONTIL 25 mg, rubrique 4.2 (CIS 63344192) : 75 à 150 mg/j, posologie initiale 75 mg.*

**Dépendance à la dose.** Aux doses hypnotiques, les effets H1 et 5-HT2A dominent sans inhibition notable de la recapture ; c'est seulement aux doses antidépressives que le blocage D2 et muscarinique devient perceptible.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | ++ | Blocage du 5-HT2A : approfondissement du sommeil lent, sans la perte de sommeil paradoxal des autres tricycliques. |
| 1A auto | ind | + | Inhibition du SERT trop faible pour produire le frein autorécepteur net des autres imipraminiques : ce n'est pas par là que la molécule agit. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | + | Inhibition faible : la trimipramine est l'exception parmi les imipraminiques. |
| NET | inhibiteur | + | Inhibition faible également. |
| H1 | ant | +++ | Blocage puissant : c'est le mécanisme principal de son effet hypnotique. |
| M1 | ant | +++ | Effets anticholinergiques marqués. |
| D2 | ant | + | Affinité D2 mesurable, inhabituelle pour un antidépresseur : elle explique les rares dyskinésies rapportées et fait considérer la molécule comme un antipsychotique faible. |
| alpha1 | ant | ++ | Hypotension orthostatique. |

**Effets cliniques.**

- ↑ **sommeil** — Effet hypnotique rapide par H1 et 5-HT2A, et surtout le seul antidépresseur qui n'écrase pas le sommeil paradoxal : il l'augmente, avec le sommeil lent profond. La fluoxétine allonge la latence du sommeil paradoxal et en réduit la part, la trimipramine ne touche à rien de tout cela et améliore quand même l'humeur. C'est l'argument qui sépare l'effet antidépresseur de la suppression du sommeil paradoxal. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **appetit** — Prise de poids, d'origine H1. *(démontré chez l'humain)*
- ↓ **digestif** — Constipation et bouche sèche anticholinergiques. *(démontré chez l'humain)*
- ↓ **cognition** — Sédation diurne et trouble attentionnel. *(démontré chez l'humain)*
- ↑ **humeur** — Efficacité antidépressive réelle. En comparaison directe avec l'imipramine sur quatre semaines, les deux ont amélioré la dépression aussi vite, alors que la trimipramine n'inhibe pas la recapture et n'écrase pas le sommeil paradoxal. La piste la plus économique est sa seule particularité réceptorielle : elle est le seul tricyclique à bloquer à la fois le 5-HT2A et le D2, et c'est cette association qui majore la dopamine préfrontale, un antagoniste 5-HT2A seul n'y faisant rien. Elle baissait aussi le cortisol nocturne, d'où l'hypothèse corticotrope, non démontrée. Preuve ancienne et de petit effectif : absente du réseau de Cipriani, l'effet de classe des tricycliques vaut RR 1,24 contre placebo, NNT médian 9. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Anxiolyse et sédation d'emblée, par H1, alpha1 et 5-HT2A, sans la phase d'activation des ISRS. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Le contre-exemple utile. Elle n'inhibe pas la recapture, elle n'écrase pas le sommeil paradoxal, et elle marche quand même : la classe « antidépresseur » est définie par l'indication, pas par le mécanisme. En pratique c'est un antihistaminique puissant avec une touche de blocage D2, et si l'on attend un effet sur la recapture, ce n'est pas la bonne molécule.

### Doxépine
*Antidépresseur tricyclique, antihistaminique de référence*

L'antagoniste H1 le plus puissant de toute la pharmacopée psychiatrique : dans l'étude de Cusack, aucun des dix antihistaminiques testés n'était plus puissant que la doxépine sur le récepteur H1.

**France.** Commercialisée (QUITAXON).

**Posologie.** Dose faible 10 à 25 mg/j · dose moyenne 75 à 150 mg/j · dose haute jusqu'à 300 mg/j. *Source : RCP QUITAXON 50 mg, rubrique 4.2 (CIS 63940790) : 10 à 300 mg/j selon l'indication et la sévérité.*

**Dépendance à la dose.** Sous 10 mg, l'effet est purement antihistaminique : c'est le principe de son usage comme hypnotique. Les effets anticholinergiques et le blocage 5-HT2A n'apparaissent qu'aux doses antidépressives.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | ++ | Blocage du 5-HT2A qui s'ajoute à l'effet H1 sur le sommeil lent profond. |
| 1A auto | ind | + | Frein autorécepteur faible, l'inhibition du SERT étant modeste : le délai d'action attendu est surtout celui de la composante noradrénergique. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | + | Inhibition faible. |
| NET | inhibiteur | ++ | Inhibition modérée. Dans le cortex préfrontal, pauvre en DAT, le NET recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| H1 | ant | +++ | Affinité la plus élevée de tous les antidépresseurs, supérieure à celle des antihistaminiques eux-mêmes : sédation puissante et prise de poids. |
| M1 | ant | +++ | Effets anticholinergiques marqués aux doses antidépressives. |
| alpha1 | ant | ++ | Hypotension orthostatique. |

**Effets cliniques.**

- ↑ **sommeil** — Effet hypnotique puissant, mesurable dès les très faibles doses, d'origine H1. *(démontré chez l'humain)*
- ↑ **appetit** — Prise de poids parmi les plus marquées, prédite par l'affinité H1. *(démontré chez l'humain)*
- ↓ **digestif** — Constipation anticholinergique aux doses antidépressives. *(démontré chez l'humain)*
- ↓ **cognition** — Somnolence diurne et trouble attentionnel. *(démontré chez l'humain)*
- ↑ **humeur** — Efficacité antidépressive de classe des tricycliques : RR 1,24 contre placebo en médecine générale, NNT médian 9. Aux doses de 3 à 6 mg, c'est un hypnotique H1 pur, sans effet thymique. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Anxiolyse d'emblée par H1 et alpha1. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Molécule à lire par la dose : hypnotique antihistaminique pur en bas, tricyclique complet en haut.

### Maprotiline
*Antidépresseur tétracyclique, noradrénergique sélectif*

Le plus proche d'un inhibiteur sélectif du NET parmi les anciens antidépresseurs : il ne touche quasiment pas le SERT. Son intérêt pour le modèle est négatif : il montre ce qu'un antidépresseur fait sans sérotonine.

**France.** Commercialisée (LUDIOMIL).

**Posologie.** Dose faible 25 mg/j · dose moyenne 75 à 150 mg/j · dose haute 150 mg/j (au-delà déconseillé). *Source : RCP LUDIOMIL 75 mg, rubrique 4.2 (CIS 67798274) : 75 à 150 mg/j, au-delà de 150 mg/j déconseillé.*

**Dépendance à la dose.** Le risque convulsif et l'effet sédatif H1 augmentent avec la dose sans gain sérotoninergique : le RCP déconseille de dépasser 150 mg/j.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | + | Affinité faible pour le 5-HT2A : contrairement aux imipraminiques, le blocage n'est pas un élément de son profil clinique. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| NET | inhibiteur | +++ | Inhibition puissante et quasi sélective. Dans le cortex préfrontal, pauvre en DAT, le NET recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| SERT | inhibiteur | — | Affinité mesurée mais négligeable aux doses cliniques : la sérotonine n'intervient pas dans son mécanisme. |
| H1 | ant | +++ | Sédation et prise de poids. |
| alpha1 | ant | ++ | Hypotension orthostatique. |
| M1 | ant | + | Effets anticholinergiques plus faibles que ceux des imipraminiques. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur obtenu sans action sérotoninergique, par la seule voie noradrénergique. *(démontré chez l'humain)*
- ↑ **sommeil** — Sédation d'origine H1. *(démontré chez l'humain)*
- ↑ **appetit** — Prise de poids, d'origine H1. *(démontré chez l'humain)*
- ↑ **moteur** — Abaissement du seuil épileptogène, plus marqué que sous imipraminiques, surtout en montant les doses. *(démontré chez l'humain)*
- ↓ **anxiete** — Anxiolyse surtout sédative, par H1 : l'inhibition sélective du NET pousserait plutôt à l'activation. *(mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail)*

> **À retenir.** Antidépresseur noradrénergique presque pur : utile quand on veut raisonner sur la noradrénaline sans la sérotonine, à condition d'accepter le risque convulsif.

### Dosulépine
*Antidépresseur tricyclique sédatif*

Tricyclique sédatif d'inhibition mixte, dont les données de liaison sont anciennes et moins précises que celles des autres imipraminiques. Sa cardiotoxicité en surdose est la plus élevée de la classe.

**France.** Commercialisée (PROTHIADEN).

**Posologie.** Dose faible 25 mg/j · dose moyenne 75 à 150 mg/j · dose haute 150 mg/j. *Source : RCP PROTHIADEN 75 mg, rubrique 4.2 (CIS 69699339) : 75 à 150 mg/j, posologie initiale 75 mg.*

**Dépendance à la dose.** Le rapport entre dose efficace et dose toxique est le plus étroit de la classe : monter les doses expose surtout au risque cardiaque.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A auto | ind | ++ | L'inhibition de la recapture de la 5-HT produit le même frein autorécepteur initial que les autres imipraminiques. |
| 1A post | ind | ++ | Hausse de 5-HT disponible après adaptation de l'autorécepteur. |
| 2A | ant | ++ | Le traitement prolongé réduit le nombre de sites 5-HT2 corticaux chez le rat ; l'affinité directe est documentée en micromolaire sur des préparations anciennes, donc à lire comme un ordre de grandeur. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| SERT | inhibiteur | ++ | Inhibition de la recapture de la 5-HT démontrée sur plaquettes humaines, de type compétitif ; le métabolite northiadène est moins puissant. |
| NET | inhibiteur | ++ | Inhibition mixte, comme les autres imipraminiques. Dans le cortex préfrontal, pauvre en DAT, le NET recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| H1 | ant | +++ | Sédation marquée : c'est son usage principal en pratique. |
| M1 | ant | ++ | Effets anticholinergiques. |

**Effets cliniques.**

- ↑ **sommeil** — Sédation marquée, raison habituelle de sa prescription. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **appetit** — Prise de poids, d'origine H1. *(démontré chez l'humain)*
- ↓ **digestif** — Constipation anticholinergique. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **humeur** — Efficacité antidépressive de classe des tricycliques : RR 1,24 contre placebo en médecine générale, NNT médian 9. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Anxiolyse et sédation d'emblée, par H1, alpha1 et 5-HT2A. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** Peu de données modernes de liaison et la marge toxique la plus étroite : il n'y a pas de raison mécanistique de la préférer à l'amitriptyline.

### Cyamémazine
*Phénothiazine, antipsychotique à profil anxiolytique*

Molécule française sans équivalent : son affinité pour le 5-HT2A (1,5 nM) est quatre fois supérieure à celle pour le D2, et son effet anxiolytique s'explique mieux par le blocage 5-HT2C que par le 5-HT3, pour lequel elle est pratiquement inactive.

**France.** Commercialisée (TERCIAN et génériques).

**Posologie.** Dose faible 25 à 50 mg/j · dose moyenne 50 à 300 mg/j · dose haute 300 à 600 mg/j. *Source : RCP TERCIAN 25 mg, rubrique 4.2 (CIS 63400513) : 50 à 300 mg/j, exceptionnellement 600 mg/j ; 25 à 100 mg/j dans l'anxiété ; au plus 100 mg/j chez le sujet âgé.*

**Dépendance à la dose.** Aux doses anxiolytiques (25 à 100 mg/j), ce sont les récepteurs 5-HT2A et 5-HT2C qui sont occupés les premiers ; le blocage D2 antipsychotique ne devient dominant qu'aux doses élevées. C'est l'inverse de l'ordre habituel chez les antipsychotiques de première génération.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | ant | +++ | Affinité la plus élevée de son profil, quatre fois supérieure à l'affinité D2 : c'est ce qui explique sa faible propension aux effets extrapyramidaux malgré sa nature de phénothiazine. |
| 2C | ant | +++ | Blocage puissant. Les auteurs en déduisent, à partir des seules affinités mesurées, que l'anxiolyse observée en clinique peut s'expliquer par cette cible et non par le 5-HT3 : c'est une inférence in vitro, pas une démonstration. |
| 7 | ant | ++ | Affinité notable pour le 5-HT7, du même ordre que celle de plusieurs antipsychotiques atypiques. |
| 3 | — | — | Affinité très faible : l'hypothèse d'un effet anxiolytique passant par le 5-HT3 est écartée par les données sur récepteur humain recombinant. |
| 1A post | — | — | Pas d'affinité notable pour le 5-HT1A. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| D2 | ant | +++ | Blocage à l'origine de l'effet antipsychotique ; le métabolite monodesméthylé a la même affinité et prolonge l'action. |
| H1 | ant | +++ | Sédation, renforcée par le métabolite sulfoxyde dont l'affinité H1 est élevée. |
| alpha1 | ant | ++ | Hypotension orthostatique. |
| M1 | ant | + | Effets anticholinergiques modérés. |

**Effets cliniques.**

- ↓ **anxiete** — Effet anxiolytique observé en clinique ; son rattachement au blocage 5-HT2C est une inférence tirée des affinités, le 5-HT3 étant écarté parce que l'affinité y est très faible. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **perception** — Effet antipsychotique par le blocage D2. *(démontré chez l'humain)*
- ↑ **sommeil** — Sédation marquée, d'origine H1 et 5-HT2A. *(démontré chez l'humain)*
- = **moteur** — Effets extrapyramidaux peu fréquents pour une phénothiazine, en raison du rapport 5-HT2A sur D2 favorable. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **appetit** — Prise de poids, d'origine H1. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- = **humeur** — Pas d'effet thymique propre : c'est un anxiolytique et un sédatif, pas un antidépresseur ni un thymorégulateur. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** L'anxiolyse s'explique mieux par le 5-HT2C que par le 5-HT3, pour lequel la molécule est pratiquement inactive. L'argument est celui des affinités comparées, pas d'un essai dédié : à présenter comme une hypothèse solide, pas comme un fait démontré.

### Méthylphénidate
*Psychostimulant, inhibiteur du NET et du DAT*

Bloqueur des transporteurs de la noradrénaline et de la dopamine, sans aucune affinité pour le SERT. Son affinité pour le NET dépasse même celle pour le DAT, ce qui est contraire à l'image d'un médicament purement dopaminergique.

**France.** Commercialisé (CONCERTA LP, RITALINE, QUASYM et autres).

**Posologie.** Dose faible 18 mg/j · dose moyenne 36 à 54 mg/j · dose haute 54 à 72 mg/j. *Source : RCP CONCERTA LP 36 mg, rubrique 4.2 (CIS 63930084) : paliers de 18 mg, au plus 54 mg/j chez l'enfant et 72 mg/j chez l'adulte.*

**Dépendance à la dose.** Les formes à libération prolongée visent une occupation stable des transporteurs : c'est la vitesse de montée de la concentration, plus que la dose, qui fait la différence entre effet thérapeutique et effet renforçateur.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A post | — | — | Une affinité directe pour le 5-HT1A et le 5-HT2B a été mesurée pour l'isomère d, mais le travail est exploratoire et ne dit pas s'il s'agit d'un agonisme ou d'un antagonisme : c'est une donnée de liaison, sans traduction clinique établie. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| NET | inhibiteur | +++ | Affinité élevée, supérieure à celle pour le DAT, portée par l'isomère d. Dans le cortex préfrontal, pauvre en DAT, le NET recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| DAT | inhibiteur | +++ | Blocage à l'origine de l'effet sur l'attention et de l'essentiel du potentiel d'abus. |
| SERT | inhibiteur | — | Aucune affinité mesurable : la sérotonine n'est pas concernée. |

**Effets cliniques.**

- ↑ **cognition** — Amélioration de l'attention soutenue, par la hausse de dopamine et de noradrénaline préfrontales. *(démontré chez l'humain)*
- ↓ **appetit** — Baisse de l'appétit, effet catécholaminergique classique. *(démontré chez l'humain)*
- ↓ **sommeil** — Insomnie d'endormissement si la prise est trop tardive. *(démontré chez l'humain)*
- = **humeur** — Pas d'effet antidépresseur établi : dans la méta-analyse des essais contrôlés, le méthylphénidate seul donne un odds ratio de 1,49 dont l'intervalle traverse 1 (0,88 à 2,54). Le signal de la classe vient surtout du modafinil, et il est plus net en appoint qu'en monothérapie. L'effet sur l'élan et la motivation ne vaut pas une action thymique. Exception documentée : la dépression après traumatisme crânien, où il fait mieux que le placebo. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — À contre-courant de la pharmacologie : dans le TDAH de l'enfant, les psychostimulants ont RÉDUIT le risque d'anxiété contre placebo (RR 0,86), et d'autant plus que la dose est forte. L'anxiété recule avec les symptômes du TDAH. Hors TDAH, la poussée noradrénergique reste anxiogène. *(démontré chez l'humain)*

> **À retenir.** Aucun récepteur du modèle n'est touché : il figure ici pour montrer ce qu'une molécule catécholaminergique pure fait aux jauges, et pour rappeler que son affinité NET dépasse son affinité DAT.

### Lisdexamfétamine
*Promédicament de la d-amfétamine, libérateur de catécholamines*

Promédicament clivé par les hématies en d-amfétamine, qui n'est pas un bloqueur mais un libérateur : elle inverse le sens des transporteurs et vide les vésicules. Le mécanisme diffère donc fondamentalement de celui du méthylphénidate.

**France.** Commercialisée (XURTA ; aussi connue sous le nom d'Elvanse à l'étranger).

**Posologie.** Dose faible 20 à 30 mg/j · dose moyenne 30 à 50 mg/j · dose haute 50 à 70 mg/j. *Source : RCP XURTA 30 mg, rubrique 4.2 (CIS 65874289) : dose initiale 30 mg/j (ou 20 mg), paliers de 10 à 20 mg, au plus 70 mg/j.*

**Dépendance à la dose.** Le clivage enzymatique plafonne la vitesse d'apparition de la d-amfétamine : c'est ce qui limite le potentiel d'abus et rend la réponse plus linéaire que celle de l'amfétamine immédiate.

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| DAT | inhibiteur | +++ | Transport inversé : la dopamine est expulsée dans la fente, et non simplement non recaptée. L'effet sur les jauges est plus fort qu'un simple blocage. |
| NET | inhibiteur | +++ | Même mécanisme de libération pour la noradrénaline. Dans le cortex préfrontal, pauvre en DAT, le NET recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| SERT | inhibiteur | + | Composante sérotoninergique faible pour la d-amfétamine, beaucoup plus marquée pour d'autres amfétamines substituées. |

**Effets cliniques.**

- ↑ **cognition** — Amélioration de l'attention maintenue toute la journée, du fait du profil pharmacocinétique du promédicament. *(démontré chez l'humain)*
- ↓ **appetit** — Baisse de l'appétit marquée, à l'origine de l'indication dans l'hyperphagie boulimique à l'étranger. *(démontré chez l'humain)*
- ↓ **sommeil** — Insomnie, dose-dépendante. *(démontré chez l'humain)*
- = **humeur** — Pas d'effet antidépresseur établi : l'appoint dans la dépression résistante a échoué en phase 3, et la méta-analyse donne un odds ratio de 1,21 non significatif (0,94 à 1,56). *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Même constat que le méthylphénidate : dans le TDAH, les psychostimulants réduisent le risque d'anxiété contre placebo (RR 0,86). Hors TDAH, et à dose supra-thérapeutique, la poussée noradrénergique est anxiogène. *(démontré chez l'humain)*

> **À retenir.** Libérateur, pas bloqueur : c'est la distinction qui explique que son effet dopaminergique dépasse celui du méthylphénidate à occupation égale des transporteurs.

### Bupropion
*Inhibiteur de la recapture de la noradrénaline et de la dopamine*

Le seul antidépresseur dépourvu d'action sérotoninergique : sur cortex frontal humain, son affinité pour le 5-HT2A est de l'ordre de 90 µM, c'est-à-dire nulle en pratique. Il est aussi un antagoniste non compétitif des récepteurs nicotiniques.

**France.** Commercialisé, mais dans la seule indication du sevrage tabagique (ZYBAN LP) : l'indication antidépressive n'existe pas en France.

**Posologie.** Dose faible 150 mg/j · dose moyenne 300 mg/j · dose haute 300 mg/j (dose maximale). *Source : RCP ZYBAN LP 150 mg, rubrique 4.2 (CIS 64556383) : 150 mg/j pendant 6 jours puis 300 mg/j, sans dépasser 300 mg/j.*

**Dépendance à la dose.** Le RCP français plafonne à 300 mg/j ; le risque convulsif est la raison de ce plafond et croît nettement au-delà.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 2A | — | — | Affinité de l'ordre de 90 µM sur cortex frontal humain : la plus faible des 25 antidépresseurs testés. |
| 1A post | — | — | Affinité de l'ordre de 170 µM : aucune action directe, et aucune action indirecte faute d'inhibition du SERT. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| NET | inhibiteur | ++ | Inhibition modérée, renforcée par l'hydroxybupropion qui s'accumule. Dans le cortex préfrontal, pauvre en DAT, le NET recapte aussi la dopamine : le bloquer y augmente donc la dopamine autant que la noradrénaline. |
| DAT | inhibiteur | ++ | Inhibition modérée : c'est l'autre moitié de son mécanisme. |
| SERT | inhibiteur | — | Aucun effet sérotoninergique cliniquement significatif, ni sur le transporteur ni sur les récepteurs postsynaptiques. |
| nicotiniques | ant | ++ | Blocage non compétitif des récepteurs alpha3bêta2 et alpha4bêta2, sans déplacement de la nicotine tritiée : c'est le mécanisme de son efficacité dans le sevrage tabagique. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur obtenu sans sérotonine, ce qui en fait l'argument le plus net contre l'idée que l'effet antidépresseur exige la voie sérotoninergique. *(démontré chez l'humain)*
- = **sexualite** — Absence de dysfonction sexuelle, attendue d'une molécule qui n'agit ni sur le SERT ni sur le 5-HT2A. *(démontré chez l'humain)*
- ↓ **appetit** — Pas de prise de poids, voire baisse de l'appétit. *(démontré chez l'humain)*
- ↓ **sommeil** — Effet plutôt activateur, insomnie si la prise est tardive. *(démontré chez l'humain)*
- ↑ **moteur** — Abaissement du seuil épileptogène, raison du plafond posologique. *(démontré chez l'humain)*
- ↑ **anxiete** — Le seul antidépresseur franchement activateur : pas d'action sérotoninergique, donc ni l'anxiolyse 5-HT1A ni la sédation. À éviter en première intention devant une anxiété marquée. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** La preuve vivante qu'un antidépresseur efficace peut ne toucher aucun récepteur de ce modèle : à garder sous la main quand l'effet sérotoninergique est mal toléré.

### Tianeptine
*Antidépresseur atypique, agoniste des récepteurs opioïdes mu*

Longtemps décrite comme un « activateur de la recapture de la sérotonine », formulation sans fondement réceptoriel. Sa cible identifiée est le récepteur opioïde mu, dont elle est un agoniste complet d'affinité modérée.

**France.** Commercialisée (STABLON), prescription encadrée en France.

**Posologie.** Dose faible 12,5 mg/j · dose moyenne 37,5 mg/j (12,5 mg trois fois par jour) · dose haute 37,5 mg/j (dose maximale). *Source : RCP STABLON 12,5 mg, rubrique 4.2 (CIS 65411280).*

**Dépendance à la dose.** La dose du RCP ne doit pas être dépassée : l'agonisme mu rend compte des mésusages à fortes doses, avec un tableau de dépendance aux opioïdes.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A post | — | — | Aucune action documentée sur les récepteurs 5-HT : après trois décennies de travaux, la cible identifiée est opioïde et non sérotoninergique. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| mu-opioïde | ag | ++ | Agoniste efficace du récepteur mu humain (Ki de l'ordre de 380 nM, EC50 de l'ordre de 190 nM), également agoniste delta à concentration bien plus élevée, inactif sur kappa. |

**Effets cliniques.**

- ↑ **humeur** — Effet antidépresseur et anxiolytique, rapporté par les auteurs à l'activation du récepteur mu. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Effet anxiolytique rapporté dans les essais français, rattaché à la plasticité hippocampique plutôt qu'à un récepteur 5-HT. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*

> **À retenir.** À connaître pour ce qu'elle n'est pas : elle ne touche aucun récepteur de ce modèle, et le risque de mésusage s'explique par son agonisme opioïde.

### Clonidine
*Agoniste alpha2-adrénergique et imidazoline I1*

Le miroir exact de la mirtazapine : même récepteur, sens opposé. Là où la mirtazapine bloque l'autorécepteur alpha2 et libère de la noradrénaline, la clonidine le stimule et éteint la décharge noradrénergique. Elle occupe aussi les récepteurs aux imidazolines I1, et n'a aucune cible sérotoninergique ni aucun transporteur.

**France.** Commercialisée (CATAPRESSAN). L'AMM française est limitée à l'hypertension artérielle : les usages psychiatriques (sevrage aux opiacés, TDAH, tics, cauchemars du syndrome de stress post-traumatique) sont tous hors AMM..

**Posologie.** Dose faible 0,15 mg/j · dose moyenne 0,30 à 0,60 mg/j en deux prises · dose haute 0,90 à 1,05 mg/j. *Source : RCP CATAPRESSAN 0,15 mg comprimé sécable, rubrique 4.2 (CIS 68678872) : 1 à 4 comprimés par jour en deux prises, exceptionnellement 6 à 7. Posologies de l'indication antihypertensive, les usages psychiatriques étant hors AMM..*

**Dépendance à la dose.** L'alpha2A postsynaptique est de HAUTE affinité et se laisse occuper en premier : à dose faible, c'est le bras préfrontal qui domine, celui de l'attention et de la réactivité émotionnelle. En montant, l'autorécepteur et les effets cardiovasculaires et sédatifs prennent le dessus, et ce sont l'hypotension et la bradycardie qui limitent la dose, pas l'effet central. L'arrêt brutal expose à un rebond hypertensif : la décroissance est obligatoire.

| Récepteur | Action | Intensité | Mécanisme et conséquence |
|---|---|---|---|
| 1A post | — | — | Aucune cible sérotoninergique : la clonidine ne figure dans ce modèle que par contraste. Tout ce qu'elle fait passe par le système noradrénergique, ce qui en fait le meilleur témoin pour isoler la part noradrénergique d'un effet clinique. |

**Cibles hors modèle.**

| Cible | Action | Intensité | Portée clinique |
|---|---|---|---|
| Alpha2 | ag | +++ | Stimulation des récepteurs alpha2 du tronc cérébral, autour du noyau du tractus solitaire : la décharge noradrénergique chute et la sympatho-inhibition périphérique s'installe. Le même récepteur, stimulé après la synapse dans le cortex préfrontal, renforce le contrôle descendant sur l'amygdale. Van Zwieten souligne que la sédation, la bouche sèche et les troubles sexuels passent eux aussi par l'alpha2 : on ne peut pas séparer l'effet recherché des effets indésirables sur cette cible. |
| Imidazoline I1 | ag | ++ | Seconde cible, dans le noyau réticulé latéral du bulbe, découverte en cherchant à séparer l'effet antihypertenseur de la sédation : la moxonidine et la rilménidine la stimulent sans toucher à l'alpha2. Sur le cœur isolé, l'effet de la clonidine est bloqué par l'éfaroxan comme par la yohimbine, ce qui montre qu'elle occupe les deux. |
| SERT | inhibiteur | — | Aucun transporteur de monoamine n'est touché : la clonidine agit uniquement sur des récepteurs. C'est le contre-exemple complet d'un IRSNa. |

**Effets cliniques.**

- = **humeur** — Aucun effet antidépresseur. Elle agit sur le même récepteur que la mirtazapine, mais en sens inverse : elle réduit la libération de noradrénaline au lieu de la lever, ce qui est l'opposé exact de ce qu'on attend d'un antidépresseur noradrénergique. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↓ **anxiete** — Atténuation des manifestations physiques de l'anxiété et du sevrage : tachycardie, sueurs, tremblement, agitation. Dans le sevrage aux opiacés, les agonistes alpha2 réduisent le risque de sevrage sévère contre placebo (RR 0,32) et font aller plus souvent au bout de la cure (RR 1,95) ; ils ne font pas mieux qu'une décroissance de méthadone et exposent à plus d'hypotension, et la lofexidine est mieux tolérée que la clonidine sur ce point. *(démontré chez l'humain)*
- ↑ **cognition** — Amélioration de l'attention soutenue et baisse de la réactivité émotionnelle, par l'alpha2A du cortex préfrontal, de haute affinité et donc occupé dès les faibles doses : c'est le fondement de l'usage dans le TDAH et les tics, mieux porté par la guanfacine, plus sélective du site postsynaptique. *(mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise)*
- ↑ **sommeil** — Sédation et somnolence, dose-dépendantes, par le même récepteur que l'effet recherché : c'est la raison pour laquelle on a cherché des agonistes I1 sélectifs. *(démontré chez l'humain)*
- ↓ **cardio** — Baisse de la pression artérielle par vasodilatation et sympatho-inhibition, bradycardie, hypotension orthostatique : seule indication retenue en France, et facteur limitant de la dose en psychiatrie. L'arrêt brutal expose à un rebond hypertensif. *(démontré chez l'humain)*

> **À retenir.** Le témoin inverse de la mirtazapine. Même cible, sens opposé : elle calme la tempête noradrénergique d'un sevrage sans jamais traiter une dépression. C'est la démonstration que ce qui compte n'est pas le récepteur touché, mais le sens dans lequel on le pousse.

## Niveaux de preuve

- **prouve** : Démontré chez l'humain (essais contrôlés ou données d'occupation)
- **quasi prouve** : Mécanisme établi in vitro ou in vivo, traduction clinique cohérente et largement admise
- **mecanistique** : Mécanisme solide mais preuve clinique encore indirecte — à présenter comme une hypothèse de travail

## Références

Tous les DOI ont été résolus et comparés à l'enregistrement Crossref (titre, premier auteur, année) ; aucun article n'est rétracté. 7 références anciennes n'ont pas de DOI et sont identifiées par leur PMID. Sauf mention contraire, les articles ont été lus au niveau du résumé, pas du texte intégral.

- `abbas2009` Abbas AI, Hedlund PB, Huang XP, Tran TB, Meltzer HY, Roth BL. Amisulpride is a potent 5-HT7 antagonist: relevance for antidepressant actions in vivo. Psychopharmacology (Berl). 2009;205(1):119-28. [DOI](https://doi.org/10.1007/s00213-009-1521-8) *(lu en entier (texte intégral PubMed Central))*
- `arnsten2007` Arnsten AFT. Catecholamine and second messenger influences on prefrontal cortical networks of « representational knowledge »: a rational bridge between genetics and the symptoms of mental illness. Cereb Cortex. 2007;17 Suppl 1:i6-15. [DOI](https://doi.org/10.1093/cercor/bhm033) *(résumé seulement (non lu en entier))*
- `arroll2009` Arroll B, Elley CR, Fishman T, et al. Antidepressants versus placebo for depression in primary care. Cochrane Database Syst Rev. 2009;(3):CD007954. [DOI](https://doi.org/10.1002/14651858.CD007954) *(résumé)*
- `bagdy2001` Bagdy G, Graf M, Anheuer ZE, Modos EA, Kantor S. Anxiety-like effects induced by acute fluoxetine, sertraline or m-CPP treatment are reversed by pretreatment with the 5-HT2C receptor antagonist SB-242084 but not the 5-HT1A receptor antagonist WAY-100635. Int J Neuropsychopharmacol. 2001;4(4):399-408. [DOI](https://doi.org/10.1017/S1461145701002632) *(résumé seulement (non lu en entier))*
- `baldwin2014` Baldwin DS, Anderson IM, Nutt DJ, et al. Evidence-based pharmacological treatment of anxiety disorders, post-traumatic stress disorder and obsessive-compulsive disorder: a revision of the 2005 guidelines from the British Association for Psychopharmacology. J Psychopharmacol. 2014;28(5):403-39. [DOI](https://doi.org/10.1177/0269881114525674) *(résumé)*
- `benyamina2008` Benyamina A, Arbus C, Nuss P, Garay RP, Neliat G, Hameg A. Affinity of cyamemazine metabolites for serotonin, histamine and dopamine receptor subtypes. Eur J Pharmacol. 2008;578(2-3):142-7. [DOI](https://doi.org/10.1016/j.ejphar.2007.09.025) *(résumé)*
- `boyer1999` Boyer P, Lecrubier Y, Stalla-Bourdillon A, Fleurot O. Amisulpride versus amineptine and placebo for the treatment of dysthymia. Neuropsychobiology. 1999;39(1):25-32. [DOI](https://doi.org/10.1159/000026556) *(résumé seulement (non lu en entier))*
- `briley1996` Briley M, Prost JF, Moret C. Preclinical pharmacology of milnacipran. Int Clin Psychopharmacol. 1996;11 Suppl 4:9-14. [DOI](https://doi.org/10.1097/00004850-199609004-00002) *(résumé)*
- `buckland2005` Buckland PR, Hoogendoorn B, Guy CA, et al. Low gene expression conferred by association of an allele of the 5-HT2C receptor gene with antipsychotic-induced weight gain. Am J Psychiatry. 2005;162(3):613-5. [DOI](https://doi.org/10.1176/appi.ajp.162.3.613) *(résumé seulement (non lu en entier))*
- `bymaster1996` Bymaster FP, Calligaro DO, Falcone JF, et al. Radioreceptor binding profile of the atypical antipsychotic olanzapine. Neuropsychopharmacology. 1996;14(2):87-96. [DOI](https://doi.org/10.1016/0893-133X%2894%2900129-N) *(résumé seulement (non lu en entier))*
- `bymaster2001` Bymaster FP, Dreshfield-Ahmad LJ, Threlkeld PG, et al. Comparative affinity of duloxetine and venlafaxine for serotonin and norepinephrine transporter in vitro and in vivo, human serotonin receptor subtypes, and other neuronal receptors. Neuropsychopharmacology. 2001;25(6):871-80. [DOI](https://doi.org/10.1016/S0893-133X%2801%2900298-6) *(résumé)*
- `bymaster2002` Bymaster FP, Zhang W, Carter PA, Shaw J, Chernet E, Phebus L, Wong DT, Perry KW. Fluoxetine, but not other selective serotonin uptake inhibitors, increases norepinephrine and dopamine extracellular levels in prefrontal cortex. Psychopharmacology (Berl). 2002;160(4):353-61. [DOI](https://doi.org/10.1007/s00213-001-0986-x) *(résumé seulement (non lu en entier))*
- `cass1995` Cass WA, Gerhardt GA. In vivo assessment of dopamine uptake in rat medial prefrontal cortex: comparison with dorsal striatum and nucleus accumbens. J Neurochem. 1995;65(1):201-7. [DOI](https://doi.org/10.1046/j.1471-4159.1995.65010201.x) *(résumé seulement (non lu en entier))*
- `celada2013` Celada P, Bortolozzi A, Artigas F. Serotonin 5-HT1A receptors as targets for agents to treat psychiatric disorders: rationale and current status of research. CNS Drugs. 2013;27(9):703-16. [DOI](https://doi.org/10.1007/s40263-013-0071-0) *(résumé seulement (non lu en entier))*
- `chembl2026` ChEMBL v34 (EMBL-EBI), entrées « mechanism of action » curées à partir des notices DailyMed. Consultée le 18/12/2026. *(base de données, non un article)*
- `cheng2021` Cheng YS, Tseng PT, Wu YC, Tu YK, et al. Therapeutic benefits of pharmacologic and nonpharmacologic treatments for depressive symptoms after traumatic brain injury: a systematic review and network meta-analysis. J Psychiatry Neurosci. 2021;46(1):E196-E207. [DOI](https://doi.org/10.1503/jpn.190122) *(résumé seulement (non lu en entier))*
- `cipriani2018` Cipriani A, Furukawa TA, Salanti G, et al. Comparative efficacy and acceptability of 21 antidepressant drugs for the acute treatment of adults with major depressive disorder: a systematic review and network meta-analysis. Lancet. 2018;391(10128):1357-66. [DOI](https://doi.org/10.1016/S0140-6736%2817%2932802-7) *(résumé)*
- `coughlin2015` Coughlin CG, Cohen SC, Mulqueen JM, et al. Meta-analysis: reduced risk of anxiety with psychostimulant treatment in children with attention-deficit/hyperactivity disorder. J Child Adolesc Psychopharmacol. 2015;25(8):611-7. [DOI](https://doi.org/10.1089/cap.2015.0075) *(résumé)*
- `cross2016` Cross AJ, Widzowski D, Maciag C, et al. Quetiapine and its metabolite norquetiapine: translation from in vitro pharmacology to in vivo efficacy in rodent models. Br J Pharmacol. 2016;173(1):155-66. [DOI](https://doi.org/10.1111/bph.13346) *(résumé seulement (non lu en entier))*
- `cummings2014` Cummings J, Isaacson S, Mills R, et al. Pimavanserin for patients with Parkinson's disease psychosis: a randomised, placebo-controlled phase 3 trial. Lancet. 2014;383(9916):533-40. [DOI](https://doi.org/10.1016/S0140-6736%2813%2962106-6) *(résumé seulement (non lu en entier))* — Une correction est publiée (Lancet. 2014;384(9937):28).
- `cuomo2019` Cuomo A, Ballerini A, Bruni AC, et al. Clinical guidance for the use of trazodone in major depressive disorder and concomitant conditions: pharmacology and clinical practice. Riv Psichiatr. 2019;54(4):137-149. [DOI](https://doi.org/10.1708/3202.31796) *(résumé seulement (non lu en entier))*
- `cusack1994` Cusack B, Nelson A, Richelson E. Binding of antidepressants to human brain receptors: focus on newer generation compounds. Psychopharmacology (Berl). 1994;114(4):559-65. [DOI](https://doi.org/10.1007/BF02244985) *(résumé)*
- `david2016` David DJ, Tritschler L, Guilloux JP, Gardier AM, Sanchez C, Gaillard R. Propriétés pharmacologiques de la vortioxétine et leurs conséquences précliniques. Encephale. 2016;42(1 Suppl 1):1S12-23. [DOI](https://doi.org/10.1016/S0013-7006%2816%2930015-X) *(résumé seulement (non lu en entier))*
- `deboer1996` de Boer T. The pharmacologic profile of mirtazapine. J Clin Psychiatry. 1996;57 Suppl 4:19-25. [PubMed](https://pubmed.ncbi.nlm.nih.gov/8636062/) *(résumé seulement (non lu en entier) ; sans DOI, identifié par son PMID)*
- `diggory1985` Diggory GL, Buckett WR. Decreased 5-HT2 but not 5-HT1 receptor binding in cortex of rat after chronic administration of dothiepin. Neuropharmacology. 1985;24(4):275-8. [DOI](https://doi.org/10.1016/0028-3908%2885%2990131-5) *(résumé)* — Chez le rat, après 24 jours de traitement : réduction du nombre de sites 5-HT2 corticaux.
- `dubovsky2009` Dubovsky SL, Warren C. Agomelatine, a melatonin agonist with antidepressant properties. Expert Opin Investig Drugs. 2009;18(10):1533-40. [DOI](https://doi.org/10.1517/13543780903292634) *(résumé seulement (non lu en entier))*
- `duric2017` Duric V, Banasr M, Franklin T, et al. Cariprazine exhibits anxiolytic and dopamine D3 receptor-dependent antidepressant effects in the chronic stress model. Int J Neuropsychopharmacol. 2017;20(10):788-796. [DOI](https://doi.org/10.1093/ijnp/pyx038) *(résumé seulement (non lu en entier))*
- `ferrescoy2013` Ferrés-Coy A, Santana N, Castañé A, et al. Acute 5-HT1A autoreceptor knockdown increases antidepressant responses and serotonin release in stressful conditions. Psychopharmacology (Berl). 2013;225(1):61-74. [DOI](https://doi.org/10.1007/s00213-012-2795-9) *(résumé seulement (non lu en entier))*
- `fulton1982` Fulton A, Norman TR, Cheng H, Burrows GD. Assessment of the antidepressant activity of dothiepin and its metabolites by preclinical tests. J Affect Disord. 1982;4(3):261-9. [DOI](https://doi.org/10.1016/0165-0327%2882%2990010-6) *(résumé)* — Travail ancien : IC50 micromolaires sur homogénats de rat et plaquettes humaines, à ne pas comparer aux Ki nanomolaires des études récentes.
- `gassaway2014` Gassaway MM, Rives ML, Kruegel AC, Javitch JA, Sames D. The atypical antidepressant and neurorestorative agent tianeptine is a μ-opioid receptor agonist. Transl Psychiatry. 2014;4(7):e411. [DOI](https://doi.org/10.1038/tp.2014.30) *(résumé)*
- `goldberg2003` Goldberg JF, Truman CJ. Antidepressant-induced mania: an overview of current controversies. Bipolar Disord. 2003;5(6):407-20. [DOI](https://doi.org/10.1046/j.1399-5618.2003.00067.x) *(résumé seulement (non lu en entier))*
- `gowing2016` Gowing L, Farrell M, Ali R, White JM. Alpha2-adrenergic agonists for the management of opioid withdrawal. Cochrane Database Syst Rev. 2016;(5):CD002024. [DOI](https://doi.org/10.1002/14651858.CD002024.pub5) *(résumé)*
- `guay2012` Guay DR. Vilazodone hydrochloride, a combined SSRI and 5-HT1A receptor agonist for major depressive disorder. Consult Pharm. 2012;27(12):857-67. [DOI](https://doi.org/10.4140/TCP.n.2012.857) *(résumé seulement (non lu en entier))*
- `hameg2003` Hameg A, Bayle F, Nuss P, Dupuis P, Garay RP, Dib M. Affinity of cyamemazine, an anxiolytic antipsychotic drug, for human recombinant dopamine vs. serotonin receptor subtypes. Biochem Pharmacol. 2003;65(3):435-40. [DOI](https://doi.org/10.1016/s0006-2952%2802%2901515-0) *(résumé)*
- `heal2013` Heal DJ, Smith SL, Gosden J, Nutt DJ. Amphetamine, past and present — a pharmacological and clinical perspective. J Psychopharmacol. 2013;27(6):479-96. [DOI](https://doi.org/10.1177/0269881113482532) *(résumé)*
- `hedlund2005` Hedlund PB, Huitron-Resendiz S, Henriksen SJ, Sutcliffe JG. 5-HT7 receptor inhibition and inactivation induce antidepressantlike behavior and sleep pattern. Biol Psychiatry. 2005;58(10):831-7. [DOI](https://doi.org/10.1016/j.biopsych.2005.05.012) *(résumé seulement (non lu en entier))*
- `ishibashi2010` Ishibashi T, Horisawa T, Tokuda K, et al. Pharmacological profile of lurasidone, a novel antipsychotic agent with potent 5-HT7 and 5-HT1A receptor activity. J Pharmacol Exp Ther. 2010;334(1):171-81. [DOI](https://doi.org/10.1124/jpet.110.167346) *(résumé seulement (non lu en entier))*
- `kim2007` Kim SF, Huang AS, Snowman AM, Teuscher C, Snyder SH. Antipsychotic drug-induced weight gain mediated by histamine H1 receptor-linked activation of hypothalamic AMP-kinase. Proc Natl Acad Sci U S A. 2007;104(9):3456-9. [DOI](https://doi.org/10.1073/pnas.0611417104) *(résumé seulement (non lu en entier))*
- `koch2002` Koch S, Perry KW, Nelson DL, Conway RG, Threlkeld PG, Bymaster FP. R-fluoxetine increases extracellular DA, NE, as well as 5-HT in rat prefrontal cortex and hypothalamus: an in vivo microdialysis and receptor binding study. Neuropsychopharmacology. 2002;27(6):949-59. [DOI](https://doi.org/10.1016/S0893-133X%2802%2900377-9) *(résumé seulement (non lu en entier))*
- `kroeze2003` Kroeze WK, Hufeisen SJ, Popadak BA, et al. H1-histamine receptor affinity predicts short-term weight gain for typical and atypical antipsychotic drugs. Neuropsychopharmacology. 2003;28(3):519-26. [DOI](https://doi.org/10.1038/sj.npp.1300027) *(résumé seulement (non lu en entier))*
- `lecrubier1997` Lecrubier Y, Boyer P, Turjanski S, Rein W. Amisulpride versus imipramine and placebo in dysthymia and major depression. J Affect Disord. 1997;43(2):95-103. [DOI](https://doi.org/10.1016/s0165-0327%2896%2900103-6) *(résumé seulement (non lu en entier))*
- `li2005` Li Z, Ichikawa J, Huang M, Prus AJ, Dai J, Meltzer HY. ACP-103, a 5-HT2A/2C inverse agonist, potentiates haloperidol-induced dopamine release in rat medial prefrontal cortex and nucleus accumbens. Psychopharmacology (Berl). 2005;183(2):144-53. [DOI](https://doi.org/10.1007/s00213-005-0170-9) *(résumé seulement (non lu en entier))*
- `lunn2014` Lunn MPT, Hughes RAC, Wiffen PJ. Duloxetine for treating painful neuropathy, chronic pain or fibromyalgia. Cochrane Database Syst Rev. 2014;(1):CD007115. [DOI](https://doi.org/10.1002/14651858.CD007115.pub3) *(résumé)*
- `maeda2014` Maeda K, Lerdrup L, Sugino H, et al. Brexpiprazole II: antipsychotic-like and procognitive effects of a novel serotonin-dopamine activity modulator. J Pharmacol Exp Ther. 2014;350(3):605-14. [DOI](https://doi.org/10.1124/jpet.114.213819) *(résumé seulement (non lu en entier))* — Un erratum est publié (J Pharmacol Exp Ther. 2014;351(3):686-7) : aucune valeur chiffrée de cet article n'est reprise dans la base.
- `markowitz2006` Markowitz JS, DeVane CL, Pestreich LK, Patrick KS, Muniz R. A comprehensive in vitro screening of d-, l-, and dl-threo-methylphenidate: an exploratory study. J Child Adolesc Psychopharmacol. 2006;16(6):687-98. [DOI](https://doi.org/10.1089/cap.2006.16.687) *(résumé)*
- `mcintyre2017` McIntyre RS, Lee Y, Zhou AJ, Rosenblat JD, et al. The efficacy of psychostimulants in major depressive episodes: a systematic review and meta-analysis. J Clin Psychopharmacol. 2017;37(4):412-18. [DOI](https://doi.org/10.1097/JCP.0000000000000723) *(résumé seulement (non lu en entier))*
- `meltzer2003` Meltzer HY, Alphs L, Green AI, et al. Clozapine treatment for suicidality in schizophrenia: International Suicide Prevention Trial (InterSePT). Arch Gen Psychiatry. 2003;60(1):82-91. [DOI](https://doi.org/10.1001/archpsyc.60.1.82) *(résumé)*
- `mukaddam1997` Mukaddam-Daher S, Lambert C, Gutkowska J. Clonidine and ST-91 may activate imidazoline binding sites in the heart to release atrial natriuretic peptide. Hypertension. 1997;30(1 Pt 1):83-7. [DOI](https://doi.org/10.1161/01.hyp.30.1.83) *(résumé)*
- `owens1997` Owens MJ, Morgan WN, Plott SJ, Nemeroff CB. Neurotransmitter receptor and transporter binding profile of antidepressants and their metabolites. J Pharmacol Exp Ther. 1997;283(3):1305-22. [PubMed](https://pubmed.ncbi.nlm.nih.gov/9400006/) *(résumé seulement (non lu en entier) ; sans DOI, identifié par son PMID)*
- `pae2007` Pae CU, Patkar AA. Paroxetine: current status in psychiatry. Expert Rev Neurother. 2007;7(2):107-20. [DOI](https://doi.org/10.1586/14737175.7.2.107) *(résumé seulement (non lu en entier) ; revue portant un erratum publié (Expert Rev Neurother 2007;7(3):313-4))*
- `palvimaki1998` Pälvimäki EP, Majasuo H, Kuoppamäki M, Männistö PT, Syvälahti E, Hietala J. Deramciclane, a putative anxiolytic drug, is a serotonin 5-HT2C receptor inverse agonist but fails to induce 5-HT2C receptor down-regulation. Psychopharmacology (Berl). 1998;136(2):99-104. [DOI](https://doi.org/10.1007/s002130050544) *(résumé seulement (non lu en entier) ; citée pour le concept d'agonisme inverse au 5-HT2C)*
- `poyurovsky2006` Poyurovsky M, Pashinian A, Weizman R, Fuchs C, Weizman A. Low-dose mirtazapine: a new option in the treatment of antipsychotic-induced akathisia. A randomized, double-blind, placebo- and propranolol-controlled trial. Biol Psychiatry. 2006;59(11):1071-7. [DOI](https://doi.org/10.1016/j.biopsych.2005.12.007) *(résumé seulement (non lu en entier))*
- `prieto2010` Prieto E, Micó JA, Meana JJ, Majadas S. Neurobiological bases of quetiapine antidepressant effect in the bipolar disorder. Actas Esp Psiquiatr. 2010;38(1):22-32. [PubMed](https://pubmed.ncbi.nlm.nih.gov/20931407/) *(résumé seulement (non lu en entier) ; sans DOI, identifié par son PMID)*
- `racagni2011` Racagni G, Riva MA, Molteni R, et al. Mode of action of agomelatine: synergy between melatonergic and 5-HT2C receptors. World J Biol Psychiatry. 2011;12(8):574-87. [DOI](https://doi.org/10.3109/15622975.2011.595823) *(résumé seulement (non lu en entier))*
- `rickels1993` Rickels K, Downing R, Schweizer E, Hassman H. Antidepressants for the treatment of generalized anxiety disorder. A placebo-controlled comparison of imipramine, trazodone, and diazepam. Arch Gen Psychiatry. 1993;50(11):884-95. [DOI](https://doi.org/10.1001/archpsyc.1993.01820230054005) *(résumé)*
- `rogoz1999` Rogóz Z, Skuza G, Maj J. Pharmacological profile of milnacipran, a new antidepressant, given acutely. Pol J Pharmacol. 1999;51(4):317-22. [PubMed](https://pubmed.ncbi.nlm.nih.gov/10540963/) *(résumé)*
- `sanchez2015` Sanchez C, Asin KE, Artigas F. Vortioxetine, a novel antidepressant with multimodal activity: review of preclinical and clinical data. Pharmacol Ther. 2015;145:43-57. [DOI](https://doi.org/10.1016/j.pharmthera.2014.07.001) *(résumé seulement (non lu en entier))*
- `sato2013` Sato H, Ito C, Tashiro M, et al. Histamine H1 receptor occupancy by the new-generation antidepressants fluvoxamine and mirtazapine: a positron emission tomography study in healthy volunteers. Psychopharmacology (Berl). 2013;230(2):227-34. [DOI](https://doi.org/10.1007/s00213-013-3146-1) *(résumé seulement (non lu en entier))*
- `schotte1996` Schotte A, Janssen PF, Gommeren W, et al. Risperidone compared with new and reference antipsychotic drugs: in vitro and in vivo receptor binding. Psychopharmacology (Berl). 1996;124(1-2):57-73. [DOI](https://doi.org/10.1007/BF02245606) *(résumé seulement (non lu en entier))*
- `slemmer2000` Slemmer JE, Martin BR, Damaj MI. Bupropion is a nicotinic antagonist. J Pharmacol Exp Ther. 2000;295(1):321-7. [PubMed](https://pubmed.ncbi.nlm.nih.gov/10991997/) *(résumé)* — Pas de DOI : identifié par son PMID.
- `sonntag1996` Sonntag A, Rothe B, Guldner J, Yassouridis A, Holsboer F, Steiger A. Trimipramine and imipramine exert different effects on the sleep EEG and on nocturnal hormone secretion during treatment of major depression. Depression. 1996;4(1):1-13. [DOI](https://doi.org/10.1002/%28SICI%291522-7162%281996%294:1<1::AID-DEPR1>3.0.CO;2-S) *(résumé seulement (non lu en entier))*
- `stahl2004` Stahl SM, Pradko JF, Haight BR, Modell JG, Rockett CB, Learned-Coughlin S. A review of the neuropharmacology of bupropion, a dual norepinephrine and dopamine reuptake inhibitor. Prim Care Companion J Clin Psychiatry. 2004;6(4):159-66. [DOI](https://doi.org/10.4088/pcc.v06n0403) *(résumé)* — Revue cofinancée par le fabricant (GlaxoSmithKline) : les données de liaison qu'elle reprend sont confirmées par Cusack 1994 et Wander 1986.
- `stahl2009` Stahl SM. Mechanism of action of trazodone: a multifunctional drug. CNS Spectr. 2009;14(10):536-46. [DOI](https://doi.org/10.1017/s1092852900024020) *(non lu (résumé non disponible dans la notice PubMed) — citée pour la pharmacologie dose-dépendante de la trazodone, point également couvert par Cuomo 2019)*
- `thase2015` Thase ME, Youakim JM, Skuban A, et al. Efficacy and safety of adjunctive brexpiprazole 2 mg in major depressive disorder: a phase 3, randomized, placebo-controlled study in patients with inadequate response to antidepressants. J Clin Psychiatry. 2015;76(9):1224-31. [DOI](https://doi.org/10.4088/JCP.14m09688) *(résumé)*
- `urban2007` Urban JD, Vargas GA, von Zastrow M, Mailman RB. Aripiprazole has functionally selective actions at dopamine D2 receptor-mediated signaling pathways. Neuropsychopharmacology. 2007;32(1):67-77. [DOI](https://doi.org/10.1038/sj.npp.1301071) *(résumé seulement (non lu en entier))*
- `vanzwieten1997` van Zwieten PA. Centrally acting antihypertensives: a renaissance of interest. Mechanisms and haemodynamics. J Hypertens Suppl. 1997;15(1):S3-8. [PubMed](https://pubmed.ncbi.nlm.nih.gov/9050980/) *(résumé)*
- `voruganti2004` Voruganti LP, Awad AG. Is neuroleptic dysphoria a variant of drug-induced extrapyramidal side effects? Can J Psychiatry. 2004;49(5):285-9. [DOI](https://doi.org/10.1177/070674370404900502) *(résumé)*
- `wander1986` Wander TJ, Nelson A, Okazaki H, Richelson E. Antagonism by antidepressants of serotonin S1 and S2 receptors of normal human brain in vitro. Eur J Pharmacol. 1986;132(2-3):115-21. [DOI](https://doi.org/10.1016/0014-2999%2886%2990596-0) *(résumé)*
- `wayment2001` Wayment HK, Schenk JO, Sorg BA. Characterization of extracellular dopamine clearance in the medial prefrontal cortex: role of monoamine uptake and monoamine oxidase inhibition. J Neurosci. 2001;21(1):35-44. [DOI](https://doi.org/10.1523/JNEUROSCI.21-01-00035.2001) *(résumé seulement (non lu en entier))*
- `wesolowska2006` Wesołowska A, Nikiforuk A, Stachowicz K. Potential anxiolytic and antidepressant effects of the selective 5-HT7 receptor antagonist SB 269970 after intrahippocampal administration to rats. Eur J Pharmacol. 2006;553(1-3):185-90. [DOI](https://doi.org/10.1016/j.ejphar.2006.09.064) *(résumé seulement (non lu en entier))*
- `westenberg1999` Westenberg HG. Pharmacology of antidepressants: selectivity or multiplicity? J Clin Psychiatry. 1999;60 Suppl 17:4-8. [PubMed](https://pubmed.ncbi.nlm.nih.gov/10446734/) *(résumé seulement (non lu en entier) ; sans DOI, identifié par son PMID)*
- `williams2004` Williams JM, Steketee JD. Characterization of dopamine transport in crude synaptosomes prepared from rat medial prefrontal cortex. J Neurosci Methods. 2004;137(2):161-5. [DOI](https://doi.org/10.1016/j.jneumeth.2004.02.022) *(résumé seulement (non lu en entier))*
- `wolf2001` Wolf R, Dykierek P, Gattaz WF, et al. Differential effects of trimipramine and fluoxetine on sleep in geriatric depression. Pharmacopsychiatry. 2001;34(2):60-5. [DOI](https://doi.org/10.1055/s-2001-15183) *(résumé seulement (non lu en entier))*
- `wood2001` Wood MD, Reavill C, Trail B, et al. SB-243213; a selective 5-HT2C receptor inverse agonist with improved anxiolytic profile. Neuropharmacology. 2001;41(2):186-99. [DOI](https://doi.org/10.1016/s0028-3908%2801%2900054-5) *(résumé seulement (non lu en entier))*
- `yatham2018` Yatham LN, Kennedy SH, Parikh SV, et al. Canadian Network for Mood and Anxiety Treatments (CANMAT) and International Society for Bipolar Disorders (ISBD) 2018 guidelines for the management of patients with bipolar disorder. Bipolar Disord. 2018;20(2):97-170. [DOI](https://doi.org/10.1111/bdi.12609) *(résumé)*
- `yokoi2002` Yokoi F, Gründer G, Biziere K, et al. Dopamine D2 and D3 receptor occupancy in normal humans treated with the antipsychotic drug aripiprazole (OPC 14597): a study using positron emission tomography and [11C]raclopride. Neuropsychopharmacology. 2002;27(2):248-59. [DOI](https://doi.org/10.1016/S0893-133X%2802%2900304-4) *(résumé seulement (non lu en entier))*
- `zhang2000` Zhang W, Perry KW, Wong DT, Potts BD, Bao J, Tollefson GD, Bymaster FP. Synergistic effects of olanzapine and other antipsychotic agents in combination with fluoxetine on norepinephrine and dopamine release in rat prefrontal cortex. Neuropsychopharmacology. 2000;23(3):250-62. [DOI](https://doi.org/10.1016/S0893-133X%2800%2900119-6) *(résumé seulement (non lu en entier))*

Métadonnées et résumés issus de PubMed ; mécanismes d'action recoupés avec ChEMBL v34 (EMBL-EBI).
