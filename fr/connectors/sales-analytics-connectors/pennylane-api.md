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

* **Tables de dimensions** (append-only) : données de référence récupérées en intégralité à chaque exécution : `companies`, `fiscal_years`, `customers`, `suppliers`, `bank_accounts`, `quotes`, `tags` (`quotes` est remplacée en intégralité à chaque exécution, et non en append)
* **Tables de transactions** (delete-insert sur `_quanti_date`) : données de faits récupérées jour par jour à l'aide d'une fenêtre de rattrapage (lookback window) : `bank_transactions`, `customer_invoices`, `customer_invoice_lines`, `supplier_invoices`, `general_ledger`, `analytical_ledger`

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
    quotes {
        int id PK
        string quote_number
        date quote_date
        date expiry_date
        int customer_id FK
        float amount
        string status
        timestamp created_at
        timestamp updated_at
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
        int quote_id FK
        float amount
        string status
        timestamp created_at
        timestamp updated_at
    }
    customer_invoice_lines {
        int id PK
        int invoice_id FK
        date issue_date
        int product_id
        float quantity
        float amount
        date imputation_start_date
        date imputation_end_date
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
    customers ||--o{ quotes : "customer_id"
    customers ||--o{ customer_invoices : "customer_id"
    quotes ||--o{ customer_invoices : "quote_id"
    customer_invoices ||--o{ customer_invoice_lines : "invoice_id"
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

QUANTI: demande les scopes suivants : `fiscal_years`, `customers`, `suppliers`, `bank_accounts`, `transactions`, `customer_invoices`, `supplier_invoices`, `ledger_entries`, `journals`, `categories`, `quotes`, tous en lecture seule.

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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 13 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="info" %}
`amount` est toujours exprimé dans la `currency` de la facture. L'API Pennylane n'expose pas de montant converti en EUR pour les factures en devise étrangère : pour une analyse multidevise, appliquez votre propre conversion de taux de change.
{% endhint %}

{% hint style="warning" %}
**`general_ledger` et `analytical_ledger` : les modifications d'écritures existantes ne sont pas resynchronisées automatiquement**

La date comptable (`date`) utilisée comme `_quanti_date` est fixée à la création de l'écriture et **ne change pas** lorsque l'écriture est modifiée par la suite (correction, reclassement, lettrage…). Si la date comptable de l'écriture modifiée se situe en dehors de la fenêtre de rattrapage en cours, la modification ne sera pas capturée par la prochaine exécution incrémentale.

Pour capturer les mises à jour d'écritures existantes, allez dans l'onglet **Historical data** du connecteur et lancez un rechargement sur la période concernée.
{% endhint %}

## Tables de dimensions

### Bank accounts

Comptes bancaires liés à Pennylane. Comptes bancaires liés à Pennylane. Récupérés intégralement à chaque exécution : l'endpoint bank_accounts n'a aucun paramètre de filtre.

Table: `bank_accounts`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant du compte bancaire |
| `name` | STRING | Nom du compte bancaire |
| `currency` | STRING | Devise du compte |
| `bank_establishment_id` | INTEGER | Identifiant de l'établissement bancaire |
| `journal_id` | INTEGER | Identifiant du journal associé |
| `ledger_account_id` | INTEGER | Identifiant du compte comptable associé |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `balance` | FLOAT | Solde actuel du compte |

</details>

### Companies

Entité juridique de l'entreprise connectée. Identifier l'entreprise Pennylane à laquelle cette connexion est rattachée. L'API publique n'expose que le profil de l'entreprise courante via /me (id, nom, numéro d'immatriculation) ; elle n'a pas d'endpoint de détail ou de liste des entreprises, cette table est donc volontairement réduite par rapport à l'export 'companies' du Data Sharing.

Table: `companies`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant de l'entreprise |
| `name` | STRING | Raison sociale de l'entreprise |
| `registration_number` | STRING | Numéro d'immatriculation de l'entreprise (SIREN/SIRET ou équivalent local) |

</details>

### Customers

Données clients avec identification et localisation. Données clients avec identification et localisation. Récupérées intégralement à chaque exécution : l'endpoint customers n'a pas de filtre de date documenté.

Table: `customers`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant du client |
| `name` | STRING | Nom du client |
| `customer_type` | STRING | 'company' ou 'individual' |
| `ledger_account_id` | INTEGER | Identifiant du compte comptable associé |
| `registration_number` | STRING | Numéro d'immatriculation du client |
| `vat_number` | STRING | Numéro de TVA du client |
| `postal_code` | STRING | Code postal de l'adresse de facturation |
| `city` | STRING | Ville de l'adresse de facturation |
| `country_alpha2` | STRING | Pays de l'adresse de facturation (ISO alpha-2) |
| `external_reference` | STRING | Référence du système externe |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

</details>

### Fiscal years

Périodes des exercices fiscaux. Périodes des exercices fiscaux, pour borner les états comptables à un exercice clos ou ouvert.

Table: `fiscal_years`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant de l'exercice fiscal |
| `start_date` | DATE | Date de début de l'exercice fiscal |
| `end_date` | DATE | Date de fin de l'exercice fiscal |
| `status` | STRING | Statut de l'exercice fiscal : open, reopen, closed ou frozen |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

</details>

### Quotes

Devis clients avec statut et montants. Jointure avec customer_invoices sur customer_invoices.quote_id = quotes.id. Devis clients, pour suivre devis -> facture -> paiement via customer_invoices.quote_id. Récupérés en entier à chaque exécution : l'endpoint quotes ne filtre que sur id, customer_id et status.

Table: `quotes`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant du devis |
| `quote_number` | STRING | Numéro du devis |
| `label` | STRING | Libellé du devis |
| `external_reference` | STRING | Référence du système externe |
| `customer_id` | INTEGER | Identifiant du client |
| `quote_date` | DATE | Date d'émission du devis |
| `expiry_date` | DATE | Date d'expiration du devis |
| `status` | STRING | Statut du devis : pending, accepted, denied, invoiced, expired |
| `currency` | STRING | Devise du devis (ISO 4217) |
| `archived_at` | TIMESTAMP | Horodatage d'archivage, null si non archivé |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant total du devis, TTC, en euros |
| `currency_amount` | FLOAT | Montant total du devis, TTC, dans la devise du devis |
| `currency_amount_before_tax` | FLOAT | Montant HT du devis, dans la devise du devis |
| `tax` | FLOAT | Montant total des taxes |
| `currency_tax` | FLOAT | Montant total des taxes, dans la devise du devis |

</details>

### Suppliers

Entités juridiques des fournisseurs. Entités juridiques des fournisseurs. Récupérées en totalité à chaque exécution, l'endpoint suppliers n'ayant pas de filtre de date documenté.

Table: `suppliers`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant du fournisseur |
| `name` | STRING | Nom du fournisseur |
| `ledger_account_id` | INTEGER | Identifiant du compte comptable associé |
| `registration_number` | STRING | Numéro d'immatriculation du fournisseur |
| `vat_number` | STRING | Numéro de TVA du fournisseur |
| `postal_code` | STRING | Code postal de l'adresse postale |
| `city` | STRING | Ville de l'adresse postale |
| `country_alpha2` | STRING | Pays de l'adresse postale (ISO alpha-2) |
| `external_reference` | STRING | Référence du système externe |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |
| `due_date_delay` | INTEGER | Délai de paiement par défaut accordé par le fournisseur, en jours (ex. 30, 60). Appliqué selon due_date_rule. Null si non défini sur le fournisseur |
| `due_date_rule` | STRING | Mode de calcul de la date d'échéance à partir de due_date_delay : days (date de facture + N jours) ou days_or_end_of_month (N jours fin de mois). Null si non défini sur le fournisseur |
| `payment_method` | STRING | Mode de paiement par défaut du fournisseur : automatic_transfer, manual_transfer, automatic_debiting, bill_of_exchange, check, cash, card ou other. Null si non défini sur le fournisseur |

</details>

### Tags

Affectations d'étiquettes analytiques aux lignes d'écritures, à raison d'une ligne par couple (ligne, étiquette). Affectations d'étiquettes analytiques aux lignes d'écritures, à raison d'une ligne par couple (ligne, étiquette) ; une ligne peut porter plusieurs étiquettes pondérées. Modélisée comme une dimension (comme la version Redshift) mais récupérée en incrémental, car le filtre de date de ledger_entry_lines est documenté, contrairement aux autres dimensions de ce connecteur ; relire tout le grand livre à chaque exécution serait du gaspillage.

Table: `tags`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `analytical_ledger_id` (clé) | INTEGER | Ligne d'écriture comptable à laquelle appartient cette affectation de tag |
| `tag_label` (clé) | STRING | Libellé de l'étiquette analytique |
| `tag_group` (clé) | STRING | Libellé du groupe d'étiquettes analytiques, résolu depuis le dictionnaire category_groups |
| `tag_weight` (clé) | FLOAT | Part du montant de la ligne attribuée à ce tag (0-1) |

</details>

## Tables de faits

### Analytical ledger

Toutes les lignes d'écritures comptables avec leur étiquette analytique principale, au niveau le plus fin. Toutes les lignes d'écritures comptables avec leur étiquette analytique principale. Une ligne peut porter plusieurs étiquettes analytiques pondérées dans Pennylane ; cette table n'expose que la première/principale pour reproduire la forme à colonne unique de Redshift. Voir le prebuild 'tags' pour la ventilation complète (ligne x étiquette) avec les pondérations.

Table: `analytical_ledger`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant de la ligne d'écriture comptable |
| `date` | DATE | Date comptable |
| `label` | STRING | Libellé de la ligne |
| `credit` | FLOAT | Montant au crédit |
| `plan_item_number` | STRING | Numéro de compte du plan comptable |
| `journal_code` | STRING | Code du journal, résolu depuis le dictionnaire des journaux |
| `journal_label` | STRING | Libellé du journal, résolu depuis le dictionnaire des journaux |
| `document_id` | INTEGER | Identifiant de l'écriture comptable parente |
| `document_label` | STRING | Libellé de l'écriture comptable parente |
| `invoice_number` | STRING | Numéro de la facture liée, le cas échéant |
| `invoice_link` | STRING | Lien vers le document joint, le cas échéant |
| `fec_pieceref` | STRING | Référence de la pièce FEC (piece_number) |
| `document_created_at` | TIMESTAMP | Horodatage de création de l'écriture comptable parente |
| `document_updated_at` | TIMESTAMP | Horodatage de dernière mise à jour de l'écriture comptable parente |
| `analytical_code` | STRING | Code de l'étiquette analytique principale attribuée à cette ligne (voir la table « tags » pour la ventilation complète multi-étiquettes avec pondérations) |
| `fiscal_start_date` | DATE | Date de début de l'exercice comptable contenant cette écriture |
| `fiscal_end_date` | DATE | Date de fin de l'exercice fiscal contenant cette écriture |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `debit` | FLOAT | Montant au débit |

</details>

### Bank transactions

Transactions bancaires avec dates d'exécution et statut de rapprochement. Transactions bancaires avec dates d'exécution, client/fournisseur rapproché et statut de rapprochement.

Table: `bank_transactions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant de la transaction |
| `execution_date` | DATE | Date de la transaction |
| `label` | STRING | Libellé de la transaction |
| `currency` | STRING | Devise de la transaction |
| `currency_amount` | FLOAT | Montant dans la devise de la transaction |
| `outstanding_balance` | FLOAT | Solde du compte bancaire après cette transaction |
| `bank_account_id` | INTEGER | Identifiant du compte bancaire |
| `customer_id` | INTEGER | Identifiant du client rapproché, le cas échéant |
| `supplier_id` | INTEGER | Identifiant du fournisseur rapproché, le cas échéant |
| `archived_at` | TIMESTAMP | Horodatage d'archivage, si archivé |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant de la transaction |

</details>

### Customer invoice lines

Lignes des factures et avoirs émis aux clients, avec leur période d'imputation. Lignes de facture avec leur période d'imputation, pour affecter les montants facturés à la période qu'ils couvrent.

Table: `customer_invoice_lines`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant de la ligne de facture |
| `invoice_id` | INTEGER | Identifiant de la facture ou de l'avoir parent (jointure sur customer_invoices.id) |
| `invoice_number` | STRING | Numéro de la facture ou de l'avoir parent |
| `issue_date` | DATE | Date d'émission de la facture ou de l'avoir parent |
| `label` | STRING | Libellé de la ligne |
| `description` | STRING | Description de la ligne |
| `product_id` | INTEGER | Identifiant du produit vendu sur la ligne, null si aucun |
| `unit` | STRING | Unité de la quantité |
| `currency` | STRING | Devise de la facture parente, s'applique à currency_amount_before_tax |
| `vat_rate` | STRING | Code du taux de TVA (par exemple FR_200, exempt) |
| `imputation_start_date` | DATE | Date de début de la période d'imputation de la ligne, null si non définie |
| `imputation_end_date` | DATE | Date de fin de la période d'imputation de la ligne, null si non définie |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `quantity` | FLOAT | Nombre d'unités |
| `amount` | FLOAT | Total de la ligne en euros, toutes taxes comprises, après remise |
| `tax` | FLOAT | Montant de taxe de la ligne en euros |
| `currency_amount_before_tax` | FLOAT | Total de la ligne hors taxes, dans la devise de la facture |

</details>

### Customer invoices

Factures émises aux clients. Factures émises aux clients, avec statut de paiement et solde restant dû.

Table: `customer_invoices`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant de la facture |
| `issue_date` | DATE | Date d'émission de la facture |
| `deadline` | DATE | Échéance de paiement |
| `customer_id` | INTEGER | Identifiant du client |
| `invoice_number` | STRING | Numéro de facture |
| `label` | STRING | Libellé de la facture |
| `currency` | STRING | Devise de la facture |
| `status` | STRING | Statut de la facture (par ex. paid, partially_paid, late, cancelled, partially_cancelled, credit_note). Une facture annulée a quand même is_paid = true et outstanding_balance = 0 : se fier à ce champ |
| `is_paid` | BOOLEAN | Indique si la facture est entièrement payée |
| `is_draft` | BOOLEAN | Indique si la facture est encore un brouillon |
| `outstanding_balance` | FLOAT | Montant restant à payer, toutes taxes comprises |
| `external_reference` | STRING | Référence du système externe |
| `quote_id` | INTEGER | Identifiant du devis à l'origine de la facture, null si aucun (jointure sur quotes.id) |
| `credited_invoice_id` | INTEGER | Sur un avoir, identifiant de la facture qu'il annule (jointure avec customer_invoices.id) ; null sur une facture ordinaire |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant total de la facture, TTC |
| `tax` | FLOAT | Montant total des taxes |

</details>

### General ledger

Toutes les lignes d'écritures de journal au niveau le plus fin, pour une comptabilité complète. Toutes les lignes d'écritures de journal au niveau le plus fin, pour une comptabilité complète. Construite en joignant côté client les ledger_entry_lines à leurs ledger_entries parentes (pour les champs d'en-tête de facture/document) et au dictionnaire des journaux (pour le code/libellé du journal), car l'API ne les intègre pas dans l'objet ligne. Les champs sans équivalent dans l'API (thirdparty_*, created_by, lettering, plan_item_label) sont volontairement omis : voir CONNECTOR_SPEC.md.

Table: `general_ledger`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant de la ligne d'écriture comptable |
| `date` | DATE | Date comptable |
| `label` | STRING | Libellé de la ligne |
| `plan_item_number` | STRING | Numéro de compte du plan comptable |
| `journal_code` | STRING | Code du journal, résolu depuis le dictionnaire des journaux |
| `journal_label` | STRING | Libellé du journal, résolu depuis le dictionnaire des journaux |
| `document_id` | INTEGER | Identifiant de l'écriture comptable parente |
| `document_label` | STRING | Libellé de l'écriture comptable parente |
| `invoice_number` | STRING | Numéro de la facture liée, le cas échéant |
| `fec_pieceref` | STRING | Référence de la pièce FEC (piece_number) |
| `invoice_link` | STRING | Lien vers le document joint, le cas échéant |
| `document_created_at` | TIMESTAMP | Horodatage de création de l'écriture comptable parente |
| `document_updated_at` | TIMESTAMP | Horodatage de dernière mise à jour de l'écriture comptable parente |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `debit` | FLOAT | Montant au débit |
| `credit` | FLOAT | Montant au crédit |

</details>

### Supplier invoices

Factures fournisseurs reçues par différents canaux. Factures fournisseurs reçues par différents canaux, avec statut de paiement et solde restant dû.

Table: `supplier_invoices`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant de la facture |
| `issue_date` | DATE | Date d'émission de la facture |
| `deadline` | DATE | Échéance de paiement |
| `supplier_id` | INTEGER | Identifiant du fournisseur |
| `invoice_number` | STRING | Numéro de facture |
| `currency` | STRING | Devise de la facture |
| `payment_status` | STRING | Statut du paiement (par ex. to_be_paid, paid) |
| `is_paid` | BOOLEAN | Indique si la facture est entièrement payée |
| `outstanding_balance` | FLOAT | Montant restant à payer, toutes taxes comprises |
| `source` | STRING | Canal d'import (par ex. dropbox, email, manual) |
| `external_reference` | STRING | Référence du système externe |
| `created_at` | TIMESTAMP | Horodatage de création |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant total de la facture, TTC |
| `tax` | FLOAT | Montant total des taxes |

</details>

<!-- End of the pre-built reports -->

## Pennylane API ou Pennylane (Redshift)

QUANTI: propose deux connecteurs Pennylane. Choisissez selon votre configuration :

| | **Pennylane API** (ce connecteur) | **Pennylane** (Redshift) |
|---|---|---|
| Authentification | OAuth2 | Identifiants Redshift Data Sharing |
| Tables | 13 | 13 |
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

Les tables de dimensions (`companies`, `fiscal_years`, `customers`, `suppliers`, `bank_accounts`, `quotes`) sont toujours récupérées en intégralité, quelle que soit la fenêtre de rattrapage.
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
