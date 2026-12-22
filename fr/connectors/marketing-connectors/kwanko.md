---
description: 'Connectez Kwanko à QUANTI: en suivant notre guide de configuration.'
---

# Kwanko

<a href="https://dbdiagram.io/e/689b4f0c1d75ee360a4021c3/689b50301d75ee360a40615a" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Kwanko à QUANTI:, vous devez disposer d'un compte annonceur [Kwanko](https://advertiser.kwanko.com/#/dashboard) actif.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Trouvez votre jeton d'API

* Connectez-vous à votre [compte Kwanko](https://advertiser.kwanko.com/#/dashboard)
* Dans le coin supérieur droit, cliquez sur **Tools** puis sur **API**
* Copiez le jeton d'API affiché sur cet écran
{% endstep %}

{% step %}
#### Connectez Kwanko dans QUANTI:

* Dans QUANTI:, cliquez sur **Connect to Kwanko**
* Collez votre jeton d'API dans le champ d'authentification
* Cliquez sur **Validate** pour confirmer la connexion
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Le nom doit être unique.
* **Dataset ID** : définissez l'ID du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Campaign Stats

Statistiques quotidiennes de performance des campagnes d'affiliation Kwanko, avec impressions, clics, leads, ventes et dépenses. Analyser la performance des campagnes d'affiliation Kwanko (impressions, clics, leads, ventes, dépenses). Comparer la performance par campagne, site éditeur et méthode promotionnelle.

Table: `campaign_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des statistiques |
| `campaign_id` (clé) | INTEGER | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_currency` | STRING | Devise de la campagne |
| `website_id` (clé) | INTEGER | ID du site de l'éditeur |
| `website_name` | STRING | Nom du site de l'éditeur |
| `promotional_method` | STRING | Méthode de promotion |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions_total` | INTEGER | Nombre total d'impressions |
| `clicks_total` | INTEGER | Nombre total de clics |
| `leads_approved` | INTEGER | Nombre de leads approuvés |
| `leads_pending` | INTEGER | Nombre de leads en attente |
| `leads_spending_approved` | FLOAT | Dépenses de leads approuvées |
| `leads_spending_pending` | FLOAT | Dépenses des leads en attente |
| `sales_approved` | INTEGER | Nombre de ventes approuvées |
| `sales_pending` | INTEGER | Nombre de ventes en attente |
| `sales_spending_approved` | FLOAT | Dépenses de ventes approuvées |
| `sales_spending_pending` | FLOAT | Dépenses des ventes en attente |
| `downloads_approved` | INTEGER | Nombre de téléchargements approuvés |
| `downloads_pending` | INTEGER | Nombre de téléchargements en attente |
| `downloads_spending_approved` | FLOAT | Dépenses de téléchargements approuvées |
| `bonus_approved` | INTEGER | Nombre de bonus approuvés |
| `bonus_spending_approved` | FLOAT | Dépenses de bonus approuvées |
| `spending_approved` | FLOAT | Total des dépenses approuvées |
| `spending_pending` | FLOAT | Dépenses totales en attente |

</details>

### Transactions

Détail des conversions/transactions Kwanko avec informations sur l'éditeur, type de conversion, statut et montants. Analyser en détail les conversions Kwanko avec l'attribution aux éditeurs. Suivre les ventes, leads et téléchargements avec leur statut de validation.

Table: `transactions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de la conversion |
| `kwanko_id` (clé) | INTEGER | ID interne Kwanko |
| `order_id` | STRING | ID de la commande |
| `unique_conversion_id` | STRING | ID unique de la conversion |
| `type` | STRING | Type de conversion (lead, sale, download) |
| `state` | STRING | Statut de la conversion (approved, pending, refused) |
| `refusal_reason` | STRING | Motif du refus, le cas échéant |
| `completed_at` | DATETIME | Date/heure d'achèvement |
| `campaign_id` | INTEGER | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `currency` | STRING | Devise |
| `tracking_pixel` | STRING | Pixel de suivi |
| `device_type` | STRING | Type d'appareil |
| `tracking_origin` | STRING | Origine du suivi |
| `website_id` (clé) | STRING | ID du site de l'éditeur |
| `website_name` | STRING | Nom du site de l'éditeur |
| `promotional_method` | STRING | Méthode de promotion |
| `achievement` | INTEGER | Niveau de réussite |
| `last_touchpoint_type` | STRING | Type du dernier point de contact |
| `last_touchpoint_activated_at` | DATETIME | Date d'activation du dernier point de contact |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `spending_value` | FLOAT | Montant des dépenses |
| `spending_countervalue` | FLOAT | Contre-valeur des dépenses |

</details>

<!-- End of the pre-built reports -->
