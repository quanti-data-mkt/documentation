---
description: 'Connectez Mirakl Seller à QUANTI: en suivant notre guide de configuration.'
---

# Mirakl Seller

{% hint style="warning" %}
Ce connecteur est actuellement en **bêta**.
{% endhint %}

<a href="https://dbdiagram.io/e/69d8d8550f7c9ef2c0c6d4ad/69d8d890808962968466e347" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Mirakl à QUANTI:, vous avez besoin des éléments suivants :

* Un accès en tant que vendeur à une marketplace propulsée par [Mirakl](https://www.mirakl.com)
* L'URL de l'instance de votre marketplace (par exemple `https://your-instance.mirakl.net`)
* Une clé API vendeur générée depuis votre tableau de bord vendeur Mirakl

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez votre compte

Saisissez vos identifiants :

* **Marketplace URL** : l'URL de base de l'instance de votre marketplace Mirakl
* **API Key** : votre clé API vendeur

Pour récupérer votre clé API, connectez-vous à votre tableau de bord vendeur Mirakl et accédez à **My Account > API Key**.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Ce nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}
{% endstepper %}

***

## Pre-built reports

* **shop\_history** : historique des paramètres, du statut et de la configuration de la boutique (nom, devise, délai de préparation, canaux, facturation, TVA et coordonnées de contact).
* **shop\_stats** : métriques quotidiennes agrégées de performance de la boutique par canal (taux d'acceptation, taux d'annulation, taux d'incident, taux de remboursement, taux d'expédition en retard, chiffre d'affaires, panier moyen et note du vendeur).
* **order** : commandes avec leur statut, leurs montants, le workflow de paiement, les informations de livraison du client et les détails de traitement de la commande.
* **order\_line** : détail des lignes de commande par produit (prix, commission, transporteur, suivi, remboursements et annulations).
* **offer\_history** : historique du statut, du prix, du stock et des motifs d'inactivité des offres par produit, y compris les offres refusées, en attente et inactives.
* **category** : hiérarchie des catégories du catalogue de la marketplace avec les codes, les libellés et les relations parent.
* **product\_import** : historique des imports de produits avec les statistiques d'intégration (lignes lues, succès, erreurs, avertissements et produits rejetés ou invalides).
* **catalog\_status** : statut de publication des produits issu de Mirakl Catalog Manager (MCM), LIVE ou NOT\_LIVE pour chaque produit (identifié par son SKU boutique), avec la liste des erreurs bloquantes et des avertissements sous forme de tableaux JSON. Nécessite que le module MCM soit activé sur l'instance de la marketplace.

```mermaid
erDiagram
    shop_history {
        TIMESTAMP _quanti_loaded_at PK
        INTEGER   shop_id PK
        TIMESTAMP last_updated_date PK
        VARCHAR   shop_name
        TIMESTAMP date_created
        VARCHAR   currency_iso_code
        BOOLEAN   is_professional
        VARCHAR   suspension_reason
        VARCHAR   contact_email
        VARCHAR   contact_country
        VARCHAR   channels
        VARCHAR   vat_number
    }
    shop_stats {
        TIMESTAMP _quanti_loaded_at PK
        DATE      collected_date PK
        INTEGER   shop_id PK
        VARCHAR   channel_code PK
        FLOAT     approval_rate
        FLOAT     cancelation_rate
        FLOAT     incident_rate
        FLOAT     refund_rate
        FLOAT     total_revenue
        FLOAT     grade
        INTEGER   evaluations_count
    }
    order {
        TIMESTAMP _quanti_loaded_at PK
        VARCHAR   order_id PK
        TIMESTAMP last_updated_date PK
        VARCHAR   commercial_id
        TIMESTAMP created_date
        VARCHAR   order_state
        VARCHAR   channel_code
        VARCHAR   currency_iso_code
        FLOAT     total_price
        FLOAT     total_price_incl_tax
    }
    order_line {
        TIMESTAMP _quanti_loaded_at PK
        VARCHAR   order_line_id PK
        VARCHAR   order_id PK
        TIMESTAMP last_updated_date PK
        INTEGER   offer_id
        VARCHAR   offer_sku
        VARCHAR   product_title
        VARCHAR   order_line_state
        INTEGER   quantity
        FLOAT     price
        FLOAT     commission_fee
    }
    category {
        TIMESTAMP _quanti_loaded_at PK
        VARCHAR   code PK
        VARCHAR   label
        INTEGER   level
        VARCHAR   parent_code
    }
    offer_history {
        TIMESTAMP _quanti_loaded_at PK
        INTEGER   offer_id PK
        TIMESTAMP last_updated_date PK
        VARCHAR   category_code
        VARCHAR   shop_sku
        VARCHAR   product_title
        VARCHAR   state_code
        BOOLEAN   active
        FLOAT     price
        INTEGER   quantity
    }
    product_import {
        TIMESTAMP _quanti_loaded_at PK
        INTEGER   import_id PK
        VARCHAR   import_status PK
        INTEGER   shop_id
        TIMESTAMP date_created
        INTEGER   transform_lines_read
        INTEGER   transform_lines_in_success
        INTEGER   transform_lines_in_error
        BOOLEAN   has_error_report
    }
    catalog_status {
        TIMESTAMP _quanti_loaded_at PK
        STRING    provider_unique_identifier PK
        STRING    status
        STRING    errors
        STRING    warnings
    }

    shop_history   ||--o{ shop_stats      : "shop_id"
    shop_history   ||--o{ product_import  : "shop_id"
    order          ||--o{ order_line      : "order_id"
    offer_history  ||--o{ order_line      : "offer_id"
    category       ||--o{ offer_history   : "category_code"
    offer_history  ||--o{ catalog_status  : "shop_sku"
```

***

<a href="https://dbdiagram.io/e/69d8d8550f7c9ef2c0c6d4ad/69d8d890808962968466e347" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Fenêtre de rattrapage (lookback window)** : la fenêtre de rattrapage par défaut est de **7 jours**. Les commandes et les offres sont resynchronisées sur la fenêtre de rattrapage afin de capturer les mises à jour de statut (par exemple une commande acceptée ou expédiée après la synchronisation initiale).
* **Synchronisation différentielle des offres** : la table `offer_history` utilise un mode de synchronisation différentielle : seules les offres modifiées depuis la dernière synchronisation sont récupérées.
* **catalog\_status nécessite MCM** : la table `catalog_status` n'est disponible que si le module Mirakl Catalog Manager (MCM) est activé sur votre instance de marketplace.
* **Statut bêta** : ce connecteur est en bêta, certaines fonctionnalités ou certains champs de rapport peuvent évoluer.
