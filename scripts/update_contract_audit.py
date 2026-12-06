import csv
from pathlib import Path

path = Path("cas1/audit/audit_contractuel_aws.csv")

with path.open(encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f, delimiter=";")
    fields = reader.fieldnames
    rows = list(reader)

updates = [
    [
        "AUD14", "AWS Supplementary DPA", "1.1",
        "Demandes gouvernementales",
        "Efforts raisonnables pour rediriger la demande vers le client",
        "R01 R15",
        "Formaliser une procédure de réponse aux demandes",
        "Clause vérifiée"
    ],
    [
        "AUD17", "AWS Supplementary DPA", "1.2(a)",
        "Notification",
        "Notification rapide si légalement autorisée",
        "R01",
        "Prévoir une procédure de notification au DPO",
        "Clause vérifiée"
    ],
    [
        "AUD18", "AWS Supplementary DPA", "1.2(b)",
        "Contestation",
        "Contestation des demandes excessives ou inappropriées",
        "R01",
        "Maintenir une analyse juridique des risques",
        "Clause vérifiée"
    ],
    [
        "AUD19", "AWS Supplementary DPA", "1.3",
        "Minimisation de la divulgation",
        "Communication limitée aux données nécessaires",
        "R01 R02",
        "Renforcer le chiffrement et la maîtrise des clés",
        "Clause vérifiée"
    ],
    [
        "AUD20", "AWS Supplementary DPA", "2",
        "Droits des personnes",
        "Maintien des droits prévus par la réglementation applicable",
        "R02",
        "Documenter les procédures relatives aux droits RGPD",
        "Clause vérifiée"
    ],
    [
        "AUD21", "AWS Supplementary DPA", "3",
        "Évolution législative",
        "Notification des changements législatifs défavorables concernés",
        "R01 R03",
        "Prévoir suspension des transferts ou résiliation",
        "Clause vérifiée"
    ],
    [
        "AUD22", "AWS Supplementary DPA", "4",
        "Hiérarchie contractuelle",
        "Primauté de l'addendum en cas de conflit avec le DPA",
        "R15",
        "Analyser conjointement les documents contractuels",
        "Clause vérifiée"
    ]
]

# Mise à jour sans créer de doublons
records = {row["ID"]: row for row in rows}

for item in updates:
    records[item[0]] = dict(zip(fields, item))

rows = sorted(records.values(), key=lambda r: r["ID"])

with path.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(
        f, fieldnames=fields, delimiter=";"
    )
    writer.writeheader()
    writer.writerows(rows)

print(f"[OK] {len(rows)} points d'audit")
print("[OK] 7 clauses de l'addendum vérifiées")
print("[OK] Grille d'audit actualisée")
