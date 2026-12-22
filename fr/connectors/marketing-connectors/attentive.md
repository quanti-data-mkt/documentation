---
description: 'Connectez Attentive à QUANTI: en suivant notre guide de configuration.'
---

# Attentive

{% hint style="info" %}
Synchronisez dans votre data warehouse les données de configuration de votre marketing SMS Attentive (webhooks et imports du catalogue produits) pour le suivi opérationnel.
{% endhint %}

***

## Prérequis

* Un compte Attentive avec accès à la **Marketplace**, pour créer une application personnalisée.

***

## Authentification

Le connecteur utilise une **clé API**. Elle est envoyée comme jeton Bearer dans l'en-tête Authorization de chaque requête.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Générez une clé API**

Dans Attentive, ouvrez **Marketplace > Create App**, donnez à l'application l'accès aux API nécessaires, puis copiez la clé API. Elle n'est affichée qu'une seule fois.
{% endstep %}

{% step %}
**Saisissez la clé API**

Collez la clé dans le champ **Attentive API Key**.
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
    webhook {
        STRING id PK
        STRING type
        STRING company_id
    }
    catalog_upload {
        STRING upload_id PK
        STRING status
        INTEGER products_processed
    }
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Catalog Uploads

Historique des imports du catalogue produits et de leur statut d'ingestion.

Table: `catalog_upload`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `upload_id` (clé) | STRING | Identifiant unique du job d'import du catalogue |
| `status` | STRING | Statut du processus d'import : initialized, validating, validated ou completed |
| `last_updated` | TIMESTAMP | Horodatage de la dernière mise à jour du statut de cet import |
| `validate_only` | BOOLEAN | Indique si cet import était une simple validation (produits non enregistrés dans le catalogue) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `products_received` | INTEGER | Nombre total de produits vus pendant la validation |
| `products_processed` | INTEGER | Nombre de produits validés et intégrés avec succès |

</details>

### Webhooks

Liste des abonnements webhook Attentive configurés, avec leurs types d'événements et leur statut.

Table: `webhook`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique du webhook |
| `url` | STRING | URL de destination recevant les payloads de webhook |
| `type` | STRING | Type de webhook : SUBSCRIPTION ou STATIC |
| `events` | STRING | Liste des types d'événements souscrits, séparés par des virgules (par ex. sms.subscribed, sms.sent) |
| `company_id` | STRING | Identifiant de l'entreprise Attentive ayant installé ce webhook |
| `disabled_at` | STRING | Horodatage de désactivation du webhook (null si actif) |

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

## Remarques

* `disabled_at` est stocké sous forme de texte (STRING), et non d'horodatage.
* Catalog Uploads est chargé en mode append : chaque synchronisation ajoute de nouvelles lignes, un même import peut donc apparaître plusieurs fois.
