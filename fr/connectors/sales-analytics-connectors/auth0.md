---
description: 'Connectez Auth0 à QUANTI: en suivant notre guide de configuration.'
---

# Auth0

{% hint style="info" %}
Synchronisez les données de votre tenant Auth0 (utilisateurs, logs, organisations, rôles) dans votre data warehouse pour analyser la gestion des identités et des accès.
{% endhint %}

***

## Prérequis

* Un tenant Auth0.
* Une application **Machine-to-Machine** dans Auth0, autorisée à accéder à l'Auth0 Management API (v2) avec les scopes requis.

***

## Authentification

Le connecteur utilise le **Client ID** et le **Client Secret** de votre application Machine-to-Machine, ainsi que votre domaine Auth0.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Créez une application Machine-to-Machine**

Dans l'Auth0 Dashboard, accédez à **Applications** et créez une application Machine-to-Machine.
{% endstep %}

{% step %}
**Autorisez la Management API**

Autorisez l'application à accéder à l'Auth0 Management API avec les scopes requis.
{% endstep %}

{% step %}
**Saisissez vos identifiants**

Saisissez votre **Auth0 Domain** (par exemple `your-tenant.auth0.com`, disponible dans **Applications > Applications > [your app] > Settings**), le **Client ID** et le **Client Secret** de l'application.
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
    users {
        STRING user_id PK
        STRING email
        TIMESTAMP created_at
        INTEGER logins_count
    }
    logs {
        STRING log_id PK
        TIMESTAMP date
        STRING type
        STRING user_id
        STRING client_id
    }
    organizations {
        STRING id PK
        STRING name
    }
    roles {
        STRING id PK
        STRING name
    }
    users ||--o{ logs : "triggers"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 4 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Organizations

Toutes les organisations définies dans le tenant Auth0.

Table: `organizations`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de l'organisation |
| `name` | STRING | Nom technique de l'organisation |
| `display_name` | STRING | Nom d'affichage lisible de l'organisation |

</details>

### Roles

Tous les rôles définis dans le tenant Auth0.

Table: `roles`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique du rôle |
| `name` | STRING | Nom du rôle |
| `description` | STRING | Description du rôle |

</details>

### Users

Tous les utilisateurs du tenant Auth0 avec leur profil et leurs statistiques de connexion.

Table: `users`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `user_id` (clé) | STRING | Identifiant unique de l'utilisateur |
| `email` | STRING | Adresse e-mail de l'utilisateur |
| `email_verified` | BOOLEAN | Indique si l'adresse e-mail de l'utilisateur a été vérifiée |
| `name` | STRING | Nom d'affichage complet |
| `nickname` | STRING | Pseudo de l'utilisateur |
| `given_name` | STRING | Prénom |
| `family_name` | STRING | Nom de famille |
| `created_at` | TIMESTAMP | Horodatage de création du compte |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour du profil |
| `last_login` | TIMESTAMP | Horodatage de la dernière connexion |
| `last_ip` | STRING | Adresse IP de la dernière connexion |
| `blocked` | BOOLEAN | Indique si le compte utilisateur est bloqué |
| `picture` | STRING | URL de l'avatar ou de la photo de profil |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `logins_count` | INTEGER | Nombre total de connexions |

</details>

## Tables de faits

### Logs

Événements du journal d'activité du tenant Auth0, une entrée par événement d'authentification ou de gestion.

Table: `logs`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `log_id` (clé) | STRING | Identifiant unique de l'événement de journal |
| `date` | TIMESTAMP | Horodatage de l'événement de log (ISO 8601) |
| `type` | STRING | Code du type d'événement (ex. 's' pour succès, 'f' pour échec, 'sapi' pour un appel à la Management API) |
| `description` | STRING | Description lisible de l'événement |
| `client_id` | STRING | ID de l'application associée à l'événement |
| `client_name` | STRING | Nom de l'application associée à l'événement |
| `user_id` | STRING | ID de l'utilisateur qui a déclenché l'événement |
| `user_name` | STRING | Nom ou email de l'utilisateur qui a déclenché l'événement |
| `ip` | STRING | Adresse IP d'où provient l'événement |
| `connection` | STRING | Nom de la connexion (fournisseur d'identité) utilisée pour l'événement |
| `is_mobile` | BOOLEAN | Indique si l'événement provient d'un appareil mobile |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3, 5 jours |
| **Chargement de l'historique** | Jusqu'à 365 jours | 3, 6, 12 mois ou dates personnalisées |

***

## Notes

* Les logs sont datés d'après l'horodatage de l'événement (`date`). Users, Organizations et Roles sont des listes complètes du tenant.
