---
description: 'Connectez Branch à QUANTI: en suivant notre guide de configuration.'
---

# Branch

{% hint style="info" %}
Synchronisez vos données d'attribution mobile Branch (clics, installations et ouvertures d'application par jour) dans votre data warehouse pour analyser la performance des campagnes, les installations et l'engagement.
{% endhint %}

***

## Prérequis

* Un utilisateur Branch disposant du niveau d'accès **Aggregate Data**.

***

## Authentification

Le connecteur utilise un **Access Token** et votre **App ID** numérique pour lire les API d'export de données analytiques. L'écran de configuration demande aussi votre **Branch Key** et votre **Branch Secret**.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez vos identifiants Branch**

Saisissez votre **Branch Key** et votre **Branch Secret** (Branch Dashboard > **Account Settings > Profile**), ainsi que votre **Access Token** (**Configuration > Security & Access > Credentials**).
{% endstep %}

{% step %}
**Saisissez votre App ID**

Saisissez l'**App ID** numérique de votre application, disponible dans **Settings > Profile > About your app**.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à activer.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    clicks {
        STRING ad_partner PK
        STRING campaign PK
        STRING os PK
        STRING country_code PK
        INTEGER total_count
    }
    installs {
        STRING ad_partner PK
        STRING campaign PK
        STRING os PK
        STRING country_code PK
        INTEGER total_count
    }
    opens {
        STRING os PK
        STRING country_code PK
        INTEGER total_count
    }
```

***

## Rapports disponibles

### Clicks

Clics quotidiens regroupés par partenaire publicitaire, campagne, système d'exploitation et pays.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_partner` | STRING | Nom du partenaire ou du réseau publicitaire, par exemple Facebook Ads, Google Ads (clé primaire) |
| `campaign` | STRING | Nom de la campagne tel que communiqué par le réseau publicitaire (clé primaire) |
| `os` | STRING | Système d'exploitation de l'appareil, IOS ou ANDROID (clé primaire) |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 de l'utilisateur (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_count` | INTEGER | Nombre total de clics pour cette combinaison de dimensions |

### Installs

Installations attribuées quotidiennes regroupées par partenaire publicitaire, campagne, système d'exploitation et pays.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_partner` | STRING | Nom du partenaire ou du réseau publicitaire, par exemple Facebook Ads, Google Ads (clé primaire) |
| `campaign` | STRING | Nom de la campagne tel que communiqué par le réseau publicitaire (clé primaire) |
| `os` | STRING | Système d'exploitation de l'appareil, IOS ou ANDROID (clé primaire) |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 de l'utilisateur (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_count` | INTEGER | Nombre total d'installations attribuées pour cette combinaison de dimensions |

### App Opens

Ouvertures d'application quotidiennes regroupées par système d'exploitation et pays.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `os` | STRING | Système d'exploitation de l'appareil, IOS ou ANDROID (clé primaire) |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 de l'utilisateur (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_count` | INTEGER | Nombre total d'ouvertures d'application pour cette combinaison de dimensions |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 6 h 00 | - |
| **Fenêtre de rattrapage** | 3 jours | 1, 3, 7 jours |
| **Chargement de l'historique** | Jusqu'à 365 jours | 3, 6, 12 mois ou dates personnalisées |

***

## Notes

* Les trois rapports sont des agrégats quotidiens : ils contiennent des décomptes, pas des événements individuels.
