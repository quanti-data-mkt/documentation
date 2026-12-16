---
description: 'Connectez Cart.com à QUANTI: en suivant notre guide de configuration'
---

# Cart.com

{% hint style="info" %}
Synchronisez les données de votre boutique Cart.com (commandes, produits, clients) dans votre data warehouse pour vos analyses e-commerce et commerciales.
{% endhint %}

***

## Prérequis

* Une boutique **Cart.com** avec un jeton d'accès à l'API REST.

***

## Authentification

Le connecteur utilise un **jeton d'accès**. Vous renseignez deux champs :

* **Store URL** : l'URL de base de votre boutique Cart.com (par exemple `https://mystore.com`).
* **Access Token** : un jeton d'accès à l'API REST de votre boutique Cart.com (envoyé dans l'en-tête `X-AC-Auth-Token`).

***

## Instructions de configuration

{% stepper %}
{% step %}
**Générez un jeton d'accès**

Générez un jeton d'accès à l'API REST de votre boutique Cart.com.
{% endstep %}

{% step %}
**Saisissez vos identifiants**

Saisissez votre **Store URL** et votre **Access Token**.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser : commandes, produits et clients.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez un nom au connecteur, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    orders {
        INTEGER id PK
        INTEGER customer_id
        TIMESTAMP ordered_at
        FLOAT grand_total
    }
    customers {
        INTEGER id PK
        STRING email
        TIMESTAMP registered_at
    }
    products {
        INTEGER id PK
        STRING item_number
        FLOAT price
        INTEGER quantity_on_hand
    }
    customers ||--o{ orders : "places"
```

***

## Rapports disponibles

### Orders

Commandes passées dans la boutique, avec une partition par date de commande.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant unique de la commande (clé primaire) |
| `order_number` | STRING | Numéro de commande lisible |
| `customer_id` | INTEGER | Identifiant du client associé à la commande |
| `order_status_id` | INTEGER | Identifiant du statut de la commande |
| `ordered_at` | TIMESTAMP | Horodatage de la passation de la commande |
| `coupon_code` | STRING | Code promo appliqué à la commande |
| `channel` | STRING | Canal de vente par lequel la commande a été passée |
| `device` | STRING | Type d'appareil utilisé pour passer la commande |
| `is_gift` | BOOLEAN | Indique si la commande est un cadeau |
| `is_ppc` | BOOLEAN | Indique si la commande provient d'une campagne au paiement par clic |
| `selected_shipping_method` | STRING | Nom du mode de livraison sélectionné |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour de la commande |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `subtotal` | FLOAT | Sous-total de la commande avant taxes et livraison |
| `tax_total` | FLOAT | Montant total des taxes de la commande |
| `shipping_total` | FLOAT | Coût total de livraison de la commande |
| `discount_total` | FLOAT | Montant total des remises appliquées à la commande |
| `grand_total` | FLOAT | Total général de la commande, tous frais compris |

### Customers

Liste des clients avec leur inscription, leurs coordonnées et leur statut.

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant unique du client (clé primaire) |
| `customer_number` | STRING | Numéro de client lisible |
| `first_name` | STRING | Prénom du client |
| `last_name` | STRING | Nom du client |
| `email` | STRING | Adresse e-mail du client |
| `phone_number` | STRING | Numéro de téléphone du client |
| `company` | STRING | Nom de l'entreprise associée au client |
| `customer_type_id` | INTEGER | Identifiant du type / segment de client |
| `registered_at` | TIMESTAMP | Horodatage de l'inscription du client |
| `last_visit_at` | TIMESTAMP | Horodatage de la dernière visite du client |
| `is_inactive` | BOOLEAN | Indique si le compte client est inactif |
| `is_affiliate_customer` | BOOLEAN | Indique si le client est un affilié |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour de la fiche client |

### Products

Catalogue produits complet avec les prix, les niveaux de stock et le statut.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | INTEGER | Identifiant unique du produit (clé primaire) |
| `item_number` | STRING | SKU / référence du produit |
| `item_name` | STRING | Nom du produit |
| `product_status_id` | INTEGER | Identifiant du statut du produit (actif, inactif, etc.) |
| `primary_category_id` | INTEGER | Identifiant de la catégorie principale |
| `manufacturer_id` | INTEGER | Identifiant du fabricant |
| `is_hidden` | BOOLEAN | Indique si le produit est masqué sur la boutique |
| `is_discontinued` | BOOLEAN | Indique si le produit a été arrêté |
| `created_at` | TIMESTAMP | Horodatage de la création du produit |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour du produit |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `price` | FLOAT | Prix de vente au détail |
| `cost` | FLOAT | Coût du produit (prix d'achat) |
| `retail` | FLOAT | MSRP / prix de vente conseillé |
| `quantity_on_hand` | INTEGER | Quantité actuellement en stock |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3, 5 jours |
| **Chargement de l'historique** | Jusqu'à 2 ans | 3, 6, 12 mois ou dates personnalisées |

***

## Notes

* Les statuts, les catégories et les fabricants sont renvoyés sous forme d'identifiants (`order_status_id`, `product_status_id`, `primary_category_id`, `manufacturer_id`), et non de libellés.
* Les commandes sont filtrées par date de commande ; Customers et Products sont des listes complètes.
