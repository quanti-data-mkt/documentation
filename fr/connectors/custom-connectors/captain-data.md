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

## Rapports disponibles

### Workflows

Définitions des workflows Captain Data du projet.

| Colonne | Type | Description |
|---|---|---|
| `uid` | STRING | Identifiant unique du workflow (clé primaire) |
| `name` | STRING | Nom du workflow |
| `created_at` | TIMESTAMP | Horodatage de création du workflow |
| `project_id` | STRING | Identifiant du projet associé |
| `template_uid` | STRING | Identifiant unique du modèle utilisé pour créer ce workflow |
| `steps` | STRING | Étapes du workflow sous forme de tableau JSON |

### Jobs

Exécutions de jobs sur l'ensemble des workflows Captain Data, avec leur statut et leurs nombres de lignes.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `uid` | STRING | Identifiant unique du job (clé primaire) |
| `name` | STRING | Nom du job |
| `status` | STRING | Statut d'exécution du job (par exemple running, finished, failed) |
| `workflow_uid` | STRING | UID du workflow qui a déclenché ce job |
| `workflow_name` | STRING | Nom du workflow qui a déclenché ce job |
| `step_uid` | STRING | UID de l'étape dans le workflow |
| `main_job_uid` | STRING | UID du job parent s'il s'agit d'un sous-job |
| `main_job_name` | STRING | Nom du job parent s'il s'agit d'un sous-job |
| `start_time` | TIMESTAMP | Horodatage du démarrage du job |
| `scheduled_time` | TIMESTAMP | Horodatage de la planification du job |
| `finish_time` | TIMESTAMP | Horodatage de la fin du job |
| `error_message` | STRING | Message d'erreur si le job a échoué |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_row_count` | INTEGER | Nombre total de lignes extraites par ce job |
| `row_count` | INTEGER | Nombre de lignes extraites à cette étape |
| `number_inputs` | INTEGER | Nombre de lignes d'entrée fournies au job |

***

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
