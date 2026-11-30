# reperes-socio-fiscaux-mali

Repères socio-fiscaux du **Mali** : registre des sources, textes fiscaux et Journal officiel. Bâti
sur le cœur réutilisable [`socle-socio-fiscal`](https://github.com/benjello/socle-socio-fiscal) — ce
dépôt ne contient que le spécifique Mali.

## Contenu

| Élément | Rôle |
|---|---|
| `dispositifs/impot-revenu.yml` | lignée datée de l'impôt sur les traitements et salaires (ITS), validée par `socle.dispositif` |
| `glossaire.yml` | notions fiscales maliennes, validées par `socle.glossaire` |
| `site/` | volume Quarto (page impôt sur le revenu), rendu par `socle-rendre` |
| `sources/registre.yml` | sources maliennes (à compléter), validées par `socle.registre` |

## Installation

```bash
uv sync            # tire le cœur socle-socio-fiscal (dépôt privé, via git SSH)
```

> Le **modèle OpenFisca du Mali** n'existe pas encore comme dépôt voisin : le barème de l'impôt sur
> le revenu est tracé directement à partir du **Code général des impôts** (article 10), sans modèle.

## Build du site

```bash
uv run socle-rendre --racine . --site site
```

## Tests

```bash
uv run --extra dev pytest -q
```
