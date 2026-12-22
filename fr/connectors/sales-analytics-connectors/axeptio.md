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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 12 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="warning" %}
**Les décomptes de visiteurs diffèrent d'une table de statistiques à l'autre.** `stats_daily.visitor` **exclut** les robots présumés ; `stats_summary.visitor`, `stats_by_dimension.visitor` et `stats_by_country.visitor` les **incluent**. Utilisez `visitor - suspected_bots` pour obtenir le chiffre hors robots à partir de `stats_summary` ou de `stats_by_country`.
{% endhint %}

{% hint style="warning" %}
**Les visiteurs uniques ne s'additionnent pas d'un jour à l'autre.** Axeptio compte les visiteurs uniques sur la journée demandée. En additionnant plusieurs jours, un visiteur qui revient est compté une fois par jour : un total hebdomadaire ou mensuel est donc supérieur aux visiteurs uniques affichés par Axeptio pour la même période. Cela vaut pour toutes les tables de statistiques. L'écart reste faible sur de courtes périodes ; pour les visiteurs uniques sur une période entière, reportez-vous au tableau de bord Axeptio.
{% endhint %}

{% hint style="info" %}
**Bon à savoir sur `stats_by_country`**

* **Jours en UTC.** Cette table provient de l'API de statistiques headless d'Axeptio, qui n'a pas de réglage de fuseau horaire. Les autres tables de statistiques suivent le fuseau horaire choisi à la configuration : les totaux quotidiens peuvent donc différer légèrement entre elles.
* **`consent`, et non `accept`.** Les acceptations complètes s'appellent ici `consent` ; c'est la même mesure que `accept` dans `stats_daily` et `stats_by_dimension`.
* **Additionner les lignes surestime légèrement les colonnes de visiteurs.** `visitor`, `suspected_bots`, `could_interact` et `bounce` ne sont dédupliqués qu'à l'intérieur de chaque ligne : un visiteur vu dans deux lignes le même jour (deux pays, appareils ou configurations de bannière) compte dans les deux. Les colonnes d'événements (`pageview`, `widget_display`, `interaction`, `consent`, `partial`, `reject`) donnent, une fois additionnées, les mêmes totaux quotidiens que la synthèse d'Axeptio.
* **Visiteurs uniques quotidiens.** Pour le nombre de visiteurs uniques par jour, utilisez `stats_summary.visitor`, qui est dédupliqué sur la journée entière. Utilisez `stats_by_country` pour les ventilations par pays, appareil ou configuration de bannière.
{% endhint %}

## Tables de dimensions

### Cookies

Configurations du widget de consentement aux cookies par projet (contenu lu dans states.<state>.data). Historisées sur created_at. Étapes éclatées dans la table enfant cookies_steps. Historique de conformité des configurations de bannière de cookies publiées et de leurs étapes.

Table: `cookies`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `cookie_configuration_id` (clé) | STRING | ID unique de la configuration des cookies |
| `created_at` (clé) | TIMESTAMP | [Clé d'historisation] Date de création de cette version de la configuration |
| `created_by` | STRING | Auteur de cette version de configuration |
| `state` | STRING | Clé de l'état actif (draft, published, default...) |
| `project_id` | STRING | ID du projet Axeptio |
| `language` | STRING | Langue par défaut |
| `about_us_id` | STRING | ID du document « à propos » associé |
| `name` | STRING | Nom interne |
| `title` | STRING | Titre d'affichage |
| `groups` | JSON | Identifiants des groupes (JSON) |
| `strings` | JSON | Chaînes d'interface libres (JSON) |
| `a11y_strings` | JSON | Textes d'accessibilité (JSON) |
| `settings` | JSON | Objet de paramètres (JSON) |
| `ui_settings` | JSON | Objet des paramètres d'interface (JSON) |
| `version` | JSON | Métadonnées de version (JSON) |
| `states` | JSON | Objet brut des états (JSON) |
| `steps` | SUBRECORDS | Étapes du widget (éclatées dans cookies_steps) |

</details>

### Organization Users

Utilisateurs ayant accès à une organisation donnée. Parcouru par organisation ; périmètre utilisateur (vide sans organisation). Historisé. Audit des accès et de la gouvernance des organisations.

Table: `organization_users`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `organization_id` (clé) | STRING | ID de l'organisation parente |
| `user_id` (clé) | STRING | Identifiant unique de l'utilisateur |
| `display_name` (clé) | STRING | Nom d'affichage de l'utilisateur |
| `email` (clé) | STRING | Adresse e-mail de l'utilisateur |
| `country` (clé) | STRING | Pays déclaré par l'utilisateur |
| `preferred_language` (clé) | STRING | Langue préférée de l'utilisateur |
| `preferred_locale` (clé) | STRING | Locale préférée de l'utilisateur |

</details>

### Organizations

Organisations (entités de facturation/de compte) auxquelles appartient l'utilisateur authentifié. Propre à l'utilisateur : vide s'il n'a pas d'organisation. Historisé. Suivre dans le temps les organisations rattachées au compte et leur abonnement.

Table: `organizations`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `organization_id` (clé) | STRING | Identifiant unique de l'organisation |
| `created_at` | TIMESTAMP | Date de création de l'organisation |
| `created_by` | STRING | ID de l'utilisateur qui a créé l'organisation (champ API : createBy, sans d) |
| `company_name` (clé) | STRING | Raison sociale de l'entreprise |
| `country` (clé) | STRING | Pays de l'organisation |
| `subscription_status` (clé) | STRING | Statut de l'abonnement (par ex. incomplete, active) |
| `subscription_start_date` (clé) | STRING | Date de début de l'abonnement |
| `subscription_items` | JSON | Lignes de l'abonnement (JSON) |

</details>

### Projects

Projets Axeptio (sites web/applications) accessibles au compte authentifié ; historisés sur modified_at pour suivre les changements de configuration/statut dans le temps. Suivre dans le temps les projets du compte et leur état d'activation.

Table: `projects`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `project_id` (clé) | STRING | Identifiant unique du projet Axeptio |
| `modified_at` (clé) | TIMESTAMP | [Clé d'historisation] Date de dernière modification du projet |
| `created_at` | TIMESTAMP | Date de création du projet |
| `active` | BOOLEAN | Indique si le projet est actuellement actif |
| `configuration_name` | STRING | Nom défini dans la configuration du projet |
| `configuration_documents` | JSON | Documents de configuration (tableau JSON) |
| `configuration_processing_activities` | JSON | Activités de traitement de la configuration (tableau JSON) |

</details>

### Vendor Categories

Catalogue global des catégories de fournisseurs servant à classer les solutions de fournisseurs (hiérarchique via parent_category). Catalogue de référence des catégories de fournisseurs ; historisé pour suivre les évolutions du catalogue dans le temps.

Table: `vendor_categories`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `vendor_category_id` (clé) | STRING | Identifiant unique de la catégorie de fournisseur |
| `created_at` | TIMESTAMP | Date de création de la catégorie |
| `created_by` | STRING | ID de l'utilisateur qui a créé la catégorie |
| `name` (clé) | STRING | Nom technique interne de la catégorie |
| `parent_category` (clé) | STRING | ID de la catégorie parente, si hiérarchique |
| `title` (clé) | JSON | Titre multilingue (JSON {__lang:{...}}) |
| `description` (clé) | JSON | Description multilingue (JSON {__lang:{...}}) |
| `short_description` (clé) | JSON | Description courte multilingue (JSON {__lang:{...}}) |
| `banner` | JSON | Référence de l'asset bannière (JSON) |
| `functional_icon` | JSON | Référence de l'asset d'icône fonctionnelle (JSON) |
| `illustrated_icon` | JSON | Référence de l'asset d'icône illustrée (JSON) |

</details>

### Vendor Solutions

Catalogue global des solutions de fournisseurs référencées par Axeptio (référentiel de traceurs indépendant des projets, avec ID IAB, catégories et exemption de consentement). Catalogue de référence des solutions des fournisseurs pour enrichir les données de consentement et de cookies ; historisé pour suivre les évolutions du catalogue dans le temps.

Table: `vendor_solutions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `vendor_solution_id` (clé) | STRING | Identifiant unique de la solution du fournisseur |
| `created_at` | TIMESTAMP | Date de création de l'entrée de la solution du fournisseur |
| `created_by` | STRING | ID de l'utilisateur qui a créé l'écriture |
| `creator_display_name` | STRING | Nom d'affichage du créateur |
| `creator_email` | STRING | E-mail du créateur |
| `creator_id` | STRING | Identifiant du créateur (lu dans creator._id). Vide pour l'instant : l'API Axeptio ne le renvoie pas. Utilisez plutôt created_by. |
| `categories` | JSON | Noms des catégories (tableau JSON) |
| `category_ids` | JSON | ID des catégories (tableau JSON) |
| `company_id` (clé) | STRING | ID de l'entreprise derrière le fournisseur |
| `consent_exemption` (clé) | BOOLEAN | Indique si le fournisseur est exempté des exigences de consentement |
| `iab_id` (clé) | INTEGER | ID IAB Global Vendor List, le cas échéant (0 = non applicable) |
| `logo` | JSON | Référence de l'asset du logo (JSON) |
| `name` (clé) | STRING | Nom technique interne de la solution du fournisseur |
| `title` (clé) | JSON | Titre multilingue (JSON {__lang:{...}}) |
| `long_description` (clé) | JSON | Description longue multilingue (JSON {__lang:{...}}) |
| `short_description` (clé) | JSON | Description courte multilingue (JSON {__lang:{...}}) |
| `policy_url` (clé) | JSON | URL multilingue de la politique de confidentialité (JSON {__lang:{...}}) |
| `website` (clé) | JSON | URL multilingue du site web (JSON {__lang:{...}}) |
| `enabled` | BOOLEAN | Indique si la solution du fournisseur est activée dans le catalogue |

</details>

### Vendors

Fournisseurs personnalisés (traceurs tiers) déclarés manuellement par projet (distincts du catalogue global Axeptio). Suivre les fournisseurs personnalisés déclarés par projet ; historisé pour conserver l'historique des modifications.

Table: `vendors`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `vendor_id` (clé) | STRING | Identifiant unique du fournisseur personnalisé |
| `project_id` (clé) | STRING | ID du projet auquel appartient ce fournisseur personnalisé |
| `created_at` | TIMESTAMP | Date de création de la déclaration du fournisseur |
| `created_by` | STRING | ID de l'utilisateur qui a créé le fournisseur |
| `creator_display_name` | STRING | Nom d'affichage du créateur |
| `creator_email` | STRING | E-mail du créateur |
| `creator_id` | STRING | Identifiant du créateur (lu dans creator._id). Vide pour l'instant : l'API Axeptio ne le renvoie pas. Utilisez plutôt created_by. |
| `name` (clé) | STRING | Nom technique interne du fournisseur |
| `title` (clé) | STRING | Titre d'affichage du fournisseur |
| `domain` (clé) | STRING | Domaine associé aux cookies du fournisseur |
| `type` (clé) | STRING | Type de fournisseur |
| `policy_url` (clé) | STRING | URL de la politique de confidentialité du fournisseur |
| `short_description` (clé) | STRING | Description courte du fournisseur |
| `long_description` (clé) | STRING | Description longue du fournisseur |

</details>

## Tables de faits

### Consents

Événements de consentement individuels par projet (journal d'événements à plat). start/end obligatoires sur l'API ; une ligne par événement. IP et en-têtes techniques exclus pour le RGPD (seuls le pays et l'origine sont conservés). Registre des preuves de consentement : qui a accepté/refusé quoi et quand, par projet.

Table: `consents`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour de l'événement |
| `event_id` (clé) | STRING | ID unique de l'événement (_id) |
| `project_id` | STRING | ID du projet Axeptio |
| `token` | STRING | Jeton du visiteur (ID pseudonyme du visiteur) |
| `collection` | STRING | Service/collection (cookies, contractsV2...) |
| `identifier` | STRING | Identifiant de la configuration active lors de l'événement |
| `accept` | BOOLEAN | Indique si le visiteur a accepté lors de cet événement |
| `created_at` | TIMESTAMP | Horodatage de l'événement |
| `country` | STRING | Pays du visiteur (cf-ipcountry), non identifiant |
| `origin` | STRING | Origine (site/domaine) du consentement |
| `value` | JSON | Valeur brute (JSON) |
| `preferences` | JSON | État détaillé du consentement : config + table des fournisseurs (JSON) |

</details>

### Stats By Country

Statistiques quotidiennes de consentement par pays, appareil et configuration de bannière, issues de l'API headless stats d'Axeptio (jours UTC). Comparer les choix de consentement et le tunnel de la bannière selon les pays, les appareils et les configurations de bannière.

Table: `stats_by_country`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour sur lequel les statistiques sont agrégées, en UTC. L'API headless n'a pas de réglage de fuseau horaire, contrairement aux autres tables stats_* qui suivent le fuseau horaire du connecteur : les totaux quotidiens peuvent donc légèrement différer. |
| `project_id` (clé) | STRING | ID du projet Axeptio (issu du contexte de la requête) |
| `country` (clé) | STRING | Pays du visiteur, code ISO 3166-1 alpha-2 |
| `device` (clé) | STRING | Segment d'appareil (desktop, mobile, tablet) |
| `config_version` (clé) | STRING | ID de la configuration de cookies présentée au visiteur |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `pageview` | INTEGER | Pages vues |
| `visitor` | INTEGER | Visiteurs uniques pour cette ligne, bots présumés INCLUS (même base que stats_summary.visitor). Un visiteur vu sur deux lignes (deux appareils, pays ou configurations) compte dans les deux : additionner les lignes surestime légèrement, +0,09 % le 2026-11-29 pour un projet. |
| `suspected_bots` | INTEGER | Visiteurs signalés comme bots par Axeptio, déjà comptés dans visitor |
| `could_interact` | INTEGER | Visiteurs ayant pu interagir avec le bandeau de consentement |
| `widget_display` | INTEGER | Affichages de la bannière de consentement |
| `interaction` | INTEGER | Interactions avec la bannière (tout choix effectué) |
| `consent` | INTEGER | Acceptations complètes du consentement (même mesure que accept dans les autres tables stats_*) |
| `partial` | INTEGER | Consentements partiels |
| `reject` | INTEGER | Refus de consentement |
| `bounce` | INTEGER | Visiteurs partis sans interagir avec le bandeau |
| `quick_bounce` | INTEGER | Visiteurs partis rapidement sans interagir avec le bandeau |

</details>

### Stats By Dimension

Nombre de visiteurs ayant accepté, partiellement accepté ou refusé le bandeau de consentement chaque jour, ventilé par type d'appareil. Comparer les choix de consentement selon les appareils.

Table: `stats_by_dimension`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour sur lequel les statistiques sont agrégées (date de la requête, dans le fuseau horaire du connecteur) |
| `project_id` (clé) | STRING | ID du projet Axeptio (issu du contexte de la requête) |
| `device` (clé) | STRING | Segment d'appareil (desktop, mobile, tablet, smarttv...) |
| `host` | STRING | Hôte sur lequel le consentement a été recueilli. Renseigné seulement sur certaines lignes (observé sur le groupe device=other), null sur les lignes principales par appareil. |
| `config` | STRING | ID de la configuration de cookies sous laquelle le consentement a été recueilli. Renseigné seulement sur certaines lignes (observé sur le groupe device=other), null sur les lignes d'appareil principales. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `visitor` | INTEGER | Visiteurs uniques pour cet appareil ce jour-là, bots présumés INCLUS (même base que stats_summary, pas que stats_daily). Dédoublonnés par appareil : additionner les appareils dépasse légèrement le total du jour pour les visiteurs vus sur deux appareils. |
| `new_visitor` | INTEGER | Nouveaux visiteurs pour cet appareil ce jour-là, bots suspectés compris. |
| `accept` | INTEGER | Acceptations complètes du consentement |
| `partial` | INTEGER | Consentements partiels |
| `reject` | INTEGER | Refus de consentement |
| `consent_rate` | FLOAT | Taux de consentement pour cette valeur de dimension |

</details>

### Stats Daily

Nombre de visiteurs ayant accepté, partiellement accepté ou refusé le bandeau de consentement chaque jour, avec le volume de trafic derrière ces choix. Mesurer le volume de choix de consentement recueillis chaque jour.

Table: `stats_daily`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des métriques |
| `project_id` (clé) | STRING | ID du projet Axeptio (issu du contexte de la requête) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `accept` | INTEGER | Acceptations complètes du consentement |
| `partial` | INTEGER | Consentements partiels (granulaires) |
| `reject` | INTEGER | Refus de consentement |
| `visitor` | INTEGER | Visiteurs uniques ce jour-là, bots présumés EXCLUS. Non comparable à stats_summary.visitor / stats_by_dimension.visitor, qui comptent les bots : le 2026-08-10, ce champ valait 5941 contre 9254, l'écart de 3313 correspondant aux suspectedBots de globalStats. Dédoublonnés sur la journée : additionner les jours surestime les visiteurs récurrents. |
| `new_visitor` | INTEGER | Nouveaux visiteurs ce jour-là. Contrairement à visitor, celui-ci INCLUT les bots suspectés, ce qui explique qu'il puisse dépasser visitor sur la même ligne (7681 contre 5941 le 2026-08-10). Incohérence propre à Axeptio, pas une erreur de mapping. |

</details>

### Stats Summary

Les KPI quotidiens du bandeau de consentement : taux de consentement, taux d'opt-in, taux d'interaction et taux de rebond rapide, avec une répartition mobile/desktop, ainsi que le trafic sur lequel ils sont calculés. Suivre jour après jour le taux de conversion de la bannière de consentement.

Table: `stats_summary`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour sur lequel les statistiques sont agrégées (date de la requête, dans le fuseau horaire du connecteur) |
| `project_id` (clé) | STRING | ID du projet Axeptio (issu du contexte de la requête) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `pageview` | INTEGER | Pages vues sur la période |
| `visitor` | INTEGER | Visiteurs uniques ce jour-là, INCLUANT les suspected_bots comptés dans la colonne suivante. La soustraire pour retrouver stats_daily.visitor, qui exclut les bots. Dédoublonnés sur la journée : additionner les jours surestime les visiteurs récurrents. |
| `suspected_bots` | INTEGER | Visiteurs signalés comme bots par Axeptio ce jour-là, déjà comptés dans la colonne visitor ci-dessus. La soustraire donne le chiffre sans bots que renvoie stats_daily.visitor : 9254 - 3313 = 5941 le 2026-08-10. |
| `consent_rate` | FLOAT | Taux de consentement global |
| `interaction_rate` | FLOAT | Taux d'interaction global avec la bannière |
| `opt_in_rate` | FLOAT | Taux d'opt-in global |
| `interaction_rate_mobile` | FLOAT | Taux d'interaction sur mobile |
| `consent_rate_mobile` | FLOAT | Taux de consentement mobile |
| `interaction_rate_desktop` | FLOAT | Taux d'interaction sur ordinateur |
| `consent_rate_desktop` | FLOAT | Taux de consentement desktop |
| `quick_bounce_rate` | FLOAT | Taux de rebond rapide |

</details>

<!-- End of the pre-built reports -->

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

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>
