"""Vérification locale des fichiers Colab, sans charger les poids."""
from pathlib import Path
import json
import sys

REQUIRED = ("base.pt", "faster.pt", "mobile.pt", "ssd.pt", "classification.csv",
            "audit-details.csv", "detection-apres-audit.json", "machine.json",
            "settings.json", "scores.json")

def check(folder):
    missing = [name for name in REQUIRED if not (folder/name).is_file()
               or (folder/name).stat().st_size == 0]
    if missing:
        raise ValueError("Fichiers absents ou vides : " + ", ".join(missing))
    split = json.loads((folder/"detection-apres-audit.json").read_text())
    if sorted(split["train"] + split["val"]) != list(range(600)) or len(split["val"]) != 120:
        raise ValueError("Découpage différent des 480/120 scènes du rapport")
    if sorted(split["test"]) != list(range(600,900)):
        raise ValueError("Test GTSDB différent du test officiel")
    print("Fichiers présents et partition GTSDB cohérente. Poids non exécutés.")

if __name__ == "__main__":
    try:
        check(Path(sys.argv[1]) if len(sys.argv)>1 else Path("COMPLET"))
    except (ValueError, KeyError, OSError, TypeError) as error:
        sys.exit(str(error))
