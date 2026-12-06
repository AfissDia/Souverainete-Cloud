# Politique de gouvernance multi-cloud - EuroTech

## 1. Objectif

Harmoniser la sécurité, la conformité et la maîtrise des données
dans les 15 filiales et les 4 environnements cloud du groupe.

## 2. Périmètre

La politique concerne les applications, infrastructures,
données, identités, sauvegardes et journaux cloud.

## 3. Fournisseurs

Seuls AWS, Microsoft Azure, Google Cloud et Cloud Temple
sont autorisés dans les périmètres approuvés par le groupe.

Tout nouveau fournisseur nécessite une analyse de risques,
une validation contractuelle et une autorisation de la DSI.

## 4. Classification

Chaque ressource doit posséder une classification C1 à C4,
un propriétaire identifié et une localisation documentée.

Les données C4 sont hébergées dans un environnement français
approuvé. Les accès et transferts restent soumis à validation.

## 5. Sécurité

- Chiffrement obligatoire des données.
- MFA pour tous les comptes privilégiés.
- Application du principe du moindre privilège.
- Interdiction du stockage public pour C2, C3 et C4.
- Journalisation des événements de sécurité.
- Sauvegardes et tests de restauration pour C3 et C4.
- Segmentation des infrastructures IT et OT.

## 6. Transferts internationaux

Le DPO examine les transferts de données personnelles,
les mécanismes juridiques applicables et les risques associés.

Les données stratégiques font également l'objet d'une analyse
des contraintes industrielles et contractuelles.

## 7. Contrôles automatisés

Les configurations sont vérifiées avant leur déploiement
avec des politiques Rego exécutées par Conftest.

Les contrôles en exploitation utilisent les inventaires
et journaux des fournisseurs cloud.

## 8. Gestion des exceptions

Toute exception doit être documentée, justifiée, limitée
dans le temps et approuvée par le RSSI et le DPO si nécessaire.

Une exception interne ne peut pas écarter une obligation légale.

## 9. Responsabilités

DSI : pilotage et choix des fournisseurs.
RSSI : politique de sécurité et gestion des risques.
DPO : conformité et protection des données personnelles.
SOC : supervision et gestion des incidents.
Équipes cloud : déploiement et remédiation.
Filiales : application des règles et exigences locales.

## 10. Révision

Revue trimestrielle et après toute évolution majeure
réglementaire, contractuelle ou technologique.
