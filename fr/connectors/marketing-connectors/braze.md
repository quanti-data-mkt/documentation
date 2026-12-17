---
description: 'Connectez Braze à QUANTI: en suivant notre guide de configuration.'
---

# Braze

{% hint style="info" %}
Synchronisez dans votre data warehouse vos données d'engagement client Braze (statistiques de campagnes, campagnes, Canvases, segments) pour l'analyse des campagnes et des audiences.
{% endhint %}

***

## Prérequis

* Une **clé API REST** Braze avec des autorisations de lecture sur les points d'entrée (endpoints) souhaités.
* Le **point d'entrée REST** propre à votre instance (par exemple `rest.iad-01.braze.com`).

***

## Authentification

Le connecteur utilise une **clé API REST** associée au point d'entrée REST propre à votre instance.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Générez une clé API REST**

Dans le Dashboard Braze, ouvrez **Settings > APIs and Identifiers** et créez une clé API REST avec des autorisations de lecture.
{% endstep %}

{% step %}
**Copiez votre point d'entrée REST**

Sur la même page, copiez le point d'entrée REST propre à votre instance (par exemple `rest.iad-01.braze.com`). N'incluez pas `https://`.
{% endstep %}

{% step %}
**Saisissez les deux valeurs**

Saisissez la **REST API Key** et le **REST Endpoint** dans la configuration du connecteur.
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
    campaigns {
        STRING id PK
        STRING name
        TIMESTAMP last_edited
    }
    campaign_analytics {
        STRING campaign_id PK
        TIMESTAMP time
        INTEGER unique_recipients
        INTEGER conversions
        FLOAT revenue
    }
    canvases {
        STRING id PK
        STRING name
    }
    segments {
        STRING id PK
        STRING name
    }
    campaigns ||--o{ campaign_analytics : "measured by"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 4 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Campaigns

Table de dimensions des campagnes Braze avec métadonnées.

Table: `campaigns`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant API unique de la campagne |
| `name` | STRING | Nom de la campagne |
| `last_edited` | TIMESTAMP | Date et heure de la dernière modification de la campagne |
| `is_api_campaign` | BOOLEAN | Indique si la campagne est déclenchée par API |
| `tags` | STRING | Liste des tags de la campagne, séparés par des virgules |

</details>

### Canvases

Table de dimensions des Canvases Braze avec métadonnées.

Table: `canvases`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de l'API Canvas |
| `name` | STRING | Nom du Canvas |
| `last_edited` | TIMESTAMP | Date et heure de la dernière modification du Canvas |
| `tags` | STRING | Liste des tags du Canvas, séparés par des virgules |

</details>

### Segments

Table de dimensions des segments Braze avec métadonnées.

Table: `segments`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant API unique du segment |
| `name` | STRING | Nom du segment |
| `analytics_tracking_enabled` | BOOLEAN | Indique si le suivi analytique est activé pour ce segment |
| `tags` | STRING | Liste des tags du segment, séparés par des virgules |

</details>

## Tables de faits

### Campaign Analytics

Métriques quotidiennes de performance au niveau de la campagne (destinataires, conversions, chiffre d'affaires) sur tous les canaux de messages.

Table: `campaign_analytics`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | Identifiant API unique de la campagne |
| `time` | TIMESTAMP | Date du point de données analytics |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `unique_recipients` | INTEGER | Nombre de destinataires uniques de la campagne à cette date |
| `conversions` | INTEGER | Nombre de conversions pour l'événement de conversion principal |
| `conversions1` | INTEGER | Nombre de conversions pour le deuxième événement de conversion |
| `conversions2` | INTEGER | Nombre de conversions pour le troisième événement de conversion |
| `conversions3` | INTEGER | Nombre de conversions pour le quatrième événement de conversion |
| `revenue` | FLOAT | Chiffre d'affaires total généré par cette campagne à cette date |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3, 5 jours |
| **Chargement de l'historique** | Jusqu'à 365 jours | 3, 6, 12 mois ou dates personnalisées |

***

## Remarques

* Campaigns, Canvases et Segments sont chargés en mode append : chaque synchronisation ajoute de nouvelles lignes, un même élément peut donc apparaître plusieurs fois.
