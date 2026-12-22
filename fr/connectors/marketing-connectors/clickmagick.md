---
description: 'Connectez ClickMagick à QUANTI: en suivant notre guide de configuration.'
---

# ClickMagick

{% hint style="info" %}
Synchronisez vos données de suivi des clics ClickMagick (liens de suivi, statistiques des liens, statistiques des campagnes) dans votre data warehouse pour analyser la performance et les conversions de vos campagnes.
{% endhint %}

***

## Prérequis

* Un compte **ClickMagick** avec accès à la page **API** (menu déroulant **Profile** > **Integrations > API**).

***

## Authentification

Le connecteur utilise une **API key**, générée dans ClickMagick depuis le menu déroulant **Profile**, sous **Integrations > API**.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Générez une clé API**

Dans ClickMagick, ouvrez le menu déroulant **Profile**, allez dans **Integrations > API** et cliquez sur **Generate API Key**.
{% endstep %}

{% step %}
**Saisissez votre clé API**

Saisissez la **ClickMagick API Key**.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser : liens de suivi, statistiques des liens et statistiques des campagnes.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez un nom au connecteur, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    tracking_links {
        INTEGER id PK
        STRING name
        STRING url
        STRING status
    }
    link_stats {
        INTEGER link_id PK
        DATE date PK
        INTEGER clicks
        FLOAT revenue
    }
    campaign_stats {
        INTEGER campaign_id PK
        DATE date PK
        INTEGER clicks
        INTEGER sales
        FLOAT revenue
    }
    tracking_links ||--o{ link_stats : "id = link_id"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Tracking Links

Liste de tous les liens de tracking avec leur configuration et leurs métadonnées.

Table: `tracking_links`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID unique du lien de suivi |
| `name` | STRING | Nom affiché du lien de suivi |
| `nickname` | STRING | Slug d'URL courte ou surnom du lien de suivi |
| `url` | STRING | URL de tracking complète |
| `primary_url` | STRING | URL de destination (redirection principale) |
| `group` | STRING | Nom du groupe ou dossier de liens |
| `status` | STRING | Statut du lien (active, paused, etc.) |
| `type` | STRING | Type de lien (standard, rotator, etc.) |
| `created_at` | TIMESTAMP | Horodatage de création du lien |
| `updated_at` | TIMESTAMP | Horodatage de dernière mise à jour du lien |

</details>

## Tables de faits

### Campaign Stats

Statistiques quotidiennes de clics et de conversions par campagne (projet), avec actions, leads et ventes.

Table: `campaign_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | INTEGER | ID de la campagne (projet) |
| `campaign_name` | STRING | Nom de la campagne (projet) |
| `date` (clé) | DATE | Date des statistiques |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | INTEGER | Nombre total de clics |
| `unique_clicks` | INTEGER | Nombre de clics uniques |
| `actions` | INTEGER | Nombre de conversions d'action (objectifs intermédiaires) |
| `engagements` | INTEGER | Nombre de conversions d'engagement (lead/opt-in) |
| `sales` | INTEGER | Nombre de conversions de vente |
| `cost` | FLOAT | Dépenses / coût publicitaires totaux de la campagne |
| `revenue` | FLOAT | Chiffre d'affaires total issu des conversions de vente |
| `profit` | FLOAT | Bénéfice net (chiffre d'affaires moins coût) |
| `roi` | FLOAT | Retour sur investissement en décimal |
| `epc` | FLOAT | Gains par clic |

</details>

### Link Stats

Statistiques quotidiennes de clics et de conversions par lien de suivi.

Table: `link_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `link_id` (clé) | INTEGER | ID du lien de suivi |
| `link_name` | STRING | Nom affiché du lien de suivi |
| `date` (clé) | DATE | Date des statistiques |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | INTEGER | Nombre total de clics |
| `unique_clicks` | INTEGER | Nombre de clics uniques (dédoublonnés par visiteur) |
| `actions` | INTEGER | Nombre de conversions d'action (objectifs intermédiaires) |
| `leads` | INTEGER | Nombre de conversions lead/opt-in |
| `sales` | INTEGER | Nombre de conversions de vente |
| `cost` | FLOAT | Dépenses / coût publicitaires totaux du lien |
| `revenue` | FLOAT | Chiffre d'affaires total généré par les conversions |
| `profit` | FLOAT | Bénéfice net (chiffre d'affaires moins coût) |
| `roi` | FLOAT | Retour sur investissement en décimal (par ex. 2.5 = 250 %) |
| `epc` | FLOAT | Gains par clic |
| `ctr` | FLOAT | Taux de clic, sous forme décimale |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 3 jours | 1, 3 ou 7 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3, 6 ou 12 mois, ou dates personnalisées |

***

## Notes

* Dans ClickMagick, une campagne est un projet : `campaign_id` et `campaign_name` désignent le projet.
