import csv
from pathlib import Path

output = Path("cas1/budget")

monthly = {
    "Calcul": (12000, 14000),
    "Bases de données": (6000, 7000),
    "Stockage": (3000, 3500),
    "Sauvegardes et PRA": (4000, 5000),
    "Réseau": (2000, 2500),
    "Sécurité et supervision": (3000, 4000),
    "Support et exploitation": (4000, 5000)
}

aws = sum(v[0] for v in monthly.values())
target = sum(v[1] for v in monthly.values())

migration = {
    "Étude et préparation": 25000,
    "Adaptation applications": 60000,
    "Migration données": 30000,
    "Tests sécurité et performance": 25000,
    "Formation": 20000,
    "Pilotage": 30000,
    "Double hébergement": target * 2
}

subtotal = sum(migration.values())
reserve = subtotal * 0.15
migration_total = subtotal + reserve

tco_aws = aws * 36
tco_target = aws * 6 + target * 30 + migration_total
difference = tco_target - tco_aws
percentage = difference / tco_aws * 100

def write_csv(name, header, rows):
    with (output / name).open(
        "w", encoding="utf-8-sig", newline=""
    ) as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(header)
        writer.writerows(rows)

write_csv(
    "budget_mensuel.csv",
    ["Poste", "AWS EUR HT", "Cloud Temple EUR HT"],
    [[k, *v] for k, v in monthly.items()] +
    [["TOTAL", aws, target]]
)

write_csv(
    "budget_migration.csv",
    ["Poste", "Montant EUR HT"],
    list(migration.items()) +
    [["Sous-total", subtotal],
     ["Réserve 15%", reserve],
     ["TOTAL", migration_total]]
)

write_csv(
    "comparatif_tco.csv",
    ["Scénario", "TCO 36 mois EUR HT"],
    [["Maintien AWS", tco_aws],
     ["Migration Cloud Temple", tco_target],
     ["Surcoût", difference]]
)

def euro(value):
    return f"{value:,.0f}".replace(",", " ") + " EUR"

print("=== BUDGET PREVISIONNEL - CAS 1 ===")
print("Hypothèses pédagogiques - Montants HT\n")

print("AWS mensuel       :", euro(aws))
print("Cloud cible       :", euro(target))
print("Budget migration  :", euro(migration_total))

print("\n=== TCO SUR 3 ANS ===")
print("Maintien AWS      :", euro(tco_aws))
print("Migration         :", euro(tco_target))
print("Surcoût           :", euro(difference))
print("Variation         :", f"{percentage:.1f}%")

print("\n[OK] 3 tableaux budgétaires générés")
