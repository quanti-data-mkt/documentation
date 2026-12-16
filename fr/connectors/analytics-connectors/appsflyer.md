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

## Pre-built reports

### Rapports agrégés

Ces tables proviennent de l'Aggregate Pull API d'AppsFlyer. Chaque ligne représente des métriques LTV, c'est-à-dire la valeur vie cumulée des utilisateurs ayant installé l'application à une date donnée, agrégée par source média, campagne et dimensions optionnelles. La date de référence est toujours la **date d'installation**, et non la date d'activité.

* **daily** : performance LTV quotidienne par source média et campagne (impressions, clics, CTR, installations, conversions, taux de conversion, sessions, utilisateurs fidèles, coût total, eCPI, revenu total, ROI, ARPU LTV). Une ligne par `date × app_id × view_type × agency × media_source × campaign × conversion_type`. Actualisée en `delete_insert`.

* **partners\_daily** : même granularité et mêmes métriques que `daily`, issues d'un point d'entrée distinct (`partners_by_date_report`). La différence documentée est que `daily` exclut les événements in-app de ses colonnes de revenu. Pour les applications hors e-commerce, les deux tables sont équivalentes. Actualisée en `delete_insert`.

* **geo\_daily** : identique à `partners_daily` avec une dimension `country_code` supplémentaire, soit la table agrégée la plus fine disponible. Une ligne par `date × app_id × view_type × agency × country_code × media_source × campaign × conversion_type`. Actualisée en `delete_insert`.

* **partners** : métriques cumulées sur toute la durée de vie, par source média et campagne (sans dimension de date). Représente les totaux depuis la première installation de l'application. Un nouvel instantané complet est ajouté à chaque exécution : filtrez toujours sur `MAX(_quanti_loaded_at)` pour obtenir le dernier état. Actualisée en `append`.

* **geo** : identique à `partners` avec une dimension `country_code` supplémentaire. Actualisée en `append`.

### Rapports de données brutes

Ces tables fournissent des données d'événements au niveau de l'utilisateur. Chaque ligne représente un événement unique attribué à un utilisateur non organique.

* **installs** : une ligne par installation, avec l'ensemble des champs d'attribution (source média, campagne, ensemble de publicités, annonce, canal, mots-clés), les informations sur l'appareil (plateforme, type d'appareil, version de l'OS, version de l'application, version du SDK), les données géographiques (pays, ville), les identifiants utilisateur (AppsFlyer ID, customer user ID), l'indicateur LAT et les contributeurs de l'attribution multi-touch. Actualisée en `delete_insert`.

* **in\_app\_events** : une ligne par événement in-app réalisé par un utilisateur attribué (par exemple `af_purchase`, `af_login`, `ftd`). Inclut `event_name`, `event_value` (une chaîne encodée en JSON contenant les paramètres propres à l'événement), `event_revenue`, `event_revenue_currency`, `event_revenue_usd` et les dimensions d'attribution héritées de l'installation d'origine. Actualisée en `delete_insert`.

* **uninstalls** : une ligne par désinstallation détectée pour les utilisateurs attribués. La détection repose sur des notifications push silencieuses : `event_time` reflète la date de détection, et non la date réelle de suppression. Les champs d'attribution sont hérités de l'installation d'origine. Actualisée en `delete_insert`.

* **reinstalls** : une ligne par réinstallation d'un utilisateur qui avait désinstallé l'application et a été réattribué à une campagne UA. Inclut à la fois `install_time` (date de réinstallation) et `original_install_time` (date de la toute première installation). Les utilisateurs présents dans `reinstalls` apparaissent aussi dans `installs` : évitez de dédupliquer entre tables sur `appsflyer_id`. Actualisée en `delete_insert`.

{% hint style="warning" %}
**`installs`, `in_app_events` et `uninstalls` nécessitent l'accès aux données brutes.** Si votre abonnement AppsFlyer n'inclut pas les rapports de données brutes, AppsFlyer renvoie une erreur HTTP 400 ou 403 et ces tables restent vides. Ce comportement est normal : aucune action n'est nécessaire de votre côté.
{% endhint %}

{% hint style="warning" %}
**`reinstalls` nécessite une étape d'activation supplémentaire.** Au-delà de l'accès aux données brutes, le point d'entrée des réinstallations doit être explicitement activé par votre CSM AppsFlyer. S'il n'a pas été activé, AppsFlyer renvoie une erreur HTTP 400 (`"Your current subscription package doesn't include raw data reports"`) et la table reste vide. Contactez votre Customer Success Manager AppsFlyer pour demander l'activation.
{% endhint %}

***

<a href="https://dbdiagram.io/e/6a466e9b4ac62e474c17bc7a/6a466f2b36d348d120547e7f" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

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
