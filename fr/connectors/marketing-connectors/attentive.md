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

## Rapports disponibles

### Webhooks

Liste des abonnements webhook Attentive configurés, avec leurs types d'événements et leur statut.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique du webhook (clé primaire) |
| `url` | STRING | URL de destination qui reçoit les charges utiles du webhook |
| `type` | STRING | Type de webhook : SUBSCRIPTION ou STATIC |
| `events` | STRING | Liste, séparée par des virgules, des types d'événements auxquels le webhook est abonné (par exemple sms.subscribed, sms.sent) |
| `company_id` | STRING | Identifiant de l'entreprise Attentive qui a installé ce webhook |
| `disabled_at` | STRING | Horodatage de la désactivation du webhook (null s'il est actif) |

### Catalog Uploads

Historique des imports du catalogue produits et de leur statut d'ingestion.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `upload_id` | STRING | Identifiant unique de la tâche d'import du catalogue (clé primaire) |
| `status` | STRING | Statut du processus d'import : initialized, validating, validated ou completed |
| `last_updated` | TIMESTAMP | Horodatage de la dernière mise à jour du statut de cet import |
| `validate_only` | BOOLEAN | Indique si cet import était une simple validation (produits non enregistrés dans le catalogue) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `products_received` | INTEGER | Nombre total de produits vus pendant la validation |
| `products_processed` | INTEGER | Nombre de produits validés et ingérés avec succès |

***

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
