#!/usr/bin/env python3
"""Régénère data/TABLEAU-MOLECULES.md à partir de data/medicaments.json.

À lancer depuis la racine du dépôt après toute modification de medicaments.json,
pour que le tableau lisible et la base ne divergent pas :

    python3 data/outils/generer-tableau.py
"""

import json, collections

d = json.load(open('data/medicaments.json', encoding='utf-8'))
mols = {m['id']: m for m in d['molecules']}
RECS = ["1a-auto", "1a-post", "1b", "2a", "2c", "3", "7"]
ENTETE = {"1a-auto": "1A auto", "1a-post": "1A post", "1b": "1B", "2a": "2A", "2c": "2C", "3": "3", "7": "7"}
SYM = {"agoniste": "ag", "agoniste_partiel": "ap", "antagoniste": "ant",
       "agoniste_inverse": "ai", "indirect": "ind", "aucune": "—"}
PLUS = {0: "", 1: "+", 2: "++", 3: "+++"}
SENS = {"hausse": "↑", "baisse": "↓", "neutre": "="}

def case(m, rec):
    direct = {r['recepteur']: r for r in m['recepteurs']}
    if rec in direct:
        r = direct[rec]
        if r['action'] == 'aucune':
            return "—"
        return (SYM[r['action']] + " " + PLUS[r['intensite']]).strip()
    parent = m.get('herite_de')
    if parent and parent in mols:
        pd = {r['recepteur']: r for r in mols[parent]['recepteurs']}
        if rec in pd:
            r = pd[rec]
            return "(" + (SYM[r['action']] + " " + PLUS[r['intensite']]).strip() + ")"
    return ""

out = []
A = out.append
A("# Profils réceptoriels des psychotropes — tableau récapitulatif\n")
A("Compagnon lisible de `data/medicaments.json`. " + str(len(d['molecules'])) +
  " molécules, " + str(len(d['references'])) + " références.\n")
A("## Comment lire le tableau\n")
A("**Action** : `ag` agoniste · `ap` agoniste partiel · `ant` antagoniste · `ai` agoniste inverse · "
  "`ind` action indirecte, par la hausse de 5-HT due à l'inhibition du SERT · `—` pas d'action notable (affinité mesurée et négligeable) · case vide : action non caractérisée ou sans portée clinique pour cette molécule. La colonne des cibles hors modèle ne liste que celles dont l'occupation compte aux doses cliniques ; une cible mesurée mais négligeable, comme le SERT sous bupropion, figure seulement dans la fiche.\n")
A("**Intensité**, occupation relative aux doses cliniques usuelles : `+` faible et inconstante · "
  "`++` nette et habituellement visible · `+++` dominante dans le profil.\n")
A("Une case **entre parenthèses** reprend le profil de classe (ISRS) dont la molécule hérite.\n")
A("Les Ki ne sont pas affichés : l'échelle est qualitative et relative.\n")
A("**Posologies** : les trois crans (faible, moyenne, haute) viennent de la rubrique 4.2 du RCP français, ou de la "
  "rubrique *Dosage and Administration* de la notice FDA pour les molécules non commercialisées en France. Ils situent "
  "le curseur de dose de la page et ne remplacent ni le RCP ni le jugement clinique.\n")

A("## Matrice molécule × récepteur\n")
A("| Molécule | " + " | ".join(ENTETE[r] for r in RECS) + " | Cibles hors modèle |")
A("|---|" + "---|" * len(RECS) + "---|")
for m in d['molecules']:
    hm = ", ".join(h['cible'] for h in m.get('hors_modele', [])
                    if h['action'] not in ('surveillance', 'aucune') and h['intensite'])
    A("| **" + m['nom'] + "** | " + " | ".join(case(m, r) for r in RECS) + " | " + (hm or "—") + " |")
A("")

A("## Effets cliniques attendus, par molécule\n")
for m in d['molecules']:
    A("### " + m['nom'])
    A("*" + m['classe'] + "*\n")
    A(m['resume'] + "\n")
    if m.get('disponibilite_fr'):
        A("**France.** " + m['disponibilite_fr'][0].upper() + m['disponibilite_fr'][1:] + ".\n")
    if m.get('doses'):
        A("**Posologie.** Dose faible " + m['doses']['faible'] + " · dose moyenne " + m['doses']['moyenne'] +
          " · dose haute " + m['doses']['haute'] + ". *Source : " + m['doses_source'] + ".*\n")
    if m.get('dose_dependance'):
        A("**Dépendance à la dose.** " + m['dose_dependance'] + "\n")
    if m['recepteurs']:
        A("| Récepteur | Action | Intensité | Mécanisme et conséquence |")
        A("|---|---|---|---|")
        for r in m['recepteurs']:
            A("| " + ENTETE[r['recepteur']] + " | " + SYM[r['action']] + " | " +
              (PLUS[r['intensite']] or "—") + " | " + r['note'] + " |")
        A("")
    hors = [h for h in m.get('hors_modele', []) if h.get('note')]
    if hors:
        A("**Cibles hors modèle.**\n")
        A("| Cible | Action | Intensité | Portée clinique |")
        A("|---|---|---|---|")
        for h in hors:
            inten = PLUS.get(h['intensite'], '') or "—"
            A("| " + h['cible'] + " | " + SYM.get(h['action'], h['action']) + " | " + inten +
              " | " + h['note'] + " |")
        A("")
    eff = m['effets_cliniques']
    if eff:
        A("**Effets cliniques.**\n")
        for e in eff:
            A("- " + SENS[e['sens']] + " **" + e['domaine'] + "** — " + e['texte'] +
              " *(" + d['meta']['niveaux_preuve'][e['preuve']].split('(')[0].strip().lower() + ")*")
        A("")
    A("> **À retenir.** " + m['a_retenir'] + "\n")

A("## Niveaux de preuve\n")
for k, v in d['meta']['niveaux_preuve'].items():
    A("- **" + k.replace('_', ' ') + "** : " + v)
A("")

A("## Références\n")
sans_doi = [k for k, r in d['references'].items() if not r.get('doi') and r.get('pmid')]
A("Tous les DOI ont été résolus et comparés à l'enregistrement Crossref (titre, premier auteur, année) ; "
  "aucun article n'est rétracté. " + str(len(sans_doi)) + " références anciennes n'ont pas de DOI et sont "
  "identifiées par leur PMID. "
  "Sauf mention contraire, les articles ont été lus au niveau du résumé, pas du texte intégral.\n")
for k in sorted(d['references']):
    r = d['references'][k]
    lien = ""
    if r.get('doi'):
        enc = r['doi'].replace("(", "%28").replace(")", "%29").replace("#", "%23").replace("?", "%3F")
        lien = " [DOI](https://doi.org/" + enc + ")"
    elif r.get('pmid'):
        lien = " [PubMed](https://pubmed.ncbi.nlm.nih.gov/" + r['pmid'] + "/)"
    note = ""
    if r.get('note'):
        note = " — " + r['note']
    A("- `" + k + "` " + r['citation'] + lien + " *(" + r['lecture'] + ")*" + note)
A("")
A("Métadonnées et résumés issus de PubMed ; mécanismes d'action recoupés avec ChEMBL v34 (EMBL-EBI).\n")

open('data/TABLEAU-MOLECULES.md', 'w', encoding='utf-8').write("\n".join(out))
print("écrit:", len(out), "lignes")
