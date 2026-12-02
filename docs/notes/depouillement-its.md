# Dépouillement hors ligne — lignée IGR→ITS du Mali (1997-2026)

Date : 2026-02-05. Travail entièrement hors ligne : corpus `~/projets/jo-mali/` (PDF) +
index FTS5 `corpus_cache.db` (table `textes_fts(fascicule, texte)`), lectures ciblées via
`pdftotext`. Aucune affirmation sans fascicule+page.

## Couverture du corpus (contrainte majeure)

L'index plein-texte couvre : 1997 (20 fasc.), 2002-2021 (quasi complet), 2022 (1 seul :
`mali-jo-2022-09-sp`). **Trous** : 1998-2001 (PDF présents mais scans sans couche texte,
~117 fichiers), 2022 (sauf un), 2023-2026 (aucun PDF local). Avant 1997 : hors corpus.

## Requêtes FTS utilisées (principales)

- `"impot general sur le revenu" OR "impôt général sur le revenu"` → mentions IGR 1997-2008 (surtout conventions minières « IGR du personnel expatrié à 15 % ») ;
- `"impôt sur les traitements et salaires"` (borné < mali-2007) → bascule terminologique IGR→ITS entre 1997 et 2002 ;
- `"06-067"` → publication du CGI 2006 (mali-2007-05) et ses modifications ;
- `"PORTANT MODIFICATION DE LA LOI" NEAR("06-067", 8)` → recensement exhaustif des lois modifiant le CGI dans les années indexées ;
- `"deux points" OR "réduction d'impôt"` → loi 08-002 (mali-2008-09) ;
- `"traitements et salaires" AND (barème OR taux)` ; `"article 10" AND "traitements et salaires"` ; `"Code Général des Impôts" AND (modifi* OR complétant)` (≥2016) → recherche de modifications post-2016 : néant côté ITS.

## Fascicules lus (16, pages ciblées sauf mention)

| Fascicule | Lecture | Constat |
|---|---|---|
| mali-1997-02 | p. 43-47 | Loi n°96-051 du 16-10-1996, art. 5 : « impôt sur les traitements et salaires » transféré aux communes (p. 45) — l'ITS existe nommément sous le CGI 1970 |
| mali-1997-09 | p. 279-280 | Loi 97-014 : modifie art. 162 sqq. (réévaluation) — pas l'ITS |
| mali-1997-11 | sommaire + p. 434 | Loi 97-024 (modif. CGI) : texte en colonnes entremêlées, articles modifiés non identifiables → impasse (voir reports) |
| mali-1997-15 | p. 630-634 | Arrêtés de régime fiscal (PSARK, PAIB) : exonérations « sauf l'IGR dû au titre des traitements et salaires (IGR/salaires) » (p. 634) — l'IGR/salaires existe en 1997 |
| mali-2002-03 | p. 87-88 | Loi 02-005 : art. 155, 201, 224, 240A sqq. — pas l'ITS |
| mali-2007-05 | p. 179-180 (pdf 19-20) | Loi n°06-067 du 29-12-2006 (CGI) : art. 1 institue l'ITS, art. 446 abroge l'ordonnance n°6/CMLN du 27-2-1970. **Publication par extrait** : art. 3-13 (dont barème art. 10) absents du fascicule |
| mali-2008-05 | extraits | Conseils des ministres : projets de loi modif. CGI (janv. 2008) |
| mali-2008-09 | p. 323-326 (pdf 4) | Loi n°08-001 (contribution billets d'avion, p. 323) ; **loi n°08-002 du 8-2-2008** : art. 12 A/12 B, réduction de 2 points à compter du 1-1-2008 (p. 324). JO du 29-2-2008 |
| mali-2008-34 | extrait | Loi 08-020 : art. 160 — pas l'ITS |
| mali-2015-25 | p. 963-964 | Lois 2015-012 (art. 253 AC/AE) et 2015-013 (art. 245, 249) — pas l'ITS |
| mali-2015-35 | p. 1376 sqq. | Ordonnance 2015-019 : droits de timbre (art. 424-425) — pas l'ITS |
| mali-2016-13 | extrait | Conseil des ministres : projet de la future loi 2016-010 |
| mali-2016-19 | p. 722-724 (pdf 1, 3-4) | **Loi n°2016-010 du 19-4-2016** : art. 9 et 10 nouveaux ; barème 7 tranches 0/5/12/18/26/31/37 %, seuils 330 000 / 578 400 / 1 176 400 / 1 789 733 / 2 384 195 / 3 494 130 FCFA, effet 1-7-2015. Loi p. 723, tableau p. 724. Confirme le repère |
| mali-2017-07, 2017-14 | extraits | Loi 2016-065 = assistance médicale (pas CGI) ; ordonnances non fiscales |
| mali-2018-07 | p. 275 (pdf 3) | Loi n°2018-009 du 12-2-2018 : art. 253 C — pas l'ITS |
| mali-2019-36 | sommaire | Ordonnance 2019-022 (code minier) — hit FTS « ITS » = régime fiscal minier, pas de modification de l'ITS |

## Trouvailles

1. **Coexistence ITS + IGR/salaires en 1996-1997** sous le CGI de 1970 : les deux impôts sont
   cités côte à côte (1997-02 p. 45 ; 1997-15 p. 634). L'ITS n'est donc *pas* créé en 2006 : la
   loi 06-067 le réinstitue dans le nouveau code.
2. **La bascule terminologique** : après 1997, « IGR » ne subsiste dans le corpus que dans des
   conventions minières figées (taux 15 % expatriés) ; dès 2002, les exonérations ne citent plus
   que l'ITS.
3. **Loi 08-002** (et non « 2008-002 ») : référence corrigée, JO et page établis.
4. **Aucune modification du barème ITS après la loi 2016-010** dans les fascicules indexés
   jusqu'en 2021 (recensement des lois modifiant le CGI : 08-001, 08-002, 08-020, 2015-012,
   2015-013, ord. 2015-019, 2016-010, 2018-009 — seules 08-002 et 2016-010 touchent l'ITS).

## Impasses et reports (→ backlog)

- **Suppression de l'IGR / généralisation de l'ITS (1998-2001)** : fenêtre entièrement en scans
  sans texte. Pistes : OCR des fascicules 1998-2001 (notamment lois de finances 1999-2000), ou
  bibliothèque. *Non résolu — a_reconstituer.*
- **Barème initial de l'art. 10 du CGI 2006** (7 tranches 0-40 % annoncés par le repère) : non
  publié dans mali-2007-05 (extrait) ; chercher un numéro spécial 2006/2007 ou une édition DGI.
- **Loi 97-024 portant modification du CGI** (JO 1997-11 p. 434, erratum 1997-19 p. 780) :
  colonnes illisibles par pdftotext ; relire en mode image pour vérifier qu'elle ne touche pas
  l'ITS/IGR.
- **2022-2026** : corpus quasi vide (1 fascicule 2022, rien après) ; dépouiller les lois de
  finances/annexes fiscales 2022-2026 dès téléchargement (accord humain requis).
- 1997 : seuls 20 fascicules sur ~60 annoncés dans la base `fascicules` sont indexés ; le reste
  de l'année n'a pas été balayé.
