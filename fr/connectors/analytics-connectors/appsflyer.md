---
description: 'Connectez AppsFlyer à QUANTI: en suivant notre guide de configuration.'
---

# AppsFlyer

AppsFlyer est une plateforme d'attribution et d'analyse mobile. Ce connecteur collecte les données de performance de vos applications via la Pull API d'AppsFlyer : des rapports LTV agrégés par source média, campagne et zone géographique, ainsi que des données brutes au niveau de l'événement pour les installations, les événements in-app, les désinstallations et les réinstallations.

<a href="https://dbdiagram.io/e/6a466e9b4ac62e474c17bc7a/6a466f2b36d348d120547e7f" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

* Un compte AppsFlyer actif avec au moins une application configurée
* Le rôle **Account Admin** (nécessaire pour récupérer l'API Token V2)
* Pour `installs`, `in_app_events` et `uninstalls` : une offre qui inclut l'**accès aux données brutes**
* Pour `reinstalls` : l'accès aux données brutes **et** une activation explicite par votre CSM AppsFlyer (contactez le support AppsFlyer pour activer ce point d'entrée)

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Saisissez votre API Token V2

Dans AppsFlyer, allez dans **Security center** > **Manage API tokens** et copiez votre API Token V2 (une chaîne JWT de plus de 700 caractères). Seuls les administrateurs du compte ont accès à cette page.

Collez le jeton dans QUANTI: et cliquez sur **Continue**.
{% endstep %}

{% step %}
#### Sélectionnez vos applications

QUANTI: liste toutes les applications accessibles depuis votre compte AppsFlyer. Sélectionnez les applications que vous souhaitez synchroniser. Chaque application est identifiée par son App ID (par exemple `com.example.android` pour Android, `id123456789` pour iOS).

Les applications sans trafic réel (par exemple les applications de test internes) peuvent être incluses : leurs tables seront simplement vides.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Choisissez les tables à activer. Les rapports sont organisés en deux groupes :

* **Rapports agrégés** (`daily`, `geo_daily`, `partners_daily`, `partners`, `geo`) : métriques LTV de synthèse, aucune offre avec données brutes n'est requise.
* **Rapports de données brutes** (`installs`, `in_app_events`, `uninstalls`, `reinstalls`) : données au niveau de l'utilisateur, l'accès aux données brutes doit être inclus dans votre offre AppsFlyer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : donnez un nom unique à votre connecteur
* **Sync frequency** : quotidienne (par défaut) ou hebdomadaire
* **Lookback window** : 7 jours par défaut (jusqu'à 30)
* **Historical data** : jusqu'à 24 mois d'historique
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 9 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="warning" %}
**`installs`, `in_app_events` et `uninstalls` nécessitent l'accès aux données brutes.** Si votre abonnement AppsFlyer n'inclut pas les rapports de données brutes, AppsFlyer renvoie une erreur HTTP 400 ou 403 et ces tables restent vides. Ce comportement est normal : aucune action n'est nécessaire de votre côté.
{% endhint %}

{% hint style="warning" %}
**`reinstalls` nécessite une étape d'activation supplémentaire.** Au-delà de l'accès aux données brutes, le point d'entrée des réinstallations doit être explicitement activé par votre CSM AppsFlyer. S'il n'a pas été activé, AppsFlyer renvoie une erreur HTTP 400 (`"Your current subscription package doesn't include raw data reports"`) et la table reste vide. Contactez votre Customer Success Manager AppsFlyer pour demander l'activation.
{% endhint %}

## Tables de dimensions

### Geo

Métriques de performance cumulées sur toute la durée de vie, agrégées par pays, source média et campagne.

Table: `geo`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `app_id` (clé) | STRING | Identifiant de l'application AppsFlyer |
| `view_type` (clé) | STRING | Périmètre d'attribution : user_acquisition (reattr=false) ou retargeting (reattr=true) ; l'union des deux = vue Unified d'AppsFlyer |
| `agency` (clé) | STRING | Agence d'attribution / PMD (af_prt) ; "None" en cas d'attribution directe (sans agence) |
| `country_code` (clé) | STRING | Code pays ISO 3166-1 alpha-2 (par ex. FR, US, DE) |
| `media_source` (clé) | STRING | Source média d'attribution (par ex. Facebook Ads, organic) |
| `campaign` (clé) | STRING | Nom de la campagne tel que remonté par la source média |
| `conversion_type` (clé) | STRING | Type de conversion de retargeting (re-engagement / re-attribution) ; null pour l'acquisition d'utilisateurs |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre total d'impressions publicitaires dans ce pays |
| `clicks` | INTEGER | Nombre total de clics dans ce pays |
| `ctr` | FLOAT | Taux de clic : clicks / impressions |
| `installs` | INTEGER | Nombre total d'installations non organiques dans ce pays |
| `conversions` | INTEGER | Conversions de retargeting (re-engagements / re-attributions) ; null pour l'acquisition d'utilisateurs |
| `conversion_rate` | FLOAT | Taux de conversion en installations : installations / clics |
| `sessions` | INTEGER | Total des sessions sur la durée de vie des utilisateurs installés dans ce pays |
| `loyal_users` | INTEGER | Total des utilisateurs fidèles parmi les utilisateurs installés dans ce pays |
| `loyal_users_rate` | FLOAT | Part d'utilisateurs fidèles : loyal_users / installs |
| `total_cost` | FLOAT | Dépenses publicitaires totales attribuées à ce pays (dans la devise de l'application) |
| `average_ecpi` | FLOAT | Coût effectif moyen par installation : total_cost / installs |
| `total_revenue` | FLOAT | Chiffre d'affaires total sur la durée de vie des utilisateurs installés dans ce pays (dans la devise de l'application) |
| `roi` | FLOAT | Retour sur investissement : (total_revenue - total_cost) / total_cost |
| `arpu_ltv` | FLOAT | Revenu moyen sur la durée de vie par utilisateur : total_revenue / installs |

</details>

### Partners

Métriques de performance cumulées sur toute la durée de vie, agrégées par source média et campagne.

Table: `partners`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `app_id` (clé) | STRING | Identifiant de l'application AppsFlyer |
| `view_type` (clé) | STRING | Périmètre d'attribution : user_acquisition (reattr=false) ou retargeting (reattr=true) ; l'union des deux = vue Unified d'AppsFlyer |
| `agency` (clé) | STRING | Agence d'attribution / PMD (af_prt) ; "None" en cas d'attribution directe (sans agence) |
| `media_source` (clé) | STRING | Source média d'attribution (par ex. Facebook Ads, organic) |
| `campaign` (clé) | STRING | Nom de la campagne tel que remonté par la source média |
| `conversion_type` (clé) | STRING | Type de conversion de retargeting (re-engagement / re-attribution) ; null pour l'acquisition d'utilisateurs |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre total d'impressions publicitaires |
| `clicks` | INTEGER | Nombre total de clics |
| `ctr` | FLOAT | Taux de clic : clicks / impressions |
| `installs` | INTEGER | Nombre total d'installations non organiques |
| `conversions` | INTEGER | Conversions de retargeting (re-engagements / re-attributions) ; null pour l'acquisition d'utilisateurs |
| `conversion_rate` | FLOAT | Taux de conversion en installations : installations / clics |
| `sessions` | INTEGER | Total des sessions sur la durée de vie des utilisateurs attribués |
| `loyal_users` | INTEGER | Nombre d'utilisateurs ayant 3 sessions ou plus |
| `loyal_users_rate` | FLOAT | Part d'utilisateurs fidèles : loyal_users / installs |
| `total_cost` | FLOAT | Dépenses publicitaires totales (dans la devise de l'application) |
| `average_ecpi` | FLOAT | Coût effectif moyen par installation : total_cost / installs |
| `total_revenue` | FLOAT | Chiffre d'affaires total sur la durée de vie des utilisateurs attribués (dans la devise de l'application) |
| `roi` | FLOAT | Retour sur investissement : (total_revenue - total_cost) / total_cost |
| `arpu_ltv` | FLOAT | Revenu moyen sur la durée de vie par utilisateur : total_revenue / installs |

</details>

## Tables de faits

### Daily

Métriques quotidiennes de performance LTV par source média et campagne, hors événements in-app.

Table: `daily`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date d'installation (YYYY-MM-DD), date d'attribution de la LTV |
| `app_id` (clé) | STRING | Identifiant de l'application AppsFlyer |
| `view_type` (clé) | STRING | Périmètre d'attribution : user_acquisition (reattr=false) ou retargeting (reattr=true) ; l'union des deux = vue Unified d'AppsFlyer |
| `agency` (clé) | STRING | Agence d'attribution / PMD (af_prt) ; "None" en cas d'attribution directe (sans agence) |
| `media_source` (clé) | STRING | Source média d'attribution (par ex. Facebook Ads, organic) |
| `campaign` (clé) | STRING | Nom de la campagne tel que remonté par la source média |
| `conversion_type` (clé) | STRING | Type de conversion de retargeting (re-engagement / re-attribution) ; null pour l'acquisition d'utilisateurs |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre total d'impressions publicitaires, toutes sources média confondues |
| `clicks` | INTEGER | Nombre total de clics, toutes sources média confondues |
| `ctr` | FLOAT | Taux de clic : clicks / impressions |
| `installs` | INTEGER | Nombre total d'installations non organiques à cette date |
| `conversions` | INTEGER | Conversions de retargeting (re-engagements / re-attributions) ; null pour l'acquisition d'utilisateurs |
| `conversion_rate` | FLOAT | Taux de conversion en installations : installations / clics |
| `sessions` | INTEGER | Total des sessions sur la durée de vie des utilisateurs installés à cette date |
| `loyal_users` | INTEGER | Total des utilisateurs fidèles parmi les utilisateurs installés à cette date |
| `loyal_users_rate` | FLOAT | Part d'utilisateurs fidèles : loyal_users / installs |
| `total_cost` | FLOAT | Dépenses publicitaires totales à cette date, toutes sources média confondues (dans la devise de l'application) |
| `average_ecpi` | FLOAT | Coût effectif moyen par installation : total_cost / installs |
| `total_revenue` | FLOAT | Chiffre d'affaires total sur la durée de vie des utilisateurs installés à cette date (dans la devise de l'application) |
| `roi` | FLOAT | Retour sur investissement : (total_revenue - total_cost) / total_cost |
| `arpu_ltv` | FLOAT | Revenu moyen sur la durée de vie par utilisateur : total_revenue / installs |

</details>

### Geo Daily

Métriques quotidiennes de performance sur toute la durée de vie par pays, source média et campagne.

Table: `geo_daily`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date d'installation (YYYY-MM-DD), date d'attribution de la LTV |
| `app_id` (clé) | STRING | Identifiant de l'application AppsFlyer |
| `view_type` (clé) | STRING | Périmètre d'attribution : user_acquisition (reattr=false) ou retargeting (reattr=true) ; l'union des deux = vue Unified d'AppsFlyer |
| `agency` (clé) | STRING | Agence d'attribution / PMD (af_prt) ; "None" en cas d'attribution directe (sans agence) |
| `country_code` (clé) | STRING | Code pays ISO 3166-1 alpha-2 (par ex. FR, US, DE) |
| `media_source` (clé) | STRING | Source média d'attribution (par ex. Facebook Ads, organic) |
| `campaign` (clé) | STRING | Nom de la campagne tel que remonté par la source média |
| `conversion_type` (clé) | STRING | Type de conversion de retargeting (re-engagement / re-attribution) ; null pour l'acquisition d'utilisateurs |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces dans ce pays à cette date d'installation |
| `clicks` | INTEGER | Nombre de clics dans ce pays à cette date d'installation |
| `ctr` | FLOAT | Taux de clic : clicks / impressions |
| `installs` | INTEGER | Nombre d'installations non organiques dans ce pays à cette date |
| `conversions` | INTEGER | Conversions de retargeting (re-engagements / re-attributions) ; null pour l'acquisition d'utilisateurs |
| `conversion_rate` | FLOAT | Taux de conversion en installations : installations / clics |
| `sessions` | INTEGER | Total des sessions sur la durée de vie des utilisateurs installés dans ce pays à cette date |
| `loyal_users` | INTEGER | Utilisateurs fidèles parmi les utilisateurs ayant installé dans ce pays à cette date |
| `loyal_users_rate` | FLOAT | Part d'utilisateurs fidèles : loyal_users / installs |
| `total_cost` | FLOAT | Dépenses publicitaires attribuées à ce pays et à cette date (dans la devise de l'application) |
| `average_ecpi` | FLOAT | Coût effectif moyen par installation : total_cost / installs |
| `total_revenue` | FLOAT | Chiffre d'affaires total sur la durée de vie des utilisateurs installés dans ce pays à cette date (dans la devise de l'application) |
| `roi` | FLOAT | Retour sur investissement : (total_revenue - total_cost) / total_cost |
| `arpu_ltv` | FLOAT | Revenu moyen sur la durée de vie par utilisateur : total_revenue / installs |

</details>

### In-app Events

Données brutes au niveau événement des actions in-app réalisées par les utilisateurs non organiques.

Table: `in_app_events`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `event_time` (clé) | TIMESTAMP | Date et heure de l'événement in-app (UTC) |
| `app_id` (clé) | STRING | Identifiant de l'application AppsFlyer |
| `traffic_type` (clé) | STRING | Type de trafic : non_organic (payant/attribué) ou organic |
| `appsflyer_id` (clé) | STRING | Identifiant unique d'appareil AppsFlyer |
| `event_name` (clé) | STRING | Nom de l'événement in-app (par ex. af_purchase, af_login, ftd) |
| `install_time` | TIMESTAMP | Date et heure de l'installation d'origine (UTC) |
| `media_source` | STRING | Source média d'attribution de l'installation d'origine |
| `campaign` | STRING | Nom de la campagne de l'installation d'origine |
| `adset` | STRING | Nom de l'ensemble de publicités de l'installation d'origine |
| `ad` | STRING | Nom de l'annonce de l'installation d'origine |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 de l'utilisateur |
| `platform` | STRING | Plateforme de l'appareil (ios ou android) |
| `device_type` | STRING | Nom du modèle de l'appareil |
| `os_version` | STRING | Version du système d'exploitation |
| `app_version` | STRING | Version de l'application au moment de l'événement |
| `customer_user_id` | STRING | Identifiant utilisateur propre à l'annonceur (s'il est défini via le SDK) |
| `event_value` | STRING | Paramètres de l'événement encodés en JSON (par ex. chiffre d'affaires, nom de l'article, quantité), stockés en STRING |
| `event_revenue_currency` | STRING | Devise du chiffre d'affaires de l'événement (code ISO 4217) |
| `is_retargeting` | BOOLEAN | Indique si l'utilisateur a été attribué via une campagne de retargeting |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `event_revenue` | FLOAT | Chiffre d'affaires extrait de event_value (dans event_revenue_currency) |
| `event_revenue_usd` | FLOAT | Chiffre d'affaires converti en USD |

</details>

### Installs

Données d'attribution brutes au niveau de l'installation pour les utilisateurs non organiques.

Table: `installs`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `install_time` (clé) | TIMESTAMP | Date et heure de l'installation (UTC) |
| `app_id` (clé) | STRING | Identifiant de l'application AppsFlyer |
| `traffic_type` (clé) | STRING | Type de trafic : non_organic (payant/attribué) ou organic |
| `appsflyer_id` (clé) | STRING | Identifiant unique d'appareil AppsFlyer, généré à la première ouverture de l'application |
| `media_source` | STRING | Source média d'attribution (par ex. Facebook Ads, organic) |
| `campaign` | STRING | Nom de la campagne tel que remonté par la source média |
| `adset` | STRING | Nom de l'ensemble de publicités / du groupe d'annonces |
| `ad` | STRING | Nom de l'annonce / nom de la création |
| `channel` | STRING | Canal de distribution au sein de la source média |
| `keywords` | STRING | Mots-clés utilisés pour l'attribution basée sur la recherche |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 (d'après la géolocalisation IP au moment du clic) |
| `city` | STRING | Ville de l'installation (d'après la géolocalisation IP) |
| `platform` | STRING | Plateforme de l'appareil (ios ou android) |
| `device_type` | STRING | Nom du modèle de l'appareil (ex. iPhone14,3) |
| `os_version` | STRING | Version du système d'exploitation au moment de l'installation |
| `app_version` | STRING | Version de l'application installée |
| `sdk_version` | STRING | Version du SDK AppsFlyer intégré à l'application |
| `customer_user_id` | STRING | Identifiant utilisateur propre à l'annonceur (s'il est défini via le SDK) |
| `is_lat` | BOOLEAN | Indique si Limit Ad Tracking était activé sur l'appareil |
| `is_retargeting` | BOOLEAN | Indique si attribué à une campagne de retargeting |
| `retargeting_conversion_type` | STRING | Type de retargeting (re-engagement ou re-attribution), null si is_retargeting = false |
| `contributor_1_media_source` | STRING | Source média du premier contact en attribution multi-touch |
| `contributor_1_campaign` | STRING | Campagne du premier contact en attribution multi-touch |

</details>

### Partners Daily

Métriques quotidiennes de performance sur toute la durée de vie par source média et campagne.

Table: `partners_daily`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date d'installation (YYYY-MM-DD), date d'attribution de la LTV |
| `app_id` (clé) | STRING | Identifiant de l'application AppsFlyer |
| `view_type` (clé) | STRING | Périmètre d'attribution : user_acquisition (reattr=false) ou retargeting (reattr=true) ; l'union des deux = vue Unified d'AppsFlyer |
| `agency` (clé) | STRING | Agence d'attribution / PMD (af_prt) ; "None" en cas d'attribution directe (sans agence) |
| `media_source` (clé) | STRING | Source média d'attribution (par ex. Facebook Ads, organic) |
| `campaign` (clé) | STRING | Nom de la campagne tel que remonté par la source média |
| `conversion_type` (clé) | STRING | Type de conversion de retargeting (re-engagement / re-attribution) ; null pour l'acquisition d'utilisateurs |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces à cette date d'installation |
| `clicks` | INTEGER | Nombre de clics à cette date d'installation |
| `ctr` | FLOAT | Taux de clic : clicks / impressions |
| `installs` | INTEGER | Nombre d'installations non organiques à cette date |
| `conversions` | INTEGER | Conversions de retargeting (re-engagements / re-attributions) ; null pour l'acquisition d'utilisateurs |
| `conversion_rate` | FLOAT | Taux de conversion en installations : installations / clics |
| `sessions` | INTEGER | Total des sessions sur la durée de vie des utilisateurs installés à cette date |
| `loyal_users` | INTEGER | Nombre d'utilisateurs fidèles parmi les utilisateurs ayant installé à cette date |
| `loyal_users_rate` | FLOAT | Part d'utilisateurs fidèles : loyal_users / installs |
| `total_cost` | FLOAT | Dépenses publicitaires attribuées à cette date d'installation (dans la devise de l'application) |
| `average_ecpi` | FLOAT | Coût effectif moyen par installation : total_cost / installs |
| `total_revenue` | FLOAT | Chiffre d'affaires total sur la durée de vie des utilisateurs installés à cette date (dans la devise de l'application) |
| `roi` | FLOAT | Retour sur investissement : (total_revenue - total_cost) / total_cost |
| `arpu_ltv` | FLOAT | Revenu moyen sur la durée de vie par utilisateur : total_revenue / installs |

</details>

### Reinstalls

Données brutes d'attribution au niveau de la réinstallation pour les utilisateurs réacquis via des campagnes UA.

Table: `reinstalls`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `install_time` (clé) | TIMESTAMP | Date et heure de la réinstallation (UTC) |
| `app_id` (clé) | STRING | Identifiant de l'application AppsFlyer |
| `traffic_type` (clé) | STRING | Type de trafic : non_organic (payant/attribué) ou organic |
| `appsflyer_id` (clé) | STRING | Identifiant unique d'appareil AppsFlyer |
| `media_source` | STRING | Source média d'attribution de la campagne de réinstallation |
| `campaign` | STRING | Nom de la campagne ayant généré la réinstallation |
| `adset` | STRING | Nom de l'ensemble de publicités de la campagne de réinstallation |
| `ad` | STRING | Nom de l'annonce de la campagne de réinstallation |
| `channel` | STRING | Canal de distribution au sein de la source média |
| `keywords` | STRING | Mots-clés utilisés pour l'attribution basée sur la recherche |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 de l'utilisateur |
| `city` | STRING | Ville de l'utilisateur (d'après la géolocalisation IP au moment du clic) |
| `platform` | STRING | Plateforme de l'appareil (ios ou android) |
| `device_type` | STRING | Nom du modèle de l'appareil |
| `os_version` | STRING | Version du système d'exploitation au moment de la réinstallation |
| `app_version` | STRING | Version de l'application réinstallée |
| `sdk_version` | STRING | Version du SDK AppsFlyer intégré à l'application |
| `customer_user_id` | STRING | Identifiant utilisateur propre à l'annonceur (s'il est défini via le SDK) |
| `original_install_time` | TIMESTAMP | Date et heure de la toute première installation de l'utilisateur (UTC) |
| `is_lat` | BOOLEAN | Indique si Limit Ad Tracking était activé sur l'appareil |

</details>

### Uninstalls

Données brutes au niveau désinstallation pour les utilisateurs non organiques.

Table: `uninstalls`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `event_time` (clé) | TIMESTAMP | Date et heure de détection de la désinstallation (UTC) |
| `app_id` (clé) | STRING | Identifiant de l'application AppsFlyer |
| `traffic_type` (clé) | STRING | Type de trafic : non_organic (payant/attribué) ou organic |
| `appsflyer_id` (clé) | STRING | Identifiant unique d'appareil AppsFlyer |
| `install_time` | TIMESTAMP | Date et heure de l'installation d'origine (UTC) |
| `media_source` | STRING | Source média d'attribution de l'installation d'origine |
| `campaign` | STRING | Nom de la campagne de l'installation d'origine |
| `adset` | STRING | Nom de l'ensemble de publicités de l'installation d'origine |
| `ad` | STRING | Nom de l'annonce de l'installation d'origine |
| `country_code` | STRING | Code pays ISO 3166-1 alpha-2 de l'utilisateur |
| `city` | STRING | Ville de l'utilisateur (d'après la géolocalisation IP au moment de l'installation) |
| `platform` | STRING | Plateforme de l'appareil (ios ou android) |
| `device_type` | STRING | Nom du modèle de l'appareil |
| `os_version` | STRING | Version du système d'exploitation |
| `app_version` | STRING | Version de l'application au moment de la désinstallation |
| `customer_user_id` | STRING | Identifiant utilisateur propre à l'annonceur (s'il est défini via le SDK) |
| `is_retargeting` | BOOLEAN | Indique si l'utilisateur a été attribué via une campagne de retargeting |

</details>

<!-- End of the pre-built reports -->

## Notes

**`total_cost`, `roi`, `total_revenue` : Cost API requise**

Ces colonnes valent `NULL` pour tous les comptes qui n'ont pas activé la Cost API ou ROI360 dans AppsFlyer. C'est normal pour les applications hors e-commerce (utilitaires, GPS, etc.) qui ne suivent pas le revenu in-app et ne synchronisent pas leurs dépenses publicitaires.

**`view_type` : user\_acquisition ou retargeting**

Le champ `view_type` distingue deux périmètres d'attribution :

* `user_acquisition` : trafic d'acquisition classique (nouveaux utilisateurs, `reattr=false`).
* `retargeting` : trafic de réengagement et de réattribution (`reattr=true`).

La vue **Unified** du tableau de bord AppsFlyer correspond à `user_acquisition` + `retargeting` cumulés. Les lignes où `view_type = retargeting` ont souvent des métriques à `NULL` si aucune campagne de retargeting n'est active.

**Écart d'impressions et de clics avec le tableau de bord AppsFlyer**

Un écart structurel de 3 % à 6 % sur les impressions et les clics est attendu sur les campagnes iOS (principalement Facebook Ads). Il s'explique par l'absence de déduplication SKAN/SSOT dans le standard Pull API Aggregate utilisé par ce connecteur. Le tableau de bord Unified d'AppsFlyer applique cette déduplication en interne. Le nombre d'installations n'est pas affecté et correspond exactement. Cet écart ne peut pas être résorbé sans activer le SSOT Data Locker auprès d'AppsFlyer.

**`partners` et `geo` : tables d'instantanés**

Ces deux tables accumulent un instantané complet par exécution. Pour éviter les doubles comptages, filtrez toujours sur l'instantané le plus récent avant de les interroger :

```sql
SELECT * FROM `your_dataset.partners`
WHERE _quanti_loaded_at = (SELECT MAX(_quanti_loaded_at) FROM `your_dataset.partners`)
```

**`event_value` dans `in_app_events`**

La colonne `event_value` est une chaîne encodée en JSON. Extrayez des champs précis avec `JSON_VALUE` :

```sql
SELECT
  event_name,
  CAST(JSON_VALUE(event_value, '$.af_revenue') AS FLOAT64) AS revenue,
  JSON_VALUE(event_value, '$.af_currency') AS currency
FROM `your_dataset.in_app_events`
WHERE event_name = 'af_purchase'
```
