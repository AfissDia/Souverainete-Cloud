import csv
from collections import Counter
from pathlib import Path

source = Path("cas1/risques/registre_risques.csv")
output = Path("cas1/risques/matrice_risques.csv")

def level(score):
    if score <= 4:
        return "Faible"
    if score <= 9:
        return "Modéré"
    if score <= 14:
        return "Élevé"
    return "Critique"

with source.open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f, delimiter=";"))

fields = list(rows[0].keys()) + [
    "Score brut",
    "Niveau brut",
    "Score résiduel cible",
    "Niveau résiduel cible"
]

for row in rows:
    values = [
        int(row["Vraisemblance brute"]),
        int(row["Impact brut"]),
        int(row["Vraisemblance résiduelle cible"]),
        int(row["Impact résiduel cible"])
    ]

    assert all(1 <= v <= 5 for v in values)

    initial = values[0] * values[1]
    residual = values[2] * values[3]

    row["Score brut"] = initial
    row["Niveau brut"] = level(initial)
    row["Score résiduel cible"] = residual
    row["Niveau résiduel cible"] = level(residual)

rows.sort(key=lambda r: r["Score brut"], reverse=True)

with output.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(
        f, fieldnames=fields, delimiter=";"
    )
    writer.writeheader()
    writer.writerows(rows)

print(f"[OK] {len(rows)} risques évalués")

print("\n=== RISQUES BRUTS ===")
for key, value in Counter(
    r["Niveau brut"] for r in rows
).items():
    print(f"{key} : {value}")

print("\n=== RISQUES RÉSIDUELS CIBLES ===")
for key, value in Counter(
    r["Niveau résiduel cible"] for r in rows
).items():
    print(f"{key} : {value}")

print("\n=== SYNTHÈSE ===")
print(f"{'ID':<7}{'Brut':<8}{'Résiduel':<10}Niveau cible")

for row in rows:
    print(
        f"{row['ID']:<7}"
        f"{row['Score brut']:<8}"
        f"{row['Score résiduel cible']:<10}"
        f"{row['Niveau résiduel cible']}"
    )

print(f"\n[OK] Matrice disponible : {output}")
