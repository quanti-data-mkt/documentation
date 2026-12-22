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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 8 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Catalog Status

Statut de publication au catalogue des produits issus de Mirakl Catalog Manager (MCM) : LIVE / NOT_LIVE avec le détail des erreurs et avertissements. Nécessite que le module MCM soit activé sur l'instance de la marketplace. Suivre le statut de publication des produits du catalogue sur la marketplace : identifier les produits qui ne sont pas LIVE et analyser les erreurs ou avertissements en cause.

Table: `catalog_status`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `provider_unique_identifier` (clé) | STRING | SKU boutique du produit (identifiant unique pour le vendeur) |
| `status` | STRING | Statut de publication du produit sur la marketplace (LIVE ou NOT_LIVE) |
| `errors` | STRING | Tableau JSON des erreurs bloquant la publication (erreurs d'acceptation, de synchronisation, d'intégration) |
| `warnings` | STRING | Tableau JSON des avertissements émis lors de la publication |

</details>

### Category

Hiérarchie des catégories du catalogue de la marketplace. Table de référence des catégories du catalogue : jointure avec offer_history pour analyser les performances par catégorie de produits.

Table: `category`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `code` (clé) | STRING | Code unique de la catégorie du catalogue |
| `label` | STRING | Libellé d'affichage de la catégorie dans la langue par défaut de la marketplace |
| `level` | INTEGER | Niveau de profondeur dans la hiérarchie (1 = catégorie racine) |
| `parent_code` | STRING | Code de la catégorie parente (null pour les catégories racines) |
| `label_translations` | STRING | Tableau JSON des traductions du libellé par locale (locale, value) |

</details>

### Offer History

Historique du statut, du prix, du stock et des motifs d'inactivité des offres par produit (y compris les offres refusées, en attente et inactives). Suivre le cycle de vie des offres : surveiller les changements de prix, les niveaux de stock, le statut d'activation et les motifs d'inactivité sur les canaux de marketplace.

Table: `offer_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `offer_id` (clé) | INTEGER | Identifiant unique de l'offre sur la marketplace |
| `last_updated_date` (clé) | TIMESTAMP | Date de la dernière modification de l'offre (utilisée pour la synchronisation incrémentale) |
| `shop_sku` | STRING | SKU propre au vendeur pour cette offre |
| `product_sku` | STRING | SKU du produit sur la marketplace |
| `product_title` | STRING | Titre du produit tel qu'affiché sur la marketplace |
| `category_code` | STRING | Code de catégorie du catalogue de la marketplace (clé étrangère vers la table category) |
| `category_label` | STRING | Libellé de la catégorie du catalogue de la marketplace |
| `state_code` | STRING | État du produit (neuf, occasion, reconditionné, etc.) |
| `active` | BOOLEAN | Indique si l'offre est actuellement active sur la marketplace |
| `favorite_rank` | INTEGER | Rang de cette offre parmi les offres concurrentes pour le même produit |
| `currency_iso_code` | STRING | Code devise ISO 4217 du prix de l'offre |
| `min_quantity_alert` | INTEGER | Seuil de quantité minimal qui déclenche une alerte de stock |
| `lead_time_to_ship` | INTEGER | Délai de préparation en jours avant expédition pour cette offre |
| `channels` | STRING | Tableau JSON des codes de canaux sur lesquels l'offre est publiée |
| `inactivity_reasons` | STRING | Tableau JSON des motifs d'inactivité de l'offre (PRODUCT_STATUS_REJECTED, PRODUCT_STATUS_PENDING, ZERO_QUANTITY, etc.) |
| `date_created` | TIMESTAMP | Date de première création de l'offre |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `price` | FLOAT | Prix unitaire actuel de l'offre (HT ou TTC selon la configuration de la marketplace) |
| `origin_price` | FLOAT | Prix d'origine avant toute remise |
| `discount_price` | FLOAT | Prix remisé, le cas échéant |
| `quantity` | INTEGER | Quantité en stock disponible pour cette offre |

</details>

### Order

Commandes avec statut, montants et informations de livraison du client. Analyser les volumes de commandes, le chiffre d'affaires, les taux d'acceptation, la performance d'expédition et la géographie des clients sur les canaux marketplace.

Table: `order`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `order_id` (clé) | STRING | Identifiant unique de la commande |
| `last_updated_date` (clé) | TIMESTAMP | Date et heure du dernier changement de statut ou de la dernière mise à jour de la commande |
| `commercial_id` | STRING | Identifiant de commande commerciale regroupant toutes les lignes de commande d'un même panier |
| `created_date` | TIMESTAMP | Date et heure de création de la commande |
| `order_state` | STRING | État actuel de la commande (STAGING, WAITING_ACCEPTANCE, WAITING_DEBIT, SHIPPING, SHIPPED, TO_COLLECT, RECEIVED, CLOSED, REFUSED, CANCELED) |
| `acceptance_decision_date` | TIMESTAMP | Date d'acceptation ou de refus de la commande par la boutique |
| `customer_debited_date` | TIMESTAMP | Date de prélèvement du client |
| `channel_code` | STRING | Code du canal de vente de la commande |
| `channel_label` | STRING | Libellé du canal de vente de la commande |
| `currency_iso_code` | STRING | Code devise ISO 4217 de tous les montants de cette commande |
| `payment_workflow` | STRING | Workflow de paiement (PAY_ON_ACCEPTANCE, PAY_ON_DELIVERY, PAY_ON_DUE_DATE, PAY_ON_SHIPMENT, NO_CUSTOMER_PAYMENT_CONFIRMATION) |
| `customer_id` | STRING | Identifiant du client sur la marketplace |
| `customer_shipping_country_iso_code` | STRING | Code pays ISO 3166-1 de l'adresse de livraison |
| `customer_shipping_city` | STRING | Ville de l'adresse de livraison |
| `customer_shipping_zip_code` | STRING | Code postal de l'adresse de livraison |
| `delivery_date_earliest` | TIMESTAMP | Date de livraison prévue au plus tôt |
| `delivery_date_latest` | TIMESTAMP | Date de livraison prévue au plus tard |
| `fulfillment_center_code` | STRING | Code du centre de traitement en charge de la commande |
| `has_incident` | BOOLEAN | Indique si au moins une ligne de commande a un incident ouvert |
| `has_invoice` | BOOLEAN | Indique si une facture est disponible pour cette commande |
| `has_customer_message` | BOOLEAN | Indique si le client a envoyé un message au sujet de cette commande |
| `fully_refunded` | BOOLEAN | Indique si le cumul des montants remboursés couvre toutes les lignes de commande actives restantes |
| `customer_directly_pays_seller` | BOOLEAN | Indique si le client paie le vendeur directement ou via l'opérateur de la marketplace |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_price` | FLOAT | Montant total de la commande hors livraison (HT) |
| `total_shipping_price` | FLOAT | Montant total de la livraison de la commande (hors taxes) |
| `total_price_incl_tax` | FLOAT | Montant total de la commande hors livraison, taxes comprises |
| `total_shipping_price_incl_tax` | FLOAT | Montant total de la livraison, taxes incluses |

</details>

### Order Line

Détail des lignes de commande avec produit, prix, livraison et informations de traitement. Analyser le détail des commandes au niveau produit : performance des SKU, coûts de commission, modes de livraison, annulations et remboursements.

Table: `order_line`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `order_line_id` (clé) | STRING | Identifiant unique de la ligne de commande |
| `order_id` (clé) | STRING | Identifiant de la commande parente (clé étrangère vers order) |
| `last_updated_date` (clé) | TIMESTAMP | Date de dernière mise à jour de la commande parente (propagée depuis order.last_updated_date) |
| `offer_id` | INTEGER | Identifiant de l'offre (clé étrangère vers offer_history) |
| `offer_sku` | STRING | SKU propre au vendeur pour l'offre (référence côté boutique) |
| `product_sku` | STRING | SKU du produit sur la marketplace |
| `product_title` | STRING | Titre du produit tel qu'affiché sur la marketplace |
| `order_line_state` | STRING | État actuel de la ligne de commande (STAGING, WAITING_ACCEPTANCE, WAITING_DEBIT, SHIPPING, SHIPPED, RECEIVED, CLOSED, REFUSED, CANCELED) |
| `shipping_type_code` | STRING | Code du mode de livraison choisi pour cette ligne |
| `shipping_type_label` | STRING | Libellé du mode de livraison choisi pour cette ligne |
| `carrier_code` | STRING | Code du transporteur en charge de l'expédition |
| `carrier_name` | STRING | Nom du transporteur chargé de l'expédition |
| `carrier_tracking_number` | STRING | Numéro de suivi du transporteur pour cette ligne de commande |
| `carrier_tracking_url` | STRING | URL de suivi de l'expédition |
| `shipped_date` | TIMESTAMP | Date à laquelle la ligne de commande a été marquée comme expédiée |
| `cancellations` | STRING | Tableau JSON de toutes les annulations sur cette ligne (id, amount, shipping_amount, reason_code, created_date, quantity) |
| `refunds` | STRING | Tableau JSON de tous les remboursements sur cette ligne (id, amount, shipping_amount, reason_code, created_date, quantity) |
| `can_refund` | BOOLEAN | Indique si le montant total de cette ligne peut encore être remboursé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `quantity` | INTEGER | Quantité de produits commandés sur cette ligne |
| `price` | FLOAT | Prix unitaire du produit (hors taxes) |
| `shipping_price` | FLOAT | Prix de livraison pour cette ligne (HT) |
| `total_price` | FLOAT | Prix total de la ligne : prix x quantité (HT) |
| `total_price_incl_tax` | FLOAT | Prix total de la ligne, taxes comprises |
| `shipping_price_incl_tax` | FLOAT | Prix de livraison TTC |
| `commission_fee` | FLOAT | Montant de la commission prélevée par l'opérateur de la marketplace sur cette ligne |
| `commission_vat` | FLOAT | Montant de TVA sur la commission |

</details>

### Product Import

Historique des imports de produits avec statistiques d'intégration et nombre d'erreurs. Suivre les imports du catalogue produits : taux de réussite, erreurs de transformation, rejets à l'intégration et problèmes de synchronisation.

Table: `product_import`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `import_id` (clé) | INTEGER | Identifiant unique de l'import de produits |
| `import_status` (clé) | STRING | Statut actuel de l'import (TRANSFORMATION_WAITING, TRANSFORMATION_RUNNING, TRANSFORMATION_FAILED, WAITING, RUNNING, SENT, COMPLETE, CANCELLED, FAILED) |
| `date_created` | TIMESTAMP | Date et heure de création de l'import |
| `shop_id` | INTEGER | Identifiant de la boutique qui a soumis l'import |
| `reason_status` | STRING | Message expliquant le motif du statut d'import actuel |
| `has_error_report` | BOOLEAN | Indique si un fichier de rapport d'erreurs est disponible pour cet import |
| `has_new_product_report` | BOOLEAN | Indique si un fichier de rapport des nouveaux produits est disponible pour cet import |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `transform_lines_read` | INTEGER | Nombre total de lignes lues pendant la transformation |
| `transform_lines_in_success` | INTEGER | Nombre de lignes transformées avec succès |
| `transform_lines_in_error` | INTEGER | Nombre de lignes en erreur pendant la transformation |
| `transform_lines_with_warning` | INTEGER | Nombre de lignes avec avertissements pendant la transformation |
| `products_successfully_synchronized` | INTEGER | Nombre de produits synchronisés avec succès sur le système de l'opérateur |
| `rejected_products` | INTEGER | Nombre de produits rejetés par le système de l'opérateur |
| `invalid_products` | INTEGER | Nombre de produits avec des données invalides |
| `products_with_synchronization_issues` | INTEGER | Nombre de produits avec des problèmes de synchronisation |
| `products_with_wrong_identifiers` | INTEGER | Nombre de produits avec des identifiants non reconnus |
| `products_reimported` | INTEGER | Nombre de produits écrasés par un import plus récent |
| `products_not_accepted_in_time` | INTEGER | Nombre de produits non acceptés par l'opérateur dans le délai imparti |

</details>

### Shop History

Historique des paramètres, du statut et de la configuration de la boutique. Suivre dans le temps les changements de configuration de la boutique : mises à jour de statut, suspensions, informations légales et paramètres de livraison.

Table: `shop_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `shop_id` (clé) | INTEGER | Identifiant unique de la boutique sur l'instance de la marketplace |
| `last_updated_date` (clé) | TIMESTAMP | Date de la dernière modification des réglages de la boutique |
| `shop_name` | STRING | Nom d'affichage de la boutique sur la marketplace |
| `date_created` | TIMESTAMP | Date de création de la boutique sur la marketplace |
| `currency_iso_code` | STRING | Code devise ISO 4217 de la boutique (par ex. EUR, USD) |
| `is_professional` | BOOLEAN | Indique si la boutique est enregistrée comme vendeur professionnel |
| `suspension_reason` | STRING | Motif de suspension de la boutique, le cas échéant (MANUAL, PENDING_APPROVAL, INCOMPLETE_PROFILE, AUTOMATIC_SUSPENSION) |
| `closed_from` | TIMESTAMP | Date de début d'une fermeture programmée de la boutique |
| `closed_to` | TIMESTAMP | Date de fin d'une fermeture programmée de la boutique |
| `lead_time_to_ship` | INTEGER | Délai de préparation par défaut, en jours, avant expédition |
| `shipping_country` | STRING | Code pays ISO 3166-1 alpha-3 du lieu d'expédition de la boutique |
| `contact_email` | STRING | Adresse e-mail de contact de la boutique |
| `contact_country` | STRING | Code pays ISO 3166-1 alpha-3 de l'adresse de contact de la boutique |
| `channels` | STRING | Tableau JSON des codes de canaux auxquels la boutique est associée |
| `company_registration_name` | STRING | Raison sociale de l'entreprise telle qu'immatriculée (boutiques professionnelles uniquement) |
| `company_registration_number` | STRING | Numéro d'immatriculation de l'entreprise (SIRET, numéro de TVA, etc.) |
| `vat_number` | STRING | Numéro de TVA ou de GST de la boutique (boutiques professionnelles uniquement) |
| `billing_default_language` | STRING | Langue par défaut de la boutique utilisée pour la facturation |

</details>

### Shop Stats

Métriques de performance agrégées quotidiennes de la boutique (taux d'acceptation, taux de refus, taux d'incidents, chiffre d'affaires). Suivre le score qualité du vendeur et les KPI de la marketplace : taux d'acceptation, incidents, remboursements, retards d'expédition et tendances du chiffre d'affaires par canal.

Table: `shop_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `collected_date` (clé) | DATE | Date de la collecte de l'instantané (YYYY-MM-DD) |
| `shop_id` (clé) | INTEGER | Identifiant unique de la boutique |
| `channel_code` (clé) | STRING | Code du canal de vente (null enregistré comme __all__ pour les statistiques tous canaux) |
| `last_updated_date` | TIMESTAMP | Date et heure du dernier calcul de ces statistiques par Mirakl |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `approval_rate` | FLOAT | Ratio des lignes de commande acceptées sur le total des lignes acceptées et refusées |
| `approval_delay` | INTEGER | Délai moyen en secondes pour que la boutique accepte ou refuse une commande |
| `auto_refused_rate` | FLOAT | Ratio des lignes de commande refusées automatiquement sur le total des lignes soumises à approbation |
| `consecutive_refused_orders_count` | INTEGER | Nombre de commandes consécutives refusées par la boutique (tous canaux uniquement) |
| `orders_count` | INTEGER | Nombre total de commandes débitées |
| `cancelation_rate` | FLOAT | Ratio des lignes de commande acceptées avec au moins une annulation sur le total des lignes acceptées |
| `incident_rate` | FLOAT | Ratio des lignes de commande avec au moins un incident sur le total des lignes acceptées |
| `refund_rate` | FLOAT | Ratio des lignes de commande avec au moins un remboursement sur le total des lignes acceptées |
| `return_rate` | FLOAT | Ratio des lignes de commande avec au moins un retour sur le total des lignes retournables |
| `late_shipment_rate` | FLOAT | Ratio des commandes expédiées après le délai d'expédition sur le total des commandes |
| `valid_tracking_rate` | FLOAT | Ratio des commandes avec un numéro de suivi transporteur valide sur le total des commandes expédiées |
| `shipping_delay` | INTEGER | Délai moyen en secondes entre l'acceptation de la commande et son expédition effective |
| `order_messages_response_delay` | INTEGER | Délai moyen en secondes pour répondre à un message client lié à une commande |
| `grade` | FLOAT | Note moyenne d'évaluation client (0 à 5) |
| `evaluations_count` | INTEGER | Nombre total d'évaluations clients reçues |
| `total_revenue` | FLOAT | Chiffre d'affaires total des commandes acceptées, taxes comprises |
| `average_cart` | FLOAT | Valeur moyenne des commandes (TTC) divisée par le total des commandes acceptées |
| `average_cart_with_shipping` | FLOAT | Valeur moyenne des commandes, livraison comprise (TTC) |
| `offers_count` | INTEGER | Nombre total d'offres actives (multicanal uniquement) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Fenêtre de rattrapage (lookback window)** : la fenêtre de rattrapage par défaut est de **7 jours**. Les commandes et les offres sont resynchronisées sur la fenêtre de rattrapage afin de capturer les mises à jour de statut (par exemple une commande acceptée ou expédiée après la synchronisation initiale).
* **Synchronisation différentielle des offres** : la table `offer_history` utilise un mode de synchronisation différentielle : seules les offres modifiées depuis la dernière synchronisation sont récupérées.
* **catalog\_status nécessite MCM** : la table `catalog_status` n'est disponible que si le module Mirakl Catalog Manager (MCM) est activé sur votre instance de marketplace.
* **Statut bêta** : ce connecteur est en bêta, certaines fonctionnalités ou certains champs de rapport peuvent évoluer.
