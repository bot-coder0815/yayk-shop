"""Liest alle Ordner in produkte/ und erzeugt produkte.js. Start: python build.py"""
import json, pathlib, sys
from urllib.parse import quote

root = pathlib.Path(__file__).parent
items, errors = [], []
for d in sorted((root / "produkte").iterdir()):
    if not d.is_dir():
        continue
    try:
        data = json.loads((d / "dsc.json").read_text(encoding="utf-8-sig"))
        if not (d / "bild.png").is_file():
            raise FileNotFoundError("bild.png fehlt")
        items.append({
            "n": data["name"], "d": data["beschreibung"], "c": data["kategorie"],
            "b": data["bilder_von"], "q": data.get("quelle", ""),
            "i": f"produkte/{quote(d.name)}/bild.png",
        })
    except KeyError as e:
        errors.append(f"{d.name}: Feld {e} fehlt in dsc.json")
    except Exception as e:
        errors.append(f"{d.name}: {e}")

(root / "produkte.js").write_text(
    "window.PRODUKTE = " + json.dumps(items, ensure_ascii=False, indent=1) + ";\n",
    encoding="utf-8")
print(f"{len(items)} Produkte geschrieben.")
if errors:
    print("Übersprungen:", *errors, sep="\n  ")
    sys.exit(1)
