import csv
from collections import Counter
from pathlib import Path

path = Path("cas1/audit/audit_contractuel_aws.csv")

with path.open(encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f, delimiter=";")
    fields = reader.fieldnames
    rows = list(reader)

records = {row["ID"]: row for row in rows}

updates = [
    [
        "AUD09", "AWS GDPR DPA", "2",
        "Instructions de traitement",
        "Traitement selon les instructions documentées",
        "R02",
        "Documenter les traitements et configurations",
        "Clause vérifiée"
    ],
    [
        "AUD10", "AWS GDPR DPA", "6.1 et 6.2",
        "Sous-traitance",
        "Information préalable de 30 jours et responsabilité AWS",
        "R15",
        "Surveiller les nouveaux sous-traitants",
        "Clause vérifiée"
    ],
    [
        "AUD11", "AWS GDPR DPA", "9.1 à 9.5",
        "Violation de données",
        "Notification sans retard injustifié selon périmètre contractuel",
        "R16",
        "Formaliser la procédure de notification",
        "Clause vérifiée"
    ],
    [
        "AUD12", "AWS GDPR DPA", "10 et 11",
        "Droits d'audit",
        "Audits externes et accès conditionnel aux rapports",
        "R06",
        "Collecter les rapports et preuves de conformité",
        "Clause vérifiée"
    ],
    [
        "AUD13", "AWS GDPR DPA", "12.1 à 12.3",
        "Transferts internationaux",
        "Choix des régions avec exceptions et mécanismes de transfert",
        "R01 R02",
        "Documenter les transferts et réaliser une TIA si nécessaire",
        "Clause vérifiée"
    ],
    [
        "AUD15", "AWS GDPR DPA", "14",
        "Restitution et suppression",
        "Retour ou suppression via Service Controls sous conditions",
        "R03 R05",
        "Tester les exports et planifier la fermeture des comptes",
        "Clause vérifiée"
    ],
    [
        "AUD23", "AWS GDPR DPA", "1.1",
        "Rôles RGPD",
        "AWS agit comme sous-traitant dans le périmètre du DPA",
        "R02",
        "Identifier les rôles pour chaque traitement",
        "Clause vérifiée"
    ],
    [
        "AUD24", "AWS GDPR DPA", "3 et 4",
        "Confidentialité",
        "Accès encadrés avec exceptions légales et opérationnelles",
        "R01 R15",
        "Contrôler les accès et les garanties contractuelles",
        "Clause vérifiée"
    ],
    [
        "AUD25", "AWS GDPR DPA", "5 et 8",
        "Responsabilité partagée",
        "Mesures de sécurité AWS et responsabilité de configuration client",
        "R06 R09 R13",
        "Appliquer chiffrement MFA et contrôles automatisés",
        "Clause vérifiée"
    ],
    [
        "AUD26", "AWS GDPR DPA", "7",
        "Droits des personnes",
        "Assistance via les fonctionnalités des services",
        "R02",
        "Formaliser les demandes relatives aux droits RGPD",
        "Clause vérifiée"
    ],
    [
        "AUD27", "AWS GDPR DPA", "16",
        "Hiérarchie contractuelle",
        "Articulation entre contrat DPA Service Terms et SCC",
        "R15",
        "Vérifier les conditions propres aux services",
        "Clause vérifiée"
    ],
    [
        "AUD28", "AWS GDPR DPA", "Annexe 1",
        "Normes de sécurité",
        "Contrôles logiques physiques et continuité AWS",
        "R06 R09 R12",
        "Vérifier les preuves et périmètres applicables",
        "Clause vérifiée"
    ]
]

for item in updates:
    records[item[0]] = dict(zip(fields, item))

rows = sorted(records.values(), key=lambda r: r["ID"])

assert len(rows) == 28

with path.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(
        f, fieldnames=fields, delimiter=";"
    )
    writer.writeheader()
    writer.writerows(rows)

print(f"[OK] {len(rows)} points d'audit AWS")

print("\n=== ETAT DE VERIFICATION ===")
for status, count in Counter(
    row["Statut"] for row in rows
).items():
    print(f"{status} : {count}")

print("\n[OK] DPA principal et addendum analysés")
