# Souveraineté Cloud - Rapport technique illustré

Projet académique en cybersécurité - La Plateforme_ | Décembre 2026

## Contexte

Cette étude porte sur deux organisations fictives : une administration fiscale qui souhaite migrer vers un cloud souverain et EuroTech Corporation, un groupe industriel qui souhaite harmoniser sa gouvernance multi-cloud. Le travail associe analyse documentaire, cartographie, gestion des risques et automatisation de la conformité.

Les architectures, coûts et indicateurs sont modélisés. Les tests de conformité portent sur des fichiers JSON exécutés localement avec Conftest, sans déploiement cloud réel.

## Sommaire

- [1. Sources documentaires](#1-sources-documentaires)
- [2. Cas 1 - Inventaire et architecture AWS](#2-cas-1---inventaire-et-architecture-aws)
- [3. Audit et analyse des risques](#3-audit-et-analyse-des-risques)
- [4. Architecture cible et migration](#4-architecture-cible-et-migration)
- [5. Cas 2 - Gouvernance et conformité automatisée](#5-cas-2---gouvernance-et-conformité-automatisée)
- [6. Consolidation des audits](#6-consolidation-des-audits)
- [7. Pilotage et validation finale](#7-pilotage-et-validation-finale)
- [8. Bilan](#8-bilan)

Les commandes ci-dessous correspondent aux opérations de reproduction depuis la racine du dépôt. Les scripts complets sont accessibles par les liens associés.


## 1. Sources documentaires


### 01 - Vérification de l’intégrité des sources

Les documents contractuels et réglementaires collectés sont associés à un manifeste SHA-256.

```bash
sha256sum -c sources/SHA256SUMS.txt
```

[Manifeste SHA-256](sources/SHA256SUMS.txt) | [Sources](SOURCES.md)

![Vérification de l’intégrité des sources](captures/01-verification-integrite-sources.png)

**Résultat :** 15 empreintes vérifiées. SHA-256 contrôle l’intégrité des fichiers, pas leur authenticité juridique.


### 02 - Détection d’une modification

Une copie temporaire permet de tester la détection d’une modification sans toucher au document original.

```bash
tmp=$(mktemp -d)
cp sources/contrats/AWS_GDPR_DPA.pdf "$tmp/test.pdf"
sha256sum "$tmp/test.pdf" > "$tmp/hash"
printf '\nModification de test\n' >> "$tmp/test.pdf"
sha256sum -c "$tmp/hash" # échec attendu
rm -r "$tmp"
```

![Détection d’une modification](captures/02-detection-modification-sha256.png)

**Résultat :** La modification entraîne une différence d’empreinte et un échec du contrôle.


## 2. Cas 1 - Inventaire et architecture AWS


### 03 - Génération de l’inventaire

Un script Python construit l’inventaire applicatif à partir des hypothèses de l’administration.

```bash
python3 scripts/generate_inventory.py
```

[Script de génération](scripts/generate_inventory.py) | [Inventaire](cas1/cartographie/inventaire_applicatif.csv)

![Génération de l’inventaire](captures/03-generation-inventaire.png)

**Résultat :** 55 applications réparties dans 8 domaines.


### 04 - Classification des applications

L’inventaire est enrichi avec les niveaux de sensibilité, les objectifs de reprise et les dépendances.

```bash
python3 scripts/enrich_inventory.py
```

[Script d’enrichissement](scripts/enrich_inventory.py)

![Classification des applications](captures/04-classification-applications.png)

**Résultat :** 44 applications C4, 10 C3 et 1 C2.


### 05 - Inventaire applicatif détaillé

Le CSV regroupe les caractéristiques des applications.

```bash
head -n 6 cas1/cartographie/inventaire_applicatif_detaille.csv
wc -l cas1/cartographie/inventaire_applicatif_detaille.csv
```

[Inventaire détaillé](cas1/cartographie/inventaire_applicatif_detaille.csv)

![Inventaire applicatif détaillé](captures/05-inventaire-applicatif.png)

**Résultat :** 56 lignes avec l’en-tête, soit 55 applications.


### 06 - Dépendances et migration

Les dépendances et objectifs de reprise servent à organiser les vagues de migration.

```bash
python3 scripts/enrich_inventory.py
```

![Dépendances et migration](captures/06-dependances-et-migration.png)

**Résultat :** Six vagues de 9, 9, 8, 16, 7 et 6 applications. La faisabilité des dépendances reste à valider.


### 07 - Architecture AWS existante

Le modèle représente la production à Paris, la reprise à Francfort, les services applicatifs, les bases de données, le stockage et les accès.

```bash
dot -Tpng -Gdpi=180 cas1/cartographie/architecture_aws.dot -o cas1/cartographie/architecture_aws.png
```

[Source Graphviz](cas1/cartographie/architecture_aws.dot)

![Architecture AWS existante](cas1/cartographie/architecture_aws.png)

**Résultat :** Architecture logique de référence pour identifier les flux et les dépendances.


### 08 - Validation des cartographies

Les fichiers CSV documentent les flux, les localisations et les accès.

```bash
wc -l cas1/cartographie/cartographie_flux.csv cas1/cartographie/localisation_donnees.csv cas1/cartographie/cartographie_acces.csv
```

![Validation des cartographies](captures/08-validation-cartographie.png)

**Résultat :** 15 catégories de flux, 15 catégories de données et 11 catégories d’accès.


## 3. Audit et analyse des risques


### 09 - Extraction des clauses contractuelles

Poppler permet d’extraire le texte des PDF AWS pour faciliter la recherche des clauses.

```bash
mkdir -p sources/extraits
for f in sources/contrats/*.pdf; do
  pdftotext -layout "$f" "sources/extraits/$(basename "$f" .pdf).txt"
done
```

![Extraction des clauses contractuelles](captures/09-extraction-clauses-contractuelles.png)

**Résultat :** Les clauses peuvent être examinées dans leur contexte. Les extraits sont des fichiers de travail locaux.


### 10 - Évaluation des risques

La cotation combine vraisemblance et impact sur une échelle de 1 à 5.

```bash
python3 scripts/calculate_risks.py
```

[Calcul des risques](scripts/calculate_risks.py) | [Matrice](cas1/risques/matrice_risques.csv)

![Évaluation des risques](captures/10-evaluation-des-risques.png)

**Résultat :** 18 risques évalués, dont 14 critiques avant traitement. La cible résiduelle prévoit 0 critique et 2 élevés, sous réserve d’efficacité des mesures.


### 11 - Première grille d’audit AWS

La grille associe les dispositions contractuelles aux risques et recommandations.

```bash
head -n 10 cas1/audit/audit_contractuel_aws.csv
```

[Grille AWS](cas1/audit/audit_contractuel_aws.csv)

![Première grille d’audit AWS](captures/11-audit-contractuel-aws.png)

**Résultat :** Une première analyse de 16 points a servi de base à la consolidation ultérieure à 28 points. La commande affiche la grille actuelle.


## 4. Architecture cible et migration


### 12 - Comparatif des fournisseurs

Une notation pondérée compare souveraineté, sécurité, disponibilité, compatibilité, coût, réversibilité et environnement.

```bash
python3 scripts/compare_providers.py
```

[Script de comparaison](scripts/compare_providers.py) | [Grille](cas1/comparatif/comparatif_fournisseurs.csv)

![Comparatif des fournisseurs](captures/12-comparatif-fournisseurs.png)

**Résultat :** Cloud Temple obtient 86/100 et OVHcloud 85/100 dans le modèle. Le choix reste conditionné au périmètre qualifié et aux garanties de service.


### 13 - Architecture souveraine cible

La cible propose deux sites français, des VM et OpenShift, PostgreSQL, du stockage objet, une gestion centralisée des identités et des clés, et un SIEM.

```bash
dot -Tpng -Gdpi=180 cas1/cartographie/architecture_cible.dot -o cas1/cartographie/architecture_cible.png
```

[Source Graphviz](cas1/cartographie/architecture_cible.dot)

![Architecture souveraine cible](cas1/cartographie/architecture_cible.png)

**Résultat :** Modèle de production et reprise d’activité, sans infrastructure effectivement déployée.


### 14 - Budget et coût total de possession

Le TCO compare le maintien sur AWS et la migration sur 36 mois.

```bash
python3 scripts/calculate_budget.py
```

[Script budget](scripts/calculate_budget.py) | [TCO](cas1/budget/comparatif_tco.csv)

![Budget et coût total de possession](captures/14-budget-et-tco.png)

**Résultat :** Migration : 312 800 € HT. TCO cible : 1 746 800 € HT contre 1 224 000 € HT sur AWS, soit +42,7 %. Estimations sans devis fournisseur.


### 15 - Validation de la stratégie de migration

Le plan associe les vagues aux applications et aux critères de bascule.

```bash
head -n 5 cas1/migration/plan_migration.csv
head -n 5 cas1/migration/criteres_validation.csv
```

![Validation de la stratégie de migration](captures/15-validation-strategie-migration.png)

**Résultat :** Les critères portent notamment sur la disponibilité, l’intégrité, le chiffrement, les accès et le retour arrière.


### 16 - Planning de migration

La migration est organisée en préparation, six vagues et stabilisation.

```bash
cat cas1/migration/plan_migration.csv
```

[Planning](cas1/migration/plan_migration.csv) | [Critères de validation](cas1/migration/criteres_validation.csv)

![Planning de migration](captures/16-planning-migration.png)

**Résultat :** 26 semaines prévues. Les bascules progressives et la synchronisation visent à éviter les interruptions ; cette continuité reste à démontrer.


## 5. Cas 2 - Gouvernance et conformité automatisée


### 17 - Architecture multi-cloud

EuroTech utilise quatre fournisseurs dans un modèle de gouvernance commun couvrant 15 pays.

```bash
dot -Tpng -Gdpi=180 cas2/cartographie/architecture_multicloud.dot -o cas2/cartographie/architecture_multicloud.png
```

[Politique de gouvernance](cas2/gouvernance/politique_gouvernance.md) | [Cartographie des pays](cas2/cartographie/cartographie_pays.csv)

![Architecture multi-cloud](cas2/cartographie/architecture_multicloud.png)

**Résultat :** Le schéma relie les filiales, les contrôles avant déploiement, les fournisseurs, la supervision et le pilotage.


### 18 - Environnement OPA et Conftest

OPA évalue les politiques Rego. Conftest applique ces politiques aux configurations de test.

```bash
opa version
conftest --version
opa check --strict policy-as-code/policies/
```

[Règles Rego](policy-as-code/policies/cloud_compliance.rego)

![Environnement OPA et Conftest](captures/18-installation_versions_opa.png)

**Résultat :** Les versions installées sont affichées et les politiques peuvent être contrôlées syntaxiquement.


### 19 - Configuration conforme

Une configuration fictive respecte les exigences du prototype.

```bash
conftest test policy-as-code/configs/conforme.json --policy policy-as-code/policies/
```

[Configuration JSON](policy-as-code/configs/conforme.json)

![Configuration conforme](captures/19-compliance-pass.png)

**Résultat :** Le contrôle accepte la configuration conforme.


### 20 - Configuration non conforme

Une configuration fictive contient des violations des politiques.

```bash
conftest test policy-as-code/configs/non_conforme.json --policy policy-as-code/policies/
```

[Configuration JSON](policy-as-code/configs/non_conforme.json)

![Configuration non conforme](captures/20-compliance-fail.png)

**Résultat :** Le contrôle rejette le fichier et affiche les violations. Le code de sortie non nul est attendu.


### 21 - Validation automatisée des règles

Un script Python exécute les scénarios positifs et négatifs et compare les résultats aux attentes.

```bash
python3 scripts/test_compliance.py
```

[Script de tests](scripts/test_compliance.py) | [Jeux de tests](policy-as-code/tests/)

![Validation automatisée des règles](captures/21-validation-tests-compliance.png)

**Résultat :** 11 scénarios réussis sur 11 pour les 10 règles Rego. Ce résultat valide les cas testés, pas une conformité cloud réelle.


### 22 - Tableau de bord EuroTech

Le script calcule les indicateurs à partir de données simulées.

```bash
python3 scripts/generate_dashboard.py
```

[Script dashboard](scripts/generate_dashboard.py) | [Résultats](cas2/dashboard/dashboard_eurotech.csv)

![Tableau de bord EuroTech](captures/22-dashboard-conformite.png)

**Résultat :** Conformité globale simulée : 228/250, soit 91,2 %, pour une cible de 95 %. Deux stockages sensibles publics et deux comptes privilégiés sans MFA figurent parmi les écarts.


### 23 - Validation du cas 2

La synthèse rassemble les livrables de cartographie et de conformité.

```bash
wc -l cas2/cartographie/cartographie_pays.csv cas2/cartographie/cartographie_flux.csv
python3 scripts/test_compliance.py
```

![Validation du cas 2](captures/23-validation-cas2.png)

**Résultat :** 15 pays, 10 flux modélisés et 11/11 scénarios de test réussis.


## 6. Consolidation des audits


### 24 - Audit du complément DPA AWS

Le complément contractuel précise le traitement des demandes gouvernementales : redirection, notification sous conditions, contestation et limitation de la divulgation.

```bash
grep 'AWS Supplementary DPA' cas1/audit/audit_contractuel_aws.csv | cut -d';' -f1-4 | column -t -s ';'
```

[Script de mise à jour](scripts/update_contract_audit.py)

![Audit du complément DPA AWS](captures/24-validation-audit-addendum.png)

**Résultat :** Sept dispositions examinées. La grille intermédiaire contenait 22 points ; elle en contient 28 après consolidation.


### 25 - Consolidation du DPA principal AWS

Les sections du DPA principal relatives aux instructions, sous-traitants, incidents, audits, transferts et restitution complètent l’analyse.

```bash
python3 scripts/finalize_aws_audit.py
```

[Script de consolidation](scripts/finalize_aws_audit.py) | [Grille finale AWS](cas1/audit/audit_contractuel_aws.csv)

**Résultat :** 28 points d’audit, dont 19 examinés, 8 en pré-analyse et 1 point SLA à approfondir. La grille CSV constitue la preuve documentaire de cette étape.


### 26 - Audit contractuel Microsoft

L’analyse du DPA Microsoft couvre notamment les transferts, la localisation, les sous-traitants, les incidents et les préversions.

```bash
cut -d';' -f1-3 cas2/audit/audit_contractuel_microsoft.csv | column -t -s ';'
awk 'END {print NR-1}' cas2/audit/audit_contractuel_microsoft.csv
```

[Grille Microsoft](cas2/audit/audit_contractuel_microsoft.csv)

![Audit contractuel Microsoft](captures/26-audit-dpa-microsoft.png)

**Résultat :** 19 points contractuels examinés. Les garanties de localisation et de sécurité dépendent notamment des services concernés.


### 27 - Synthèse contractuelle

```bash
for f in cas1/audit/audit_contractuel_aws.csv cas2/audit/audit_contractuel_microsoft.csv; do
  printf '%s : ' "$(basename "$f")"
  awk 'END {print NR-1}' "$f"
done
```

**Résultat :** 47 points d’audit recensés, dont 28 AWS et 19 Microsoft. Il s’agit d’une étude documentaire, et non d’un audit opérationnel des fournisseurs.


## 7. Pilotage et validation finale


### 28 - Tableau de bord de migration

Le tableau de bord suit les applications migrées, la disponibilité, les tests de reprise, le budget et la formation.

```bash
python3 scripts/generate_dashboard_cas1.py
```

[Script dashboard](scripts/generate_dashboard_cas1.py) | [Résultats](cas1/dashboard/dashboard_migration.csv)

![Tableau de bord de migration](captures/28-dashboard-migration.png)

**Résultat :** Scénario après la troisième vague : 26/55 applications migrées et 140 000 € consommés sur 312 800 €. Les indicateurs ne sont pas des mesures de production.


### 29 - Validation finale

La synthèse finale regroupe les inventaires, grilles d’audit, tableaux de bord et tests.

```bash
for f in cas1/cartographie/inventaire_applicatif_detaille.csv cas1/risques/matrice_risques.csv cas1/audit/audit_contractuel_aws.csv cas1/dashboard/dashboard_migration.csv cas2/cartographie/cartographie_pays.csv cas2/audit/audit_contractuel_microsoft.csv cas2/audit/grille_audit_operationnel.csv cas2/audit/plan_remediation.csv cas2/dashboard/dashboard_eurotech.csv; do
  printf '%s : ' "$(basename "$f")"
  awk 'END {print NR-1}' "$f"
done
python3 scripts/test_compliance.py
```

[Grille opérationnelle](cas2/audit/grille_audit_operationnel.csv) | [Plan de remédiation](cas2/audit/plan_remediation.csv)

![Validation finale](captures/29-validation-finale.png)

**Résultat :** Les livrables incluent 16 contrôles opérationnels, 6 actions de remédiation et 17 indicateurs pour les deux cas. Les 11 tests de conformité réussissent.


## 8. Bilan


| Indicateur | Résultat |
|---|---:|
| Documents sources | 15 |
| Applications | 55 |
| Risques | 18 |
| Points d’audit contractuel | 47 |
| Architectures | 3 |
| Pays | 15 |
| Règles Rego | 10 |
| Scénarios de test réussis | 11/11 |
| Contrôles opérationnels | 16 |
| Indicateurs de pilotage | 17 |

Le projet illustre la complémentarité entre gouvernance, sécurité cloud et automatisation des contrôles. Les résultats techniques concernent le prototype local ; les décisions de migration et de gouvernance reposent sur des hypothèses documentées.

Documentation : [README](README.md) | [Procédure](PROCEDURE.md) | [Glossaire](GLOSSAIRE.md) | [Sources](SOURCES.md) | [Livrables PDF](livrables/)
