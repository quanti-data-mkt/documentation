---
description: 'Connectez Aircall à QUANTI: en suivant notre guide de configuration.'
---

# Aircall

{% hint style="info" %}
Ce connecteur utilise l'[Aircall API v1](https://developer.aircall.io/api-references/) avec une authentification par API ID + API Token (HTTP Basic Auth). Il récupère les données de centre d'appels de votre compte Aircall.
{% endhint %}

***

## Vue d'ensemble

Le connecteur Aircall centralise vos données de téléphonie dans votre data warehouse : enregistrements d'appels individuels, configuration des lignes téléphoniques et profils des agents.

Les données se répartissent en deux types :

* **Tables de dimensions** (`numbers`, `users`) : liste des lignes téléphoniques et des agents, actualisée à chaque exécution par insertion append-only.
* **Enregistrements d'appels** (`calls`) : événements d'appels individuels, actualisés avec une fenêtre de rattrapage (lookback window) configurable par delete-insert.

***

## Prérequis

* Un **compte Aircall** actif avec un accès administrateur
* Un **API ID** et un **API Token** : générez-les dans votre Aircall Dashboard, sous **Integrations > API Keys**

{% hint style="warning" %}
L'API Token n'est affiché qu'une seule fois, au moment de sa création. Conservez-le en lieu sûr avant de fermer la fenêtre.
{% endhint %}

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez vos identifiants API**

Renseignez votre **API ID** et votre **API Token**. Les deux sont disponibles dans votre Aircall Dashboard, sous **Integrations > API Keys**.
{% endstep %}

{% step %}
**Sélectionnez vos pre-built reports**

Choisissez les pre-built reports à activer. Vous pouvez activer tous les rapports ou sélectionner uniquement ceux qui correspondent à votre cas d'usage. Consultez la section [Pre-built reports](#pre-built-reports) pour une description de chaque table.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez au connecteur un nom unique au sein de votre projet QUANTI:, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Numbers

Liste de tous les numéros de téléphone (lignes) Aircall configurés dans le compte.

Table: `numbers`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique du numéro de téléphone |
| `name` | STRING | Nom d'affichage du numéro de téléphone |
| `digits` | STRING | Numéro de téléphone au format E.164 |
| `country` | STRING | Code pays ISO 3166-1 alpha-2 du numéro de téléphone |
| `time_zone` | STRING | Fuseau horaire IANA utilisé pour les horaires d'ouverture de ce numéro |
| `open` | BOOLEAN | Indique si la ligne téléphonique est actuellement ouverte aux appels |
| `availability_status` | STRING | Statut de disponibilité actuel du numéro (open, closed, custom) |
| `is_ivr` | BOOLEAN | Indique si ce numéro utilise un menu SVI (serveur vocal interactif, IVR) |
| `live_recording_activated` | BOOLEAN | Indique si l'enregistrement des appels en direct est activé pour ce numéro |
| `created_at` | TIMESTAMP | Horodatage de création du numéro de téléphone (ISO 8601 UTC) |

</details>

### Users

Liste de tous les utilisateurs (agents) Aircall avec leur profil et leur disponibilité.

Table: `users`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique de l'utilisateur |
| `name` | STRING | Nom d'affichage complet de l'utilisateur |
| `email` | STRING | Adresse e-mail de l'utilisateur |
| `available` | BOOLEAN | Indique si l'utilisateur est actuellement disponible pour prendre des appels |
| `availability_status` | STRING | Statut de disponibilité actuel de l'utilisateur (available, unavailable, custom) |
| `created_at` | TIMESTAMP | Horodatage de création du compte utilisateur (ISO 8601 UTC) |
| `time_zone` | STRING | Identifiant de fuseau horaire IANA de l'utilisateur (par ex. Europe/Paris) |
| `language` | STRING | Langue d'interface préférée de l'utilisateur (par exemple en, fr) |
| `substatus` | STRING | Sous-statut de l'utilisateur lorsqu'il est indisponible (par ex. Away, Lunch) |
| `wrap_up_time` | INTEGER | Temps de post-appel configuré pour l'utilisateur, en secondes |
| `extension` | STRING | Numéro de poste interne de l'utilisateur |

</details>

## Tables de faits

### Calls

Enregistrements d'appels individuels filtrés par date de début. Une ligne par appel.

Table: `calls`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique de l'appel |
| `started_at` | TIMESTAMP | Horodatage de début de l'appel (ISO 8601 UTC) |
| `answered_at` | TIMESTAMP | Horodatage de prise de l'appel (ISO 8601 UTC) |
| `ended_at` | TIMESTAMP | Horodatage de fin de l'appel (ISO 8601 UTC) |
| `status` | STRING | Statut de l'appel (répondu, manqué, terminé, messagerie vocale, bloqué) |
| `direction` | STRING | Sens de l'appel (entrant ou sortant) |
| `raw_digits` | STRING | Numéro de téléphone de l'appelant ou de l'appelé |
| `missed_call_reason` | STRING | Motif de l'appel manqué (declined, no_agent_available, out_of_opening_hours, etc.) |
| `archived` | BOOLEAN | Indique si l'appel a été archivé |
| `number_id` | INTEGER | ID du numéro de téléphone Aircall qui a traité l'appel |
| `number_name` | STRING | Nom d'affichage du numéro de téléphone Aircall |
| `number_digits` | STRING | Numéro de téléphone au format E.164 |
| `number_country` | STRING | Code pays ISO 3166-1 alpha-2 du numéro de téléphone |
| `user_id` | INTEGER | ID de l'agent qui a traité l'appel (null pour les appels manqués) |
| `user_name` | STRING | Nom d'affichage de l'agent qui a traité l'appel |
| `user_email` | STRING | Adresse e-mail de l'agent qui a traité l'appel |
| `contact_id` | INTEGER | ID du contact Aircall associé à l'appel |
| `contact_name` | STRING | Nom d'affichage du contact associé à l'appel |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `duration` | INTEGER | Durée de l'appel en secondes |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Options |
|---|---|
| **Fréquence** | Quotidienne (recommandée) ou hebdomadaire |
| **Fenêtre de rattrapage** | 1, 3 ou 5 jours (valeur par défaut : 5) |
| **Chargement de l'historique** | Jusqu'à 365 jours (options rapides de 3, 6 ou 12 mois) |

{% hint style="info" %}
`calls` utilise une stratégie **delete-insert** sur `started_at` pour capter toute mise à jour du statut ou de la durée d'un appel dans la fenêtre de rattrapage. `numbers` et `users` utilisent une insertion **append-only**.
{% endhint %}

***

## Dépannage

<details>

<summary>Erreur d'authentification : 401 Unauthorized</summary>

Vérifiez votre **API ID** et votre **API Token**. Les deux valeurs sont disponibles dans Aircall Dashboard > Integrations > API Keys. Assurez-vous qu'il n'y a pas d'espace en fin de valeur. Si l'erreur persiste, régénérez votre paire de clés API : le jeton n'est affiché qu'une fois à la création, donc si vous l'avez perdu, il vous faut une nouvelle paire.

</details>

<details>

<summary>Des appels récents manquent dans la table calls</summary>

La fenêtre de rattrapage détermine jusqu'où les appels sont récupérés à nouveau. Si des appels apparaissent dans Aircall mais pas dans votre data warehouse, étendez la fenêtre de rattrapage à 5 jours et lancez une synchronisation manuelle. Les appels sont indexés par `started_at` : ceux qui ont commencé en dehors de la fenêtre ne sont donc pas récupérés à nouveau.

</details>

<details>

<summary>user_id est nul sur certains enregistrements d'appels</summary>

`user_id` est nul pour les appels manqués auxquels aucun agent n'a répondu. C'est le comportement attendu de l'API : les appels manqués n'ont pas d'agent associé.

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>
