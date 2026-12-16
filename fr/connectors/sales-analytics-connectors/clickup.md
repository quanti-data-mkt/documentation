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

## Rapports disponibles

### Spaces

Liste des espaces non archivés de votre premier espace de travail ClickUp.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de l'espace (clé primaire) |
| `name` | STRING | Nom de l'espace |
| `color` | STRING | Couleur hexadécimale attribuée à l'espace (null si non définie) |
| `private` | BOOLEAN | Indique si l'espace est privé |
| `archived` | BOOLEAN | Indique si l'espace est archivé |
| `admin_can_manage` | BOOLEAN | Indique si les administrateurs peuvent gérer cet espace |

### Tasks

Instantané quotidien des tâches mises à jour au cours des 30 derniers jours dans l'espace de travail.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la tâche (clé primaire) |
| `name` | STRING | Nom de la tâche |
| `status_status` | STRING | Nom du statut de la tâche (par exemple Open, In Progress, Done) |
| `status_type` | STRING | Type de catégorie du statut (open, in_progress, done, closed) |
| `status_color` | STRING | Couleur hexadécimale du statut |
| `orderindex` | STRING | Position de la tâche dans sa liste |
| `date_created` | STRING | Horodatage de la création de la tâche, en millisecondes Unix |
| `date_updated` | STRING | Horodatage de la dernière mise à jour de la tâche, en millisecondes Unix |
| `date_closed` | STRING | Horodatage de la clôture de la tâche, en millisecondes Unix (null si elle n'est pas clôturée) |
| `due_date` | STRING | Date d'échéance de la tâche, en millisecondes Unix (null si non définie) |
| `start_date` | STRING | Date de début de la tâche, en millisecondes Unix (null si non définie) |
| `time_estimate` | STRING | Temps estimé pour réaliser la tâche, en millisecondes (null si non défini) |
| `priority_priority` | STRING | Nom du niveau de priorité (urgent, high, normal, low), null si non défini |
| `priority_color` | STRING | Couleur hexadécimale du niveau de priorité, null si non défini |
| `list_id` | STRING | Identifiant de la liste à laquelle la tâche appartient |
| `list_name` | STRING | Nom de la liste à laquelle la tâche appartient |
| `folder_id` | STRING | Identifiant du dossier qui contient la liste |
| `folder_name` | STRING | Nom du dossier qui contient la liste |
| `space_id` | STRING | Identifiant de l'espace qui contient la tâche |
| `creator_id` | INTEGER | Identifiant utilisateur du créateur de la tâche |
| `creator_username` | STRING | Nom d'utilisateur du créateur de la tâche |
| `url` | STRING | URL directe de la tâche dans ClickUp |

### Time Entries

Entrées de suivi du temps du propriétaire du jeton, par jour.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de l'entrée de temps (clé primaire) |
| `wid` | STRING | Identifiant de l'espace de travail (team) auquel l'entrée de temps appartient |
| `user_id` | INTEGER | Identifiant de l'utilisateur qui a saisi le temps |
| `user_username` | STRING | Nom d'utilisateur de l'utilisateur qui a saisi le temps |
| `user_email` | STRING | Adresse e-mail de l'utilisateur qui a saisi le temps |
| `task_id` | STRING | Identifiant de la tâche associée (null si l'entrée n'est liée à aucune tâche) |
| `task_name` | STRING | Nom de la tâche associée (null si l'entrée n'est liée à aucune tâche) |
| `start` | STRING | Horodatage de début de l'entrée de temps, en millisecondes Unix |
| `end` | STRING | Horodatage de fin de l'entrée de temps, en millisecondes Unix |
| `billable` | BOOLEAN | Indique si l'entrée de temps est facturable |
| `description` | STRING | Description ou note de l'entrée de temps |
| `source` | STRING | Source de l'entrée de temps (clickup, chrome, etc.) |
| `at` | STRING | Horodatage de la dernière modification de cette entrée de temps, en millisecondes Unix |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `duration` | STRING | Durée de l'entrée de temps, en millisecondes |

***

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
