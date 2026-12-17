---
description: 'Connectez Outbrain à QUANTI: en suivant notre guide de configuration.'
---

# Outbrain

<a href="https://dbdiagram.io/e/685aa0a9f413ba35089e41de/685aa60ff413ba35089f894a" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

La connexion d'Outbrain à QUANTI: nécessite l'accès à un compte [Outbrain](https://my.outbrain.com/login).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

* Utilisez votre nom d'utilisateur et votre mot de passe pour permettre à QUANTI: d'accéder à vos données.
* Informations du connecteur
  1. Connector Name : donnez un nom à votre connecteur. Il doit être unique.
  2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
* Sélectionnez les comptes à synchroniser.
* Sélectionnez les requêtes : vous pouvez sélectionner les requêtes prédéfinies que vous souhaitez synchroniser.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 8 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Campaign History

Données de dimension des campagnes Outbrain.

Table: `campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de la campagne Outbrain. |
| `last_modified` | TIMESTAMP | Date de dernière modification de la campagne (modifications de name, enabled, cpc ou archived uniquement). |
| `auto_archived` | BOOLEAN | Indique si la campagne est archivée. |
| `auto_expiration_of_ads` | INTEGER | Nombre de jours au bout desquels les liens promus de la campagne expirent (après la date de publication si elle est connue, sinon la date de création). |
| `budget_id` | STRING | ID du budget sur lequel la campagne dépense. |
| `budget_last_modified` | TIMESTAMP | Date de dernière modification du budget de la campagne. |
| `campaign_on_air` | BOOLEAN | Indique si la campagne est actuellement en diffusion (statut en direct). |
| `content_type` | STRING | Type de contenu de la campagne : ARTICLES ou NATIVE_VIDEO. |
| `cpc` | FLOAT | Enchère au coût par clic de la campagne. |
| `cpc_per_ad_enabled` | BOOLEAN | Indique si la fonctionnalité CPC Per Ad est activée ; sinon, les changements de CPC sur les liens sponsorisés sont ignorés. |
| `creation_time` | TIMESTAMP | Date de création de la campagne. |
| `enabled` | BOOLEAN | Indique si la campagne est activée. |
| `marketer_id` | STRING | ID du marketer (compte publicitaire) propriétaire de la campagne. |
| `marketer_last_modified` | TIMESTAMP |  |
| `minimum_cpc` | FLOAT | Coût par clic minimal possible pour la campagne. |
| `name` | STRING | Nom de la campagne. |
| `on_air_reason` | STRING | Motif du statut de diffusion de la campagne (par ex. CAMPAIGN_DISABLED, CAMPAIGN_FLY_DATES_PAST). |
| `prefix_tracking_code` | STRING | URL de préfixe du marketer placée avant l'URL du lien sponsorisé. |
| `prefix_tracking_code_encode` | BOOLEAN | Indique si l'URL du lien sponsorisé est encodée après le code de suivi en préfixe. |
| `readonly` | BOOLEAN |  |
| `start_hour` | INTEGER | Heure de la journée à laquelle la campagne démarre (nécessite un budget DAILY ou AUTOMATIC). |
| `targets_android` | BOOLEAN | Indique si la campagne cible le système d'exploitation Android. |
| `targets_chrome` | BOOLEAN | Indique si la campagne cible le navigateur Chrome. |
| `targets_desktop` | BOOLEAN | Indique si la campagne cible la plateforme ordinateur. |
| `targets_exclude_ad_block_users` | BOOLEAN | Indique si la campagne ne promeut le contenu qu'auprès des utilisateurs sans bloqueur de publicités. |
| `targets_firefox` | BOOLEAN | Indique si la campagne cible le navigateur Firefox. |
| `targets_in_app` | BOOLEAN | Indique si la campagne cible la navigation dans les applications. |
| `targets_include_cellular_network` | BOOLEAN | Indique si la campagne cible les réseaux mobiles (false signifie Wi-Fi uniquement). |
| `targets_internet_explorer` | BOOLEAN | Indique si la campagne cible le navigateur Internet Explorer. |
| `targets_ios` | BOOLEAN | Indique si la campagne cible le système d'exploitation iOS. |
| `targets_mac_os` | BOOLEAN | Indique si la campagne cible le système d'exploitation macOS. |
| `targets_mobile` | BOOLEAN | Indique si la campagne cible la plateforme mobile. |
| `targets_native_placements_enabled` | BOOLEAN | Indique si la campagne est diffusée exclusivement sur des emplacements High Impact. |
| `targets_opera` | BOOLEAN | Indique si la campagne cible le navigateur Opera. |
| `targets_other_browser` | BOOLEAN | Indique si la campagne cible d'autres navigateurs. |
| `targets_other_os` | BOOLEAN | Indique si la campagne cible d'autres systèmes d'exploitation. |
| `targets_safari` | BOOLEAN | Indique si la campagne cible le navigateur Safari. |
| `targets_samsung` | BOOLEAN | Indique si la campagne cible le navigateur Samsung. |
| `targets_tablet` | BOOLEAN | Indique si la campagne cible la plateforme tablette. |
| `targets_uc_browser` | BOOLEAN | Indique si la campagne cible le navigateur UC Browser. |
| `targets_windows` | BOOLEAN | Indique si la campagne cible le système d'exploitation Windows. |

</details>

### Marketer History

Données de dimension des marketers pour Outbrain.

Table: `marketer_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du marketer Outbrain (compte publicitaire). |
| `last_modified` | TIMESTAMP | Date de dernière modification du marketer. |
| `creation_time` | TIMESTAMP | Date de création du marketer. |
| `enabled` | BOOLEAN | Indique si le marketer est activé. |
| `name` | STRING | Nom du marketer. |

</details>

### Promoted Link History

Données de dimension des liens promus Outbrain.

Table: `promoted_link_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du lien sponsorisé (annonce). |
| `last_modified` | TIMESTAMP | Date de dernière modification du lien sponsorisé. |
| `approval_status` | STRING | Statut d'examen du contenu du lien promu : APPROVED, PENDING ou REJECTED. |
| `approval_status_is_editable` | BOOLEAN | Indique si le lien sponsorisé peut être modifié (true tant que sa vérification est en attente). |
| `archived` | BOOLEAN | Indique si le lien sponsorisé est archivé. |
| `base_url` | STRING | URL avec laquelle le lien sponsorisé a été créé. |
| `cached_image_url` | STRING | URL de l'image du lien sponsorisé mise en cache par Outbrain. |
| `call_to_action_type` | STRING | Type d'appel à l'action du lien sponsorisé (par ex. NONE, APPLY_NOW, BOOK_NOW). |
| `call_to_action_value` | STRING | Libellé traduit de l'incitation à l'action. |
| `campaign_id` | STRING | ID de la campagne à laquelle appartient le lien sponsorisé. |
| `campaign_last_modified` | TIMESTAMP |  |
| `cpc_adjustment` | FLOAT | Ajustement d'enchère CPC du lien sponsorisé par rapport au CPC de la campagne (entre -1 et 10). |
| `creation_time` | TIMESTAMP | Date de création du lien sponsorisé. |
| `document_id` | STRING | ID du document (l'URL du lien sponsorisé) auquel appartient le lien sponsorisé. |
| `document_language` | STRING | Code de langue à 2 lettres du lien sponsorisé, détecté depuis son URL. |
| `enabled` | BOOLEAN | Indique si le lien sponsorisé est diffusé. |
| `image_meta_data_id` | STRING | Identifiant unique de l'image du lien sponsorisé. |
| `section_name` | STRING | Nom de la rubrique du site vers laquelle pointe l'URL du lien promu. |
| `site_name` | STRING |  |
| `status_reason` | STRING | Motif indiqué quand le lien promu n'est pas diffusé. |
| `text` | STRING | Texte (titre) du lien sponsorisé. |
| `url` | STRING | URL vers laquelle les visiteurs sont redirigés au clic sur le lien sponsorisé. |

</details>

### Publisher History

Données de dimension des éditeurs Outbrain.

Table: `publisher_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant de l'éditeur. |
| `name` | STRING | Nom de l'éditeur. |
| `url` | STRING | URL du site de l'éditeur. |

</details>

## Tables de faits

### Campaign Conversion Report

Statistiques de conversion des campagnes Outbrain.

Table: `campaign_conversion_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne Outbrain. |
| `day` (clé) | DATE | Jour de reporting des statistiques. |
| `name` (clé) | STRING | Nom du pixel de conversion (événement de conversion) auquel se rapportent les métriques. |
| `platform` (clé) | STRING | Plateforme de l'appareil du résultat : DESKTOP, TABLET ou MOBILE. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `average_value` | FLOAT | Valeur de conversion moyenne des conversions après clic (sumValue / conversions), pour ce pixel de conversion. |
| `conversion_rate` | FLOAT | Taux de conversions issues de clics par clic, en pourcentage (conversions / clics), pour ce pixel de conversion. |
| `conversions` | FLOAT | Nombre de conversions issues de clics. Rapportées par date de conversion par défaut, pour ce pixel de conversion. |
| `cpa` | FLOAT | Coût moyen par acquisition pour les conversions après clic (spend / conversions), pour ce pixel de conversion. |
| `roas` | FLOAT | Retour sur dépenses publicitaires des conversions attribuées aux clics (sumValue / dépenses), pour ce pixel de conversion. |
| `sum_value` | FLOAT | Valeur de conversion totale déclarée pour les conversions issues des clics, pour ce pixel de conversion. |
| `total_average_value` | FLOAT | Valeur de conversion moyenne de toutes les conversions, après clic et après vue (totalSumValue / totalConversions), pour ce pixel de conversion. |
| `total_conversions` | FLOAT | Nombre total de conversions, issues des clics et des vues. Rapportées par date de conversion par défaut, pour ce pixel de conversion. |
| `total_cpa` | FLOAT | Coût moyen par acquisition pour toutes les conversions (spend / totalConversions), pour ce pixel de conversion. |
| `total_roas` | FLOAT | Retour sur dépenses publicitaires des conversions attribuées aux clics ou aux vues (totalSumValue / dépenses), pour ce pixel de conversion. |
| `total_sum_value` | FLOAT | Valeur de conversion totale déclarée pour toutes les conversions, issues des clics et des vues, pour ce pixel de conversion. |
| `view_average_value` | FLOAT | Valeur de conversion moyenne des conversions après vue (viewSumValue / viewConversions), pour ce pixel de conversion. |
| `view_conversion_rate` | FLOAT | Taux de conversions après vue par impression visible, en pourcentage, pour ce pixel de conversion. |
| `view_conversions` | FLOAT | Nombre de conversions après vue de la campagne sur cette plateforme (total au niveau de la campagne, répété sur chaque ligne de pixel de conversion). |
| `view_sum_value` | FLOAT | Valeur de conversion totale déclarée pour les conversions post-view, pour ce pixel de conversion. |

</details>

### Campaign Report

Statistiques des campagnes Outbrain.

Table: `campaign_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne Outbrain. |
| `day` (clé) | DATE | Jour de reporting des statistiques. |
| `platform` (clé) | STRING | Plateforme de l'appareil du résultat : DESKTOP, TABLET ou MOBILE. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `average_value` | FLOAT | Valeur de conversion moyenne des conversions après clic (sumValue / conversions). |
| `clicks` | INTEGER | Nombre de clics sur les liens promus. |
| `conversion_rate` | FLOAT | Taux de conversions issues de clics par clic, en pourcentage (conversions / clics). |
| `conversions` | FLOAT | Nombre de conversions issues de clics. Rapportées par date de conversion par défaut. |
| `cpa` | FLOAT | Coût moyen par acquisition pour les conversions après clic (spend / conversions). |
| `ctr` | FLOAT | Taux de clic, en pourcentage (clicks / impressions). |
| `ecpc` | FLOAT | Coût moyen effectif par clic (spend / clicks). |
| `impressions` | INTEGER | Nombre d'impressions des liens promus. |
| `spend` | FLOAT | Montant dépensé. |
| `sum_value` | FLOAT | Valeur de conversion totale déclarée pour les conversions issues des clics. |
| `total_average_value` | FLOAT | Valeur de conversion moyenne de toutes les conversions, après clic et après vue (totalSumValue / totalConversions). |
| `total_conversions` | FLOAT | Nombre total de conversions, issues des clics et des vues. Rapportées par date de conversion par défaut. |
| `total_cpa` | FLOAT | Coût moyen par acquisition pour toutes les conversions (spend / totalConversions). |
| `total_sum_value` | FLOAT | Valeur de conversion totale déclarée pour toutes les conversions, issues des clics et des vues. |
| `view_average_value` | FLOAT | Valeur de conversion moyenne des conversions après vue (viewSumValue / viewConversions). |
| `view_conversion_rate` | FLOAT | Taux de conversions après vue par impression visible, en pourcentage. |
| `view_sum_value` | FLOAT | Valeur de conversion totale déclarée pour les conversions post-view. |
| `view_conversions` | FLOAT | Nombre de conversions après vue. Rapportées par date de conversion par défaut. |

</details>

### Promoted Link Report

Statistiques des liens promus Outbrain.

Table: `promoted_link_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `day` (clé) | DATE | Jour de reporting des statistiques. |
| `promoted_link_id` (clé) | STRING | ID du lien sponsorisé (annonce). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `average_value` | FLOAT | Valeur de conversion moyenne des conversions après clic (sumValue / conversions). |
| `clicks` | INTEGER | Nombre de clics sur les liens promus. |
| `conversion_rate` | FLOAT | Taux de conversions issues de clics par clic, en pourcentage (conversions / clics). |
| `conversions` | FLOAT | Nombre de conversions issues de clics. Rapportées par date de conversion par défaut. |
| `cpa` | FLOAT | Coût moyen par acquisition pour les conversions après clic (spend / conversions). |
| `ctr` | FLOAT | Taux de clic, en pourcentage (clicks / impressions). |
| `ecpc` | FLOAT | Coût moyen effectif par clic (spend / clicks). |
| `impressions` | INTEGER | Nombre d'impressions des liens promus. |
| `spend` | FLOAT | Montant dépensé. |
| `sum_value` | FLOAT | Valeur de conversion totale déclarée pour les conversions issues des clics. |
| `total_average_value` | FLOAT | Valeur de conversion moyenne de toutes les conversions, après clic et après vue (totalSumValue / totalConversions). |
| `total_conversions` | FLOAT | Nombre total de conversions, issues des clics et des vues. Rapportées par date de conversion par défaut. |
| `total_cpa` | FLOAT | Coût moyen par acquisition pour toutes les conversions (spend / totalConversions). |
| `total_sum_value` | FLOAT | Valeur de conversion totale déclarée pour toutes les conversions, issues des clics et des vues. |
| `view_average_value` | FLOAT | Valeur de conversion moyenne des conversions après vue (viewSumValue / viewConversions). |
| `view_conversion_rate` | FLOAT | Taux de conversions après vue par impression visible, en pourcentage. |
| `view_sum_value` | FLOAT | Valeur de conversion totale déclarée pour les conversions post-view. |
| `view_conversions` | FLOAT | Nombre de conversions après vue. Rapportées par date de conversion par défaut. |

</details>

### Publisher Report

Statistiques des éditeurs Outbrain.

Table: `publisher_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `day` (clé) | DATE | Jour de reporting des statistiques. |
| `publisher_id` (clé) | STRING | ID de l'éditeur (site de contenu) sur lequel le contenu sponsorisé est apparu. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `average_value` | FLOAT | Valeur de conversion moyenne des conversions après clic (sumValue / conversions). |
| `clicks` | INTEGER | Nombre de clics sur les liens promus. |
| `conversion_rate` | FLOAT | Taux de conversions issues de clics par clic, en pourcentage (conversions / clics). |
| `conversions` | FLOAT | Nombre de conversions issues de clics. Rapportées par date de conversion par défaut. |
| `cpa` | FLOAT | Coût moyen par acquisition pour les conversions après clic (spend / conversions). |
| `ctr` | FLOAT | Taux de clic, en pourcentage (clicks / impressions). |
| `ecpc` | FLOAT | Coût moyen effectif par clic (spend / clicks). |
| `impressions` | INTEGER | Nombre d'impressions des liens promus. |
| `spend` | FLOAT | Montant dépensé. |
| `sum_value` | FLOAT | Valeur de conversion totale déclarée pour les conversions issues des clics. |
| `total_average_value` | FLOAT | Valeur de conversion moyenne de toutes les conversions, après clic et après vue (totalSumValue / totalConversions). |
| `total_conversions` | FLOAT | Nombre total de conversions, issues des clics et des vues. Rapportées par date de conversion par défaut. |
| `total_cpa` | FLOAT | Coût moyen par acquisition pour toutes les conversions (spend / totalConversions). |
| `total_sum_value` | FLOAT | Valeur de conversion totale déclarée pour toutes les conversions, issues des clics et des vues. |
| `view_average_value` | FLOAT | Valeur de conversion moyenne des conversions après vue (viewSumValue / viewConversions). |
| `view_conversion_rate` | FLOAT | Taux de conversions après vue par impression visible, en pourcentage. |
| `view_sum_value` | FLOAT | Valeur de conversion totale déclarée pour les conversions post-view. |
| `view_conversions` | FLOAT | Nombre de conversions après vue. Rapportées par date de conversion par défaut. |

</details>

<!-- End of the pre-built reports -->
