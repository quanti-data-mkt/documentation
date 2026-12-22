---
description: 'Connectez Pennylane à QUANTI: en suivant notre guide de configuration.'
---

# Pennylane

<a href="https://dbdiagram.io/e/69443722e4bb1dd3a996db63/69443737e4bb1dd3a996dd95" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Pennylane à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte Pennylane** : un compte Pennylane actif avec le niveau d'accès approprié
* **Accès à l'API** : le rôle Administrateur ou Comptable, pour générer des identifiants d'API
* **Société active** : au moins une société configurée dans votre compte Pennylane
* **Données financières** : des factures, des transactions ou des données comptables existantes à synchroniser

***

## Instructions de configuration

{% stepper %}
{% step %}
**Générez un jeton d'API**

* Connectez-vous à votre compte Pennylane
* Accédez à **Settings** > **Connectivity** > **data sharing**
* Cliquez sur **Generate new API token**
* Copiez immédiatement le jeton généré (il n'est affiché qu'une seule fois)
* Conservez-le en lieu sûr

Pour terminer la configuration du connecteur dans QUANTI:, vous aurez aussi besoin de votre **Company ID**. Vous le trouverez directement dans l'URL lorsque vous naviguez dans l'application Pennylane :

```
https://app.pennylane.com/companies/{company-id}/...
```
{% endstep %}

{% step %}
**Dans QUANTI:, établissez la connexion**

* Dans QUANTI:, cliquez sur **Connect to Pennylane**
* Collez votre jeton d'API dans le champ d'authentification
* Cliquez sur **Validate** pour vérifier la connexion
* Sélectionnez la société dont vous souhaitez synchroniser les données
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Informations du connecteur**

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'identifiant du dataset BigQuery dans lequel les tables seront créées
  * Le dataset sera créé automatiquement s'il n'existe pas
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Sélectionnez les pre-built reports**

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour plus de détails)
* Toutes les tables sont sélectionnées par défaut, vous pouvez désélectionner celles dont vous n'avez pas besoin
* Recommandation : conservez toutes les tables activées pour un suivi complet des données financières
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Terminez la configuration**

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window), puis cliquez sur Save
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activez la synchronisation automatique pour des synchronisations récurrentes selon vos paramètres, en cliquant sur le bouton à bascule
  * Lancez une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancez immédiatement une synchronisation manuelle en cliquant sur le bouton Sync now
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 13 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Bank accounts

Comptes bancaires liés à Pennylane. Comptes bancaires liés à Pennylane.

Table: `bank_accounts`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID unique du compte bancaire. |
| `company_id` | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `company_name` | STRING | Nom de l'entreprise dans Pennylane. |
| `establishment_id` | INTEGER | ID unique de la banque qui tient le compte. |
| `establishment_name` | STRING | Nom de la banque qui détient le compte. |
| `name` | STRING | Nom du compte bancaire dans Pennylane. |
| `connection` | STRING | Type de connexion du compte (par ex. EBICS, JeDeclare). Null signifie un compte manuel sans synchronisation automatique. |
| `accounting_plan_item_id` | INTEGER | ID unique du compte comptable lié au compte bancaire. |
| `accounting_plan_item_number` | STRING | Numéro du compte comptable lié au compte bancaire, commençant par 512. |
| `accounting_plan_item_label` | STRING | Libellé du compte comptable lié au compte bancaire. |
| `currency` | STRING | Devise (ex. EUR, USD). |
| `is_visible` | BOOLEAN | Indique si le compte est marqué comme visible dans l'interface Pennylane. |
| `is_synchronized` | BOOLEAN | Indique si le compte est paramétré pour se synchroniser automatiquement avec Pennylane. |
| `balance` | FLOAT | Solde actuel du compte tel que fourni par la banque. |
| `last_sync_success` | BOOLEAN | Indique si la dernière synchronisation a réussi. Null si le compte n'a jamais été synchronisé. |
| `last_sync_at` | TIMESTAMP | Date et heure de la dernière synchronisation. Null si le compte n'a jamais été synchronisé. |
| `created_at` | TIMESTAMP | Date et heure de création de l'enregistrement dans Pennylane. |
| `updated_at` | TIMESTAMP | Date et heure de la dernière mise à jour de l'enregistrement dans Pennylane. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |

</details>

### Companies

Entités juridiques avec informations d'immatriculation et configuration de la plateforme. Entités juridiques avec informations d'immatriculation et configuration de la plateforme.

Table: `companies`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant Pennylane unique de l'entreprise. |
| `name` | STRING | Nom de l'entreprise dans Pennylane, utilisé pour l'affichage et la recherche ; peut différer de la raison sociale. |
| `trade_name` | STRING | Nom commercial dans Pennylane, qui peut différer de la raison sociale et du nom Pennylane. |
| `registration_number` | STRING | Numéro d'immatriculation officiel (comme le numéro SIREN en France). |
| `vat_number` | STRING | Numéro de TVA intracommunautaire, le cas échéant. |
| `country_alpha2` | STRING | Code pays à deux lettres de l'adresse. |
| `city` | STRING | Ville de l'adresse. |
| `postal_code` | STRING | Code postal. |
| `saas_plan` | STRING | Offre Pennylane à laquelle l'entreprise est abonnée. |
| `cash_based_accounting` | BOOLEAN | True si l'entreprise tient une comptabilité de trésorerie, false si comptabilité d'engagement. |
| `vat_frequency` | STRING | Fréquence de dépôt des déclarations de TVA (par ex. mensuelle, trimestrielle, annuelle, non applicable). |
| `vat_day_of_month` | INTEGER | Jour du mois d'échéance des déclarations de TVA ; pertinent seulement quand la périodicité de TVA est mensuelle. |
| `fiscal_category` | STRING | Catégorie fiscale française (ex. BIC-IS, BNC, SCM). |
| `fiscal_regime` | STRING | Régime fiscal français (ex. simplifié ou normal) ; peut être vide. |
| `registration_date` | DATE | Date d'immatriculation officielle de l'entreprise. |
| `activity_code` | STRING | Code d'activité de l'entreprise défini par l'INSEE (NAF), s'il est disponible. |
| `activity_sector` | STRING | Secteur d'activité déduit du code d'activité. |
| `legal_form_code` | STRING | Code officiel INSEE de la forme juridique. |
| `legal_form` | STRING | Forme juridique de l'entreprise, correspondant au code de forme juridique. |
| `created_at` | TIMESTAMP | Date et heure de création de l'enregistrement dans Pennylane. |
| `updated_at` | TIMESTAMP | Date et heure de la dernière mise à jour de l'enregistrement dans Pennylane. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |

</details>

### Company users

Utilisateurs associés aux entreprises. Utilisateurs associés aux entreprises.

Table: `company_users`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `user_id` (clé) | INTEGER | ID d'application Pennylane de l'utilisateur. |
| `company_id` (clé) | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `company_name` | STRING | Nom de l'entreprise dans Pennylane. |
| `user_email` | STRING | Adresse e-mail de l'utilisateur. |
| `user_first_name` | STRING | Prénom de l'utilisateur. |
| `user_last_name` | STRING | Nom de famille de l'utilisateur. |
| `user_last_activity` | DATE | Dernière date d'activité de l'utilisateur sur Pennylane, toutes entreprises confondues. Null s'il ne s'est jamais connecté. |
| `role` | STRING | Rôle de l'utilisateur dans l'entreprise, qui détermine ses droits de partage de données. |
| `firm_id` | INTEGER | ID du cabinet comptable qui produit les documents comptables de l'entreprise. Null si la comptabilité est internalisée. |
| `firm_name` | STRING | Nom du cabinet comptable. Null si la comptabilité est internalisée. |
| `eligible_to_datasharing` | BOOLEAN | Indique si le rôle de l'utilisateur lui permet d'activer le partage de données. |
| `user_created_at` | TIMESTAMP | Date de création de l'utilisateur dans Pennylane. |
| `user_updated_at` | TIMESTAMP | Date de la dernière mise à jour de l'utilisateur dans Pennylane. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |
| `user_invitation_sent_at` | TIMESTAMP | Date d'envoi de l'invitation à l'utilisateur dans Pennylane. |
| `user_invitation_accepted_at` | TIMESTAMP | Date d'acceptation de l'invitation par l'utilisateur dans Pennylane. |

</details>

### Customers

Données clients avec identification et localisation. Données clients avec identification et localisation.

Table: `customers`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique du client dans Pennylane. |
| `name` | STRING | Nom du client dans Pennylane, qui peut différer de la raison sociale. |
| `company_id` | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `company_name` | STRING | Nom de l'entreprise dans Pennylane. |
| `vat_rate` | STRING | Taux de TVA appliqué au tiers, utilisé comme règle d'automatisation par l'OCR de Pennylane (par exemple FR_200, exempt). |
| `plan_item_number` | STRING | Numéro de compte 411 associé au client. |
| `pnl_plan_item_number` | STRING | Numéro du compte de résultat du tiers dans le plan comptable (classe 7 pour les clients, classe 6 pour les fournisseurs). |
| `postal_code` | STRING | Code postal. |
| `country_alpha2` | STRING | Code pays à deux lettres de l'adresse. |
| `city` | STRING | Ville de l'adresse. |
| `registration_number` | STRING | Numéro d'immatriculation officiel (comme le numéro SIREN en France). |
| `vat_number` | STRING | Numéro de TVA intracommunautaire, le cas échéant. |
| `activity_code` | STRING | Code d'activité de l'entreprise défini par l'INSEE (NAF), s'il est disponible. |
| `legal_name` | STRING | Raison sociale enregistrée, qui peut différer du nom affiché. |
| `registration_country_alpha2` | STRING | Code pays de l'adresse d'immatriculation. Avec le numéro d'immatriculation, il identifie de façon unique le tiers. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |

</details>

### Fiscal years

Périodes des exercices fiscaux. Périodes des exercices fiscaux.

Table: `fiscal_years`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID Pennylane unique de l'exercice comptable. |
| `company_id` | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `company_name` | STRING | Nom de l'entreprise dans Pennylane. |
| `company_external_id` | STRING | ID externe de l'entreprise, faisant référence à companies.external_id. |
| `start_year` | INTEGER | Année civile au cours de laquelle commence l'exercice. |
| `start_date` | DATE | Premier jour de l'exercice fiscal. |
| `end_date` | DATE | Dernier jour de l'exercice comptable. |
| `descriptor` | STRING | Libellé de l'exercice fiscal : une seule année (ex. 2022) s'il commence et finit la même année, sinon une plage (ex. 2022-2023). |
| `closed_at` | TIMESTAMP | Date de clôture de l'exercice comptable. |
| `updated_at` | TIMESTAMP | Date et heure de la dernière mise à jour de l'enregistrement dans Pennylane. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |

</details>

### Suppliers

Entités juridiques des fournisseurs. Entités juridiques des fournisseurs.

Table: `suppliers`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique du fournisseur dans Pennylane. |
| `name` | STRING | Nom d'affichage du fournisseur dans Pennylane, qui peut différer de sa raison sociale. |
| `company_id` | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `company_name` | STRING | Nom de l'entreprise dans Pennylane. |
| `vat_rate` | STRING | Taux de TVA appliqué au tiers, utilisé comme règle d'automatisation par l'OCR de Pennylane (par exemple FR_200, exempt). |
| `plan_item_number` | STRING | Numéro de compte 401 du fournisseur. |
| `pnl_plan_item_number` | STRING | Numéro du compte de résultat du tiers dans le plan comptable (classe 7 pour les clients, classe 6 pour les fournisseurs). |
| `postal_code` | STRING | Code postal. |
| `country_alpha2` | STRING | Code pays à deux lettres de l'adresse. |
| `city` | STRING | Ville de l'adresse. |
| `registration_number` | STRING | Numéro d'immatriculation officiel (comme le numéro SIREN en France). |
| `vat_number` | STRING | Numéro de TVA intracommunautaire, le cas échéant. |
| `activity_code` | STRING | Code d'activité de l'entreprise défini par l'INSEE (NAF), s'il est disponible. |
| `legal_name` | STRING | Raison sociale enregistrée, qui peut différer du nom affiché. |
| `registration_country_alpha2` | STRING | Code pays de l'adresse d'immatriculation. Avec le numéro d'immatriculation, il identifie de façon unique le tiers. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |

</details>

### Tags

Toutes les écritures comptables avec leurs étiquettes analytiques, au niveau le plus fin. Toutes les écritures comptables avec leurs étiquettes analytiques, au niveau le plus fin.

Table: `tags`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `company_id` (clé) | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `analytical_ledger_id` (clé) | INTEGER |  |
| `tag_label` (clé) | STRING | Libellé du tag analytique. |
| `tag_group` (clé) | STRING | Nom du groupe de tags analytiques auquel appartient le tag. |
| `tag_weight` (clé) | FLOAT | Poids du tag, de 0 à 1. Pour une entrée, les poids des tags d'un même groupe totalisent 1. |
| `deleted_at` (clé) | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |

</details>

### Tax declarations

Déclarations fiscales transmises à l'administration fiscale. Déclarations fiscales transmises à l'administration fiscale.

Table: `tax_declarations`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID unique de la déclaration dans Pennylane. |
| `company_id` | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `company_name` | STRING | Nom de l'entreprise dans Pennylane. |
| `declaration_type` | STRING | Type de déclaration fiscale : TVA, DAS2, IS, CVAE, RCM ou Liasse. |
| `form` | STRING | Numéro de formulaire de la déclaration. |
| `declaration_id` | INTEGER | ID de la déclaration dans Télédec. |
| `declaration_period_start_at` | DATE | Date de début de la période de déclaration. |
| `declaration_period_end_at` | DATE | Date de fin de la période de déclaration. |
| `declaration_status` | STRING | Statut de la déclaration : created, sent, accepted, rejected ou error. |
| `is_declaration_validated` | BOOLEAN | True si la déclaration est validée. |
| `is_payment_validated` | BOOLEAN | True si le paiement est validé. |
| `payment_amount` | FLOAT | Montant du paiement figurant sur la déclaration fiscale. |
| `reason_for_rejection` | STRING | Si la déclaration est en erreur, le motif de rejet donné par Télédec. |
| `created_at` | TIMESTAMP | Date et heure de création de l'enregistrement dans Pennylane. |
| `updated_at` | TIMESTAMP | Date et heure de la dernière mise à jour de l'enregistrement dans Pennylane. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |

</details>

## Tables de faits

### Analytical ledger

Toutes les écritures comptables avec leurs étiquettes analytiques, au niveau le plus fin. Toutes les écritures comptables avec leurs étiquettes analytiques, au niveau le plus fin.

Table: `analytical_ledger`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `company_id` (clé) | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `company_name` | STRING | Nom de l'entreprise dans Pennylane. |
| `id` (clé) | INTEGER | ID unique de l'écriture du grand livre, référençant general_ledger.id. |
| `date` | DATE | Date de l'écriture. |
| `lettering` | INTEGER | ID commun aux écritures regroupées par lettrage. Null si l'écriture n'est pas lettrée. |
| `label` | STRING | Libellé de l'écriture, par défaut celui du document joint. |
| `credit` | FLOAT | Montant au crédit de l'écriture. |
| `plan_item_number` | STRING | Numéro de compte standard du plan comptable. |
| `plan_item_label` | STRING | Libellé du compte dans le plan comptable. |
| `journal_code` | STRING | Code court du journal auquel appartient l'écriture. |
| `journal_label` | STRING | Nom du journal auquel appartient l'écriture. |
| `document_id` | INTEGER | ID du document lié, par exemple une facture, une transaction bancaire ou une opération diverse. |
| `document_label` | STRING | Libellé du document lié. |
| `invoice_number` | STRING | Numéro de facture, lorsque le document lié est une facture. |
| `invoice_link` | STRING | Lien vers la facture dans l'application Pennylane, lorsque le document lié est une facture. |
| `fec_pieceref` | STRING | Identifiant unique de chaque écriture comptable, utilisé pour le suivi et l'audit. Contrairement à l'ID, il figure dans les fichiers FEC. |
| `document_created_at` | TIMESTAMP | Date de création du document lié. |
| `document_updated_at` | TIMESTAMP | Date de dernière mise à jour du document lié. |
| `thirdparty_id` | INTEGER | ID du fournisseur ou du client, faisant référence à suppliers.id ou customers.id. Peut être hérité du document pour les comptes 4xx et 5xx. |
| `thirdparty_plan_item_number` | STRING | Numéro de compte 401 ou 411 du tiers dans le plan comptable. |
| `thirdparty_plan_item_label` | STRING | Libellé du compte du tiers. |
| `analytical_code` | STRING | Code analytique de l'étiquette. |
| `deleted_at` (clé) | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |
| `fiscal_start_date` | DATE | Date de début de l'exercice comptable contenant cette écriture |
| `fiscal_end_date` | DATE | Date de fin de l'exercice fiscal contenant cette écriture |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `debit` | FLOAT | Montant au débit de l'écriture. |

</details>

### Bank transactions

Transactions bancaires avec dates d'exécution et statut de paiement. Transactions bancaires avec dates d'exécution et statut de paiement.

Table: `bank_transactions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique de la transaction. |
| `execution_date` | DATE | Date d'exécution de la transaction. |
| `company_id` | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `thirdparty_name` | STRING | Nom du fournisseur ou du client (tiers) dans Pennylane. |
| `thirdparty_id` | INTEGER | ID du fournisseur ou du client, faisant référence à suppliers.id ou customers.id. Peut être hérité du document pour les comptes 4xx et 5xx. |
| `label` | STRING | Libellé de la transaction tel que fourni par la banque. |
| `amount_eur` | FLOAT | Montant en euros (bank_transactions : montant de la transaction ; invoices : total TTC, les conversions de devise s'appliquent quand elles sont renseignées). |
| `outstanding_balance` | FLOAT | Montant restant dû sur la facture (pour bank_transactions, la facture liée à la transaction). 0 pour les factures entièrement payées. |
| `currency` | STRING | Devise (ex. EUR, USD). |
| `currency_amount` | FLOAT | Montant de la transaction dans sa devise d'origine. |
| `source` | STRING | Origine de l'enregistrement (bank_transactions : par ex. Fintecture, Connectors, Bridge, Stripe ; factures : source d'import, par ex. Email, Google Drive, Dropbox, FEC). |
| `is_potential_duplicate` | BOOLEAN | Signale une transaction identique à une autre en montant, compte et date d'exécution. |
| `sftp_ebics_files_filename` | STRING | Nom du fichier SFTP EBICS. Ne concerne que les transactions du connecteur EBICS. |
| `sftp_ebics_files_created_at` | TIMESTAMP | Date de création du fichier SFTP EBICS. |
| `accountants_view_status` | STRING | Statut de la transaction dans la vue comptable : Waiting details, Deleted, Pre-processed, To be processed ou Processed. |
| `proof_status` | STRING | Statut du justificatif : available, missing, optional ou lost. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |

</details>

### Customer invoices

Factures émises aux clients. Factures émises aux clients.

Table: `customer_invoices`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique de la facture dans Pennylane. |
| `created_date` | DATE | Date de création de la facture dans Pennylane. Elle peut différer de la date d'émission. |
| `issue_date` | DATE | Date d'émission de la facture. Si elle est reçue après la clôture des comptes, vaut par défaut le premier jour de la période ouverte suivante. |
| `deadline` | DATE | Date d'échéance de la facture. |
| `company_id` | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `customer_id` | INTEGER | ID du client de l'entreprise dans Pennylane, faisant référence à customers.id. |
| `customer_name` | STRING | Nom du client tel que configuré dans Pennylane. Peut différer légèrement du nom figurant sur la facture. |
| `amount_eur` | FLOAT | Montant en euros (bank_transactions : montant de la transaction ; invoices : total TTC, les conversions de devise s'appliquent quand elles sont renseignées). |
| `amount_eur_excl_taxes` | FLOAT | Montant total de la facture en euros, hors taxes. Les conversions de devise s'appliquent lorsqu'elles sont renseignées. |
| `currency` | STRING | Devise (ex. EUR, USD). |
| `label` | STRING | Libellé de la facture tel qu'affiché dans Pennylane. |
| `invoice_number` | STRING | Numéro de facture tel qu'indiqué sur la facture. Unique par company_id. |
| `source` | STRING | Origine de l'enregistrement (bank_transactions : par ex. Fintecture, Connectors, Bridge, Stripe ; factures : source d'import, par ex. Email, Google Drive, Dropbox, FEC). |
| `is_paid` | BOOLEAN | True si la facture a été rapprochée de son paiement, false sinon. |
| `outstanding_balance` | FLOAT | Montant restant dû sur la facture (pour bank_transactions, la facture liée à la transaction). 0 pour les factures entièrement payées. |
| `created_at` | TIMESTAMP | Date et heure de création de l'enregistrement dans Pennylane. |
| `updated_at` | TIMESTAMP | Date et heure de la dernière mise à jour de l'enregistrement dans Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |

</details>

### General ledger

Toutes les écritures de journal au niveau le plus fin, pour une comptabilité complète. Toutes les écritures de journal au niveau le plus fin, pour une comptabilité complète.

Table: `general_ledger`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `company_id` | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `company_name` | STRING | Nom de l'entreprise dans Pennylane. |
| `id` (clé) | INTEGER | ID unique de l'écriture du grand livre. |
| `date` | DATE | Date de l'écriture. |
| `lettering` | INTEGER | ID commun aux écritures regroupées par lettrage. Null si l'écriture n'est pas lettrée. |
| `label` | STRING | Libellé de l'écriture, par défaut celui du document joint. |
| `debit` | FLOAT | Montant au débit de l'écriture. |
| `credit` | FLOAT | Montant au crédit de l'écriture. |
| `plan_item_number` | STRING | Numéro de compte standard du plan comptable. Des comptes avec des taux de TVA différents peuvent partager un numéro. |
| `plan_item_label` | STRING | Libellé du compte dans le plan comptable. |
| `journal_code` | STRING | Code court du journal auquel appartient l'écriture. |
| `journal_label` | STRING | Nom du journal auquel appartient l'écriture. |
| `document_id` | INTEGER | ID du document lié, par exemple une facture, une transaction bancaire ou une opération diverse. |
| `document_label` | STRING | Libellé du document lié. |
| `invoice_number` | STRING | Numéro de facture, lorsque le document joint à l'écriture est une facture. |
| `fec_pieceref` | STRING | Identifiant unique de chaque écriture comptable, utilisé pour le suivi et l'audit. Contrairement à l'ID, il figure dans les fichiers FEC. |
| `thirdparty_id` | INTEGER | ID du fournisseur ou du client, faisant référence à suppliers.id ou customers.id. Peut être hérité du document pour les comptes 4xx et 5xx. |
| `thirdparty_plan_item_number` | STRING | Numéro de compte 401 ou 411 du tiers dans le plan comptable. |
| `thirdparty_plan_item_label` | STRING | Libellé du compte du tiers. |
| `invoice_link` | STRING | Lien vers la facture dans l'application Pennylane, lorsque le document lié est une facture. |
| `created_by` | STRING | E-mail de l'utilisateur qui a créé l'écriture comptable. |
| `document_created_at` | TIMESTAMP | Date de création du document lié. |
| `document_updated_at` | TIMESTAMP | Date de dernière mise à jour du document lié. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |

</details>

### Supplier invoices

Factures fournisseurs reçues par différents canaux. Factures fournisseurs reçues par différents canaux.

Table: `supplier_invoices`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique de la facture dans Pennylane. |
| `created_date` | DATE | Date de création de la facture dans Pennylane. Elle peut différer de la date d'émission. |
| `issue_date` | DATE | Date d'émission de la facture. Si elle est reçue après la clôture des comptes, vaut par défaut le premier jour de la période ouverte suivante. |
| `deadline` | DATE | Date d'échéance de la facture. |
| `company_id` | INTEGER | ID Pennylane unique de l'entreprise, référençant companies.id. |
| `supplier_id` | INTEGER | ID Pennylane unique du fournisseur, référençant suppliers.id. |
| `supplier_name` | STRING | Nom du fournisseur tel que configuré dans Pennylane. Peut différer légèrement du nom figurant sur la facture. |
| `amount_eur` | FLOAT | Montant en euros (bank_transactions : montant de la transaction ; invoices : total TTC, les conversions de devise s'appliquent quand elles sont renseignées). |
| `amount_eur_excl_taxes` | FLOAT | Montant total de la facture en euros, hors taxes. Les conversions de devise s'appliquent lorsqu'elles sont renseignées. |
| `currency` | STRING | Devise (ex. EUR, USD). |
| `label` | STRING | Libellé de la facture tel qu'affiché dans Pennylane. |
| `invoice_number` | STRING | Numéro de facture tel qu'indiqué sur la facture. Unique par fournisseur. |
| `source` | STRING | Origine de l'enregistrement (bank_transactions : par ex. Fintecture, Connectors, Bridge, Stripe ; factures : source d'import, par ex. Email, Google Drive, Dropbox, FEC). |
| `is_paid` | BOOLEAN | True si la facture a été rapprochée de son paiement, false sinon. |
| `created_at` | TIMESTAMP | Date et heure de création de l'enregistrement dans Pennylane. |
| `updated_at` | TIMESTAMP | Date et heure de la dernière mise à jour de l'enregistrement dans Pennylane. |
| `deleted_at` | TIMESTAMP | Date et heure de suppression. Null si non supprimé. |
| `synchronized_at` | TIMESTAMP | Date de la dernière synchronisation avec l'application Pennylane. |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Actualisation des données** : les données Pennylane peuvent être synchronisées plusieurs fois par jour selon votre offre d'abonnement
* **Données historiques** : l'historique complet est disponible, sans limite d'API sur les plages de dates
* **Synchronisation en temps réel** : pour les opérations financières critiques, utilisez la synchronisation manuelle pour obtenir les données les plus à jour
* **Devise** : tous les montants sont stockés dans la devise par défaut de la société, telle qu'elle est configurée dans Pennylane
* **Taux de TVA** : les taux de TVA sont stockés sous forme de valeurs décimales (par exemple 0.20 pour 20 %)
* **Statut des factures** : les statuts de facture comprennent draft, pending, paid, partially\_paid, late, cancelled
* **Conditions de paiement** : les conditions de paiement sont stockées en jours (par exemple 30 pour « 30 jours nets »)
* **Limites de débit de l'API** : Pennylane applique des limites de débit aux requêtes d'API. QUANTI: gère automatiquement ces limites pour garantir une extraction fiable des données
* **Normes comptables** : les données suivent les normes comptables françaises (Plan Comptable Général)

{% hint style="warning" %}
**`general_ledger` et `analytical_ledger` : seules les nouvelles écritures sont récupérées automatiquement**

Ces deux tables utilisent `document_created_at` comme champ de date de synchronisation. La synchronisation incrémentale ne récupère que les écritures dont le document lié a été **créé** dans la fenêtre de synchronisation. Les écritures **modifiées** après leur création initiale ne sont pas resynchronisées automatiquement, même si leurs valeurs changent (correction, reclassement, mise à jour du lettrage…).

Pour récupérer les mises à jour d'écritures existantes, ouvrez l'onglet **Historical data** du connecteur et lancez un rechargement sur la période concernée.
{% endhint %}

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre jeton d'API est valide et n'a pas expiré
* Assurez-vous que votre compte Pennylane dispose des autorisations Administrateur ou Comptable
* Vérifiez que l'accès à l'API est activé dans votre offre d'abonnement Pennylane
* Vérifiez que la société sélectionnée est active dans Pennylane

</details>

<details>

<summary>Données manquantes</summary>

* Les factures en brouillon peuvent ne pas être synchronisées par défaut
* Les transactions ou documents archivés peuvent être exclus
* Vérifiez les filtres de date dans votre configuration de synchronisation
* Certaines données peuvent nécessiter l'activation de modules Pennylane spécifiques

</details>

<details>

<summary>Écarts de données</summary>

* Assurez-vous que toutes les factures sont validées ou finalisées dans Pennylane avant la synchronisation
* Vérifiez que les écritures de journal sont comptabilisées (et non à l'état de brouillon)
* Vérifiez que la fréquence de synchronisation couvre la plage de dates attendue
* Comparez les montants dans la devise de base si le multidevise est activé

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [www.quanti.io/learn/fr](https://www.quanti.io/learn/fr)

</details>
