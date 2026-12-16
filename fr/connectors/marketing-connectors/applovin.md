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

## Rapports disponibles

### Campaign Performance

Performances quotidiennes par campagne, plateforme et pays.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `day` | DATE | Date du rapport (YYYY-MM-DD) |
| `campaign` | STRING | Nom de la campagne |
| `campaign_id_external` | STRING | Identifiant de référence unique de la campagne (clé primaire) |
| `platform` | STRING | Plateforme cible (android, fireos, ios, tvos) (clé primaire) |
| `country` | STRING | Code pays ISO 3166-1 alpha-2 (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions publicitaires diffusées |
| `clicks` | INTEGER | Nombre de clics sur les annonces |
| `conversions` | INTEGER | Nombre d'installations ou de conversions attribuées |
| `cost` | FLOAT | Dépense totale de l'annonceur en USD |
| `ctr` | FLOAT | Taux de clics (clics / impressions) |
| `conversion_rate` | FLOAT | Taux de conversion (conversions / clics) |
| `average_cpa` | FLOAT | Coût moyen par conversion en USD |

### Ad Performance

Performances quotidiennes au niveau de la création, par campagne, ensemble de créations, type d'annonce, plateforme et pays.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `day` | DATE | Date du rapport (YYYY-MM-DD) |
| `campaign_id_external` | STRING | Identifiant de référence unique de la campagne (clé primaire) |
| `creative_set_id` | STRING | Identifiant unique de l'ensemble de créations (clé primaire) |
| `ad` | STRING | Nom de l'annonce |
| `ad_type` | STRING | Type d'annonce (APPOPEN, GRAPHIC, PLAY, REWARD, VIDEO) (clé primaire) |
| `platform` | STRING | Plateforme cible (android, fireos, ios, tvos) (clé primaire) |
| `country` | STRING | Code pays ISO 3166-1 alpha-2 (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions publicitaires diffusées |
| `clicks` | INTEGER | Nombre de clics sur les annonces |
| `cost` | FLOAT | Dépense totale de l'annonceur en USD |
| `ctr` | FLOAT | Taux de clics (clics / impressions) |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 6 h 00 | - |
| **Fenêtre de rattrapage** | 3 jours | 1, 3, 7 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3 mois, 6 mois, 12 mois ou dates personnalisées |

