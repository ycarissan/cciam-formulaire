#!/usr/bin/env python3
"""Met à jour l'annuaire RNSR utilisé par le formulaire.

1. Télécharge l'export des structures de recherche publiques actives (MESR,
   Licence Ouverte 2.0) dans fr-esr-structures-recherche-publiques-actives.json.
2. En extrait une version compacte dans rnsr-data.js, chargée par index.html
   via <script src>, ce qui fonctionne aussi en ouvrant index.html en local
   (file://), contrairement à fetch().

Usage :
    python3 scripts/maj_rnsr.py            # télécharge puis convertit
    python3 scripts/maj_rnsr.py --local    # convertit le JSON déjà présent
"""
import argparse
import datetime
import json
import os
import sys
import tempfile
import urllib.request

URL = ("https://data.enseignementsup-recherche.gouv.fr/api/explore/v2.1/catalog/"
       "datasets/fr-esr-structures-recherche-publiques-actives/exports/json")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "fr-esr-structures-recherche-publiques-actives.json")
OUT = os.path.join(ROOT, "rnsr-data.js")
MIN_STRUCTURES = 1000  # garde-fou contre un export vide ou tronqué

# Ordre des types : l'index sert de rang de tri (unités avant équipes internes).
TYPES = ["Unité mixte", "Unité propre", "Unité mixte internationale",
         "Unité de recherche", "Structures Fédératives de Recherche",
         "Groupements de Recherche", "Groupements d'Intérêt scientifique",
         "Groupements d'Intérêt Public", "Fondations de coopération scientifique",
         "Collaborations internationales de recherche", "Société privée",
         "Equipe interne"]


def uniq(values):
    """Valeurs non vides, sans doublon, dans l'ordre d'origine."""
    out = []
    for v in values or []:
        if v and v not in out:
            out.append(v)
    return out


def write_atomic(path, data):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), suffix=".tmp")
    with os.fdopen(fd, "wb") as f:
        f.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


def download():
    req = urllib.request.Request(URL, headers={"User-Agent": "cciam-formulaire-maj-rnsr"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    records = json.loads(data)  # vérifie que c'est du JSON valide avant d'écraser
    if not isinstance(records, list) or len(records) < MIN_STRUCTURES:
        sys.exit(f"Export suspect ({len(records) if isinstance(records, list) else '?'} entrées) : rien n'est modifié.")
    write_atomic(RAW, data)
    return records


def convert(records):
    rows = []
    for r in records:
        t = r.get("type_de_structure")
        if t not in TYPES:
            TYPES.append(t)  # nouveau type apparu dans l'export
        rows.append([
            r.get("numero_national_de_structure") or "",
            r.get("sigle") or "",
            r.get("libelle") or "",
            ", ".join(uniq(x.strip() for l in r.get("label_numero") or [] for x in l.split("/"))),
            " / ".join(uniq(r.get("sigles_des_tutelles"))),
            (r.get("commune") or "").title(),
            TYPES.index(t),
        ])
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--local", action="store_true", help="ne pas télécharger, convertir le JSON existant")
    p.add_argument("--date", help="date de l'export (AAAA-MM-JJ), par défaut aujourd'hui")
    a = p.parse_args()

    if a.local:
        with open(RAW, encoding="utf-8") as f:
            records = json.load(f)
    else:
        records = download()

    rows = convert(records)
    date = a.date or datetime.date.today().isoformat()
    dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    js = ("/* Données RNSR — structures de recherche publiques actives (Licence Ouverte 2.0, MESR)\n"
          "   Fichier généré par scripts/maj_rnsr.py : ne pas modifier à la main. */\n"
          f"const RNSR_TYPES={dump(TYPES)};\n"
          f"const RNSR_DATE={dump(date)};\n"
          f"const RNSR={dump(rows)};\n")
    write_atomic(OUT, js.encode("utf-8"))
    print(f"{len(rows)} structures écrites dans {os.path.relpath(OUT, ROOT)} (export du {date}).")


if __name__ == "__main__":
    main()
