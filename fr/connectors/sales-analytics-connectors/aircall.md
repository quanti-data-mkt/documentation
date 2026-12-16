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

## Pre-built reports

Le connecteur fournit **3 tables pre-built** organisées en deux groupes : enregistrements d'appels et annuaire.

### Modèle de données

<a href="https://dbdiagram.io/e/6a9add725450bea1bef14411/6a9addda5450bea1bef1498c" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

```mermaid
erDiagram
    numbers {
        integer id PK
        string name
        string digits
        string country
        string time_zone
        boolean open
        string availability_status
        boolean is_ivr
        boolean live_recording_activated
        timestamp created_at
    }
    users {
        integer id PK
        string name
        string email
        boolean available
        string availability_status
        timestamp created_at
        string time_zone
        string language
        string substatus
        integer wrap_up_time
        string extension
    }
    calls {
        integer id PK
        timestamp started_at
        timestamp answered_at
        timestamp ended_at
        integer duration
        string status
        string direction
        string raw_digits
        string missed_call_reason
        boolean archived
        integer number_id
        string number_name
        string number_digits
        string number_country
        integer user_id
        string user_name
        string user_email
        integer contact_id
        string contact_name
    }

    numbers ||--o{ calls : "number_id"
    users ||--o{ calls : "user_id"
```

### Enregistrements d'appels

| Table | Description |
|---|---|
| `calls` | Enregistrements d'appels individuels filtrés par date de début. Une ligne par appel, avec le sens (inbound/outbound), le statut (answered, missed, done, voicemail, blocked), la durée, l'agent qui a traité l'appel, le numéro de téléphone et le contact associé. Clé : `id`. Actualisée par delete-insert sur `started_at`. |

### Annuaire

| Table | Description |
|---|---|
| `numbers` | Toutes les lignes téléphoniques Aircall configurées dans le compte : nom, numéro E.164, pays, fuseau horaire, indicateur SVI, paramètre d'enregistrement et statut de disponibilité actuel. Actualisée à chaque exécution (append-only). |
| `users` | Tous les agents Aircall (utilisateurs) : nom, e-mail, disponibilité, sous-statut, temps de post-appel, extension et fuseau horaire. Actualisée à chaque exécution (append-only). |

***

<a href="https://dbdiagram.io/e/6a9add725450bea1bef14411/6a9addda5450bea1bef1498c" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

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

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://docs.quanti.io

</details>
