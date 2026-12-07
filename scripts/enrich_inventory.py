import csv
from collections import Counter
from pathlib import Path

source = Path("cas1/cartographie/inventaire_applicatif.csv")
output = Path("cas1/cartographie/inventaire_applicatif_detaille.csv")

# Hypothèses de modélisation par domaine
profiles = {
    "FIS": {
        "classification": "C4",
        "data": "Déclarations et dossiers fiscaux",
        "personal": "Oui",
        "services": "EC2, RDS, S3, KMS",
        "dependencies": "CIT-08, SEC-01, OPS-03",
        "rto": 30, "rpo": 5,
        "wave": 4
    },
    "CIT": {
        "classification": "C4",
        "data": "Identités et dossiers citoyens",
        "personal": "Oui",
        "services": "ECS, RDS, S3, KMS",
        "dependencies": "SEC-01, OPS-02, OPS-03",
        "rto": 30, "rpo": 5,
        "wave": 3
    },
    "PAY": {
        "classification": "C4",
        "data": "Transactions et informations financières",
        "personal": "Oui",
        "services": "EC2, RDS, KMS, Secrets Manager",
        "dependencies": "CIT-08, FIS-11, SEC-01, OPS-03",
        "rto": 15, "rpo": 0,
        "wave": 5
    },
    "WEB": {
        "classification": "C4",
        "data": "Sessions et informations usagers",
        "personal": "Oui",
        "services": "Route 53, WAF, ALB, ECS",
        "dependencies": "SEC-01, CIT-08, FIS-02, OPS-01",
        "rto": 30, "rpo": 5,
        "wave": 6
    },
    "ADM": {
        "classification": "C3",
        "data": "Dossiers administratifs et RH",
        "personal": "Oui",
        "services": "EC2, RDS, S3, KMS",
        "dependencies": "SEC-01, OPS-02",
        "rto": 60, "rpo": 15,
        "wave": 2
    },
    "SEC": {
        "classification": "C4",
        "data": "Identités, habilitations et secrets",
        "personal": "Oui",
        "services": "IAM, KMS, Secrets Manager",
        "dependencies": "OPS-03",
        "rto": 15, "rpo": 5,
        "wave": 1
    },
    "REP": {
        "classification": "C3",
        "data": "Rapports et statistiques internes",
        "personal": "À vérifier",
        "services": "S3, Athena, QuickSight",
        "dependencies": "SEC-01, OPS-03, FIS-11",
        "rto": 120, "rpo": 60,
        "wave": 4
    },
    "OPS": {
        "classification": "C4",
        "data": "Journaux, sauvegardes et configurations",
        "personal": "Possible",
        "services": "CloudTrail, CloudWatch, AWS Backup, S3",
        "dependencies": "",
        "rto": 30, "rpo": 5,
        "wave": 1
    }
}

# Exceptions propres à certaines applications
exceptions = {
    "REP-02": {
        "classification": "C2",
        "data": "Statistiques nationales agrégées",
        "personal": "Non",
        "dependencies": "SEC-01, OPS-03",
        "wave": 2
    },
    "ADM-05": {
        "classification": "C4",
        "data": "Habilitations et droits d'accès"
    },
    "ADM-07": {
        "classification": "C4",
        "data": "Archives administratives sensibles"
    },
    "SEC-04": {
        "personal": "À vérifier",
        "data": "Certificats et clés cryptographiques"
    },
    "SEC-05": {
        "personal": "À vérifier",
        "data": "Secrets techniques"
    }
}

with source.open(encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file, delimiter=";"))

fields = list(rows[0].keys()) + [
    "Type de données",
    "Données personnelles",
    "Services AWS",
    "Dépendances",
    "RTO (min)",
    "RPO (min)",
    "Stratégie de migration",
    "Vague de migration"
]

for row in rows:
    app_id = row["ID"]
    prefix = app_id.split("-")[0]

    profile = profiles[prefix].copy()
    profile.update(exceptions.get(app_id, {}))

    row["Classification"] = profile["classification"]
    row["Type de données"] = profile["data"]
    row["Données personnelles"] = profile["personal"]
    row["Services AWS"] = profile["services"]
    row["Dépendances"] = profile["dependencies"]
    row["RTO (min)"] = profile["rto"]
    row["RPO (min)"] = profile["rpo"]
    row["Vague de migration"] = profile["wave"]
    row["Statut"] = "Modélisé - à valider"

    if prefix in ("FIS", "CIT", "PAY", "ADM"):
        row["Stratégie de migration"] = "Replatform"
    elif prefix == "WEB":
        row["Stratégie de migration"] = "Replatform"
    else:
        row["Stratégie de migration"] = "Refactor / Replace"

# Contrôles de cohérence
assert len(rows) == 55, "Nombre d'applications incorrect"

ids = {row["ID"] for row in rows}
assert len(ids) == 55, "Identifiants en double"

for row in rows:
    dependencies = [
        item.strip()
        for item in row["Dépendances"].split(",")
        if item.strip()
    ]

    assert row["ID"] not in dependencies, (
        f"Auto-dépendance : {row['ID']}"
    )

    for dependency in dependencies:
        assert dependency in ids, (
            f"Dépendance inconnue : {dependency}"
        )

with output.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields, delimiter=";")
    writer.writeheader()
    writer.writerows(rows)

print("[OK] 55 applications enrichies")
print("[OK] Identifiants uniques")
print("[OK] Références des dépendances valides")

print("\n=== CLASSIFICATION DES DONNÉES ===")
for key, value in sorted(Counter(
    row["Classification"] for row in rows
).items()):
    print(f"{key} : {value} applications")

print("\n=== VAGUES DE MIGRATION ===")
for key, value in sorted(Counter(
    row["Vague de migration"] for row in rows
).items()):
    print(f"Vague {key} : {value} applications")

print(f"\n[OK] Inventaire détaillé : {output}")
