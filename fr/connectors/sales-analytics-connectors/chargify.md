---
description: 'Connectez Chargify à QUANTI: en suivant notre guide de configuration.'
---

# Chargify

{% hint style="info" %}
Synchronisez dans votre data warehouse vos données de facturation d'abonnements Chargify (clients, abonnements, factures, transactions) pour analyser votre chiffre d'affaires et vos clients.
{% endhint %}

***

## Prérequis

* Un site **Chargify** avec un accès à **Config > Integrations > API Keys** dans l'Admin Console.

***

## Authentification

Le connecteur utilise une **clé API**. Vous renseignez deux champs :

* **API Key** : générée dans l'Admin Console de Chargify, sous **Config > Integrations > API Keys**.
* **Site Subdomain** : le sous-domaine de votre site Chargify (par exemple `my-company` pour `my-company.chargify.com`).

***

## Instructions de configuration

{% stepper %}
{% step %}
**Générez une clé API**

Dans l'Admin Console de Chargify, allez dans **Config > Integrations > API Keys** et générez une clé API.
{% endstep %}

{% step %}
**Saisissez vos identifiants**

Saisissez l'**API Key** et votre **Site Subdomain**.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser : clients, abonnements, factures et transactions.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez un nom au connecteur, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    customers {
        INTEGER id PK
        STRING email
        STRING organization
    }
    subscriptions {
        INTEGER id PK
        INTEGER customer_id
        INTEGER product_id
        STRING state
    }
    invoices {
        STRING uid PK
        INTEGER customer_id
        INTEGER subscription_id
        DATE issue_date
        FLOAT total_amount
    }
    transactions {
        INTEGER id PK
        INTEGER subscription_id
        TIMESTAMP created_at
        INTEGER amount_in_cents
    }
    customers ||--o{ subscriptions : "owns"
    customers ||--o{ invoices : "billed"
    subscriptions ||--o{ invoices : "generates"
    subscriptions ||--o{ transactions : "records"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 4 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Customers

Liste complète des clients Chargify avec leurs attributs de facturation et de contact.

Table: `customers`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant entier unique du client |
| `first_name` | STRING | Prénom du client |
| `last_name` | STRING | Nom de famille du client |
| `email` | STRING | Adresse e-mail du client |
| `organization` | STRING | Nom de l'entreprise ou de l'organisation du client |
| `reference` | STRING | Identifiant de référence externe reliant le client Chargify à un enregistrement d'un système interne |
| `address` | STRING | Ligne 1 de l'adresse postale |
| `city` | STRING | Ville du client |
| `state` | STRING | État ou province du client |
| `zip` | STRING | Code postal du client |
| `country` | STRING | Code pays ISO 3166-1 alpha-2 |
| `tax_exempt` | BOOLEAN | Indique si le client est exonéré de taxes |
| `verified` | BOOLEAN | Indique si l'adresse e-mail du client a été vérifiée |
| `created_at` | TIMESTAMP | Horodatage ISO 8601 de création du client |
| `updated_at` | TIMESTAMP | Horodatage ISO 8601 de la dernière mise à jour du client |

</details>

### Subscriptions

Liste complète des abonnements Chargify avec statut, cycle de facturation et indicateurs de chiffre d'affaires.

Table: `subscriptions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant entier unique de l'abonnement |
| `state` | STRING | État de l'abonnement (active, canceled, expired, trialing, past_due, pending, suspended) |
| `customer_id` | INTEGER | Identifiant du client titulaire de cet abonnement |
| `product_id` | INTEGER | Identifiant du produit souscrit |
| `payment_collection_method` | STRING | Mode d'encaissement des paiements (automatic, remittance, prepaid) |
| `current_period_started_at` | TIMESTAMP | Horodatage ISO 8601 de début de la période de facturation en cours |
| `current_period_ends_at` | TIMESTAMP | Horodatage ISO 8601 de fin de la période de facturation en cours |
| `next_assessment_at` | TIMESTAMP | Horodatage ISO 8601 de la prochaine facturation planifiée |
| `activated_at` | TIMESTAMP | Horodatage ISO 8601 de la première activation de l'abonnement |
| `created_at` | TIMESTAMP | Horodatage ISO 8601 de création de l'abonnement |
| `updated_at` | TIMESTAMP | Horodatage ISO 8601 de la dernière mise à jour de l'abonnement |
| `canceled_at` | TIMESTAMP | Horodatage ISO 8601 de résiliation de l'abonnement (null si non résilié) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `balance_in_cents` | INTEGER | Solde restant dû en centimes |
| `total_revenue_in_cents` | INTEGER | Chiffre d'affaires total encaissé sur toute la durée de cet abonnement, en centimes |
| `product_price_in_cents` | INTEGER | Prix actuel du produit en centimes |

</details>

## Tables de faits

### Invoices

Factures Chargify quotidiennes avec montants, statut de paiement et détails de facturation.

Table: `invoices`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `uid` (clé) | STRING | Identifiant unique de la facture sous forme de chaîne (par exemple inv_8hr3546h3bhq) |
| `subscription_id` | INTEGER | Identifiant de l'abonnement concerné par cette facture |
| `customer_id` | INTEGER | Identifiant du client auquel appartient cette facture |
| `number` | STRING | Numéro de facture lisible |
| `status` | STRING | Statut de paiement de la facture (draft, open, paid, voided, canceled) |
| `issue_date` | DATE | Date d'émission de la facture (YYYY-MM-DD) |
| `due_date` | DATE | Date d'échéance du paiement (YYYY-MM-DD) |
| `currency` | STRING | Code devise ISO 4217 de cette facture |
| `collection_method` | STRING | Mode d'encaissement de la facture (automatic, remittance) |
| `created_at` | TIMESTAMP | Horodatage ISO 8601 de création de la facture |
| `updated_at` | TIMESTAMP | Horodatage ISO 8601 de la dernière mise à jour de la facture |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_amount` | FLOAT | Montant total de la facture sous forme de chaîne décimale (par ex. '29.90') |
| `paid_amount` | FLOAT | Montant déjà encaissé, sous forme de chaîne décimale |
| `amount_remaining` | FLOAT | Solde restant dû en chaîne décimale |
| `tax_amount` | FLOAT | Part de taxe de la facture sous forme de chaîne décimale |

</details>

### Transactions

Transactions financières Chargify quotidiennes (paiements, remboursements, crédits) avec montants et statut.

Table: `transactions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant entier unique de la transaction |
| `subscription_id` | INTEGER | Identifiant de l'abonnement auquel appartient cette transaction |
| `type` | STRING | Type de transaction (Payment, Refund, Adjustment, etc.) |
| `kind` | STRING | Nature de la transaction (baseline, initial, trial, etc.) |
| `success` | BOOLEAN | Indique si la transaction a réussi |
| `memo` | STRING | Description ou mémo associé à la transaction |
| `product_id` | INTEGER | Identifiant du produit associé à cette transaction |
| `gateway_transaction_id` | STRING | Identifiant de transaction de la passerelle de paiement externe |
| `created_at` | TIMESTAMP | Horodatage ISO 8601 de création de la transaction |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount_in_cents` | INTEGER | Montant de la transaction en centimes (positif pour les débits, négatif pour les crédits) |
| `ending_balance_in_cents` | INTEGER | Solde de l'abonnement après cette transaction, en centimes |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3, 5 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3, 6, 12 mois ou dates personnalisées |

***

## Notes

* Les montants des factures sont des valeurs décimales (par exemple `29.90`) ; les montants des abonnements et des transactions (`*_in_cents`) sont en **centimes**.
* Les Invoices sont filtrées par date d'émission et les Transactions par date de création ; Customers et Subscriptions sont des listes complètes.
