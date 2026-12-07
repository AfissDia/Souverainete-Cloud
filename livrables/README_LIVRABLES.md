# Projet 8 - Souveraineté Cloud

Deux études fictives : migration AWS vers un cloud souverain et gouvernance internationale EuroTech.

## Résultats
- 15 documents vérifiés SHA-256 ; 55 applications ; 18 risques ; 28 points AWS et 19 Microsoft.
- 6 vagues sur 26 semaines ; 15 pays ; 4 fournisseurs ; 10 règles Rego ; 11/11 tests.
- Budgets indicatifs : migration 312 800 EUR HT ; TCO 1 746 800 EUR HT ; gouvernance 148 350 EUR HT/an.

## Reproduction depuis le dépôt existant
```bash
sha256sum -c sources/SHA256SUMS.txt
python3 scripts/generate_inventory.py
python3 scripts/enrich_inventory.py
python3 scripts/calculate_risks.py
python3 scripts/compare_providers.py
python3 scripts/calculate_budget.py
opa check --strict policy-as-code/policies/
python3 scripts/test_compliance.py
python3 scripts/generate_dashboard.py
python3 scripts/generate_dashboard_cas1.py
```
Les sources originales sont locales et ignorées par Git. Les commandes supposent les fichiers et outils déjà présents.

## Limites
Audit documentaire : 8 points Customer Agreement et 1 SLA à confirmer. Qualifications exactes, devis, exigences locales, contrats GCP et Cloud Temple, preuves opérationnelles et mesures environnementales à valider. Les tableaux de bord sont simulés. Les tests Rego ne prouvent pas la conformité réelle.

## Avant remise
Ajouter les noms de l'équipe, les trois architectures et les captures validées depuis le dépôt local si nécessaire. Vérifier les livrables avec le commanditaire. Préparer deux présentations de 20 minutes.
