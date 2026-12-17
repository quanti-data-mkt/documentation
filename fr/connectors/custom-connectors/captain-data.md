---
description: 'Connectez Captain Data à QUANTI: en suivant notre guide de configuration'
---

# Captain Data

{% hint style="info" %}
Synchronisez vos workflows Captain Data et les exécutions de jobs dans votre data warehouse pour suivre les exécutions et analyser vos automatisations.
{% endhint %}

***

## Prérequis

* Un compte Captain Data avec accès à **Settings > Developers**.
* Le **Project UID** du projet à synchroniser.

***

## Authentification

Le connecteur utilise votre **clé API** Captain Data, associée à l'UID de votre projet.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Trouvez vos identifiants**

Dans Captain Data, allez dans **Settings > Developers** pour trouver votre clé API.
{% endstep %}

{% step %}
**Saisissez vos identifiants**

Saisissez la **Captain Data API Key** et le **Project UID**.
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
    workflows {
        STRING uid PK
        STRING name
        TIMESTAMP created_at
    }
    jobs {
        STRING uid PK
        STRING workflow_uid
        STRING status
        TIMESTAMP start_time
        INTEGER total_row_count
    }
    workflows ||--o{ jobs : "runs"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Jobs

Liste des exécutions de jobs sur tous les workflows Captain Data, avec statut et nombre de lignes.

Table: `jobs`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `uid` (clé) | STRING | Identifiant unique du poste |
| `name` | STRING | Nom du job |
| `status` | STRING | Statut d'exécution du job (par ex. running, finished, failed) |
| `workflow_uid` | STRING | UID du workflow ayant déclenché ce job |
| `workflow_name` | STRING | Nom du workflow qui a déclenché ce job |
| `step_uid` | STRING | UID de l'étape dans le workflow |
| `main_job_uid` | STRING | UID du job parent s'il s'agit d'un sous-job |
| `main_job_name` | STRING | Nom du job parent s'il s'agit d'un sous-job |
| `start_time` | TIMESTAMP | Horodatage de début du job |
| `scheduled_time` | TIMESTAMP | Horodatage de planification du job |
| `finish_time` | TIMESTAMP | Horodatage de fin du job |
| `error_message` | STRING | Message d'erreur si la tâche a échoué |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_row_count` | INTEGER | Nombre total de lignes extraites par ce job |
| `row_count` | INTEGER | Nombre de lignes extraites à cette étape |
| `number_inputs` | INTEGER | Nombre de lignes fournies en entrée à la tâche |

</details>

### Workflows

Liste des définitions de workflows Captain Data du projet.

Table: `workflows`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `uid` (clé) | STRING | Identifiant unique du workflow |
| `name` | STRING | Nom du workflow |
| `created_at` | TIMESTAMP | Horodatage de création du workflow |
| `project_id` | STRING | Identifiant du projet associé |
| `template_uid` | STRING | Identifiant unique du modèle utilisé pour créer ce workflow |
| `steps` | STRING | Étapes du workflow sous forme de tableau JSON |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | Non disponible | - |
| **Chargement de l'historique** | Non disponible | - |

***

## Notes

* `steps` contient les étapes du workflow sous forme de tableau JSON stocké dans une colonne STRING.
