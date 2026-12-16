---
description: 'Connectez Axeptio à QUANTI: en suivant notre guide de configuration.'
---

# Axeptio

{% hint style="info" %}
Ce connecteur est actuellement en **bêta**. Il utilise l'[API Axeptio](https://swagger-ui.axeptio.eu/) avec une authentification par clé API (Client ID + Client Secret).
{% endhint %}

***

## Vue d'ensemble

Le connecteur Axeptio récupère les données de gestion du consentement de votre compte Axeptio et les charge dans votre data warehouse. Il couvre tout le cycle de vie du consentement : événements de consentement individuels, configurations des bannières, catalogues de fournisseurs, structure du compte et statistiques quotidiennes.

Les données se répartissent en deux types :

* **Tables de dimensions** (SCD Type 2) : elles conservent les changements apportés au fil du temps aux configurations des bannières, aux projets, aux organisations, aux fournisseurs et aux catalogues, par insertion en append-only.
* **Tables de statistiques et d'événements** : événements de consentement et agrégats quotidiens actualisés en delete-insert sur une fenêtre de rattrapage (lookback window) configurable.

***

## Prérequis

* Un **compte Axeptio** actif
* Un **Client ID** et un **Client Secret** valides (disponibles dans les paramètres de votre compte Axeptio)

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez vos identifiants d'API**

Indiquez votre **Client ID** et votre **Client Secret** Axeptio, puis sélectionnez votre **fuseau horaire** (utilisé pour aligner les horodatages de consentement sur le fuseau horaire de vos rapports).
{% endstep %}

{% step %}
**Sélectionnez vos projets**

Choisissez un ou plusieurs projets Axeptio (sites web ou applications) à synchroniser. Chaque projet sélectionné sera synchronisé indépendamment.
{% endstep %}

{% step %}
**Sélectionnez vos pre-built reports**

Choisissez les pre-built reports à activer. Vous pouvez activer tous les rapports ou sélectionner uniquement ceux qui correspondent à votre cas d'usage. Consultez la section [Pre-built reports](#pre-built-reports) pour une description de chaque table.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez au connecteur un nom unique au sein de votre projet QUANTI:, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

## Pre-built reports

Le connecteur fournit **13 tables prédéfinies** organisées en cinq groupes : événements de consentement, configuration des bannières, structure du compte, catalogue de fournisseurs et statistiques quotidiennes.

### Modèle de données

<a href="https://dbdiagram.io/e/6a9ad2b050ad2c46dc41cbd5/6a9ad2fb5450bea1bef0b272" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

```mermaid
erDiagram
    consents {
        date date PK
        string event_id PK
        string project_id
        string token
        string collection
        string identifier
        boolean accept
        timestamp created_at
        string country
        string origin
        json value
        json preferences
    }
    cookies {
        string cookie_configuration_id PK
        timestamp created_at PK
        string state
        string project_id
        string language
        string name
        string title
        json groups
        json settings
    }
    cookies_steps {
        string cookie_configuration_id PK
        string step_name PK
        string label
        string layout
        boolean has_vendors
        boolean allow_opt_out
        json strings
        json vendors
    }
    projects {
        string project_id PK
        timestamp modified_at PK
        timestamp created_at
        boolean active
        string configuration_name
    }
    organizations {
        string organization_id PK
        timestamp created_at
        string company_name
        string country
        string subscription_status
    }
    organization_users {
        string organization_id PK
        string user_id PK
        string display_name
        string email
        string country
        string preferred_language
    }
    vendors {
        string vendor_id PK
        string project_id PK
        timestamp created_at
        string name
        string title
        string domain
        string type
        string policy_url
    }
    vendor_categories {
        string vendor_category_id PK
        string name
        string parent_category
        json title
        json description
    }
    vendor_solutions {
        string vendor_solution_id PK
        string company_id
        integer iab_id
        boolean consent_exemption
        string name
        json title
        json short_description
        json policy_url
    }
    stats_daily {
        date date PK
        string project_id PK
        integer accept
        integer partial
        integer reject
        integer visitor
        integer new_visitor
    }
    stats_summary {
        date date PK
        string project_id PK
        integer pageview
        integer visitor
        integer suspected_bots
        float consent_rate
        float interaction_rate
        float opt_in_rate
        float quick_bounce_rate
    }
    stats_by_dimension {
        date date PK
        string project_id PK
        string device PK
        integer visitor
        integer accept
        integer partial
        integer reject
        float consent_rate
    }
    stats_by_country {
        date date PK "UTC day"
        string project_id PK
        string country PK "ISO 3166-1 alpha-2"
        string device PK
        string config_version PK
        integer pageview
        integer visitor
        integer suspected_bots
        integer could_interact
        integer widget_display
        integer interaction
        integer consent
        integer partial
        integer reject
        integer bounce
        integer quick_bounce
    }

    projects ||--o{ consents : "project_id"
    projects ||--o{ cookies : "project_id"
    projects ||--o{ vendors : "project_id"
    projects ||--o{ stats_daily : "project_id"
    projects ||--o{ stats_summary : "project_id"
    projects ||--o{ stats_by_dimension : "project_id"
    projects ||--o{ stats_by_country : "project_id"
    cookies ||--o{ cookies_steps : "cookie_configuration_id"
    organizations ||--o{ organization_users : "organization_id"
    vendor_categories ||--o{ vendor_categories : "parent_category"
    vendor_categories }o--o{ vendor_solutions : "category_ids"
```

### Événements de consentement

| Table | Description |
|---|---|
| `consents` | Événements de consentement individuels par projet, une ligne par événement. Contient le choix d'acceptation ou de refus, le jeton du visiteur (pseudonyme), le type de collecte, le domaine d'origine, le pays et les préférences détaillées. Actualisée chaque jour en delete-insert. |

### Configuration des bannières

| Table | Description |
|---|---|
| `cookies` | Configurations du widget de consentement aux cookies par projet, historisées sur `created_at` (SCD Type 2). Suit le nom, l'état (draft/published), la langue, les groupes, les textes et les paramètres d'interface. |
| `cookies_steps` | Étapes du widget de consentement aux cookies, une ligne par étape d'une configuration `cookies` parente. Jointe à `cookies` sur `cookie_configuration_id`. Hérite de la même règle d'insertion en append. |

### Structure du compte

| Table | Description |
|---|---|
| `projects` | Projets Axeptio (sites web ou applications) accessibles au compte connecté, historisés sur `modified_at` pour suivre dans le temps les changements de configuration et d'activation. |
| `organizations` | Organisations (entités de facturation) auxquelles appartient l'utilisateur authentifié, historisées pour suivre dans le temps les changements de statut d'abonnement. |
| `organization_users` | Utilisateurs ayant accès à chaque organisation, historisés. Utile pour l'audit des accès et la gouvernance. |

### Catalogue de fournisseurs

| Table | Description |
|---|---|
| `vendors` | Fournisseurs personnalisés (traceurs tiers) déclarés manuellement par projet, historisés pour conserver tout l'historique des modifications. Distincts du catalogue global Axeptio. |
| `vendor_categories` | Catalogue global des catégories de fournisseurs servant à classer les solutions des fournisseurs. Hiérarchique via `parent_category`. Historisé. |
| `vendor_solutions` | Catalogue global des solutions de fournisseurs référencées par Axeptio, avec l'identifiant de l'IAB Global Vendor List, l'indicateur d'exemption de consentement et les descriptions multilingues. Historisé. |

### Statistiques quotidiennes

Les tables de statistiques fournissent des **métriques quotidiennes par projet**, actualisées en delete-insert sur la fenêtre de rattrapage.

| Table | Description |
|---|---|
| `stats_daily` | Volume quotidien de consentements : acceptations, consentements partiels, refus et visiteurs uniques (robots exclus). |
| `stats_summary` | Indicateurs quotidiens de consentement : taux de consentement, taux d'opt-in, taux d'interaction, taux de rebond rapide, avec la répartition mobile/ordinateur. Expose aussi `suspected_bots` (déjà comptés dans `visitor`). |
| `stats_by_dimension` | Statistiques quotidiennes de consentement ventilées par type d'appareil (desktop, mobile, tablet, smarttv…). La somme des appareils dépasse légèrement le total quotidien pour les visiteurs vus sur plusieurs appareils. |
| `stats_by_country` | Statistiques quotidiennes de consentement par **pays**, appareil et configuration de bannière, avec l'entonnoir complet de la bannière : pages vues, visiteurs, affichages de la bannière, visiteurs qui pouvaient interagir, interactions, choix de consentement (complet, partiel, refus) et rebonds. Les jours sont en **UTC**. |

{% hint style="warning" %}
**Les décomptes de visiteurs diffèrent d'une table de statistiques à l'autre.** `stats_daily.visitor` **exclut** les robots présumés ; `stats_summary.visitor`, `stats_by_dimension.visitor` et `stats_by_country.visitor` les **incluent**. Utilisez `visitor - suspected_bots` pour obtenir le chiffre hors robots à partir de `stats_summary` ou de `stats_by_country`.
{% endhint %}

{% hint style="warning" %}
**Les visiteurs uniques ne s'additionnent pas d'un jour à l'autre.** Axeptio compte les visiteurs uniques sur la journée demandée. En additionnant plusieurs jours, un visiteur qui revient est compté une fois par jour : un total hebdomadaire ou mensuel est donc supérieur aux visiteurs uniques affichés par Axeptio pour la même période. Cela vaut pour toutes les tables de statistiques. L'écart reste faible sur de courtes périodes ; pour les visiteurs uniques sur une période entière, reportez-vous au tableau de bord Axeptio.
{% endhint %}

#### stats\_by\_country

**Dimensions**

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour sur lequel les statistiques sont agrégées, en **UTC** |
| `project_id` | STRING | Identifiant du projet Axeptio |
| `country` | STRING | Pays du visiteur, code ISO 3166-1 alpha-2 |
| `device` | STRING | Segment d'appareil (desktop, mobile, tablet) |
| `config_version` | STRING | Identifiant de la configuration de cookies servie au visiteur |

**Métriques**

| Colonne | Type | Description |
|---|---|---|
| `pageview` | INTEGER | Pages vues |
| `visitor` | INTEGER | Visiteurs uniques au sein de la ligne (pays, appareil et configuration de bannière), robots présumés inclus |
| `suspected_bots` | INTEGER | Visiteurs signalés comme robots par Axeptio, déjà comptés dans `visitor` |
| `could_interact` | INTEGER | Visiteurs qui pouvaient interagir avec la bannière de consentement |
| `widget_display` | INTEGER | Affichages de la bannière de consentement |
| `interaction` | INTEGER | Interactions avec la bannière (quel que soit le choix effectué) |
| `consent` | INTEGER | Acceptations complètes du consentement, même mesure que `accept` dans les autres tables de statistiques |
| `partial` | INTEGER | Consentements partiels |
| `reject` | INTEGER | Refus de consentement |
| `bounce` | INTEGER | Visiteurs partis sans interagir avec la bannière |
| `quick_bounce` | INTEGER | Visiteurs partis rapidement sans interagir avec la bannière |

{% hint style="info" %}
**Bon à savoir sur `stats_by_country`**

* **Jours en UTC.** Cette table provient de l'API de statistiques headless d'Axeptio, qui n'a pas de réglage de fuseau horaire. Les autres tables de statistiques suivent le fuseau horaire choisi à la configuration : les totaux quotidiens peuvent donc différer légèrement entre elles.
* **`consent`, et non `accept`.** Les acceptations complètes s'appellent ici `consent` ; c'est la même mesure que `accept` dans `stats_daily` et `stats_by_dimension`.
* **Additionner les lignes surestime légèrement les colonnes de visiteurs.** `visitor`, `suspected_bots`, `could_interact` et `bounce` ne sont dédupliqués qu'à l'intérieur de chaque ligne : un visiteur vu dans deux lignes le même jour (deux pays, appareils ou configurations de bannière) compte dans les deux. Les colonnes d'événements (`pageview`, `widget_display`, `interaction`, `consent`, `partial`, `reject`) donnent, une fois additionnées, les mêmes totaux quotidiens que la synthèse d'Axeptio.
* **Visiteurs uniques quotidiens.** Pour le nombre de visiteurs uniques par jour, utilisez `stats_summary.visitor`, qui est dédupliqué sur la journée entière. Utilisez `stats_by_country` pour les ventilations par pays, appareil ou configuration de bannière.
{% endhint %}

#### Calculer les taux de consentement

`stats_by_country` ne stocke que des décomptes. Les taux ne sont pas additifs : additionnez les décomptes sur le périmètre voulu (jour, période, pays, appareil…), puis divisez. Axeptio calcule ses taux comme suit :

| Taux | Formule |
|---|---|
| Taux d'interaction | `interaction / could_interact` |
| Taux de consentement | `(consent + partial) / interaction` |
| Taux d'opt-in | `(consent + partial) / could_interact` |
| Taux de rebond | `bounce / visitor` |
| Taux de rebond rapide | `quick_bounce / visitor` |

Le taux de consentement n'utilise que des colonnes d'événements : il correspond donc exactement à celui d'Axeptio. Les taux qui divisent par une colonne de visiteurs (taux d'interaction, taux d'opt-in, taux de rebond, taux de rebond rapide) peuvent différer légèrement lorsqu'ils sont calculés sur des lignes additionnées, pour les raisons indiquées ci-dessus.

***

<a href="https://dbdiagram.io/e/6a9ad2b050ad2c46dc41cbd5/6a9ad2fb5450bea1bef0b272" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Planification

| Paramètre | Options |
|---|---|
| **Fréquence** | Quotidienne (recommandée) ou hebdomadaire |
| **Fenêtre de rattrapage** | 1, 3, 5, 7, 14, 30 ou 90 jours (par défaut : 5) |
| **Chargement de l'historique** | Jusqu'à 365 jours (options rapides de 1, 3 ou 6 mois) |

{% hint style="info" %}
Les tables de statistiques et d'événements (`consents`, `stats_daily`, `stats_summary`, `stats_by_dimension`, `stats_by_country`) utilisent une stratégie **delete-insert** sur la fenêtre de rattrapage. Les tables de dimensions (`cookies`, `projects`, `organizations`, etc.) utilisent une insertion en **append-only** : une nouvelle ligne est ajoutée chaque fois que l'enregistrement change.
{% endhint %}

***

## Dépannage

<details>

<summary>Erreur d'authentification à la première connexion</summary>

Vérifiez que votre **Client ID** et votre **Client Secret** ont été copiés correctement depuis les paramètres de votre compte Axeptio. Les identifiants sont sensibles à la casse. Si l'erreur persiste, régénérez vos identifiants d'API dans Axeptio et mettez à jour le connecteur depuis son onglet **Settings**.

</details>

<details>

<summary>La table consents est vide après la première exécution</summary>

La table `consents` exige une date `start` et une date `end` côté API. Lors de la première exécution, QUANTI: utilise la fenêtre de rattrapage configurée. Si votre compte n'a aucun événement de consentement dans cette fenêtre, la table sera vide. Allongez la fenêtre de rattrapage ou déclenchez un chargement de l'historique pour récupérer des données plus anciennes.

</details>

<details>

<summary>Les tables organization_users ou organizations sont vides</summary>

Ces tables dépendent de l'utilisateur et ne sont alimentées que si le compte authentifié appartient à au moins une organisation. Si vous vous êtes connecté avec un compte personnel (hors organisation), ces tables resteront vides.

</details>

<details>

<summary>stats_by_country est vide</summary>

Lorsque Axeptio refuse l'accès à ses statistiques pour un projet, QUANTI: consigne un avertissement et laisse la table vide pour ce projet ; les autres tables continuent de se synchroniser. Vérifiez auprès d'Axeptio que l'option de statistiques est activée dans votre offre pour ce projet.

</details>

<details>

<summary>Les statistiques présentent un écart avec le tableau de bord Axeptio</summary>

Axeptio applique des corrections d'attribution tardives sur une courte fenêtre. Utilisez une fenêtre de rattrapage d'au moins 5 jours. Notez aussi que `stats_daily.visitor` exclut les robots alors que `stats_summary.visitor` les inclut : assurez-vous de comparer des chiffres comparables. `stats_by_country` est découpée en jours UTC : ses totaux quotidiens peuvent donc différer de ceux des autres tables de statistiques si votre connecteur utilise un autre fuseau horaire.

</details>

<details>

<summary>Les totaux de visiteurs sont supérieurs à ceux du tableau de bord Axeptio</summary>

Deux effets se cumulent, et tous deux ne concernent que les colonnes de visiteurs (`visitor`, `suspected_bots`, `could_interact`, `bounce`) :

* **Au sein d'une journée**, additionner les lignes de `stats_by_country` compte un visiteur une fois par pays, appareil et configuration de bannière où il a été vu. Utilisez `stats_summary.visitor` pour les visiteurs uniques quotidiens.
* **Sur plusieurs jours**, additionner les lignes quotidiennes compte un visiteur qui revient une fois par jour. Le connecteur stocke des chiffres quotidiens : les visiteurs uniques sur une période entière ne peuvent donc pas être reconstitués à partir d'eux.

Les décomptes d'événements (pages vues, affichages de la bannière, interactions, consentements, refus) ne sont pas concernés et correspondent au tableau de bord Axeptio.

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://docs.quanti.io

</details>
