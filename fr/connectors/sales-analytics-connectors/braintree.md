---
description: 'Connectez Braintree à QUANTI: en suivant notre guide de configuration'
---

# Braintree

{% hint style="info" %}
Synchronisez vos données de paiement Braintree (transactions et litiges) dans votre data warehouse pour analyser les transactions et les litiges.
{% endhint %}

***

## Prérequis

* Un accès au Control Panel Braintree, pour copier votre Merchant ID et vos clés API.

***

## Authentification

Le connecteur utilise vos **Merchant ID**, **Public Key** et **Private Key** Braintree, pour l'environnement **Production** ou **Sandbox**.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Copiez vos identifiants API**

Connectez-vous au Control Panel Braintree. Copiez votre **Merchant ID** depuis **Settings > Business**, puis votre **Public Key** et votre **Private Key** depuis **Settings > API > API Keys** (cliquez sur **View** pour la clé privée).
{% endstep %}

{% step %}
**Saisissez vos identifiants**

Saisissez les trois valeurs et sélectionnez votre **Environment** (Production ou Sandbox).
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    transactions {
        STRING id PK
        TIMESTAMP created_at
        STRING status
        STRING amount_value
        STRING order_id
    }
    disputes {
        STRING id PK
        DATE received_date
        STRING status
        STRING transaction_id
    }
    transactions ||--o{ disputes : "disputed by"
```

***

## Rapports disponibles

### Transactions

Transactions de paiement traitées par Braintree, synchronisées par date de création.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la transaction, identifiant global GraphQL (clé primaire) |
| `legacy_id` | STRING | Ancien identifiant de la transaction (format de l'API REST) |
| `amount_value` | STRING | Montant de la transaction sous forme de chaîne (par exemple '10.00') |
| `amount_currency_iso_code` | STRING | Code devise ISO 4217 du montant de la transaction |
| `status` | STRING | Statut de la transaction (par exemple AUTHORIZED, SETTLED, VOIDED, FAILED) |
| `created_at` | TIMESTAMP | Horodatage ISO 8601 de la création de la transaction |
| `order_id` | STRING | Identifiant de commande fourni par le marchand |
| `merchant_account_id` | STRING | Identifiant du compte marchand associé à la transaction |
| `channel_id` | STRING | Identifiant du canal utilisé pour créer la transaction |
| `processor_response_code` | STRING | Ancien code de réponse du processeur de paiement (par exemple '1000' pour Approved) |
| `processor_response_message` | STRING | Message de réponse du processeur de paiement, lisible par un humain |

### Disputes

Litiges de paiement (chargebacks) ouverts sur des transactions, synchronisés par date de réception.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique du litige, identifiant global GraphQL (clé primaire) |
| `legacy_id` | STRING | Ancien identifiant du litige (format de l'API REST) |
| `amount_disputed_value` | STRING | Montant contesté sous forme de chaîne (par exemple '25.00') |
| `amount_disputed_currency` | STRING | Code devise ISO 4217 du montant contesté |
| `amount_won_value` | STRING | Montant récupéré par le marchand, sous forme de chaîne |
| `status` | STRING | Statut actuel du litige (par exemple OPEN, WON, LOST, ACCEPTED) |
| `reason` | STRING | Code de motif du litige (par exemple FRAUD, NOT_RECOGNIZED, CREDIT_NOT_PROCESSED) |
| `received_date` | DATE | Date à laquelle le litige a été reçu de l'émetteur de la carte (YYYY-MM-DD) |
| `reply_by_date` | DATE | Date limite pour soumettre des preuves ou accepter le litige (YYYY-MM-DD) |
| `created_at` | TIMESTAMP | Horodatage ISO 8601 de la création de l'enregistrement du litige |
| `updated_at` | TIMESTAMP | Horodatage ISO 8601 de la dernière mise à jour de l'enregistrement du litige |
| `case_number` | STRING | Numéro de dossier du litige chez l'émetteur de la carte |
| `transaction_id` | STRING | Identifiant de la transaction d'origine, à joindre avec `transactions.id` |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3, 5 jours |
| **Chargement de l'historique** | Jusqu'à 365 jours | 3, 6, 12 mois ou dates personnalisées |

***

## Notes

* Les montants (`amount_value`, `amount_disputed_value`, `amount_won_value`) sont stockés sous forme de texte (STRING). Convertissez-les en type numérique avant de les agréger.
