---
description: 'Connectez BreezoMeter à QUANTI: en suivant notre guide de configuration.'
---

# BreezoMeter

{% hint style="info" %}
Synchronisez dans votre data warehouse les données BreezoMeter de qualité de l'air et de pollen pour un lieu géographique donné.
{% endhint %}

***

## Prérequis

* Une clé API BreezoMeter.
* La latitude et la longitude du lieu à surveiller.

***

## Authentification

Le connecteur utilise une **clé API**, envoyée en paramètre de requête à chaque appel.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez la clé API et le lieu**

Saisissez la **API Key**, puis la **Latitude** et la **Longitude** du lieu à surveiller (par exemple `48.8566` et `2.3522` pour Paris).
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
    air_quality_hourly {
        TIMESTAMP datetime PK
        INTEGER baqi_aqi
        STRING baqi_dominant_pollutant
        FLOAT pm25_concentration
    }
    pollen_daily {
        DATE date PK
        INTEGER grass_pollen_index
        INTEGER tree_pollen_index
        INTEGER weed_pollen_index
    }
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Air Quality (Hourly)

Données historiques horaires de qualité de l'air, avec AQI, concentrations de polluants et recommandations sanitaires pour le lieu configuré.

Table: `air_quality_hourly`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `datetime` (clé) | TIMESTAMP | Horodatage de l'heure (UTC ISO 8601) |
| `data_available` | BOOLEAN | Indique si des données sont disponibles pour cette heure |
| `baqi_category` | STRING | Catégorie de qualité de l'air (par ex. Good air quality) |
| `baqi_dominant_pollutant` | STRING | Code du polluant dominant (ex. pm25, o3) |
| `pm25_units` | STRING | Unité de concentration des PM2.5 (ug/m3 ou ppb) |
| `pm10_units` | STRING | Unité de concentration des PM10 |
| `o3_units` | STRING | Unité de concentration de l'ozone (O3) |
| `no2_units` | STRING | Unités de concentration du NO2 |
| `co_units` | STRING | Unités de concentration du CO |
| `so2_units` | STRING | Unité de concentration du SO2 |
| `rec_general_population` | STRING | Recommandation sanitaire pour la population générale |
| `rec_elderly` | STRING | Recommandation sanitaire pour les personnes âgées |
| `rec_lung_diseases` | STRING | Recommandation sanitaire pour les personnes atteintes de maladies pulmonaires |
| `rec_heart_diseases` | STRING | Recommandation sanitaire pour les personnes atteintes de maladies cardiaques |
| `rec_active` | STRING | Recommandation sanitaire pour les personnes actives |
| `rec_pregnant_women` | STRING | Recommandation sanitaire pour les femmes enceintes |
| `rec_children` | STRING | Recommandation sanitaire pour les enfants |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `baqi_aqi` | INTEGER | Indice de qualité de l'air BreezoMeter (0-100, plus il est élevé, meilleur c'est) |
| `pm25_concentration` | FLOAT | Valeur de concentration des PM2.5 |
| `pm10_concentration` | FLOAT | Valeur de concentration des PM10 |
| `o3_concentration` | FLOAT | Valeur de concentration de l'ozone (O3) |
| `no2_concentration` | FLOAT | Valeur de concentration du dioxyde d'azote (NO2) |
| `co_concentration` | FLOAT | Valeur de concentration en monoxyde de carbone (CO) |
| `so2_concentration` | FLOAT | Valeur de concentration en dioxyde de soufre (SO2) |

</details>

### Pollen (Daily Forecast)

Prévisions quotidiennes de pollen (jusqu'à 5 jours) pour les pollens de graminées, d'arbres et d'herbacées à l'emplacement configuré.

Table: `pollen_daily`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de prévision |
| `grass_pollen_category` | STRING | Catégorie de risque du pollen de graminées (par ex. Low, Moderate, High) |
| `grass_pollen_in_season` | BOOLEAN | Indique si c'est la saison du pollen de graminées |
| `grass_pollen_data_available` | BOOLEAN | Indique si des données de pollen de graminées sont disponibles |
| `tree_pollen_category` | STRING | Catégorie de risque du pollen d'arbres |
| `tree_pollen_in_season` | BOOLEAN | Indique si c'est la saison du pollen d'arbres |
| `tree_pollen_data_available` | BOOLEAN | Indique si des données de pollen d'arbres sont disponibles |
| `weed_pollen_category` | STRING | Catégorie de risque du pollen d'herbacées |
| `weed_pollen_in_season` | BOOLEAN | Indique si c'est la saison du pollen d'herbacées |
| `weed_pollen_data_available` | BOOLEAN | Indique si des données de pollen d'herbacées sont disponibles |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `grass_pollen_index` | INTEGER | Valeur de l'indice de pollen de graminées (0-100) |
| `tree_pollen_index` | INTEGER | Valeur de l'indice de pollen d'arbres (0-100) |
| `weed_pollen_index` | INTEGER | Valeur de l'indice de pollen d'herbacées (0-100) |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 2 jours | 1, 2, 3 jours |
| **Chargement de l'historique** | Jusqu'à 30 jours | 7, 14, 30 jours ou dates personnalisées |

***

## Remarques

* Chaque connecteur surveille un seul lieu : le couple latitude/longitude saisi lors de la configuration.
* Le pollen est une prévision chargée en mode append : une même date peut apparaître dans plusieurs synchronisations, avec des valeurs mises à jour.
