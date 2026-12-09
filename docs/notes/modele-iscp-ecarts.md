# Correction du paramètre ISCP d'openfisca-mali — écarts loi / modèle

Proposition préparée le 2026-12-06 (agent modéliste). **Rien n'est appliqué** dans `~/projets/openfisca-mali`
(arbre de travail sur la branche sans rapport `references-cotisations-jo`, laissé intact).

**Suite (2026-12-07)** : appliquée dans la PR openfisca/openfisca-mali#77 (branche `iscp-taux-jo`,
version 2.1.0), empilée sur #76 (passage à Python 3.11). Les § 2 et 3 restent la trace de la proposition.

**Suite (2026-12-10)** : la convention de date du 10/12/2026 remplace la date de signature des
décrets sans clause d'effet par leur date de publication au J.O. Le dispositif `droits-accises` est
redaté ; le modèle (`iscp.yaml`) reste aux dates de signature : liste des corrections dans
`backlog-2025-11-30.md`, « Réconciliation loi/modèle et convention de date ». Les dates du
tableau ci-dessous sont celles de 2026-12-06.

- Fichier visé : `openfisca_mali/parameters/prelevements_obligatoires/impots_indirects/iscp.yaml`.
- Base : `origin/master` (89fc315, version 1.2.0).
- Source des valeurs : `dispositifs/droits-accises.yml`, **version commitée** (`HEAD`). Chaque valeur est
  datée par la date d'effet de l'étape du dispositif, ou par la date de signature du décret qui la fixe
  (convention du dépôt pour les décrets).
- Lecture complémentaire : décret n°2018-0738 relu dans le fascicule (J.O. n°40 du 29 octobre 2018,
  p. 1584). Il porte à 10 % les véhicules de tourisme de la position 87 03 d'au moins 13 chevaux. Il
  n'a pas de clause d'entrée en vigueur : on le date à sa signature (21 septembre 2018).

## 1. Tableau des écarts

Taux en %. « — » : pas de valeur dans le modèle.

| Paramètre | Date d'effet | Loi | Modèle (master) | Texte |
|---|---|---|---|---|
| `boissons_non_alcoolisees` | 2015-08-06 | 12 | 12 (daté 2015-01-01) | Ord. n°2015-024 (art. 240 A) ; décret n°2015-0548 du 6 août 2015, J.O. n°39 du 4 sept. 2015 |
| `boissons_non_alcoolisees` | 2022-09-20 | **15** | 12 | Décret n°2022-0555 du 20 sept. 2022, J.O. n°31 du 30 sept. 2022, p. 1242-1245 |
| `boissons_alcoolisees` | 1999-04-01 | **50** | 10 (daté 1999-01-01) | Loi n°99-012 du 1er avril 1999, art. 587 CGI, J.O. n°11 du 20 mai 1999, p. 417-423 |
| `boissons_alcoolisees` | 2002-06-05 | **45** | 10 | Décret n°02-329 du 5 juin 2002, J.O. n°21 du 31 juillet 2002, p. 818-819 |
| `boissons_alcoolisees` | 2015-03-18 | 50 | 50 (daté 2015-01-01) | Décret n°2015-0188 du 18 mars 2015, J.O. n°18 du 10 avril 2015, p. 702-704 |
| `tabacs` | 1999-04-01 | **20** | 10 (daté 1999-01-01) | Loi n°99-012 |
| `tabacs` | 2002-06-05 | **25** | 10 | Décret n°02-329 |
| `tabacs` | 2015-03-18 | 32 | 32 (daté 2015-01-01) | Décret n°2015-0188 |
| `tabacs` | 2022-09-20 | **37** | 32 | Décret n°2022-0555 |
| `tabacs_cigarettes_gammes_3` | 2005-01-27 | **15** | 10 (depuis 1999-01-01) | Décret n°05-036 du 27 janv. 2005, J.O. n°14 du 20 mai 2005, p. 528-530 |
| `tabacs_cigarettes_gammes_3` | 2015-03-18 | 22 | 22 (daté 2015-01-01) | Décret n°2015-0188 |
| `tabacs_cigarettes_gammes_3` | 2022-09-20 | **27** | 22 | Décret n°2022-0555 |
| `vehicules` | 1999-04-01 | **10** | — | Loi n°99-012 (véhicules de transport de personnes) |
| `vehicules` | 2000-07-14 | **0** | — | Décret n°00-330 du 14 juillet 2000, J.O. n°25 du 10 sept. 2000, p. 971-972 |
| `vehicules` | 2012-06-13 | **5** | 5 (daté 2015-01-01) | Décret n°2012-278 du 13 juin 2012, J.O. n°24 du 15 juin 2012, p. 927-929 |
| `vehicules` | 2018-09-21 | **10** | 5 | Décret n°2018-0738 du 21 sept. 2018, J.O. n°40 du 29 oct. 2018, p. 1583-1584 |
| `vehicules` | 2022-09-20 | 10 (toute la position 87.03) | 5 | Décret n°2022-0555 |
| `armes` | 1999-04-01 | **20** (munitions) | — | Loi n°99-012 |
| `armes` | 2002-06-05 | **45** | — | Décret n°02-329 |
| `armes` | 2005-01-27 | **40** | 40 (daté 2015-01-01) | Décret n°05-036 |
| `sachets_plastiques` | 2012-06-13 | **5** | — | Décret n°2012-278 |
| `sachets_plastiques` | 2015-03-18 | 10 | 10 (daté 2015-01-01) | Décret n°2015-0188 |
| `produits_miniers` (marbres, or) | 2012-06-13 | **5** | 5 (daté 2015-01-01) | Décret n°2012-278 |

Les valeurs du 2022-09-20 sont reprises même inchangées : le décret n°2022-0555 refixe tous les taux.

**Supprimé** : les points `1999-01-01` à 10 % (alcools, tabacs, cigarettes de gamme 3). Aucun texte ne
les porte. La référence générale « Loi 90-115/AN-RM du 31/12/90 » est retirée : le corpus la cite
comme loi de TVA, et personne ne l'a lue pour l'ISCP.

### Effet mesuré (valeur au 1er janvier, ancien → nouveau)

Mesure faite par chargement des deux fichiers avec OpenFisca-Core 34 (`/tmp/iscp-prop/cmp.py`).

- `boissons_alcoolisees` : 2000-2002 : 10 → 50 ; 2003-2014 : 10 → 45 ; **2015 : 50 → 45** ; 1999 : 10 → non défini.
- `tabacs` : 2000-2002 : 10 → 20 ; 2003-2014 : 10 → 25 ; **2015 : 32 → 25** ; 2023+ : 32 → 37.
- `tabacs_cigarettes_gammes_3` : 1999-2005 : 10 → non défini ; 2006-2014 : 10 → 15 ; **2015 : 22 → 15** ; 2023+ : 22 → 27.
- `boissons_non_alcoolisees` : **2015 : 12 → non défini** ; 2023+ : 12 → 15.
- `vehicules` : 2000 : → 10 ; 2001-2012 : → 0 ; 2013-2014 : → 5 ; 2019+ : 5 → 10.
- `armes` : 2000-2002 : → 20 ; 2003-2005 : → 45 ; 2006-2014 : → 40.
- `sachets_plastiques` : 2013-2014 : → 5 ; **2015 : 10 → 5**.
- `produits_miniers` : 2013-2014 : → 5.

Aucune variable d'openfisca-mali ne lit `iscp` : les 9 tests YAML passent à l'identique. Le paramètre
peut être lu par openfisca-ceq (`impots_indirects[tax_name][...]`) : une simulation annuelle 2015 ou
antérieure verra les nouveaux taux, et une valeur « non définie » là où le texte manque.

## 2. YAML complet proposé pour `iscp.yaml`

Validé : chargement de `CountryTaxBenefitSystem` (OpenFisca-Core 34.x, Python 3.9) sur une copie de
`origin/master` dans `/tmp/iscp-prop/repo` ; `openfisca test` : 9 passés ; `yamllint -d relaxed` :
avertissements de longueur de ligne seulement. Diff unifié prêt à appliquer : `/tmp/iscp-prop/iscp.diff`
(volatil ; le YAML ci-dessous fait foi).

```yaml
description: Impôt spécial sur certains produits (ISCP)
armes:
  description: Impôt spécial sur les armes et munitions
  values:
    1999-04-01:
      value: 0.20
    2002-06-05:
      value: 0.45
    2005-01-27:
      value: 0.40
    2022-09-20:
      value: 0.40
  metadata:
    unit: /1
    reference:
      1999-04-01:
        title: "Loi n°99-012 du 1er avril 1999 portant modification du Code général des impôts, art. 587 du CGI (munitions seules), J.O. n°11 du 20 mai 1999, p. 417-423"
        href: https://sgg-mali.ml/JO/1999/mali-jo-1999-11.pdf
      2002-06-05:
        title: "Décret n°02-329/P-RM du 5 juin 2002 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er et annexe, J.O. n°21 du 31 juillet 2002, p. 818-819"
        href: https://sgg-mali.ml/JO/2002/mali-jo-2002-21.pdf
      2005-01-27:
        title: "Décret n°05-036/P-RM du 27 janvier 2005 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°14 du 20 mai 2005, p. 528-530"
        href: https://sgg-mali.ml/JO/2005/mali-jo-2005-14.pdf
      2022-09-20:
        title: "Décret n°2022-0555/PT-RM du 20 septembre 2022 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°31 du 30 septembre 2022, p. 1242-1245"
        href: https://sgg-mali.ml/JO/2022/mali-jo-2022-31.pdf
boissons_alcoolisees:
  description: Impôt spécial sur les boissons alcoolisées
  values:
    1999-04-01:
      value: 0.50
    2002-06-05:
      value: 0.45
    2015-03-18:
      value: 0.50
    2022-09-20:
      value: 0.50
  metadata:
    unit: /1
    reference:
      1999-04-01:
        title: "Loi n°99-012 du 1er avril 1999 portant modification du Code général des impôts, art. 587 du CGI, J.O. n°11 du 20 mai 1999, p. 417-423"
        href: https://sgg-mali.ml/JO/1999/mali-jo-1999-11.pdf
      2002-06-05:
        title: "Décret n°02-329/P-RM du 5 juin 2002 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er et annexe, J.O. n°21 du 31 juillet 2002, p. 818-819"
        href: https://sgg-mali.ml/JO/2002/mali-jo-2002-21.pdf
      2015-03-18:
        title: "Décret n°2015-0188/P-RM du 18 mars 2015 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°18 du 10 avril 2015, p. 702-704"
        href: https://sgg-mali.ml/JO/2015/mali-jo-2015-18.pdf
      2022-09-20:
        title: "Décret n°2022-0555/PT-RM du 20 septembre 2022 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°31 du 30 septembre 2022, p. 1242-1245"
        href: https://sgg-mali.ml/JO/2022/mali-jo-2022-31.pdf
boissons_non_alcoolisees:
  description: Impôt spécial sur les boissons non alcoolisées (boissons énergisantes et autres boissons non alcoolisées, position 22 02 90)
  values:
    2015-08-06:
      value: 0.12
    2022-09-20:
      value: 0.15
  metadata:
    unit: /1
    reference:
      2015-08-06:
        title: "Ordonnance n°2015-024/P-RM du 6 août 2015, art. 1er (art. 240 A du CGI), J.O. n°35 du 7 août 2015, p. 1376 ; décret n°2015-0548/P-RM du 6 août 2015 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er et annexe, J.O. n°39 du 4 septembre 2015, p. 1530-1533"
        href: https://sgg-mali.ml/JO/2015/mali-jo-2015-39.pdf
      2022-09-20:
        title: "Décret n°2022-0555/PT-RM du 20 septembre 2022 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°31 du 30 septembre 2022, p. 1242-1245"
        href: https://sgg-mali.ml/JO/2022/mali-jo-2022-31.pdf
produits_miniers:
  description: Impôt spécial sur les produits miniers (marbres et lingots d'or)
  values:
    2012-06-13:
      value: 0.05
    2022-09-20:
      value: 0.05
  metadata:
    unit: /1
    reference:
      2012-06-13:
        title: "Décret n°2012-278/P-RM du 13 juin 2012 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er et annexe, J.O. n°24 du 15 juin 2012, p. 927-929"
        href: https://sgg-mali.ml/JO/2012/mali-jo-2012-24.pdf
      2022-09-20:
        title: "Décret n°2022-0555/PT-RM du 20 septembre 2022 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°31 du 30 septembre 2022, p. 1242-1245"
        href: https://sgg-mali.ml/JO/2022/mali-jo-2022-31.pdf
sachets_plastiques:
  description: Impôt spécial sur les sachets en matière plastique
  values:
    2012-06-13:
      value: 0.05
    2015-03-18:
      value: 0.10
    2022-09-20:
      value: 0.10
  metadata:
    unit: /1
    reference:
      2012-06-13:
        title: "Décret n°2012-278/P-RM du 13 juin 2012 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er et annexe, J.O. n°24 du 15 juin 2012, p. 927-929"
        href: https://sgg-mali.ml/JO/2012/mali-jo-2012-24.pdf
      2015-03-18:
        title: "Décret n°2015-0188/P-RM du 18 mars 2015 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°18 du 10 avril 2015, p. 702-704"
        href: https://sgg-mali.ml/JO/2015/mali-jo-2015-18.pdf
      2022-09-20:
        title: "Décret n°2022-0555/PT-RM du 20 septembre 2022 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°31 du 30 septembre 2022, p. 1242-1245"
        href: https://sgg-mali.ml/JO/2022/mali-jo-2022-31.pdf
tabacs:
  description: Impôt spécial sur les tabacs (hors cigarettes gamme 3)
  values:
    1999-04-01:
      value: 0.20
    2002-06-05:
      value: 0.25
    2015-03-18:
      value: 0.32
    2022-09-20:
      value: 0.37
  metadata:
    unit: /1
    reference:
      1999-04-01:
        title: "Loi n°99-012 du 1er avril 1999 portant modification du Code général des impôts, art. 587 du CGI, J.O. n°11 du 20 mai 1999, p. 417-423"
        href: https://sgg-mali.ml/JO/1999/mali-jo-1999-11.pdf
      2002-06-05:
        title: "Décret n°02-329/P-RM du 5 juin 2002 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er et annexe, J.O. n°21 du 31 juillet 2002, p. 818-819"
        href: https://sgg-mali.ml/JO/2002/mali-jo-2002-21.pdf
      2015-03-18:
        title: "Décret n°2015-0188/P-RM du 18 mars 2015 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°18 du 10 avril 2015, p. 702-704"
        href: https://sgg-mali.ml/JO/2015/mali-jo-2015-18.pdf
      2022-09-20:
        title: "Décret n°2022-0555/PT-RM du 20 septembre 2022 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°31 du 30 septembre 2022, p. 1242-1245"
        href: https://sgg-mali.ml/JO/2022/mali-jo-2022-31.pdf
tabacs_cigarettes_gammes_3:
  description: Impôt spécial sur les tabacs (cigarettes gamme 3)
  values:
    2005-01-27:
      value: 0.15
    2015-03-18:
      value: 0.22
    2022-09-20:
      value: 0.27
  metadata:
    unit: /1
    reference:
      2005-01-27:
        title: "Décret n°05-036/P-RM du 27 janvier 2005 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°14 du 20 mai 2005, p. 528-530"
        href: https://sgg-mali.ml/JO/2005/mali-jo-2005-14.pdf
      2015-03-18:
        title: "Décret n°2015-0188/P-RM du 18 mars 2015 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°18 du 10 avril 2015, p. 702-704"
        href: https://sgg-mali.ml/JO/2015/mali-jo-2015-18.pdf
      2022-09-20:
        title: "Décret n°2022-0555/PT-RM du 20 septembre 2022 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe, J.O. n°31 du 30 septembre 2022, p. 1242-1245"
        href: https://sgg-mali.ml/JO/2022/mali-jo-2022-31.pdf
vehicules:
  description: Impôt spécial sur les véhicules de tourisme (puissance supérieure ou égale à 13 CV de 2012 à 2022 ; toute la position 87.03 depuis le 20 septembre 2022)
  values:
    1999-04-01:
      value: 0.10
    2000-07-14:
      value: 0
    2012-06-13:
      value: 0.05
    2018-09-21:
      value: 0.10
    2022-09-20:
      value: 0.10
  metadata:
    unit: /1
    reference:
      1999-04-01:
        title: "Loi n°99-012 du 1er avril 1999 portant modification du Code général des impôts, art. 587 du CGI (véhicules de transport de personnes), J.O. n°11 du 20 mai 1999, p. 417-423"
        href: https://sgg-mali.ml/JO/1999/mali-jo-1999-11.pdf
      2000-07-14:
        title: "Décret n°00-330/P-RM du 14 juillet 2000 portant modification des taux de l'ISCP applicables sur certains véhicules, art. 1er (voitures de tourisme, position 87.03), J.O. n°25 du 10 septembre 2000, p. 971-972"
        href: https://sgg-mali.ml/JO/2000/mali-jo-2000-25.pdf
      2012-06-13:
        title: "Décret n°2012-278/P-RM du 13 juin 2012 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er et annexe (véhicules de tourisme d'au moins 13 chevaux), J.O. n°24 du 15 juin 2012, p. 927-929"
        href: https://sgg-mali.ml/JO/2012/mali-jo-2012-24.pdf
      2018-09-21:
        title: "Décret n°2018-0738/P-RM du 21 septembre 2018 portant modification du décret n°2018-0323/P-RM du 30 mars 2018, art. 1er, J.O. n°40 du 29 octobre 2018, p. 1583-1584"
        href: https://sgg-mali.ml/JO/2018/mali-jo-2018-40.pdf
      2022-09-20:
        title: "Décret n°2022-0555/PT-RM du 20 septembre 2022 fixant les taux en matière d'impôt spécial sur certains produits, art. 1er-2 et annexe (véhicules de tourisme, position 87.03), J.O. n°31 du 30 septembre 2022, p. 1242-1245"
        href: https://sgg-mali.ml/JO/2022/mali-jo-2022-31.pdf
metadata:
  order:
  - armes
  - boissons_alcoolisees
  - boissons_non_alcoolisees
  - produits_miniers
  - sachets_plastiques
  - tabacs
  - tabacs_cigarettes_gammes_3
  - vehicules
  reference:
    1999-04-01:
      title: "Loi n°99-012 du 1er avril 1999 portant modification du Code général des impôts, art. 587 à 593 du CGI, J.O. n°11 du 20 mai 1999, p. 417-423"
      href: https://sgg-mali.ml/JO/1999/mali-jo-1999-11.pdf
    2015-08-06:
      title: "Ordonnance n°2015-024/P-RM du 6 août 2015 portant modification de la loi n°06-067 portant Code général des impôts, art. 1er (art. 240 A du CGI), J.O. n°35 du 7 août 2015, p. 1376"
      href: https://sgg-mali.ml/JO/2015/mali-jo-2015-35.pdf
    2022-09-20:
      title: "Décret n°2022-0555/PT-RM du 20 septembre 2022 fixant les taux en matière d'impôt spécial sur certains produits, J.O. n°31 du 30 septembre 2022, p. 1242-1245"
      href: https://sgg-mali.ml/JO/2022/mali-jo-2022-31.pdf
```

Autres fichiers de la PR :

- `setup.py` : `version='1.3.0'` (évolution de valeurs ; la PR `references-cotisations-jo` en attente
  porte 1.2.1).
- `CHANGELOG.md` :

```markdown
### 1.3.0

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 1er avril 1999.
* Zones impactées : `parameters/prelevements_obligatoires/impots_indirects/iscp.yaml`.
* Détails :
  - Date et source sur le Journal officiel du Mali les taux de l'impôt spécial sur certains produits (ISCP).
  - Corrige les taux 1999-2014 (alcools, tabacs) et 2022 (boissons non alcoolisées 15 %, tabacs 37 %,
    cigarettes de gamme 3 27 %, véhicules de tourisme 10 %).
  - Ajoute l'historique des armes et munitions (1999), des sachets plastiques, marbres et or (2012) et des
    véhicules de tourisme (1999, 2000, 2012, 2018).
  - Retire les taux de 10 % datés du 1er janvier 1999, sans texte.
```

## 3. Ébauche de description de PR

> **Titre** : ISCP : taux datés et sourcés sur le Journal officiel (1999-2022)
>
> Les taux de l'impôt spécial sur certains produits (ISCP) sont repris des textes publiés au Journal
> officiel du Mali : loi n°99-012 (1999), décrets n°00-330 (2000), 02-329 (2002), 05-036 (2005),
> 2012-278 (2012), 2015-0188 et 2015-0548 (2015), 2018-0738 (2018) et 2022-0555 (2022). Chaque valeur
> porte sa référence (texte, article, numéro et pages du J.O.) dans `metadata.reference`.
> Chaque valeur prend effet à la promulgation de la loi ou à la signature du décret.
>
> Corrections principales : alcools 50 % (1999) puis 45 % (2002), et non 10 % ; tabacs 20 % puis 25 %,
> et non 10 % ; en 2022 : boissons non alcoolisées 15 %, tabacs 37 %, cigarettes de gamme 3 27 %,
> véhicules de tourisme 10 %. Les taux de 2015 prennent effet au 18 mars ou au 6 août 2015, et non au
> 1er janvier.
>
> **Questions ouvertes**
> 1. Avant le 1er avril 1999 et pour la gamme 3 avant 2005, aucune valeur : le texte d'institution de
>    l'ISCP n'est pas au corpus. Faut-il étendre la gamme 3 au taux des tabacs (20 % puis 25 %), puisque
>    la loi de 1999 et le décret de 2002 taxent toutes les cigarettes à ce taux ?
> 2. `boissons_non_alcoolisees` n'a pas de valeur avant le 6 août 2015 (le décret du 18 mars 2015
>    imprime la ligne 22 02 90 sans taux). Avant, les textes ne visent que les boissons gazeuses
>    (10 %). Faut-il reprendre ce taux ou laisser le trou ?
> 3. `vehicules` : la base change (véhicules de transport de personnes en 1999, toute la position 87.03
>    en 2000 et 2022, seulement ≥ 13 CV de 2012 à 2022). Faut-il scinder le paramètre ?
> 4. `armes` : en 1999, seules les munitions sont visées (20 %).
> 5. Taux 2025 (décret n°2025-0732) : annexe non publiée au J.O. ; non saisis.

## 4. Reports et lacunes (pour le backlog)

- **Taux 2025** (ordonnance n°2025-015, décret n°2025-0732) : annexe non publiée ; le modèle reste aux taux 2022.
- **Avant 1999** : texte d'institution de l'ISCP et taux antérieurs à retrouver ; plus aucune valeur avant le 1er avril 1999.
- **Dates des décrets** : la date de signature sert de date d'effet. L'absence de clause d'entrée en
  vigueur n'a été vérifiée que pour le décret n°2018-0738 ; à vérifier pour les autres décrets. Le décret n°00-330 est daté du 14 juillet
  2000 ; l'étape du dispositif porte le 3 mai 2000 (décret n°00-223).
- **Incohérence légale 2001-2002** : la loi n°01-084 plafonne les alcools à 45 % à partir de septembre
  2001, mais aucun décret avant juin 2002 ; le modèle garde 50 % (loi n°99-012, puis loi n°01-064).
- **Non traités (hors du modèle)** : cola, jus et sirops, eaux sucrées, bouillons, café, produits de
  beauté (dispositif), produits miniers à 3 % (1999-2002), sel, parfumerie, TIPP. À traiter dans une
  PR séparée, si besoin pour openfisca-ceq.
- **Tests** : aucune variable du modèle ne lit `iscp` ; un test YAML de formule est impossible sans variable.
- **Gestes suivants** : ouvrir une branche depuis `master` (après accord), appliquer, ouvrir la PR,
  attendre la CI ; puis recapturer `data/instantanes.yml` et associer le `chemin` des paramètres du dispositif.
