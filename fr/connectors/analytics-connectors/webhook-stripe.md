---
description: Recevez vos événements Stripe dans votre data warehouse en temps réel, une table par type d'objet.
---

# Stripe webhooks

Les **Stripe webhooks** envoient vos événements Stripe (paiements, remboursements, litiges, virements, factures, abonnements, sessions de paiement) vers votre data warehouse au moment où ils se produisent, une table par type d'objet.

{% hint style="warning" %}
Un webhook ne transporte que ce qui se produit **après** sa création, et plus rien une fois que le fournisseur cesse de renvoyer un événement. Pour l'historique et le rapprochement, utilisez en complément le connecteur [Stripe](../sales-analytics-connectors/stripe.md).
{% endhint %}

***

## Fonctionnement

* Stripe envoie tous les événements à **une seule** URL de point d'entrée (endpoint). QUANTI: écrit chaque événement dans la table de son objet, d'après son `type`.
* La table la plus spécifique l'emporte : un événement `charge.dispute.created` va dans `dispute_events`, pas dans `charge_events`. **`other_events`** reçoit tous les événements qu'aucune autre table active ne prend.
* Stripe signe chaque événement avec le secret de signature (**signing secret**, `whsec_…`) du point d'entrée et un horodatage. QUANTI: vérifie les deux : un événement signé plus de 5 minutes auparavant est traité comme un rejeu.

***

## Configuration

{% stepper %}
{% step %}
### Dans QUANTI:, créez le webhook

Dans **Connect › Real time**, choisissez **Stripe webhooks**. Donnez-lui un nom et un dataset, puis sélectionnez les tables souhaitées. Copiez l'URL affichée sur les cartes : elle est la même pour toutes les tables.
{% endstep %}

{% step %}
### Ajoutez le point d'entrée dans Stripe

Dans votre Dashboard Stripe, ouvrez **Developers › Webhooks** et ajoutez un point d'entrée (event destination) :

* **Payload style** : **Snapshot**, jamais **Thin** ;
* **Events** : les événements des tables activées dans QUANTI: (voir la liste ci-dessous) ;
* **Endpoint URL** : l'URL QUANTI: copiée précédemment.

{% hint style="danger" %}
**Une destination Thin n'écrit rien, et Stripe affiche pourtant chaque envoi comme réussi.** Un événement thin ne transporte que l'identifiant de l'objet, pas l'objet lui-même, et son type est préfixé (`v1.product.created` au lieu de `product.created`) : aucune table ne le prend. Pour corriger : créez une nouvelle destination Snapshot, collez son secret de signature dans QUANTI:, puis supprimez la destination Thin.
{% endhint %}
{% endstep %}

{% step %}
### Collez le secret de signature

Sur la page du point d'entrée, affichez le secret de signature (**signing secret**, `whsec_…`) et collez-le dans l'onglet **Security** du webhook QUANTI:. Chaque destination a son propre secret : une nouvelle destination implique un nouveau secret à coller. Les points d'entrée du mode live et du mode test ont des secrets différents : un webhook QUANTI: par mode.
{% endstep %}

{% step %}
### Testez

Déclenchez un événement réel d'une table que vous avez activée, dans le même mode (live ou test) que la destination : créez un produit pour `product_events`, lancez un paiement de test pour `payment_intent_events`. La table est créée au premier événement, en moins d'une minute.

Le ping que Stripe envoie à la création de la destination (`v2.core.event_destination.ping`) n'arrive que dans `other_events`, si cette table est activée. Il ne prouve rien pour les autres.
{% endstep %}
{% endstepper %}

{% hint style="info" %}
QUANTI: vérifie chaque événement en mode **observe** : un événement dont la signature est absente ou erronée est tout de même écrit, et signalé de notre côté. Une clé mal saisie ne vous fait jamais perdre d'événements, et le fournisseur ne désactive jamais votre webhook pour cette raison.
{% endhint %}

***

## Stripe affiche "200", mais la table reste vide

QUANTI: répond **200** à chaque événement reçu, même à celui qu'aucune table ne prend : une erreur amènerait Stripe à réessayer, puis à désactiver toute la destination. Un envoi réussi dans Stripe prouve donc seulement que QUANTI: a reçu l'événement. Vérifiez, dans cet ordre :

1. **Payload style.** Ouvrez un envoi dans Stripe : si le corps de la requête contient `"object": "v2.core.event"` et un type commençant par `v1.`, la destination est **Thin**. Remplacez-la par une destination Snapshot (voir [Configuration](#configuration)).
2. **Events.** Seuls les types d'événements cochés sur la destination sont envoyés. Un `payment_intent.succeeded` n'atteint jamais `product_events` ; activez `other_events` pour récupérer tout le reste.
3. **Mode.** Les événements déclenchés en mode test, ou dans un bac à sable (sandbox), n'atteignent jamais une destination live, et inversement.
4. **Délai.** Les événements sont écrits par lots : comptez environ une minute avant d'interroger la table.

***

## Tables

| Table | Événements Stripe |
|---|---|
| `payment_intent_events` | `payment_intent.*` |
| `charge_events` | `charge.*` |
| `refund_events` | `refund.*`, `charge.refund.*` |
| `dispute_events` | `charge.dispute.*` |
| `payout_events` | `payout.*` |
| `invoice_events` | `invoice.*` |
| `subscription_events` | `customer.subscription.*` |
| `customer_events` | `customer.created`, `customer.updated`, `customer.deleted` |
| `checkout_session_events` | `checkout.session.*` |
| `product_events` | `product.*` |
| `price_events` | `price.*` |
| `other_events` | `*` |

Les montants sont des entiers exprimés dans la plus petite unité de la devise (centimes pour l'EUR). Les dates sont des horodatages en UTC. La forme de `data.object` dépend de la **version d'API du point d'entrée** (colonne `api_version`) : un champ que Stripe a déplacé dans une version plus récente reste lisible dans `_raw`.

### Colonnes de `payment_intent_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `amount` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `amount_received` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `currency` | STRING |  |
| `status` | STRING |  |
| `customer` | STRING |  |
| `payment_method` | STRING |  |
| `latest_charge` | STRING |  |
| `description` | STRING |  |
| `cancellation_reason` | STRING |  |
| `last_payment_error_code` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `charge_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `amount` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `amount_captured` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `amount_refunded` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `currency` | STRING |  |
| `status` | STRING |  |
| `paid` | BOOLEAN |  |
| `captured` | BOOLEAN |  |
| `refunded` | BOOLEAN |  |
| `customer` | STRING |  |
| `payment_intent` | STRING |  |
| `failure_code` | STRING |  |
| `failure_message` | STRING |  |
| `billing_email` | STRING |  |
| `billing_country` | STRING |  |
| `payment_method_type` | STRING |  |
| `card_brand` | STRING |  |
| `outcome_type` | STRING |  |
| `risk_level` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `refund_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `amount` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `currency` | STRING |  |
| `status` | STRING |  |
| `reason` | STRING |  |
| `charge` | STRING |  |
| `payment_intent` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `dispute_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `amount` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `currency` | STRING |  |
| `status` | STRING |  |
| `reason` | STRING |  |
| `charge` | STRING |  |
| `payment_intent` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `payout_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `amount` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `currency` | STRING |  |
| `status` | STRING |  |
| `method` | STRING |  |
| `payout_type` | STRING |  |
| `arrival_date` | TIMESTAMP |  |
| `failure_code` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `invoice_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `number` | STRING |  |
| `customer` | STRING |  |
| `customer_email` | STRING |  |
| `status` | STRING |  |
| `billing_reason` | STRING |  |
| `currency` | STRING |  |
| `total` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `subtotal` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `amount_due` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `amount_paid` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `amount_remaining` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `attempt_count` | INTEGER |  |
| `period_start` | TIMESTAMP |  |
| `period_end` | TIMESTAMP |  |
| `hosted_invoice_url` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `subscription_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `customer` | STRING |  |
| `status` | STRING |  |
| `currency` | STRING |  |
| `collection_method` | STRING |  |
| `cancel_at_period_end` | BOOLEAN |  |
| `cancellation_reason` | STRING |  |
| `start_date` | TIMESTAMP |  |
| `canceled_at` | TIMESTAMP |  |
| `ended_at` | TIMESTAMP |  |
| `trial_end` | TIMESTAMP |  |
| `first_price_id` | STRING | Tarif du premier élément. Tous les éléments sont dans _raw. |
| `first_quantity` | INTEGER |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `customer_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `email` | STRING |  |
| `name` | STRING |  |
| `phone` | STRING |  |
| `currency` | STRING |  |
| `country` | STRING |  |
| `delinquent` | BOOLEAN |  |
| `balance` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `checkout_session_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `mode` | STRING |  |
| `status` | STRING |  |
| `payment_status` | STRING |  |
| `amount_total` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `amount_subtotal` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `currency` | STRING |  |
| `customer` | STRING |  |
| `customer_email` | STRING |  |
| `payment_intent` | STRING |  |
| `subscription` | STRING |  |
| `client_reference_id` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `product_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `name` | STRING |  |
| `active` | BOOLEAN |  |
| `description` | STRING |  |
| `default_price` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `price_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `product` | STRING |  |
| `active` | BOOLEAN |  |
| `currency` | STRING |  |
| `unit_amount` | INTEGER | Montant dans la plus petite unité de la devise (centimes pour l'EUR). |
| `price_type` | STRING |  |
| `recurring_interval` | STRING |  |
| `nickname` | STRING |  |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Colonnes de `other_events`

| Colonne | Type | Description |
|---|---|---|
| `event_id` | STRING | Identifiant de l'événement Stripe (evt_…). Stripe peut envoyer un événement plusieurs fois : dédupliquez sur event_id. |
| `type` | STRING | Type de l'événement Stripe, par exemple payment_intent.succeeded. |
| `created_at` | TIMESTAMP | Date de création de l'événement par Stripe, en UTC. |
| `object_id` | STRING | Identifiant de l'objet Stripe concerné par l'événement. |
| `livemode` | BOOLEAN | false pour les événements du mode test. |
| `api_version` | STRING | Version d'API du point d'entrée du webhook : la forme de data.object en dépend. |
| `request_id` | STRING | Requête API à l'origine de l'événement, vide pour les événements automatiques. |
| `_raw` | STRING | Corps JSON complet de l'événement, tel que reçu. |
| `_quanti_date` | DATE | Jour de réception de l'événement (partition). |
| `_quanti_loaded_at` | TIMESTAMP | Date d'écriture de l'événement. |

### Lire `_raw`

Chaque table possède une colonne `_raw` contenant l'événement exactement tel que le fournisseur l'a envoyé. Elle contient ce que les colonnes typées laissent de côté : les listes, les objets imbriqués et les champs qu'un fournisseur ajoute dans une nouvelle version. Lisez-la avec les fonctions JSON de votre data warehouse :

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

Stripe peut envoyer le même événement plusieurs fois. Dédupliquez sur `event_id` :

```sql
SELECT * FROM `your_dataset.payment_intent_events`
WHERE _quanti_date >= '2026-01-01'
QUALIFY ROW_NUMBER() OVER (PARTITION BY event_id ORDER BY _quanti_loaded_at) = 1
```
