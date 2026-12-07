# Procédure de reproduction - Projet 8

## 0. Prérequis

Cette procédure reproduit les résultats à partir du dépôt de travail existant ; elle ne recrée pas tous les scripts et CSV depuis un dossier vide. Conserver les fichiers versionnés. Ubuntu, Python 3, Git, Graphviz, Poppler, OPA (Rego v1), Conftest. LibreOffice facultatif. Relever les versions locales dans le rapport de reproduction.

```bash
cd ~/projet8-souverainete-cloud
python3 --version
git --version
dot -V
opa version
conftest --version
```

Pour Graphviz et Poppler si absents : `sudo apt install graphviz poppler-utils`. Installer OPA et Conftest depuis leurs dépôts officiels, vérifier les empreintes des binaires et fixer les versions testées. Aucun compte cloud payant nécessaire.

## 1. Sources documentaires

Récupérer les 15 originaux auprès des éditeurs et autorités (voir SOURCES.md). Respecter les noms du manifeste local ; le RGPD porte notamment le nom `CELEX_32016R0679_FR_TXT.pdf`. Ne pas régénérer le manifeste pour faire disparaître un écart.

```bash
find sources -type f -exec file {} \;
sha256sum -c sources/SHA256SUMS.txt
```

Attendu : 15 vérifications réussies si les fichiers sont exactement les mêmes. Une nouvelle édition aura potentiellement une empreinte différente. Test pratique sur copie :

```bash
tmp=$(mktemp -d)
cp sources/contrats/AWS_GDPR_DPA.pdf "$tmp/test.pdf"
sha256sum "$tmp/test.pdf" > "$tmp/hash"
sha256sum -c "$tmp/hash"
printf '\nModification de test\n' >> "$tmp/test.pdf"
sha256sum -c "$tmp/hash" # échec attendu
rm -r "$tmp"
```

Capture 01-02. Les empreintes vérifient l'intégrité, pas l'authenticité juridique.

## 2. Inventaire et classification

```bash
python3 scripts/generate_inventory.py
python3 scripts/enrich_inventory.py
wc -l cas1/cartographie/inventaire_applicatif_detaille.csv
```

Attendu : 56 lignes avec en-tête, 55 identifiants uniques, C2=1, C3=10, C4=44. Vagues : 9/9/8/16/7/6. Capture 03-06. Les dépendances sont des hypothèses à valider.

## 3. Cartographies et architectures

Les fichiers DOT et CSV existants constituent les sources de reproduction. Régénérer les trois diagrammes :

```bash
for f in cas1/cartographie/architecture_aws.dot cas1/cartographie/architecture_cible.dot cas2/cartographie/architecture_multicloud.dot; do
  dot -Tpng -Gdpi=180 "$f" -o "${f%.dot}.png"
  dot -Tsvg "$f" -o "${f%.dot}.svg"
done
wc -l cas1/cartographie/*.csv cas2/cartographie/*.csv
```

Attendu : cas 1, 15 flux, 15 catégories de données, 11 accès ; cas 2, 15 pays et 10 flux. Captures 07-08, 13, 17. Les diagrammes sont des modèles.

## 4. Audit et risques

```bash
mkdir -p sources/extraits
for f in sources/contrats/*.pdf; do
  pdftotext -layout "$f" "sources/extraits/$(basename "$f" .pdf).txt"
done
python3 scripts/calculate_risks.py
python3 scripts/update_contract_audit.py
python3 scripts/finalize_aws_audit.py
```

Le premier script d'audit ne doit pas être exécuté seul comme état final : le second consolide le DPA. Attendu : 18 risques, 14 critiques bruts, 2 élevés résiduels cibles ; 28 points AWS, 19 Microsoft dans `cas2/audit/audit_contractuel_microsoft.csv`. Captures 09-11, 24-27. Lire les clauses complètes avant de changer les constats.

## 5. Comparatif, budget et migration

```bash
python3 scripts/compare_providers.py
python3 scripts/calculate_budget.py
awk -F';' 'NR>1{s+=$5} END{print s; exit(s!=55)}' cas1/migration/plan_migration.csv
```

Attendu : Cloud Temple 86/100, OVHcloud 85/100 ; 312 800 € de migration ; TCO 1 746 800 € ; 55 applications planifiées. Captures 12-16. Vérifier la qualification avant tout engagement ; ce ne sont pas des devis.

## 6. Gouvernance et Policy-as-Code

```bash
opa check --strict policy-as-code/policies/
conftest test policy-as-code/configs/conforme.json --policy policy-as-code/policies/
conftest test policy-as-code/configs/non_conforme.json --policy policy-as-code/policies/
# La deuxième commande doit échouer : rejet attendu.
python3 scripts/test_compliance.py
```

Attendu : 11/11 scénarios réussis. Captures 18-21. Les champs de validation doivent être issus d'un référentiel de confiance en production. Le prototype ne déploie pas de ressources.

## 7. Tableaux de bord

```bash
python3 scripts/generate_dashboard.py
python3 scripts/generate_dashboard_cas1.py
wc -l cas2/audit/grille_audit_operationnel.csv cas2/audit/plan_remediation.csv
```

Attendu : 8 KPI EuroTech et 9 KPI migration, 16 contrôles et 6 remédiations. Les alertes sont attendues sur les données simulées. Captures 22-23, 28-29.

## 8. Publication

```bash
git status --short
git diff --stat
# Ajouter uniquement les fichiers du projet vérifiés.
git add README.md PROCEDURE.md GLOSSAIRE.md SOURCES.md soutenance/
git diff --cached --stat
git commit -m "docs: finalize project documentation and presentations"
git push
```

Vérifier que les contrats, extraits, secrets et données personnelles ne sont pas indexés. Vérifier les droits de publication du travail collectif. Ajouter les rapports et captures locales autorisées si nécessaire. Pour la soutenance, conserver une preuve de test PASS, FAIL et 11/11.
