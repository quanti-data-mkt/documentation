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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### App Opens

Ouvertures d'app quotidiennes regroupées par OS et pays.

Table: `opens`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `os` (clé) | STRING | Système d'exploitation de l'appareil (IOS ou ANDROID) |
| `country_code` (clé) | STRING | Code pays ISO 3166-1 alpha-2 de l'utilisateur |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_count` | INTEGER | Nombre total d'ouvertures d'application pour cette combinaison de dimensions |

</details>

### Clicks

Clics quotidiens regroupés par partenaire publicitaire, campagne, OS et pays.

Table: `clicks`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_partner` (clé) | STRING | Nom du partenaire / réseau publicitaire (par ex. Facebook Ads, Google Ads) |
| `campaign` (clé) | STRING | Nom de la campagne tel que remonté par le réseau publicitaire |
| `os` (clé) | STRING | Système d'exploitation de l'appareil (IOS ou ANDROID) |
| `country_code` (clé) | STRING | Code pays ISO 3166-1 alpha-2 de l'utilisateur |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_count` | INTEGER | Nombre total de clics pour cette combinaison de dimensions |

</details>

### Installs

Installations attribuées quotidiennes regroupées par partenaire publicitaire, campagne, OS et pays.

Table: `installs`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_partner` (clé) | STRING | Nom du partenaire / réseau publicitaire (par ex. Facebook Ads, Google Ads) |
| `campaign` (clé) | STRING | Nom de la campagne tel que remonté par le réseau publicitaire |
| `os` (clé) | STRING | Système d'exploitation de l'appareil (IOS ou ANDROID) |
| `country_code` (clé) | STRING | Code pays ISO 3166-1 alpha-2 de l'utilisateur |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_count` | INTEGER | Nombre total d'installations attribuées pour cette combinaison de dimensions |

</details>

<!-- End of the pre-built reports -->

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
