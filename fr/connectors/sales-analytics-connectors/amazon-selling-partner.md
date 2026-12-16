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

## Rapports disponibles

### Orders (Seller)

Une ligne par commande Amazon.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `amazon_order_id` | STRING | Identifiant de commande défini par Amazon (clé primaire) |
| `purchase_date` | TIMESTAMP | Date à laquelle la commande a été passée |
| `last_update_date` | TIMESTAMP | Date de dernière mise à jour de la commande |
| `order_status` | STRING | Statut actuel de la commande (Pending, Unshipped, Shipped, Canceled…) |
| `fulfillment_channel` | STRING | Origine de l'expédition : AFN (Amazon) ou MFN (Merchant) |
| `sales_channel` | STRING | Canal de vente sur lequel la commande a été passée |
| `ship_service_level` | STRING | Niveau de service de livraison choisi par l'acheteur |
| `order_total_currency_code` | STRING | Code de devise du total de la commande |
| `payment_method` | STRING | Moyen de paiement utilisé pour la commande (Other, COD, CVS) |
| `marketplace_id` | STRING | Identifiant de la marketplace Amazon sur laquelle la commande a été passée |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `order_total_amount` | FLOAT | Montant total de la commande |
| `number_of_items_shipped` | INTEGER | Nombre d'articles expédiés |
| `number_of_items_unshipped` | INTEGER | Nombre d'articles pas encore expédiés |

### Order Items (Seller)

Une ligne par ligne de commande, avec SKU, ASIN, prix, taxe et pays de livraison, par date d'achat.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `order_item_id` | STRING | Identifiant de la ligne de commande défini par Amazon (clé primaire) |
| `amazon_order_id` | STRING | Identifiant de commande défini par Amazon |
| `merchant_order_id` | STRING | Identifiant de commande défini par le vendeur |
| `purchase_date` | TIMESTAMP | Date et heure auxquelles la commande a été passée |
| `last_updated_date` | TIMESTAMP | Date et heure de dernière mise à jour de la commande |
| `order_status` | STRING | Statut actuel de la commande (Pending, Shipped, Cancelled...) |
| `fulfillment_channel` | STRING | Qui expédie la commande : Amazon (FBA) ou Merchant |
| `sales_channel` | STRING | Marketplace sur laquelle la commande a été passée (Amazon.fr, Amazon.de...) |
| `ship_service_level` | STRING | Niveau de service de livraison de la commande |
| `is_business_order` | BOOLEAN | True lorsque la commande a été passée par un client Amazon Business |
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
| `item_price` | FLOAT | Prix payé pour les unités de cette ligne, taxes comprises |
| `item_tax` | FLOAT | Taxe sur le prix de l'article (vide tant que la commande n'est pas confirmée) |
| `shipping_price` | FLOAT | Frais de livraison facturés pour cette ligne |
| `shipping_tax` | FLOAT | Taxe sur les frais de livraison |
| `gift_wrap_price` | FLOAT | Prix de l'emballage cadeau facturé pour cette ligne |
| `item_promotion_discount` | FLOAT | Remise promotionnelle appliquée au prix de l'article |
| `ship_promotion_discount` | FLOAT | Remise promotionnelle appliquée aux frais de livraison |

### Order Metrics (Seller)

Chiffres de ventes agrégés par intervalle de temps.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `interval` | STRING | Intervalle de temps couvert par l'entrée, au format ISO 8601 (clé primaire) |
| `average_unit_price_currency_code` | STRING | Code de devise du prix unitaire moyen |
| `total_sales_currency_code` | STRING | Code de devise du total des ventes |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `unit_count` | INTEGER | Nombre d'unités vendues pendant l'intervalle |
| `order_item_count` | INTEGER | Nombre d'articles de commande passés pendant l'intervalle |
| `order_count` | INTEGER | Nombre de commandes passées pendant l'intervalle |
| `average_unit_price_amount` | FLOAT | Prix de vente moyen par unité pendant l'intervalle |
| `total_sales_amount` | FLOAT | Revenu total des ventes pendant l'intervalle |

### Order Item Financials (Seller)

Une ligne par montant des événements financiers de commande (expéditions, remboursements, réclamations, rétrofacturations) : prix, taxe, frais Amazon et FBA, promotions, par date de comptabilisation. Les montants sont signés : l'argent reçu est positif, les frais et les remboursements sont négatifs.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `line_id` | STRING | Clé technique de la ligne de montant : événement, commande, article, date de comptabilisation, catégorie, type et rang (clé primaire) |
| `event_type` | STRING | Type d'événement financier : Shipment, Refund, GuaranteeClaim, Chargeback |
| `posted_date` | TIMESTAMP | Date et heure auxquelles l'événement a été comptabilisé sur le compte vendeur |
| `amazon_order_id` | STRING | Identifiant de commande défini par Amazon, se joint à order_items.amazon_order_id |
| `seller_order_id` | STRING | Identifiant de commande défini par le vendeur |
| `order_item_id` | STRING | Identifiant de la ligne de commande défini par Amazon, se joint à order_items.order_item_id (vide pour les montants au niveau de la commande) |
| `order_adjustment_item_id` | STRING | Identifiant de la ligne remboursée ou ajustée (remboursements, réclamations, rétrofacturations) |
| `seller_sku` | STRING | SKU vendeur de l'article, se joint à order_items.sku |
| `marketplace_name` | STRING | Marketplace de l'événement (Amazon.fr, Amazon.de...) |
| `quantity` | INTEGER | Unités expédiées ou remboursées sur l'article. Répétée sur chaque ligne de montant de l'article : ne la sommez pas entre les lignes |
| `amount_category` | STRING | Nature du montant : charge, charge_adjustment, fee, fee_adjustment, promotion, promotion_adjustment, tax_withheld, direct_payment, points |
| `amount_type` | STRING | Type de montant Amazon : Principal, Tax, Commission, FBAPerUnitFulfillmentFee... |
| `promotion_id` | STRING | Identifiant de la promotion, pour les lignes de promotion |
| `currency` | STRING | Devise du montant |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant signé : l'argent reçu est positif, les frais et les remboursements sont négatifs |

### Account Financials (Seller)

Une ligne par montant au niveau du compte, non rattaché à une commande (frais de stockage FBA et autres frais de service, remboursements, ajustements), par date de comptabilisation. Les frais portant sur toute une région sont rattachés à une seule marketplace de la région.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `line_id` | STRING | Clé technique de la ligne de montant : événement, date, type de frais, boutique, motif, commande, SKU et rang (clé primaire) |
| `event_type` | STRING | Type d'événement financier : ServiceFee ou Adjustment |
| `posted_date` | TIMESTAMP | Date et heure auxquelles l'événement a été comptabilisé (frais de service : le jour de comptabilisation à minuit UTC, Amazon ne donne pas d'heure) |
| `store_name` | STRING | Boutique de l'événement, telle que donnée par Amazon |
| `reason` | STRING | Motif des frais de service ou type d'ajustement (FBAInventoryReimbursement...) |
| `fee_type` | STRING | Type de frais (FBAStorageFee, Subscription...) ou type d'ajustement |
| `amazon_order_id` | STRING | Commande à laquelle les frais de service se rapportent, lorsqu'elle est fournie |
| `seller_sku` | STRING | SKU vendeur, lorsqu'il est fourni |
| `fn_sku` | STRING | SKU du réseau de distribution (fulfillment network), lorsqu'il est fourni |
| `asin` | STRING | Amazon Standard Identification Number, lorsqu'il est fourni |
| `description` | STRING | Description des frais ou description du produit |
| `transaction_number` | STRING | Numéro de transaction Amazon de l'article ajusté |
| `currency` | STRING | Devise du montant |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `quantity` | INTEGER | Unités de l'article ajusté |
| `amount` | FLOAT | Montant signé : l'argent reçu est positif, les frais sont négatifs |

### FBA Inventory (Seller)

Stock actuel détenu dans les centres de distribution Amazon, une ligne par produit.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `asin` | STRING | Amazon Standard Identification Number du produit (clé primaire) |
| `fn_sku` | STRING | SKU du réseau de distribution (fulfillment network) attribué par Amazon (clé primaire) |
| `seller_sku` | STRING | SKU de l'article attribué par le vendeur (clé primaire) |
| `condition` | STRING | État de l'article (NewItem, UsedGood…) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_quantity` | INTEGER | Total des unités en cours d'acheminement ou dans les centres de distribution |
| `fulfillable_quantity` | INTEGER | Unités disponibles pour le prélèvement et l'expédition aux clients |
| `inbound_working_quantity` | INTEGER | Unités dans des expéditions entrantes notifiées et pas encore reçues |
| `inbound_shipped_quantity` | INTEGER | Unités dans des expéditions disposant d'un numéro de suivi |
| `reserved_quantity_total` | INTEGER | Unités réservées et non disponibles à l'achat |

### FBA Customer Returns (Seller)

Une ligne par unité retournée dans un centre de distribution Amazon, avec son état et son motif, par date de retour. Portée régionale : les lignes sont rattachées à une seule marketplace de la région.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `license_plate_number` | STRING | Identifiant de l'unité retournée au centre de distribution (clé primaire) |
| `return_date` | TIMESTAMP | Date et heure du retour |
| `order_id` | STRING | Identifiant de commande Amazon, se joint à order_items.amazon_order_id |
| `sku` | STRING | SKU vendeur de l'article retourné |
| `asin` | STRING | Amazon Standard Identification Number |
| `fnsku` | STRING | SKU du réseau de distribution (fulfillment network) |
| `product_name` | STRING | Nom du produit |
| `fulfillment_center_id` | STRING | Centre de distribution qui a reçu le retour |
| `detailed_disposition` | STRING | État de l'unité retournée (SELLABLE, DEFECTIVE, CUSTOMER_DAMAGED...) |
| `reason` | STRING | Motif du retour donné par le client |
| `status` | STRING | Statut du retour |
| `customer_comments` | STRING | Commentaire laissé par le client |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `quantity` | INTEGER | Unités retournées |

{% hint style="warning" %}
**Nécessite l'autorisation Brand Analytics.** Pour ces rapports, l'application QUANTI: doit disposer du rôle *Brand Analytics*. Les comptes connectés avant décembre 2026 doivent être réautorisés (**Reinstall** dans les paramètres du connecteur) pour l'obtenir. Amazon peut mettre une à deux heures à l'activer après la réautorisation : un rapport refusé avec une erreur 403 dans l'intervalle est normal.
{% endhint %}

### Sales & Traffic by Date (Seller)

Une ligne par jour pour l'ensemble du catalogue de la marketplace : ventes (unités, ventes de produits commandés, remboursements, B2B) et trafic (sessions, pages vues, pourcentage de buy box, conversion). Source : le rapport d'activité Sales and Traffic d'Amazon.

Les pourcentages et les moyennes sont calculés par Amazon pour la journée : recalculez-les à partir des décomptes lorsque vous regroupez plusieurs jours, ne les sommez jamais.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour des données (journée de reporting Amazon de la marketplace). (clé primaire) |
| `ordered_product_sales_currency_code` | STRING | Devise de ordered_product_sales_amount (ISO 4217). |
| `ordered_product_sales_b2b_currency_code` | STRING | Devise de ordered_product_sales_b2b_amount (ISO 4217). |
| `average_sales_per_order_item_amount` | FLOAT | Moyenne des ventes de produits commandés, calculée en divisant orderedProductSales par totalOrderItems pour la période sélectionnée. |
| `average_sales_per_order_item_currency_code` | STRING | Devise de average_sales_per_order_item_amount (ISO 4217). |
| `average_sales_per_order_item_b2b_amount` | FLOAT | Moyenne des ventes de produits commandés auprès des clients Amazon Business, calculée en divisant orderedProductSalesB2B par totalOrderItemsB2B pour la période sélectionnée. |
| `average_sales_per_order_item_b2b_currency_code` | STRING | Devise de average_sales_per_order_item_b2b_amount (ISO 4217). |
| `average_units_per_order_item` | FLOAT | Nombre moyen d'unités dans chaque article de commande pour la période sélectionnée. |
| `average_units_per_order_item_b2b` | FLOAT | Nombre moyen d'unités dans chaque article de commande commandé par les clients Amazon Business pour la période sélectionnée. |
| `average_selling_price_amount` | FLOAT | Prix moyen des unités vendues sur la période sélectionnée, calculé en divisant orderedProductSales par unitsOrdered pour la période sélectionnée. |
| `average_selling_price_currency_code` | STRING | Devise de average_selling_price_amount (ISO 4217). |
| `average_selling_price_b2b_amount` | FLOAT | Prix moyen des unités vendues aux clients Amazon Business, calculé en divisant orderedProductSalesB2B par unitsOrderedB2B pour la période sélectionnée. |
| `average_selling_price_b2b_currency_code` | STRING | Devise de average_selling_price_b2b_amount (ISO 4217). |
| `refund_rate` | FLOAT | Métrique de conversion en pourcentage indiquant combien de commandes ont été remboursées par le vendeur, calculée en divisant unitsOrdered par unitsRefunded sur la période sélectionnée. |
| `claims_amount_currency_code` | STRING | Devise de claims_amount_amount (ISO 4217). |
| `shipped_product_sales_currency_code` | STRING | Devise de shipped_product_sales_amount (ISO 4217). |
| `buy_box_percentage` | FLOAT | Pourcentage de pages vues sur lesquelles la buy box (le lien d'ajout au panier) est apparue sur la page pour que les clients ajoutent votre produit à leur panier. |
| `buy_box_percentage_b2b` | FLOAT | Pourcentage de pages vues par les clients Amazon Business sur lesquelles la buy box (le lien d'ajout au panier) est apparue sur la page pour que les clients ajoutent votre produit à leur panier. |
| `order_item_session_percentage` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'articles de commande ont été générés par rapport au nombre de personnes qui ont consulté les produits. |
| `order_item_session_percentage_b2b` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'articles de commande ont été générés par les clients Amazon Business par rapport au nombre de clients Amazon Business qui ont consulté les produits. |
| `unit_session_percentage` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'unités ont été achetées par rapport au nombre de personnes qui ont consulté les produits. |
| `unit_session_percentage_b2b` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'unités ont été achetées par les clients Amazon Business par rapport au nombre de clients Amazon Business qui ont consulté les produits. |
| `average_offer_count` | INTEGER | Nombre moyen d'offres mises en vente sur la période sélectionnée. |
| `average_parent_items` | INTEGER | Nombre moyen d'articles parents mis en vente sur la période sélectionnée. |
| `received_negative_feedback_rate` | FLOAT | Le taux d'évaluations négatives est le nombre de commandes ayant reçu une évaluation négative divisé par le nombre de commandes sur la période sélectionnée. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `ordered_product_sales_amount` | FLOAT | Montant des ventes de produits commandés, calculé en multipliant le prix des produits par le nombre d'unités vendues pour la période sélectionnée. |
| `ordered_product_sales_b2b_amount` | FLOAT | Montant des ventes de produits commandés auprès des clients Amazon Business, calculé en multipliant le prix des produits par le nombre d'unités vendues pour la période sélectionnée. |
| `units_ordered` | INTEGER | Nombre d'unités commandées pour la période sélectionnée. |
| `units_ordered_b2b` | INTEGER | Nombre d'unités commandées par les clients Amazon Business pour la période sélectionnée. |
| `total_order_items` | INTEGER | Nombre d'articles commandés pour la période sélectionnée. |
| `total_order_items_b2b` | INTEGER | Nombre d'articles commandés par les clients Amazon Business pour la période sélectionnée. |
| `units_refunded` | INTEGER | Nombre d'unités remboursées sur la période sélectionnée. |
| `claims_granted` | INTEGER | Nombre de réclamations au titre de la garantie A-to-z accordées. |
| `claims_amount` | FLOAT | Montant des réclamations déposées au titre de la garantie A-to-z. |
| `shipped_product_sales_amount` | FLOAT | Montant des ventes de produits commandés expédiés pour la période sélectionnée. |
| `units_shipped` | INTEGER | Nombre d'unités expédiées sur la période sélectionnée. |
| `orders_shipped` | INTEGER | Nombre de commandes expédiées sur la période sélectionnée. |
| `browser_page_views` | INTEGER | Les pages vues sur navigateur correspondent au nombre de fois où un utilisateur a consulté vos pages Amazon.com sur navigateur pour la période sélectionnée. |
| `browser_page_views_b2b` | INTEGER | Les pages vues B2B sur navigateur correspondent au nombre de fois où un client Amazon Business a consulté vos pages Amazon.com sur navigateur pour la période sélectionnée. |
| `mobile_app_page_views` | INTEGER | Les pages vues sur application mobile correspondent au nombre de fois où un utilisateur a consulté vos pages Amazon.com sur l'application mobile pour la période sélectionnée. |
| `mobile_app_page_views_b2b` | INTEGER | Les pages vues B2B sur application mobile correspondent au nombre de fois où un client Amazon Business a consulté vos pages Amazon.com sur l'application mobile pour la période sélectionnée. |
| `page_views` | INTEGER | Les pages vues correspondent au nombre de fois où un utilisateur a consulté vos pages Amazon.com sur navigateur ou application mobile pour la période sélectionnée. |
| `page_views_b2b` | INTEGER | Les pages vues B2B correspondent au nombre de fois où un client Amazon Business a consulté vos pages Amazon.com sur navigateur ou application mobile pour la période sélectionnée. |
| `browser_sessions` | INTEGER | Les sessions sur navigateur sont les visites de vos pages Amazon.com sur navigateur par n'importe quel utilisateur. |
| `browser_sessions_b2b` | INTEGER | Les sessions B2B sur navigateur sont les visites de vos pages Amazon.com sur navigateur par un client Amazon Business. |
| `mobile_app_sessions` | INTEGER | Les sessions sur application mobile sont les visites de vos pages Amazon.com sur l'application mobile par n'importe quel utilisateur. |
| `mobile_app_sessions_b2b` | INTEGER | Les sessions B2B sur application mobile sont les visites de vos pages Amazon.com sur l'application mobile par un client Amazon Business. |
| `sessions` | INTEGER | Les sessions sont les visites de vos pages Amazon.com sur navigateur ou application mobile par n'importe quel utilisateur. |
| `sessions_b2b` | INTEGER | Les sessions B2B sont les visites de vos pages Amazon.com sur navigateur ou application mobile par un client Amazon Business. |
| `feedback_received` | INTEGER | Nombre d'évaluations clients reçues sur la période sélectionnée. |
| `negative_feedback_received` | INTEGER | Nombre d'évaluations clients négatives reçues sur la période sélectionnée. |

### Sales & Traffic by ASIN (Seller)

Une ligne par jour et par ASIN enfant ayant du trafic ou des ventes : unités, ventes de produits commandés, sessions, pages vues, pourcentage de buy box et pourcentage d'unités par session (conversion), B2B compris.

Les pourcentages sont calculés par Amazon pour la journée : recalculez-les à partir des décomptes lorsque vous regroupez plusieurs jours, ne les sommez jamais.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour des données (journée de reporting Amazon de la marketplace). |
| `parent_asin` | STRING | Amazon Standard Identification Number du produit parent. |
| `child_asin` | STRING | Amazon Standard Identification Number du produit enfant. (clé primaire) |
| `ordered_product_sales_currency_code` | STRING | Devise de ordered_product_sales_amount (ISO 4217). |
| `ordered_product_sales_b2b_currency_code` | STRING | Devise de ordered_product_sales_b2b_amount (ISO 4217). |
| `browser_session_percentage` | FLOAT | Pourcentage de sessions sur navigateur contenant au moins une page vue pour un SKU/ASIN donné, par rapport au nombre total de sessions sur navigateur pour tous les produits. |
| `browser_session_percentage_b2b` | FLOAT | Pourcentage de sessions sur navigateur contenant au moins une page vue par un client Amazon Business pour un SKU/ASIN donné, par rapport au nombre total de sessions sur navigateur des clients Amazon Business pour tous les produits. |
| `mobile_app_session_percentage` | FLOAT | Pourcentage de sessions sur application mobile contenant au moins une page vue pour un SKU/ASIN donné, par rapport au nombre total de sessions sur application mobile pour tous les produits. |
| `mobile_app_session_percentage_b2b` | FLOAT | Pourcentage de sessions sur application mobile contenant au moins une page vue par un client Amazon Business pour un SKU/ASIN donné, par rapport au nombre total de sessions sur application mobile des clients Amazon Business pour tous les produits. |
| `session_percentage` | FLOAT | Pourcentage de sessions contenant au moins une page vue pour un SKU/ASIN donné, par rapport au nombre total de sessions pour tous les produits. |
| `session_percentage_b2b` | FLOAT | Pourcentage de sessions contenant au moins une page vue par un client Amazon Business pour un SKU/ASIN donné, par rapport au nombre total de sessions des clients Amazon Business pour tous les produits. |
| `browser_page_views_percentage` | FLOAT | Pourcentage de vues sur navigateur qu'un SKU/ASIN donné reçoit, par rapport au nombre total de pages vues sur mobile pour tous les produits. |
| `browser_page_views_percentage_b2b` | FLOAT | Pourcentage de vues sur navigateur par les clients Amazon Business qu'un SKU/ASIN donné reçoit, par rapport au nombre total de pages vues sur mobile par les clients Amazon Business pour tous les produits. |
| `mobile_app_page_views_percentage` | FLOAT | Pourcentage de pages vues sur mobile qu'un SKU/ASIN donné reçoit, par rapport au nombre total de pages vues sur mobile pour tous les produits. |
| `mobile_app_page_views_percentage_b2b` | FLOAT | Pourcentage de pages vues sur mobile par les clients Amazon Business qu'un SKU/ASIN donné reçoit, par rapport au nombre total de pages vues sur mobile par les clients Amazon Business pour tous les produits. |
| `page_views_percentage` | FLOAT | Pourcentage de pages vues qu'un SKU/ASIN donné reçoit, par rapport au nombre total de pages vues pour tous les produits. |
| `page_views_percentage_b2b` | FLOAT | Pourcentage de pages vues par les clients Amazon Business qu'un SKU/ASIN donné reçoit, par rapport au nombre total de pages vues par les clients Amazon Business pour tous les produits. |
| `buy_box_percentage` | FLOAT | Pourcentage de pages vues sur lesquelles la buy box (le lien d'ajout au panier) est apparue sur la page pour que les clients ajoutent votre produit à leur panier. |
| `buy_box_percentage_b2b` | FLOAT | Pourcentage de pages vues par les clients Amazon Business sur lesquelles la buy box (le lien d'ajout au panier) est apparue sur la page pour que les clients ajoutent votre produit à leur panier. |
| `unit_session_percentage` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'unités ont été achetées par rapport au nombre de personnes qui ont consulté les produits, calculée en divisant unitsOrdered par sessions. |
| `unit_session_percentage_b2b` | FLOAT | Métrique de conversion en pourcentage indiquant combien d'unités ont été achetées par les clients Amazon Business par rapport au nombre de clients Amazon Business qui ont consulté les produits, calculée en divisant unitsOrderedB2B par sessions. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `units_ordered` | INTEGER | Nombre d'unités commandées. |
| `units_ordered_b2b` | INTEGER | Nombre d'unités commandées par les clients Amazon Business. |
| `ordered_product_sales_amount` | FLOAT | Montant des ventes de produits commandés, calculé en multipliant le prix des produits par le nombre d'unités vendues pour la période sélectionnée. |
| `ordered_product_sales_b2b_amount` | FLOAT | Montant des ventes de produits commandés auprès des clients Amazon Business, calculé en multipliant le prix des produits par le nombre d'unités vendues pour la période sélectionnée. |
| `total_order_items` | INTEGER | Nombre d'articles commandés pour la période sélectionnée. |
| `total_order_items_b2b` | INTEGER | Nombre d'articles commandés par les clients Amazon Business pour la période sélectionnée. |
| `browser_sessions` | INTEGER | Les sessions sur navigateur sont les visites de vos pages Amazon.com sur navigateur par n'importe quel utilisateur. |
| `browser_sessions_b2b` | INTEGER | Les sessions B2B sur navigateur sont les visites de vos pages Amazon.com sur navigateur par un client Amazon Business. |
| `mobile_app_sessions` | INTEGER | Les sessions sur application mobile sont les visites de vos pages Amazon.com sur l'application mobile par n'importe quel utilisateur. |
| `mobile_app_sessions_b2b` | INTEGER | Les sessions B2B sur application mobile sont les visites de vos pages Amazon.com sur l'application mobile par un client Amazon Business. |
| `sessions` | INTEGER | Les sessions sont les visites de vos pages Amazon.com sur application mobile ou navigateur par n'importe quel utilisateur. |
| `sessions_b2b` | INTEGER | Les sessions B2B sont les visites de vos pages Amazon.com par les clients Amazon Business sur application mobile ou navigateur. |
| `browser_page_views` | INTEGER | Les pages vues sur navigateur correspondent au nombre de fois où un utilisateur a consulté vos pages Amazon.com sur navigateur pour la période sélectionnée. |
| `browser_page_views_b2b` | INTEGER | Les pages vues sur navigateur correspondent au nombre de fois où un client Amazon Business a consulté vos pages Amazon.com sur navigateur pour la période sélectionnée. |
| `mobile_app_page_views` | INTEGER | Les pages vues sur application mobile correspondent au nombre de fois où un utilisateur a consulté vos pages Amazon.com sur l'application mobile pour la période sélectionnée. |
| `mobile_app_page_views_b2b` | INTEGER | Les pages vues B2B sur application mobile correspondent au nombre de fois où un client Amazon Business a consulté vos pages Amazon.com sur l'application mobile pour la période sélectionnée. |
| `page_views` | INTEGER | Les pages vues correspondent au nombre de fois où un utilisateur a consulté vos pages Amazon.com sur navigateur ou application mobile pour la période sélectionnée. |
| `page_views_b2b` | INTEGER | Les pages vues B2B correspondent au nombre de fois où un client Amazon Business a consulté vos pages Amazon.com sur navigateur ou application mobile pour la période sélectionnée. |

### Search Terms (Seller)

Une ligne par jour, rayon, terme de recherche et ASIN cliqué, conservée uniquement lorsque l'ASIN cliqué est l'un des vôtres (ASIN enfant ou parent ayant du trafic ou des ventes ce jour-là). Pour chaque terme de recherche, Amazon donne son rang de fréquence de recherche ainsi que les parts de clics et de conversions des 3 produits les plus cliqués.

Nécessite une marque inscrite à **Amazon Brand Registry**. Parts et rangs uniquement, sans volumes absolus : les jours ne peuvent pas être additionnés pour obtenir une semaine.

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour des données (journée de reporting Amazon de la marketplace). |
| `department_name` | STRING | Nom du rayon de recherche Amazon dans lequel le searchTerm a été recherché. (clé primaire) |
| `search_term` | STRING | Terme utilisé par le client lors de sa recherche de produits. (clé primaire) |
| `search_frequency_rank` | INTEGER | Classement relatif du searchTerm au sein d'un departmentName, fondé sur la fréquence des recherches pour la reportPeriod indiquée. |
| `clicked_asin` | STRING | Amazon Standard Identification Number d'un produit sur lequel le client a cliqué après avoir utilisé le searchTerm au sein d'un departmentName. (clé primaire) |
| `click_share_rank` | INTEGER | Classement relatif du clickedAsin, fondé sur le clickShare. |
| `click_share` | FLOAT | Fraction des clics reçus par le produit par rapport au total des clics pour le searchTerm au sein du departmentName, pour la reportPeriod indiquée. |
| `conversion_share` | FLOAT | Fraction des conversions obtenues par le produit par rapport au total des conversions issues du departmentName et du searchTerm sur la reportPeriod concernée. |

### Search Query Performance (Seller, hebdomadaire)

Une ligne par ASIN et par requête de recherche pour chaque semaine : volume de recherche, puis impressions, clics, ajouts au panier et achats de votre ASIN rapportés à l'ensemble de la requête de recherche (décomptes, parts, taux, prix médians).

{% hint style="info" %}
**Table hebdomadaire.** Amazon ne fournit pas ce rapport par jour. Une semaine va du **dimanche au samedi** : `start_date` (la date de la ligne) est le dimanche, `end_date` le samedi. Seules les semaines terminées sont chargées, et chaque synchronisation quotidienne recharge les semaines de sa plage de dates, si bien que les corrections tardives d'Amazon sont prises en compte.

Pour comparer avec les tables quotidiennes, regroupez-les par semaine Amazon : `DATE_TRUNC(date, WEEK(SUNDAY))`. Les parts et les taux doivent être recalculés à partir des décomptes, jamais sommés. Nécessite une marque inscrite à **Amazon Brand Registry**.
{% endhint %}

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `start_date` | DATE | Date de début des données pour l'ASIN que vous indiquez. |
| `end_date` | DATE | Date de fin des données pour l'ASIN que vous indiquez. |
| `asin` | STRING | Liste d'ASIN séparés par des espaces pour lesquels vous pouvez demander le rapport. (clé primaire) |
| `search_query` | STRING | Requête de recherche d'un client acheteur, pertinente pour le catalogue de votre marque. (clé primaire) |
| `search_query_score` | INTEGER | Rang d'une requête de recherche par rapport aux autres requêtes pour l'ASIN. |
| `asin_impression_share` | FLOAT | Fraction des impressions de l'ASIN par rapport au nombre total d'impressions pour la requête. |
| `total_click_rate` | FLOAT | Pour une requête de recherche, nombre de clics divisé par le volume de la requête de recherche. |
| `asin_click_share` | FLOAT | Fraction des clics de l'ASIN courant par rapport au nombre total de clics pour la requête. |
| `total_median_click_price_amount` | FLOAT | Représente un montant d'argent dans une devise donnée. |
| `total_median_click_price_currency_code` | STRING | Devise de total_median_click_price_amount (ISO 4217). |
| `asin_median_click_price_amount` | FLOAT | Représente un montant d'argent dans une devise donnée. |
| `asin_median_click_price_currency_code` | STRING | Devise de asin_median_click_price_amount (ISO 4217). |
| `total_cart_add_rate` | FLOAT | Pour une requête de recherche, nombre d'ajouts au panier sur l'ensemble des ASIN divisé par le volume de la requête de recherche. |
| `asin_cart_add_share` | FLOAT | Fraction des ajouts au panier de l'ASIN par rapport au nombre total d'ajouts au panier pour la requête. |
| `total_median_cart_add_price_amount` | FLOAT | Représente un montant d'argent dans une devise donnée. |
| `total_median_cart_add_price_currency_code` | STRING | Devise de total_median_cart_add_price_amount (ISO 4217). |
| `asin_median_cart_add_price_amount` | FLOAT | Représente un montant d'argent dans une devise donnée. |
| `asin_median_cart_add_price_currency_code` | STRING | Devise de asin_median_cart_add_price_amount (ISO 4217). |
| `total_purchase_rate` | FLOAT | Pour une requête de recherche, nombre d'achats divisé par le volume de la requête de recherche. |
| `asin_purchase_share` | FLOAT | Fraction des actes d'achat de l'ASIN par rapport au nombre total d'achats pour la requête. |
| `total_median_purchase_price_amount` | FLOAT | Représente un montant d'argent dans une devise donnée. |
| `total_median_purchase_price_currency_code` | STRING | Devise de total_median_purchase_price_amount (ISO 4217). |
| `asin_median_purchase_price_amount` | FLOAT | Représente un montant d'argent dans une devise donnée. |
| `asin_median_purchase_price_currency_code` | STRING | Devise de asin_median_purchase_price_amount (ISO 4217). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `search_query_volume` | INTEGER | Nombre de fois où les clients recherchent une requête sur une période donnée. |
| `total_query_impression_count` | INTEGER | Nombre total d'impressions provenant de la page de résultats de recherche pour tous les ASIN avec la requête courante. |
| `asin_impression_count` | INTEGER | Nombre total d'impressions provenant de la page de résultats de recherche pour l'ASIN courant avec la requête courante. |
| `total_click_count` | INTEGER | Pour une requête de recherche, nombre de clics sur des ASIN provenant de la page de résultats de recherche, pour n'importe quel ASIN. |
| `asin_click_count` | INTEGER | Pour une requête de recherche, nombre de clics pour l'ASIN courant. |
| `total_same_day_shipping_click_count` | INTEGER | Nombre de fois où les clients cliquent sur un ASIN portant la mention de livraison le jour même depuis la page de résultats de recherche pour la requête concernée. |
| `total_one_day_shipping_click_count` | INTEGER | Nombre de fois où les clients cliquent sur un ASIN portant la mention de livraison en un jour depuis la page de résultats de recherche pour la requête concernée. |
| `total_two_day_shipping_click_count` | INTEGER | Nombre de fois où les clients cliquent sur un ASIN portant la mention de livraison en deux jours depuis la page de résultats de recherche pour la requête concernée. |
| `total_cart_add_count` | INTEGER | Pour une requête de recherche, nombre d'ajouts au panier provenant de la page de résultats de recherche, sur l'ensemble des ASIN. |
| `asin_cart_add_count` | INTEGER | Pour une requête de recherche, nombre d'ajouts au panier de l'ASIN provenant de la page de résultats de recherche. |
| `total_same_day_shipping_cart_add_count` | INTEGER | Nombre de fois où les clients ajoutent au panier un ASIN portant la mention de livraison le jour même depuis la page de résultats de recherche pour la requête concernée. |
| `total_one_day_shipping_cart_add_count` | INTEGER | Nombre de fois où les clients ajoutent au panier un ASIN portant la mention de livraison en un jour depuis la page de résultats de recherche pour la requête concernée. |
| `total_two_day_shipping_cart_add_count` | INTEGER | Nombre de fois où les clients ajoutent au panier un ASIN portant la mention de livraison en deux jours depuis la page de résultats de recherche pour la requête concernée. |
| `total_purchase_count` | INTEGER | Pour une requête de recherche, nombre d'achats provenant des résultats de recherche, pour n'importe quel ASIN. |
| `asin_purchase_count` | INTEGER | Pour une requête de recherche, nombre d'achats pour l'ASIN courant. |
| `total_same_day_shipping_purchase_count` | INTEGER | Nombre de fois où les clients achètent un ASIN portant la mention de livraison le jour même depuis la page de résultats de recherche pour la requête concernée. |
| `total_one_day_shipping_purchase_count` | INTEGER | Nombre de fois où les clients achètent un ASIN portant une mention de livraison en un jour depuis la page de résultats de recherche pour la requête concernée. |
| `total_two_day_shipping_purchase_count` | INTEGER | Nombre de fois où les clients achètent un ASIN portant une mention de livraison en deux jours depuis la page de résultats de recherche pour la requête concernée. |

### Purchase Orders (Vendor)

Une ligne par bon de commande envoyé par Amazon au fournisseur.

| Colonne | Type | Description |
|---|---|---|
| `purchase_order_number` | STRING | Numéro unique du bon de commande (clé primaire) |
| `purchase_order_state` | STRING | État actuel (New, Acknowledged, Closed) |
| `purchase_order_date` | TIMESTAMP | Date de création du bon de commande |
| `purchase_order_changed_date` | TIMESTAMP | Date de dernière modification du bon de commande |
| `purchase_order_state_changed_date` | TIMESTAMP | Date du dernier changement d'état |
| `purchase_order_type` | STRING | Type de bon de commande (RegularOrder, ConsignedOrder…) |
| `payment_method` | STRING | Moyen de paiement (Invoice, Consignment, CreditCard, Prepaid) |
| `buying_party_id` | STRING | Identifiant de la partie acheteuse (Amazon) |
| `selling_party_id` | STRING | Identifiant de la partie vendeuse (fournisseur) |
| `ship_to_party_id` | STRING | Identifiant du centre de distribution destinataire de la livraison |
| `bill_to_party_id` | STRING | Identifiant de la partie facturée |
| `ship_window` | STRING | Fenêtre d'expédition prévue, intervalle ISO 8601 |
| `delivery_window` | STRING | Fenêtre de livraison prévue, intervalle ISO 8601 |

### Purchase Order Items (Vendor)

Une ligne par article d'un bon de commande.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `purchase_order_number` | STRING | Numéro du bon de commande, se joint à `purchase_orders` (clé primaire) |
| `item_sequence_number` | STRING | Numéro de séquence de l'article dans la commande (clé primaire) |
| `purchase_order_date` | TIMESTAMP | Date de création du bon de commande parent |
| `amazon_product_identifier` | STRING | ASIN du produit |
| `vendor_product_identifier` | STRING | Identifiant produit du fournisseur (SKU ou EAN) |
| `ordered_quantity_unit_of_measure` | STRING | Unité de mesure (Cases, Eaches…) |
| `ordered_quantity_unit_size` | INTEGER | Nombre d'unités individuelles par unité commandée |
| `is_back_order_allowed` | BOOLEAN | Indique si l'article peut être livré en reliquat de commande |
| `net_cost_currency_code` | STRING | Code de devise du coût net |
| `list_price_currency_code` | STRING | Code de devise du prix catalogue |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `ordered_quantity_amount` | INTEGER | Nombre d'unités commandées par Amazon |
| `net_cost_amount` | FLOAT | Coût net unitaire convenu avec Amazon |
| `list_price_amount` | FLOAT | Prix catalogue unitaire |

***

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
