---
description: >-
  Connectez votre connecteur Piwik Pro Analytics à QUANTI: en suivant notre
  guide de configuration.
---

# Piwik PRO

<a href="https://dbdiagram.io/e/6827015c1227bdcb4e9c1c36/6827026b1227bdcb4e9c4b5b" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:yellow;">Prérequis</mark> <a href="#pre-requisites" id="pre-requisites"></a>

Pour connecter Piwik Pro à QUANTI:, vous avez besoin d'un compte [Piwik Pro](https://piwik.pro/?pk_campaign=ecommerce-data-connector\&pk_source=quanti.io\&pk_medium=partnership).

***

## <mark style="background-color:yellow;">Instructions de configuration</mark>

### Trouvez vos identifiants d'API

1. Allez dans les paramètres de votre profil : **Menu** > **Profile** > **API Keys**

<div align="center" data-full-width="false"><figure><img src="../../.gitbook/assets/piwik1.png" alt="Accès administrateur au compte Piwik" width="241"><figcaption><p>Accès administrateur au compte Piwik</p></figcaption></figure></div>

2. Pour générer une nouvelle clé API, cliquez sur le bouton "Create a Key", mis en évidence en bleu.
3. Nommez votre instance et notez soigneusement les identifiants d'API. Ils sont indispensables à la configuration de QUANTI:.

<div data-full-width="false"><figure><img src="../../.gitbook/assets/piwik2.png" alt="Identifiants d'API dans l'administration de Piwik Pro Analytics" width="563"><figcaption><p>Identifiants d'API dans l'administration de Piwik Pro Analytics</p></figcaption></figure></div>

### Trouvez votre Website ID

1. Pour repérer votre Website ID dans Piwik Pro Analytics, rendez-vous sur votre compte Piwikpro. Votre Website ID est affiché dans l'URL pendant votre session.
2. Il s'agit de l'information située entre les termes '/analytics/' et '/dashboard/' dans l'URL.&#x20;

Exemple :  "`5678h0td6-f434-4ggt-932j-b8767cd8d5d2`".

### Configuration du connecteur

1. Autorisez votre compte
   1. Access Key et Secret Key récupérées en suivant les étapes ci-dessus.
   2. Domaine affiché dans votre barre de recherche lorsque vous êtes connecté à votre compte Piwik.
   3. Website ID récupéré en suivant les étapes ci-dessus.
2. Informations du connecteur
   1. Connector Name : nommez votre connecteur. Ce nom doit être unique.
   2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
3. Create queries : créez vos propres requêtes personnalisées. Pour vous aider, reportez-vous au chapitre « Requête personnalisée » ci-dessous."

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Acquisition stats

Statistiques détaillées sur la performance des campagnes d'acquisition.

Table: `acquisition_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | Identifiant de la campagne |
| `campaign_content` (clé) | STRING | Contenu de la campagne |
| `campaign_name` (clé) | STRING | Nom de la campagne |
| `keyword` (clé) | STRING | Mot-clé de la campagne |
| `referrer_type_id` (clé) | STRING | Identifiant du type de référent |
| `referrer_type_name` (clé) | STRING | Libellé du type de référent |
| `referrer_url` (clé) | STRING | URL référente |
| `source_medium` (clé) | STRING | Source / support de trafic |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `bounces` | INTEGER | Nombre de rebonds |
| `goal_revenue` | FLOAT | Chiffre d'affaires généré par les objectifs |
| `revenue` | FLOAT | Chiffre d'affaires total |
| `revenue_discount` | FLOAT | Chiffre d'affaires des remises |
| `revenue_shipping` | FLOAT | Chiffre d'affaires de la livraison |
| `revenue_subtotal` | FLOAT | Sous-total du chiffre d'affaires |
| `revenue_tax` | FLOAT | Chiffre d'affaires des taxes |
| `searches` | INTEGER | Nombre de recherches internes |
| `sessions` | INTEGER | Nombre de sessions |
| `session_total_site_searches` | INTEGER | Total des recherches sur le site, toutes sessions confondues |
| `session_total_ecommerce_conversions` | INTEGER | Total des conversions e-commerce sur l'ensemble des sessions |
| `session_total_abandoned_carts` | INTEGER | Total des paniers abandonnés sur l'ensemble des sessions |
| `session_total_product_detail_views` | INTEGER | Total des vues de détail produit sur l'ensemble des sessions |
| `session_total_cart_additions` | INTEGER | Total des ajouts au panier sur l'ensemble des sessions |
| `session_total_cart_removals` | INTEGER | Total des retraits du panier sur l'ensemble des sessions |
| `session_total_custom_events` | INTEGER | Total des événements personnalisés sur l'ensemble des sessions |
| `session_total_time` | INTEGER | Temps de session total en secondes |
| `session_total_outlinks` | INTEGER | Total des liens sortants sur l'ensemble des sessions |
| `session_total_page_views` | INTEGER | Total des pages vues sur l'ensemble des sessions |
| `visitors` | INTEGER | Nombre de visiteurs uniques |

</details>

### Audience browser and device stats

Statistiques sur le comportement de l'audience par navigateur et appareil.

Table: `audience_browser_device_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `browser_name` (clé) | STRING | Nom du navigateur |
| `browser_version` (clé) | STRING | Version du navigateur |
| `browser_language_iso639` (clé) | STRING | Langue du navigateur (ISO 639) |
| `device_type_id` (clé) | STRING | Identifiant du type d'appareil |
| `device_type_name` (clé) | STRING | Libellé du type d'appareil |
| `tracked_currency` (clé) | STRING | Devise suivie |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `bounces` | INTEGER | Nombre de rebonds |
| `goal_revenue` | FLOAT | Chiffre d'affaires généré par les objectifs |
| `goal_conversions` | INTEGER | Nombre de conversions d'objectifs |
| `goal_conversion_rate` | FLOAT | Taux de conversion des objectifs |
| `sessions` | INTEGER | Nombre de sessions |
| `visitors` | INTEGER | Nombre de visiteurs uniques |

</details>

### Pages stats

Statistiques de performances au niveau de la page.

Table: `pages_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `event_url` (clé) | STRING | URL de la page |
| `source_medium` (clé) | STRING | Source / support de trafic |
| `campaign_id` (clé) | STRING | Identifiant de la campagne |
| `campaign_content` (clé) | STRING | Contenu de la campagne |
| `campaign_name` (clé) | STRING | Nom de la campagne |
| `keyword` (clé) | STRING | Mot-clé de la campagne |
| `referrer_type_id` (clé) | STRING | Identifiant du type de référent |
| `referrer_type_name` (clé) | STRING | Libellé du type de référent |
| `device_type_id` (clé) | STRING | Identifiant du type d'appareil |
| `device_type_name` (clé) | STRING | Libellé du type d'appareil |
| `device_model` (clé) | STRING | Modèle de l'appareil |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `page_views` | INTEGER | Nombre de pages vues |
| `unique_page_views` | INTEGER | Nombre de pages vues uniques |
| `entries` | INTEGER | Nombre d'entrées sur cette page |
| `bounce_rate_events` | FLOAT | Taux de rebond de cette page |
| `time_on_page` | INTEGER | Temps total passé sur cette page en secondes |
| `exit_rate` | FLOAT | Taux de sortie de cette page |

</details>

<!-- End of the pre-built reports -->

## <mark style="background-color:yellow;">Requête personnalisée</mark>

Vous devez créer vos propres rapports. Pour vous aider dans cette étape, nous recommandons d'utiliser l'outil "Personalized report" de l'interface Piwik Pro Analytics.

<figure><img src="../../.gitbook/assets/piwik3.png" alt="Piwik Pro > rapports personnalisés" width="375"><figcaption><p>Piwik Pro > rapports personnalisés</p></figcaption></figure>

* Créez un nouveau rapport.
* Sélectionnez vos champs (dimensions et métriques).

<figure><img src="../../.gitbook/assets/piwik4.png" alt="Piwik Pro > rapports personnalisés > ajouter un nouveau rapport" width="375"><figcaption><p>Piwik Pro > rapports personnalisés > ajouter un nouveau rapport</p></figcaption></figure>

* Enregistrez votre rapport.
* Dans la barre de filtres, cliquez sur le bouton '...' (3 points), puis sur "See API call"

<figure><img src="../../.gitbook/assets/piwik5.png" alt="" width="375"><figcaption></figcaption></figure>

* Une fenêtre s'ouvre : notez le nom des champs. Vous en aurez besoin dans QUANTI: pour configurer votre requête personnalisée

<figure><img src="../../.gitbook/assets/piwik6.png" alt="" width="375"><figcaption><p>Détail de l'appel API</p></figcaption></figure>

* &#x20;À l'étape "Create queries", cliquez sur le bouton "Add custom query".
* Nommez votre requête personnalisée : ce sera le nom de la table.
* Copiez-collez les clés de vos dimensions et métriques depuis votre rapport personnalisé Piwikpro. Vous devez séparer vos champs par des virgules, sans espaces.

{% hint style="danger" %}
Le nom choisi pour votre requête personnalisée est celui qui sera donné à votre table
{% endhint %}
