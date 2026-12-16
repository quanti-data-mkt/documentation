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

## Pre-built reports

### Tables de dimensions (configuration et historique)

* **accounts** : liste des comptes Google Analytics 4 accessibles, avec leurs informations de base et leurs paramètres.
* **conversion\_events** : liste des événements de conversion configurés dans GA4, avec leurs méthodes de comptabilisation.
* **custom\_dimensions** : liste des dimensions personnalisées configurées dans GA4, avec leur portée et leurs noms de paramètre.
* **google\_ads\_links** : liste des liens Google Ads configurés dans les propriétés GA4.
* **properties** : liste des propriétés GA4, avec leurs paramètres de configuration.

```mermaid
erDiagram
    accounts {
        string name PK
        string display_name PK
        string gmp_organization PK
        string region_code PK
        timestamp create_time PK
        timestamp update_time
    }
    conversion_events {
        string name PK
        string event_name PK
        string property PK
        string counting_method PK
        timestamp create_time
    }
    custom_dimensions {
        string name PK
        string display_name PK
        string parameter_name PK
        string property PK
        string scope PK
    }
    google_ads_links {
        string name PK
        string property PK
        string customer_id PK
        string creator_email_address PK
        boolean ads_personalization_enabled PK
        timestamp update_time PK
        timestamp create_time
    }
    properties {
        string name PK
        string account PK
        string display_name PK
        string parent PK
        string property_type PK
        string service_level PK
        string currency_code PK
        string time_zone PK
        timestamp create_time
        timestamp update_time
    }
```

### Attribution et performance des campagnes

* **data\_driven\_key\_events\_report** : événements clés attribués aux campagnes marketing avec le modèle d'attribution basé sur les données (data-driven).
* **data\_driven\_transaction\_ids** : données au niveau de la transaction, avec attribution basée sur les données aux campagnes.
* **session\_acquisition\_report** : métriques de session par source, support et campagne d'acquisition.
* **first\_user\_acquisition\_report** : métriques des nouveaux utilisateurs par première source d'acquisition et par campagne.
* **conversion\_attribution\_stats** : conversions et chiffre d'affaires attribués, comparés entre les modèles DATA\_DRIVEN et LAST\_CLICK, avec les métriques de dépenses publicitaires (coût, clics, impressions, CPA).

```mermaid
erDiagram
    data_driven_key_events_report {
        date date
        string campaign_id PK
        string campaign_name PK
        string event_name PK
        string manual_ad_content PK
        string manual_term PK
        string source_medium PK
        string source_platform PK
        float key_events
        float total_revenue
        int total_users
    }
    data_driven_transaction_ids {
        date date
        string campaign_id PK
        string campaign_name PK
        string manual_ad_content PK
        string manual_creative_format PK
        string manual_term PK
        string source_medium PK
        string source_platform PK
        string transaction_id PK
        float key_events
        float purchase_revenue
    }
    session_acquisition_report {
        date date
        string session_campaign_id PK
        string session_campaign_name PK
        string session_manual_ad_content PK
        string session_manual_term PK
        string session_source_medium PK
        string session_source_platform PK
        string sessionmanual_creative_format PK
        string sessionmanual_marketing_tactic PK
        int ecommerce_purchases
        int engaged_sessions
        int event_count
        float events_per_session
        float key_events
        float purchase_revenue
        int sessions
        float total_revenue
        int total_users
        int user_engagement_duration
    }
    first_user_acquisition_report {
        date date
        string first_user_campaign_id PK
        string first_user_campaign_name PK
        string first_user_manual_ad_content PK
        string first_user_manual_creative_format PK
        string first_user_manual_marketing_tactic PK
        string first_user_manual_term PK
        string first_user_source_medium PK
        string first_user_source_platform PK
        int ecommerce_purchases
        int engaged_sessions
        int event_count
        float events_per_session
        float key_events
        float purchase_revenue
        int sessions
        float total_revenue
        int total_users
        int user_engagement_duration
    }
    conversion_attribution_stats {
        date date
        string attribution_model PK
        string campaign_name PK
        string channel_group PK
        string medium PK
        string primary_channel_group PK
        string source PK
        string source_medium PK
        string source_platform PK
        float conversions_by_conversion_date
        float conversions_by_interaction_date
        float attributed_revenue_by_conversion_date
        float attributed_revenue_by_interaction_date
        float ad_cost
        int ad_clicks
        int ad_impressions
        float ad_cost_per_click
        float ad_cost_per_conversion_by_conversion_date
        float ad_cost_per_conversion_by_interaction_date
    }
```

### Analyse du trafic et des sources

* **daily\_global\_report** : statistiques quotidiennes agrégées sur l'ensemble des sources de trafic (vue d'ensemble).
* **daily\_source\_medium\_report** : statistiques quotidiennes par combinaison source/support.
* **daily\_source\_medium\_campaign\_report** : statistiques quotidiennes par combinaison source/support/campagne.
* **ai\_traffic\_stats** : acquisition de sessions filtrée sur le trafic référent des assistants IA (medium = ai-assistant), ventilée par source (chatgpt.com, gemini.google.com, etc.).
* **session\_acquisition\_by\_geo\_report** : rapport d'acquisition de sessions ventilé par pays, langue et campagne.

```mermaid
erDiagram
    daily_global_report {
        date date
        int conversions
        int engaged_sessions
        float engagement_rate
        int sessions
        float total_revenue
        int total_users
    }
    daily_source_medium_report {
        date date
        string session_source_medium PK
        int conversions
        int engaged_sessions
        float engagement_rate
        int sessions
        float total_revenue
        int total_users
    }
    daily_source_medium_campaign_report {
        date date
        string session_source_medium PK
        string session_campaign_name PK
        string session_campaign_id
        int conversions
        int engaged_sessions
        float engagement_rate
        int sessions
        float total_revenue
        int total_users
    }
    ai_traffic_stats {
        date date
        string channel_group PK
        string medium PK
        string source PK
        int engaged_sessions
        float key_events
        float purchase_revenue
        int sessions
        float total_revenue
        int total_users
    }
    session_acquisition_by_geo_report {
        date date
        string country PK
        string language PK
        string session_campaign_id PK
        string session_campaign_name PK
        string session_manual_ad_content PK
        string session_manual_term PK
        string session_source_medium PK
        string session_source_platform PK
        int engaged_sessions
        float engagement_rate
        float key_events
        float purchase_revenue
        int sessions
        float total_revenue
        int total_users
    }
```

### Contenu et engagement

* **events\_report** : métriques au niveau de l'événement, qui montrent les interactions des utilisateurs et les événements clés.
* **pages\_path\_report** : métriques au niveau de la page, par chemin d'URL.
* **pages\_screen\_name\_report** : métriques de page/écran par titre et par nom.
* **unified\_screen\_class\_report** : métriques par classe d'écran pour les applications mobiles et les pages web.
* **landing\_page\_device\_report** : métriques de performance quotidiennes par chemin de page de destination et par catégorie d'appareil (ordinateur, mobile, tablette). Inclut les sessions, les sessions avec engagement, le nombre total d'utilisateurs, les vues d'écran/de page, le nombre d'événements, les événements clés, le chiffre d'affaires total, ainsi que la source/le support de la session et l'identifiant de campagne. Utile pour analyser la performance des pages d'entrée selon les appareils et les sources de trafic.

```mermaid
erDiagram
    events_report {
        date date
        string event_name PK
        int event_count
        float event_count_per_user
        float total_revenue
        int total_users
    }
    pages_path_report {
        date date
        string page_path PK
        string page_title PK
        float bounce_rate
        int event_count
        float key_events
        int screen_page_views
        float screen_page_views_per_session
        int sessions
        float total_revenue
        int total_users
        int user_engagement_duration
    }
    pages_screen_name_report {
        date date
        string page_path PK
        string page_title PK
        string unified_screen_name PK
        float bounce_rate
        int event_count
        float key_events
        int screen_page_views
        float screen_page_views_per_session
        int sessions
        float total_revenue
        int total_users
        int user_engagement_duration
    }
    unified_screen_class_report {
        date date
        string unified_screen_class PK
        float average_session_duration
        float bounce_rate
        int conversions
        int screen_page_views
        float total_revenue
        int total_users
        float user_engagement_duration
    }
    landing_page_device_report {
        date date
        string device_category PK
        string landing_page PK
        string session_campaign_id PK
        string session_source_medium PK
        int engaged_sessions
        int event_count
        float key_events
        int screen_page_views
        int sessions
        float total_revenue
        int total_users
    }
```

### E-commerce

* **ecommerce\_item\_report** : métriques au niveau du produit, dont les vues, les vues en liste, les ajouts au panier et les achats.
* **ecommerce\_purchase\_item\_report** : détail des transactions d'achat par article et par identifiant de transaction.

```mermaid
erDiagram
    ecommerce_item_report {
        date date
        string item_brand PK
        string item_category PK
        string item_category2 PK
        string item_category3 PK
        string item_category4 PK
        string item_category5 PK
        string item_id PK
        string item_name PK
        float item_revenue
        int items_added_to_cart
        int items_checked_out
        int items_purchased
        int items_viewed
        int items_viewed_in_list
    }
    ecommerce_purchase_item_report {
        date date
        string item_id PK
        string transaction_id PK
        float item_revenue
        int items_purchased
    }
```

### Technologie et appareils

* **tech\_device\_report** : métriques utilisateur par catégorie d'appareil, modèle et système d'exploitation.
* **tech\_browser\_report** : métriques utilisateur par type de navigateur.
* **funnel\_tech\_report** : étapes de l'entonnoir (event\_name) croisées avec des segments techniques (plateforme, version du système d'exploitation, version du navigateur, résolution d'écran, modèle d'appareil) pour détecter les chutes de conversion limitées à un segment technique précis.

```mermaid
erDiagram
    tech_device_report {
        date date
        string device_category PK
        string device_model PK
        string mobile_device_branding PK
        string mobile_device_model PK
        string operating_system PK
        string operating_system_version PK
        int engaged_sessions
        int event_count
        float key_events
        int sessions
        int total_users
    }
    tech_browser_report {
        date date
        string browser PK
        int engaged_sessions
        float engagement_rate
        int event_count
        float key_events
        int new_users
        float total_revenue
        int total_users
    }
    funnel_tech_report {
        date date
        string browser PK
        string browser_version PK
        string device_category PK
        string event_name PK
        string mobile_device_model PK
        string operating_system_with_version PK
        string platform PK
        string screen_resolution PK
        int event_count
        float key_events
        float total_revenue
        int total_users
    }
```

***

<a href="https://dbdiagram.io/e/67a9ceb2263d6cf9a09b868e/67a9d214263d6cf9a09c02c9" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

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

Contactez le support de QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [https://docs.quanti.io](https://docs.quanti.io/)

</details>
