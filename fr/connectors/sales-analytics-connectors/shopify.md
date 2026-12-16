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

## Rapports disponibles

### Shop

Table de configuration contenant les informations générales de votre boutique Shopify.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la boutique (quantiId) |
| `name` | STRING | Nom commercial de la boutique |
| `email` | STRING | Adresse e-mail du propriétaire de la boutique |
| `customer_email` | STRING | E-mail public du service client |
| `domain` | STRING | Domaine principal personnalisé |
| `myshopify_domain` | STRING | Domaine Shopify permanent (name.myshopify.com) |
| `address1` | STRING | Adresse du siège, ligne 1 |
| `address2` | STRING | Complément d'adresse |
| `city` | STRING | Ville du siège |
| `province` | STRING | Région/État du siège |
| `province_code` | STRING | Code ISO de la province, sur 2 lettres |
| `zip` | STRING | Code postal |
| `country` | STRING | Pays d'établissement |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 |
| `country_name` | STRING | Nom lisible du pays |
| `latitude` | DECIMAL | Latitude GPS |
| `longitude` | DECIMAL | Longitude GPS |
| `iana_timezone` | STRING | Fuseau horaire IANA |
| `currency` | STRING | Devise principale (ISO 4217) |
| `enabled_presentment_currencies` | STRING | Devises d'affichage activées |
| `money_format` | STRING | Modèle de mise en forme des prix |
| `money_with_currency_format` | STRING | Modèle de mise en forme avec la devise |
| `money_in_emails_format` | STRING | Format monétaire utilisé dans les e-mails |
| `money_with_currency_in_emails_format` | STRING | Format monétaire complet pour les e-mails |
| `checkout_api_supported` | BOOLEAN | Compatibilité avec l'API Checkout |
| `eligible_for_payments` | BOOLEAN | Indique si la boutique peut recevoir des paiements |
| `has_discounts` | BOOLEAN | Présence de remises actives |
| `has_gift_cards` | BOOLEAN | Cartes cadeaux activées |
| `has_storefront` | BOOLEAN | Une vitrine en ligne existe |
| `password_enabled` | BOOLEAN | La boutique est protégée par un mot de passe |
| `county_taxes` | BOOLEAN | Taxes de comté appliquées |
| `auto_configure_tax_inclusivity` | BOOLEAN | Inclusion automatique des taxes selon la localisation du client |
| `force_ssl` | BOOLEAN | HTTPS forcé |
| `finances` | BOOLEAN | Données financières accessibles |
| `google_apps_domain` | STRING | Domaine Google Workspace associé |
| `google_apps_login_enabled` | BOOLEAN | Connexion Google Apps activée |
| `created_at` | DATETIME | Date de création de la boutique |
| `updated_at` | DATETIME | Date de la dernière modification des paramètres |

***

### Product

Catalogue produits avec les descriptions, les catégories et les attributs de merchandising.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant globalement unique du produit (quantiId) |
| `title` | STRING | Nom du produit affiché aux clients |
| `handle` | STRING | Identifiant unique adapté aux URL |
| `vendor` | STRING | Nom de la marque ou du fabricant |
| `product_type` | STRING | Catégorisation personnalisée du produit |
| `status` | STRING | Statut du produit : ACTIVE, ARCHIVED, DRAFT |
| `description` | STRING | Description du produit en texte brut |
| `tags` | STRING | Tags du produit, séparés par des virgules |
| `metafields` | STRING | Tableau JSON des metafields du produit (jusqu'à 250) |
| `created_at` | DATETIME | Date de création du produit |
| `updated_at` | DATETIME | Date de la dernière modification |
| `published_at` | DATETIME | Date de publication sur la vitrine |

***

### Product Variant

Variantes de produits avec le SKU, les prix, le stock et la configuration des options.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant globalement unique de la variante (quantiId) |
| `product_id` | STRING | Identifiant du produit parent (FK → product) |
| `inventory_item_id` | STRING | Identifiant de l'article de stock (FK → inventory\_items) |
| `title` | STRING | Nom d'affichage combinant le produit et les options de la variante |
| `sku` | STRING | Identifiant Stock Keeping Unit |
| `inventory_quantity` | INTEGER | Quantité totale disponible, tous emplacements confondus |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `price` | DECIMAL | Prix de vente actuel dans la devise de la boutique |
| `compare_at_price` | DECIMAL | Prix d'origine avant remise |
| `unit_price` | DECIMAL | Prix unitaire pour les produits vendus au poids ou au volume |

***

### Inventory Items

Articles de stock physiques avec le détail du SKU et du coût.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant globalement unique de l'article de stock (quantiId) |
| `sku` | STRING | Identifiant Stock Keeping Unit |
| `cost` | DECIMAL | Coût unitaire dans la devise de la boutique |
| `country_code_of_origin` | STRING | Pays d'origine, ISO 3166-1 alpha-2 |
| `province_code_of_origin` | STRING | Code de la province/de l'État d'origine |
| `harmonized_system_code` | STRING | Code SH pour la classification douanière |
| `tracked` | BOOLEAN | Indique si les niveaux de stock sont suivis |
| `requires_shipping` | BOOLEAN | Indique si l'article nécessite une expédition physique |
| `created_at` | DATETIME | Horodatage de création de l'article |
| `updated_at` | DATETIME | Horodatage de la dernière modification |

***

### Locations

Emplacements physiques (entrepôts et magasins) pour la gestion des stocks.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant globalement unique de l'emplacement (quantiId) |
| `name` | STRING | Nom d'affichage de l'emplacement |
| `address1` | STRING | Adresse, ligne 1 |
| `address2` | STRING | Adresse, ligne 2 |
| `city` | STRING | Ville |
| `province` | STRING | État/province/région |
| `country` | STRING | Pays |
| `zip` | STRING | Code postal |
| `phone` | STRING | Numéro de téléphone de contact |
| `active` | BOOLEAN | Indique si l'emplacement est actif pour le traitement des commandes |
| `created_at` | DATETIME | Horodatage de création de l'emplacement |

***

### Order

Table transactionnelle centrale qui retrace le cycle de vie complet de la commande.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la commande (quantiId) |
| `order_number` | INTEGER | Numéro de commande visible par le client |
| `name` | STRING | Référence lisible de la commande |
| `financial_status` | STRING | Statut du paiement : pending, authorized, paid, partially\_refunded, refunded, voided… |
| `fulfillment_status` | STRING | Statut de l'expédition : null (non traitée), partial, fulfilled, restocked |
| `currency` | STRING | Devise de la boutique (ISO 4217) |
| `presentment_currency` | STRING | Devise affichée au client (ISO 4217) |
| `source_name` | STRING | Canal de la commande : web, pos, iphone, android… |
| `gateway` | STRING | Passerelle de paiement |
| `test` | BOOLEAN | Indique si la commande est un test |
| `confirmed` | BOOLEAN | Indique si la commande est confirmée |
| `tax_included` | BOOLEAN | Indique si les taxes sont incluses dans les prix |
| `buyer_accepts_marketing` | BOOLEAN | Le client a accepté les communications marketing |
| `cancel_reason` | STRING | Motif d'annulation : customer, fraud, inventory, declined, other |
| `tags` | STRING | Tags de la commande, séparés par des virgules |
| `note` | STRING | Texte libre du client ou du marchand |
| `referring_site` | STRING | URL du site référent |
| `landing_site` | STRING | URL de la page d'entrée avec les paramètres UTM |
| `utm_source` | STRING | Source UTM (par exemple google, facebook) |
| `utm_medium` | STRING | Support UTM (par exemple cpc, email) |
| `utm_campaign` | STRING | Nom de la campagne UTM |
| `utm_content` | STRING | Identifiant de contenu UTM pour les tests A/B |
| `utm_term` | STRING | Mot-clé UTM de recherche payante |
| `customer_id` | STRING | Identifiant du client |
| `billing_address_city` | STRING | Ville de facturation |
| `billing_address_country` | STRING | Pays de facturation |
| `billing_address_country_code` | STRING | Code du pays de facturation (ISO 3166-1 alpha-2) |
| `shipping_address_city` | STRING | Ville de livraison |
| `shipping_address_country` | STRING | Pays de livraison |
| `shipping_address_country_code` | STRING | Code du pays de livraison (ISO 3166-1 alpha-2) |
| `created_at` | DATETIME | Date de création de la commande |
| `updated_at` | DATETIME | Date de la dernière modification |
| `processed_at` | DATETIME | Date de traitement du paiement |
| `closed_at` | DATETIME | Date de clôture de la commande |
| `cancelled_at` | DATETIME | Date d'annulation |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_price` | DECIMAL | Montant total de la commande |
| `subtotal_price` | DECIMAL | Sous-total des produits avant remises (hors taxes et livraison) |
| `total_tax` | DECIMAL | Montant total des taxes |
| `total_discounts` | DECIMAL | Montant total des remises appliquées lors du paiement |
| `total_line_items_price` | DECIMAL | Somme des prix des lignes d'articles avant remises (GMV) |
| `total_shipping` | DECIMAL | Montant total de la livraison |

***

### Order Line

Table transactionnelle qui détaille chaque produit ou variante acheté dans une commande.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la ligne de commande |
| `order_id` | STRING | Identifiant de la commande parente (FK → order) |
| `product_id` | STRING | Identifiant du produit (FK → product ; peut être null si le produit a été supprimé) |
| `variant_id` | STRING | Variante précise achetée |
| `title` | STRING | Nom du produit au moment de l'achat (instantané) |
| `variant_title` | STRING | Titre de la variante |
| `sku` | STRING | Code Stock Keeping Unit |
| `vendor` | STRING | Nom du vendeur/de la marque |
| `quantity` | INTEGER | Quantité commandée |
| `price` | DECIMAL | Prix unitaire avant remises dans la devise de la boutique |
| `unit_cost` | DECIMAL | Coût unitaire |
| `unit_cost_currency` | STRING | Devise du coût unitaire |
| `price_set` | STRING | Prix unitaire dans la devise de la boutique et dans celle du client (JSON) |
| `total_discount` | DECIMAL | Montant total de la remise sur la ligne dans la devise de la boutique |
| `total_discount_set` | STRING | Montant de la remise en multidevise (JSON) |
| `fulfillable_quantity` | INTEGER | Quantité restant à expédier |
| `grams` | INTEGER | Poids de l'article en grammes |
| `requires_shipping` | BOOLEAN | Indique si l'article nécessite une expédition physique |
| `taxable` | BOOLEAN | Indique si l'article est taxable |
| `tax_lines` | STRING | Tableau JSON des taxes appliquées par juridiction |
| `discount_allocations` | STRING | Tableau JSON des remises ventilées par code promo |
| `properties` | STRING | Tableau JSON de paires nom/valeur de personnalisation |

***

### Transaction

Transactions de paiement avec le détail des autorisations et des règlements.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la transaction (quantiId) |
| `order_id` | STRING | Identifiant de la commande parente (FK → order) |
| `currency` | STRING | Devise de la transaction (ISO 4217) |
| `gateway` | STRING | Passerelle de paiement utilisée |
| `kind` | STRING | Type de transaction : authorization, capture, sale, void, refund |
| `status` | STRING | Statut de la transaction : pending, success, failure, error |
| `created_at` | DATETIME | Date de création de la transaction |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | DECIMAL | Montant de la transaction dans la devise de la commande |

***

### Refund

Événements de remboursement avec les ajustements de commande et le détail financier.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique du remboursement (quantiId) |
| `order_id` | STRING | Identifiant de la commande parente (FK → order) |
| `note` | STRING | Note facultative sur le remboursement |
| `restock` | BOOLEAN | Indique si les articles remboursés ont été remis en stock |
| `created_at` | DATETIME | Date de création du remboursement |
| `processed_at` | DATETIME | Horodatage du traitement du remboursement |

***

### Refund Line

Lignes d'articles remboursés avec le détail des produits et les montants.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la ligne de remboursement (quantiId) |
| `refund_id` | STRING | Identifiant du remboursement parent (FK → refund) |
| `line_item_id` | STRING | Ligne d'article de la commande d'origine (FK → order\_line) |
| `quantity` | INTEGER | Quantité d'articles remboursés |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `subtotal` | DECIMAL | Montant remboursé hors taxes |
| `total_tax` | DECIMAL | Montant des taxes remboursées |

***

### Return

Demandes de retour avec le statut du workflow et le détail de l'issue financière.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant globalement unique du retour (quantiId) |
| `order_id` | STRING | Identifiant de la commande parente (FK → order) |
| `name` | STRING | Numéro de référence du retour |
| `status` | STRING | Statut du retour : REQUESTED, OPEN, CLOSED, DECLINED, CANCELLED |
| `total_quantity` | INTEGER | Nombre total d'articles retournés |
| `created_at` | DATETIME | Date de création du retour |

***

### Return Line Item

Articles retournés individuellement, avec les notes du client et les motifs de retour standardisés.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant globalement unique de la ligne de retour (quantiId) |
| `return_reason` | STRING | Code de motif standardisé issu de l'énumération ReturnReason |
| `return_reason_note` | STRING | Précisions supplémentaires sur le motif du retour (255 caractères max.) |
| `customer_note` | STRING | Explication donnée par le client pour le retour de l'article (300 caractères max.) |
| `quantity` | INTEGER | Quantité totale retournée |
| `refundable_quantity` | INTEGER | Quantité éligible au remboursement |
| `refunded_quantity` | INTEGER | Quantité déjà remboursée |
| `processable_quantity` | INTEGER | Quantité pouvant être traitée |
| `processed_quantity` | INTEGER | Quantité déjà traitée |
| `unprocessed_quantity` | INTEGER | Quantité pas encore traitée |

***

### Daily Inventory Snapshot

Table de faits historique qui suit les niveaux de stock quotidiens, selon plusieurs états, pour chaque article et chaque emplacement.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `snapshot_date` | DATE | Date de l'instantané de stock (quantiId, PK composite) |
| `inventory_item_id` | STRING | Identifiant de l'article de stock (FK → inventory\_items) |
| `location_id` | STRING | Identifiant de l'emplacement (FK → locations) |
| `updated_at` | DATETIME | Horodatage de la dernière mise à jour côté Shopify |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `available` | INTEGER | Quantité disponible à la vente |
| `on_hand` | INTEGER | Quantité totale de stock physique |
| `committed` | INTEGER | Quantité engagée sur des commandes en attente |
| `reserved` | INTEGER | Quantité réservée dans les paniers et les commandes provisoires |
| `incoming` | INTEGER | Quantité en transit depuis les fournisseurs |
| `damaged` | INTEGER | Quantité marquée comme endommagée |
| `quality_control` | INTEGER | Quantité en cours de contrôle qualité |
| `safety_stock` | INTEGER | Seuil minimal de stock |

***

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
