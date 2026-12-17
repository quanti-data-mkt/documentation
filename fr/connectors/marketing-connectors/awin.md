---
title: Awin connector
lead: ''
date: 2020-11-16T12:59:39.000Z
lastmod: 2020-11-16T12:59:39.000Z
draft: false
images: []
menu:
  docs:
    parent: prologue
weight: 110
toc: true
description: 'Connectez Awin à QUANTI: en suivant notre guide de configuration.'
---

# Awin

<a href="https://dbdiagram.io/e/682706f31227bdcb4e9d14aa/682707e41227bdcb4e9d3d4d" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Awin à QUANTI:, il vous faut un compte [Awin](https://www.awin.com/fr?utm_source=quanti.io\&utm_medium=partnership) avec un accès à l'API.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

### Trouvez le jeton d'API

1. Connectez-vous à votre [compte Awin](https://www.awin.com/fr?utm_source=quanti.io\&utm_medium=partnership\&utm_campaign=awin_connector).
2.  Dans l'angle supérieur droit, cliquez sur le nom de votre profil, puis sélectionnez API Credentials.\
    <br>

    <figure><img src="../../.gitbook/assets/awin1.png" alt="Chemin d'accès à la clé API dans l'interface d'Awin" width="327"><figcaption><p>Chemin d'accès à la clé API dans l'interface d'Awin</p></figcaption></figure>


3. Dans le champ **Password**, saisissez votre mot de passe de connexion.
4.  Cliquez sur  « **Show my API token** »\
    <br>

    <figure><img src="../../.gitbook/assets/awin2.png" alt=""><figcaption></figcaption></figure>


5. Conservez et enregistrez votre jeton d'API. Vous en aurez besoin dans QUANTI: pour configurer votre connecteur

### Trouvez l'Advertiser ID

1. Dans l'angle supérieur droit, lorsque vous survolez l'onglet Dashboard, la liste de vos comptes s'affiche
2.  Les numéros entre parenthèses sont les Advertiser ID dont vous avez besoin.\
    <br>

    <figure><img src="../../.gitbook/assets/awin3.png" alt="Chemin d'accès pour trouver l'Advertiser ID"><figcaption><p>Chemin d'accès pour trouver l'Advertiser ID</p></figcaption></figure>


3. Veillez à conserver l'**Advertiser ID** en lieu sûr, car il est nécessaire pour configurer votre connecteur dans QUANTI:.

### Terminez la configuration dans QUANTI:

1. Dans le formulaire de configuration du connecteur, saisissez le nom de votre choix.
2. Saisissez le jeton d'API trouvé à l'étape 1.
3. Saisissez les Advertiser ID trouvés à l'étape 2. Vous pouvez ajouter tous vos identifiants, séparés par des virgules.
4. Cliquez sur Save & Test. QUANTI: prend ensuite le relais et synchronise vos données Awin.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Stats By Creative Report

Statistiques agrégées par asset de création.

Table: `stats_by_creative_import`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `advertiser_id` (clé) | INTEGER | ID de l'annonceur |
| `advertiser_name` | STRING | Nom de l'annonceur |
| `publisher_id` (clé) | INTEGER | ID de l'éditeur |
| `publisher_name` | STRING | Nom de l'éditeur |
| `region` | STRING | Région |
| `currency` | STRING | Devise |
| `creative_id` (clé) | INTEGER | ID de la création |
| `creative_name` | STRING | Nom de la création |
| `tag_name` | STRING | Nom du tag |
| `tags` | STRING | Tags |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Impressions |
| `clicks` | INTEGER | Clics |
| `pending_no` | INTEGER | Nombre en attente |
| `pending_value` | FLOAT | Valeur en attente |
| `pending_comm` | FLOAT | Commission en attente |
| `confirmed_no` | INTEGER | Nombre confirmé |
| `confirmed_value` | FLOAT | Valeur confirmée |
| `confirmed_comm` | FLOAT | Commission confirmée |
| `bonus_no` | INTEGER | Nombre de bonus |
| `bonus_value` | FLOAT | Valeur des bonus |
| `bonus_comm` | FLOAT | Commission de bonus |
| `total_no` | INTEGER | Nombre total |
| `total_value` | FLOAT | Valeur totale |
| `total_comm` | FLOAT | Commission totale |
| `declined_no` | INTEGER | Nombre refusé |
| `declined_value` | FLOAT | Valeur refusée |
| `declined_comm` | FLOAT | Commission refusée |

</details>

### Stats By Publisher Report

Métriques de performances agrégées par éditeur affilié, dont impressions, clics et transactions ventilées par statut (pending, confirmed, bonus, declined, total) avec les montants de vente et commissions associés. Permet de comparer la performance des éditeurs pour piloter le programme d'affiliation. Sert à : classer et noter les partenaires, identifier les meilleurs, calculer les taux de validation par éditeur, repérer les éditeurs aux taux de refus élevés, négocier les conditions commerciales et produire le reporting de direction pour les équipes marketing.

Table: `stats_by_publisher_import`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `advertiser_id` (clé) | INTEGER | ID de l'annonceur |
| `advertiser_name` | STRING | Nom de l'annonceur |
| `publisher_id` (clé) | INTEGER | ID de l'éditeur |
| `publisher_name` | STRING | Nom de l'éditeur |
| `region` | STRING | Région |
| `currency` | STRING | Devise |
| `tags` | STRING | Tags |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Impressions |
| `clicks` | INTEGER | Clics |
| `pending_no` | INTEGER | Nombre en attente |
| `pending_value` | FLOAT | Valeur en attente |
| `pending_comm` | FLOAT | Commission en attente |
| `confirmed_no` | INTEGER | Nombre confirmé |
| `confirmed_value` | FLOAT | Valeur confirmée |
| `confirmed_comm` | FLOAT | Commission confirmée |
| `bonus_no` | INTEGER | Nombre de bonus |
| `bonus_value` | FLOAT | Valeur des bonus |
| `bonus_comm` | FLOAT | Commission de bonus |
| `total_no` | INTEGER | Nombre total |
| `total_value` | FLOAT | Valeur totale |
| `total_comm` | FLOAT | Commission totale |
| `declined_no` | INTEGER | Nombre refusé |
| `declined_value` | FLOAT | Valeur refusée |
| `declined_comm` | FLOAT | Commission refusée |

</details>

### Transaction Report

Transactions d'affiliation individuelles avec métadonnées complètes : ID des parties prenantes, montants financiers, données de tracking, horodatages, statut de validation, historique des modifications et suivi des paiements. Suivi détaillé des conversions par transaction. Sert à l'analyse du ROI par éditeur, au rapprochement des factures Awin, à l'audit des transactions refusées ou modifiées, à l'optimisation des parcours de conversion, à l'attribution des codes promo et à la détection de fraude.

Table: `transactions_import`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID unique de la transaction attribué par Awin. Clé primaire de chaque conversion enregistrée. |
| `url` | STRING | URL de la page de l'éditeur où le lien d'affiliation a été cliqué. |
| `advertiser_id` | INTEGER | ID numérique unique du programme de l'annonceur dans Awin. |
| `publisher_id` | INTEGER | ID numérique unique de l'éditeur (affilié) à l'origine de la transaction. |
| `commission_sharing_publisher_id` | INTEGER | ID de l'éditeur recevant une commission partagée. Null si aucun partage ne s'applique. |
| `commission_sharing_selected_rate_publisher_id` | INTEGER | ID de l'éditeur dont le taux de commission a été appliqué dans un scénario de partage de commission. |
| `campaign` | STRING | Nom de la campagne transmis via le paramètre de suivi &campaign=. |
| `site_name` | STRING | Nom du site de l'éditeur tel qu'enregistré dans Awin. |
| `commission_status` | STRING | Statut de validation de la commission : pending, approved, declined ou deleted. |
| `commission_amount_currency` | STRING | Code devise ISO à 3 lettres du montant de la commission. |
| `sale_amount_currency` | STRING | Code devise ISO à 3 lettres du montant de la vente. Peut différer de la devise de la commission. |
| `ip_hash` | STRING | Adresse IP hachée du client, conforme au RGPD. |
| `customer_country` | STRING | Code pays ISO à 2 lettres du client, déterminé par géolocalisation IP. |
| `click_ref` | STRING | Référence de clic personnalisée définie par l'éditeur via le paramètre &clickref=. Jusqu'à 6 références disponibles. |
| `click_date` | STRING | Date et heure du clic sur le lien affilié (ISO 8601). |
| `transaction_date` | STRING | Date et heure de la conversion ou de l'action validée (ISO 8601). |
| `validation_date` | STRING | Date et heure d'approbation ou de refus de la transaction. Null si encore en attente. |
| `type` | STRING | Type de conversion : Sale, Lead, Bonus, 2nd Tier, PPC, Mobile Sale, Mobile Lead, Mobile App Install, etc. |
| `decline_reason` | STRING | Motif fourni par l'annonceur lors du refus de la transaction. |
| `voucher_code_used` | BOOLEAN | Indicateur booléen précisant si un code promo a été utilisé dans la transaction. |
| `voucher_code` | STRING | Code promo appliqué par le client. Null si aucun n'a été utilisé. |
| `lapse_time` | INTEGER | Temps en secondes entre le clic et la transaction. |
| `amend_date` | STRING | Date et heure de la dernière modification de la transaction. Null si jamais modifiée. |
| `amended` | BOOLEAN | Indicateur booléen précisant si la transaction a été modifiée après son enregistrement initial. |
| `amend_reason` | STRING | Motif fourni par l'annonceur pour la modification de la transaction. |
| `click_device` | STRING | Type d'appareil utilisé pour le clic sur le lien affilié. |
| `transaction_device` | STRING | Type d'appareil utilisé au moment de la transaction. |
| `customer_acquisition` | STRING | Indique si la transaction correspond à l'acquisition d'un nouveau client. |
| `publisher_url` | STRING | URL du site de l'éditeur associé à la transaction. |
| `advertiser_country` | STRING | Pays du programme annonceur. |
| `order_ref` | STRING | Référence de commande côté annonceur transmise via le suivi. |
| `custom_parameters` | STRING | Paramètres de suivi personnalisés supplémentaires transmis par l'annonceur. |
| `paid_to_publisher` | BOOLEAN | Indicateur booléen précisant si la commission a été versée à l'éditeur. |
| `payment_id` | INTEGER | ID du lot de paiement dans lequel cette commission a été incluse. |
| `transaction_query_id` | INTEGER | ID d'une demande sur transaction (litige ou enquête) liée à cette transaction. |
| `advertiser_cost_currency` | STRING | Code devise ISO à 3 lettres du coût annonceur. |
| `basket_products` | STRING | Liste sérialisée des produits du panier de la transaction. |
| `network_fee_currency` | STRING | Code devise ISO à 3 lettres des frais de réseau. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `commission_amount` | FLOAT | Montant de la commission attribuée à l'éditeur pour cette transaction. |
| `sale_amount` | FLOAT | Montant total de la vente générée par la transaction. |
| `old_sale_amount` | FLOAT | Montant de la vente avant la dernière modification. Null si jamais modifié. |
| `old_commission_amount` | FLOAT | Montant de la commission avant la dernière modification. Null si jamais modifié. |
| `tracked_currency_amount` | FLOAT | Montant de la vente dans la devise suivie au moment de la conversion. |
| `original_sale_amount` | FLOAT | Montant de vente d'origine avant toute modification. |
| `advertiser_cost` | FLOAT | Coût total facturé à l'annonceur pour cette transaction (commission + frais du réseau). |
| `network_fee` | FLOAT | Frais de réseau Awin facturés en plus de la commission de l'éditeur. |

</details>

<!-- End of the pre-built reports -->
