---
description: "Connectez Pennylane à QUANTI: via l'API REST publique en suivant notre guide de configuration"
---

# Pennylane API

{% hint style="info" %}
Ce connecteur utilise l'[API REST publique de Pennylane](https://pennylane.readme.io/docs/oauth-20-walkthrough) avec une authentification **OAuth2**. Il est distinct du connecteur **Pennylane** (qui utilise Redshift Data Sharing) et s'adresse aux clients qui préfèrent un accès par API ou qui en ont besoin. Une connexion = une société Pennylane.
{% endhint %}

***

## Vue d'ensemble

Le connecteur Pennylane API centralise vos données comptables et financières dans votre data warehouse. Il couvre l'ensemble du périmètre comptable accessible via l'API REST de Pennylane : écritures comptables, factures, transactions bancaires, clients, fournisseurs, comptes bancaires, exercices fiscaux et tags analytiques.

Les données sont réparties en deux types :

* **Tables de dimensions** (append-only) : données de référence récupérées en intégralité à chaque exécution : `companies`, `fiscal_years`, `customers`, `suppliers`, `bank_accounts`, `tags`
* **Tables de transactions** (delete-insert sur `_quanti_date`) : données de faits récupérées jour par jour à l'aide d'une fenêtre de rattrapage (lookback window) : `bank_transactions`, `customer_invoices`, `supplier_invoices`, `general_ledger`, `analytical_ledger`

{% hint style="warning" %}
**La sémantique de `_quanti_date` diffère de celle du connecteur Pennylane (Redshift).** Sur ce connecteur, `_quanti_date` correspond à la **date comptable ou d'émission** (le champ de date utilisé comme filtre de l'API), et non à l'horodatage de création de l'enregistrement. Une migration depuis le connecteur Redshift peut produire des trous ou des chevauchements dans les données historiques des tables d'écritures et de factures.
{% endhint %}

***

## Modèle de données

<a href="https://dbdiagram.io/e/6aa01a38ff72c756bc0c4146/6aa01a71ff72c756bc0c45d2" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

```mermaid
erDiagram
    companies {
        int id PK
        string name
        string registration_number
    }
    fiscal_years {
        int id PK
        date start_date
        date end_date
        string status
        timestamp created_at
        timestamp updated_at
    }
    customers {
        int id PK
        string name
        string customer_type
        int ledger_account_id
        string country_alpha2
        timestamp created_at
        timestamp updated_at
    }
    suppliers {
        int id PK
        string name
        int ledger_account_id
        string country_alpha2
        timestamp created_at
        timestamp updated_at
    }
    bank_accounts {
        int id PK
        string name
        string currency
        float balance
        int journal_id
        int ledger_account_id
        timestamp created_at
        timestamp updated_at
    }
    tags {
        int analytical_ledger_id FK
        string tag_label
        string tag_group
        float tag_weight
    }
    bank_transactions {
        int id PK
        date execution_date
        float amount
        string currency
        int bank_account_id FK
        int customer_id FK
        int supplier_id FK
        timestamp created_at
        timestamp updated_at
    }
    customer_invoices {
        int id PK
        date issue_date
        date deadline
        int customer_id FK
        float amount
        string status
        timestamp created_at
        timestamp updated_at
    }
    supplier_invoices {
        int id PK
        date issue_date
        date deadline
        int supplier_id FK
        float amount
        string payment_status
        timestamp created_at
        timestamp updated_at
    }
    general_ledger {
        int id PK
        date date
        float debit
        float credit
        string plan_item_number
        string journal_code
        int document_id
        timestamp document_created_at
        timestamp document_updated_at
    }
    analytical_ledger {
        int id PK
        date date
        float debit
        float credit
        string plan_item_number
        string journal_code
        int document_id
        string analytical_code
        date fiscal_start_date
        date fiscal_end_date
    }

    bank_accounts ||--o{ bank_transactions : "bank_account_id"
    customers ||--o{ bank_transactions : "customer_id"
    suppliers ||--o{ bank_transactions : "supplier_id"
    customers ||--o{ customer_invoices : "customer_id"
    suppliers ||--o{ supplier_invoices : "supplier_id"
    analytical_ledger ||--o{ tags : "analytical_ledger_id"
    fiscal_years ||--o{ analytical_ledger : "fiscal dates"
```

***

## Prérequis

* Un **compte Pennylane** actif avec au moins une société configurée
* Un rôle utilisateur **Administrator** ou **Accountant** dans la société cible

Aucun jeton d'API ni aucune génération manuelle d'identifiants n'est nécessaire : l'authentification est gérée via OAuth2.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez votre compte Pennylane**

Cliquez sur **Continue with Pennylane**. Vous serez redirigé vers Pennylane pour autoriser QUANTI: à accéder à vos données comptables en lecture seule.

QUANTI: demande les scopes suivants : `fiscal_years`, `customers`, `suppliers`, `bank_accounts`, `transactions`, `customer_invoices`, `supplier_invoices`, `ledger_entries`, `journals`, `categories`, tous en lecture seule.

{% hint style="info" %}
**Rotation du refresh token** : Pennylane invalide le refresh token à chaque utilisation et en émet un nouveau. QUANTI: enregistre automatiquement le nouveau jeton après chaque renouvellement : aucune nouvelle autorisation manuelle n'est nécessaire tant que des exécutions ont lieu au moins une fois tous les 90 jours.
{% endhint %}
{% endstep %}

{% step %}
**Sélectionnez vos pre-built reports**

Choisissez les tables à activer. Vous pouvez activer tous les rapports ou ne sélectionner que ceux qui concernent votre cas d'usage. Consultez la section [Pre-built reports](#pre-built-reports) pour une description de chaque table.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez au connecteur un nom unique au sein de votre projet QUANTI:, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

## Pre-built reports

Le connecteur fournit **11 tables**, réparties entre tables de dimensions et tables de transactions.

### Tables de référence (append-only)

Les données de référence sont toujours récupérées en intégralité : il n'y a pas de filtre de date sur ces points d'entrée (endpoints).

#### `companies`

La société Pennylane à laquelle la connexion est rattachée. Alimentée à partir de `GET /me` : l'API publique de Pennylane n'a pas de point d'entrée de liste ou de détail des sociétés, cette table ne contient donc que les trois champs exposés sur la société de l'utilisateur courant.

| Champ | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant de la société (quantiId) |
| `name` | STRING | Dénomination légale de la société |
| `registration_number` | STRING | SIREN/SIRET ou équivalent local |

#### `fiscal_years`

Périodes d'exercice fiscal définies dans Pennylane. Servent de référence pour limiter les rapports comptables à un exercice ouvert ou clôturé.

| Champ | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant de l'exercice fiscal (quantiId) |
| `start_date` | DATE | Date de début de l'exercice fiscal |
| `end_date` | DATE | Date de fin de l'exercice fiscal |
| `status` | STRING | `open`, `reopen`, `closed` ou `frozen` |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### `customers`

Toutes les fiches clients déclarées dans Pennylane, récupérées en intégralité à chaque exécution.

| Champ | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant du client (quantiId) |
| `name` | STRING | Nom du client |
| `customer_type` | STRING | `company` ou `individual` |
| `ledger_account_id` | INTEGER | Identifiant du compte comptable lié |
| `registration_number` | STRING | SIREN/SIRET ou équivalent |
| `vat_number` | STRING | Numéro de TVA |
| `postal_code` | STRING | Code postal de l'adresse de facturation |
| `city` | STRING | Ville de l'adresse de facturation |
| `country_alpha2` | STRING | Pays de l'adresse de facturation (ISO 3166-1 alpha-2) |
| `external_reference` | STRING | Référence vers un système externe (CRM, ERP…) |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### `suppliers`

Toutes les fiches fournisseurs déclarées dans Pennylane, récupérées en intégralité à chaque exécution.

| Champ | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant du fournisseur (quantiId) |
| `name` | STRING | Nom du fournisseur |
| `ledger_account_id` | INTEGER | Identifiant du compte comptable lié |
| `registration_number` | STRING | SIREN/SIRET ou équivalent |
| `vat_number` | STRING | Numéro de TVA |
| `postal_code` | STRING | Code postal de l'adresse postale |
| `city` | STRING | Ville de l'adresse postale |
| `country_alpha2` | STRING | Pays de l'adresse postale (ISO 3166-1 alpha-2) |
| `external_reference` | STRING | Référence vers un système externe |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### `bank_accounts`

Tous les comptes bancaires reliés à Pennylane, récupérés en intégralité à chaque exécution. Le champ `balance` reflète le solde courant au moment de la synchronisation.

| Champ | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant du compte bancaire (quantiId) |
| `name` | STRING | Nom du compte bancaire |
| `currency` | STRING | Devise du compte (ISO 4217) |
| `balance` | FLOAT | Solde courant du compte |
| `bank_establishment_id` | INTEGER | Identifiant de l'établissement bancaire |
| `journal_id` | INTEGER | Identifiant du journal lié |
| `ledger_account_id` | INTEGER | Identifiant du compte comptable lié |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### `tags`

Affectations de tags analytiques sur les lignes d'écritures comptables, une ligne par `(line, tag)`. Une même ligne peut porter plusieurs tags analytiques pondérés : cette table en expose la ventilation complète. Utilisez `analytical_ledger.analytical_code` pour le tag principal uniquement.

Récupération incrémentale : les nouvelles lignes depuis `startDate` sont ajoutées à chaque exécution (pas de rechargement complet).

| Champ | Type | Description |
|---|---|---|
| `analytical_ledger_id` | INTEGER | Ligne d'écriture comptable à laquelle ce tag appartient (quantiId, composite avec `tag_label` + `tag_group` + `tag_weight`) |
| `tag_label` | STRING | Libellé du tag analytique (composante du quantiId) |
| `tag_group` | STRING | Libellé du groupe de tags analytiques, résolu à partir du dictionnaire `category_groups` (composante du quantiId) |
| `tag_weight` | FLOAT | Part du montant de la ligne affectée à ce tag, entre 0 et 1 (composante du quantiId) |

***

### Tables de transactions (delete-insert sur `_quanti_date`)

Les tables de transactions sont partitionnées par date et rafraîchies à l'aide d'une fenêtre de rattrapage. La colonne `_quanti_date` correspond à la **date comptable ou d'émission** utilisée comme filtre de l'API, et non à l'horodatage de création de l'enregistrement.

#### `bank_transactions`

Transactions bancaires de tous les comptes bancaires connectés. `_quanti_date` = `execution_date` (date de la transaction telle qu'enregistrée par la banque).

| Champ | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant de la transaction (quantiId) |
| `execution_date` | DATE | Date de la transaction (`_quanti_date`) |
| `label` | STRING | Libellé de la transaction |
| `amount` | FLOAT | Montant de la transaction dans la devise du compte (positif = crédit, négatif = débit) |
| `currency` | STRING | Devise du compte (ISO 4217) |
| `currency_amount` | FLOAT | Montant dans la devise d'origine de la transaction (pour les transactions en devise étrangère) |
| `outstanding_balance` | FLOAT | Solde du compte bancaire après cette transaction |
| `bank_account_id` | INTEGER | Identifiant du compte bancaire, à joindre avec `bank_accounts.id` |
| `customer_id` | INTEGER | Identifiant du client rapproché, si Pennylane a rapproché cette transaction, à joindre avec `customers.id` |
| `supplier_id` | INTEGER | Identifiant du fournisseur rapproché, si Pennylane a rapproché cette transaction, à joindre avec `suppliers.id` |
| `archived_at` | TIMESTAMP | Horodatage de l'archivage, null si non archivée |
| `created_at` | TIMESTAMP | Horodatage de création de l'enregistrement |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### `customer_invoices`

Factures émises à destination des clients. `_quanti_date` = `issue_date` (la date de la facture, et non la date de création dans Pennylane).

| Champ | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant de la facture (quantiId) |
| `issue_date` | DATE | Date d'émission de la facture (`_quanti_date`) |
| `deadline` | DATE | Échéance de paiement |
| `customer_id` | INTEGER | Identifiant du client, à joindre avec `customers.id` |
| `invoice_number` | STRING | Numéro de facture tel qu'affiché dans Pennylane |
| `label` | STRING | Libellé de la facture |
| `amount` | FLOAT | Montant total de la facture, TTC, en `currency` |
| `tax` | FLOAT | Montant total des taxes |
| `currency` | STRING | Devise de la facture (ISO 4217) |
| `status` | STRING | Statut de la facture : `draft`, `pending`, `paid`, `partially_paid`, `late`, `cancelled` |
| `is_paid` | BOOLEAN | Indique si la facture est entièrement payée |
| `is_draft` | BOOLEAN | Indique si la facture est encore un brouillon |
| `outstanding_balance` | FLOAT | Montant restant à payer, TTC |
| `external_reference` | STRING | Référence vers un système externe (identifiant de commande, affaire CRM…) |
| `created_at` | TIMESTAMP | Horodatage de création de l'enregistrement |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

{% hint style="info" %}
`amount` est toujours exprimé dans la `currency` de la facture. L'API Pennylane n'expose pas de montant converti en EUR pour les factures en devise étrangère : pour une analyse multidevise, appliquez votre propre conversion de taux de change.
{% endhint %}

#### `supplier_invoices`

Factures reçues des fournisseurs. `_quanti_date` = `issue_date` (la date de la facture).

| Champ | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant de la facture (quantiId) |
| `issue_date` | DATE | Date d'émission de la facture (`_quanti_date`) |
| `deadline` | DATE | Échéance de paiement |
| `supplier_id` | INTEGER | Identifiant du fournisseur, à joindre avec `suppliers.id` |
| `invoice_number` | STRING | Numéro de facture |
| `amount` | FLOAT | Montant total de la facture, TTC, en `currency` |
| `tax` | FLOAT | Montant total des taxes |
| `currency` | STRING | Devise de la facture (ISO 4217) |
| `payment_status` | STRING | `to_be_paid`, `paid` ou valeur similaire |
| `is_paid` | BOOLEAN | Indique si la facture est entièrement payée |
| `outstanding_balance` | FLOAT | Montant restant à payer, TTC |
| `source` | STRING | Canal d'import : `dropbox`, `email`, `manual`, etc. |
| `external_reference` | STRING | Référence vers un système externe |
| `created_at` | TIMESTAMP | Horodatage de création de l'enregistrement |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### `general_ledger`

Toutes les lignes d'écritures de journal au niveau le plus fin, jointes à leurs écritures comptables parentes et au dictionnaire des journaux. `_quanti_date` = `date` (la date comptable de la ligne).

La table est construite par QUANTI: en joignant trois ressources de l'API : `ledger_entry_lines` (données des lignes), `ledger_entries` (en-tête du document parent) et `journals` (cache résolu en mémoire). Les champs sans équivalent dans l'API (`thirdparty_*`, `created_by`, `lettering`) sont volontairement absents : voir plus bas la note sur les connecteurs Pennylane et Redshift.

| Champ | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant de la ligne d'écriture comptable (quantiId) |
| `date` | DATE | Date comptable (`_quanti_date`) |
| `label` | STRING | Libellé de la ligne |
| `debit` | FLOAT | Montant au débit (0 s'il s'agit d'une ligne au crédit) |
| `credit` | FLOAT | Montant au crédit (0 s'il s'agit d'une ligne au débit) |
| `plan_item_number` | STRING | Numéro de compte du plan comptable (Plan Comptable), par exemple `411000` |
| `journal_code` | STRING | Code du journal, résolu à partir du dictionnaire des journaux, par exemple `VT`, `ACH` |
| `journal_label` | STRING | Libellé du journal, résolu à partir du dictionnaire des journaux |
| `document_id` | INTEGER | Identifiant de l'écriture comptable parente : relie les lignes d'une même pièce comptable |
| `document_label` | STRING | Libellé de l'écriture comptable parente (en-tête du document) |
| `invoice_number` | STRING | Numéro de la facture associée, si cette écriture est liée à une facture |
| `fec_pieceref` | STRING | Référence de pièce FEC (`piece_number`), utilisée pour l'export réglementaire français (FEC) |
| `invoice_link` | STRING | URL du document joint (PDF de facture ou reçu), le cas échéant |
| `document_created_at` | TIMESTAMP | Horodatage de création de l'écriture comptable parente |
| `document_updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour de l'écriture comptable parente |

#### `analytical_ledger`

Toutes les lignes d'écritures de journal, enrichies de leur **tag analytique principal** et des bornes de leur exercice fiscal. Structure identique à celle de `general_ledger`, avec trois colonnes supplémentaires. `_quanti_date` = `date`.

Pour les lignes portant plusieurs tags analytiques, seul `categories[0]` (le tag principal) est exposé ici : utilisez la table `tags` pour la ventilation complète de tous les tags avec leurs pondérations.

| Champ | Type | Description |
|---|---|---|
| *(tous les champs de `general_ledger`)* | - | Mêmes colonnes que `general_ledger` |
| `analytical_code` | STRING | Code du tag analytique principal (`categories[0].analytical_code`), null si aucun tag n'est affecté |
| `fiscal_start_date` | DATE | Date de début de l'exercice fiscal contenant cette écriture |
| `fiscal_end_date` | DATE | Date de fin de l'exercice fiscal contenant cette écriture |

{% hint style="warning" %}
**`general_ledger` et `analytical_ledger` : les modifications d'écritures existantes ne sont pas resynchronisées automatiquement**

La date comptable (`date`) utilisée comme `_quanti_date` est fixée à la création de l'écriture et **ne change pas** lorsque l'écriture est modifiée par la suite (correction, reclassement, lettrage…). Si la date comptable de l'écriture modifiée se situe en dehors de la fenêtre de rattrapage en cours, la modification ne sera pas capturée par la prochaine exécution incrémentale.

Pour capturer les mises à jour d'écritures existantes, allez dans l'onglet **Historical data** du connecteur et lancez un rechargement sur la période concernée.
{% endhint %}

***

## Pennylane API ou Pennylane (Redshift)

QUANTI: propose deux connecteurs Pennylane. Choisissez selon votre configuration :

| | **Pennylane API** (ce connecteur) | **Pennylane** (Redshift) |
|---|---|---|
| Authentification | OAuth2 | Identifiants Redshift Data Sharing |
| Tables | 11 | 13 |
| Tables manquantes | `company_users`, `tax_declarations` | - |
| `_quanti_date` sur les écritures/factures | Date comptable / d'émission | Date de création de l'enregistrement |
| Nombre de champs | Moins élevé (la surface de l'API est limitée) | Plus élevé (schéma Redshift complet) |

`company_users` et `tax_declarations` ne sont pas disponibles sur ce connecteur : l'API publique de Pennylane n'expose pas les points d'entrée correspondants.

***

## Planification

| Paramètre | Options |
|---|---|
| **Fréquence** | Quotidienne (recommandé) ou hebdomadaire |
| **Fenêtre de rattrapage** | 1, 3, 5, 7, 14, 30 ou 90 jours (par défaut : **30 jours**) |
| **Chargement de l'historique** | Jusqu'à 3 ans (options rapides de 3, 6 ou 12 mois, ou plage de dates personnalisée) |

{% hint style="info" %}
Une fenêtre de rattrapage de 30 jours est recommandée pour capturer les factures et les écritures comptables saisies ou modifiées après leur date comptable (par exemple une facture de janvier saisie en février).

Les tables de dimensions (`companies`, `fiscal_years`, `customers`, `suppliers`, `bank_accounts`) sont toujours récupérées en intégralité, quelle que soit la fenêtre de rattrapage.
{% endhint %}

***

## Dépannage

<details>

<summary>L'authentification échoue après plusieurs semaines : "invalid_grant" ou erreur de jeton</summary>

Le refresh token OAuth est valable 90 jours à compter de sa dernière utilisation. Si aucune synchronisation n'a eu lieu pendant plus de 90 jours, le jeton a expiré et ne peut pas être renouvelé automatiquement. Allez dans l'onglet **Settings** du connecteur, déconnectez-vous, puis reconnectez-vous via **Continue with Pennylane** pour obtenir un nouveau jeton.

</details>

<details>

<summary>Des données d'écritures ou de factures manquent sur une plage de dates précise</summary>

Le connecteur récupère les données par date comptable/d'émission à l'aide de la fenêtre de rattrapage. Si une écriture a été créée dans Pennylane après sa date comptable (par exemple une écriture antidatée), elle n'apparaîtra que dans une exécution qui couvre cette date comptable. Étendez la fenêtre de rattrapage à 90 jours et déclenchez une synchronisation manuelle, ou utilisez le chargement de l'historique pour récupérer à nouveau la plage de dates concernée.

</details>

<details>

<summary>Une modification d'une écriture comptable existante n'apparaît pas dans BigQuery</summary>

La date comptable (`date`) est fixée à la création de l'écriture et ne change pas lorsqu'une écriture est modifiée par la suite dans Pennylane. Si la date comptable de l'écriture se situe en dehors de la fenêtre de rattrapage en cours, la mise à jour ne sera pas prise en compte par la prochaine synchronisation incrémentale, même si la modification est récente.

Pour capturer la modification, lancez un **rechargement de l'historique** couvrant la période à laquelle l'écriture est datée, depuis l'onglet **Historical data** du connecteur.

</details>

<details>

<summary>Certains champs disponibles dans le connecteur Pennylane (Redshift) sont absents ici</summary>

L'API publique de Pennylane n'expose pas tous les champs disponibles via Redshift Data Sharing. Les champs manquants comprennent `thirdparty_*`, `created_by`, `lettering` sur les tables d'écritures, ainsi que la plupart des métadonnées de la société. Ils seront ajoutés si Pennylane étend son API publique. Si vous avez besoin de ces champs dès aujourd'hui, utilisez plutôt le connecteur Pennylane (Redshift).

</details>

<details>

<summary>Écart entre les totaux de `general_ledger` et les rapports Pennylane</summary>

Vérifiez que la plage de dates de votre requête porte bien sur le champ `date` (date comptable), et non sur `document_created_at`. Contrairement au connecteur Redshift, `_quanti_date` est ici la date comptable. Vérifiez aussi que la fenêtre de rattrapage est assez large pour capturer les écritures antidatées saisies après votre dernière synchronisation.

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://docs.quanti.io

</details>
