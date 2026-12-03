# Cartographie du SI existant

## Contexte

Administration fiscale française fictive disposant de 55 applications
hébergées sur AWS.

## Hypothèses

- Région principale : Paris (eu-west-3).
- Région de secours : Francfort (eu-central-1).
- Disponibilité cible : 99,9 %.
- Chiffrement des données sensibles.
- Séparation des accès métiers et administratifs.

## Livrables

- inventaire_applicatif.csv : inventaire initial.
- inventaire_applicatif_detaille.csv : classification et migration.
- architecture_aws.dot : source du schéma.
- architecture_aws.png : architecture graphique.
- architecture_aws.svg : architecture vectorielle.
- cartographie_flux.csv : 15 catégories de flux.
- localisation_donnees.csv : 15 catégories de données.
- cartographie_acces.csv : 11 catégories d'accès.

## Principaux risques

- Exposition aux législations extraterritoriales.
- Dépendance technologique au fournisseur.
- Localisation des données et des métadonnées.
- Maîtrise des accès privilégiés.
- Gestion des clés cryptographiques.
- Continuité de service pendant la migration.

## Limites

Cette architecture constitue un modèle fictif.
Les configurations, localisations et protections proposées
ne correspondent pas à un audit AWS réel.

Les accès du fournisseur et les transferts éventuels hors UE
doivent être analysés à partir des contrats et des services utilisés.

Les dépendances applicatives, les objectifs RTO/RPO et
les vagues de migration restent à valider techniquement.
