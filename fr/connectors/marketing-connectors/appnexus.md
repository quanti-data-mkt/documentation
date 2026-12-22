---
description: 'Connectez AppNexus à QUANTI: en suivant notre guide de configuration.'
---

# AppNexus

{% hint style="info" %}
Synchronisez vos performances publicitaires AppNexus (Xandr) dans votre data warehouse.
{% endhint %}

***

## Prérequis

* Un nom d'utilisateur et un mot de passe AppNexus / Xandr **avec accès à l'API**.
* Au moins un annonceur actif accessible avec ces identifiants.

***

## Authentification

Le connecteur utilise votre **nom d'utilisateur** et votre **mot de passe** AppNexus. QUANTI: génère automatiquement un jeton de session à partir de ces informations.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez vos identifiants**

Saisissez votre **AppNexus Username** et votre **AppNexus Password**.
{% endstep %}

{% step %}
**Sélectionnez vos annonceurs**

Sélectionnez le ou les annonceurs à synchroniser.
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
    network_analytics {
        DATE day PK
        INTEGER advertiser_id PK
        INTEGER line_item_id PK
        INTEGER campaign_id PK
        INTEGER imps
        INTEGER clicks
        FLOAT cost
        FLOAT booked_revenue
    }
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose un pre-built report : une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Network Analytics

Rapport quotidien de performance publicitaire au niveau de la campagne : impressions, clics, coût, chiffre d'affaires et conversions regroupés par annonceur, ligne de commande et campagne.

Table: `network_analytics`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `day` (clé) | DATE | Date du rapport (YYYY-MM-DD) |
| `advertiser_id` (clé) | INTEGER | ID de l'annonceur |
| `advertiser_name` | STRING | Nom de l'annonceur |
| `line_item_id` (clé) | INTEGER | ID du line item |
| `line_item_name` | STRING | Nom du line item |
| `campaign_id` (clé) | INTEGER | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `imps` | INTEGER | Nombre total d'impressions diffusées |
| `clicks` | INTEGER | Nombre total de clics |
| `ctr` | FLOAT | Taux de clic (clicks / imps) |
| `cost` | FLOAT | Coût média versé aux éditeurs (dans la devise du membre) |
| `booked_revenue` | FLOAT | Chiffre d'affaires enregistré via l'acheteur |
| `reseller_revenue` | FLOAT | Chiffre d'affaires réalisé par le membre revendeur |
| `profit` | FLOAT | Bénéfice (booked_revenue moins le coût) |
| `total_convs` | INTEGER | Nombre total de conversions post-clic et post-view |
| `convs_rate` | FLOAT | Taux de conversion (total_convs / clics) |
| `cpm` | FLOAT | Coût pour mille impressions (cost / imps * 1000) |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire, mensuelle |
| **Heure de synchronisation** | 6 h 00 | - |
| **Fenêtre de rattrapage** | 4 jours | 1, 3, 4, 7, 14 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3 mois, 6 mois, 12 mois ou dates personnalisées |

