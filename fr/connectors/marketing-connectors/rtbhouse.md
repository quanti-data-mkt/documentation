---
description: 'Connectez RTB House à QUANTI: en suivant notre guide de configuration.'
---

# RTB House

<a href="https://dbdiagram.io/e/65bcd2efac844320ae4e9293/65ce242eac844320ae3a13b6" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter RTB House à QUANTI:, vous avez besoin d'un compte [RTB House](https://www.rtbhouse.com/?utm_source=quanti.io\&utm_medium=partnership) avec un accès à l'API.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

### Dans QUANTI:, terminez la configuration

1. Saisissez les identifiants de votre compte.
2. Saisissez le nom de votre choix.
3. Sélectionnez votre ou vos Advertiser Id.
4. Sélectionnez un mode d'attribution.
5. Sélectionnez les requêtes que vous souhaitez synchroniser.
6. Cliquez sur Save. QUANTI: prend alors le relais et synchronise vos données RTB House.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Campaigns history

Métadonnées des campagnes (instantané ajouté à chaque exécution).

Table: `campaigns_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_name` (clé) | STRING |  |
| `campaign_id` (clé) | STRING |  |
| `creative_id` (clé) | STRING |  |
| `status` (clé) | STRING |  |
| `updated_at` (clé) | TIMESTAMP |  |
| `rate_card_id` (clé) | STRING |  |
| `is_editable` (clé) | BOOLEAN |  |
| `advertiser_hash` (clé) | STRING |  |

</details>

## Tables de faits

### Performances

Métriques de performance quotidiennes agrégées des campagnes.

Table: `performances`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `user_segment` (clé) | STRING |  |
| `creative_id` (clé) | STRING |  |
| `device_type` (clé) | STRING |  |
| `subcampaign` (clé) | STRING |  |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `cr` | FLOAT |  |
| `roas` | FLOAT |  |
| `conversions_value` | FLOAT |  |
| `clicks_count` | INTEGER |  |
| `ctr` | FLOAT |  |
| `imps_count` | INTEGER |  |
| `campaign_cost` | FLOAT |  |
| `conversions_count` | INTEGER |  |
| `ecpm` | FLOAT |  |
| `ecpc` | FLOAT |  |
| `ecpa` | FLOAT |  |
| `ecps` | FLOAT |  |
| `video_complete_views` | FLOAT |  |
| `ecpv` | FLOAT |  |
| `vcr` | FLOAT |  |
| `viewability` | FLOAT |  |
| `user_frequency` | FLOAT |  |
| `user_reach` | FLOAT |  |

</details>

<!-- End of the pre-built reports -->
