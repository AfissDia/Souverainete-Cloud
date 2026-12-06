import csv
from pathlib import Path

source = Path("cas1/dashboard/indicateurs.csv")
output = Path("cas1/dashboard/dashboard_migration.csv")

with source.open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f, delimiter=";"))

print("=== CAS 1 - DASHBOARD MIGRATION SIMULE ===\n")

for row in rows:
    num = int(row["Numérateur"])
    den = int(row["Dénominateur"])
    target = float(row["Cible"])

    value = num / den * 100 if row["Unité"] == "%" else num

    compliant = (
        value >= target if row["Sens"] == "MIN"
        else value <= target
    )

    row["Valeur"] = round(value, 2)
    row["Statut"] = "OK" if compliant else "CIBLE NON ATTEINTE"

    print(f"{row['Indicateur']:<30} "
          f"{value:>7.2f} {row['Unité']:<7} "
          f"{row['Statut']}")

with output.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(
        f, fieldnames=rows[0].keys(), delimiter=";"
    )
    writer.writeheader()
    writer.writerows(rows)

print(f"\n[OK] Dashboard : {output}")
