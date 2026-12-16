---
description: 'Connectez Amplitude à QUANTI: en suivant notre guide de configuration.'
---

# Amplitude

{% hint style="info" %}
Synchronisez vos données d'analyse produit Amplitude (utilisateurs actifs, nouveaux utilisateurs, durée des sessions, événements et cohortes) dans votre data warehouse.
{% endhint %}

***

## Prérequis

* Un projet Amplitude.
* L'**API Key** et la **Secret Key** du projet.

***

## Authentification

Le connecteur utilise l'**API Key** et la **Secret Key** de votre projet. Vous les trouverez toutes les deux dans **Amplitude > Settings > Projects > [your project] > General**. Collez-les dans l'écran de configuration.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez vos clés**

Collez votre **API Key** et votre **Secret Key** Amplitude.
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
    active_users {
        STRING segment_label PK
        INTEGER count
    }
    new_users {
        STRING segment_label PK
        INTEGER count
    }
    average_session_length {
        STRING segment_label PK
        FLOAT avg_session_seconds
    }
    events_list {
        STRING event_name PK
        INTEGER totals
    }
    cohorts {
        STRING id PK
        STRING name
        INTEGER size
    }
```

***

## Rapports disponibles

### Active Users

Nombre quotidien d'utilisateurs actifs, une ligne par segment et par jour.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `segment_label` | STRING | Libellé du segment (« All Users » par défaut lorsqu'aucun regroupement n'est appliqué) (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `count` | INTEGER | Nombre d'utilisateurs actifs |

### New Users

Nombre quotidien de nouveaux utilisateurs, une ligne par segment et par jour.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `segment_label` | STRING | Libellé du segment (« All Users » par défaut lorsqu'aucun regroupement n'est appliqué) (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `count` | INTEGER | Nombre de nouveaux utilisateurs |

### Average Session Length

Durée moyenne quotidienne des sessions en secondes, une ligne par segment et par jour.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `segment_label` | STRING | Libellé du segment (« All Users » par défaut lorsqu'aucun regroupement n'est appliqué) (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `avg_session_seconds` | FLOAT | Durée moyenne des sessions en secondes |

### Events List

Une ligne par événement suivi, avec ses métadonnées et son nombre total d'occurrences.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `event_name` | STRING | Nom du type d'événement (par exemple 'AddedToCart') (clé primaire) |
| `hidden` | BOOLEAN | Indique si l'événement est masqué dans les graphiques |
| `deleted` | BOOLEAN | Indique si l'événement a été supprimé |
| `non_active` | BOOLEAN | Indique si l'événement est considéré comme non actif |
| `flow_hidden` | BOOLEAN | Indique si l'événement est masqué dans le graphique des parcours utilisateurs |
| `display_name` | STRING | Nom d'affichage qui remplace celui de l'événement |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `totals` | INTEGER | Nombre total de déclenchements de cet événement |

### Cohorts

Une ligne par cohorte comportementale définie dans Amplitude.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la cohorte (clé primaire) |
| `name` | STRING | Nom d'affichage de la cohorte |
| `cohort_type` | STRING | Type de la cohorte (par exemple 'custom', 'predictive') |
| `created_at` | INTEGER | Horodatage Unix (ms) de la création de la cohorte |
| `last_mod` | INTEGER | Horodatage Unix (ms) de la dernière modification de la cohorte |
| `last_computed` | INTEGER | Horodatage Unix (ms) du dernier calcul de la cohorte |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `size` | INTEGER | Nombre d'utilisateurs dans la cohorte |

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

* Dans `cohorts`, `created_at`, `last_mod` et `last_computed` sont des horodatages Unix en millisecondes.
* Les rapports quotidiens n'ont pas de colonne de date qui leur soit propre : le jour du rapport est stocké dans la colonne `_quanti_date`, que QUANTI: ajoute.
