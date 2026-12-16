---
description: 'Connectez Chargebee à QUANTI: en suivant notre guide de configuration.'
---

# Chargebee

{% hint style="info" %}
Synchronisez vos données de facturation d'abonnements Chargebee (clients, abonnements, factures, plans) dans votre data warehouse pour analyser vos revenus et vos clients.
{% endhint %}

***

## Prérequis

* Un site **Chargebee** avec accès à **Settings > Configure Chargebee > API Keys and Webhooks**.

***

## Authentification

Le connecteur utilise une **API key**. Vous renseignez deux champs :

* **API Key** : générée dans la console d'administration Chargebee, sous **Settings > Configure Chargebee > API Keys and Webhooks**.
* **Site Name** : le sous-domaine de votre site Chargebee (par exemple `my-company` pour `my-company.chargebee.com`).

***

## Instructions de configuration

{% stepper %}
{% step %}
**Générez une clé API**

Dans Chargebee, allez dans **Settings > Configure Chargebee > API Keys and Webhooks** et générez une clé API.
{% endstep %}

{% step %}
**Saisissez vos identifiants**

Saisissez l'**API Key** et votre **Site Name**.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser : clients, abonnements, factures et plans.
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
        STRING id PK
        STRING email
        STRING currency_code
    }
    subscriptions {
        STRING id PK
        STRING customer_id
        STRING status
        INTEGER mrr
    }
    invoices {
        STRING id PK
        STRING customer_id
        STRING subscription_id
        INTEGER date
        INTEGER total
    }
    plans {
        STRING id PK
        STRING name
        INTEGER price
    }
    customers ||--o{ subscriptions : "owns"
    customers ||--o{ invoices : "billed"
    subscriptions ||--o{ invoices : "generates"
```

***

## Rapports disponibles

### Customers

Liste complète des clients Chargebee avec leurs attributs de facturation et de compte.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique du client (clé primaire) |
| `first_name` | STRING | Prénom du client |
| `last_name` | STRING | Nom de famille du client |
| `email` | STRING | Adresse e-mail du client |
| `phone` | STRING | Numéro de téléphone du client |
| `company` | STRING | Nom de l'entreprise associée au client |
| `auto_collection` | STRING | Indique si les montants sont encaissés automatiquement (on/off) |
| `net_term_days` | INTEGER | Délai de paiement net en jours |
| `currency_code` | STRING | Code de devise ISO 4217 du client |
| `taxability` | STRING | Statut fiscal du client (taxable/exempt) |
| `created_at` | INTEGER | Horodatage Unix de la création du client |
| `updated_at` | INTEGER | Horodatage Unix de la dernière mise à jour du client |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `promotional_credits` | INTEGER | Solde des crédits promotionnels, dans la plus petite unité de la devise |
| `unbilled_charges` | INTEGER | Total des montants non facturés, dans la plus petite unité de la devise |
| `refundable_credits` | INTEGER | Total des crédits remboursables, dans la plus petite unité de la devise |
| `excess_payments` | INTEGER | Total des trop-perçus, dans la plus petite unité de la devise |

### Subscriptions

Liste complète des abonnements Chargebee avec le statut, le cycle de facturation et les métriques de revenus.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de l'abonnement (clé primaire) |
| `customer_id` | STRING | Identifiant du client titulaire de cet abonnement |
| `currency_code` | STRING | Code de devise ISO 4217 de l'abonnement |
| `status` | STRING | Statut de l'abonnement (future/in_trial/active/non_renewing/paused/cancelled/transferred) |
| `billing_period` | INTEGER | Durée du cycle de facturation |
| `billing_period_unit` | STRING | Unité de la période de facturation (day/week/month/year) |
| `current_term_start` | INTEGER | Horodatage Unix du début de la période de facturation en cours |
| `current_term_end` | INTEGER | Horodatage Unix de la fin de la période de facturation en cours |
| `next_billing_at` | INTEGER | Horodatage Unix de la prochaine date de facturation prévue |
| `has_scheduled_changes` | BOOLEAN | Indique si l'abonnement a des modifications planifiées en attente |
| `created_at` | INTEGER | Horodatage Unix de la création de l'abonnement |
| `updated_at` | INTEGER | Horodatage Unix de la dernière mise à jour de l'abonnement |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `mrr` | INTEGER | Revenu récurrent mensuel, dans la plus petite unité de la devise |
| `total_dues` | INTEGER | Total des sommes restant dues, dans la plus petite unité de la devise |

### Invoices

Factures Chargebee quotidiennes avec les montants, le statut et les détails de paiement.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la facture (clé primaire) |
| `customer_id` | STRING | Identifiant du client auquel cette facture appartient |
| `subscription_id` | STRING | Identifiant de l'abonnement concerné par cette facture (null pour les factures consolidées) |
| `status` | STRING | Statut de la facture (paid/posted/payment_due/not_paid/voided/pending) |
| `date` | INTEGER | Horodatage Unix de la date du document de facture |
| `due_date` | INTEGER | Horodatage Unix de la date d'échéance du paiement |
| `currency_code` | STRING | Code de devise ISO 4217 de cette facture |
| `recurring` | BOOLEAN | Indique si la facture est liée à un abonnement |
| `dunning_status` | STRING | État des relances de paiement pour les factures en retard |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total` | INTEGER | Montant total de la facture, dans la plus petite unité de la devise (par exemple les centimes) |
| `sub_total` | INTEGER | Somme des lignes avant taxes, dans la plus petite unité de la devise |
| `tax` | INTEGER | Montant total des taxes, dans la plus petite unité de la devise |
| `amount_paid` | INTEGER | Montant déjà encaissé, dans la plus petite unité de la devise |
| `amount_due` | INTEGER | Solde restant dû, dans la plus petite unité de la devise |
| `credits_applied` | INTEGER | Total des crédits appliqués à cette facture, dans la plus petite unité de la devise |

### Plans

Liste des plans de facturation Chargebee avec les détails de prix et de période.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique du plan (clé primaire) |
| `name` | STRING | Nom d'affichage du plan |
| `currency_code` | STRING | Code de devise ISO 4217 du plan |
| `period` | INTEGER | Fréquence de facturation (nombre de period_units entre deux facturations) |
| `period_unit` | STRING | Unité de la période de facturation (day/week/month/year) |
| `pricing_model` | STRING | Modèle de tarification (flat_fee/per_unit/tiered/volume/stairstep) |
| `trial_period` | INTEGER | Durée de l'essai gratuit |
| `trial_period_unit` | STRING | Unité de la période d'essai (day/month) |
| `status` | STRING | Statut du plan (active/archived/deleted) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `price` | INTEGER | Prix du plan, dans la plus petite unité de la devise |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3 ou 5 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3, 6 ou 12 mois, ou dates personnalisées |

***

## Notes

* Les montants sont exprimés dans la **plus petite unité de la devise** (par exemple les centimes) : divisez par 100 pour une devise à deux décimales.
* Les dates sont stockées sous forme d'**horodatages Unix** (INTEGER), tels que Chargebee les renvoie.
* Invoices est filtré par date de facture (`date`) ; Customers, Subscriptions et Plans sont des listes complètes.
