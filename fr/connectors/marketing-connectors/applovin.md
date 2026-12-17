---
description: 'Connectez AppLovin à QUANTI: en suivant notre guide de configuration'
---

# AppLovin

{% hint style="info" %}
Synchronisez les performances de votre compte annonceur AppLovin Growth (campagnes et créations) dans votre data warehouse.
{% endhint %}

***

## Prérequis

* Un compte annonceur AppLovin.
* Une **Report Key**, que vous trouvez en cliquant sur votre compte en haut à droite du tableau de bord AppLovin, puis en sélectionnant **Keys**.

***

## Authentification

Le connecteur utilise votre **Report Key** AppLovin. Pour la trouver, cliquez sur votre compte en haut à droite du tableau de bord AppLovin et sélectionnez **Keys**, puis collez-la dans l'écran de configuration.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez votre Report Key**

Collez votre **Report Key** AppLovin.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Sélectionnez les rapports à synchroniser.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    campaign_performance {
        DATE day
        STRING campaign_id_external PK
        STRING platform PK
        STRING country PK
        INTEGER impressions
        FLOAT cost
    }
    ad_performance {
        DATE day
        STRING campaign_id_external PK
        STRING creative_set_id PK
        STRING ad_type PK
        STRING platform PK
        STRING country PK
        INTEGER impressions
        FLOAT cost
    }
    campaign_performance ||--o{ ad_performance : "campaign_id_external"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Ad Performance

Métriques quotidiennes de performance par création, ventilées par annonce, type d'annonce, plateforme et pays.

Table: `ad_performance`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `day` | DATE | Date de reporting (YYYY-MM-DD) |
| `campaign_id_external` (clé) | STRING | ID de référence unique de la campagne |
| `creative_set_id` (clé) | STRING | Identifiant unique de l'ensemble de créations |
| `ad` | STRING | Nom de l'annonce |
| `ad_type` (clé) | STRING | Type d'annonce (APPOPEN, GRAPHIC, PLAY, REWARD, VIDEO) |
| `platform` (clé) | STRING | Plateforme cible (android, fireos, ios, tvos) |
| `country` (clé) | STRING | Code pays ISO 3166-1 alpha-2 |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces diffusées |
| `clicks` | INTEGER | Nombre de clics sur les annonces |
| `cost` | FLOAT | Dépenses totales de l'annonceur en USD |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |

</details>

### Campaign Performance

Métriques quotidiennes de performance des campagnes, ventilées par campagne, plateforme et pays.

Table: `campaign_performance`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `day` | DATE | Date de reporting (YYYY-MM-DD) |
| `campaign` | STRING | Nom de la campagne |
| `campaign_id_external` (clé) | STRING | ID de référence unique de la campagne |
| `platform` (clé) | STRING | Plateforme cible (android, fireos, ios, tvos) |
| `country` (clé) | STRING | Code pays ISO 3166-1 alpha-2 |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces diffusées |
| `clicks` | INTEGER | Nombre de clics sur les annonces |
| `conversions` | INTEGER | Nombre d'installations ou de conversions attribuées |
| `cost` | FLOAT | Dépenses totales de l'annonceur en USD |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `conversion_rate` | FLOAT | Taux de conversion (conversions / clics) |
| `average_cpa` | FLOAT | Coût moyen par conversion en USD |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 6 h 00 | - |
| **Fenêtre de rattrapage** | 3 jours | 1, 3, 7 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3 mois, 6 mois, 12 mois ou dates personnalisées |

