---
description: 'Importez vos commandes, vos leads de formulaires et vos contenus CMS Webflow dans QUANTI: avec un seul jeton API de site.'
---

# Webflow

{% hint style="info" %}
Placez votre site Webflow à côté de vos données marketing : voyez quelles campagnes amènent les commandes et les leads de formulaires, et comment vos pages et vos produits évoluent dans le temps. Le connecteur utilise la [Webflow Data API v2](https://developers.webflow.com/data/reference/) avec un **jeton API de site** : un jeton, un site.
{% endhint %}

***

## Vue d'ensemble

Le connecteur Webflow récupère les données d'un site Webflow dans votre data warehouse : réglages du site, pages et leurs métadonnées SEO, collections et éléments CMS, formulaires et leurs soumissions, et, sur les sites dotés de Webflow Ecommerce, produits, variantes, stocks et commandes.

Les données se répartissent en deux types :

* Les **tables d'état courant** (`orders`, `orders_purchased_items`, `form_submissions`) sont entièrement rechargées à chaque synchronisation : la table reflète toujours ce que Webflow affiche aujourd'hui.
* Les **tables en ajout seul** (toutes les autres) ajoutent les lignes lues à chaque synchronisation, ce qui conserve l'historique de chaque objet. Les tables historisées portent une colonne `last_updated` qui permet de distinguer les versions.

***

## Prérequis

* Un **site Webflow**, et un compte ayant le rôle d'**administrateur du site** (seuls les administrateurs du site peuvent créer un jeton de site)
* Pour les rapports e-commerce : un site sur lequel **Webflow Ecommerce** est activé

***

## Authentification

Le connecteur s'authentifie avec un **jeton API de site** généré dans Webflow.

{% stepper %}
{% step %}
**Ouvrez les réglages du site**

Dans votre tableau de bord Webflow, cliquez sur l'**icône d'engrenage** du site que vous souhaitez connecter. Utilisez les réglages du **site**, pas ceux du workspace.
{% endstep %}

{% step %}
**Générez le jeton**

Dans la barre latérale gauche, sélectionnez **Apps & integrations**, faites défiler jusqu'à **API access** et cliquez sur **Generate API token**.
{% endstep %}

{% step %}
**Choisissez les scopes**

Donnez un nom au jeton (par exemple `QUANTI:`) et accordez-lui un accès en **lecture** à **Sites**, **Pages**, **CMS**, **Forms** et **Ecommerce**. Cliquez ensuite sur **Generate token** et copiez le jeton.
{% endstep %}
{% endstepper %}

{% hint style="warning" %}
**Un jeton généré depuis les réglages du workspace ne fonctionne pas.** Ses autorisations (Workspace, Workspace Members, Libraries…) n'incluent pas les données du site, et la connexion échoue avec une erreur 403. Générez le jeton depuis les réglages du site, comme décrit ci-dessus.
{% endhint %}

{% hint style="info" %}
**Un jeton = un site.** Pour synchroniser plusieurs sites Webflow, générez un jeton par site et créez un connecteur par site. Un jeton expire après 365 jours consécutifs sans utilisation ; les synchronisations quotidiennes le maintiennent actif.
{% endhint %}

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez votre jeton API de site**

Collez le jeton API de site généré dans Webflow (voir [Authentification](#authentification)). QUANTI: le vérifie immédiatement. Le site est déduit du jeton : il n'y a pas de site à sélectionner.
{% endstep %}

{% step %}
**Sélectionnez vos pre-built reports**

Choisissez les pre-built reports à activer. Voir [Pre-built reports](#pre-built-reports) pour le contenu de chaque table.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez au connecteur un nom unique au sein de votre projet QUANTI:, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

## Pre-built reports

Le connecteur fournit **11 tables prédéfinies**, organisées en quatre groupes : site et contenu, CMS, formulaires et e-commerce.

### Modèle de données

```mermaid
erDiagram
    sites {
        string site_id PK
        string workspace_id
        string display_name
        string time_zone
    }
    pages {
        string site_id PK
        string page_id PK
        timestamp last_updated PK
        string title
        string published_path
        string seo_title
    }
    collections {
        string site_id PK
        string collection_id PK
        timestamp last_updated PK
        string display_name
    }
    collection_items {
        string collection_id PK
        string item_id PK
        string cms_locale_id PK
        timestamp last_updated PK
        string name
        string field_data
    }
    forms {
        string site_id PK
        string form_id PK
        timestamp last_updated PK
        string display_name
        string page_id
    }
    form_submissions {
        string site_id PK
        string submission_id PK
        string form_id
        timestamp date_submitted
        string form_response
    }
    products {
        string site_id PK
        string product_id PK
        timestamp last_updated PK
        string name
        string default_sku
    }
    products_skus {
        string site_id PK
        string sku_id PK
        timestamp last_updated PK
        string product_id
        integer price_value
    }
    inventory {
        string site_id PK
        string sku_id PK
        string inventory_type PK
        float quantity
    }
    orders {
        string site_id PK
        string order_id PK
        string status
        timestamp accepted_on
        integer total_value
    }
    orders_purchased_items {
        string site_id PK
        string order_id PK
        string variant_id PK
        string product_id
        integer count
        integer row_total_value
    }

    sites ||--o{ pages : "site_id"
    sites ||--o{ collections : "site_id"
    collections ||--o{ collection_items : "collection_id"
    sites ||--o{ forms : "site_id"
    forms ||--o{ form_submissions : "form_id"
    sites ||--o{ products : "site_id"
    products ||--o{ products_skus : "product_id"
    products_skus ||--o{ inventory : "sku_id"
    sites ||--o{ orders : "site_id"
    orders ||--o{ orders_purchased_items : "order_id"
    products_skus ||--o{ orders_purchased_items : "variant_id = sku_id"
```

{% hint style="info" %}
**Les montants sont exprimés dans l'unité de base de la devise.** Toutes les colonnes de montant `*_value` sont des entiers dans la plus petite unité de la devise (centimes pour l'EUR ou l'USD) : divisez par 100 pour obtenir `19.99` à partir de `1999`.
{% endhint %}

### Site et contenu

#### sites

Réglages du site, domaines, locales et fuseau horaire. Un instantané est stocké à chaque synchronisation.

| Colonne | Type | Description |
|---|---|---|
| `site_id` | STRING | Identifiant du site Webflow (clé primaire) |
| `workspace_id` | STRING | Identifiant du workspace Webflow |
| `display_name` | STRING | Nom d'affichage du site |
| `short_name` | STRING | Nom court du site (sous-domaine webflow.io) |
| `preview_url` | STRING | URL de l'image d'aperçu du site |
| `time_zone` | STRING | Fuseau horaire du site |
| `parent_folder_id` | STRING | Identifiant du dossier du workspace |
| `custom_domains` | STRING | Domaines personnalisés (id, url, lastPublished) sous forme de chaîne contenant un tableau JSON |
| `locales` | STRING | Locales principale et secondaires sous forme de chaîne JSON |
| `data_collection_enabled` | BOOLEAN | Indique si la collecte de données est activée sur le site |
| `data_collection_type` | STRING | Type de collecte de données |
| `created_on` | TIMESTAMP | Date de création du site |
| `last_published` | TIMESTAMP | Date de dernière publication |

#### pages

Pages du site avec leurs métadonnées SEO et Open Graph. Historisées sur `last_updated`.

| Colonne | Type | Description |
|---|---|---|
| `site_id` | STRING | Identifiant du site Webflow (clé primaire) |
| `page_id` | STRING | Identifiant de la page (clé primaire) |
| `last_updated` | TIMESTAMP | Date de dernière mise à jour (clé primaire, clé d'historisation) |
| `title` | STRING | Titre de la page dans le Designer |
| `slug` | STRING | Slug de la page |
| `published_path` | STRING | Chemin de l'URL publiée |
| `locale_id` | STRING | Identifiant de la locale de la page |
| `archived` | BOOLEAN | Indique si la page est archivée |
| `draft` | BOOLEAN | Indique si la page est un brouillon |
| `can_branch` | BOOLEAN | Indique si une branche peut être créée à partir de la page |
| `is_branch` | BOOLEAN | Indique si la page est une branche |
| `branch_id` | STRING | Identifiant de la branche |
| `seo_title` | STRING | Balise title SEO |
| `seo_description` | STRING | Meta description SEO |
| `og_title` | STRING | Titre Open Graph |
| `og_title_copied` | BOOLEAN | Indique si le titre OG est copié du titre SEO |
| `og_description` | STRING | Description Open Graph |
| `og_description_copied` | BOOLEAN | Indique si la description OG est copiée de la description SEO |
| `created_on` | TIMESTAMP | Date de création de la page |

### CMS

#### collections

Collections CMS du site. Historisées sur `last_updated`.

| Colonne | Type | Description |
|---|---|---|
| `site_id` | STRING | Identifiant du site Webflow (clé primaire) |
| `collection_id` | STRING | Identifiant de la collection (clé primaire) |
| `last_updated` | TIMESTAMP | Date de dernière mise à jour (clé primaire, clé d'historisation) |
| `display_name` | STRING | Nom d'affichage de la collection (pluriel) |
| `singular_name` | STRING | Nom de la collection au singulier |
| `slug` | STRING | Slug de la collection |
| `created_on` | TIMESTAMP | Date de création de la collection |

#### collection\_items

Éléments de toutes les collections CMS, avec leurs champs personnalisés. Historisés sur `last_updated`.

| Colonne | Type | Description |
|---|---|---|
| `collection_id` | STRING | Identifiant de la collection parente (clé primaire) |
| `item_id` | STRING | Identifiant de l'élément CMS (clé primaire) |
| `cms_locale_id` | STRING | Identifiant de la locale CMS (clé primaire) |
| `last_updated` | TIMESTAMP | Date de dernière mise à jour (clé primaire, clé d'historisation) |
| `site_id` | STRING | Identifiant du site Webflow |
| `name` | STRING | Nom de l'élément |
| `slug` | STRING | Slug de l'élément |
| `is_archived` | BOOLEAN | Indique si l'élément est archivé |
| `is_draft` | BOOLEAN | Indique si l'élément est un brouillon |
| `created_on` | TIMESTAMP | Date de création de l'élément |
| `last_published` | TIMESTAMP | Date de dernière publication |
| `field_data` | STRING | Tous les champs personnalisés de l'élément sous forme de chaîne JSON |

### Formulaires

#### forms

Formulaires du site et définitions de leurs champs. Historisés sur `last_updated`.

| Colonne | Type | Description |
|---|---|---|
| `site_id` | STRING | Identifiant du site Webflow (clé primaire) |
| `form_id` | STRING | Identifiant du formulaire (clé primaire) |
| `last_updated` | TIMESTAMP | Date de dernière mise à jour (clé primaire, clé d'historisation) |
| `display_name` | STRING | Nom du formulaire |
| `form_element_id` | STRING | Identifiant de l'élément de formulaire (commun à toutes les instances d'un composant de formulaire) |
| `page_id` | STRING | Page qui héberge le formulaire |
| `page_name` | STRING | Nom de la page qui héberge le formulaire |
| `site_domain_id` | STRING | Identifiant du domaine du site |
| `workspace_id` | STRING | Identifiant du workspace Webflow |
| `fields` | STRING | Définitions des champs du formulaire (displayName, type, placeholder, userVisible) sous forme de chaîne JSON |
| `response_settings` | STRING | Réglages de réponse (redirection, e-mail de confirmation) sous forme de chaîne JSON |
| `created_on` | TIMESTAMP | Date de création du formulaire |

#### form\_submissions

Leads et soumissions reçus via les formulaires du site. Entièrement rechargés à chaque synchronisation.

| Colonne | Type | Description |
|---|---|---|
| `site_id` | STRING | Identifiant du site Webflow (clé primaire) |
| `submission_id` | STRING | Identifiant de la soumission du formulaire (clé primaire) |
| `date_submitted` | TIMESTAMP | Date de la soumission |
| `form_id` | STRING | Identifiant du formulaire |
| `display_name` | STRING | Nom du formulaire au moment de la soumission |
| `workspace_id` | STRING | Identifiant du workspace Webflow |
| `locale_id` | STRING | Locale de la page soumise |
| `form_response` | STRING | Valeurs des champs soumis (nom du champ vers valeur) sous forme de chaîne JSON |

### E-commerce

{% hint style="info" %}
Les tables e-commerce restent **vides sur un site sans Webflow Ecommerce**. Les autres tables continuent de se synchroniser.
{% endhint %}

#### products

Produits e-commerce. Historisés sur `last_updated`.

| Colonne | Type | Description |
|---|---|---|
| `site_id` | STRING | Identifiant du site Webflow (clé primaire) |
| `product_id` | STRING | Identifiant du produit (clé primaire) |
| `last_updated` | TIMESTAMP | Date de dernière mise à jour (clé primaire, clé d'historisation) |
| `cms_locale_id` | STRING | Identifiant de la locale CMS |
| `name` | STRING | Nom du produit |
| `slug` | STRING | Slug du produit |
| `description` | STRING | Description du produit |
| `shippable` | BOOLEAN | Indique si le produit nécessite une expédition |
| `ec_product_type` | STRING | Type de produit (physical, digital, service, membership) |
| `tax_category` | STRING | Catégorie de taxe |
| `default_sku` | STRING | Identifiant du SKU par défaut |
| `sku_properties` | STRING | Propriétés des variantes (id, name, valeurs d'énumération) sous forme de chaîne contenant un tableau JSON |
| `is_archived` | BOOLEAN | Indique si le produit est archivé |
| `is_draft` | BOOLEAN | Indique si le produit est un brouillon |
| `created_on` | TIMESTAMP | Date de création du produit |
| `last_published` | TIMESTAMP | Date de dernière publication |

#### products\_skus

Variantes de produits (SKU) avec leurs prix. Historisées sur `last_updated`.

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `site_id` | STRING | Identifiant du site Webflow (clé primaire) |
| `sku_id` | STRING | Identifiant du SKU (clé primaire) |
| `last_updated` | TIMESTAMP | Date de dernière mise à jour (clé primaire, clé d'historisation) |
| `product_id` | STRING | Identifiant du produit parent |
| `cms_locale_id` | STRING | Identifiant de la locale CMS |
| `name` | STRING | Nom du SKU |
| `slug` | STRING | Slug du SKU |
| `sku` | STRING | Code SKU du marchand |
| `price_unit` | STRING | Devise du prix (ISO 4217) |
| `compare_at_price_unit` | STRING | Devise du prix de comparaison |
| `sku_values` | STRING | Valeurs des propriétés de la variante sous forme de chaîne JSON |
| `billing_method` | STRING | Mode de facturation (one-time ou subscription) |
| `subscription_plan` | STRING | Réglages de la formule d'abonnement (intervalle, fréquence, essai, formules) sous forme de chaîne JSON |
| `main_image_file_id` | STRING | Identifiant du fichier de l'image principale |
| `created_on` | TIMESTAMP | Date de création du SKU |
| `last_published` | TIMESTAMP | Date de dernière publication |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `price_value` | INTEGER | Prix dans l'unité de base de la devise |
| `compare_at_price_value` | INTEGER | Prix de comparaison (barré) dans l'unité de base de la devise |

#### inventory

Niveaux de stock par SKU. Un instantané est stocké à chaque synchronisation : la table construit ainsi l'historique des stocks au fil du temps.

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `site_id` | STRING | Identifiant du site Webflow (clé primaire) |
| `sku_id` | STRING | Identifiant du SKU (clé primaire) |
| `inventory_type` | STRING | Type de suivi du stock, `infinite` ou `finite` (clé primaire) |
| `quantity_limit` | INTEGER | Quantité maximale achetable par commande |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `quantity` | FLOAT | Quantité actuellement en stock (stock de type finite uniquement) |

#### orders

Commandes e-commerce avec le détail du client, de la livraison et du paiement. Entièrement rechargées à chaque synchronisation : chaque ligne contient le statut actuel de la commande et les dates de chaque étape qu'elle a franchie.

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `site_id` | STRING | Identifiant du site Webflow (clé primaire) |
| `order_id` | STRING | Identifiant de la commande (clé primaire) |
| `status` | STRING | Statut de la commande (pending, unfulfilled, fulfilled, disputed, dispute-lost, refunded) |
| `accepted_on` | TIMESTAMP | Date d'acceptation (de passation) de la commande |
| `fulfilled_on` | TIMESTAMP | Date de traitement de la commande |
| `refunded_on` | TIMESTAMP | Date du remboursement |
| `disputed_on` | TIMESTAMP | Date d'ouverture du litige |
| `dispute_updated_on` | TIMESTAMP | Date de dernière mise à jour du litige |
| `dispute_last_status` | STRING | Dernier statut du litige |
| `currency` | STRING | Devise de la commande (ISO 4217) |
| `totals_extras` | STRING | Suppléments de la commande (taxes, livraison, remises avec nom, description, prix) sous forme de chaîne contenant un tableau JSON |
| `customer_full_name` | STRING | Nom complet du client |
| `customer_email` | STRING | E-mail du client |
| `is_customer_deleted` | BOOLEAN | Indique si le client a été supprimé |
| `shipping_addressee` | STRING | Destinataire de la livraison |
| `shipping_line1` | STRING | Adresse de livraison, ligne 1 |
| `shipping_line2` | STRING | Adresse de livraison, ligne 2 |
| `shipping_city` | STRING | Ville de livraison |
| `shipping_state` | STRING | État / région de livraison |
| `shipping_postal_code` | STRING | Code postal de livraison |
| `shipping_country` | STRING | Code du pays de livraison |
| `billing_addressee` | STRING | Destinataire de la facturation |
| `billing_line1` | STRING | Adresse de facturation, ligne 1 |
| `billing_line2` | STRING | Adresse de facturation, ligne 2 |
| `billing_city` | STRING | Ville de facturation |
| `billing_state` | STRING | État / région de facturation |
| `billing_postal_code` | STRING | Code postal de facturation |
| `billing_country` | STRING | Code du pays de facturation |
| `is_shipping_required` | BOOLEAN | Indique si la commande nécessite une expédition |
| `shipping_provider` | STRING | Transporteur |
| `shipping_tracking` | STRING | Numéro de suivi de l'expédition |
| `shipping_tracking_url` | STRING | URL de suivi de l'expédition |
| `has_downloads` | BOOLEAN | Indique si la commande contient des articles téléchargeables |
| `payment_processor` | STRING | Prestataire de paiement (par exemple stripe, paypal) |
| `stripe_payment_method` | STRING | Moyen de paiement Stripe |
| `stripe_payment_intent_id` | STRING | Identifiant du PaymentIntent Stripe |
| `stripe_customer_id` | STRING | Identifiant du client Stripe |
| `stripe_charge_id` | STRING | Identifiant du paiement (charge) Stripe |
| `stripe_subscription_id` | STRING | Identifiant de l'abonnement Stripe |
| `stripe_dispute_id` | STRING | Identifiant du litige Stripe |
| `stripe_refund_id` | STRING | Identifiant du remboursement Stripe |
| `stripe_refund_reason` | STRING | Motif du remboursement |
| `card_brand` | STRING | Marque de la carte de paiement |
| `card_last4` | STRING | 4 derniers chiffres de la carte de paiement |
| `card_owner_name` | STRING | Nom du titulaire de la carte de paiement |
| `card_expires_month` | INTEGER | Mois d'expiration de la carte de paiement |
| `card_expires_year` | INTEGER | Année d'expiration de la carte de paiement |
| `comment` | STRING | Commentaire interne sur la commande |
| `order_comment` | STRING | Commentaire laissé par le client |
| `custom_data` | STRING | Champs personnalisés du paiement sous forme de chaîne contenant un tableau JSON |
| `metadata` | STRING | Métadonnées de la commande sous forme de chaîne JSON |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `customer_paid_value` | INTEGER | Montant payé par le client dans l'unité de base de la devise |
| `net_amount_value` | INTEGER | Montant net reçu dans l'unité de base de la devise |
| `application_fee_value` | INTEGER | Frais d'application Webflow dans l'unité de base de la devise |
| `subtotal_value` | INTEGER | Sous-total de la commande dans l'unité de base de la devise |
| `total_value` | INTEGER | Total de la commande dans l'unité de base de la devise |
| `purchased_items_count` | INTEGER | Nombre d'articles achetés |

#### orders\_purchased\_items

Lignes de commande avec le produit, la variante, la quantité et le prix. Entièrement rechargées à chaque synchronisation, comme `orders`.

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `site_id` | STRING | Identifiant du site Webflow (clé primaire) |
| `order_id` | STRING | Identifiant de la commande parente (clé primaire) |
| `variant_id` | STRING | Identifiant du SKU acheté (clé primaire) |
| `product_id` | STRING | Identifiant du produit |
| `product_name` | STRING | Nom du produit au moment de la commande |
| `product_slug` | STRING | Slug du produit |
| `variant_name` | STRING | Nom de la variante au moment de la commande |
| `variant_slug` | STRING | Slug de la variante |
| `variant_sku` | STRING | Code SKU du marchand |
| `variant_price_unit` | STRING | Devise du prix unitaire |
| `row_total_unit` | STRING | Devise du total de la ligne |
| `weight` | FLOAT | Poids de l'article |
| `width` | FLOAT | Largeur de l'article |
| `height` | FLOAT | Hauteur de l'article |
| `length` | FLOAT | Longueur de l'article |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `count` | INTEGER | Quantité achetée |
| `variant_price_value` | INTEGER | Prix unitaire dans l'unité de base de la devise |
| `row_total_value` | INTEGER | Total de la ligne dans l'unité de base de la devise |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire, mensuelle |
| **Heure de synchronisation** | 4 h 00 | - |
| **Fenêtre de rattrapage** | 7 jours | 1, 3, 7, 14, 30 jours |
| **Chargement de l'historique** | - | 3, 6, 12 mois ou dates personnalisées |

{% hint style="info" %}
Les tables Webflow ne sont pas filtrées par date : chaque synchronisation lit l'état courant du site. La fenêtre de rattrapage (lookback window) et la récupération de l'historique ne changent pas les données récupérées. `orders`, `orders_purchased_items` et `form_submissions` sont remplacées à chaque synchronisation (**delete-insert**). Les autres tables sont **en ajout seul** : chaque synchronisation ajoute les lignes qu'elle lit, ce qui conserve l'historique de chaque objet.
{% endhint %}

***

## Dépannage

<details>

<summary>Erreur 403 à la saisie du jeton</summary>

Le jeton a très probablement été généré depuis les réglages du **workspace**, ou sans les scopes requis. Générez un nouveau jeton depuis les réglages du **site** (**Apps & integrations > API access**) avec un accès en lecture à Sites, Pages, CMS, Forms et Ecommerce, puis collez-le de nouveau.

</details>

<details>

<summary>Je veux synchroniser plusieurs sites</summary>

Un jeton de site ne couvre que le site sur lequel il a été créé. Générez un jeton par site et créez un connecteur par site.

</details>

<details>

<summary>Les tables e-commerce sont vides</summary>

`products`, `products_skus`, `inventory`, `orders` et `orders_purchased_items` ne sont alimentées que sur les sites où **Webflow Ecommerce** est activé. Vérifiez aussi que le jeton dispose d'un accès en lecture à **Ecommerce**.

</details>

<details>

<summary>Les tables historisées contiennent plusieurs lignes pour le même objet</summary>

C'est normal : `pages`, `collections`, `collection_items`, `forms`, `products`, `products_skus`, `sites` et `inventory` sont en ajout seul, et chaque synchronisation ajoute les lignes qu'elle lit. Pour obtenir la dernière version de chaque objet, conservez la ligne la plus récente par clé primaire (par exemple le `last_updated` le plus récent par `page_id`).

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://docs.quanti.io

</details>

### access_token : où trouver votre jeton API de site Webflow

Le jeton API de site permet à QUANTI: de lire les données d'un site Webflow (pages, CMS, formulaires, e-commerce). Il remplace toute connexion par identifiants : QUANTI: déduit le site du jeton, il n'y a donc pas de site à sélectionner ensuite.

**Où le trouver**

Dans Webflow, cliquez sur l'icône d'engrenage du SITE que vous souhaitez connecter, puis ouvrez Apps & integrations dans la barre latérale gauche. Dans la section API access, cliquez sur Generate API token, accordez-lui un accès en lecture à Sites, Pages, CMS, Forms et Ecommerce, générez-le et copiez-le. Seuls les administrateurs du site peuvent en créer un. Un jeton couvre un site : pour synchroniser plusieurs sites, créez un jeton et un connecteur par site.

**Pourquoi c'est important**

Générer le jeton depuis les réglages du WORKSPACE au lieu des réglages du site. Un jeton de workspace n'offre que des autorisations de workspace (Workspace, Workspace Members, Libraries) et aucun accès aux données du site : la vérification du jeton échoue donc avec une erreur 403. Générez un nouveau jeton depuis l'icône d'engrenage du site.
