# /// script
# requires-python = ">=3.11"
# dependencies = ["openpyxl"]
# ///
"""Rafraîchit l'instantané du PIB nominal du Mali depuis le classeur de l'INSTAT (base 2015).

Écrit `data/seriescache/ml-pib-nominal.csv` : PIB courant **base 2015 (SCN 2008), 1980-2023**,
rétropolation officielle de l'INSTAT — classeur `comptes-nationaux-scn2008_pub.xlsx`
(« Comptes Nationaux 2023 selon le SCN 2008 », cellule A1 datée du 2026-01-21), feuille
« PIB Courant », ligne « Produit intérieur brut au prix du marché » (milliards de FCFA).

Écrit aussi `data/seriescache/ml-pib-volume.csv` : PIB **en volume chaîné, référence 2015**
(feuille « PIB_Chaine », « PIB chaîné (base 100 = 2015) en milliards FCFA ») ; contrôle : volume
2015 = PIB courant 2015, et les croissances égalent la feuille « Croissance ».

Cette série remplace la capture EDEN 2018-2022 (identique à ± 0,01 Md sur ces années) : EDEN
n'a repris la base 2015 qu'à partir de 2014, sans rétropolation.

Le classeur est lu dans un dossier local (par défaut
`../sources-afrique-ouest/corpus/mali/instat-cn/`, téléchargé le 2026-12-04 avec son empreinte
SHA-256) ; source : https://www.instat-mali.org/fr/publications/comptes-nationaux

    uv run scripts/instat_pib.py [--dossier CHEMIN]
"""

import argparse
import csv
from itertools import pairwise
from pathlib import Path

import openpyxl

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
DEFAUT = RACINE.parent / "sources-afrique-ouest" / "corpus" / "mali" / "instat-cn"
CLASSEUR = "comptes-nationaux-scn2008_pub.xlsx"
LIBELLE_PIB = "Produit intérieur brut au prix du marché"
SOURCE = "INSTAT, comptes nationaux SCN 2008 base 2015, 1980-2023 (classeur du 2026-01-21)"


SOURCE_VOLUME = (
    "INSTAT, comptes nationaux SCN 2008, PIB chaîné référence 2015, 1980-2022 (classeur du 2026-01-21)"
)


def base_2015(dossier: Path, feuille: str = "PIB Courant") -> list[tuple[int, float]]:
    ws = openpyxl.load_workbook(dossier / CLASSEUR, read_only=True, data_only=True)[feuille]
    lignes = ws.iter_rows(values_only=True)
    next(lignes)
    annees = [(i, a) for i, a in enumerate(next(lignes)) if isinstance(a, int)]
    for l in lignes:
        if str(l[0] or "").strip() == LIBELLE_PIB:
            return [(a, round(float(l[i]), 1)) for i, a in annees if isinstance(l[i], int | float)]
    raise SystemExit("ligne PIB introuvable")


def ecrire(nom: str, points: list[tuple[int, float]], source: str) -> None:
    with (CACHE / f"{nom}.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["periode", "valeur", "base", "source"])
        for a, v in points:
            w.writerow([a, f"{v:.1f}", "2015", source])
    print(f"{nom}: {points[0][0]}-{points[-1][0]} ({len(points)} ans)")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--dossier", type=Path, default=DEFAUT)
    dossier = p.parse_args().dossier
    courant = base_2015(dossier)
    volume = base_2015(dossier, "PIB_Chaine")
    croissance = dict(base_2015(dossier, "Croissance"))
    if dict(volume)[2015] != dict(courant)[2015]:
        raise SystemExit("volume 2015 différent du PIB courant 2015")
    for (_, v0), (a1, v1) in pairwise(volume):
        if abs((v1 / v0 - 1) * 100 - croissance[a1]) > 0.1:
            raise SystemExit(f"croissance {a1} incohérente avec la feuille Croissance")
    CACHE.mkdir(parents=True, exist_ok=True)
    ecrire("ml-pib-nominal", courant, SOURCE)
    ecrire("ml-pib-volume", volume, SOURCE_VOLUME)


if __name__ == "__main__":
    main()
