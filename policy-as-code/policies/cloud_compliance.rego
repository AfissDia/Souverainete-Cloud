package main

import rego.v1

approved_providers := {
    "aws", "azure", "gcp", "cloud-temple"
}

approved_classes := {"C1", "C2", "C3", "C4"}

approved_regions := {
    "aws": {"eu-west-3", "eu-central-1"},
    "azure": {"francecentral", "germanywestcentral"},
    "gcp": {"europe-west9", "europe-west3"},
    "cloud-temple": {"fr-approved"}
}

# POL-001 - Fournisseur approuvé
deny contains "POL-001: Fournisseur non approuvé" if {
    not object.get(input, "provider", "") in approved_providers
}

# POL-002 - Classification obligatoire
deny contains "POL-002: Classification absente ou invalide" if {
    not object.get(input, "classification", "") in approved_classes
}

# POL-003 - Souveraineté des données C4
deny contains "POL-003: Les données C4 exigent le périmètre français approuvé" if {
    input.classification == "C4"
    not approved_c4
}

approved_c4 if {
    input.provider == "cloud-temple"
    input.region == "fr-approved"
    input.qualified_scope_verified == true
}

# POL-004 - Région autorisée
deny contains "POL-004: Région non autorisée" if {
    not region_approved
}

region_approved if {
    input.region in approved_regions[input.provider]
}

# POL-005 - Chiffrement
deny contains "POL-005: Chiffrement obligatoire" if {
    object.get(input, "encrypted", false) != true
}

# POL-006 - Stockage public
deny contains "POL-006: Exposition publique interdite" if {
    input.classification in {"C2", "C3", "C4"}
    object.get(input, "public_access", true) != false
}

# POL-007 - MFA administrateur
deny contains "POL-007: MFA administrateur obligatoire" if {
    object.get(input, "admin_mfa", false) != true
}

# POL-008 - Journalisation
deny contains "POL-008: Journalisation obligatoire" if {
    object.get(input, "logging", false) != true
}

# POL-009 - Sauvegardes
deny contains "POL-009: Sauvegarde obligatoire pour C3 et C4" if {
    input.classification in {"C3", "C4"}
    object.get(input, "backup", false) != true
}

# POL-010 - Validation des transferts
deny contains "POL-010: Analyse des transferts absente" if {
    object.get(input, "transfer_reviewed", false) != true
}
