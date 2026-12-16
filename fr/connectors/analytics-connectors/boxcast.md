---
description: 'Connectez BoxCast à QUANTI: en suivant notre guide de configuration.'
---

# BoxCast

{% hint style="info" %}
Synchronisez vos données de diffusion en direct BoxCast (diffusions avec métriques de visionnage, chaînes) dans votre data warehouse pour analyser la performance de vos diffusions.
{% endhint %}

***

## Prérequis

* Un **Client ID** et un **Client Secret**, obtenus en faisant enregistrer une application cliente d'API auprès du support client de BoxCast.

***

## Authentification

Le connecteur utilise le flux **OAuth 2.0 client credentials** : votre Client ID et votre Client Secret servent à demander un jeton d'accès.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Faites enregistrer un client d'API**

Contactez le support client de BoxCast pour faire enregistrer un client d'API et recevoir un Client ID et un Client Secret.
{% endstep %}

{% step %}
**Saisissez vos identifiants**

Saisissez votre **Client ID** et votre **Client Secret**.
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
    channels {
        STRING id PK
        STRING name
    }
    broadcasts {
        STRING id PK
        STRING channel_id
        TIMESTAMP starts_at
        INTEGER total_view_count
        FLOAT total_minutes_viewed
    }
    channels ||--o{ broadcasts : "hosts"
```

***

## Rapports disponibles

### Broadcasts

Instantané quotidien de toutes les diffusions, avec leurs métriques de visionnage cumulées.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la diffusion (clé primaire) |
| `name` | STRING | Titre de la diffusion |
| `channel_id` | STRING | Identifiant de la chaîne à laquelle appartient cette diffusion |
| `stream_source` | STRING | Source du flux de la diffusion (par exemple rtmp, upload) |
| `boxcaster_id` | STRING | Identifiant de l'encodeur (BoxCaster) utilisé pour la diffusion |
| `boxcaster_name` | STRING | Nom de l'encodeur utilisé pour la diffusion |
| `starts_at` | TIMESTAMP | Heure de début prévue ou réelle de la diffusion (ISO 8601) |
| `stops_at` | TIMESTAMP | Heure de fin prévue ou réelle de la diffusion (ISO 8601) |
| `timeframe` | STRING | Statut temporel de la diffusion : past, future ou current |
| `is_private` | BOOLEAN | Indique si la diffusion est privée (non listée publiquement) |
| `is_ticketed` | BOOLEAN | Indique si la diffusion nécessite un billet pour être regardée |
| `ticket_price` | FLOAT | Prix du billet dans la devise du compte (0 si gratuit) |
| `viewer_url` | STRING | URL publique où les spectateurs peuvent regarder la diffusion |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_view_count` | INTEGER | Nombre total de vues (direct et enregistrement) depuis la création de la diffusion |
| `total_minutes_viewed` | FLOAT | Temps de visionnage total en minutes, tous spectateurs confondus |
| `total_active_viewer_count` | INTEGER | Pic du nombre de spectateurs actifs simultanés pendant la diffusion |

### Channels

Liste des chaînes avec leur configuration.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la chaîne (clé primaire) |
| `name` | STRING | Nom d'affichage de la chaîne |
| `description` | STRING | Texte de description de la chaîne |
| `is_ticketed` | BOOLEAN | Indique si l'accès à la chaîne nécessite un billet |
| `ticket_price` | FLOAT | Prix du billet d'accès à la chaîne dans la devise du compte |
| `static_playlist_url` | STRING | URL statique de la playlist HLS de la chaîne |

***

## Planification

| Paramètre | Par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | Non disponible | - |
| **Chargement de l'historique** | Non disponible | - |

***

## Notes

* Broadcasts est un instantané chargé en mode append : chaque synchronisation ajoute une ligne par diffusion, avec ses métriques de visionnage cumulées au moment de la synchronisation. N'additionnez pas les métriques de plusieurs synchronisations.
