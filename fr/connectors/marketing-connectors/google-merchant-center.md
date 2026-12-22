---
description: 'Connectez Google Merchant Center à QUANTI: en suivant notre guide de configuration.'
---

# Google Merchant Center

<a href="https://dbdiagram.io/e/698b4b39bd82f5fce2470793/698b4dddbd82f5fce2476a9a" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Google Merchant Center à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte Google Merchant Center** : un compte Google Merchant Center actif, avec des flux de produits configurés
* **Accès au compte Google** : un accès Owner ou Admin au compte Merchant Center
* **Flux de produits** : au moins un flux de produits contenant des produits approuvés
* **Accès API** : vérifiez que l'accès API est activé pour votre compte Merchant Center

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion Google

* Cliquez sur **Connect to Google**
* Vous êtes redirigé vers la page d'autorisation de Google
* Connectez-vous avec les identifiants de votre compte Google
* Vérifiez et acceptez les autorisations demandées :
  * Consulter et gérer vos comptes Google Merchant Center
  * Accéder aux données de produits et de performance
* Cliquez sur **Allow** pour accorder l'accès
{% endstep %}

{% step %}
#### Sélectionnez le ou les comptes Merchant Center

* Après l'autorisation, la liste de vos comptes Merchant Center s'affiche
* Sélectionnez le ou les comptes que vous souhaitez connecter à QUANTI:
* Vous pouvez sélectionner plusieurs comptes pour suivre des produits issus de sources différentes
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Toutes les tables sont sélectionnées par défaut, vous pouvez désélectionner celles dont vous n'avez pas besoin
* Recommandation : gardez toutes les tables activées pour un suivi complet des produits et de l'analyse de performance
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window), puis cliquez sur **Save**
* Pour la première synchronisation, vous avez les options suivantes :
  * Activer la synchronisation automatique, pour des synchronisations récurrentes selon vos paramètres, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques (historical data)
  * Lancer immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour voir le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="info" %}
### **La relation parent-enfant entre `product` et `item_issue`**

`item_issues` est un objet imbriqué dans la table `product`, qui représente une relation un-à-plusieurs entre les produits et leurs problèmes. Chaque produit peut avoir plusieurs problèmes associés. Pour relier les problèmes à leurs produits respectifs, utilisez le champ `_quanti_id` présent dans les deux tables : ce champ permet la jointure entre les deux tables et garantit que chaque problème est correctement associé à l'enregistrement de son produit parent.
{% endhint %}

## Tables de dimensions

### Product Issues

Diagnostics et problèmes produits issus de Merchant Center. Chaque problème produit est dénormalisé dans une ligne distincte pour une analyse détaillée.

Table: `item_issue`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `today` (clé) | STRING | Date de l'instantané |
| `account_id` | STRING | ID du compte Merchant Center |
| `account_name` | STRING | Nom du compte Merchant Center |
| `product_id` | STRING | Identifiant du produit |
| `id` (clé) | STRING | ID du produit |
| `title` | STRING | Titre du produit |
| `thumbnail_link` | STRING | URL de la miniature du produit |
| `status` | STRING | Statut du contexte de reporting agrégé |
| `issue_code` (clé) | STRING | Code du type de problème |
| `issue_attribute_name` | STRING | Attribut à l'origine du problème |
| `issue_description` | STRING | Description du problème |
| `issue_detail` | STRING | Informations détaillées sur le problème |
| `issue_resolution` | STRING | Type de résolution du problème |
| `issue_servability` | STRING | Gravité agrégée du problème |
| `issue_documentation` | STRING | URL de la documentation Google sur ce problème |
| `issue_destination` | STRING | Contexte de reporting concerné |
| `issue_applicable_countries` | STRING | Pays concernés par le problème (tableau JSON) |
| `creation_date` | STRING | Date de création du produit |
| `last_update_date` (clé) | STRING | Date de l'instantané (identique à aujourd'hui) |
| `google_expiration_date` | STRING | Date d'expiration du produit dans Google |

</details>

### Products

Catalogue produits avec historisation des changements d'attributs (SCD Type 2). Chaque modification d'un produit crée une nouvelle ligne avec le last_update_date mis à jour.

Table: `product`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` | STRING | ID du compte Merchant Center |
| `account_name` | STRING | Nom du compte Merchant Center |
| `product_id` (clé) | STRING | Identifiant unique du produit dans Merchant Center |
| `item_id` | STRING | ID de l'article (identique à product_id) |
| `offer_id` | STRING | ID unique de l'offre produit du marchand |
| `title` | STRING | Titre du produit |
| `brand` | STRING | Marque du produit |
| `description` | STRING | Description du produit |
| `availability` | STRING | Statut de disponibilité du produit (en stock, en rupture, en précommande) |
| `condition` | STRING | État du produit (new, refurbished, used) |
| `price` | STRING | Prix du produit en JSON (valeur + devise) |
| `channel` | STRING | Canal du produit (online, local) |
| `language` | STRING | Code de langue du contenu produit |
| `target_country` | STRING | Pays cible du produit |
| `product_link` | STRING | URL du produit sur le site du marchand |
| `image_link` | STRING | URL de l'image du produit |
| `google_product_category` | STRING | Catégorie de la taxonomie produit Google |
| `product_type` | STRING | Type de produit du marchand (premier niveau) |
| `gtin` | STRING | Global Trade Item Number |
| `mpn` | STRING | Référence fabricant (MPN) |
| `item_group_id` | STRING | ID de groupe d'articles pour les variantes de produit |
| `custom_label_zero` | STRING | Libellé personnalisé 0 |
| `custom_label_one` | STRING | Libellé personnalisé 1 |
| `custom_label_two` | STRING | Libellé personnalisé 2 |
| `custom_label_three` | STRING | Libellé personnalisé 3 |
| `custom_label_four` | STRING | Libellé personnalisé 4 |
| `shipping_label` | STRING | Étiquette d'expédition |
| `feed_label` | STRING | Libellé du flux |
| `tax_category` | STRING | Catégorie fiscale |
| `source` | STRING | Source de données du produit |
| `currency` | STRING | Code de devise du prix |
| `creation_date` | STRING | Date de création du produit dans Merchant Center |
| `last_update_date` (clé) | STRING | Date de dernière mise à jour du produit (utilisée pour le partitionnement SCD Type 2) |
| `google_expiration_date` | STRING | Date d'expiration du produit dans Google |

</details>

## Tables de faits

### Product Performance

Métriques quotidiennes de performance des produits, avec clics, impressions, conversions et chiffre d'affaires ventilés par produit, catégorie et méthode marketing.

Table: `product_performance`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `account_id` (clé) | STRING | ID du compte Merchant Center |
| `account_name` | STRING | Nom du compte Merchant Center |
| `product_id` (clé) | STRING | ID de l'offre produit |
| `title` | STRING | Titre du produit |
| `brand` | STRING | Marque du produit |
| `currency_code` | STRING | Code de la devise |
| `program` (clé) | STRING | Méthode marketing (SHOPPING_ADS, FREE_LISTINGS, etc.) |
| `customer_country_code` | STRING | Code pays du client |
| `product_category_one` | STRING | Catégorie du produit, niveau 1 |
| `product_category_two` | STRING | Catégorie du produit, niveau 2 |
| `product_category_three` | STRING | Catégorie du produit, niveau 3 |
| `product_category_four` | STRING | Catégorie du produit, niveau 4 |
| `product_category_five` | STRING | Catégorie du produit, niveau 5 |
| `product_type_one` | STRING | Type de produit du marchand, niveau 1 |
| `product_type_two` | STRING | Type de produit du marchand, niveau 2 |
| `product_type_three` | STRING | Type de produit du marchand, niveau 3 |
| `product_type_four` | STRING | Type de produit du marchand, niveau 4 |
| `product_type_five` | STRING | Type de produit du marchand, niveau 5 |
| `custom_label_zero` | STRING | Libellé personnalisé 0 |
| `custom_label_one` | STRING | Libellé personnalisé 1 |
| `custom_label_two` | STRING | Libellé personnalisé 2 |
| `custom_label_three` | STRING | Libellé personnalisé 3 |
| `custom_label_four` | STRING | Libellé personnalisé 4 |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | INTEGER | Nombre de clics |
| `impressions` | INTEGER | Nombre d'impressions |
| `click_through_rate` | FLOAT | Taux de clic |
| `conversions` | INTEGER | Nombre de conversions |
| `conversion_rate` | FLOAT | Taux de conversion |
| `conversion_value` | FLOAT | Valeur de conversion (chiffre d'affaires) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Limites de l'historique** : l'API de Google permet de récupérer jusqu'à 18 mois de données historiques pour les métriques de performance.
* **Merchant API v1** : depuis octobre 2026, le connecteur utilise la Merchant API v1 de Google (la Content API for Shopping a été arrêtée par Google).
  * `availability` et `condition` sont stockés tels que l'API les renvoie (par exemple `IN_STOCK`, `NEW`) ; les lignes plus anciennes utilisent l'ancien format (`in stock`, `new`).
  * `price` est stocké tel que l'API le renvoie : `{"amountMicros": "...", "currencyCode": "..."}`.
  * `channel`, `target_country` et `tax_category` n'existent plus dans la Merchant API et sont laissés vides.
  * Dans `item_issue`, la colonne `link` a été remplacée par `thumbnail_link` (URL de l'image du produit).
