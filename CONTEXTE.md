# Contexte global du projet « MODELE 5 HT »

## Pourquoi ce projet

Leo, psychiatre spécialisé en neuropsychopharmacologie, défend une prescription plus précise des psychotropes déjà disponibles, fondée sur leur mécanisme d'action. Ce projet est un modèle graphique interactif pour **comprendre et retenir** ce que produit l'action d'un médicament (agoniste, agoniste partiel, antagoniste, agoniste inverse) sur chaque récepteur sérotoninergique, et ce que cela change en clinique.

## Public

- Leo lui-même (révision, raisonnement clinique)
- Les internes de psychiatrie (enseignement)

Le niveau attendu est donc celui d'un clinicien : précis sur le mécanisme, sans viser l'exhaustivité d'une revue de pharmacologie fondamentale.

## Format

- Une **page web interactive** (HTML/CSS/JS, sans serveur), consultable dans le navigateur et projetable en cours.
- **Fond sombre et couleurs vives** : chaque domaine clinique a sa couleur.
- Interface en français.

## Périmètre scientifique

### Récepteurs retenus (ceux qui comptent en clinique psychiatrique)

| Récepteur | Points à montrer |
|---|---|
| 5-HT1A **autorécepteur** (somatodendritique, raphé) | Rétrocontrôle négatif sur la décharge des neurones 5-HT ; désensibilisation progressive sous traitement |
| 5-HT1A **postsynaptique** (cortex, hippocampe) | Effet anxiolytique et antidépresseur |
| 5-HT1B (autorécepteur terminal et hétérorécepteur) | Rétrocontrôle de la libération au niveau de la terminaison |
| 5-HT2A | Cible clé des antipsychotiques de 2e génération (sommeil, effets moteurs, perception) |
| 5-HT2C | Frein des voies DA et NA via les interneurones GABA ; appétit et poids |
| 5-HT3 | Nausées et effets digestifs des sérotoninergiques |
| 5-HT7 | Cible de plusieurs antidépresseurs et antipsychotiques récents (humeur, rythmes circadiens) |

5-HT1D, 5-HT2B, 5-HT4 et 5-HT6 restent hors du cœur du modèle. On pourra les citer en note quand c'est utile (par exemple la sécurité valvulaire liée à 5-HT2B).

SERT n'a pas de vue dédiée. L'effet des ISRS apparaît seulement comme une hausse indirecte de la 5-HT synaptique qui active tous les récepteurs.

### Niveau de preuve

On ne retient que les effets **prouvés ou quasi prouvés** chez l'humain. Les hypothèses seulement précliniques sont exclues, ou signalées comme telles si elles sont indispensables à la compréhension.

### Nuances pharmacologiques

On ne retient que celles qui ont une traduction clinique pour des médicaments réellement utilisés en psychiatrie (agoniste partiel, antagoniste, agoniste inverse). L'accent porte sur :

1. **la conséquence clinique** de chaque action ;
2. **le rétrocontrôle** qu'elle déclenche (autorécepteurs, boucles de régulation) ;
3. la distinction **autorécepteur ou postsynaptique**.

Les Ki ne sont pas affichés. On utilise une **échelle qualitative** (+ / ++ / +++).

## Fonctionnalités prévues

1. **Vue synapse** : neurone du raphé, terminaison et neurones cibles, avec les récepteurs placés anatomiquement. Un clic ouvre la fiche du récepteur.
2. **Fiche récepteur** : deux colonnes, « stimulation » et « blocage ». Chaque effet est une pastille colorée par domaine clinique, avec ↑ ou ↓. Viennent ensuite le mécanisme en une ligne, le rétrocontrôle et les médicaments de référence.
3. **Curseur d'intensité** : il fait varier le niveau d'occupation du récepteur (faible → élevée) pour voir les effets apparaître ou s'amplifier. L'échelle reste qualitative et relative, sans posologie.
4. **Niveaux de 5-HT, DA et NA** : jauges relatives de la neurotransmission sérotoninergique, dopaminergique et noradrénergique dans les régions pertinentes (par exemple le cortex préfrontal), qui réagissent aux actions choisies.
5. **Axe temporel** : effet aigu (premiers jours) puis adaptation (semaines), pour montrer le rétrocontrôle des autorécepteurs et sa désensibilisation, ce qui explique le délai d'action des antidépresseurs.
6. **Matrice récepteur × action** : vue de synthèse imprimable pour la mémorisation.
7. Plus tard : un **profil par médicament** (l'empreinte réceptorielle d'une molécule s'allume et la page fait la somme des effets) et un **mode quiz** pour les internes.

## Domaines cliniques (code couleur)

Humeur, anxiété, sommeil, appétit et poids, cognition, perception et psychose, moteur (effets extrapyramidaux), digestif et nausées, sexualité.

## Organisation technique prévue

- `data/` : les données au format JSON (récepteurs, effets, médicaments, niveau de preuve, références), séparées de l'affichage pour que Leo puisse les relire et les corriger.
- `index.html`, `css/` et `js/` : la page interactive, sans étape de compilation.
- Chaque affirmation clinique de la base est rattachée à une référence (revue ou essai clinique), pour qu'on puisse la vérifier.

## Principes

- Le modèle est un **outil pédagogique** pour les cliniciens. Il ne remplace ni le RCP ni le jugement clinique. Depuis le 29 décembre 2026, chaque molécule porte une posologie indicative à trois crans (champ `doses`), reprise de la rubrique 4.2 du RCP français ou de la notice FDA pour les molécules non commercialisées en France, uniquement pour situer le curseur de dose.
- Il simplifie les mécanismes et l'assume : ce qu'il montre est relatif et schématique.
- Leo valide le contenu scientifique avant chaque mise en ligne.

---

# Second modèle : glutamate et anticonvulsivants

Demandé par Leo le 30 décembre 2026 : « maintenant il me faudrait la même chose
avec les glutamate type anticonvulsivant ». Page distincte, `glutamate.html`,
données dans `data/glutamate.json`. Un troisième outil est prévu ensuite, qui
montrera les interactions entre plusieurs molécules sur les neurotransmetteurs :
il n'est pas construit, mais les structures de données sont posées pour lui.

## Pourquoi la transposition n'est pas directe

Côté sérotonine, une molécule agit sur un récepteur couplé à une protéine G, et
le quadruplet agoniste / agoniste partiel / antagoniste / agoniste inverse suffit
à tout dire. Côté glutamate, la majorité des cibles sont des canaux
voltage-dépendants, une protéine vésiculaire, une sous-unité auxiliaire ou des
enzymes. Trois écarts en découlent.

1. **Le vocabulaire des actions est élargi** : blocage dépendant de l'usage et du
   voltage, modulation allostérique positive ou négative, inhibition
   enzymatique, liaison vésiculaire, liaison à une sous-unité. Le quadruplet
   d'origine ne vaut que sur NMDA, AMPA, kainate, GABA-A et mGluR.
2. **La dépendance d'usage remplace la distinction autorécepteur /
   postsynaptique** comme axe central : un bloqueur Nav freine d'autant plus le
   neurone qu'il décharge vite et longtemps, ce qui éteint la décharge
   pathologique sans éteindre la transmission normale.
3. **Cinq jauges au lieu de trois**, parce que la kétamine fait monter le
   glutamate libéré et baisser le signal NMDA en même temps : glutamate libéré,
   signal NMDA, signal AMPA, tonus GABA, capacité de décharge soutenue. Et
   quatre crans de temps au lieu de trois : heures, jours, semaines, équilibre.

## Périmètre du pilote (tranché par Leo le 30/12)

Quatre molécules — lamotrigine, valproate, lithium, kétamine et eskétamine — et
treize cibles, dont huit touchées par le pilote. Les cinq autres (α2δ, SV2A,
kainate, GABA-A, anhydrase carbonique) sont déclarées et marquées `hors_pilote` :
elles attendent les molécules de l'extension (carbamazépine, oxcarbazépine,
topiramate, lévétiracétam, prégabaline, gabapentine, clonazépam, mémantine,
perampanel).

## Ce que le modèle doit faire voir

- **Mémantine contre kétamine** : même site PCP du même récepteur, et pas d'effet
  antidépresseur. Ce qui les sépare est la cinétique du blocage, pas la cible.
- **Lamotrigine contre carbamazépine** : même canal sodique, polarités thymiques
  opposées. Le modèle écrit cette limite au lieu de la combler.
- **Lithium et valproate** : convergence sur la transcription dépendante de Wnt
  par deux voies distinctes, GSK-3β pour l'un, histone désacétylase pour l'autre.
- **Les jauges plates du lithium** : ses cibles sont intracellulaires, donc elles
  ne déplacent aucune jauge synaptique. C'est une information, pas une lacune, et
  un cartel le dit à l'écran.
