---
description: 'Connectez Amazon Selling Partner à QUANTI: en suivant notre guide de configuration.'
---

# Amazon Selling Partner

{% hint style="info" %}
Synchronisez dans votre data warehouse vos données Amazon Seller Central (commandes, lignes de commande, finances, stock et retours FBA, ventes et trafic, rapports de recherche Brand Analytics) ou vos données Vendor Central (bons de commande), selon votre type de compte.
{% endhint %}

***

## Prérequis

* Un compte Amazon **Seller Central** ou **Vendor Central**.
* L'autorisation d'autoriser des applications tierces sur ce compte.
* Au moins une marketplace active.
* Pour **Search Terms** et **Search Query Performance** : une marque inscrite à Amazon Brand Registry.

***

## Authentification

Le connecteur utilise **OAuth 2.0** via Login with Amazon. Vous autorisez QUANTI: une seule fois depuis l'écran de configuration ; aucune clé API à copier.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez QUANTI:**

Choisissez votre **Region** et votre **Account Type**, puis, pour autoriser QUANTI:, cliquez sur **Continue with Amazon**.
{% endstep %}

{% step %}
**Sélectionnez vos marketplaces**

Sélectionnez la ou les marketplaces à synchroniser, et confirmez votre type de compte (Seller ou Vendor).
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser. Les comptes Seller disposent des commandes, des lignes de commande, des métriques de commandes, des finances, du stock et des retours FBA, des ventes et du trafic ainsi que des rapports de recherche Brand Analytics ; les comptes Vendor disposent des bons de commande et de leurs articles.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    orders {
        STRING amazon_order_id PK
        TIMESTAMP purchase_date
        STRING order_status
        STRING marketplace_id
        FLOAT order_total_amount
    }
    order_metrics {
        STRING interval PK
        INTEGER order_count
        FLOAT total_sales_amount
    }
    fba_inventory {
        STRING asin PK
        STRING fn_sku PK
        STRING seller_sku PK
        INTEGER fulfillable_quantity
    }
    order_items {
        STRING order_item_id PK
        STRING amazon_order_id FK
        TIMESTAMP purchase_date
        STRING sku
        STRING asin
    }
    order_item_financials {
        STRING line_id PK
        STRING amazon_order_id FK
        TIMESTAMP posted_date
        FLOAT amount
    }
    account_financials {
        STRING line_id PK
        TIMESTAMP posted_date
        FLOAT amount
    }
    fba_customer_returns {
        STRING license_plate_number PK
        TIMESTAMP return_date
        STRING asin
    }
    sales_traffic_by_date {
        DATE date PK
        INTEGER sessions
        FLOAT ordered_product_sales_amount
    }
    sales_traffic_by_asin {
        DATE date
        STRING child_asin PK
        INTEGER sessions
        INTEGER units_ordered
    }
    search_terms {
        DATE date
        STRING search_term PK
        STRING clicked_asin PK
        FLOAT click_share
    }
    search_query_performance {
        DATE start_date "week, Sunday"
        STRING asin PK
        STRING search_query PK
        INTEGER asin_click_count
    }
    purchase_orders {
        STRING purchase_order_number PK
        STRING purchase_order_state
        TIMESTAMP purchase_order_date
    }
    purchase_order_items {
        STRING purchase_order_number PK
        STRING item_sequence_number PK
        INTEGER ordered_quantity_amount
        FLOAT net_cost_amount
    }
    orders ||--o{ order_items : "contains"
    orders ||--o{ order_item_financials : "amounts"
    sales_traffic_by_asin ||--o{ search_terms : "clicked_asin"
    sales_traffic_by_asin ||--o{ search_query_performance : "asin"
    purchase_orders ||--o{ purchase_order_items : "contains"
```

<a href="https://dbdiagram.io/d/[AMAZON-SP]-6b0ecf234af980b2fbdc9a29" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 13 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="warning" %}
**Nécessite l'autorisation Brand Analytics.** Pour ces rapports, l'application QUANTI: doit disposer du rôle *Brand Analytics*. Les comptes connectés avant décembre 2026 doivent être réautorisés (**Reinstall** dans les paramètres du connecteur) pour l'obtenir. Amazon peut mettre une à deux heures à l'activer après la réautorisation : un rapport refusé avec une erreur 403 dans l'intervalle est normal.
{% endhint %}

{% hint style="info" %}
**Table hebdomadaire.** Amazon ne fournit pas ce rapport par jour. Une semaine va du **dimanche au samedi** : `start_date` (la date de la ligne) est le dimanche, `end_date` le samedi. Seules les semaines terminées sont chargées, et chaque synchronisation quotidienne recharge les semaines de sa plage de dates, si bien que les corrections tardives d'Amazon sont prises en compte.

Pour comparer avec les tables quotidiennes, regroupez-les par semaine Amazon : `DATE_TRUNC(date, WEEK(SUNDAY))`. Les parts et les taux doivent être recalculés à partir des décomptes, jamais sommés. Nécessite une marque inscrite à **Amazon Brand Registry**.
{% endhint %}

### Account Financials

Une ligne par montant au niveau du compte non lié à une commande : frais de stockage FBA et autres frais de service, remboursements et ajustements, par date de comptabilisation. Les frais à l'échelle d'une région sont rattachés à une seule marketplace de la région.

Table: `account_financials`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `line_id` (clé) | STRING | Clé technique de la ligne de montant : événement, date, type de frais, boutique, motif, commande, SKU et rang |
| `event_type` | STRING | Type d'événement financier : ServiceFee ou Adjustment |
| `posted_date` | TIMESTAMP | Date et heure de comptabilisation de l'événement (frais de service : le jour de comptabilisation à minuit UTC, Amazon ne donne pas d'heure) |
| `store_name` | STRING | Boutique de l'événement telle que fournie par Amazon |
| `reason` | STRING | Motif des frais de service ou type d'ajustement (FBAInventoryReimbursement...) |
| `fee_type` | STRING | Type de frais (FBAStorageFee, Subscription...) ou type d'ajustement |
| `amazon_order_id` | STRING | Commande à laquelle se rapportent les frais de service, si elle est indiquée |
| `seller_sku` | STRING | SKU vendeur, s'il est renseigné |
| `fn_sku` | STRING | SKU du réseau de traitement, quand il est fourni |
| `asin` | STRING | Amazon Standard Identification Number, s'il est fourni |
| `description` | STRING | Description des frais ou du produit |
| `transaction_number` | STRING | Numéro de transaction Amazon de l'article ajusté |
| `currency` | STRING | Devise du montant |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `quantity` | INTEGER | Unités de l'article ajusté |
| `amount` | FLOAT | Montant signé : l'argent reçu est positif, les frais sont négatifs |

</details>

### FBA Customer Returns

Une ligne par unité retournée à un centre de distribution Amazon, avec son état et son motif, par date de retour. À l'échelle de la région : les lignes sont rattachées à une seule marketplace de la région.

Table: `fba_customer_returns`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `license_plate_number` (clé) | STRING | Identifiant de l'unité retournée au centre de distribution |
| `return_date` | TIMESTAMP | Date et heure du retour |
| `order_id` | STRING | Identifiant de commande Amazon, jointure avec order_items.amazon_order_id |
| `sku` | STRING | SKU vendeur de l'article retourné |
| `asin` | STRING | Amazon Standard Identification Number |
| `fnsku` | STRING | SKU du réseau de traitement |
| `product_name` | STRING | Nom du produit |
| `fulfillment_center_id` | STRING | Centre de traitement ayant reçu le retour |
| `detailed_disposition` | STRING | État de l'unité retournée (SELLABLE, DEFECTIVE, CUSTOMER_DAMAGED...) |
| `reason` | STRING | Motif de retour indiqué par le client |
| `status` | STRING | Statut du retour |
| `customer_comments` | STRING | Commentaire laissé par le client |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `quantity` | INTEGER | Unités retournées |

</details>

### FBA Inventory

Instantané des niveaux de stock FBA par SKU et ASIN, ajouté à chaque synchronisation : un jour peut contenir plusieurs instantanés, gardez le _quanti_loaded_at le plus récent. Avec FBA paneuropéen, chaque marketplace de l'UE renvoie le même stock mutualisé : n'additionnez pas les marketplaces.

Table: `fba_inventory`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `asin` (clé) | STRING | Amazon Standard Identification Number du produit |
| `fn_sku` (clé) | STRING | Identifiant SKU du réseau de traitement attribué par Amazon |
| `seller_sku` (clé) | STRING | SKU de l'article attribué par le vendeur |
| `condition` | STRING | État de l'article (NewItem, UsedGood, etc.) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_quantity` | INTEGER | Nombre total d'unités en expédition entrante ou dans les centres de distribution |
| `fulfillable_quantity` | INTEGER | Unités disponibles pour la préparation et l'expédition aux clients |
| `inbound_working_quantity` | INTEGER | Unités des expéditions entrantes notifiées pas encore réceptionnées |
| `inbound_shipped_quantity` | INTEGER | Unités des expéditions pour lesquelles un numéro de suivi a été fourni |
| `reserved_quantity_total` | INTEGER | Total des unités réservées et non disponibles à l'achat |

</details>

### Order Item Financials

Une ligne par montant des événements financiers des commandes (expéditions, remboursements, réclamations, rétrofacturations) : prix, taxe, frais Amazon et FBA, promotions, par date de comptabilisation.

Table: `order_item_financials`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `line_id` (clé) | STRING | Clé technique de la ligne de montant : événement, commande, article, date de comptabilisation, catégorie, type et rang |
| `event_type` | STRING | Type d'événement financier : Shipment, Refund, GuaranteeClaim, Chargeback |
| `posted_date` | TIMESTAMP | Date et heure de comptabilisation de l'événement sur le compte vendeur |
| `amazon_order_id` | STRING | Identifiant de commande défini par Amazon, jointure avec order_items.amazon_order_id |
| `seller_order_id` | STRING | Identifiant de commande défini par le vendeur |
| `order_item_id` | STRING | Identifiant de ligne de commande défini par Amazon, jointure avec order_items.order_item_id (vide pour les montants au niveau de la commande) |
| `order_adjustment_item_id` | STRING | Identifiant de la ligne remboursée ou ajustée (remboursements, réclamations, rétrofacturations) |
| `seller_sku` | STRING | SKU vendeur de l'article, joint à order_items.sku |
| `marketplace_name` | STRING | Marketplace de l'événement (Amazon.fr, Amazon.de...) |
| `quantity` | INTEGER | Unités expédiées ou remboursées sur l'article. Répété sur chaque ligne de montant de l'article : ne pas l'additionner entre les lignes |
| `amount_category` | STRING | Nature du montant : charge, charge_adjustment, fee, fee_adjustment, promotion, promotion_adjustment, tax_withheld, direct_payment, points |
| `amount_type` | STRING | Type de montant Amazon : Principal, Tax, Commission, FBAPerUnitFulfillmentFee... |
| `promotion_id` | STRING | Identifiant de la promotion, pour les lignes de promotion |
| `currency` | STRING | Devise du montant |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant signé : l'argent reçu est positif, les frais et remboursements sont négatifs |

</details>

### Order Items

Une ligne par ligne de commande, avec SKU, ASIN, prix, taxe et pays de livraison, par date d'achat.

Table: `order_items`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `order_item_id` (clé) | STRING | Identifiant de la ligne de commande défini par Amazon |
| `amazon_order_id` | STRING | Identifiant de commande défini par Amazon |
| `merchant_order_id` | STRING | Identifiant de commande défini par le vendeur |
| `purchase_date` | TIMESTAMP | Date et heure de passage de la commande |
| `last_updated_date` | TIMESTAMP | Date et heure de la dernière mise à jour de la commande |
| `order_status` | STRING | Statut actuel de la commande (Pending, Shipped, Cancelled...) |
| `fulfillment_channel` | STRING | Qui traite la commande : Amazon (FBA) ou Merchant |
| `sales_channel` | STRING | Marketplace où la commande a été passée (Amazon.fr, Amazon.de...) |
| `ship_service_level` | STRING | Niveau de service de livraison de la commande |
| `is_business_order` | BOOLEAN | True quand la commande a été passée par un client Amazon Business |
| `sku` | STRING | SKU vendeur de l'article |
| `asin` | STRING | Amazon Standard Identification Number de l'article |
| `product_name` | STRING | Nom du produit |
| `item_status` | STRING | Statut de la ligne de commande (Unshipped, Shipped, Cancelled...) |
| `currency` | STRING | Devise des montants de cette ligne |
| `promotion_ids` | STRING | Identifiants des promotions appliquées |
| `ship_country` | STRING | Code pays de l'adresse de livraison |
| `ship_state` | STRING | État ou région de l'adresse de livraison |
| `ship_postal_code` | STRING | Code postal de l'adresse de livraison |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `quantity` | INTEGER | Nombre d'unités commandées sur cette ligne |
| `item_price` | FLOAT | Prix payé pour les unités de cette ligne, TTC |
| `item_tax` | FLOAT | Taxe sur le prix de l'article (vide tant que la commande n'est pas confirmée) |
| `shipping_price` | FLOAT | Prix de livraison facturé pour cette ligne |
| `shipping_tax` | FLOAT | Taxe sur le prix de livraison |
| `gift_wrap_price` | FLOAT | Prix de l'emballage cadeau facturé pour cette ligne |
| `item_promotion_discount` | FLOAT | Remise promotionnelle appliquée au prix de l'article |
| `ship_promotion_discount` | FLOAT | Remise promotionnelle appliquée aux frais de livraison |

</details>

### Order Metrics

Métriques de ventes agrégées quotidiennes : unités vendues, nombre de commandes et chiffre d'affaires.

Table: `order_metrics`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `interval` (clé) | STRING | Intervalle de temps couvert par cette entrée de métrique (format d'intervalle ISO 8601) |
| `average_unit_price_currency_code` | STRING | Code de la devise du prix unitaire moyen |
| `total_sales_currency_code` | STRING | Code de la devise des ventes totales |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `unit_count` | INTEGER | Nombre d'unités vendues pendant l'intervalle |
| `order_item_count` | INTEGER | Nombre d'articles commandés pendant l'intervalle |
| `order_count` | INTEGER | Nombre de commandes passées pendant l'intervalle |
| `average_unit_price_amount` | FLOAT | Prix de vente moyen par unité sur l'intervalle |
| `total_sales_amount` | FLOAT | Chiffre d'affaires total des ventes sur l'intervalle |

</details>

### Orders

Liste quotidienne des commandes créées sur la marketplace Amazon du vendeur.

Table: `orders`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `amazon_order_id` (clé) | STRING | Identifiant de commande défini par Amazon |
| `purchase_date` | TIMESTAMP | Date de passage de la commande (ISO 8601) |
| `last_update_date` | TIMESTAMP | Date de la dernière mise à jour de la commande (ISO 8601) |
| `order_status` | STRING | Statut actuel de la commande (Pending, Unshipped, Shipped, Canceled, etc.) |
| `fulfillment_channel` | STRING | Source de traitement : AFN (Amazon) ou MFN (marchand) |
| `sales_channel` | STRING | Canal de vente sur lequel la commande a été passée |
| `ship_service_level` | STRING | Niveau de service de livraison choisi par l'acheteur |
| `order_total_currency_code` | STRING | Code de la devise du total de la commande (ex. USD, EUR) |
| `payment_method` | STRING | Moyen de paiement utilisé pour la commande (Other, COD, CVS) |
| `marketplace_id` | STRING | Identifiant de la marketplace Amazon où la commande a été passée |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `order_total_amount` | FLOAT | Montant total de la commande (valeur monétaire sous forme de décimal encodé en chaîne) |
| `number_of_items_shipped` | INTEGER | Nombre d'articles expédiés |
| `number_of_items_unshipped` | INTEGER | Nombre d'articles pas encore expédiés |

</details>

### Purchase Order Items

Lignes des bons de commande fournisseur : ASIN, SKU fournisseur, quantité commandée et coût unitaire.

Table: `purchase_order_items`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `purchase_order_number` (clé) | STRING | Numéro du bon de commande (clé étrangère vers la table purchase_orders) |
| `purchase_order_date` | TIMESTAMP | Date et heure de création du bon de commande parent (ISO 8601) |
| `item_sequence_number` (clé) | STRING | Numéro d'ordre de l'article dans le bon de commande |
| `amazon_product_identifier` | STRING | Amazon Standard Identification Number (ASIN) du produit |
| `vendor_product_identifier` | STRING | Identifiant produit attribué par le fournisseur (SKU ou EAN) |
| `ordered_quantity_unit_of_measure` | STRING | Unité de mesure de la quantité commandée (Cases, Eaches, etc.) |
| `ordered_quantity_unit_size` | INTEGER | Nombre d'unités individuelles par unité commandée (par ex. unités par carton) |
| `is_back_order_allowed` | BOOLEAN | Indique si l'article peut être traité en précommande (backorder) |
| `net_cost_currency_code` | STRING | Code de la devise du coût net (ex. USD, EUR) |
| `list_price_currency_code` | STRING | Code de la devise du prix catalogue |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `ordered_quantity_amount` | INTEGER | Nombre d'unités commandées par Amazon |
| `net_cost_amount` | FLOAT | Coût net unitaire convenu entre le fournisseur et Amazon |
| `list_price_amount` | FLOAT | Prix catalogue unitaire |

</details>

### Purchase Orders

Bons de commande fournisseur d'Amazon Buyer : état de la commande, moyen de paiement et identifiants des parties.

Table: `purchase_orders`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `purchase_order_number` (clé) | STRING | Numéro unique de bon de commande attribué par Amazon |
| `purchase_order_state` | STRING | État actuel du bon de commande (New, Acknowledged, Closed) |
| `purchase_order_date` | TIMESTAMP | Date et heure de création du bon de commande (ISO 8601) |
| `purchase_order_changed_date` | TIMESTAMP | Date et heure de la dernière modification du bon de commande |
| `purchase_order_state_changed_date` | TIMESTAMP | Date et heure du dernier changement d'état du bon de commande |
| `purchase_order_type` | STRING | Type de bon de commande (RegularOrder, ConsignedOrder, NewProductIntroduction, RushOrder, DropShip) |
| `payment_method` | STRING | Moyen de paiement de la commande (Invoice, Consignment, CreditCard, Prepaid) |
| `buying_party_id` | STRING | Identifiant de la partie acheteuse (Amazon) |
| `selling_party_id` | STRING | Identifiant de la partie vendeuse (vendor) |
| `ship_to_party_id` | STRING | Identifiant de la partie destinataire (centre de distribution Amazon) |
| `bill_to_party_id` | STRING | Identifiant de la partie facturée |
| `ship_window` | STRING | Fenêtre d'expédition prévue, en intervalle ISO 8601 (start--end) |
| `delivery_window` | STRING | Fenêtre de livraison prévue, en intervalle ISO 8601 (start--end) |

</details>

### Sales & Traffic by ASIN

Une ligne par jour et par ASIN enfant ayant du trafic ou des ventes : unités, ventes de produits commandés, sessions, pages vues, pourcentage de Buy Box et pourcentage d'unités par session (conversion), B2B inclus. Issu du rapport business Sales and Traffic d'Amazon. Les pourcentages sont déjà calculés par Amazon : les recalculer à partir des comptes pour regrouper des jours, ne jamais les additionner.

Table: `sales_traffic_by_asin`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour des données (jour de reporting Amazon de la marketplace). |
| `parent_asin` | STRING | Amazon Standard Identification Number du produit parent. |
| `child_asin` (clé) | STRING | Amazon Standard Identification Number du produit enfant. |
| `ordered_product_sales_currency_code` | STRING | Devise de ordered_product_sales_amount (ISO 4217). |
| `ordered_product_sales_b2b_currency_code` | STRING | Devise de ordered_product_sales_b2b_amount (ISO 4217). |
| `browser_session_percentage` | FLOAT | Pourcentage de sessions navigateur contenant au moins une page vue pour un SKU/ASIN donné, par rapport au nombre total de sessions navigateur pour l'ensemble des produits. |
| `browser_session_percentage_b2b` | FLOAT | Pourcentage de sessions navigateur contenant au moins une page vue par un client Amazon Business pour un SKU/ASIN donné, par rapport au nombre total de sessions navigateur des clients Amazon Business pour l'ensemble des produits. |
| `mobile_app_session_percentage` | FLOAT | Pourcentage de sessions d'application mobile contenant au moins une page vue pour un SKU/ASIN donné, par rapport au nombre total de sessions d'application mobile pour l'ensemble des produits. |
| `mobile_app_session_percentage_b2b` | FLOAT | Pourcentage de sessions d'application mobile contenant au moins une page vue par un client Amazon Business pour un SKU/ASIN donné, par rapport au nombre total de sessions d'application mobile des clients Amazon Business pour l'ensemble des produits. |
| `session_percentage` | FLOAT | Pourcentage de sessions contenant au moins une page vue pour un SKU/ASIN donné, par rapport au nombre total de sessions pour l'ensemble des produits. |
| `session_percentage_b2b` | FLOAT | Pourcentage de sessions contenant au moins une page vue par un client Amazon Business pour un SKU/ASIN donné, par rapport au nombre total de sessions des clients Amazon Business pour l'ensemble des produits. |
| `browser_page_views_percentage` | FLOAT | Pourcentage de vues navigateur reçues par un SKU/ASIN donné, par rapport au nombre total de pages vues mobiles pour l'ensemble des produits. |
| `browser_page_views_percentage_b2b` | FLOAT | Pourcentage de vues navigateur des clients Amazon Business reçues par un SKU/ASIN donné, par rapport au nombre total de pages vues mobiles des clients Amazon Business pour l'ensemble des produits. |
| `mobile_app_page_views_percentage` | FLOAT | Pourcentage de pages vues mobiles reçues par un SKU/ASIN donné, par rapport au nombre total de pages vues mobiles pour l'ensemble des produits. |
| `mobile_app_page_views_percentage_b2b` | FLOAT | Pourcentage de pages vues mobiles des clients Amazon Business reçues par un SKU/ASIN donné, par rapport au nombre total de pages vues mobiles des clients Amazon Business pour l'ensemble des produits. |
| `page_views_percentage` | FLOAT | Pourcentage de pages vues reçues par un SKU/ASIN donné, par rapport au nombre total de pages vues pour l'ensemble des produits. |
| `page_views_percentage_b2b` | FLOAT | Pourcentage de pages vues des clients Amazon Business reçues par un SKU/ASIN donné, par rapport au nombre total de pages vues des clients Amazon Business pour l'ensemble des produits. |
| `buy_box_percentage` | FLOAT | Pourcentage de pages vues où la buy box (le lien d'ajout au panier) est apparue sur la page pour permettre aux clients d'ajouter votre produit à leur panier. |
| `buy_box_percentage_b2b` | FLOAT | Pourcentage de pages vues des clients Amazon Business où la buy box (le lien d'ajout au panier) est apparue sur la page pour permettre aux clients d'ajouter votre produit à leur panier. |
| `unit_session_percentage` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'unités ont été achetées par rapport au nombre de personnes ayant consulté les produits, calculée en divisant unitsOrdered par les sessions. |
| `unit_session_percentage_b2b` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'unités ont été achetées par les clients Amazon Business par rapport au nombre de clients Amazon Business ayant consulté les produits, calculée en divisant unitsOrderedB2B par les sessions. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `units_ordered` | INTEGER | Nombre d'unités commandées. |
| `units_ordered_b2b` | INTEGER | Nombre d'unités commandées par les clients Amazon Business. |
| `ordered_product_sales_amount` | FLOAT | Montant des ventes de produits commandés, calculé en multipliant le prix des produits par le nombre d'unités vendues sur la période sélectionnée. |
| `ordered_product_sales_b2b_amount` | FLOAT | Montant des ventes de produits commandés par les clients Amazon Business, calculé en multipliant le prix des produits par le nombre d'unités vendues sur la période sélectionnée. |
| `total_order_items` | INTEGER | Nombre d'articles commandés sur la période sélectionnée. |
| `total_order_items_b2b` | INTEGER | Nombre d'articles commandés par les clients Amazon Business sur la période sélectionnée. |
| `browser_sessions` | INTEGER | Les sessions navigateur sont les visites de vos pages Amazon.com dans le navigateur par tout utilisateur. |
| `browser_sessions_b2b` | INTEGER | Les sessions B2B navigateur sont les visites de vos pages Amazon.com dans le navigateur par un client Amazon Business. |
| `mobile_app_sessions` | INTEGER | Les sessions de l'application mobile sont les visites des pages de votre application mobile Amazon.com par un utilisateur. |
| `mobile_app_sessions_b2b` | INTEGER | Les sessions B2B de l'application mobile sont les visites des pages de votre application mobile Amazon.com par un client Amazon Business. |
| `sessions` | INTEGER | Les sessions sont les visites de vos pages Amazon.com, par application mobile ou navigateur, par n'importe quel utilisateur. |
| `sessions_b2b` | INTEGER | Les sessions B2B sont les visites de vos pages Amazon.com par des clients Amazon Business via l'application mobile ou le navigateur. |
| `browser_page_views` | INTEGER | Les pages vues navigateur correspondent au nombre de fois où un utilisateur, quel qu'il soit, a consulté vos pages Amazon.com dans le navigateur sur la période sélectionnée. |
| `browser_page_views_b2b` | INTEGER | Les pages vues navigateur correspondent au nombre de fois où un client Amazon Business a consulté vos pages Amazon.com dans le navigateur sur la période sélectionnée. |
| `mobile_app_page_views` | INTEGER | Les pages vues de l'application mobile correspondent au nombre de fois où un utilisateur a consulté les pages de votre application mobile Amazon.com sur la période sélectionnée. |
| `mobile_app_page_views_b2b` | INTEGER | Les pages vues B2B de l'application mobile correspondent au nombre de fois où un client Amazon Business a consulté les pages de votre application mobile Amazon.com sur la période sélectionnée. |
| `page_views` | INTEGER | Les pages vues correspondent au nombre de fois où un utilisateur a visité vos pages Amazon.com via un navigateur ou l'application mobile sur la période choisie. |
| `page_views_b2b` | INTEGER | Les pages vues B2B correspondent au nombre de fois où un client Amazon Business a consulté vos pages Amazon.com via le navigateur ou l'application mobile sur la période sélectionnée. |

</details>

### Sales & Traffic by Date

Une ligne par jour pour tout le catalogue de la marketplace : ventes (unités, ventes de produits commandés, remboursements, B2B) et trafic (sessions, pages vues, pourcentage de Buy Box, conversion). Issu du rapport business Sales and Traffic d'Amazon. Les pourcentages et moyennes sont déjà calculés par Amazon : les recalculer à partir des comptes pour regrouper des jours, ne jamais les additionner.

Table: `sales_traffic_by_date`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour des données (jour de reporting Amazon de la marketplace). |
| `ordered_product_sales_currency_code` | STRING | Devise de ordered_product_sales_amount (ISO 4217). |
| `ordered_product_sales_b2b_currency_code` | STRING | Devise de ordered_product_sales_b2b_amount (ISO 4217). |
| `average_sales_per_order_item_amount` | FLOAT | Ventes moyennes de produits commandés, calculées en divisant orderedProductSales par totalOrderItems sur la période sélectionnée. |
| `average_sales_per_order_item_currency_code` | STRING | Devise de average_sales_per_order_item_amount (ISO 4217). |
| `average_sales_per_order_item_b2b_amount` | FLOAT | Ventes moyennes de produits commandés par les clients Amazon Business, calculées en divisant orderedProductSalesB2B par totalOrderItemsB2B sur la période sélectionnée. |
| `average_sales_per_order_item_b2b_currency_code` | STRING | Devise de average_sales_per_order_item_b2b_amount (ISO 4217). |
| `average_units_per_order_item` | FLOAT | Nombre moyen d'unités par article commandé sur la période sélectionnée. |
| `average_units_per_order_item_b2b` | FLOAT | Nombre moyen d'unités par article commandé par les clients Amazon Business sur la période sélectionnée. |
| `average_selling_price_amount` | FLOAT | Prix moyen des unités vendues sur la période sélectionnée, calculé en divisant orderedProductSales par unitsOrdered sur la période sélectionnée. |
| `average_selling_price_currency_code` | STRING | Devise de average_selling_price_amount (ISO 4217). |
| `average_selling_price_b2b_amount` | FLOAT | Prix moyen des unités vendues aux clients Amazon Business, calculé en divisant orderedProductSalesB2B par unitsOrderedB2B sur la période sélectionnée. |
| `average_selling_price_b2b_currency_code` | STRING | Devise de average_selling_price_b2b_amount (ISO 4217). |
| `refund_rate` | FLOAT | Métrique de conversion en pourcentage indiquant combien de commandes ont été remboursées par le vendeur, calculée en divisant unitsOrdered par unitsRefunded sur la période sélectionnée. |
| `claims_amount_currency_code` | STRING | Devise de claims_amount_amount (ISO 4217). |
| `shipped_product_sales_currency_code` | STRING | Devise de shipped_product_sales_amount (ISO 4217). |
| `buy_box_percentage` | FLOAT | Pourcentage de pages vues où la buy box (le lien d'ajout au panier) est apparue sur la page pour permettre aux clients d'ajouter votre produit à leur panier. |
| `buy_box_percentage_b2b` | FLOAT | Pourcentage de pages vues des clients Amazon Business où la buy box (le lien d'ajout au panier) est apparue sur la page pour permettre aux clients d'ajouter votre produit à leur panier. |
| `order_item_session_percentage` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'articles commandés ont été générés par rapport au nombre de personnes ayant consulté les produits. |
| `order_item_session_percentage_b2b` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'articles commandés ont été générés par les clients Amazon Business par rapport au nombre de clients Amazon Business ayant consulté les produits. |
| `unit_session_percentage` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'unités ont été achetées par rapport au nombre de personnes ayant consulté les produits. |
| `unit_session_percentage_b2b` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'unités ont été achetées par les clients Amazon Business par rapport au nombre de clients Amazon Business ayant consulté les produits. |
| `average_offer_count` | INTEGER | Nombre moyen d'offres mises en vente sur la période sélectionnée. |
| `average_parent_items` | INTEGER | Nombre moyen d'articles parents mis en vente sur la période sélectionnée. |
| `received_negative_feedback_rate` | FLOAT | Le taux d'avis négatifs est le nombre de commandes ayant reçu un avis négatif divisé par le nombre de commandes sur la période sélectionnée. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `ordered_product_sales_amount` | FLOAT | Montant des ventes de produits commandés, calculé en multipliant le prix des produits par le nombre d'unités vendues sur la période sélectionnée. |
| `ordered_product_sales_b2b_amount` | FLOAT | Montant des ventes de produits commandés par les clients Amazon Business, calculé en multipliant le prix des produits par le nombre d'unités vendues sur la période sélectionnée. |
| `units_ordered` | INTEGER | Nombre d'unités commandées sur la période sélectionnée. |
| `units_ordered_b2b` | INTEGER | Nombre d'unités commandées par les clients Amazon Business sur la période sélectionnée. |
| `total_order_items` | INTEGER | Nombre d'articles commandés sur la période sélectionnée. |
| `total_order_items_b2b` | INTEGER | Nombre d'articles commandés par les clients Amazon Business sur la période sélectionnée. |
| `units_refunded` | INTEGER | Nombre d'unités remboursées sur la période sélectionnée. |
| `claims_granted` | INTEGER | Nombre de réclamations au titre de la garantie A à Z accordées. |
| `claims_amount` | FLOAT | Montant des réclamations au titre de la garantie A-à-z déposées. |
| `shipped_product_sales_amount` | FLOAT | Montant des ventes de produits commandés expédiés sur la période sélectionnée. |
| `units_shipped` | INTEGER | Nombre d'unités expédiées sur la période sélectionnée. |
| `orders_shipped` | INTEGER | Nombre de commandes expédiées sur la période sélectionnée. |
| `browser_page_views` | INTEGER | Les pages vues navigateur correspondent au nombre de fois où un utilisateur, quel qu'il soit, a consulté vos pages Amazon.com dans le navigateur sur la période sélectionnée. |
| `browser_page_views_b2b` | INTEGER | Les pages vues B2B navigateur correspondent au nombre de fois où un client Amazon Business a consulté vos pages Amazon.com dans le navigateur sur la période sélectionnée. |
| `mobile_app_page_views` | INTEGER | Les pages vues de l'application mobile correspondent au nombre de fois où un utilisateur a consulté les pages de votre application mobile Amazon.com sur la période sélectionnée. |
| `mobile_app_page_views_b2b` | INTEGER | Les pages vues B2B de l'application mobile correspondent au nombre de fois où un client Amazon Business a consulté les pages de votre application mobile Amazon.com sur la période sélectionnée. |
| `page_views` | INTEGER | Les pages vues correspondent au nombre de fois où un utilisateur a visité vos pages Amazon.com via un navigateur ou l'application mobile sur la période choisie. |
| `page_views_b2b` | INTEGER | Les pages vues B2B correspondent au nombre de fois où un client Amazon Business a consulté vos pages Amazon.com via le navigateur ou l'application mobile sur la période sélectionnée. |
| `browser_sessions` | INTEGER | Les sessions navigateur sont les visites de vos pages Amazon.com dans le navigateur par tout utilisateur. |
| `browser_sessions_b2b` | INTEGER | Les sessions B2B navigateur sont les visites de vos pages Amazon.com dans le navigateur par un client Amazon Business. |
| `mobile_app_sessions` | INTEGER | Les sessions de l'application mobile sont les visites des pages de votre application mobile Amazon.com par un utilisateur. |
| `mobile_app_sessions_b2b` | INTEGER | Les sessions B2B de l'application mobile sont les visites des pages de votre application mobile Amazon.com par un client Amazon Business. |
| `sessions` | INTEGER | Les sessions sont les visites de vos pages Amazon.com, par navigateur ou application mobile, par n'importe quel utilisateur. |
| `sessions_b2b` | INTEGER | Les sessions B2B sont les visites de vos pages Amazon.com via le navigateur ou l'application mobile par un client Amazon Business. |
| `feedback_received` | INTEGER | Nombre d'avis clients reçus sur la période sélectionnée. |
| `negative_feedback_received` | INTEGER | Nombre d'avis clients négatifs reçus sur la période sélectionnée. |

</details>

### Search Query Performance (weekly)

Table HEBDOMADAIRE : Amazon ne fournit pas ce rapport par jour. Une ligne par ASIN et requête de recherche pour chaque semaine du dimanche au samedi : volume de recherche, puis impressions, clics, ajouts au panier et achats de l'ASIN rapportés à l'ensemble de la requête (nombres, parts, taux, prix médians). La date de la ligne (_quanti_date) est le dimanche qui ouvre la semaine (start_date), end_date en est le samedi. Seules les semaines terminées sont chargées ; chaque synchronisation quotidienne recharge les semaines de sa plage de dates (suppression puis réinsertion), ce qui récupère les corrections tardives d'Amazon. Pour comparer avec les tables quotidiennes, les regrouper par semaine Amazon : DATE_TRUNC(date, WEEK(SUNDAY)). Les parts et les taux doivent être recalculés à partir des nombres, jamais additionnés. Nécessite le rôle Brand Analytics et une marque inscrite à Amazon Brand Registry.

Table: `search_query_performance`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `start_date` | DATE | Date de début des données pour l'ASIN que vous indiquez. |
| `end_date` | DATE | Date de fin des données pour l'ASIN que vous indiquez. |
| `asin` (clé) | STRING | Liste d'ASIN séparés par des espaces pour lesquels vous pouvez demander le rapport. |
| `search_query` (clé) | STRING | Requête de recherche d'un client acheteur, pertinente pour votre catalogue de marque. |
| `search_query_score` | INTEGER | Rang d'une requête de recherche par rapport aux autres requêtes pour l'ASIN. |
| `asin_impression_share` | FLOAT | Part des impressions pour l'ASIN par rapport au nombre total d'impressions pour la requête. |
| `total_click_rate` | FLOAT | Pour une requête de recherche, nombre de clics divisé par le volume de la requête. |
| `asin_click_share` | FLOAT | Part des clics pour l'ASIN courant par rapport au nombre total de clics pour la requête. |
| `total_median_click_price_amount` | FLOAT | Représente un montant dans une devise donnée. |
| `total_median_click_price_currency_code` | STRING | Devise de total_median_click_price_amount (ISO 4217). |
| `asin_median_click_price_amount` | FLOAT | Représente un montant dans une devise donnée. |
| `asin_median_click_price_currency_code` | STRING | Devise de asin_median_click_price_amount (ISO 4217). |
| `total_cart_add_rate` | FLOAT | Pour une requête de recherche, nombre d'ajouts au panier sur l'ensemble des ASIN divisé par le volume de la requête. |
| `asin_cart_add_share` | FLOAT | Part des ajouts au panier pour l'ASIN par rapport au nombre total d'ajouts au panier pour la requête. |
| `total_median_cart_add_price_amount` | FLOAT | Représente un montant dans une devise donnée. |
| `total_median_cart_add_price_currency_code` | STRING | Devise de total_median_cart_add_price_amount (ISO 4217). |
| `asin_median_cart_add_price_amount` | FLOAT | Représente un montant dans une devise donnée. |
| `asin_median_cart_add_price_currency_code` | STRING | Devise de asin_median_cart_add_price_amount (ISO 4217). |
| `total_purchase_rate` | FLOAT | Pour une requête de recherche, nombre d'achats divisé par le volume de la requête. |
| `asin_purchase_share` | FLOAT | Part des achats pour l'ASIN par rapport au nombre total d'achats pour la requête. |
| `total_median_purchase_price_amount` | FLOAT | Représente un montant dans une devise donnée. |
| `total_median_purchase_price_currency_code` | STRING | Devise de total_median_purchase_price_amount (ISO 4217). |
| `asin_median_purchase_price_amount` | FLOAT | Représente un montant dans une devise donnée. |
| `asin_median_purchase_price_currency_code` | STRING | Devise de asin_median_purchase_price_amount (ISO 4217). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `search_query_volume` | INTEGER | Nombre de fois où des clients recherchent une requête sur une période donnée. |
| `total_query_impression_count` | INTEGER | Nombre total d'impressions provenant de la page de résultats de recherche pour tous les ASIN avec la requête courante. |
| `asin_impression_count` | INTEGER | Nombre total d'impressions provenant de la page de résultats de recherche pour l'ASIN courant avec la requête courante. |
| `total_click_count` | INTEGER | Pour une requête de recherche, nombre de clics sur des ASIN provenant de la page de résultats de recherche, tous ASIN confondus. |
| `asin_click_count` | INTEGER | Pour une requête de recherche, nombre de clics pour l'ASIN courant. |
| `total_same_day_shipping_click_count` | INTEGER | Nombre de fois où des clients cliquent sur un ASIN avec le message de livraison le jour même depuis la page de résultats de recherche pour la requête donnée. |
| `total_one_day_shipping_click_count` | INTEGER | Nombre de fois où des clients cliquent sur un ASIN avec le message de livraison en un jour depuis la page de résultats de recherche pour la requête donnée. |
| `total_two_day_shipping_click_count` | INTEGER | Nombre de fois où des clients cliquent sur un ASIN avec le message de livraison en deux jours depuis la page de résultats de recherche pour la requête donnée. |
| `total_cart_add_count` | INTEGER | Pour une requête de recherche, nombre d'ajouts au panier provenant de la page de résultats de recherche, tous ASIN confondus. |
| `asin_cart_add_count` | INTEGER | Pour une requête de recherche, nombre d'ajouts au panier de l'ASIN provenant de la page de résultats de recherche. |
| `total_same_day_shipping_cart_add_count` | INTEGER | Nombre de fois où des clients ajoutent au panier un ASIN avec le message de livraison le jour même depuis la page de résultats de recherche pour la requête donnée. |
| `total_one_day_shipping_cart_add_count` | INTEGER | Nombre de fois où des clients ajoutent au panier un ASIN avec le message de livraison en un jour depuis la page de résultats de recherche pour la requête donnée. |
| `total_two_day_shipping_cart_add_count` | INTEGER | Nombre de fois où des clients ajoutent au panier un ASIN avec le message de livraison en deux jours depuis la page de résultats de recherche pour la requête donnée. |
| `total_purchase_count` | INTEGER | Pour une requête de recherche, nombre d'achats provenant du résultat de recherche, tous ASIN confondus. |
| `asin_purchase_count` | INTEGER | Pour une requête de recherche, nombre d'achats pour l'ASIN courant. |
| `total_same_day_shipping_purchase_count` | INTEGER | Nombre de fois où des clients achètent un ASIN avec le message de livraison le jour même depuis la page de résultats de recherche pour la requête donnée. |
| `total_one_day_shipping_purchase_count` | INTEGER | Nombre de fois où des clients achètent un ASIN avec un message de livraison en un jour depuis la page de résultats de recherche pour la requête donnée. |
| `total_two_day_shipping_purchase_count` | INTEGER | Nombre de fois où des clients achètent un ASIN avec un message de livraison en deux jours depuis la page de résultats de recherche pour la requête donnée. |

</details>

### Search Terms

Une ligne par jour, rayon, terme de recherche et ASIN cliqué, conservée seulement quand l'ASIN cliqué appartient au vendeur (ASIN enfant ou parent avec du trafic ou des ventes ce jour-là). Rapport Search Terms de Brand Analytics d'Amazon : rang de fréquence de recherche, part de clics et part de conversions parmi les 3 produits les plus cliqués de chaque terme de recherche. Parts et rangs uniquement, sans volumes absolus : les jours ne peuvent pas être additionnés en semaine. Nécessite le rôle Brand Analytics et une marque inscrite à Amazon Brand Registry.

Table: `search_terms`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour des données (jour de reporting Amazon de la marketplace). |
| `department_name` (clé) | STRING | Nom du département de recherche Amazon dans lequel le searchTerm a été recherché. |
| `search_term` (clé) | STRING | Terme utilisé par le client pour rechercher des produits. |
| `search_frequency_rank` | INTEGER | Classement relatif du searchTerm au sein d'un departmentName selon la fréquence des recherches sur le reportPeriod indiqué. |
| `clicked_asin` (clé) | STRING | Amazon Standard Identification Number d'un produit sur lequel le client a cliqué après avoir utilisé le searchTerm dans un departmentName. |
| `click_share_rank` | INTEGER | Classement relatif du clickedAsin selon clickShare. |
| `click_share` | FLOAT | Part des clics reçus par le produit par rapport au total des clics pour le searchTerm dans le departmentName sur le reportPeriod indiqué. |
| `conversion_share` | FLOAT | Part des conversions obtenues par le produit par rapport au total des conversions issues du departmentName et du searchTerm sur le reportPeriod correspondant. |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire, mensuelle |
| **Heure de synchronisation** | 5 h 00 | - |
| **Fenêtre de rattrapage** | 7 jours | 1, 3, 5, 7, 14, 30 jours |
| **Chargement de l'historique** | Jusqu'à 2 ans | 3, 6, 12, 24 mois ou dates personnalisées |

***

## Notes

* Les rapports Seller et Vendor sont exclusifs : les rapports proposés dépendent du type de compte choisi lors de la configuration.
* Les tables fondées sur des rapports (lignes de commande, retours clients FBA, ventes et trafic, Brand Analytics) passent par le quota de rapports d'Amazon, d'environ un nouveau rapport par minute : une synchronisation portant sur de nombreuses marketplaces et de nombreux jours peut prendre plus d'une heure.
* Search Query Performance est la seule table hebdomadaire ; toutes les autres tables ont un jeu de lignes par jour.
