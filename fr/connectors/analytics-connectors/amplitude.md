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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 5 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Cohorts

Liste des cohortes comportementales définies dans Amplitude.

Table: `cohorts`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de la cohorte |
| `name` | STRING | Nom d'affichage de la cohorte |
| `cohort_type` | STRING | Type de la cohorte (par exemple 'custom', 'predictive') |
| `created_at` | INTEGER | Horodatage Unix (ms) de création de la cohorte |
| `last_mod` | INTEGER | Horodatage Unix (ms) de la dernière modification de la cohorte |
| `last_computed` | INTEGER | Horodatage Unix (ms) du dernier calcul de la cohorte |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `size` | INTEGER | Nombre d'utilisateurs dans la cohorte |

</details>

### Events List

Liste de tous les événements suivis avec leurs métadonnées et leurs totaux.

Table: `events_list`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `event_name` (clé) | STRING | Nom du type d'événement (ex. 'AddedToCart') |
| `hidden` | BOOLEAN | Indique si l'événement est masqué dans les graphiques |
| `deleted` | BOOLEAN | Indique si l'événement a été supprimé |
| `non_active` | BOOLEAN | Indique si l'événement est considéré comme non actif |
| `flow_hidden` | BOOLEAN | Indique si l'événement est masqué dans le graphique des parcours utilisateurs |
| `display_name` | STRING | Nom d'affichage de remplacement de l'événement |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `totals` | INTEGER | Nombre total de déclenchements de cet événement |

</details>

## Tables de faits

### Active Users

Nombre quotidien d'utilisateurs actifs par segment.

Table: `active_users`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `segment_label` (clé) | STRING | Libellé du segment ('All Users' par défaut quand aucun regroupement n'est appliqué) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `count` | INTEGER | Nombre d'utilisateurs actifs |

</details>

### Average Session Length

Durée moyenne quotidienne des sessions en secondes.

Table: `average_session_length`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `segment_label` (clé) | STRING | Libellé du segment ('All Users' par défaut quand aucun regroupement n'est appliqué) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `avg_session_seconds` | FLOAT | Durée moyenne des sessions en secondes |

</details>

### New Users

Nombre quotidien de nouveaux utilisateurs par segment.

Table: `new_users`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `segment_label` (clé) | STRING | Libellé du segment ('All Users' par défaut quand aucun regroupement n'est appliqué) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `count` | INTEGER | Nombre de nouveaux utilisateurs |

</details>

<!-- End of the pre-built reports -->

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
