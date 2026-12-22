---
description: Recevez les événements de votre boutique Shopify dans votre data warehouse en temps réel, une table par événement.
---

# Shopify webhooks

Les **Shopify webhooks** envoient les événements de votre boutique (commandes, remboursements, clients, paiements, produits, stocks) vers votre data warehouse au moment où ils se produisent. Chaque événement que vous activez a sa propre URL et sa propre table typée.

{% hint style="warning" %}
Un webhook ne transporte que ce qui se passe **après** sa création, et plus rien une fois que le fournisseur cesse de renvoyer un événement. Pour l'historique et le rapprochement, utilisez en parallèle le connecteur [Shopify](../sales-analytics-connectors/shopify.md).
{% endhint %}

***

## Fonctionnement

* Un seul webhook QUANTI: couvre toute votre boutique. Vous activez les événements souhaités dans l'onglet **Reports** : chacun correspond à une table.
* Chaque événement a **sa propre URL** (`https://webhook.quanti.io/wb/<id>/<event>`). Dans Shopify, vous créez un webhook par événement, avec l'URL affichée sur sa carte.
* Shopify signe chaque événement. Grâce à la clé de signature de votre boutique, QUANTI: vérifie que chaque événement provient bien de votre boutique.
* Les événements sont créés avec la version d'API **2026-10**, au format **JSON**.

***

## Configuration

{% stepper %}
{% step %}
### Dans QUANTI:, créez le webhook

Dans **Connect › Real time**, choisissez **Shopify webhooks**. Donnez-lui un nom et un dataset, puis sélectionnez les événements que vous souhaitez recevoir. Vous pourrez les modifier plus tard dans l'onglet **Reports**.
{% endstep %}

{% step %}
### Créez un webhook par événement dans Shopify

Dans votre interface d'administration Shopify, ouvrez **Settings › Notifications › Webhooks** et cliquez sur **Create webhook**. Pour chaque événement activé dans QUANTI:, créez un webhook avec :

* **Event** : l'événement de la carte (par exemple *Order creation*) ;
* **Format** : JSON ;
* **URL** : l'URL affichée sur la carte, copiée avec son bouton ;
* **Webhook API version** : 2026-10.

{% hint style="warning" %}
Chaque URL n'accepte que **son** événement. Une URL collée sur un autre événement (par exemple l'URL de *Order creation* sur *Fulfillment order routing complete*) est refusée avec un `400` : Shopify affiche l'échec et réessaie, et rien n'arrive dans la mauvaise table. Vérifiez l'événement de chaque webhook par rapport à la carte dont il provient.
{% endhint %}
{% endstep %}

{% step %}
### Collez la clé de signature

Dès qu'un premier webhook existe, Shopify affiche en bas de la liste des webhooks : *Your webhooks will be signed with …*. Copiez cette clé et, dans le webhook QUANTI:, collez-la dans l'onglet **Security**. La clé est la même pour tous les webhooks de la boutique.

{% hint style="info" %}
Shopify n'affiche la clé qu'une fois qu'un webhook existe. Il est normal de créer le webhook QUANTI: sans elle : ajoutez-la juste après avoir créé le premier webhook Shopify.
{% endhint %}
{% endstep %}

{% step %}
### Testez

Utilisez **Send test notification** sur un webhook Shopify, ou passez une commande de test. La table est créée avec le premier événement, en moins d'une minute.
{% endstep %}
{% endstepper %}

{% hint style="info" %}
QUANTI: vérifie chaque événement en mode **observe** : un événement dont la signature est absente ou incorrecte est tout de même écrit, et signalé de notre côté. Une clé mal saisie ne vous fait jamais perdre d'événements, et le fournisseur ne désactive jamais votre webhook pour cette raison.
{% endhint %}

***

## Événements et tables

### Commandes

| Événement dans Shopify | Topic | Table |
|---|---|---|
| Order creation | `orders/create` | `orders_create` |
| Order update | `orders/updated` | `orders_updated` |
| Order payment | `orders/paid` | `orders_paid` |
| Order cancellation | `orders/cancelled` | `orders_cancelled` |
| Order fulfillment | `orders/fulfilled` | `orders_fulfilled` |
| Order partial fulfillment | `orders/partially_fulfilled` | `orders_partially_fulfilled` |
| Order edit | `orders/edited` | `orders_edited` |
| Order deletion | `orders/delete` | `orders_delete` |
| Order transaction creation | `order_transactions/create` | `order_transactions_create` |
| Refund creation | `refunds/create` | `refunds_create` |
| Fulfillment creation | `fulfillments/create` | `fulfillments_create` |
| Fulfillment update | `fulfillments/update` | `fulfillments_update` |
| Tender transaction creation | `tender_transactions/create` | `tender_transactions_create` |
| Dispute creation | `disputes/create` | `disputes_create` |
| Dispute update | `disputes/update` | `disputes_update` |
| Draft order creation | `draft_orders/create` | `draft_orders_create` |
| Draft order update | `draft_orders/update` | `draft_orders_update` |
| Draft order deletion | `draft_orders/delete` | `draft_orders_delete` |

### Clients

| Événement dans Shopify | Topic | Table |
|---|---|---|
| Customer creation | `customers/create` | `customers_create` |
| Customer update | `customers/update` | `customers_update` |
| Customer enable | `customers/enable` | `customers_enable` |
| Customer disable | `customers/disable` | `customers_disable` |
| Customer deletion | `customers/delete` | `customers_delete` |
| Customer email marketing consent update | `customers_email_marketing_consent/update` | `customers_email_marketing_consent_update` |

### Paiements et paniers

| Événement dans Shopify | Topic | Table |
|---|---|---|
| Checkout creation | `checkouts/create` | `checkouts_create` |
| Checkout update | `checkouts/update` | `checkouts_update` |
| Checkout deletion | `checkouts/delete` | `checkouts_delete` |
| Cart creation | `carts/create` | `carts_create` |
| Cart update | `carts/update` | `carts_update` |

### Produits

| Événement dans Shopify | Topic | Table |
|---|---|---|
| Product creation | `products/create` | `products_create` |
| Product update | `products/update` | `products_update` |
| Product deletion | `products/delete` | `products_delete` |
| Variant in stock | `variants/in_stock` | `variants_in_stock` |
| Variant out of stock | `variants/out_of_stock` | `variants_out_of_stock` |
| Collection creation | `collections/create` | `collections_create` |
| Collection update | `collections/update` | `collections_update` |
| Collection deletion | `collections/delete` | `collections_delete` |

### Stocks

| Événement dans Shopify | Topic | Table |
|---|---|---|
| Inventory level update | `inventory_levels/update` | `inventory_levels_update` |
| Inventory level connect | `inventory_levels/connect` | `inventory_levels_connect` |
| Inventory level disconnect | `inventory_levels/disconnect` | `inventory_levels_disconnect` |
| Inventory item creation | `inventory_items/create` | `inventory_items_create` |
| Inventory item update | `inventory_items/update` | `inventory_items_update` |
| Inventory item deletion | `inventory_items/delete` | `inventory_items_delete` |

***

## Colonnes

Les montants sont des décimaux exacts (NUMERIC). Les identifiants sont conservés exactement tels qu'ils sont envoyés, y compris ceux qui dépassent 2^53. Les dates sont des horodatages en UTC.

### Colonnes des tables de commandes

Tables : `orders_create`, `orders_updated`, `orders_paid`, `orders_cancelled`, `orders_fulfilled`, `orders_partially_fulfilled`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `admin_graphql_api_id` | STRING |  |
| `name` | STRING |  |
| `order_number` | INTEGER |  |
| `email` | STRING |  |
| `created_at` | TIMESTAMP |  |
| `updated_at` | TIMESTAMP |  |
| `processed_at` | TIMESTAMP |  |
| `cancelled_at` | TIMESTAMP |  |
| `cancel_reason` | STRING |  |
| `closed_at` | TIMESTAMP |  |
| `currency` | STRING |  |
| `presentment_currency` | STRING |  |
| `financial_status` | STRING |  |
| `fulfillment_status` | STRING |  |
| `total_price` | NUMERIC |  |
| `subtotal_price` | NUMERIC |  |
| `total_tax` | NUMERIC |  |
| `total_discounts` | NUMERIC |  |
| `total_line_items_price` | NUMERIC |  |
| `total_shipping_price` | NUMERIC |  |
| `current_total_price` | NUMERIC |  |
| `total_weight` | INTEGER |  |
| `taxes_included` | BOOLEAN |  |
| `test` | BOOLEAN |  |
| `confirmed` | BOOLEAN |  |
| `source_name` | STRING |  |
| `landing_site` | STRING |  |
| `referring_site` | STRING |  |
| `tags` | STRING |  |
| `note` | STRING |  |
| `buyer_accepts_marketing` | BOOLEAN |  |
| `customer_locale` | STRING |  |
| `checkout_token` | STRING |  |
| `cart_token` | STRING |  |
| `location_id` | INTEGER |  |
| `user_id` | INTEGER |  |
| `app_id` | INTEGER |  |
| `customer_id` | INTEGER |  |
| `shipping_country_code` | STRING |  |
| `shipping_city` | STRING |  |
| `shipping_zip` | STRING |  |
| `billing_country_code` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes de `orders_edited`

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `order_id` | INTEGER |  |
| `app_id` | INTEGER |  |
| `user_id` | INTEGER |  |
| `created_at` | TIMESTAMP |  |
| `notify_customer` | BOOLEAN |  |
| `staff_note` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de suppression

Tables : `orders_delete`, `draft_orders_delete`, `customers_delete`, `checkouts_delete`, `products_delete`, `collections_delete`, `inventory_items_delete`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes de `order_transactions_create`

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `order_id` | INTEGER |  |
| `parent_id` | INTEGER |  |
| `kind` | STRING |  |
| `gateway` | STRING |  |
| `status` | STRING |  |
| `amount` | NUMERIC |  |
| `currency` | STRING |  |
| `created_at` | TIMESTAMP |  |
| `processed_at` | TIMESTAMP |  |
| `test` | BOOLEAN |  |
| `error_code` | STRING |  |
| `source_name` | STRING |  |
| `payment_id` | STRING |  |
| `user_id` | INTEGER |  |
| `location_id` | INTEGER |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes de `refunds_create`

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `order_id` | INTEGER |  |
| `created_at` | TIMESTAMP |  |
| `processed_at` | TIMESTAMP |  |
| `note` | STRING |  |
| `restock` | BOOLEAN |  |
| `user_id` | INTEGER |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de traitement des commandes

Tables : `fulfillments_create`, `fulfillments_update`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `order_id` | INTEGER |  |
| `name` | STRING |  |
| `status` | STRING |  |
| `shipment_status` | STRING |  |
| `service` | STRING |  |
| `location_id` | INTEGER |  |
| `tracking_company` | STRING |  |
| `tracking_number` | STRING |  |
| `created_at` | TIMESTAMP |  |
| `updated_at` | TIMESTAMP |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes de `tender_transactions_create`

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `order_id` | INTEGER |  |
| `amount` | NUMERIC |  |
| `currency` | STRING |  |
| `payment_method` | STRING |  |
| `remote_reference` | STRING |  |
| `user_id` | INTEGER |  |
| `test` | BOOLEAN |  |
| `processed_at` | TIMESTAMP |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de litiges

Tables : `disputes_create`, `disputes_update`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `order_id` | INTEGER |  |
| `type` | STRING |  |
| `status` | STRING |  |
| `reason` | STRING |  |
| `network_reason_code` | STRING |  |
| `amount` | NUMERIC |  |
| `currency` | STRING |  |
| `initiated_at` | TIMESTAMP |  |
| `evidence_due_by` | TIMESTAMP |  |
| `evidence_sent_on` | TIMESTAMP |  |
| `finalized_on` | TIMESTAMP |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de commandes provisoires

Tables : `draft_orders_create`, `draft_orders_update`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `name` | STRING |  |
| `status` | STRING |  |
| `email` | STRING |  |
| `currency` | STRING |  |
| `created_at` | TIMESTAMP |  |
| `updated_at` | TIMESTAMP |  |
| `completed_at` | TIMESTAMP |  |
| `invoice_sent_at` | TIMESTAMP |  |
| `total_price` | NUMERIC |  |
| `subtotal_price` | NUMERIC |  |
| `total_tax` | NUMERIC |  |
| `taxes_included` | BOOLEAN |  |
| `order_id` | INTEGER |  |
| `customer_id` | INTEGER |  |
| `tags` | STRING |  |
| `note` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de clients

Tables : `customers_create`, `customers_update`, `customers_enable`, `customers_disable`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `email` | STRING |  |
| `first_name` | STRING |  |
| `last_name` | STRING |  |
| `phone` | STRING |  |
| `state` | STRING |  |
| `verified_email` | BOOLEAN |  |
| `tax_exempt` | BOOLEAN |  |
| `currency` | STRING |  |
| `tags` | STRING |  |
| `note` | STRING |  |
| `created_at` | TIMESTAMP |  |
| `updated_at` | TIMESTAMP |  |
| `email_marketing_state` | STRING |  |
| `email_marketing_opt_in_level` | STRING |  |
| `email_marketing_updated_at` | TIMESTAMP |  |
| `sms_marketing_state` | STRING |  |
| `country_code` | STRING |  |
| `city` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes de `customers_email_marketing_consent_update`

| Colonne | Type | Description |
|---|---|---|
| `customer_id` | INTEGER |  |
| `email_address` | STRING |  |
| `state` | STRING |  |
| `opt_in_level` | STRING |  |
| `consent_updated_at` | TIMESTAMP |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de paiements

Tables : `checkouts_create`, `checkouts_update`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `token` | STRING |  |
| `cart_token` | STRING |  |
| `email` | STRING |  |
| `created_at` | TIMESTAMP |  |
| `updated_at` | TIMESTAMP |  |
| `completed_at` | TIMESTAMP |  |
| `currency` | STRING |  |
| `presentment_currency` | STRING |  |
| `total_price` | NUMERIC |  |
| `subtotal_price` | NUMERIC |  |
| `total_tax` | NUMERIC |  |
| `total_discounts` | NUMERIC |  |
| `source_name` | STRING |  |
| `landing_site` | STRING |  |
| `referring_site` | STRING |  |
| `abandoned_checkout_url` | STRING |  |
| `buyer_accepts_marketing` | BOOLEAN |  |
| `customer_id` | INTEGER |  |
| `shipping_country_code` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de paniers

Tables : `carts_create`, `carts_update`.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING |  |
| `token` | STRING |  |
| `note` | STRING |  |
| `created_at` | TIMESTAMP |  |
| `updated_at` | TIMESTAMP |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de produits

Tables : `products_create`, `products_update`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `admin_graphql_api_id` | STRING |  |
| `title` | STRING |  |
| `handle` | STRING |  |
| `product_type` | STRING |  |
| `vendor` | STRING |  |
| `status` | STRING |  |
| `tags` | STRING |  |
| `published_scope` | STRING |  |
| `template_suffix` | STRING |  |
| `created_at` | TIMESTAMP |  |
| `updated_at` | TIMESTAMP |  |
| `published_at` | TIMESTAMP |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de variantes

Tables : `variants_in_stock`, `variants_out_of_stock`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `product_id` | INTEGER |  |
| `title` | STRING |  |
| `sku` | STRING |  |
| `barcode` | STRING |  |
| `price` | NUMERIC |  |
| `compare_at_price` | NUMERIC |  |
| `inventory_item_id` | INTEGER |  |
| `inventory_quantity` | INTEGER |  |
| `inventory_policy` | STRING |  |
| `position` | INTEGER |  |
| `created_at` | TIMESTAMP |  |
| `updated_at` | TIMESTAMP |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de collections

Tables : `collections_create`, `collections_update`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `handle` | STRING |  |
| `title` | STRING |  |
| `sort_order` | STRING |  |
| `published_scope` | STRING |  |
| `updated_at` | TIMESTAMP |  |
| `published_at` | TIMESTAMP |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables de niveaux de stock

Tables : `inventory_levels_update`, `inventory_levels_connect`, `inventory_levels_disconnect`.

| Colonne | Type | Description |
|---|---|---|
| `inventory_item_id` | INTEGER |  |
| `location_id` | INTEGER |  |
| `available` | INTEGER |  |
| `updated_at` | TIMESTAMP |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Colonnes des tables d'articles en stock

Tables : `inventory_items_create`, `inventory_items_update`.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER |  |
| `sku` | STRING |  |
| `cost` | NUMERIC |  |
| `tracked` | BOOLEAN |  |
| `requires_shipping` | BOOLEAN |  |
| `country_code_of_origin` | STRING |  |
| `created_at` | TIMESTAMP |  |
| `updated_at` | TIMESTAMP |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Moment où l'événement a été écrit. |

### Lire `_raw`

Chaque table possède une colonne `_raw` qui contient l'événement exactement tel que le fournisseur l'a envoyé. Elle contient ce que les colonnes typées laissent de côté : les listes, les objets imbriqués et les champs qu'un fournisseur ajoute dans une nouvelle version. Lisez-la avec les fonctions JSON de votre data warehouse :

```sql
-- BigQuery
SELECT JSON_VALUE(_raw, '$.some.field') AS some_field
FROM `your_dataset.your_table`
WHERE _quanti_date >= '2026-01-01'

-- Snowflake
SELECT PARSE_JSON(_raw):some.field::STRING AS some_field
FROM your_schema.your_table
```

***

## Doublons

Shopify renvoie un événement jusqu'à obtenir une réponse, et envoie `orders/updated` à chaque modification d'une commande. Les tables accumulent des lignes : pour lire le dernier état d'une commande, conservez la ligne la plus récente par `id` :

```sql
SELECT * FROM `your_dataset.orders_updated`
WHERE _quanti_date >= '2026-01-01'
QUALIFY ROW_NUMBER() OVER (PARTITION BY id ORDER BY updated_at DESC, _quanti_loaded_at DESC) = 1
```
