# Projet 8 - Souveraineté cloud

Projet académique de gouvernance et conformité cloud, La Plateforme_, décembre 2026. Deux organisations fictives, une étude documentaire et un prototype de contrôles automatisés.

## Cas 1 - Administration fiscale

- 15 documents sources contrôlés par SHA-256.
- 55 applications, 8 domaines, 15 catégories de flux, 11 catégories d'accès.
- 18 risques évalués et 28 points d'audit AWS (19 clauses examinées, 8 pré-analyses, 1 SLA à vérifier).
- Cible préférentielle : Cloud Temple sous conditions ; alternative OVHcloud.
- Six vagues sur 26 semaines ; budget de migration 312 800 € HT ; TCO 36 mois 1 746 800 € HT contre 1 224 000 € pour AWS.

![Architecture AWS](cas1/cartographie/architecture_aws.png)

![Architecture cible](cas1/cartographie/architecture_cible.png)

## Cas 2 - EuroTech Corporation

- 15 pays, 4 fournisseurs, 10 politiques Rego.
- 19 points d'audit Microsoft, 16 contrôles opérationnels et 6 actions de remédiation.
- 11/11 scénarios de conformité réussis sur les configurations JSON de test.
- Budget annuel indicatif : 148 350 € HT.

![Architecture multi-cloud](cas2/cartographie/architecture_multicloud.png)

## Organisation

- `cas1/` : inventaire, cartographies, risques, audit, comparatif, budget, migration et dashboard.
- `cas2/` : gouvernance, cartographies, audit, budget et dashboard.
- `policy-as-code/` : politiques Rego, configurations et tests.
- `scripts/` : automatisation Python.
- `sources/` : registre et empreintes ; originaux conservés localement.
- `livrables/` : rapports PDF ; `soutenance/` : présentations et discours.

## Reproduction

Voir [PROCEDURE.md](PROCEDURE.md), [GLOSSAIRE.md](GLOSSAIRE.md) et [SOURCES.md](SOURCES.md).

## Limites

Les architectures, coûts, scores fournisseurs et KPI sont des hypothèses. Les tests portent sur un prototype, non sur des ressources cloud réelles. Les qualifications exactes, devis, SLA, contrats de services et législations locales sont à confirmer. La répartition nominative des contributions doit être renseignée par l'équipe avant publication. Ne pas publier les documents contractuels originaux ni les informations personnelles.
