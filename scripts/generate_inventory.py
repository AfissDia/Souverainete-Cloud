import csv
from pathlib import Path

domains = {
    "FIS": ("Fiscalité", [
        "Calcul impôt sur le revenu",
        "Déclaration fiscale",
        "Calcul TVA",
        "Impôt sur les sociétés",
        "Taxe foncière",
        "Fiscalité locale",
        "Contrôle fiscal",
        "Simulation fiscale",
        "Gestion exonérations",
        "Gestion remboursements",
        "Historique fiscal",
        "Traitement déclarations"
    ]),
    "CIT": ("Citoyens", [
        "Identité contribuables",
        "Dossiers citoyens",
        "Gestion adresses",
        "État civil",
        "Situation familiale",
        "Justificatifs citoyens",
        "Historique administratif",
        "Référentiel contribuables"
    ]),
    "PAY": ("Paiements", [
        "Paiement en ligne",
        "Prélèvement automatique",
        "Gestion transactions",
        "Remboursements bancaires",
        "Rapprochement bancaire",
        "Gestion échéances",
        "Suivi des impayés"
    ]),
    "WEB": ("Portails", [
        "Portail citoyen",
        "Portail agents",
        "Portail entreprises",
        "Messagerie sécurisée",
        "Suivi des demandes",
        "Assistance utilisateurs"
    ]),
    "ADM": ("Administration", [
        "Gestion documentaire",
        "Gestion RH",
        "Gestion dossiers",
        "Gestion courriers",
        "Gestion habilitations",
        "Workflow administratif",
        "Archivage",
        "Gestion réclamations"
    ]),
    "SEC": ("Identité et sécurité", [
        "Authentification",
        "Gestion MFA",
        "Gestion identités",
        "Gestion certificats",
        "Gestion secrets"
    ]),
    "REP": ("Reporting", [
        "Reporting fiscal",
        "Statistiques nationales",
        "Tableau de bord direction",
        "Reporting financier",
        "Reporting conformité"
    ]),
    "OPS": ("Services techniques", [
        "Supervision",
        "Sauvegardes",
        "Journalisation",
        "Orchestration technique"
    ])
}

output = Path("cas1/cartographie/inventaire_applicatif.csv")
output.parent.mkdir(parents=True, exist_ok=True)

count = 0

with output.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file, delimiter=";")

    writer.writerow([
        "ID",
        "Application",
        "Domaine",
        "Criticité",
        "Fournisseur",
        "Région principale",
        "Région secours",
        "Classification",
        "Disponibilité cible",
        "Statut"
    ])

    for prefix, (domain, applications) in domains.items():
        for index, name in enumerate(applications, 1):

            writer.writerow([
                f"{prefix}-{index:02d}",
                name,
                domain,
                "Critique",
                "AWS",
                "eu-west-3",
                "eu-central-1",
                "À classifier",
                "99.9%",
                "À auditer"
            ])

            count += 1

assert count == 55, f"Nombre incorrect : {count}"

print(f"[OK] {count} applications générées")
print(f"[OK] Inventaire disponible : {output}")
