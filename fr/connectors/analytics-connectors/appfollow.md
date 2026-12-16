---
description: 'Connectez AppFollow à QUANTI: en suivant notre guide de configuration.'
---

# AppFollow

{% hint style="info" %}
Synchronisez les avis des boutiques d'applications et l'historique quotidien des notes de votre application mobile depuis AppFollow dans votre data warehouse.
{% endhint %}

***

## Prérequis

* Un compte AppFollow avec le rôle **Owner** ou **Admin** (eux seuls peuvent créer des jetons d'API).
* L'identifiant externe de votre application : identifiant numérique de l'Apple App Store ou nom de package Google Play.

***

## Authentification

Le connecteur utilise un **API token**. Générez-le sur l'**API Dashboard** (page de gestion des API) de votre compte AppFollow et collez-le dans l'écran de configuration, avec l'identifiant externe de votre application.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez votre jeton et votre application**

Collez votre **AppFollow API Token** et saisissez l'**App External ID** (par exemple `284882215` ou `com.example.app`). Vous le trouverez dans l'URL de la boutique d'applications ou dans AppFollow, dans les détails de l'application.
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
    ratings_history {
        DATE date PK
        STRING ext_id PK
        STRING store PK
        STRING country PK
        FLOAT rating
        INTEGER ratings_count
    }
    reviews {
        STRING id PK
        STRING ext_id
        DATE date
        INTEGER rating
    }
```

***

## Rapports disponibles

### Reviews

Une ligne par avis de boutique d'applications, avec sa note, son contenu et ses métadonnées.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant interne AppFollow de l'avis (clé primaire) |
| `review_id` | STRING | Identifiant de l'avis propre à la boutique |
| `ext_id` | STRING | Identifiant externe de l'application dans la boutique |
| `app_id` | INTEGER | Identifiant interne AppFollow de l'application |
| `date` | DATE | Date de publication de l'avis dans la boutique |
| `title` | STRING | Titre de l'avis |
| `content` | STRING | Texte complet de l'avis |
| `author` | STRING | Nom d'affichage de l'auteur de l'avis |
| `user_id` | STRING | Identifiant de l'utilisateur fourni par la boutique |
| `store` | STRING | Boutique d'applications où l'avis a été publié (as/gp/ms/am/mc) |
| `app_version` | STRING | Version de l'application utilisée par l'auteur de l'avis |
| `locale` | STRING | Code pays à deux lettres de l'auteur de l'avis |
| `is_answer` | BOOLEAN | True si le développeur a répondu à cet avis |
| `was_changed` | BOOLEAN | True si l'avis a été modifié par l'utilisateur |
| `created` | TIMESTAMP | Horodatage de la collecte de cet avis par AppFollow |
| `updated` | TIMESTAMP | Horodatage de la dernière mise à jour de cet avis |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `rating` | INTEGER | Note en étoiles donnée par l'auteur de l'avis (de 1 à 5) |
| `rating_prev` | INTEGER | Note précédente, avant la modification de l'avis |

### Ratings History

Historique quotidien des notes, une ligne par jour, application, boutique et pays.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du relevé des notes (clé primaire) |
| `ext_id` | STRING | Identifiant externe de l'application dans la boutique (clé primaire) |
| `store` | STRING | Plateforme de la boutique d'applications (as/gp/ms/am/mc) (clé primaire) |
| `country` | STRING | Code pays à deux lettres du marché de la boutique (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `rating` | FLOAT | Note moyenne de l'application pour la journée |
| `ratings_count` | INTEGER | Nombre de nouvelles notes reçues dans la journée |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 4 h 00 | - |
| **Fenêtre de rattrapage** | 3 jours | 1, 3 ou 7 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3 mois, 6 mois, 12 mois ou dates personnalisées |

***

## Notes

* Un connecteur synchronise une seule application : celle dont vous saisissez l'identifiant externe lors de la configuration.
* Codes des boutiques : `as`, `gp`, `ms`, `am`, `mc`.
