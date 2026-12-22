---
description: 'Connectez Shopify à QUANTI: en suivant notre guide de configuration.'
---

# Shopify

{% hint style="info" %}
Shopify est une plateforme e-commerce tout-en-un qui fait tourner des millions de boutiques dans le monde. Le connecteur Shopify de QUANTI: ingère vos commandes, produits, stocks, transactions, remboursements et retours dans BigQuery, pour vous donner une vue analytique complète des performances de votre boutique.
{% endhint %}

***

## Prérequis

* Une boutique Shopify (toutes offres)
* Un accès administrateur pour installer des applications depuis le Shopify App Store

***

## Authentification

Le connecteur Shopify utilise une authentification **OAuth2** via le [Shopify App Store](https://apps.shopify.com/quanti?locale=fr). Aucun jeton d'API manuel ni aucune création d'application personnalisée n'est nécessaire : dès que vous installez l'application QUANTI:, le flux d'autorisation est entièrement pris en charge.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Connectez votre boutique Shopify**

Cliquez sur **Continue with Shopify** pour ouvrir la fiche de l'application QUANTI: sur le Shopify App Store. Installez l'application et approuvez les autorisations demandées. Une fois l'autorisation accordée, vous serez redirigé vers QUANTI: automatiquement.
{% endstep %}
{% step %}
**Sélectionnez vos rapports**

Choisissez les tables de données à synchroniser. Vous pouvez activer ou désactiver chaque rapport à tout moment après la configuration.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    shop {
        STRING   id PK "quantiId"
        STRING   name
        STRING   domain
        STRING   myshopify_domain
        STRING   currency
        STRING   country_code
        STRING   iana_timezone
        DATETIME created_at
    }
    product {
        STRING   id PK "quantiId"
        STRING   title
        STRING   vendor
        STRING   product_type
        STRING   status
        DATETIME created_at
        DATETIME published_at
    }
    product_variant {
        STRING  id PK "quantiId"
        STRING  product_id FK
        STRING  inventory_item_id FK
        STRING  sku
        DECIMAL price
        DECIMAL compare_at_price
        INTEGER inventory_quantity
    }
    inventory_items {
        STRING   id PK "quantiId"
        STRING   sku
        DECIMAL  cost
        STRING   country_code_of_origin
        BOOLEAN  tracked
        DATETIME created_at
    }
    locations {
        STRING   id PK "quantiId"
        STRING   name
        STRING   city
        STRING   country
        BOOLEAN  active
        DATETIME created_at
    }
    daily_inventory_snapshot {
        DATE    snapshot_date PK
        STRING  inventory_item_id PK
        STRING  location_id PK
        INTEGER available
        INTEGER on_hand
        INTEGER committed
        INTEGER reserved
        INTEGER incoming
    }
    order {
        STRING   id PK "quantiId"
        INTEGER  order_number
        STRING   financial_status
        STRING   fulfillment_status
        DECIMAL  total_price
        DECIMAL  subtotal_price
        DECIMAL  total_discounts
        STRING   currency
        STRING   source_name
        STRING   utm_source
        STRING   utm_campaign
        DATETIME created_at
    }
    order_line {
        STRING  id PK
        STRING  order_id FK
        STRING  product_id FK
        STRING  sku
        INTEGER quantity
        DECIMAL price
        DECIMAL total_discount
    }
    transaction {
        STRING   id PK "quantiId"
        STRING   order_id FK
        DECIMAL  amount
        STRING   currency
        STRING   gateway
        STRING   kind
        STRING   status
        DATETIME created_at
    }
    refund {
        STRING   id PK "quantiId"
        STRING   order_id FK
        BOOLEAN  restock
        DATETIME created_at
        DATETIME processed_at
    }
    refund_line {
        STRING  id PK "quantiId"
        STRING  refund_id FK
        STRING  line_item_id FK
        INTEGER quantity
        DECIMAL subtotal
        DECIMAL total_tax
    }
    return {
        STRING   id PK "quantiId"
        STRING   order_id FK
        STRING   status
        INTEGER  total_quantity
        DATETIME created_at
    }
    return_line_item {
        STRING  id PK "quantiId"
        STRING  return_reason
        INTEGER quantity
        INTEGER refundable_quantity
        INTEGER refunded_quantity
    }

    product              ||--o{ product_variant           : "id = product_id"
    product_variant      ||--||  inventory_items          : "inventory_item_id = id"
    inventory_items      ||--o{ daily_inventory_snapshot  : "id = inventory_item_id"
    locations            ||--o{ daily_inventory_snapshot  : "id = location_id"
    order                ||--o{ order_line                : "id = order_id"
    order                ||--o{ transaction               : "id = order_id"
    order                ||--o{ refund                    : "id = order_id"
    order                ||--o{ return                    : "id = order_id"
    refund               ||--o{ refund_line               : "id = refund_id"
    order_line           ||--o{ refund_line               : "id = line_item_id"
```

<a href="https://dbdiagram.io/e/694439cfe4bb1dd3a9971e40/69443a24e4bb1dd3a99726ad" class="button primary" data-icon="table-tree">Ouvrir dans dbdiagram</a>

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 14 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Inventory Items

Articles de stock physique avec SKU et coûts. Table de référence des articles de stock physique, pour l'analyse des coûts, le calcul des marges et le suivi de la conformité douanière.

Table: `inventory_items`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant global unique au format GID de l'article en stock |
| `sku` | STRING | Identifiant Stock Keeping Unit défini par le marchand |
| `cost` | FLOAT | Coût unitaire de l'article dans la devise de la boutique |
| `country_code_of_origin` | STRING | Code pays ISO 3166-1 alpha-2 du pays d'origine de l'article |
| `province_code_of_origin` | STRING | Code de la province ou de l'État d'origine de l'article |
| `harmonized_system_code` | STRING | Code SH pour la classification douanière internationale |
| `tracked` | BOOLEAN | Indique si les niveaux de stock sont suivis pour cet article |
| `requires_shipping` | BOOLEAN | Indique si l'article nécessite une expédition physique |
| `created_at` | DATETIME | Horodatage de création de l'article au format ISO 8601 |
| `updated_at` | DATETIME | Horodatage de la dernière modification au format ISO 8601 |

</details>

### Locations

Entrepôts et magasins physiques pour la gestion des stocks. Table de référence des entrepôts et magasins, pour l'analyse géographique des stocks et l'optimisation de l'acheminement des commandes.

Table: `locations`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant global unique au format GID de l'emplacement |
| `name` | STRING | Nom d'affichage de l'emplacement attribué par le marchand |
| `address1` | STRING | Première ligne de l'adresse postale de l'établissement |
| `address2` | STRING | Deuxième ligne de l'adresse postale |
| `city` | STRING | Ville où se situe l'établissement |
| `province` | STRING | État, province ou région de l'emplacement |
| `country` | STRING | Pays où l'établissement exerce |
| `zip` | STRING | Code postal de l'établissement |
| `phone` | STRING | Numéro de téléphone de contact de l'établissement |
| `active` | BOOLEAN | Indique si l'emplacement est actuellement actif pour le traitement des commandes |
| `created_at` | DATETIME | Horodatage de création de l'emplacement au format ISO 8601 |

</details>

### Market Catalog Price

Prix de catalogue par marché issus de Shopify Markets (MarketCatalog + PriceList), une ligne par catalogue x marché x pays x variante. Nécessite le scope read_markets (en plus de read_products) pour résoudre les pays couverts par chaque marché. Table de référence des prix de catalogue par marché et par pays, pour comparer les prix par pays à côté du prix par défaut dans la devise de la boutique de product_variant.

Table: `market_catalog_price`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `catalog_id` (clé) | STRING | Identifiant global unique au format GID du catalogue de marché |
| `catalog_title` | STRING | Nom d'affichage du catalogue de marché |
| `catalog_status` | STRING | État du catalogue (ACTIVE, DRAFT, ARCHIVED) |
| `market_id` (clé) | STRING | Identifiant global unique au format GID du marché associé à ce catalogue |
| `market_name` | STRING | Nom interne du marché (non affiché aux clients) |
| `country_code` (clé) | STRING | Code pays ISO 3166-1 couvert par le marché, résolu via Market.conditions.regionsCondition.regions. Vide si le marché n'a pas de condition par région. |
| `price_list_id` | STRING | Identifiant global unique au format GID de la liste de prix associée à ce catalogue |
| `currency` | STRING | Devise de la liste de prix (ISO 4217) |
| `price_adjustment_type` | STRING | Type d'ajustement de prix relatif appliqué par la liste de prix (par exemple PERCENTAGE_INCREASE, PERCENTAGE_DECREASE, FIXED_AMOUNT, FIXED_PRICE), vide pour les listes de prix sans ajustement relatif |
| `price_adjustment_value` | FLOAT | Ampleur de l'ajustement de prix relatif |
| `variant_id` (clé) | STRING | Identifiant global unique au format GID de la variante de produit |
| `origin_type` | STRING | Indique si le prix est FIXED (défini directement sur la liste de prix) ou RELATIVE (calculé à partir de l'ajustement de la liste de prix) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `price` | FLOAT | Prix de la variante dans le catalogue de ce marché, dans la devise de la liste de prix |
| `compare_at_price` | FLOAT | Prix barré de la variante sur ce catalogue de marché |

</details>

### Product

Catalogue produits avec descriptions, catégories et attributs de merchandising. Table de référence du catalogue produits, pour enrichir les ventes avec le détail des produits et les metafields personnalisés.

Table: `product`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant global unique au format GID du produit |
| `title` | STRING | Nom du produit affiché aux clients |
| `handle` | STRING | Identifiant unique compatible URL utilisé dans les URL des produits |
| `vendor` | STRING | Nom de la marque ou du fabricant |
| `product_type` | STRING | Catégorisation personnalisée du produit |
| `status` | STRING | Statut du produit : ACTIVE, ARCHIVED, DRAFT |
| `created_at` | DATETIME | Date de création du produit au format ISO 8601 |
| `updated_at` | DATETIME | Date de dernière modification du produit au format ISO 8601 |
| `published_at` | DATETIME | Date de publication du produit sur la vitrine |
| `description` | STRING | Description du produit en texte brut |
| `tags` | STRING | Liste des tags du produit, séparés par des virgules |
| `metafields` | STRING | Tableau JSON des métachamps du produit, chaque entrée ayant la forme {"namespace": ..., "key": ..., "value": ..., "type": ...}. Pour les types complexes, value est elle-même une chaîne encodée en JSON. Limité aux 250 premiers métachamps par produit (limite de l'API Shopify par page). |

</details>

### Product Variant

Variantes de produits avec SKU, prix, stock et configurations d'options. Table de référence des variantes de produits, pour les analyses par SKU et les comparaisons de prix.

Table: `product_variant`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant global unique au format GID de la variante |
| `title` | STRING | Nom d'affichage combinant le produit et les options de la variante |
| `sku` | STRING | Identifiant Stock Keeping Unit |
| `inventory_quantity` | INT | Quantité totale disponible sur l'ensemble des emplacements |
| `product_id` (clé) | STRING | Identifiant du produit parent au format GID |
| `inventory_item_id` (clé) | STRING | Identifiant de l'article en stock au format GID |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `price` | FLOAT | Prix de vente actuel dans la devise de la boutique |
| `compare_at_price` | FLOAT | Prix d'origine avant remise |
| `unit_price` | FLOAT | Prix unitaire des produits vendus au poids ou au volume |

</details>

### Return Line Item

Lignes de retour avec notes du client et motifs de retour. Table de référence des articles retournés individuellement, avec motifs, notes et quantités du workflow.

Table: `return_line_item`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant global unique au format GID de la ligne de retour |
| `customer_note` | STRING | Explication du client sur le retour de l'article. 300 caractères maximum |
| `quantity` | INT | Quantité totale de l'article retourné |
| `refundable_quantity` | INT | Quantité éligible au remboursement |
| `refunded_quantity` | INT | Quantité déjà remboursée au client |
| `return_reason` | STRING | Code de motif standardisé issu de l'enum ReturnReason |
| `return_reason_note` | STRING | Détails supplémentaires sur le motif de retour. 255 caractères maximum |
| `processable_quantity` | INT | Quantité pouvant être traitée en retour |
| `processed_quantity` | INT | Quantité déjà traitée dans le workflow de retour |
| `unprocessed_quantity` | INT | Quantité pas encore traitée dans le workflow de retour |

</details>

### Shop

Table de configuration contenant les informations générales de la boutique Shopify. Contextualiser les analyses e-commerce en segmentant selon les caractéristiques du marchand. Permet de distinguer les boutiques actives des boutiques en développement, d'analyser la stratégie d'internationalisation et de filtrer les données par juridiction fiscale.

Table: `shop`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant numérique unique attribué automatiquement par Shopify à chaque boutique. |
| `name` (clé) | STRING | Nom commercial de la boutique défini par le marchand. |
| `email` (clé) | STRING | Adresse e-mail du propriétaire de la boutique, utilisée par Shopify pour les communications administratives. |
| `customer_email` (clé) | STRING | E-mail de contact public affiché aux clients pour le service client. |
| `domain` (clé) | STRING | Domaine principal personnalisé de la boutique. |
| `myshopify_domain` (clé) | STRING | Domaine permanent attribué par Shopify, au format name.myshopify.com. |
| `address1` (clé) | STRING | Première ligne de l'adresse postale du siège de l'entreprise. |
| `address2` (clé) | STRING | Complément d'adresse. |
| `city` (clé) | STRING | Ville du siège de la boutique. |
| `province` (clé) | STRING | Région, État ou province du siège social. |
| `province_code` (clé) | STRING | Code ISO à 2 lettres de la région ou province. |
| `zip` (clé) | STRING | Code postal du siège de l'entreprise. |
| `country` (clé) | STRING | Pays d'établissement. |
| `country_code` (clé) | STRING | Code pays ISO 3166-1 alpha-2. |
| `country_name` (clé) | STRING | Nom du pays dans un format lisible et normalisé. |
| `latitude` (clé) | FLOAT | Coordonnée GPS de latitude. |
| `longitude` (clé) | FLOAT | Coordonnée GPS de longitude. |
| `iana_timezone` (clé) | STRING | Fuseau horaire au format IANA. |
| `currency` (clé) | STRING | Devise principale de la boutique au format ISO 4217. |
| `enabled_presentment_currencies` (clé) | STRING | Liste des devises activées pour l'affichage aux clients. |
| `money_format` (clé) | STRING | Modèle de mise en forme du prix sans code de devise. |
| `money_with_currency_format` (clé) | STRING | Modèle de mise en forme incluant le code de la devise. |
| `money_in_emails_format` (clé) | STRING | Format monétaire utilisé dans les emails transactionnels. |
| `money_with_currency_in_emails_format` (clé) | STRING | Format monétaire complet pour les e-mails. |
| `checkout_api_supported` (clé) | BOOLEAN | Booléen indiquant si la boutique prend en charge la Checkout API pour les paiements directs. |
| `eligible_for_payments` (clé) | BOOLEAN | Booléen indiquant si la boutique peut recevoir des paiements. |
| `has_discounts` (clé) | BOOLEAN | Booléen indiquant la présence de remises actives. |
| `has_gift_cards` (clé) | BOOLEAN | Booléen indiquant l'activation des cartes cadeaux. |
| `has_storefront` (clé) | BOOLEAN | Booléen indiquant l'existence d'une boutique en ligne. |
| `password_enabled` (clé) | BOOLEAN | Booléen indiquant une boutique protégée par mot de passe. |
| `county_taxes` (clé) | BOOLEAN | Booléen indiquant l'application des taxes de comté. |
| `auto_configure_tax_inclusivity` (clé) | BOOLEAN | Paramètre d'inclusion automatique de la taxe selon la localisation du client. |
| `created_at` (clé) | DATETIME | Date et heure de création de la boutique au format ISO 8601. |
| `updated_at` | DATETIME | Date et heure de la dernière modification des paramètres. |
| `google_apps_domain` (clé) | STRING | Domaine Google Workspace associé pour l'authentification. |
| `google_apps_login_enabled` (clé) | BOOLEAN | Booléen activant la connexion Google Apps. |
| `force_ssl` (clé) | BOOLEAN | Booléen forçant le HTTPS. |
| `finances` (clé) | BOOLEAN | Booléen indiquant l'accès aux données financières. |

</details>

## Tables de faits

### Daily Inventory Snapshot

Instantanés quotidiens de l'inventaire avec niveaux de stock sur plusieurs états. Table de faits historique suivant les niveaux de stock quotidiens sur plusieurs états, pour analyser l'évolution du stock, détecter les ruptures et planifier le réassort.

Table: `daily_inventory_snapshot`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `snapshot_date` (clé) | DATE | Date de l'instantané d'inventaire |
| `inventory_item_id` (clé) | STRING | Identifiant de l'article en stock au format GID |
| `location_id` (clé) | STRING | Identifiant de l'emplacement au format GID |
| `updated_at` | DATETIME | Horodatage de la dernière mise à jour côté Shopify au format ISO 8601 |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `available` | INT | Quantité disponible à la vente |
| `on_hand` | INT | Quantité totale de stock physique |
| `committed` | INT | Quantité engagée sur des commandes en attente |
| `reserved` | INT | Quantité réservée dans des paniers et des brouillons de commande |
| `incoming` | INT | Quantité en transit depuis les fournisseurs |
| `damaged` | INT | Quantité marquée comme endommagée |
| `quality_control` | INT | Quantité en cours de contrôle qualité |
| `safety_stock` | INT | Seuil de stock minimal |

</details>

### Order

Table transactionnelle centrale couvrant l'ensemble du cycle de vie des commandes. Analyser le chiffre d'affaires et le panier moyen (AOV), mesurer l'attribution marketing par canal et par campagne, suivre les KPI opérationnels, calculer la CLV client, évaluer le ROI des promotions et identifier les causes d'annulation.

Table: `order`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique généré automatiquement et attribué par Shopify à chaque commande. |
| `order_number` | INTEGER | Numéro calculé affiché au client. |
| `name` | STRING | Référence lisible de la commande. |
| `email` | STRING | Adresse e-mail saisie par le client pour la commande (donnée personnelle). |
| `created_at` | DATETIME | Date et heure de création de la commande au format ISO 8601. |
| `updated_at` | DATETIME | Date et heure de la dernière modification de la commande. |
| `processed_at` | DATETIME | Date et heure effectives de traitement du paiement. |
| `closed_at` | DATETIME | Date et heure de clôture de la commande. |
| `cancelled_at` | DATETIME | Date et heure d'annulation de la commande au format ISO 8601. |
| `cancel_reason` | STRING | Motif d'annulation : customer, fraud, inventory, declined ou other. |
| `financial_status` | STRING | Statut du paiement : pending, authorized, partially_paid, paid, partially_refunded, refunded ou voided. |
| `fulfillment_status` | STRING | Statut d'expédition : null (non traitée), partial, fulfilled ou restocked. |
| `tax_included` | BOOLEAN | Indique si les taxes sont incluses dans les prix de la commande. |
| `currency` | STRING | Devise de la boutique en code ISO 4217. |
| `presentment_currency` | STRING | Devise affichée au client lors de l'achat, en code ISO 4217. |
| `source_name` | STRING | Canal d'origine de la commande : web, pos, iphone, android ou identifiant d'application. |
| `gateway` | STRING | Noms des passerelles de paiement utilisées pour la commande (paymentGatewayNames), par ex. Shopify Payments ou Cash on Delivery. |
| `test` | BOOLEAN | Indique si la commande est une commande de test, créée avec la Bogus Gateway ou un prestataire de paiement en mode test. |
| `confirmed` | BOOLEAN | Indique si du stock a été réservé pour les lignes de la commande. |
| `buyer_accepts_marketing` | BOOLEAN | Booléen indiquant si le client a accepté les communications marketing. |
| `referring_site` | STRING | URL complète du site externe qui a renvoyé le client vers la boutique. |
| `landing_site` | STRING | Chemin d'URL de la page d'entrée avec les paramètres UTM. |
| `note` | STRING | Texte libre saisi par le client ou le marchand au sujet de la commande. |
| `tags` | STRING | Tags attribués à la commande, séparés par des virgules. |
| `customer_id` | STRING | ID du client qui a passé la commande. Null pour les commandes sans authentification du client, comme les commandes en tant qu'invité. |
| `utm_source` | STRING | Source de trafic issue des paramètres UTM (par exemple google, facebook, newsletter). |
| `utm_medium` | STRING | Support marketing issu des paramètres UTM (par ex. cpc, email, social). |
| `utm_campaign` | STRING | Nom de la campagne issu des paramètres UTM. |
| `utm_content` | STRING | Identifiant de contenu issu des paramètres UTM, pour les tests A/B. |
| `utm_term` | STRING | Mot-clé de recherche payante issu des paramètres UTM. |
| `billing_address_city` | STRING | Ville de l'adresse de facturation de la commande. |
| `billing_address_country` | STRING | Nom du pays de l'adresse de facturation de la commande. |
| `billing_address_country_code` | STRING | Code pays ISO 3166-1 alpha-2 de l'adresse de facturation de la commande. |
| `shipping_address_city` | STRING | Ville de l'adresse de livraison de la commande. |
| `shipping_address_country` | STRING | Nom du pays de l'adresse de livraison de la commande. |
| `shipping_address_country_code` | STRING | Code pays ISO 3166-1 alpha-2 de l'adresse de livraison de la commande. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_shipping` | FLOAT | Frais de livraison totaux remboursés au client, dans la devise de la boutique et la devise de présentation. Cela inclut les frais et toutes les remises associées qui ont été remboursés. |
| `total_price` | FLOAT | Montant total d'origine de la commande. |
| `subtotal_price` | FLOAT | Sous-total produits d'origine avant remises, hors taxes et livraison. |
| `total_tax` | FLOAT | Montant total d'origine des taxes de la commande. |
| `total_discounts` | FLOAT | Montant total d'origine des remises appliquées au paiement. |
| `total_line_items_price` | FLOAT | Somme des prix unitaires de toutes les lignes avant remises. |

</details>

### Order Line

Table transactionnelle détaillant chaque produit/variante acheté dans une commande. Analyser la performance des produits, mesurer le ROI des campagnes promotionnelles via l'attribution des remises, gérer la logistique et comprendre le mix produit par fournisseur ou par catégorie.

Table: `order_line`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la ligne de commande. |
| `order_id` (clé) | STRING | Identifiant de la commande parente. |
| `product_id` (clé) | STRING | Identifiant du produit (peut être null si le produit a été supprimé). |
| `variant_id` | STRING | Identifiant de la variante précise achetée. |
| `title` | STRING | Nom du produit au moment de l'achat (instantané). |
| `variant_title` | STRING | Titre de la variante. |
| `sku` | STRING | Code Stock Keeping Unit défini par le marchand. |
| `vendor` | STRING | Nom du fournisseur/de la marque du produit. |
| `quantity` | INTEGER | Quantité commandée. |
| `price` | FLOAT | Prix unitaire avant remises dans la devise de la boutique. |
| `unit_cost` | FLOAT | Coût unitaire associé à l'article en stock, dans la devise de la boutique. |
| `unit_cost_currency` | STRING |  |
| `price_set` | STRING | Prix unitaire dans la devise de la boutique ET dans la devise du client (objet JSON). |
| `total_discount` | FLOAT | Montant total des remises de la ligne dans la devise de la boutique. |
| `total_discount_set` | STRING | Montant de la remise en multidevise (objet JSON). |
| `fulfillable_quantity` | INTEGER | Quantité restant à expédier après déduction des retours et des expéditions. |
| `grams` | INTEGER | Poids de l'article en grammes. |
| `requires_shipping` | BOOLEAN | Booléen indiquant si l'article nécessite une expédition physique. |
| `taxable` | BOOLEAN | Booléen indiquant si l'article est soumis à taxation. |
| `tax_lines` | STRING | Tableau JSON détaillant chaque taxe appliquée. |
| `discount_allocations` | STRING | Tableau JSON des remises ventilées par code promo. |
| `properties` | STRING | Tableau JSON de paires nom/valeur pour les personnalisations. |

</details>

### Refund

Transactions de remboursement avec ajustements et détails financiers. Suivre les remboursements avec les ajustements de commande, pour l'analyse des retours et le rapprochement financier.

Table: `refund`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique du remboursement attribué automatiquement par Shopify |
| `order_id` (clé) | STRING | Identifiant de la commande parente ayant fait l'objet du remboursement |
| `created_at` | DATETIME | Date et heure de création du remboursement au format ISO 8601 |
| `processed_at` | DATETIME | Horodatage de traitement du remboursement |
| `note` | STRING | Note facultative sur le remboursement |
| `restock` | BOOLEAN | Indique si les articles remboursés ont été remis en stock |

</details>

### Refund Line

Lignes de remboursement avec détail des produits et montants. Suivre chaque article remboursé avec ses montants, pour l'analyse des remboursements au niveau produit.

Table: `refund_line`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de la ligne de remboursement |
| `refund_id` (clé) | STRING | Identifiant du remboursement parent |
| `line_item_id` (clé) | STRING | Ligne de commande d'origine remboursée |
| `quantity` | INT | Quantité d'articles remboursés |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `subtotal` | FLOAT | Montant remboursé hors taxes |
| `total_tax` | FLOAT | Montant de taxe remboursé |

</details>

### Return

Demandes de retour avec statut et détail de l'issue financière. Suivre les demandes de retour des clients avec leur statut de traitement, pour la gestion des retours et l'analyse de leur impact financier.

Table: `return`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant global unique au format GID du retour |
| `name` | STRING | Numéro de référence du retour affiché aux marchands |
| `status` | STRING | Statut du retour : REQUESTED, OPEN, CLOSED, DECLINED, CANCELLED |
| `created_at` | DATETIME | Date et heure de création du retour au format ISO 8601 |
| `total_quantity` | INTEGER | Nombre total d'articles retournés |
| `order_id` (clé) | STRING | Identifiant de la commande parente au format GID |

</details>

### Transaction

Transactions de paiement avec détails d'autorisation et de règlement. Suivre les transactions de paiement avec le détail des autorisations et des règlements, pour le rapprochement financier et l'analyse du chiffre d'affaires.

Table: `transaction`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de la transaction attribué automatiquement par Shopify |
| `order_id` (clé) | STRING | Identifiant de la commande parente à laquelle appartient cette transaction |
| `created_at` | DATETIME | Date et heure de création de la transaction au format ISO 8601 |
| `currency` | STRING | Devise de la transaction en code ISO 4217 |
| `gateway` | STRING | Passerelle de paiement utilisée pour la transaction |
| `kind` | STRING | Type de transaction : authorization, capture, sale, void, refund |
| `status` | STRING | Statut de la transaction : pending, success, failure, error |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant de la transaction dans la devise de la commande |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Horaire (toutes les 3 h, 6 h ou 12 h), quotidienne, hebdomadaire, mensuelle |
| **Heure de synchronisation** | 3 h 00 | Configurable |
| **Fenêtre de rattrapage** | 1 jour | - |
| **Chargement de l'historique** | - | 3, 6 ou 12 mois, ou plage de dates personnalisée |

***

## Notes

* **Suppressions de produits** : le champ `product_id` de `order_line` peut être null si le produit a été supprimé après la passation de la commande. Dans ce cas, utilisez `title` et `sku` pour vos analyses historiques.
* **Multidevise** : les commandes comportent à la fois `currency` (devise de la boutique) et `presentment_currency` (devise du client). Utilisez `price_set` et `total_discount_set` dans `order_line` pour une analyse multidevise.
* **Retours et remboursements** : `return` suit le workflow du retour (demande → approbation), tandis que `refund` suit l'événement financier. Un retour peut donner lieu ou non à un remboursement.
* **Instantanés de stock** : `daily_inventory_snapshot` utilise une stratégie de **snapshot append** : une ligne par `(snapshot_date, inventory_item_id, location_id)` et par jour. Filtrez toujours sur une `snapshot_date` précise pour éviter de compter le stock deux fois.
