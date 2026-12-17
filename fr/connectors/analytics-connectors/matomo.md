---
description: 'Connectez votre connecteur Matomo à QUANTI: en suivant notre guide de configuration.'
---

# Matomo

<a href="https://dbdiagram.io/e/689b41c01d75ee360a3d6e88/689b474e1d75ee360a3e98a0" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Matomo à QUANTI:, vous avez besoin d'un compte [Matomo](https://fr.matomo.org/login/).

***

## Instructions de configuration

### Trouver votre Auth token

1. Accédez aux paramètres Matomo Settings Cog Icon > Personal > Security.
2.  En bas de la page, cliquez sur Create new token.<br>

    <figure><img src="../../.gitbook/assets/image (2) (1) (1).png" alt=""><figcaption></figcaption></figure>
3. Confirmez le mot de passe de votre compte.
4. Saisissez l'objet de ce jeton.
5. Choisissez si le jeton doit être valable uniquement pour les requêtes sécurisées (Matomo 5 et versions ultérieures).
6. Cliquez sur Create new token.

### Configuration du connecteur

1. Authentication
   1. Saisissez l'Auth token récupéré à l'étape précédente.
   2. Saisissez l'URL Matomo qui vous permet d'accéder à vos rapports. Elle doit être de la forme : https://data.yourwebsite.com.
2. Connector information
   1. Connector Name : nommez votre connecteur. Ce nom doit être unique.
   2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas déjà exister, car il sera créé et les données y seront envoyées.
3. Select your Advertiser Id : choisissez votre Advertiser ID.
4. Sélectionnez les pre-built reports que vous souhaitez synchroniser, et/ou créez vos propres rapports personnalisés. Pour vous aider à configurer des rapports personnalisés, reportez-vous au chapitre **Rapports personnalisés** ci-dessous.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 8 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Acquisition Campaign

Capture les métriques visiteurs regroupées par nom de campagne marketing.

Table: `acquisition_campaign`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `campaign_name` (clé) | STRING | Nom de la campagne marketing |
| `website_id` | STRING | Identifiant du site Matomo |
| `website_name` | STRING | Nom du site Matomo |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `visits` | INTEGER | Nombre de visites |
| `users` | INTEGER | Nombre de visiteurs uniques |
| `actions` | INTEGER | Nombre d'actions effectuées au cours des visites |
| `bounces` | INTEGER | Nombre de visites avec une seule action (rebonds) |
| `conversions` | INTEGER | Nombre de conversions |
| `converted_visits` | INTEGER | Nombre de visites ayant abouti à au moins une conversion |
| `max_actions` | INTEGER | Nombre maximal d'actions au cours d'une seule visite |
| `total_visit_length` | INTEGER | Durée totale de toutes les visites en secondes |
| `revenue` | FLOAT | Chiffre d'affaires total généré |

</details>

### Acquisition Channel Type

Agrège la performance du site web par grand type de canal marketing.

Table: `acquisition_channel_type`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `channel_type` (clé) | STRING | Type de canal marketing de haut niveau (par ex. Direct, Search, Social) |
| `website_id` | STRING | Identifiant du site Matomo |
| `website_name` | STRING | Nom du site Matomo |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `visits` | INTEGER | Nombre de visites |
| `users` | INTEGER | Nombre de visiteurs uniques |
| `actions` | INTEGER | Nombre d'actions effectuées au cours des visites |
| `bounces` | INTEGER | Nombre de visites avec une seule action (rebonds) |
| `conversions` | INTEGER | Nombre de conversions |
| `converted_visits` | INTEGER | Nombre de visites ayant abouti à au moins une conversion |
| `max_actions` | INTEGER | Nombre maximal d'actions au cours d'une seule visite |
| `total_visit_length` | INTEGER | Durée totale de toutes les visites en secondes |
| `revenue` | FLOAT | Chiffre d'affaires total généré |

</details>

### Acquisition Referrer

Enregistre les visites et les conversions par source référente, type et URL.

Table: `acquisition_referrer`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `referrer` (clé) | STRING | Nom de la source référente |
| `referrer_type` (clé) | STRING | Type de source référente (par exemple search, social, direct) |
| `referrer_url` | STRING | URL complète de la source référente |
| `website_id` | STRING | Identifiant du site Matomo |
| `website_name` | STRING | Nom du site Matomo |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `visits` | INTEGER | Nombre de visites |
| `users` | INTEGER | Nombre de visiteurs uniques |
| `actions` | INTEGER | Nombre d'actions effectuées au cours des visites |
| `bounces` | INTEGER | Nombre de visites avec une seule action (rebonds) |
| `conversions` | INTEGER | Nombre de conversions |
| `converted_visits` | INTEGER | Nombre de visites ayant abouti à au moins une conversion |
| `max_actions` | INTEGER | Nombre maximal d'actions au cours d'une seule visite |
| `total_visit_length` | INTEGER | Durée totale de toutes les visites en secondes |
| `revenue` | FLOAT | Chiffre d'affaires total généré |

</details>

### Behaviour Event

Suit les catégories d'événements avec le nombre d'événements, les événements uniques et la valeur des événements.

Table: `behaviour_event`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `event_category` (clé) | STRING | Libellé de la catégorie de l'événement |
| `website_id` | STRING | Identifiant du site Matomo |
| `website_name` | STRING | Nom du site Matomo |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `events` | INTEGER | Nombre total d'événements |
| `unique_events` | INTEGER | Nombre d'événements uniques |
| `event_value_sum` | FLOAT | Somme des valeurs des événements |
| `event_value_avg` | FLOAT | Valeur moyenne de l'événement |

</details>

### Behaviour Page

Suit le comportement au niveau des pages : entrées, sorties, pages vues et temps passé.

Table: `behaviour_page`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `page_title` (clé) | STRING | Titre de la page |
| `page_url` (clé) | STRING | URL de la page |
| `website_id` | STRING | Identifiant du site Matomo |
| `website_name` | STRING | Nom du site Matomo |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `pageviews` | INTEGER | Nombre de vues de la page |
| `entrances` | INTEGER | Nombre de visites ayant commencé sur cette page |
| `entry_actions` | INTEGER | Nombre d'actions au cours des visites ayant commencé sur cette page |
| `entry_bounces` | INTEGER | Nombre de rebonds des visites ayant commencé sur cette page |
| `entry_visit_length` | INTEGER | Durée totale en secondes des visites ayant commencé sur cette page |
| `exits` | INTEGER | Nombre de visites terminées sur cette page |
| `total_time_spent` | INTEGER | Temps total passé sur cette page sur l'ensemble des vues, en secondes |
| `visits_following_search` | INTEGER | Nombre de visites de cette page faisant suite à une recherche interne |

</details>

### Visitor Country

Suit les visites du site, les actions des utilisateurs et les conversions, ventilées par pays du visiteur.

Table: `visitor_country`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `country` (clé) | STRING | Pays du visiteur |
| `website_id` | STRING | Identifiant du site Matomo |
| `website_name` | STRING | Nom du site Matomo |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `visits` | INTEGER | Nombre de visites |
| `users` | INTEGER | Nombre de visiteurs uniques |
| `actions` | INTEGER | Nombre d'actions effectuées au cours des visites |
| `bounces` | INTEGER | Nombre de visites avec une seule action (rebonds) |
| `conversions` | INTEGER | Nombre de conversions |
| `converted_visits` | INTEGER | Nombre de visites ayant abouti à au moins une conversion |
| `max_actions` | INTEGER | Nombre maximal d'actions au cours d'une seule visite |
| `total_visit_length` | INTEGER | Durée totale de toutes les visites en secondes |
| `revenue` | FLOAT | Chiffre d'affaires total généré |

</details>

### Visitor Device Type

Mesure l'activité du site web par type d'appareil utilisé (par ex. ordinateur, mobile, tablette).

Table: `visitor_device_type`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `device_type` (clé) | STRING | Type d'appareil utilisé par le visiteur (par exemple desktop, mobile, tablet) |
| `website_id` | STRING | Identifiant du site Matomo |
| `website_name` | STRING | Nom du site Matomo |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `visits` | INTEGER | Nombre de visites |
| `users` | INTEGER | Nombre de visiteurs uniques |
| `actions` | INTEGER | Nombre d'actions effectuées au cours des visites |
| `bounces` | INTEGER | Nombre de visites avec une seule action (rebonds) |
| `conversions` | INTEGER | Nombre de conversions |
| `converted_visits` | INTEGER | Nombre de visites ayant abouti à au moins une conversion |
| `max_actions` | INTEGER | Nombre maximal d'actions au cours d'une seule visite |
| `total_visit_length` | INTEGER | Durée totale de toutes les visites en secondes |
| `revenue` | FLOAT | Chiffre d'affaires total généré |

</details>

### Visitor Language

Enregistre les métriques d'engagement du site selon la langue préférée du visiteur.

Table: `visitor_language`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `language` (clé) | STRING | Langue préférée du visiteur |
| `website_id` | STRING | Identifiant du site Matomo |
| `website_name` | STRING | Nom du site Matomo |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `visits` | INTEGER | Nombre de visites |
| `users` | INTEGER | Nombre de visiteurs uniques |
| `actions` | INTEGER | Nombre d'actions effectuées au cours des visites |
| `bounces` | INTEGER | Nombre de visites avec une seule action (rebonds) |
| `converted_visits` | INTEGER | Nombre de visites ayant abouti à au moins une conversion |
| `max_actions` | INTEGER | Nombre maximal d'actions au cours d'une seule visite |
| `total_visit_length` | INTEGER | Durée totale de toutes les visites en secondes |
| `revenue` | FLOAT | Chiffre d'affaires total généré |

</details>

<!-- End of the pre-built reports -->

## Rapports personnalisés

Les rapports personnalisés Matomo vous permettent d'interroger n'importe quel point d'entrée (endpoint) de la [Matomo Reporting API](https://developer.matomo.org/api-reference/reporting-api) et d'en récupérer le résultat directement dans votre data warehouse.

#### Trouver les méthodes et les champs disponibles

Chaque rapport personnalisé est construit autour d'une **méthode de l'API Matomo** (par exemple `VisitsSummary.get`, `Events.getCategory`). La méthode détermine les champs renvoyés.

La référence de toutes les méthodes disponibles et de leurs champs est la documentation officielle de la Matomo Reporting API :
👉 [developer.matomo.org/api-reference/reporting-api](https://developer.matomo.org/api-reference/reporting-api)

{% hint style="info" %}
**Utilisez un assistant IA pour accélérer la configuration.** Plutôt que de parcourir à la main toute la référence de l'API, décrivez à un assistant IA (Claude, ChatGPT…) le rapport que vous voulez reproduire, tel que vous le voyez dans l'interface Matomo. Par exemple :

> *« Je veux créer un rapport personnalisé Matomo qui affiche les catégories d'événements avec le nombre d'événements et leur valeur totale. Quelle méthode d'API et quels champs dois-je utiliser dans le format JSON de QUANTI: `{ "report": "", "flat": "1", "fields": "" }` ? »*

L'IA identifiera pour vous la bonne valeur de `report` et la chaîne `fields` exacte.
{% endhint %}

#### Configurer le rapport personnalisé

Dans QUANTI:, à l'étape **Select pre-built reports**, cliquez sur **Add custom report**. Renseignez le JSON suivant :

```json
{
  "report": "",
  "flat": "1",
  "fields": ""
}
```

* **`report`** *(obligatoire)* : le nom de la méthode de l'API Matomo (par exemple `"VisitsSummary.get"`, `"Events.getCategory"`)
* **`flat`** : indiquez `"1"` pour aplatir les structures JSON imbriquées, ce qui est recommandé pour la plupart des rapports
* **`fields`** *(facultatif)* : liste des noms de champs à récupérer, séparés par des virgules. Si elle est omise, tous les champs renvoyés par la méthode sont ingérés, ce qui est utile lors d'une première exécution pour découvrir ce qui arrive dans BigQuery


#### Exemples de rapports courants

| Rapport | Valeur de `report` | Principaux `fields` |
|---|---|---|
| Synthèse des visites | `VisitsSummary.get` | `nb_visits,nb_uniq_visitors,nb_actions,bounce_rate,avg_time_on_site` |
| Catégories d'événements | `Events.getCategory` | `label,nb_events,sum_event_value,avg_event_value` |
| Campagnes | `Referrers.getCampaigns` | `label,nb_visits,nb_actions,bounce_rate,revenue` |
| Types de canaux | `Referrers.getReferrerType` | `label,nb_visits,nb_actions,avg_time_on_site,bounce_rate` |

#### Mapper vos champs (Schema)

Une fois la requête configurée, l'étape **Schema** vous permet de définir la façon dont les champs sont stockés dans votre data warehouse :

* Définissez le **type de champ** (STRING, INTEGER, FLOAT, DATE…) de chaque champ
* Cochez **Unique identifiers** pour indiquer que des champs de dimension font partie de la clé primaire (par exemple `date`, `label`, `website_id`) : ensemble, ils forment l'identifiant unique de chaque ligne

Une fois tous les champs mappés, cliquez sur **Save** pour créer la table du rapport personnalisé.
