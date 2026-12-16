---
description: 'Connectez Airtable à QUANTI: en suivant notre guide de configuration.'
---

# Airtable

{% hint style="info" %}
Synchronisez la structure de votre espace de travail Airtable (bases et tables) dans votre data warehouse.
{% endhint %}

***

## Prérequis

* Un compte Airtable ayant accès aux bases que vous souhaitez synchroniser.
* Un Personal Access Token avec le scope `schema.bases:read`.

***

## Authentification

Le connecteur utilise un **Personal Access Token**. Créez-le sur **airtable.com/create/tokens** (**Create new token**) et collez-le dans l'écran de configuration.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez votre jeton**

Collez votre **Personal Access Token** Airtable.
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
    bases {
        STRING id PK
        STRING name
        STRING permission_level
    }
    tables {
        STRING id PK
        STRING base_id PK
        STRING name
    }
    bases ||--o{ tables : "contains"
```

***

## Rapports disponibles

### Bases

Une ligne par base Airtable accessible avec le jeton.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la base (appXXXXXXXX) (clé primaire) |
| `name` | STRING | Nom de la base |
| `permission_level` | STRING | Niveau d'autorisation de l'utilisateur authentifié (none, read, comment, edit, create) |

### Tables

Une ligne par table, toutes bases accessibles confondues.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la table (tblXXXXXXXX) (clé primaire) |
| `base_id` | STRING | Identifiant de la base parente (appXXXXXXXX) (clé primaire) |
| `name` | STRING | Nom de la table |
| `description` | STRING | Description de la table |
| `primary_field_id` | STRING | Identifiant du champ principal de cette table |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | - | Non disponible |
| **Chargement de l'historique** | - | Non disponible |

***

## Notes

* Le connecteur synchronise uniquement les métadonnées de l'espace de travail (bases et tables), pas les enregistrements stockés dans les tables.
