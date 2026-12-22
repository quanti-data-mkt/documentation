---
description: 'Connectez Piano à QUANTI: en suivant notre guide de configuration.'
---

# Piano Analytics

<a href="https://dbdiagram.io/e/684ae2df1dff20a534ca7171/684ae3f71dff20a534ca9d5f" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

{% hint style="warning" %}
**Piano Analytics limite à 1 500 000 le nombre de lignes renvoyées par requête.**\
Nous découpons nos requêtes par jour et par compte, mais il est important de comprendre que si une seule requête pour un compte dépasse 1 500 000 lignes, l'API renvoie une erreur.\
La requête échoue alors, et les données ne sont pas insérées dans notre système.

Pour l'éviter, utilisez la fonctionnalité de filtrage afin de réduire le nombre de lignes renvoyées et de rester dans les limites de l'API.
{% endhint %}

## Prérequis

La connexion de Piano à QUANTI: nécessite un compte [Piano](https://piano.io/fr/?utm_source=quanti.io\&utm_medium=partnership\&utm_campaign=ecommerce-data-connector).

## Instructions de configuration

### Trouvez vos identifiants

{% stepper %}
{% step %}
#### Accédez aux paramètres de votre profil

Accédez aux paramètres de votre profil, en haut à droite : See profile > API Key<br>

<figure><img src="../../.gitbook/assets/piano1.png" alt="Chemin d'accès aux clés API dans l'interface Piano"><figcaption><p>Chemin d'accès aux clés API dans l'interface Piano<br></p></figcaption></figure>
{% endstep %}

{% step %}
#### Créez une nouvelle clé API

Créez une nouvelle clé API en cliquant sur le bouton bleu "Create a new API Key".<br>

<figure><img src="../../.gitbook/assets/piano2.png" alt="Bouton de génération d'une nouvelle clé API dans l'interface Piano" width="263"><figcaption><p>Bouton de génération d'une nouvelle clé API</p></figcaption></figure>
{% endstep %}

{% step %}
#### Donnez-lui un nom et une description

Donnez-lui un nom et une description. Laissez la case cochée et enregistrez.<br>

<figure><img src="../../.gitbook/assets/piano3.png" alt="Fenêtre de description de la clé API dans l'interface Piano" width="563"><figcaption><p>Fenêtre de description de la clé API</p></figcaption></figure>
{% endstep %}

{% step %}
#### Notez les identifiants de l'API

Notez les identifiants de l'API. Vous en aurez besoin pour configurer QUANTI: par la suite.
{% endstep %}
{% endstepper %}

### Trouvez votre Website ID

Votre **Website ID** figure dans l'URL lorsque vous êtes connecté à votre compte Piano. C'est la valeur du paramètre **site**.

`https://explorer.atinternet-solutions.com/core/#/overview/overview/020202?period.shortcut=yesterday&period.granularity=3&site=`**`612329`**`&graph.options.defaultlist=minmax&graph.options.comparisonlist=nocomparison&graph.options.eventloglist=eventlog&isIgnoreNullProperties=false`

### Configuration du connecteur

{% stepper %}
{% step %}
#### Autorisez votre compte

1. Access Key et Secret Key récupérées en suivant les étapes ci-dessus.
2. Site ID récupéré en suivant les étapes ci-dessus.
{% endstep %}

{% step %}
#### Informations du connecteur

1. Connector Name : donnez un nom à votre connecteur. Il doit être unique.
2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}

{% step %}
#### Créez les rapports

Sélectionnez les pre-built reports que vous souhaitez activer, et/ou créez vos propres rapports personnalisés. Pour vous aider à configurer des rapports personnalisés, reportez-vous au chapitre « Rapports personnalisés » ci-dessous.
{% endstep %}
{% endstepper %}

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 12 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Content Pages

Métriques de performance des pages de contenu : visites, événements et temps passé. Analyser la performance du contenu au niveau des pages. Suivre les pages vues, le temps passé, les taux de rebond, les taux d'entrée/de sortie et le chiffre d'affaires par page.

Table: `content_pages`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `page` (clé) | STRING | Nom de la page |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_bounces` | INTEGER | Nombre de rebonds |
| `m_events` | INTEGER | Nombre d'événements |
| `m_events_all` | INTEGER | Nombre total d'événements |
| `m_page_loads` | INTEGER | Nombre de pages vues |
| `m_time_spent` | FLOAT | Temps passé (secondes) |
| `m_transactions` | INTEGER | Nombre de transactions |
| `m_transactions_turnover_withtax` | FLOAT | Chiffre d'affaires TTC |
| `m_unique_visitors` | INTEGER | Visiteurs uniques |
| `m_users` | INTEGER | Nombre d'utilisateurs |
| `m_entry_rate` | STRING | Taux d'entrée |
| `m_exit_rate` | STRING | Taux de sortie |
| `m_visits` | INTEGER | Nombre de visites |

</details>

### Device & Tech

Ventilation de l'audience par type d'appareil, système d'exploitation, navigateur et résolution d'écran. Analyser la répartition de l'audience par type d'appareil, OS, navigateur et résolution d'écran.

Table: `device_tech`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `device_type` (clé) | STRING | Type d'appareil (mobile, desktop, tablet) |
| `os` (clé) | STRING | Système d'exploitation |
| `browser_group` (clé) | STRING | Famille/groupe de navigateurs |
| `device_screen_width` (clé) | STRING | Largeur de l'écran en pixels |
| `device_screen_height` (clé) | STRING | Hauteur de l'écran en pixels |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_visits` | INTEGER | Nombre de visites |
| `m_unique_visitors` | INTEGER | Visiteurs uniques |
| `m_bounce_rate` | STRING | Taux de rebond |

</details>

### Geography

Ventilation de l'audience et du chiffre d'affaires par zone géographique (pays, région, ville). Analyser la répartition de l'audience et du chiffre d'affaires par zone géographique (pays, région, ville).

Table: `geo_breakdown`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `geo_country` (clé) | STRING | Pays |
| `geo_region` (clé) | STRING | Région |
| `geo_city` (clé) | STRING | Ville |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_visits` | INTEGER | Nombre de visites |
| `m_unique_visitors` | INTEGER | Visiteurs uniques |
| `m_transactions` | INTEGER | Nombre de transactions |
| `m_transactions_turnover_withtax` | FLOAT | Chiffre d'affaires TTC |

</details>

### Internal Search

Performance de la recherche interne du site : mots-clés recherchés, résultats consultés et position du clic. Analyser l'utilisation du moteur de recherche interne du site. Suivre les mots-clés recherchés, la consultation des résultats et la position cliquée.

Table: `internal_search`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ise_keyword` (clé) | STRING | Mot-clé/requête de recherche saisi par le visiteur |
| `ise_page` (clé) | STRING | Numéro de page de résultats (pagination) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_unique_visitors` | INTEGER | Visiteurs uniques |

</details>

### Marketing Campaigns

Vue consolidée du trafic et des conversions par campagne marketing (UTM), agrégeant les données d'acquisition et de conversion. Analyser la performance des campagnes marketing de bout en bout : visites générées et conversions/chiffre d'affaires qui en résultent, par campagne/UTM.

Table: `marketing_campaigns`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `src` (clé) | STRING | Source de trafic (SEO, SEA, Direct, etc.) |
| `src_campaign` (clé) | STRING | Nom de la campagne source |
| `src_content` (clé) | STRING | UTM Content |
| `src_term` (clé) | STRING | UTM Term |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_visits` | INTEGER | Nombre de visites |
| `m_transactions` | INTEGER | Nombre de transactions |
| `m_transactions_turnover_withtax` | FLOAT | Chiffre d'affaires TTC |

</details>

### Onsite Ads Performance

Performances de la publicité sur site et de l'autopromotion : impressions, clics et CTR par emplacement. Analyser la performance de la publicité sur site et de l'autopromotion. Suivre les impressions, clics et CTR par emplacement, format et annonceur.

Table: `onsite_ads_performance`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `onsitead_campaign` (clé) | STRING | Nom de la campagne publicitaire |
| `onsitead_type` (clé) | STRING | Type d'annonce : self_promotion ou publisher |
| `onsitead_general_placement` (clé) | STRING | Emplacement/position de l'annonce sur la page |
| `onsitead_format` (clé) | STRING | Format de l'annonce |
| `onsitead_advertiser` (clé) | STRING | Nom de l'annonceur (annonces d'éditeurs uniquement) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_clicks` | INTEGER | Nombre de clics |

</details>

### Product & Cart Funnel

Entonnoir produit et panier : vues, ajouts/retraits du panier et achats, en complément du prebuild transaction_source. Analyser le tunnel produit et panier, de la vue produit à l'achat. Complète transaction_source, qui ne capte que la transaction finale.

Table: `product_cart_funnel`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `product_id` (clé) | STRING | Identifiant du produit |
| `product_category1` (clé) | STRING | Catégorie du produit (niveau 1) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_prod_page_loads` | INTEGER | Nombre de vues de pages produit |
| `m_prod_add_cart` | INTEGER | Nombre d'événements d'ajout au panier |
| `m_prod_remove_cart` | INTEGER | Nombre d'événements de retrait du panier |
| `m_prod_purchased` | INTEGER | Nombre de produits achetés |
| `m_prod_qty_purchased` | INTEGER | Quantité d'unités achetées |

</details>

### Publisher Ad Revenue

Performances et revenus publicitaires tiers pour les éditeurs qui monétisent leur audience. Analyser la performance et le chiffre d'affaires de la publicité tierce par annonceur, format et emplacement.

Table: `publisher_ad_revenue`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `onsitead_advertiser` (clé) | STRING | Nom de l'annonceur |
| `onsitead_format` (clé) | STRING | Format de l'annonce |
| `onsitead_general_placement` (clé) | STRING | Emplacement/position de l'annonce sur la page |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_clicks` | INTEGER | Nombre de clics |

</details>

### Traffic Sources

Métriques des sources de trafic, dont les visites, les événements et le chiffre d'affaires par campagne. Analyser la performance des sources de trafic du site web (SEO, SEA, Direct, sites référents). Comparer les visites, taux de rebond, événements et chiffre d'affaires par campagne et type de source.

Table: `traffic_sources`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `src` (clé) | STRING | Source de trafic (SEO, SEA, Direct, etc.) |
| `src_campaign` (clé) | STRING | Nom de la campagne source |
| `src_detail` (clé) | STRING | Détail de la source |
| `src_type` (clé) | STRING | Type de source |
| `src_referrer_url` (clé) | STRING | URL référente |
| `src_referrer_site_url` (clé) | STRING | URL du site référent |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_bounces` | INTEGER | Nombre de rebonds |
| `m_events` | INTEGER | Nombre d'événements |
| `m_events_all` | INTEGER | Nombre total d'événements |
| `m_page_loads` | INTEGER | Nombre de pages vues |
| `m_time_spent` | FLOAT | Temps passé (secondes) |
| `m_transactions` | INTEGER | Nombre de transactions |
| `m_transactions_turnover_withtax` | FLOAT | Chiffre d'affaires TTC |
| `m_unique_visitors` | INTEGER | Visiteurs uniques |
| `m_users` | INTEGER | Nombre d'utilisateurs |
| `m_visits` | INTEGER | Nombre de visites |

</details>

### Transaction Source

Détail des origines des transactions, dont les données de campagne et le chiffre d'affaires par produit. Analyser l'attribution des transactions e-commerce par source de trafic. Suivre le chiffre d'affaires, les quantités de produits et les frais de livraison par campagne, paramètres UTM et codes promo.

Table: `transaction_source`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `transaction_id` (clé) | STRING | ID de la transaction |
| `src` (clé) | STRING | Source de trafic |
| `src_campaign` (clé) | STRING | Nom de la campagne source |
| `src_campaign_group` (clé) | STRING | Groupe de campagnes source |
| `src_content` (clé) | STRING | UTM Content |
| `src_term` (clé) | STRING | UTM Term |
| `src_referrer_url` (clé) | STRING | URL référente |
| `transaction_promocode` (clé) | STRING | Code promo de la transaction |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_transactions_prod_bought_qty` | INTEGER | Quantité de produits achetés |
| `m_transactions_turnover_taxfree` | FLOAT | Chiffre d'affaires HT |
| `m_transactions_turnover_withtax` | FLOAT | Chiffre d'affaires TTC |
| `m_transactions_shipping_withtax` | FLOAT | Frais de livraison TTC |

</details>

### Video Engagement

Métriques d'engagement vidéo/audio, dont les lectures, les lectures complètes, la durée de visionnage et les problèmes de qualité de lecture. Analyser l'engagement sur les contenus vidéo/audio. Suivre les lectures, le taux de complétion, le temps de visionnage et les problèmes de qualité de lecture par média.

Table: `video_engagement`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `av_content` (clé) | STRING | Nom du média/contenu |
| `av_content_type` (clé) | STRING | Type de média (video, audio, live) |
| `av_channel` (clé) | STRING | Canal/catégorie du média |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_unique_visitors` | INTEGER | Visiteurs uniques |

</details>

### Visitor Loyalty

Métriques de fidélité des visiteurs : nouveaux visiteurs ou visiteurs récurrents, fréquence et récence des visites. Segmentez l'audience selon son comportement de fidélité : nouveaux visiteurs ou visiteurs récurrents, fréquence et récence des visites.

Table: `visitor_loyalty`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `visitor_new_return` (clé) | STRING | Statut du visiteur : nouveau ou récurrent |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `m_unique_visitors` | INTEGER | Visiteurs uniques |
| `m_visits` | INTEGER | Nombre de visites |
| `m_new_visitors` | INTEGER | Nombre de nouveaux visiteurs |
| `m_returning_visitors` | INTEGER | Nombre de visiteurs connus |

</details>

<!-- End of the pre-built reports -->

## Rapports personnalisés

{% hint style="warning" %}
**Piano Analytics limite à 1 500 000 le nombre de lignes renvoyées par requête.**\
Nous découpons nos requêtes par jour et par compte, mais il est important de comprendre que si une seule requête pour un compte dépasse 1 500 000 lignes, l'API renvoie une erreur.\
La requête échoue alors, et les données ne sont pas insérées dans notre système.

Pour l'éviter, utilisez la fonctionnalité de filtrage afin de réduire le nombre de lignes renvoyées et de rester dans les limites de l'API.
{% endhint %}

{% stepper %}
{% step %}
#### Récupérez les noms de vos champs dans Piano Analytics

Le moyen le plus simple d'identifier les noms de champs attendus par l'API Piano est d'utiliser l'outil **Data Query** directement dans l'interface de Piano Analytics.

* Dans Piano Analytics, ouvrez **Data Query** (en haut à droite, icône à 4 carrés)

<figure><img src="../../.gitbook/assets/image (6).png" alt=""></figure>

* Construisez le rapport que vous souhaitez extraire avec le connecteur QUANTI: en sélectionnant vos dimensions et vos métriques

<figure><img src="../../.gitbook/assets/image (7).png" alt=""></figure>

* Une fois votre rapport configuré, cliquez sur le **bouton copier/coller** en haut à droite, puis sélectionnez **Copy the API body (POST)**<br>

<figure><img src="../../.gitbook/assets/image (4).png" alt=""></figure>

* Une fenêtre s'ouvre avec le corps complet de la requête API. Récupérez :
  * Le contenu de l'objet `columns` → il alimentera le tableau `fields` de votre JSON
  * Le contenu de l'objet `filter` (s'il existe) → il alimentera le champ `filter` de votre JSON

<figure><img src="../../.gitbook/assets/image (10).png" alt=""></figure>
{% endstep %}

{% step %}
#### Configurez la requête du rapport personnalisé

Dans QUANTI:, à l'étape **Create reports**, cliquez sur **Add custom report**. Une fenêtre s'ouvre avec deux étapes : **Query** et **Schema**.

À l'étape **Query** :

* Donnez un nom à votre rapport dans le champ **Query name** : ce nom deviendra le nom de la table dans votre data warehouse

{% hint style="danger" %}
Le nom choisi pour votre rapport personnalisé est celui qui nomme votre table dans le data warehouse.
{% endhint %}

* Renseignez le champ **Query configuration (JSON)** avec la structure suivante :

```json
{
  "fields": [],
  "sort": [],
  "filter": ""
}
```

* **`fields`** _(obligatoire)_ : collez les noms de champs récupérés dans Piano Analytics. Chaque nom de champ doit être une chaîne entre guillemets, séparée des autres par une virgule.\
  Exemple : `"fields": ["src", "page", "m_visits", "m_page_loads"]`
* **`sort`** _(facultatif)_ : liste des champs de tri. Peut rester vide.
* **`filter`** _(facultatif)_ : collez l'expression de filtre copiée depuis le corps de la requête API Piano. Peut rester une chaîne vide si aucun filtre n'est nécessaire.

Une fois votre JSON renseigné, cliquez sur **Next**.
{% endstep %}

{% step %}
#### Associez vos champs (Schema)

La seconde étape de la fenêtre est l'association **Schema**. QUANTI: déduit le type de chaque champ et les affiche dans un tableau.

Pour chaque champ, vous pouvez :

* Ajuster le **Type** (STRING, INTEGER, FLOAT, etc.)
* Cocher **Unique identifiers** pour marquer le champ comme faisant partie de la clé primaire : cela doit inclure tous les champs de dimension de votre rapport, car ils forment ensemble l'identifiant unique de chaque ligne
* Cocher **Metric** pour signaler un champ comme métrique numérique

Une fois tous les champs correctement associés, cliquez sur **Save** pour créer la table du rapport personnalisé.
{% endstep %}
{% endstepper %}

{% hint style="info" %}
**Limites**

* 50 dimensions et métriques au maximum par rapport personnalisé
* Piano Analytics limite à 1 500 000 le nombre de lignes renvoyées par requête : utilisez des filtres pour rester sous cette limite
{% endhint %}
