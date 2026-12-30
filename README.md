# Souveraineté Cloud - Gouvernance et conformité

![AWS](https://img.shields.io/badge/Cloud-AWS-FF9900)
![Azure](https://img.shields.io/badge/Cloud-Azure-0078D4)
![OPA](https://img.shields.io/badge/OPA-Policy_as_Code-7D9199)
![Rego](https://img.shields.io/badge/Rego-Policies-purple)
![Conftest](https://img.shields.io/badge/Conftest-Compliance-green)
![GRC](https://img.shields.io/badge/Security-GRC-blue)
![SecNumCloud](https://img.shields.io/badge/SecNumCloud-Etude_de_migration-003399)

Projet académique en cybersécurité - La Plateforme_ | Décembre 2026

## Contexte

Ce projet porte sur les enjeux de sécurité, de gouvernance et de
souveraineté des environnements cloud.

L'étude s'appuie sur deux cas d'entreprise fictifs :

- Migration d'une administration fiscale vers un cloud souverain.
- Mise en place d'une gouvernance multi-cloud pour un groupe international.

## Objectifs

- Analyser les risques techniques, juridiques et organisationnels.
- Étudier les engagements contractuels des fournisseurs cloud.
- Cartographier les données, les flux et les accès.
- Concevoir une architecture respectant les exigences de souveraineté.
- Automatiser les contrôles de conformité avec OPA, Rego et Conftest.

## Cas 1 - Migration vers un cloud souverain

L'administration étudiée dispose de 55 applications hébergées sur AWS,
avec une région principale à Paris et un site de secours à Francfort.

### Travaux réalisés

- Inventaire automatisé et classification des 55 applications.
- Cartographie des flux, des données et des accès.
- Analyse contractuelle AWS et étude du risque extraterritorial.
- Évaluation de 18 risques et définition des mesures de protection.
- Comparaison multicritère des fournisseurs cloud.
- Conception d'une architecture cible souveraine.
- Estimation du budget et du TCO sur trois ans.
- Planification de la migration en six vagues.

### Architecture existante

![Architecture AWS](cas1/cartographie/architecture_aws.png)

### Architecture cible

![Architecture cible](cas1/cartographie/architecture_cible.png)

### Stratégie de migration

Cloud Temple constitue la solution préférentielle de l'étude,
sous réserve de la validation du périmètre qualifié et des conditions
techniques et commerciales. OVHcloud représente une alternative.

| Indicateur | Résultat |
|---|---:|
| Applications | 55 |
| Risques évalués | 18 |
| Points d'audit AWS | 28 |
| Vagues de migration | 6 |
| Durée prévisionnelle | 26 semaines |
| Budget de migration estimé | 312 800 € HT |
| TCO sur trois ans estimé | 1 746 800 € HT |

## Cas 2 - Gouvernance multi-cloud

EuroTech Corporation est un groupe industriel fictif présent
dans 15 pays et utilisant quatre fournisseurs cloud :

- AWS
- Microsoft Azure
- Google Cloud
- Cloud Temple

### Travaux réalisés

- Cartographie des exigences réglementaires internationales.
- Définition d'une politique commune de gouvernance cloud.
- Analyse contractuelle du DPA Microsoft.
- Développement de contrôles automatisés de conformité.
- Élaboration d'une grille d'audit opérationnel.
- Mise en place d'indicateurs de pilotage et d'un plan de remédiation.

### Architecture multi-cloud

![Architecture multi-cloud](cas2/cartographie/architecture_multicloud.png)

## Policy-as-Code

Les politiques de sécurité sont traduites en règles Rego
et exécutées avec Conftest sur des configurations JSON.

Les contrôles portent notamment sur :

- Les fournisseurs et régions autorisés.
- La classification et la souveraineté des données.
- Le chiffrement.
- L'exposition publique des ressources.
- L'authentification multifacteur.
- La journalisation et les sauvegardes.
- La validation des transferts internationaux.

### Exécution des tests

    opa check --strict policy-as-code/policies/
    python3 scripts/test_compliance.py

### Résultats

- 10 règles de conformité.
- 11 scénarios de test.
- 11 tests réussis.

![Tests de conformité](captures/21-validation-tests-compliance.png)

## Technologies et référentiels

| Domaine | Technologies et références |
|---|---|
| Cloud | AWS, Azure, Google Cloud, Cloud Temple |
| Conformité | RGPD, SecNumCloud, CLOUD Act, RGAA |
| Automatisation | Python, Bash |
| Policy-as-Code | OPA, Rego, Conftest |
| Architecture | Graphviz |
| Intégrité documentaire | SHA-256 |
| Versionnement | Git, GitHub |

## Organisation du dépôt

    .
    ├── cas1/           # Migration cloud souveraine
    ├── cas2/           # Gouvernance multi-cloud
    ├── policy-as-code/ # Politiques et tests de conformité
    ├── scripts/       # Scripts d'automatisation
    ├── captures/      # Résultats et preuves techniques
    ├── sources/       # Références et empreintes
    └── livrables/     # Rapports et documentation

## Documentation

- [Procédure de reproduction](PROCEDURE.md)
- [Glossaire technique](GLOSSAIRE.md)
- [Références documentaires](SOURCES.md)
- [Rapports et livrables](livrables/)

## Périmètre de l'étude

Les architectures, budgets et indicateurs reposent sur des scénarios
fictifs. Les contrôles automatisés ont été testés localement sur
des configurations JSON, sans déploiement d'infrastructure cloud.

L'audit porte sur les engagements documentaires des fournisseurs.
Certaines dispositions contractuelles et garanties de service
restent à approfondir.

## Auteur

Mouhamadou Afiss DIA

Projet académique réalisé en équipe.
