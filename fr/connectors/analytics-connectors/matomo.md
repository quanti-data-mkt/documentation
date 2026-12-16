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

## Pre-built reports

### Visitor

**visitor\_country** : visites du site, actions des utilisateurs et conversions segmentées par pays du visiteur. Dimensions : date, country. Métriques : visits, users, actions, bounces, conversions, converted\_visits, total\_visit\_length, revenue.

**visitor\_device\_type** : activité du site ventilée par type d'appareil (ordinateur, mobile, tablette). Dimensions : date, device\_type. Métriques : visits, users, actions, bounces, conversions, converted\_visits, total\_visit\_length, revenue.

**visitor\_language** : métriques d'engagement segmentées par langue du navigateur du visiteur. Dimensions : date, language. Métriques : visits, users, actions, bounces, converted\_visits, total\_visit\_length, revenue.

***

### Behaviour

**behaviour\_page** : engagement au niveau de la page (entrées, sorties, pages vues et temps passé par URL). Dimensions : date, page\_title, page\_url. Métriques : pageviews, entrances, entry\_actions, entry\_bounces, exits, total\_time\_spent, visits\_following\_search.

**behaviour\_event** : suivi des événements par catégorie (nombre d'événements, événements uniques et valeur totale/moyenne des événements). Dimensions : date, event\_category. Métriques : events, unique\_events, event\_value\_sum, event\_value\_avg.

***

### Acquisition

**acquisition\_campaign** : métriques des visiteurs regroupées par nom de campagne marketing. Dimensions : date, campaign\_name. Métriques : visits, users, actions, bounces, conversions, converted\_visits, total\_visit\_length, revenue.

**acquisition\_channel\_type** : performance du site agrégée par grand canal marketing (organique, payant, social, direct…). Dimensions : date, channel\_type. Métriques : visits, users, actions, bounces, conversions, converted\_visits, total\_visit\_length, revenue.

**acquisition\_referrer** : visites et conversions par source référente, type et URL. Dimensions : date, referrer, referrer\_type. Métriques : visits, users, actions, bounces, conversions, converted\_visits, total\_visit\_length, revenue.

***

```mermaid
erDiagram
    visitor_country {
        DATE    _quanti_date PK
        STRING  country PK
        DATE    date
        INTEGER visits
        INTEGER users
        INTEGER actions
        INTEGER bounces
        INTEGER conversions
        FLOAT   revenue
        STRING  website_id
    }
    visitor_device_type {
        DATE    _quanti_date PK
        STRING  device_type PK
        DATE    date
        INTEGER visits
        INTEGER users
        INTEGER actions
        INTEGER bounces
        INTEGER conversions
        FLOAT   revenue
        STRING  website_id
    }
    visitor_language {
        DATE    _quanti_date PK
        STRING  language PK
        DATE    date
        INTEGER visits
        INTEGER users
        INTEGER actions
        INTEGER bounces
        FLOAT   revenue
        STRING  website_id
    }
    behaviour_page {
        DATE    _quanti_date PK
        STRING  page_title PK
        STRING  page_url PK
        DATE    date
        INTEGER pageviews
        INTEGER entrances
        INTEGER exits
        INTEGER total_time_spent
        STRING  website_id
    }
    behaviour_event {
        DATE    _quanti_date PK
        STRING  event_category PK
        DATE    date
        INTEGER events
        INTEGER unique_events
        FLOAT   event_value_sum
        FLOAT   event_value_avg
        STRING  website_id
    }
    acquisition_campaign {
        DATE    _quanti_date PK
        STRING  campaign_name PK
        DATE    date
        INTEGER visits
        INTEGER users
        INTEGER conversions
        FLOAT   revenue
        STRING  website_id
    }
    acquisition_channel_type {
        DATE    _quanti_date PK
        STRING  channel_type PK
        DATE    date
        INTEGER visits
        INTEGER users
        INTEGER conversions
        FLOAT   revenue
        STRING  website_id
    }
    acquisition_referrer {
        DATE    _quanti_date PK
        STRING  referrer PK
        STRING  referrer_type PK
        DATE    date
        INTEGER visits
        INTEGER users
        INTEGER conversions
        FLOAT   revenue
        STRING  website_id
    }
```

***

<a href="https://dbdiagram.io/e/689b41c01d75ee360a3d6e88/689b474e1d75ee360a3e98a0" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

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
