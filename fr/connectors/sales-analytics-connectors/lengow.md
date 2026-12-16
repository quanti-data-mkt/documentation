---
description: 'Connectez Lengow Orders à QUANTI: en suivant notre guide de configuration.'
---

# Lengow Orders

{% hint style="warning" %}
Ce connecteur est actuellement en **bêta**.
{% endhint %}

<a href="https://dbdiagram.io/e/69df52558089629684a0502f/69df52710f7c9ef2c0005210" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Lengow à QUANTI:, vous avez besoin des éléments suivants :

* Un compte [Lengow](https://www.lengow.com) avec au moins une marketplace configurée
* Votre **Access Token** et votre **Secret** Lengow, disponibles dans votre back-office Lengow sous **Settings** > **API**

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez votre compte

Saisissez vos identifiants d'API Lengow :

* **Access Token** : votre jeton d'accès Lengow
* **Secret** : votre clé secrète Lengow

Cliquez sur **Next** pour valider vos identifiants et charger vos marketplaces.
{% endstep %}

{% step %}
#### Sélectionnez les marketplaces

Sélectionnez les marketplaces dont vous souhaitez synchroniser les données. Chaque marketplace sélectionnée servira de périmètre de compte pour les pre-built reports.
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

* **marketplace** : catalogue de référence des marketplaces connectées au compte (actions autorisées, transporteurs, statuts valides, pays et devise).
* **order** : commandes des marketplaces avec leur statut, leurs montants et leurs lignes de commande sur l'ensemble des canaux connectés (détails des produits, prix, commissions, frais de livraison, remises et informations de paiement).
* **order\_tracking** : informations de suivi d'expédition par colis de commande (transporteur, numéro de suivi, point relais, date d'expédition et indicateur de livraison par la marketplace).

```mermaid
erDiagram
    marketplace {
        TIMESTAMP _quanti_loaded_at PK
        INTEGER   account_id PK
        STRING    marketplace_code PK
        STRING    marketplace_name
        STRING    marketplace_country
        STRING    marketplace_currency
        STRING    allowed_actions
        STRING    allowed_carriers
        STRING    valid_statuses
    }
    order {
        STRING    _quanti_ad_account
        DATE      _quanti_date PK
        STRING    _quanti_id
        STRING    _quanti_process_id
        STRING    _quanti_connector_version
        TIMESTAMP _quanti_loaded_at
        INTEGER   account_id PK
        STRING    marketplace PK
        STRING    marketplace_order_id PK
        STRING    marketplace_order_line_id PK
        TIMESTAMP marketplace_order_date
        STRING    lengow_status
        STRING    marketplace_status
        STRING    currency
        FLOAT     total_order
        FLOAT     total_tax
        FLOAT     commission
        FLOAT     shipping
        FLOAT     discount
        STRING    merchant_order_id
        STRING    marketplace_product_id
        STRING    product_title
        INTEGER   line_quantity
        FLOAT     line_amount
        FLOAT     line_shipping
        FLOAT     line_discount
        STRING    line_lengow_status
        TIMESTAMP max_shipping_date
        TIMESTAMP imported_at
        TIMESTAMP updated_at
        BOOLEAN   anonymized
    }
    order_tracking {
        TIMESTAMP _quanti_loaded_at PK
        INTEGER   account_id PK
        STRING    marketplace PK
        STRING    marketplace_order_id PK
        STRING    tracking_number PK
        STRING    carrier
        STRING    method
        STRING    tracking_url
        BOOLEAN   is_delivered_by_marketplace
        FLOAT     parcel_weight
        TIMESTAMP shipped_at
        STRING    relay
        TIMESTAMP updated_at
    }

    marketplace  ||--o{ order          : "marketplace_code / marketplace"
    order        ||--o{ order_tracking : "marketplace_order_id"
```

***

<a href="https://dbdiagram.io/e/69df52558089629684a0502f/69df52710f7c9ef2c0005210" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Fenêtre de rattrapage (lookback window)** : la fenêtre de rattrapage par défaut est de **7 jours**. Les commandes mises à jour dans la fenêtre de rattrapage sont resynchronisées afin de capturer les changements de statut (par exemple expédiée, livrée, annulée).
* **Données historiques** : jusqu'à **24 mois** d'historique peuvent être chargés lors de la configuration initiale, ou une plage de dates personnalisée peut être définie.
* **Périmètre des marketplaces** : chaque marketplace sélectionnée est synchronisée indépendamment. Ajoutez plusieurs marketplaces pour regrouper toutes vos données de commandes dans un seul dataset.
