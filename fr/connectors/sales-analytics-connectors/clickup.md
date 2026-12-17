---
description: 'Connectez ClickUp à QUANTI: en suivant notre guide de configuration.'
---

# ClickUp

{% hint style="info" %}
Synchronisez vos données de gestion de projet ClickUp (espaces, tâches, suivi du temps) dans votre data warehouse pour le suivi des tâches et l'analyse de la productivité et du temps passé.
{% endhint %}

***

## Prérequis

* Un compte **ClickUp** avec accès à **Settings > Apps > API Token**.

***

## Authentification

Le connecteur utilise un **Personal API Token**, généré dans ClickUp sous **Settings > Apps > API Token**. Le jeton commence par `pk_` et n'expire jamais.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Générez un Personal API Token**

Dans ClickUp, allez dans **Settings > Apps > API Token** et générez un Personal API Token.
{% endstep %}

{% step %}
**Saisissez votre jeton**

Saisissez votre **Personal API Token**.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser : espaces, tâches et entrées de temps.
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
    spaces {
        STRING id PK
        STRING name
    }
    tasks {
        STRING id PK
        STRING space_id
        STRING list_id
        STRING status_status
        STRING date_updated
    }
    time_entries {
        STRING id PK
        STRING task_id
        INTEGER user_id
        STRING start
        STRING duration
    }
    spaces ||--o{ tasks : "contains"
    tasks ||--o{ time_entries : "tracked on"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Spaces

Liste de tous les espaces de l'espace de travail.

Table: `spaces`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de l'espace |
| `name` | STRING | Nom de l'espace |
| `color` | STRING | Couleur hexadécimale attribuée à l'espace (null si non définie) |
| `private` | BOOLEAN | Indique si l'espace est privé |
| `archived` | BOOLEAN | Indique si l'espace est archivé |
| `admin_can_manage` | BOOLEAN | Indique si les administrateurs peuvent gérer cet espace |

</details>

## Tables de faits

### Tasks

Instantané quotidien des tâches mises à jour au cours des 30 derniers jours dans l'espace de travail.

Table: `tasks`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de la tâche |
| `name` | STRING | Nom de la tâche |
| `status_status` | STRING | Nom du statut de la tâche (par ex. Open, In Progress, Done) |
| `status_type` | STRING | Type de catégorie de statut (open, in_progress, done, closed) |
| `status_color` | STRING | Couleur hexadécimale du statut |
| `orderindex` | STRING | Position de la tâche dans sa liste |
| `date_created` | STRING | Horodatage de création de la tâche en millisecondes Unix |
| `date_updated` | STRING | Horodatage de dernière mise à jour de la tâche en millisecondes Unix |
| `date_closed` | STRING | Horodatage de clôture de la tâche en millisecondes Unix (null si non clôturée) |
| `due_date` | STRING | Date d'échéance de la tâche en millisecondes Unix (null si non définie) |
| `start_date` | STRING | Date de début de la tâche en millisecondes Unix (null si non définie) |
| `time_estimate` | STRING | Temps estimé pour terminer la tâche en millisecondes (null si non défini) |
| `priority_priority` | STRING | Nom du niveau de priorité (urgent, high, normal, low), null si non défini |
| `priority_color` | STRING | Couleur hexadécimale du niveau de priorité, null si non définie |
| `list_id` | STRING | ID de la liste à laquelle appartient la tâche |
| `list_name` | STRING | Nom de la liste à laquelle appartient la tâche |
| `folder_id` | STRING | ID du dossier contenant la liste |
| `folder_name` | STRING | Nom du dossier contenant la liste |
| `space_id` | STRING | ID de l'espace contenant la tâche |
| `creator_id` | INTEGER | ID utilisateur du créateur de la tâche |
| `creator_username` | STRING | Nom d'utilisateur du créateur de la tâche |
| `url` | STRING | URL directe de la tâche dans ClickUp |

</details>

### Time Entries

Entrées de suivi du temps enregistrées par jour sur l'ensemble de l'espace de travail.

Table: `time_entries`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de la saisie de temps |
| `wid` | STRING | ID de l'espace de travail (équipe) auquel appartient la saisie de temps |
| `user_id` | INTEGER | ID de l'utilisateur qui a saisi le temps |
| `user_username` | STRING | Nom d'utilisateur de la personne ayant saisi le temps |
| `user_email` | STRING | Adresse e-mail de l'utilisateur qui a saisi le temps |
| `task_id` | STRING | ID de la tâche associée (null si non liée à une tâche) |
| `task_name` | STRING | Nom de la tâche associée (null si non liée à une tâche) |
| `start` | STRING | Horodatage de début de l'entrée de temps, en millisecondes Unix |
| `end` | STRING | Horodatage de fin de l'entrée de temps en millisecondes Unix |
| `billable` | BOOLEAN | Indique si la saisie de temps est facturable |
| `description` | STRING | Description ou note de l'entrée de temps |
| `source` | STRING | Source de l'entrée de temps (clickup, chrome, etc.) |
| `at` | STRING | Horodatage de dernière modification de cette entrée de temps, en millisecondes Unix |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `duration` | STRING | Durée de l'entrée de temps en millisecondes |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3 ou 5 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3, 6 ou 12 mois, ou dates personnalisées |

***

## Notes

* Les dates et les horodatages (`date_*`, `due_date`, `start_date`, `start`, `end`, `at`) sont stockés sous forme d'**horodatages Unix en millisecondes**, dans des colonnes STRING.
* Les durées (`time_estimate`, `duration`) sont en **millisecondes**, dans des colonnes STRING.
* Le rapport Tasks ne couvre que les tâches mises à jour au cours des 30 derniers jours.
* Seul le premier espace de travail accessible avec le jeton est synchronisé.
* Time Entries ne contient que les entrées de l'utilisateur propriétaire du jeton d'API.
