---
description: >-
  Connectez votre connecteur Google Analytics 4 à QUANTI: en suivant notre
  guide de configuration.
---

# Google Analytics 4

<a href="https://dbdiagram.io/e/67a9ceb2263d6cf9a09b868e/67a9d214263d6cf9a09c02c9" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Google Analytics 4 à QUANTI:, vérifiez que vous disposez des éléments suivants :

* **Compte Google** : un compte Google valide ayant accès à Google Analytics 4
* **Accès à la propriété GA4** : au minimum un accès Viewer à la ou aux propriétés GA4 que vous souhaitez connecter
* **Propriété GA4 active** : votre propriété doit collecter activement des données pour que des informations puissent être récupérées

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion Google

* Cliquez sur **Connect to Google**
* Vous êtes redirigé vers la page d'autorisation de Google
* Connectez-vous avec les identifiants de votre compte Google
* Vérifiez et acceptez les autorisations demandées
* Cliquez sur **Allow** pour autoriser QUANTI: à accéder à vos données Google Analytics 4
{% endstep %}

{% step %}
#### **Informations du connecteur**

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'identifiant du dataset BigQuery dans lequel les tables seront créées
  * Le dataset est créé automatiquement s'il n'existe pas
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Configurez le connecteur

* **Connector Name** : saisissez un nom unique pour ce connecteur
* **Dataset ID** : définissez l'identifiant du dataset BigQuery dans lequel les données seront stockées (il ne doit pas encore exister, il sera créé automatiquement)
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Sélectionnez les comptes et les propriétés

* La liste des comptes et propriétés GA4 auxquels vous avez accès s'affiche
* Sélectionnez, pour les connecter à QUANTI:, le ou les comptes et la ou les propriétés de votre choix
* Vous pouvez sélectionner plusieurs propriétés pour suivre les données de différentes sources
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Tous les rapports sont sélectionnés par défaut : vous pouvez désélectionner ceux dont vous n'avez pas besoin
* Vous pouvez aussi créer vos propres rapports personnalisés en cliquant sur **Add custom report** (reportez-vous au chapitre **Rapports personnalisés** ci-dessous)
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Cliquez sur **Save**
* Pour la première synchronisation, vous avez les options suivantes :
  * **Activer la synchronisation automatique** pour des synchronisations récurrentes selon vos paramètres de synchronisation, en cliquant sur l'interrupteur
  * **Lancer une récupération de l'historique** en choisissant les dates souhaitées dans l'onglet des données historiques
  * **Lancer une synchronisation manuelle** immédiatement en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation
* Rendez-vous dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître l'état de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 25 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Accounts

Liste des comptes Google Analytics 4 accessibles.

Table: `accounts`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `create_time` (clé) | DATETIME | Date et heure de création du compte |
| `display_name` (clé) | STRING | Nom d'affichage du compte |
| `gmp_organization` (clé) | STRING | Organisation Google Marketing Platform associée au compte |
| `name` (clé) | STRING | Nom de ressource unique du compte dans l'API (format : accounts/{account_id}) |
| `region_code` (clé) | STRING | Code pays/région du compte (format CLDR) |
| `update_time` | DATETIME | Date et heure de la dernière mise à jour du compte |

</details>

### Conversion Events

Liste des événements de conversion configurés dans GA4.

Table: `conversion_events`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `counting_method` (clé) | STRING | Méthode de comptage des conversions (once_per_session, once_per_event) |
| `create_time` | DATETIME | Date et heure de création de l'événement de conversion |
| `event_name` (clé) | STRING | Nom de l'événement marqué comme conversion |
| `name` (clé) | STRING | Nom de ressource unique de l'événement de conversion dans l'API |
| `property` (clé) | STRING | Identifiant de la propriété GA4 |

</details>

### Custom Dimensions

Liste des dimensions personnalisées configurées dans GA4.

Table: `custom_dimensions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `display_name` (clé) | STRING | Nom d'affichage de la dimension personnalisée |
| `name` (clé) | STRING | Nom de ressource unique de la dimension personnalisée dans l'API |
| `parameter_name` (clé) | STRING | Nom du paramètre d'événement associé à cette dimension |
| `property` (clé) | STRING | Identifiant de la propriété GA4 |
| `scope` (clé) | STRING | Portée de la dimension (EVENT, USER, ITEM) |

</details>

### Google Ads Links

Liste des liens entre les propriétés GA4 et les comptes Google Ads.

Table: `google_ads_links`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ads_personalization_enabled` (clé) | BOOLEAN | Indique si la personnalisation des annonces est activée |
| `create_time` | DATETIME | Date et heure de création du lien |
| `creator_email_address` (clé) | STRING | E-mail du créateur du lien |
| `customer_id` (clé) | STRING | ID client Google Ads associé |
| `name` (clé) | STRING | Nom de ressource unique du lien dans l'API |
| `property` (clé) | STRING | Identifiant de la propriété GA4 |
| `update_time` (clé) | DATETIME | Date et heure de la dernière mise à jour du lien |

</details>

### Properties

Liste des propriétés GA4.

Table: `properties`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account` (clé) | STRING | Nom de ressource du compte parent (accounts/{id}) |
| `create_time` | DATETIME | Date et heure de création |
| `currency_code` (clé) | STRING | Devise de reporting par défaut (ISO 4217) |
| `display_name` (clé) | STRING | Nom lisible |
| `name` (clé) | STRING | Nom de ressource unique de l'objet dans l'API |
| `parent` (clé) | STRING | Ressource parente (compte/propriété) |
| `property_type` (clé) | STRING | Type de propriété (standard, subproperty, rollup) |
| `service_level` (clé) | STRING | Niveau de service (Standard ou 360) |
| `time_zone` (clé) | STRING | Fuseau horaire de la propriété |
| `update_time` | DATETIME | Date et heure de la dernière mise à jour |

</details>

## Tables de faits

### AI Traffic Stats

Acquisition des sessions filtrée sur le trafic référent des assistants IA (medium = ai-assistant).

Table: `ai_traffic_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `channel_group` (clé) | STRING | Groupe de canaux par défaut de la session (par ex. AI Assistant) |
| `source` (clé) | STRING | Source de la session (par ex. chatgpt.com, gemini.google.com) |
| `medium` (clé) | STRING | Support de la session (toujours 'ai-assistant' sur ce rapport, filtré au niveau de l'API) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `sessions` | INTEGER | Nombre de sessions |
| `total_users` | INTEGER | Nombre total d'utilisateurs |
| `engaged_sessions` | INTEGER | Nombre de sessions avec engagement |
| `key_events` | FLOAT | Nombre d'événements clés |
| `purchase_revenue` | FLOAT | Chiffre d'affaires des achats (net des remboursements) |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |

</details>

### Conversion Attribution Stats

Conversions attribuées comparées entre les modèles DATA_DRIVEN et LAST_CLICK (API Conversion Reporting v1alpha). Pas de ventilation par événement dans cette V1 : le schéma Conversions n'a pas de dimension eventName. Pas de ventilation géographique ni par appareil non plus : ces dimensions sont incompatibles avec les métriques de coût annonceur utilisées ici.

Table: `conversion_attribution_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement (portée par dateRanges, non demandée comme dimension de l'API : invalide sur le schéma Conversions) |
| `channel_group` (clé) | STRING | Groupe de canaux par défaut de la conversion (dimension du schéma Conversions, pas sessionDefaultChannelGroup) |
| `attribution_model` (clé) | STRING | DATA_DRIVEN ou LAST_CLICK : ajouté par le connecteur, non renvoyé par l'API (un appel par modèle) |
| `campaign_name` (clé) | STRING | Nom de la campagne marketing, présent uniquement pour les événements de conversion |
| `source_medium` (clé) | STRING | Source et support combinés attribués à l'événement de conversion |
| `source_platform` (clé) | STRING | Plateforme source de la campagne attribuée à l'événement de conversion |
| `medium` (clé) | STRING | Support attribué à l'événement de conversion |
| `primary_channel_group` (clé) | STRING | Groupe de canaux principal attribué à l'événement de conversion |
| `source` (clé) | STRING | Source attribuée à l'événement de conversion |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `conversions_by_conversion_date` | FLOAT | Conversions attribuées à leur date de réalisation (fractionnaires en DATA_DRIVEN) |
| `conversions_by_interaction_date` | FLOAT | Conversions attribuées au jour de l'interaction (fractionnaires en DATA_DRIVEN) |
| `attributed_revenue_by_conversion_date` | FLOAT | Chiffre d'affaires attribué à la date de réalisation de la conversion |
| `attributed_revenue_by_interaction_date` | FLOAT | Chiffre d'affaires attribué à la date d'interaction |
| `ad_cost` | FLOAT | Total des dépenses publicitaires issues des comptes liés et des imports |
| `ad_clicks` | INTEGER | Total des clics publicitaires issus des comptes liés et des imports |
| `ad_impressions` | INTEGER | Total des impressions publicitaires issues des comptes liés et des imports |
| `ad_cost_per_click` | FLOAT | Coût par clic de l'annonce (CPC) |
| `ad_cost_per_conversion_by_conversion_date` | FLOAT | Coût de l'annonce par conversion attribuée (CPA), période de conversion |
| `ad_cost_per_conversion_by_interaction_date` | FLOAT | Coût de l'annonce par conversion attribuée (CPA), période d'interaction |

</details>

### Daily Global Report

Statistiques agrégées quotidiennes, toutes sources confondues.

Table: `daily_global_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `sessions` | INTEGER | Nombre total de sessions (toutes sources) |
| `total_users` | INTEGER | Nombre total d'utilisateurs (toutes sources) |
| `engaged_sessions` | INTEGER | Total des sessions avec engagement |
| `engagement_rate` | FLOAT | Taux d'engagement global |
| `conversions` | INTEGER | Total des conversions (toutes sources) |
| `total_revenue` | FLOAT | Chiffre d'affaires total (toutes sources) |

</details>

### Daily Source Medium Campaign Report

Statistiques quotidiennes par source/support/campagne.

Table: `daily_source_medium_campaign_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `session_source_medium` (clé) | STRING | Source/support combinés |
| `session_campaign_name` (clé) | STRING | Nom de la campagne |
| `session_campaign_id` (clé) | STRING | ID de la campagne (numérique, peut être null) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `sessions` | INTEGER | Nombre total de sessions |
| `total_users` | INTEGER | Nombre total d'utilisateurs |
| `engaged_sessions` | INTEGER | Sessions avec engagement |
| `engagement_rate` | FLOAT | Taux d'engagement (engaged_sessions / sessions) |
| `conversions` | INTEGER | Nombre total de conversions |
| `total_revenue` | FLOAT | Chiffre d'affaires total |

</details>

### Daily Source Medium Report

Statistiques quotidiennes par combinaison source/support.

Table: `daily_source_medium_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `session_source_medium` (clé) | STRING | Source/support combinés (par ex. 'google / organic') |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `sessions` | INTEGER | Nombre total de sessions |
| `total_users` | INTEGER | Nombre total d'utilisateurs |
| `engaged_sessions` | INTEGER | Sessions avec engagement (>10 s, conversion ou 2 pages ou plus) |
| `engagement_rate` | FLOAT | Taux d'engagement (engaged_sessions / sessions) |
| `conversions` | INTEGER | Nombre total de conversions |
| `total_revenue` | FLOAT | Chiffre d'affaires total (dans la devise de la propriété) |

</details>

### Data Driven Key Events Report

Rapport des événements clés attribués par le modèle basé sur les données.

Table: `data_driven_key_events_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | Identifiant de la campagne marketing |
| `campaign_name` (clé) | STRING | Nom de la campagne marketing |
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `event_name` (clé) | STRING | Nom de l'événement |
| `manual_ad_content` (clé) | STRING | Contenu de l'annonce (utm_content) |
| `manual_term` (clé) | STRING | Terme de recherche (utm_term) |
| `source_medium` (clé) | STRING | Source / support de trafic (par exemple google / organic) |
| `source_platform` (clé) | STRING | Plateforme source de la campagne (utm_source_platform) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `key_events` | FLOAT | Nombre d'événements clés |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |
| `total_users` | INTEGER | Nombre total d'utilisateurs |

</details>

### Data Driven Transaction IDs

Rapport des transactions avec ID attribuées par le modèle basé sur les données.

Table: `data_driven_transaction_ids`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | Identifiant de la campagne marketing |
| `campaign_name` (clé) | STRING | Nom de la campagne marketing |
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `manual_ad_content` (clé) | STRING | Contenu de l'annonce (utm_content) |
| `manual_creative_format` (clé) | STRING | Format de la création (utm_creative_format). GA4 ne fournit pas cette dimension sur les dates anciennes : sur ces dates, tout le rapport ne renvoie aucune ligne (DATA_TRUNCATION_TYPE_DATE_RANGE). La retirer du rapport pour charger l'historique. |
| `manual_term` (clé) | STRING | Terme de recherche (utm_term) |
| `source_medium` (clé) | STRING | Source / support de trafic (par exemple google / organic) |
| `source_platform` (clé) | STRING | Plateforme source de la campagne (utm_source_platform). GA4 ne fournit pas cette dimension sur les dates anciennes : sur ces dates, tout le rapport ne renvoie aucune ligne (DATA_TRUNCATION_TYPE_DATE_RANGE). Retirez-la du rapport pour charger l'historique. |
| `transaction_id` (clé) | STRING | Identifiant de la transaction |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `key_events` | FLOAT | Nombre d'événements clés |
| `purchase_revenue` | FLOAT | Chiffre d'affaires des achats (net des remboursements) |

</details>

### Ecommerce Item Report

Rapport de performance des articles e-commerce.

Table: `ecommerce_item_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `item_brand` (clé) | STRING | Marque de l'article |
| `item_category` (clé) | STRING | Catégorie de l'article (niveau 1) |
| `item_category2` (clé) | STRING | Catégorie de l'article (niveau 2) |
| `item_category3` (clé) | STRING | Catégorie de l'article (niveau 3) |
| `item_category4` (clé) | STRING | Catégorie de l'article (niveau 4) |
| `item_category5` (clé) | STRING | Catégorie de l'article (niveau 5) |
| `item_id` (clé) | STRING | Identifiant de l'article |
| `item_name` (clé) | STRING | Nom de l'article |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `item_revenue` | FLOAT | Chiffre d'affaires généré par l'article |
| `items_added_to_cart` | INTEGER | Nombre d'articles ajoutés au panier |
| `items_checked_out` | INTEGER | Nombre d'articles passés en paiement |
| `items_purchased` | INTEGER | Nombre d'articles achetés |
| `items_viewed` | INTEGER | Nombre d'articles vus |
| `items_viewed_in_list` | INTEGER | Nombre d'articles vus dans une liste |

</details>

### Ecommerce Purchase Item Report

Rapport détaillé des articles achetés par transaction.

Table: `ecommerce_purchase_item_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `item_id` (clé) | STRING | Identifiant de l'article |
| `transaction_id` (clé) | STRING | Identifiant de la transaction |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `item_revenue` | FLOAT | Chiffre d'affaires généré par l'article |
| `items_purchased` | INTEGER | Nombre d'articles achetés |

</details>

### Events Reports

Rapport des événements avec métriques agrégées.

Table: `events_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `event_name` (clé) | STRING | Nom de l'événement |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `event_count` | INTEGER | Nombre total d'événements |
| `event_count_per_user` | FLOAT | Nombre moyen d'événements par utilisateur |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |
| `total_users` | INTEGER | Nombre total d'utilisateurs |

</details>

### First User Acquisition Report

Rapport d'acquisition basé sur la première source/campagne de l'utilisateur.

Table: `first_user_acquisition_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `first_user_campaign_id` (clé) | STRING | Identifiant de la première campagne d'acquisition |
| `first_user_campaign_name` (clé) | STRING | Nom de la première campagne d'acquisition |
| `first_user_manual_ad_content` (clé) | STRING | Premier contenu d'annonce (utm_content) |
| `first_user_manual_creative_format` (clé) | STRING | Premier format de création (utm_creative_format). GA4 ne fournit pas cette dimension sur les dates anciennes : sur ces dates, tout le rapport ne renvoie aucune ligne (DATA_TRUNCATION_TYPE_DATE_RANGE). La retirer du rapport pour charger l'historique. |
| `first_user_manual_marketing_tactic` (clé) | STRING | Première tactique marketing (utm_marketing_tactic). GA4 ne fournit pas cette dimension sur les dates anciennes : sur ces dates, tout le rapport ne renvoie aucune ligne (DATA_TRUNCATION_TYPE_DATE_RANGE). La retirer du rapport pour charger l'historique. |
| `first_user_manual_term` (clé) | STRING | Premier terme de recherche (utm_term) |
| `first_user_source_medium` (clé) | STRING | Première source / premier support ayant acquis l'utilisateur |
| `first_user_source_platform` (clé) | STRING | Première plateforme source |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `ecommerce_purchases` | INTEGER | Nombre d'achats e-commerce |
| `engaged_sessions` | INTEGER | Nombre de sessions avec engagement |
| `event_count` | INTEGER | Nombre total d'événements |
| `events_per_session` | FLOAT | Nombre moyen d'événements par session |
| `key_events` | FLOAT | Nombre d'événements clés |
| `purchase_revenue` | FLOAT | Chiffre d'affaires des achats (net des remboursements) |
| `sessions` | INTEGER | Nombre de sessions |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |
| `total_users` | INTEGER | Nombre total d'utilisateurs |
| `user_engagement_duration` | INTEGER | Durée totale d'engagement des utilisateurs (secondes) |

</details>

### Funnel Tech Report

Étapes de l'entonnoir (event_name) croisées avec des segments techniques (plateforme, version d'OS, version du navigateur, résolution d'écran, modèle d'appareil) pour détecter les chutes de conversion propres à un segment technique.

Table: `funnel_tech_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `browser` (clé) | STRING | Navigateur |
| `browser_version` (clé) | STRING | Version du navigateur. GA4 ne fournit pas cette dimension sur les dates anciennes : sur ces dates, tout le rapport ne renvoie aucune ligne (DATA_TRUNCATION_TYPE_DATE_RANGE). Retirez-la du rapport pour charger l'historique. |
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `device_category` (clé) | STRING | Catégorie d'appareil (desktop/tablet/mobile) |
| `event_name` (clé) | STRING | Nom de l'événement |
| `mobile_device_model` (clé) | STRING | Nom du modèle de l'appareil mobile (iPhone X, SM-G950F) |
| `operating_system_with_version` (clé) | STRING | Système d'exploitation avec sa version (Android 10, iOS 17.4) |
| `platform` (clé) | STRING | Plateforme (web, iOS, Android) |
| `screen_resolution` (clé) | STRING | Résolution de l'écran (par ex. 360x800) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `event_count` | INTEGER | Nombre total d'événements |
| `key_events` | FLOAT | Nombre d'événements clés |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |
| `total_users` | INTEGER | Nombre total d'utilisateurs |

</details>

### Landing Page Device Report

Rapport de performances par page de destination et appareil.

Table: `landing_page_device_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `device_category` (clé) | STRING | Catégorie d'appareil (desktop, mobile, tablet) |
| `landing_page` (clé) | STRING | Chemin de la page de destination |
| `session_campaign_id` (clé) | STRING | Identifiant de la campagne de la session |
| `session_source_medium` (clé) | STRING | Source/support de la session (combinés) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_sessions` | INTEGER | Nombre de sessions avec engagement |
| `event_count` | INTEGER | Nombre total d'événements |
| `key_events` | FLOAT | Nombre d'événements clés |
| `screen_page_views` | INTEGER | Nombre de vues d'écran/de page |
| `sessions` | INTEGER | Nombre de sessions |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |
| `total_users` | INTEGER | Nombre total d'utilisateurs |

</details>

### Pages Path Report

Rapport de performances par chemin de page.

Table: `pages_path_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `page_path` (clé) | STRING | Chemin de l'URL de la page |
| `page_title` (clé) | STRING | Titre de la page web |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `bounce_rate` | FLOAT | Taux de rebond (sessions sans engagement / sessions) |
| `event_count` | INTEGER | Nombre total d'événements |
| `key_events` | FLOAT | Nombre d'événements clés |
| `screen_page_views` | INTEGER | Nombre de vues d'écran/de page |
| `screen_page_views_per_session` | FLOAT | Nombre moyen d'écrans/pages vus par session |
| `sessions` | INTEGER | Nombre de sessions |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |
| `total_users` | INTEGER | Nombre total d'utilisateurs |
| `user_engagement_duration` | INTEGER | Durée totale d'engagement des utilisateurs (secondes) |

</details>

### Pages Screen Name Report

Rapport de performances par page/écran.

Table: `pages_screen_name_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `page_path` (clé) | STRING | URL de la page |
| `page_title` (clé) | STRING | Titre de la page |
| `unified_screen_name` (clé) | STRING | Nom unifié de la page/de l'écran |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `bounce_rate` | FLOAT | Taux de rebond (sessions sans engagement / sessions) |
| `event_count` | INTEGER | Nombre total d'événements |
| `key_events` | FLOAT | Nombre d'événements clés |
| `screen_page_views` | INTEGER | Nombre de vues d'écran/de page |
| `screen_page_views_per_session` | FLOAT | Nombre moyen d'écrans/pages vus par session |
| `sessions` | INTEGER | Nombre de sessions |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |
| `total_users` | INTEGER | Nombre total d'utilisateurs |
| `user_engagement_duration` | INTEGER | Durée totale d'engagement des utilisateurs (secondes) |

</details>

### Session Acquisition By Geo Report

Rapport d'acquisition des sessions par source/campagne, ventilé par pays et par langue.

Table: `session_acquisition_by_geo_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `country` (clé) | STRING | Pays d'origine des sessions |
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `language` (clé) | STRING | Langue des sessions |
| `session_campaign_id` (clé) | STRING | Identifiant de la campagne de la session |
| `session_campaign_name` (clé) | STRING | Nom de la campagne de la session |
| `session_manual_ad_content` (clé) | STRING | Contenu publicitaire de la session (utm_content) |
| `session_manual_term` (clé) | STRING | Terme de la session (utm_term) |
| `session_source_medium` (clé) | STRING | Source / support de la session |
| `session_source_platform` (clé) | STRING | Plateforme source de la session |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_sessions` | INTEGER | Nombre de sessions avec engagement |
| `engagement_rate` | FLOAT | Pourcentage de sessions avec engagement |
| `key_events` | FLOAT | Événement marqué comme représentant une action clé pour l'entreprise (achat, lead, inscription, etc.). |
| `purchase_revenue` | FLOAT | Chiffre d'affaires des achats (net des remboursements) |
| `sessions` | INTEGER | Nombre de sessions |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |
| `total_users` | INTEGER | Nombre total d'utilisateurs |

</details>

### Session Acquisition Report

Rapport d'acquisition des sessions par source/campagne.

Table: `session_acquisition_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `session_campaign_id` (clé) | STRING | Identifiant de la campagne de la session |
| `session_campaign_name` (clé) | STRING | Nom de la campagne de la session |
| `session_manual_ad_content` (clé) | STRING | Contenu publicitaire de la session (utm_content) |
| `session_manual_term` (clé) | STRING | Terme de la session (utm_term) |
| `session_source_medium` (clé) | STRING | Source / support de la session |
| `session_source_platform` (clé) | STRING | Plateforme source de la session. GA4 ne fournit pas cette dimension sur les dates anciennes : sur ces dates, le rapport entier ne renvoie aucune ligne (DATA_TRUNCATION_TYPE_DATE_RANGE). Retirez-la du rapport pour charger l'historique. |
| `sessionmanual_creative_format` (clé) | STRING | Format de création de la session (utm_creative_format). GA4 ne fournit pas cette dimension sur les dates anciennes : sur ces dates, le rapport entier ne renvoie aucune ligne (DATA_TRUNCATION_TYPE_DATE_RANGE). Retirez-la du rapport pour charger l'historique. |
| `sessionmanual_marketing_tactic` (clé) | STRING | Tactique marketing (utm_marketing_tactic). GA4 ne sert pas cette dimension sur les dates anciennes : sur ces dates, tout le rapport ne renvoie aucune ligne (DATA_TRUNCATION_TYPE_DATE_RANGE). La retirer du rapport pour charger l'historique. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `ecommerce_purchases` | INTEGER | Nombre d'achats e-commerce |
| `engaged_sessions` | INTEGER | Nombre de sessions avec engagement |
| `event_count` | INTEGER | Nombre total d'événements |
| `events_per_session` | FLOAT | Nombre moyen d'événements par session |
| `key_events` | FLOAT | Nombre d'événements clés |
| `purchase_revenue` | FLOAT | Chiffre d'affaires des achats (net des remboursements) |
| `sessions` | INTEGER | Nombre de sessions |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |
| `total_users` | INTEGER | Nombre total d'utilisateurs |
| `user_engagement_duration` | INTEGER | Durée totale d'engagement des utilisateurs (secondes) |

</details>

### Tech Browser Report

Rapport de performances par navigateur.

Table: `tech_browser_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `browser` (clé) | STRING | Navigateur |
| `date` | DATE | Date de l'événement au format YYYYMMDD |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_sessions` | INTEGER | Nombre de sessions avec engagement |
| `engagement_rate` | FLOAT | Taux d'engagement (sessions avec engagement / sessions) |
| `event_count` | INTEGER | Nombre total d'événements |
| `key_events` | FLOAT | Nombre d'événements clés |
| `new_users` | INTEGER | Nouveaux utilisateurs |
| `total_revenue` | FLOAT | Chiffre d'affaires total (achats, abonnements, publicités, net des remboursements) |
| `total_users` | INTEGER | Nombre total d'utilisateurs |

</details>

### Tech Device Report

Rapport de performances par appareil et système d'exploitation.

Table: `tech_device_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de l'événement au format YYYYMMDD |
| `device_category` (clé) | STRING | Catégorie d'appareil (desktop/tablet/mobile) |
| `device_model` (clé) | STRING | Modèle de l'appareil |
| `mobile_device_branding` (clé) | STRING | Fabricant ou marque de l'appareil mobile (Samsung, HTC, Verizon, T-Mobile) |
| `mobile_device_model` (clé) | STRING | Nom du modèle de l'appareil mobile (iPhone X, SM-G950F) |
| `operating_system` (clé) | STRING | Système d'exploitation (Windows, Android, iOS, etc.) |
| `operating_system_version` (clé) | STRING | Version du système d'exploitation (10, 13.5.1, etc.) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `engaged_sessions` | INTEGER | Nombre de sessions avec engagement |
| `event_count` | INTEGER | Nombre total d'événements |
| `key_events` | FLOAT | Nombre d'événements clés |
| `sessions` | INTEGER | Nombre de sessions |
| `total_users` | INTEGER | Nombre total d'utilisateurs |

</details>

### Unified Screen Class Report

Performances par écran/page avec métriques d'engagement.

Table: `unified_screen_class_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date du rapport |
| `unified_screen_class` (clé) | STRING | Nom de la classe d'écran (app) ou titre de la page (web) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `screen_page_views` | INTEGER | Total des vues d'écran ou de page |
| `total_users` | INTEGER | Nombre total d'utilisateurs |
| `user_engagement_duration` | FLOAT | Temps d'engagement total en secondes |
| `average_session_duration` | FLOAT | Durée moyenne des sessions en secondes |
| `bounce_rate` | FLOAT | Pourcentage de sessions sans engagement |
| `conversions` | INTEGER | Nombre total de conversions |
| `total_revenue` | FLOAT | Chiffre d'affaires total attribué à l'écran/la page |

</details>

<!-- End of the pre-built reports -->

## Rapports personnalisés

Les rapports personnalisés GA4 vous permettent d'interroger n'importe quelle combinaison de dimensions et de métriques de votre propriété GA4, via l'[API Google Analytics Data](https://developers.google.com/analytics/devguides/reporting/data/v1).

#### Trouvez les dimensions et métriques disponibles

La référence de toutes les dimensions et métriques disponibles est l'explorateur officiel de GA4 :
👉 [ga-dev-tools.google/ga4/dimensions-metrics-explorer/](https://ga-dev-tools.google/ga4/dimensions-metrics-explorer/)

L'explorateur indique aussi la **compatibilité des champs** : toutes les dimensions et métriques ne peuvent pas être combinées dans une même requête.

{% hint style="info" %}
**Utilisez un assistant IA pour accélérer la configuration.** Plutôt que de parcourir l'explorateur à la main, décrivez le rapport que vous souhaitez reproduire, tel que vous le voyez dans l'interface de GA4, à un assistant IA (Claude, ChatGPT…). Par exemple :

> *« Je veux un rapport personnalisé GA4 qui affiche les sessions, les sessions avec engagement et le chiffre d'affaires total par source, support et catégorie d'appareil. Quelles dimensions et quelles métriques dois-je utiliser dans le format JSON de QUANTI: `{ "dimensions": "", "metrics": "" }` ? »*

L'IA identifiera les bons noms d'API et remplira le JSON pour vous.
{% endhint %}

#### Configurez le rapport personnalisé

Dans QUANTI:, à l'étape **Select pre-built reports**, cliquez sur **Add custom report**. Renseignez le JSON suivant :

```json
{
  "dimensions": "",
  "metrics": ""
}
```

* **`dimensions`** *(obligatoire)* : liste, séparée par des virgules, des noms d'API des dimensions GA4 (par exemple `"sessionSource,sessionMedium,deviceCategory"`)
* **`metrics`** *(obligatoire)* : liste, séparée par des virgules, des noms d'API des métriques GA4 (par exemple `"sessions,engagedSessions,totalRevenue"`)

> ⚠️ L'API GA4 limite les rapports personnalisés à **9 dimensions maximum**. Toutes les combinaisons de dimensions et de métriques ne sont pas compatibles : reportez-vous à l'explorateur pour vérifier la compatibilité avant de configurer.

#### Filtrez le rapport personnalisé

Ajoutez la clé facultative **`dimensionFilter`** pour ne charger qu'une partie des données.

**Gardez une seule valeur.** Ce rapport ne charge que les sessions Chrome :

```json
{
  "dimensions": "date,browser",
  "metrics": "sessions",
  "dimensionFilter": { "fieldName": "browser", "value": "Chrome" }
}
```

**Excluez une combinaison de valeurs.** Ce rapport charge tout, sauf les sessions Chrome sur un écran 800x600. Les sessions Chrome dans les autres résolutions sont conservées :

```json
{
  "dimensions": "date,browser,screenResolution",
  "metrics": "sessions",
  "dimensionFilter": {
    "notExpression": {
      "andGroup": {
        "expressions": [
          { "filter": { "fieldName": "browser", "stringFilter": { "matchType": "EXACT", "value": "Chrome" } } },
          { "filter": { "fieldName": "screenResolution", "stringFilter": { "matchType": "EXACT", "value": "800x600" } } }
        ]
      }
    }
  }
}
```

* **`notExpression`** : exclut ce qui correspond à la condition qu'elle contient
* **`andGroup`** : toutes les conditions doivent être remplies
* **`orGroup`** : au moins une condition doit être remplie. Pour exclure plusieurs combinaisons, placez un `andGroup` par combinaison dans un `orGroup`, à l'intérieur de `notExpression`

La syntaxe est celle de l'API GA4 : consultez la [référence FilterExpression](https://developers.google.com/analytics/devguides/reporting/data/v1/rest/v1beta/FilterExpression).

Le filtre s'applique aux données chargées à partir de ce moment. **Pour l'appliquer aux dates déjà chargées**, lancez un rechargement de l'historique.

#### Mappez vos champs (Schema)

Une fois la requête configurée, l'étape **Schema** vous permet de définir la façon dont les champs sont stockés dans votre data warehouse :

* Ajustez le **Type** (STRING, INTEGER, FLOAT…) de chaque champ
* Cochez **Unique identifiers** pour indiquer que des champs de dimension font partie de la clé primaire : ensemble, ils forment l'identifiant unique de chaque ligne

Une fois tous les champs mappés, cliquez sur **Save** pour créer la table du rapport personnalisé.

***

## Notes

* **Actualisation des données** : les données Google Analytics 4 sont généralement mises à jour une fois par jour
* **Limites de l'historique** : l'API GA4 limite la récupération des données historiques. Certaines métriques peuvent n'être disponibles qu'à partir de la date de création de la propriété
* **Échantillonnage** : pour les jeux de données volumineux, GA4 peut appliquer un échantillonnage. QUANTI: gère automatiquement les seuils d'échantillonnage
* **Limites de débit de l'API** : Google applique des limites de débit aux requêtes d'API. QUANTI: gère automatiquement ces limites pour garantir une extraction fiable des données
* **Délai de traitement des données** : le traitement complet des données GA4 peut prendre de 24 à 48 heures après la collecte
* **Dimensions personnalisées** : les dimensions personnalisées doivent être créées dans GA4 avant que les requêtes de QUANTI: puissent les utiliser

***

## Limites

* **Dimensions des requêtes personnalisées** : l'API Google Analytics 4 limite les requêtes personnalisées à **9 dimensions maximum**, choisissez-les donc avec soin
* **Quota d'API** : l'API Google Analytics 4 est soumise à des quotas quotidiens. QUANTI: gère automatiquement ces quotas d'une synchronisation à l'autre
* **Plage de dates** : la disponibilité des données historiques dépend des paramètres de conservation de votre propriété GA4 (par défaut : 14 mois pour les propriétés standard)

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte Google dispose des accès nécessaires à la propriété GA4
* Assurez-vous d'avoir accordé toutes les autorisations requises lors de l'autorisation
* Vérifiez que la propriété GA4 est active et collecte des données
* Vérifiez que l'accès à l'API est activé pour votre propriété GA4

</details>

<details>

<summary>Données manquantes</summary>

* Certaines métriques peuvent ne pas être disponibles pour toutes les combinaisons de dimensions
* Les données historiques antérieures à votre durée de conservation ne sont pas disponibles
* Le traitement des données peut prendre de 24 à 48 heures : les données récentes peuvent être incomplètes
* Les dimensions personnalisées doivent être configurées dans GA4 avant la synchronisation

</details>

<details>

<summary>Erreurs de synchronisation</summary>

* **Quota d'API dépassé** : attendez la réinitialisation du quota (24 heures) ou réduisez la fréquence de synchronisation
* **Combinaison dimension/métrique invalide** : certaines dimensions et métriques ne peuvent pas être utilisées ensemble, consultez la documentation de GA4
* **Échantillonnage appliqué** : sur de très grandes plages de dates, GA4 peut appliquer un échantillonnage, envisagez de les découper en plages plus courtes

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [www.quanti.io/learn/fr](https://www.quanti.io/learn/fr)

</details>
