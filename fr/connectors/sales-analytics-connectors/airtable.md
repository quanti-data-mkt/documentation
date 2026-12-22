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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Bases

Table de dimensions listant toutes les bases Airtable accessibles par le jeton authentifié.

Table: `bases`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de la base (appXXXXXXXX) |
| `name` | STRING | Nom de base |
| `permission_level` | STRING | Niveau d'autorisation de l'utilisateur authentifié (none, read, comment, edit, create) |

</details>

### Tables

Table de dimensions listant toutes les tables de toutes les bases Airtable accessibles, avec le nombre de champs et de vues.

Table: `tables`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de la table (tblXXXXXXXX) |
| `base_id` (clé) | STRING | Identifiant de la base parente (appXXXXXXXX) |
| `name` | STRING | Nom de la table |
| `description` | STRING | Description de la table |
| `primary_field_id` | STRING | Identifiant du champ principal de cette table |

</details>

<!-- End of the pre-built reports -->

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
