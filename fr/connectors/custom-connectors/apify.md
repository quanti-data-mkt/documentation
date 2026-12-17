---
description: 'Connectez Apify à QUANTI: en suivant notre guide de configuration.'
---

# Apify

{% hint style="info" %}
Synchronisez vos actors Apify et l'historique de leurs exécutions (statut, durée, consommation de calcul et coût) dans votre data warehouse.
{% endhint %}

***

## Prérequis

* Un compte Apify.
* Un jeton d'API Apify.

***

## Authentification

Le connecteur utilise un **API token**. Générez-le dans **Apify Console > Settings > API & Integrations** et collez-le dans l'écran de configuration.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez votre jeton d'API**

Collez votre **Apify API Token**.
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
    actors {
        STRING actor_id PK
        STRING name
        INTEGER total_runs
    }
    actor_runs {
        STRING run_id PK
        STRING actor_id
        STRING status
        TIMESTAMP started_at
        FLOAT usage_total_usd
    }
    actors ||--o{ actor_runs : "runs"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Actors

Liste actuelle des actors Apify de l'utilisateur, avec métadonnées et statistiques d'exécution.

Table: `actors`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `actor_id` (clé) | STRING | Identifiant unique de l'actor |
| `name` | STRING | Slug interne de l'actor |
| `username` | STRING | Nom d'utilisateur du propriétaire de l'actor |
| `title` | STRING | Titre d'affichage de l'actor |
| `description` | STRING | Description de ce que fait l'actor |
| `created_at` | TIMESTAMP | Horodatage de création de l'actor |
| `modified_at` | TIMESTAMP | Horodatage de la dernière modification |
| `last_run_started_at` | TIMESTAMP | Horodatage de l'exécution la plus récente |
| `is_public` | BOOLEAN | Indique si l'actor est publiquement disponible sur la marketplace Apify |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_runs` | INTEGER | Nombre total d'exécutions de cet actor |

</details>

## Tables de faits

### Actor Runs

Historique quotidien des exécutions d'actors Apify avec métriques d'exécution et consommation de calcul.

Table: `actor_runs`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `run_id` (clé) | STRING | Identifiant unique de l'exécution de l'actor |
| `actor_id` | STRING | ID de l'actor exécuté |
| `user_id` | STRING | ID de l'utilisateur qui a lancé l'exécution |
| `actor_task_id` | STRING | ID de la tâche de l'actor si l'exécution a été déclenchée par une tâche planifiée |
| `status` | STRING | Statut d'exécution final (SUCCEEDED, FAILED, ABORTED, TIMED-OUT, etc.) |
| `started_at` | TIMESTAMP | Horodatage de début de l'exécution |
| `finished_at` | TIMESTAMP | Horodatage de fin de l'exécution |
| `build_id` | STRING | ID du build de l'actor utilisé pour cette exécution |
| `build_number` | STRING | Numéro de version du build de l'actor |
| `default_dataset_id` | STRING | ID du dataset de sortie par défaut pour cette exécution |
| `meta_origin` | STRING | Mode de déclenchement de l'exécution (API, MANUAL, SCHEDULER, WEBHOOK, etc.) |
| `meta_schedule_id` | STRING | ID de la planification qui a déclenché cette exécution, le cas échéant |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `usage_total_usd` | FLOAT | Coût total de l'exécution en USD |
| `compute_units` | FLOAT | Unités de calcul consommées par cette exécution (unité de facturation Apify) |
| `duration_millis` | FLOAT | Durée totale réelle de l'exécution en millisecondes |
| `run_time_secs` | FLOAT | Temps d'exécution actif en secondes |
| `mem_avg_bytes` | FLOAT | Utilisation moyenne de la RAM en octets pendant l'exécution |
| `mem_max_bytes` | FLOAT | Pic d'utilisation de la RAM en octets pendant l'exécution |
| `net_rx_bytes` | FLOAT | Total des données réseau reçues en octets |
| `net_tx_bytes` | FLOAT | Total des données réseau transmises en octets |
| `restart_count` | INTEGER | Nombre de redémarrages du processus de l'actor |
| `resurrect_count` | INTEGER | Nombre de relances de l'exécution après un échec |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3, 5 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3 mois, 6 mois, 12 mois ou dates personnalisées |
