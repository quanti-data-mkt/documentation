# Prestashop par API

<a href="https://dbdiagram.io/e/69a05484a3f0aa31e131c8fc/69a054e9a3f0aa31e131d5fd" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter PrestaShop à QUANTI:, vérifiez que vous disposez des éléments suivants :

* **Accès au Webservice PrestaShop** : l'API Webservice doit être activée dans votre back-office PrestaShop (**Advanced Parameters > Webservice**)
* **Clé API** : une clé API Webservice avec des autorisations de lecture sur les ressources nécessaires
* **Version de PrestaShop** : PrestaShop 1.7+ recommandé pour une compatibilité complète
* **URL de la boutique** : l'URL de base de votre boutique PrestaShop (par exemple `https://yourstore.com`)

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion PrestaShop

* Cliquez sur **Connect to PrestaShop**
* Saisissez l'URL de votre boutique (par exemple `https://yourstore.com`)
* Saisissez votre clé API Webservice
* Cliquez sur **Connect** pour valider la connexion
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Toutes les tables sont sélectionnées par défaut : vous pouvez désélectionner celles dont vous n'avez pas besoin
* Recommandé : gardez toutes les tables activées pour une analyse e-commerce complète
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### **Terminez la configuration**

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window), puis cliquez sur save
* Pour la première synchronisation, vous avez les options suivantes :
  * Activer la synchronisation automatique pour des synchronisations récurrentes selon vos paramètres de synchronisation, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancer une synchronisation manuelle immédiatement en cliquant sur le bouton Sync now
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître l'état de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 13 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Addresses

Adresses issues de PrestaShop (ressource API addresses). Table de dimensions des adresses : adresse postale, géographie (pays/région/ville/code postal) et numéros de téléphone, liées aux clients via id_customer.

Table: `address`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_address` (clé) | INTEGER | Identifiant unique de l'adresse |
| `id_customer` | INTEGER | Client auquel appartient cette adresse |
| `id_country` | INTEGER | ID du pays |
| `id_state` | INTEGER | ID de l'État/la région |
| `alias` | STRING | Alias/libellé de l'adresse (par ex. Domicile, Travail) |
| `company` | STRING | Nom de l'entreprise |
| `lastname` | STRING | Nom du destinataire |
| `firstname` | STRING | Prénom du destinataire |
| `address1` | STRING | Adresse, ligne 1 |
| `address2` | STRING | Adresse, ligne 2 |
| `postcode` | STRING | Code postal |
| `city` | STRING | Ville |
| `phone` | STRING | Numéro de téléphone fixe |
| `phone_mobile` | STRING | Numéro de téléphone mobile |
| `date_add` | TIMESTAMP | Date de création de l'adresse |
| `date_upd` | TIMESTAMP | Date de dernière mise à jour de l'adresse |

</details>

### Carriers

Transporteurs issus de PrestaShop (ressource API carriers). Table de dimensions des transporteurs : prestataires de livraison, modes de livraison, coûts.

Table: `carrier`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_carrier` (clé) | INTEGER | Identifiant unique du transporteur |
| `id_reference` | INTEGER | ID de référence du transporteur (inchangé lors des mises à jour du transporteur) |
| `name` | STRING | Nom du transporteur |
| `delay` | STRING | Description du délai de livraison (traduite) |
| `active` | INTEGER | Indique si le transporteur est actif (1=oui, 0=non) |
| `deleted` | INTEGER | Indique si le transporteur est supprimé logiquement (1=supprimé, 0=actif) |
| `is_free` | INTEGER | Indique si la livraison est gratuite avec ce transporteur (1=gratuite, 0=payante) |
| `shipping_handling` | INTEGER | Indique si des frais de manutention s'appliquent (1=oui, 0=non) |
| `shipping_method` | INTEGER | Méthode de calcul de la livraison (0=par défaut, 1=au poids, 2=au prix) |
| `position` | INTEGER | Position d'affichage |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `max_weight` | FLOAT | Poids maximal pris en charge par ce transporteur |

</details>

### Cart Rules

Règles de panier (remises/coupons) issues de PrestaShop (ressource API cart_rules). Table de dimensions des règles de panier : codes de réduction, promotions, règles de livraison gratuite.

Table: `cart_rule`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_cart_rule` (clé) | INTEGER | Identifiant unique de la règle panier |
| `name` | STRING | Nom de la règle de panier (traduit) |
| `code` | STRING | Code de coupon (vide = règle automatique) |
| `reduction_tax` | INTEGER | Indique si le montant de la réduction inclut les taxes (1=oui, 0=non) |
| `free_shipping` | INTEGER | Indique si cette règle offre la livraison gratuite (1=oui, 0=non) |
| `active` | INTEGER | Indique si la règle est active (1=oui, 0=non) |
| `date_from` | TIMESTAMP | Date de début de validité de la règle |
| `date_to` | TIMESTAMP | Date de fin de validité de la règle |
| `date_add` | TIMESTAMP | Date de création de la règle |
| `date_upd` | TIMESTAMP | Date de dernière mise à jour de la règle |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `reduction_percent` | FLOAT | Remise en pourcentage |
| `reduction_amount` | FLOAT | Montant de remise fixe |
| `quantity` | INTEGER | Nombre total d'utilisations possibles de la règle |
| `quantity_per_user` | INTEGER | Nombre de fois qu'un même client peut utiliser la règle |
| `minimum_amount` | FLOAT | Montant minimal du panier pour activer la règle |

</details>

### Categories

Catégories issues de PrestaShop (ressource API categories). Table de dimensions des catégories : classification hiérarchique des produits avec relations parent-enfant.

Table: `category`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_category` (clé) | INTEGER | Identifiant unique de la catégorie |
| `id_parent` | INTEGER | ID de la catégorie parente |
| `name` | STRING | Nom de la catégorie (traduit) |
| `description` | STRING | Description de la catégorie (traduite) |
| `level_depth` | INTEGER | Niveau de profondeur dans l'arborescence des catégories |
| `active` | INTEGER | Indique si la catégorie est active (1=oui, 0=non) |
| `position` | INTEGER | Position d'affichage dans la catégorie parente |
| `date_add` | TIMESTAMP | Date de création de la catégorie |
| `date_upd` | TIMESTAMP | Date de dernière mise à jour de la catégorie |

</details>

### Currencies

Instantané quotidien des devises de la boutique depuis PrestaShop (ressource API currencies). Table de correspondance id_currency -> iso_code/name et historique quotidien du taux de change configuré dans la boutique. Jointure avec order.id_currency ; pour convertir les montants d'une commande, utiliser order.conversion_rate (figé à la date de la commande), pas currency.conversion_rate. Table en ajout (pas de colonne _quanti_date sur les dimensions de ce connecteur) : dédoublonner à la lecture sur (id_currency, snapshot_date), en gardant la ligne au _quanti_loaded_at le plus récent.

Table: `currency`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_currency` (clé) | INTEGER | Identifiant de devise PrestaShop (clé de jointure avec order.id_currency) |
| `iso_code` | STRING | Code ISO 4217 (EUR, SEK, NOK…) |
| `numeric_iso_code` | STRING | Code ISO numérique (752 = SEK…) |
| `name` | STRING | Nom de la devise (multilingue depuis PS 1.7.6, première langue via flattenLanguageFields) |
| `active` | INTEGER | Indique si la devise est active (1/0) |
| `deleted` | INTEGER | Devise supprimée (suppression logique) : conservée pour les commandes historiques |
| `snapshot_date` (clé) | DATE | Date de collecte réelle (injectée par le proc, jamais la date d'exécution demandée) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `conversion_rate` | FLOAT | Taux configuré dans la boutique à la date de collecte. Pour convertir une commande, utiliser order.conversion_rate (figé à la date de la commande), pas ce champ (qui suit les modifications du taux configuré) |

</details>

### Customers

Clients de PrestaShop (ressource API customers). Table de dimensions des clients : données démographiques, informations d'inscription, abonnement à la newsletter, invité ou inscrit.

Table: `customer`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_customer` (clé) | INTEGER | Identifiant unique du client |
| `firstname` | STRING | Prénom du client |
| `lastname` | STRING | Nom de famille du client |
| `email` | STRING | Adresse e-mail du client |
| `id_gender` | INTEGER | ID du genre (1=Homme, 2=Femme) |
| `birthday` | DATE | Date d'anniversaire du client |
| `newsletter` | INTEGER | Abonnement à la newsletter (1=abonné, 0=non) |
| `optin` | INTEGER | Consentement marketing (1=accepté, 0=non) |
| `active` | INTEGER | Indique si le compte est actif (1=oui, 0=non) |
| `is_guest` | INTEGER | Indique s'il s'agit d'un compte invité (1=invité, 0=inscrit) |
| `id_default_group` | INTEGER | ID du groupe de clients par défaut |
| `date_add` | TIMESTAMP | Date d'inscription du client |
| `date_upd` | TIMESTAMP | Date de dernière mise à jour du client |

</details>

### Product Variants

Variantes/déclinaisons de produits PrestaShop (ressource API combinations). Table de dimensions des variantes de produits : prix, références et impacts sur le poids au niveau de la variante.

Table: `product_variant`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_product_attribute` (clé) | INTEGER | Identifiant unique de la variante |
| `id_product` | INTEGER | ID du produit parent |
| `reference` | STRING | SKU/référence de la variante |
| `ean13` | STRING | Code-barres EAN13 de la variante |
| `upc` | STRING | Code-barres UPC de la variante |
| `default_on` | INTEGER | Indique s'il s'agit de la variante par défaut (1=par défaut, NULL=non) |
| `available_date` | DATE | Date de disponibilité de la variante |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `price` | FLOAT | Impact sur le prix (ajouté au prix de base du produit) |
| `wholesale_price` | FLOAT | Prix de gros/de revient de la variante |
| `weight` | FLOAT | Impact sur le poids (ajouté au poids de base du produit) |
| `minimal_quantity` | INTEGER | Quantité minimale de commande pour cette variante |

</details>

### Products

Produits PrestaShop (ressource API products). Table de dimensions du catalogue produits : noms, prix, références, catégories, fabricants.

Table: `product`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_product` (clé) | INTEGER | Identifiant unique du produit |
| `name` | STRING | Nom du produit (traduit) |
| `reference` | STRING | SKU/référence du produit |
| `ean13` | STRING | Code-barres EAN13 |
| `upc` | STRING | Code-barres UPC |
| `id_category_default` | INTEGER | ID de la catégorie par défaut |
| `id_manufacturer` | INTEGER | ID du fabricant/de la marque |
| `id_supplier` | INTEGER | ID du fournisseur |
| `active` | INTEGER | Indique si le produit est actif (1=oui, 0=non) |
| `condition` | STRING | État du produit (new, used, refurbished) |
| `date_add` | TIMESTAMP | Date de création du produit |
| `date_upd` | TIMESTAMP | Date de dernière mise à jour du produit |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `price` | FLOAT | Prix de base (HT) |
| `wholesale_price` | FLOAT | Prix de gros/de revient |
| `weight` | FLOAT | Poids du produit |
| `quantity` | INTEGER | Quantité en stock (obsolète depuis 1.7+, utilisez stock_availables) |

</details>

### Specific Prices

Prix spécifiques (promotions au niveau produit, prix barrés, prix propres à un client) issus de PrestaShop (ressource d'API specific_prices). Promotions au niveau du produit : prix barrés, prix spécifiques par client, remises sur quantité. Jointure avec la table product sur id_product.

Table: `specific_price`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_specific_price` (clé) | INTEGER | Identifiant unique du prix spécifique |
| `id_product` | INTEGER | ID du produit |
| `id_product_attribute` | INTEGER | ID de la variante du produit (0 = toutes les variantes) |
| `id_customer` | INTEGER | ID du client (0 = tous les clients, promo publique) |
| `id_group` | INTEGER | ID du groupe de clients (0 = tous les groupes) |
| `id_cart` | INTEGER | ID du panier (0 = non spécifique à un panier) |
| `id_specific_price_rule` | INTEGER | ID de la règle de prix spécifique (0 = défini manuellement) |
| `from_quantity` | INTEGER | Quantité minimale pour déclencher le prix spécifique |
| `reduction_tax` | INTEGER | Indique si la réduction inclut les taxes (1=oui, 0=non) |
| `reduction_type` | STRING | Type de réduction : 'amount' ou 'percentage' |
| `from` | TIMESTAMP | Date de début de la promotion |
| `to` | TIMESTAMP | Date de fin de la promotion |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `price` | FLOAT | Prix fixe de remplacement (-1 = garder le prix catalogue et appliquer la réduction) |
| `reduction` | FLOAT | Valeur de la réduction (montant ou pourcentage selon reduction_type) |

</details>

## Tables de faits

### Order Cart Rules

Règles de panier appliquées aux commandes, issues de PrestaShop (ressource API order_cart_rules). Suivre les règles panier (remises/coupons) appliquées à chaque commande, avec le montant des remises.

Table: `order_cart_rule`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_order_cart_rule` (clé) | INTEGER | Identifiant unique de l'association entre la commande et la règle panier |
| `id_order` | INTEGER | ID de la commande |
| `id_cart_rule` | INTEGER | ID de la règle de panier appliquée |
| `name` | STRING | Nom de la règle de panier au moment de la commande |
| `free_shipping` | INTEGER | Indique si cette règle a offert la livraison gratuite pour la commande (1=oui, 0=non) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur de la remise (TTC) |
| `value_tax_excl` | FLOAT | Valeur de la remise (HT) |

</details>

### Order Lines

Lignes de commande PrestaShop (ressource API order_details). Analyser le détail des commandes au niveau des lignes de commande : ventes de produits, quantités, prix, remises.

Table: `order_line`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_order_detail` (clé) | INTEGER | Identifiant unique de la ligne de commande |
| `id_order` | INTEGER | ID de la commande parente |
| `product_id` | INTEGER | ID du produit |
| `product_attribute_id` | INTEGER | ID de la variante du produit (combinaison d'attributs) |
| `product_name` | STRING | Nom du produit au moment de la commande |
| `product_reference` | STRING | SKU/référence du produit |
| `product_ean13` | STRING | Code-barres EAN13 du produit |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `product_quantity` | INTEGER | Quantité commandée |
| `product_quantity_refunded` | INTEGER | Quantité remboursée |
| `product_quantity_return` | INTEGER | Quantité retournée |
| `product_price` | FLOAT | Prix unitaire (hors taxes) |
| `unit_price_tax_incl` | FLOAT | Prix unitaire (taxes incluses) |
| `unit_price_tax_excl` | FLOAT | Prix unitaire (hors taxes) |
| `total_price_tax_incl` | FLOAT | Prix total de la ligne (TTC) |
| `total_price_tax_excl` | FLOAT | Prix total de la ligne (HT) |
| `reduction_percent` | FLOAT | Pourcentage de remise appliqué |
| `reduction_amount_tax_incl` | FLOAT | Montant de la remise (TTC) |
| `reduction_amount_tax_excl` | FLOAT | Montant de la remise (HT) |

</details>

### Orders

Commandes PrestaShop (ressource API orders). Analyser les commandes : chiffre d'affaires, moyens de paiement, remises, frais de livraison. Suivre l'évolution des commandes dans le temps.

Table: `order`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_order` (clé) | INTEGER | Identifiant unique de la commande |
| `reference` | STRING | Code de référence de la commande |
| `id_customer` | INTEGER | ID du client ayant passé la commande |
| `id_currency` | INTEGER | ID de la devise utilisée pour la commande |
| `current_state` | INTEGER | ID de l'état actuel de la commande |
| `payment` | STRING | Moyen de paiement utilisé |
| `id_carrier` | INTEGER | ID du transporteur utilisé pour l'expédition |
| `id_cart` | INTEGER | ID du panier associé à la commande |
| `valid` | INTEGER | Indique si la commande est valide (1=oui, 0=non) |
| `date_add` (clé) | TIMESTAMP | Date de création de la commande |
| `date_upd` | TIMESTAMP | Date de dernière mise à jour de la commande |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `conversion_rate` | FLOAT | Taux de change entre la devise de la commande et la devise par défaut de la boutique, figé à la date de la commande. Calcul : default_currency_amount = amount / conversion_rate |
| `total_discounts` | FLOAT | Montant total des remises (TTC) |
| `total_discounts_tax_excl` | FLOAT | Montant total des remises (HT) |
| `total_paid` | FLOAT | Montant total payé (TTC) |
| `total_paid_tax_excl` | FLOAT | Montant total payé (HT) |
| `total_paid_real` | FLOAT | Montant total effectivement payé |
| `total_products` | FLOAT | Montant total des produits (HT) |
| `total_products_wt` | FLOAT | Montant total des produits (TTC) |
| `total_shipping` | FLOAT | Coût total de la livraison (taxes incluses) |
| `total_shipping_tax_excl` | FLOAT | Coût total de la livraison (hors taxes) |
| `total_wrapping` | FLOAT | Coût total de l'emballage cadeau (TTC) |

</details>

### Transactions

Transactions de paiement PrestaShop (ressource API order_payments). Analyser les transactions de paiement : montants, moyens de paiement, taux de conversion.

Table: `transaction`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id_order_payment` (clé) | INTEGER | Identifiant unique de la transaction de paiement |
| `order_reference` | STRING | Référence de la commande liée à ce paiement |
| `payment_method` | STRING | Nom du moyen de paiement |
| `transaction_id` | STRING | ID de transaction externe de la passerelle de paiement |
| `id_currency` | INTEGER | ID de la devise du paiement |
| `date_add` (clé) | TIMESTAMP | Date de paiement |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant du paiement |
| `conversion_rate` | FLOAT | Taux de change au moment du paiement. Peu fiable : les modules de paiement enregistrent souvent l'order_payment sans devise, si bien que PrestaShop met cette valeur à 1 par défaut, même pour les commandes dans une autre devise que celle par défaut. Utiliser order.conversion_rate pour la conversion. |

</details>

<!-- End of the pre-built reports -->
