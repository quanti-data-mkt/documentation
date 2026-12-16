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

## Rapports disponibles

### Tracking Links

Liste de tous les liens de suivi avec leur configuration et leurs métadonnées.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant unique du lien de suivi (clé primaire) |
| `name` | STRING | Nom d'affichage du lien de suivi |
| `nickname` | STRING | Slug d'URL courte ou surnom du lien de suivi |
| `url` | STRING | URL de suivi complète |
| `primary_url` | STRING | URL de destination (redirection principale) |
| `group` | STRING | Nom du groupe ou du dossier de liens |
| `status` | STRING | Statut du lien (active, paused, etc.) |
| `type` | STRING | Type de lien (standard, rotator, etc.) |
| `created_at` | TIMESTAMP | Horodatage de la création du lien |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour du lien |

### Link Stats

Statistiques quotidiennes de clics et de conversions par lien de suivi.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `link_id` | INTEGER | Identifiant du lien de suivi (clé primaire) |
| `link_name` | STRING | Nom d'affichage du lien de suivi |
| `date` | DATE | Date des statistiques (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | INTEGER | Nombre total de clics |
| `unique_clicks` | INTEGER | Nombre de clics uniques (dédupliqués par visiteur) |
| `actions` | INTEGER | Nombre de conversions de type action (objectifs intermédiaires) |
| `leads` | INTEGER | Nombre de conversions de type lead ou inscription |
| `sales` | INTEGER | Nombre de conversions de type vente |
| `cost` | FLOAT | Dépense publicitaire ou coût total du lien |
| `revenue` | FLOAT | Revenu total généré par les conversions |
| `profit` | FLOAT | Bénéfice net (revenu moins coût) |
| `roi` | FLOAT | Retour sur investissement sous forme décimale (par exemple 2.5 = 250 %) |
| `epc` | FLOAT | Gains par clic |
| `ctr` | FLOAT | Taux de clics sous forme décimale |

### Campaign Stats

Statistiques quotidiennes de clics et de conversions par campagne (projet), avec les actions, les leads et les ventes.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` | INTEGER | Identifiant de la campagne (projet) (clé primaire) |
| `campaign_name` | STRING | Nom de la campagne (projet) |
| `date` | DATE | Date des statistiques (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | INTEGER | Nombre total de clics |
| `unique_clicks` | INTEGER | Nombre de clics uniques |
| `actions` | INTEGER | Nombre de conversions de type action (objectifs intermédiaires) |
| `engagements` | INTEGER | Nombre de conversions de type engagement (lead ou inscription) |
| `sales` | INTEGER | Nombre de conversions de type vente |
| `cost` | FLOAT | Dépense publicitaire ou coût total de la campagne |
| `revenue` | FLOAT | Revenu total des conversions de type vente |
| `profit` | FLOAT | Bénéfice net (revenu moins coût) |
| `roi` | FLOAT | Retour sur investissement sous forme décimale |
| `epc` | FLOAT | Gains par clic |

***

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
