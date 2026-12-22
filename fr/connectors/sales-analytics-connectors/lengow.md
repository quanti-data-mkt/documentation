---
description: 'Connectez Lengow Orders à QUANTI: en suivant notre guide de configuration.'
---

# Lengow Orders

{% hint style="warning" %}
Ce connecteur est actuellement en **bêta**.
{% endhint %}

<a href="https://dbdiagram.io/e/69df52558089629684a0502f/69df52710f7c9ef2c0005210" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Lengow à QUANTI:, vous avez besoin des éléments suivants :

* Un compte [Lengow](https://www.lengow.com) avec au moins une marketplace configurée
* Votre **Access Token** et votre **Secret** Lengow, disponibles dans votre back-office Lengow sous **Settings** > **API**

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez votre compte

Saisissez vos identifiants d'API Lengow :

* **Access Token** : votre jeton d'accès Lengow
* **Secret** : votre clé secrète Lengow

Cliquez sur **Next** pour valider vos identifiants et charger vos marketplaces.
{% endstep %}

{% step %}
#### Sélectionnez les marketplaces

Sélectionnez les marketplaces dont vous souhaitez synchroniser les données. Chaque marketplace sélectionnée servira de périmètre de compte pour les pre-built reports.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Ce nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Marketplace

Catalogue de référence des marketplaces connectées au compte, avec leurs actions autorisées et transporteurs. Table de référence des canaux de marketplace : jointure avec les données de commande pour les enrichir avec les noms de marketplace, les pays et les contraintes opérationnelles.

Table: `marketplace`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | INTEGER | ID du compte Lengow |
| `marketplace_code` (clé) | STRING | Identifiant unique de la marketplace, utilisé comme clé dans tous les endpoints Lengow |
| `marketplace_name` | STRING | Nom d'affichage lisible de la marketplace |
| `marketplace_country` | STRING | Code pays ISO 3166-1 alpha-2 de la place de marché |
| `marketplace_currency` | STRING | Code devise ISO 4217 par défaut de la marketplace |
| `allowed_actions` | STRING | Tableau JSON des actions autorisées sur la commande, avec leurs paramètres obligatoires et facultatifs |
| `allowed_carriers` | STRING | Tableau JSON des codes et libellés de transporteurs acceptés par la marketplace pour les actions d'expédition |
| `valid_statuses` | STRING | Tableau JSON des statuts de commande valides reconnus par la marketplace et de leurs équivalents Lengow |

</details>

### Order Tracking

Informations de suivi d'expédition par colis de commande (transporteur, numéro de suivi, point relais). Analyser la logistique des expéditions : transporteurs, modes de livraison, couverture du suivi et taux d'expédition par la marketplace (FBA/ZFS).

Table: `order_tracking`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | INTEGER | ID du compte Lengow |
| `marketplace` (clé) | STRING | Code de la marketplace (par ex. amazon, zalando, cdiscount) |
| `marketplace_order_id` (clé) | STRING | Identifiant de commande attribué par la marketplace |
| `tracking_number` (clé) | STRING | Numéro de suivi de l'expédition attribué par le transporteur |
| `carrier` | STRING | Nom du transporteur (par ex. UPS, DPD, La Poste) |
| `method` | STRING | Libellé du mode de livraison tel que fourni par la marketplace |
| `tracking_url` | STRING | URL de suivi du transporteur pour cette expédition |
| `is_delivered_by_marketplace` | BOOLEAN | Indique si le colis est préparé et livré par la marketplace (par exemple Amazon FBA, Zalando ZFS) |
| `shipped_at` | TIMESTAMP | Date et heure d'expédition du colis (UTC) |
| `relay` | STRING | Objet JSON avec le détail du point relais (id, name, type), null en cas de livraison à domicile |
| `updated_at` | TIMESTAMP | Date et heure de la dernière mise à jour de la commande parente dans Lengow |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `parcel_weight` | FLOAT | Poids du colis déclaré à l'expédition |

</details>

## Tables de faits

### Order

Commandes marketplace avec statut, montants et lignes de commande sur tous les canaux connectés. Analyser les ventes multi-marketplaces : chiffre d'affaires, commissions, frais de livraison, remises et statut des commandes sur tous les canaux connectés.

Table: `order`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | INTEGER | ID du compte Lengow |
| `marketplace` (clé) | STRING | Code de la marketplace (par ex. amazon, zalando, cdiscount) |
| `marketplace_order_id` (clé) | STRING | Identifiant de commande attribué par la marketplace |
| `marketplace_order_line_id` (clé) | STRING | Identifiant de ligne de commande attribué par la marketplace |
| `marketplace_order_date` | TIMESTAMP | Date de création de la commande sur la marketplace (UTC) |
| `lengow_status` | STRING | Statut de commande Lengow normalisé (waiting_shipment, shipped, closed, canceled, refunded, etc.) |
| `marketplace_status` | STRING | Statut brut tel que renvoyé par la marketplace |
| `marketplace_country_iso2` | STRING | Code pays ISO 3166-1 alpha-2 de la place de marché |
| `currency` | STRING | Code devise ISO 4217 du compte |
| `original_currency` | STRING | Code devise ISO 4217 de la marketplace |
| `merchant_order_id` | STRING | Identifiant de commande interne du marchand |
| `marketplace_product_id` | STRING | Identifiant du produit sur la marketplace pour cette ligne de commande |
| `merchant_product_id` | STRING | Identifiant produit interne du marchand pour cette ligne de commande |
| `product_title` | STRING | Titre du produit tel qu'enregistré dans le catalogue du marchand |
| `line_lengow_status` | STRING | Statut Lengow au niveau de la ligne de commande |
| `max_shipping_date` | TIMESTAMP | Date limite d'expédition pour cette ligne (UTC) |
| `payments` | STRING | Tableau JSON des objets de paiement (id, type, status, settled_at) |
| `tax` | STRING | Objet JSON des informations fiscales de la marketplace |
| `imported_at` | TIMESTAMP | Date et heure du premier import de la commande dans Lengow |
| `updated_at` | TIMESTAMP | Date et heure de la dernière mise à jour de la commande dans Lengow |
| `anonymized` | BOOLEAN | Indique si les données personnelles ont été anonymisées (RGPD) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_order` | FLOAT | Montant total de la commande, livraison et taxes comprises (devise du compte) |
| `total_tax` | FLOAT | Montant total des taxes de la commande (devise du compte) |
| `commission` | FLOAT | Montant de la commission de la marketplace (devise du compte) |
| `shipping` | FLOAT | Montant total de la livraison payé par l'acheteur (devise du compte) |
| `discount` | FLOAT | Montant total des remises sur la commande (devise du compte) |
| `original_total_order` | FLOAT | Montant total de la commande dans la devise de la marketplace |
| `line_quantity` | INTEGER | Quantité commandée sur cette ligne |
| `line_amount` | FLOAT | Montant total de la ligne (prix unitaire x quantité, devise du compte) |
| `line_tax` | FLOAT | Montant de taxe pour cette ligne (devise du compte) |
| `line_shipping` | FLOAT | Frais de livraison pour cette ligne (devise du compte) |
| `line_discount` | FLOAT | Montant de la remise pour cette ligne (devise du compte) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Fenêtre de rattrapage (lookback window)** : la fenêtre de rattrapage par défaut est de **7 jours**. Les commandes mises à jour dans la fenêtre de rattrapage sont resynchronisées afin de capturer les changements de statut (par exemple expédiée, livrée, annulée).
* **Données historiques** : jusqu'à **24 mois** d'historique peuvent être chargés lors de la configuration initiale, ou une plage de dates personnalisée peut être définie.
* **Périmètre des marketplaces** : chaque marketplace sélectionnée est synchronisée indépendamment. Ajoutez plusieurs marketplaces pour regrouper toutes vos données de commandes dans un seul dataset.
