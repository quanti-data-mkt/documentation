---
description: 'Connectez Pinterest à QUANTI: en suivant notre guide de configuration.'
---

# Pinterest

<a href="https://dbdiagram.io/e/68e7ba6bd2b621e42211ab2b/68e7be77d2b621e422129949" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Pinterest Ads à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte Pinterest Business** : un compte Pinterest Business avec des campagnes publicitaires actives
* **Accès au compte publicitaire** : un accès Admin ou Analyst au ou aux comptes publicitaires Pinterest que vous souhaitez connecter
* **Campagnes actives** : au moins une campagne publicitaire active ou passée, pour récupérer des données de performance
* **Accès à l'API** : l'accès à l'API doit être activé sur votre compte Pinterest (il est accordé automatiquement aux comptes Business)

***

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez la connexion Pinterest**

* Cliquez sur **Connect to Pinterest**
* Vous serez redirigé vers la page d'autorisation de Pinterest
* Connectez-vous avec les identifiants de votre compte Pinterest Business
* Passez en revue les autorisations demandées et acceptez-les :
  * See all of your advertising data, including ads, ad groups, campaigns etc
  * Afficher vos comptes utilisateurs et vos abonnés
* Cliquez sur **Allow** pour accorder l'accès
{% endstep %}

{% step %}
**Informations du connecteur**

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'identifiant du dataset BigQuery où les tables seront créées
  * Le dataset sera créé automatiquement s'il n'existe pas
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Sélectionnez le ou les comptes**

* Sélectionnez le ou les comptes que QUANTI: doit connecter
* Vous pouvez sélectionner plusieurs comptes publicitaires pour suivre la performance de différents comptes
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Sélectionnez les requêtes**

* Passez en revue les pre-built reports disponibles
* Toutes les tables sont sélectionnées par défaut : vous pouvez désélectionner celles dont vous n'avez pas besoin
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Paramètres d'attribution** _(facultatif)_

Configurez la manière dont Pinterest attribue les conversions dans vos tables de rapport. Ces trois champs sont facultatifs : les laisser vides conserve le comportement actuel (les valeurs par défaut de l'API Pinterest s'appliquent).

| Champ | Paramètre d'API | Valeurs autorisées | Valeur par défaut |
|---|---|---|---|
| **Click Attribution Window** | `click_window_days` | 1 / 7 / 30 / 60 | 30 |
| **View Attribution Window** | `view_window_days` | 1 / 7 / 30 / 60 | 1 |
| **Conversion Report Time** | `conversion_report_time` | `TIME_OF_AD_ACTION` / `TIME_OF_CONVERSION` | `TIME_OF_AD_ACTION` |

{% hint style="warning" %}
**View Attribution Window ne peut pas dépasser Click Attribution Window.** Les combinaisons valides (clic, vue) sont : (60, 60) (60, 30) (60, 7) (60, 1) (30, 30) (30, 7) (30, 1) (7, 7) (7, 1) (1, 1).
{% endhint %}

{% hint style="info" %}
**Conversion Report Time** détermine la date utilisée pour rapporter les conversions :
* `TIME_OF_AD_ACTION` : la conversion est rapportée à la date à laquelle l'utilisateur a interagi avec l'annonce (valeur par défaut)
* `TIME_OF_CONVERSION` : la conversion est rapportée à la date à laquelle l'utilisateur a réalisé la conversion

Ces paramètres ne concernent que **Campaign Report**, **Ad Group Report** et **Pin Promotion Report**. Les tables d'historique et de dimensions ne sont pas concernées.
{% endhint %}
{% endstep %}

{% step %}
**Terminez la configuration**

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Cliquez sur **Save**
* Pour la première synchronisation, vous avez les options suivantes :
  * Activer la synchronisation automatique, pour des synchronisations récurrentes selon vos paramètres de synchronisation, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancer immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation
* Rendez-vous dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 10 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Ad Group History

Informations d'attributs au niveau des groupes d'annonces. Suivre jour par jour le statut et les attributs des groupes d'annonces Pinterest.

Table: `ad_group_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces. |
| `ad_group_name` | STRING | Nom du groupe d'annonces. |
| `status` | STRING | Statut du groupe d'annonces. |
| `budget` | INTEGER | Budget du groupe d'annonces en micro-unités de devise. |
| `bid_amount` | INTEGER | Prix d'enchère en micro-unités de devise. |
| `optimization_goal` | STRING |  |
| `budget_type` | STRING | Type de budget : DAILY (les dépenses quotidiennes ne dépasseront pas le budget) ou LIFETIME. |
| `start_time` | TIMESTAMP | Date de début programmée du groupe d'annonces, horodatage Unix. |
| `end_time` | TIMESTAMP | Date de fin programmée du groupe d'annonces, horodatage Unix. |
| `targeting_spec` | STRING | Spécification de ciblage du groupe d'annonces. |
| `lifetime_frequency_cap` | INTEGER | Limite du nombre de fois où une épingle sponsorisée de ce groupe d'annonces peut être affichée à un même utilisateur Pinterest sur les 30 derniers jours glissants (groupes d'annonces au CPM uniquement). |
| `tracking_urls` | STRING | URL de suivi du groupe d'annonces. |
| `auto_targeting_enabled` | BOOLEAN | Indique si le ciblage automatique (ciblage Performance+) est activé pour le groupe d'annonces. |
| `placement_group` | STRING | Groupe d'emplacements du groupe d'annonces. |
| `pacing_delivery_type` | STRING | Type de rythme de diffusion du groupe d'annonces : ACCELERATED (budget dépensé le plus vite possible) ou STANDARD (dépensé de façon régulière sur la journée). |
| `campaign_id` | STRING | ID de la campagne. |
| `billable_event` | STRING | Événement facturable du groupe d'annonces. |
| `bid_strategy_type` | STRING | Type de stratégie d'enchères du groupe d'annonces. |
| `created_time` | TIMESTAMP | Date de création du groupe d'annonces. |
| `updated_time` (clé) | TIMESTAMP | Date de dernière mise à jour du groupe d'annonces. |

</details>

### Advertiser History

Informations d'attributs au niveau des annonceurs. Suivre jour par jour le statut et les attributs des comptes publicitaires Pinterest (annonceurs).

Table: `advertiser_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `advertiser_id` (clé) | STRING | ID de l'annonceur (compte publicitaire). |
| `name` | STRING | Nom du compte publicitaire. |
| `country` | STRING | Pays du compte publicitaire. |
| `currency` | STRING | Devise du compte publicitaire. |
| `permissions` | STRING |  |
| `created_time` | TIMESTAMP | Date de création du compte publicitaire. |
| `updated_time` (clé) | TIMESTAMP | Date de dernière mise à jour du compte publicitaire. |

</details>

### Campaign History

Informations d'attributs au niveau des campagnes. Suivre jour par jour le statut et les attributs des campagnes Pinterest.

Table: `campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne. |
| `advertiser_id` (clé) | STRING | ID de l'annonceur (compte publicitaire). |
| `campaign_name` | STRING | Nom de la campagne. |
| `status` | STRING | Statut de la campagne. |
| `lifetime_spend_cap` | INTEGER | Plafond de dépenses sur toute la durée de la campagne, en micro-unités de devise. |
| `daily_spend_cap` | INTEGER | Plafond de dépenses quotidiennes de la campagne, en micro-devise. |
| `order_line_id` | STRING | ID de la ligne de commande figurant sur la facture. |
| `tracking_urls` | STRING | URL de suivi de la campagne. |
| `start_time` | TIMESTAMP | Date de début programmée de la campagne, horodatage Unix. |
| `end_time` | TIMESTAMP | Date de fin programmée de la campagne, horodatage Unix. |
| `objective_type` | STRING | Type d'objectif de campagne de l'annonceur. |
| `created_time` | TIMESTAMP | Date de création de la campagne. |
| `updated_time` (clé) | TIMESTAMP | Date de dernière mise à jour de la campagne. |

</details>

### Pin History

Attributs éditoriaux et créatifs de l'épingle derrière une annonce Pinterest (titre, description, texte alternatif, couleur dominante, format, tableau d'origine). Décrire les attributs créatifs et éditoriaux de l'épingle derrière une annonce Pinterest, en complément de Pin Promotion History.

Table: `pin_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de l'épingle |
| `created_at` | TIMESTAMP | Date de création de l'épingle |
| `title` | STRING | Titre de l'épingle |
| `description` | STRING | Description éditoriale de l'épingle |
| `link` | STRING | URL de destination portée par l'épingle |
| `dominant_color` | STRING | Couleur dominante de l'image, au format hexadécimal (ex. #6E7874) |
| `alt_text` | STRING | Texte alternatif (accessibilité/SEO) |
| `creative_type` | STRING | Format de l'Épingle : REGULAR, VIDEO, CAROUSEL, MAX_VIDEO, SHOPPING, COLLECTION, IDEA |
| `board_id` | STRING | Tableau dans lequel l'épingle est enregistrée |
| `board_section_id` | STRING | Section du tableau, le cas échéant |
| `board_owner_username` | STRING | Nom d'utilisateur du propriétaire du tableau (aplati depuis l'objet imbriqué board_owner.username, non confirmé en sandbox) |
| `parent_pin_id` | STRING | ID de l'épingle source si cette épingle a été enregistrée depuis une autre épingle |
| `is_standard` | BOOLEAN | Indique si l'épingle est « standard » au sens de Pinterest |
| `has_been_promoted` | BOOLEAN | Indique si l'épingle a déjà été sponsorisée en tant qu'annonce |
| `media_type` | STRING | Type de média de l'épingle : image / video / multi_image (aplati depuis l'objet imbriqué media.media_type) |
| `note` | STRING | Note privée sur l'Épingle, le cas échéant |

</details>

### Pin Media

Métadonnées de l'asset média de l'épingle (type de média, attributs vidéo/Idea Pin : durée, image de couverture, format). Décrire le média de l'épingle (type, durée de la vidéo, attributs Idea Pin) pour rapprocher la création de sa performance.

Table: `pin_media`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `pin_id` (clé) | STRING | Identifiant de l'épingle parente |
| `media_type` | STRING | Type de média : image / video / multi_image (aplati depuis l'objet imbriqué media.media_type) |
| `cover_image_url` | STRING | URL de la miniature/couverture, notamment pour les vidéos et les Idea Pins |
| `duration` | INTEGER | Durée en millisecondes pour les médias vidéo |
| `item_type` | STRING | Type d'élément pour les épingles multipages (Idea Pin) : VIDEO, IMAGE |
| `title` | STRING | Titre porté au niveau du média (distinct du titre de l'épingle, utile pour les Idea Pins de plusieurs pages) |
| `description` | STRING | Description portée au niveau du média |
| `link` | STRING | Lien porté au niveau du média, s'il diffère du lien de l'épingle |
| `height` | INTEGER | Hauteur du média source en pixels |
| `width` | INTEGER | Largeur du média source en pixels |

</details>

### Pin Media Image

Déclinaisons d'image (tailles) disponibles pour le média de l'épingle, avec URL, largeur et hauteur par taille. Exposer les variantes de résolution de l'image de l'épingle pour l'affichage ou l'aperçu dans un dashboard, sans rappeler l'API.

Table: `pin_media_image`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `pin_id` (clé) | STRING | Identifiant de l'épingle parente |
| `image_size_label` (clé) | STRING | Clé du dictionnaire media.images identifiant la résolution (par ex. 150x150, 400x300, 600x, 1200x, originals) : nom de champ imbriqué, pas une valeur |
| `url` | STRING | URL directe de l'image dans cette résolution |
| `width` | INTEGER | Largeur en pixels de cette variante |
| `height` | INTEGER | Hauteur en pixels de cette variante |

</details>

### Pin Promotion History

Informations d'attributs au niveau des pin promotions. Suivre jour par jour le statut et les attributs des épingles sponsorisées Pinterest (annonces).

Table: `pin_promotion_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `pin_promotion_id` (clé) | STRING | ID de l'annonce (épingle sponsorisée). |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces. |
| `pin_id` (clé) | STRING | ID de l'épingle. |
| `status` | STRING | Statut de l'annonce. |
| `destination_url` | STRING | URL de destination de l'annonce. |
| `name` | STRING | Nom de l'annonce. |
| `tracking_urls` | STRING | URL de suivi de l'annonce. |
| `view_tracking_url` | STRING | URL de suivi des impressions de l'annonce. |
| `click_tracking_url` | STRING | URL de suivi des clics sur l'annonce. |
| `creative_type` | STRING | Type de création. |
| `created_time` | TIMESTAMP | Date de création de l'Épingle. Horodatage Unix en secondes. |
| `updated_time` (clé) | TIMESTAMP | Date de dernière mise à jour de l'annonce. |

</details>

## Tables de faits

### Ad Group Report

Métriques de performances agrégées au niveau du groupe d'annonces. Suivre et analyser les métriques de performance publicitaire des groupes d'annonces, dont les dépenses, impressions, clics, conversions et données d'engagement.

Table: `ad_group_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date des métriques de performance |
| `ad_group_id` (clé) | STRING | Identifiant unique du groupe d'annonces |
| `campaign_id` (clé) | STRING | Identifiant de la campagne parente |
| `advertiser_id` (clé) | STRING | Identifiant du compte annonceur |
| `ad_group_name` | STRING | Nom d'affichage du groupe d'annonces |
| `campaign_name` | STRING | Nom d'affichage de la campagne parente |
| `ad_group_entity_status` | STRING | Statut actuel du groupe d'annonces |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `spend_in_micro_dollar` | INTEGER | Dépenses publicitaires totales en microdollars |
| `spend_in_dollar` | FLOAT | Dépenses publicitaires totales en dollars |
| `paid_impression` | INTEGER | Nombre d'impressions payantes |
| `impression_1` | INTEGER | Impressions payantes dans la fenêtre d'attribution |
| `impression_1_gross` | INTEGER | Impressions payantes brutes, trafic invalide compris |
| `impression_2` | INTEGER | Impressions gagnées issues de l'engagement organique |
| `clickthrough_1` | INTEGER | Clics payants dans la fenêtre d'attribution |
| `clickthrough_1_gross` | INTEGER | Clics payants bruts, trafic invalide compris |
| `clickthrough_2` | INTEGER | Clics gagnés issus de l'engagement organique |
| `total_clickthrough` | INTEGER | Total des clics issus des sources payantes et gagnées |
| `total_impression` | INTEGER | Total des impressions issues des sources payantes et gagnées |
| `ctr` | FLOAT | Taux de clic payant |
| `ctr_2` | FLOAT | Taux de clics gagné |
| `ectr` | FLOAT | Taux de clics effectif |
| `cpc_in_micro_dollar` | FLOAT | Coût par clic en microdollars |
| `ecpc_in_micro_dollar` | FLOAT | Coût effectif par clic en microdollars |
| `ecpc_in_dollar` | FLOAT | Coût effectif par clic en dollars |
| `cpm_in_micro_dollar` | FLOAT | Coût pour mille impressions en microdollars |
| `cpm_in_dollar` | FLOAT | Coût pour mille impressions en dollars |
| `ecpm_in_micro_dollar` | FLOAT | Coût effectif pour mille impressions en microdollars |
| `outbound_click_1` | INTEGER | Clics sortants payants vers l'URL de destination |
| `outbound_click_2` | INTEGER | Clics sortants gagnés vers l'URL de destination |
| `engagement_1` | INTEGER | Actions d'engagement payantes |
| `engagement_2` | INTEGER | Actions d'engagement gagnées |
| `total_engagement` | INTEGER | Engagement total issu des sources payantes et gagnées |
| `engagement_rate` | FLOAT | Taux d'engagement rapporté aux impressions |
| `eengagement_rate` | FLOAT | Taux d'engagement effectif |
| `ecpe_in_dollar` | FLOAT | Coût effectif par engagement en dollars |
| `repin_1` | INTEGER | Repins payants dans la fenêtre d'attribution |
| `repin_2` | INTEGER | Réépinglages gagnés issus de l'engagement organique |
| `repin_rate` | FLOAT | Taux de repins rapporté aux impressions |
| `total_impression_user` | INTEGER | Total des utilisateurs uniques ayant vu des impressions |
| `total_impression_frequency` | FLOAT | Répétition moyenne des impressions par utilisateur |
| `cost_per_outbound_click_in_dollar` | FLOAT | Coût par clic sortant en dollars |
| `total_conversions` | INTEGER | Total des événements de conversion suivis |
| `total_engagement_signup` | INTEGER | Total des conversions d'inscription issues de l'engagement |
| `total_engagement_checkout` | INTEGER | Total des conversions checkout issues de l'engagement |
| `total_engagement_lead` | INTEGER | Total des conversions lead issues de l'engagement |
| `total_click_signup` | INTEGER | Total des conversions d'inscription issues des clics |
| `total_click_checkout` | INTEGER | Total des conversions checkout issues des clics |
| `total_click_lead` | INTEGER | Total des conversions lead issues des clics |
| `total_view_signup` | INTEGER | Total des conversions d'inscription issues des vues |
| `total_view_checkout` | INTEGER | Total des conversions checkout issues des vues |
| `total_view_lead` | INTEGER | Total des conversions lead issues des vues |
| `total_engagement_checkout_value_in_micro_dollar` | INTEGER | Valeur totale des checkouts issus de l'engagement, en microdollars |
| `total_click_checkout_value_in_micro_dollar` | INTEGER | Valeur totale des checkouts issus des clics, en microdollars |
| `total_view_checkout_value_in_micro_dollar` | INTEGER | Valeur totale des checkouts issus des vues, en microdollars |
| `total_signup` | INTEGER | Total des conversions d'inscription, toutes sources confondues |
| `total_checkout` | INTEGER | Total des conversions checkout, toutes sources confondues |
| `total_lead` | INTEGER | Total des conversions lead, toutes sources confondues |
| `total_signup_value_in_micro_dollar` | INTEGER | Valeur totale des inscriptions en microdollars |
| `total_checkout_value_in_micro_dollar` | INTEGER | Valeur totale des checkouts en microdollars |
| `web_sessions_1` | INTEGER | Sessions web issues des sources payantes |
| `web_sessions_2` | INTEGER | Sessions web issues des sources gagnées (earned) |
| `video_3sec_views_2` | INTEGER | Vues de vidéo de 3 secondes ou plus gagnées |
| `video_p100_complete_2` | INTEGER | Vues complètes de vidéo gagnées à 100 % |
| `total_video_3sec_views` | INTEGER | Total des vues de vidéo de 3 secondes ou plus |
| `total_video_p100_complete` | INTEGER | Total des vues de vidéo complètes à 100 % |
| `checkout_roas` | FLOAT | Retour sur dépenses publicitaires des conversions de paiement |

</details>

### Campaign Report

Rapport publicitaire au niveau des campagnes. Analyser la performance publicitaire au niveau des campagnes (dépenses, impressions, clics, conversions).

Table: `campaign_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne. |
| `advertiser_id` (clé) | STRING | ID de l'annonceur (compte publicitaire). |
| `ad_account_id` | STRING | ID de l'annonceur (compte publicitaire). |
| `pin_promotion_id` (clé) | STRING | ID de l'annonce (épingle sponsorisée). |
| `ad_id` | STRING | ID de l'annonce. |
| `ad_group_id` | STRING | ID du groupe d'annonces. |
| `campaign_entity_status` | STRING | Statut de l'entité campagne sous forme d'entier : 1 Active, 2 Paused, 3 Archived. |
| `campaign_objective_type` | STRING |  |
| `ad_group_name` | STRING | Nom du groupe d'annonces. |
| `ad_group_budget_type` | STRING | Type de budget du groupe d'annonces : DAILY ou LIFETIME. |
| `ad_group_budget_in_local_currency` | FLOAT |  |
| `ad_group_entity_status` | STRING | Statut de l'entité groupe d'annonces sous forme d'entier : 1 Active, 2 Paused, 3 Archived. |
| `ad_group_bid_multiplier` | FLOAT | Multiplicateur d'enchère du groupe d'annonces (valeur entre 0.1 et 10.0). |
| `promo_id` | STRING |  |
| `promo_name` | STRING |  |
| `order_line_id` | STRING | ID de la ligne de commande figurant sur la facture. |
| `order_line_name` | STRING |  |
| `ad_name` | STRING | Nom de l'annonce. |
| `campaign_lifetime_spend_cap` | FLOAT |  |
| `ad_group_optimization` | STRING |  |
| `campaign_brand_label` | STRING |  |
| `campaign_daily_spend_cap` | FLOAT |  |
| `campaign_budget_optimization` | STRING | Indique si l'optimisation du budget de campagne est activée (la campagne génère automatiquement les budgets des groupes d'annonces). |
| `product_group_ad_image_tag` | STRING |  |
| `video_length` | FLOAT |  |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `spend_in_micro_dollar` | FLOAT | Dépenses (micro-dollars : valeur dans la devise du profil annonceur divisée par 1 000 000). |
| `paid_impression` | FLOAT |  |
| `spend_in_dollar` | FLOAT |  |
| `cpc_in_micro_dollar` | FLOAT | Coût par clic (micro-dollars : valeur dans la devise du profil annonceur divisée par 1 000 000). |
| `ecpc_in_micro_dollar` | FLOAT | Coût effectif par clic (micro-dollars : valeur dans la devise du profil annonceur divisée par 1 000 000). |
| `ecpc_in_dollar` | FLOAT |  |
| `ctr` | FLOAT |  |
| `engagement_1` | FLOAT | Engagements sur l'annonce : enregistrements, clics sur l'épingle, clics sortants, balayages de cartes de carrousel et clics sur les créations secondaires des collections (événement publicitaire de premier ordre). |
| `engagement_2` | FLOAT | Engagements sur les instances enregistrées de l'annonce : enregistrements, clics sur l'épingle, clics sortants, balayages de cartes de carrousel et clics sur les créations secondaires des collections (événement gagné (en aval) sur les instances enregistrées de l'annonce ; l'activité gagnée n'est pas facturée aux annonceurs). |
| `ecpe_in_dollar` | FLOAT |  |
| `engagement_rate` | FLOAT | Total des engagements divisé par le nombre total de fois où les épingles ont été vues. |
| `eengagement_rate` | FLOAT |  |
| `ecpm_in_micro_dollar` | FLOAT | Coût effectif pour mille impressions (micro-dollars : valeur dans la devise du profil annonceur divisée par 1 000 000). |
| `repin_rate` | FLOAT | Taux d'enregistrement : total des enregistrements divisé par le nombre total de fois où les Épingles ont été à l'écran. |
| `ctr_2` | FLOAT |  |
| `cpm_in_micro_dollar` | FLOAT | Coût pour mille impressions (micro-dollars : valeur dans la devise du profil annonceur divisée par 1 000 000). |
| `cpm_in_dollar` | FLOAT |  |
| `clickthrough_1` | FLOAT | Clics sur l'Épingle de l'annonce qui l'ouvrent en gros plan (événement direct de l'annonce). |
| `repin_1` | FLOAT | Nombre de fois où des personnes ont enregistré l'annonce sur un tableau (événement direct de l'annonce). |
| `impression_1` | FLOAT | Nombre de fois où l'annonce a été à l'écran (événement direct de l'annonce). |
| `impression_1_gross` | FLOAT |  |
| `clickthrough_1_gross` | FLOAT |  |
| `outbound_click_1` | FLOAT | Actions qui mènent les utilisateurs vers une destination hors de Pinterest (événement publicitaire de premier ordre). |
| `clickthrough_2` | FLOAT | Clics sur l'épingle gagnés : clics sur l'épingle des annonces enregistrées dans le tableau d'une autre personne (événement gagné (en aval) sur les instances enregistrées de l'annonce ; l'activité gagnée n'est pas facturée aux annonceurs). |
| `repin_2` | FLOAT | Nombre de fois où des personnes ont enregistré sur un tableau des instances enregistrées de l'annonce (événement acquis, en aval, sur les instances enregistrées de l'annonce ; l'activité acquise n'est pas facturée aux annonceurs). |
| `impression_2` | FLOAT | Nombre de fois où des instances enregistrées de l'annonce ont été à l'écran (événement acquis, en aval, sur les instances enregistrées de l'annonce ; l'activité acquise n'est pas facturée aux annonceurs). |
| `outbound_click_2` | FLOAT | Actions qui mènent les utilisateurs vers une destination hors de Pinterest depuis les instances enregistrées de l'annonce (événement gagné (en aval) sur les instances enregistrées de l'annonce ; l'activité gagnée n'est pas facturée aux annonceurs). |
| `total_clickthrough` | FLOAT |  |
| `total_impression` | FLOAT |  |
| `total_impression_user` | FLOAT |  |
| `total_impression_frequency` | FLOAT |  |
| `cost_per_outbound_click_in_dollar` | FLOAT |  |
| `cost_per_outbound_click_in_dollar_1` | FLOAT |  |
| `total_engagement_signup` | FLOAT | Total des conversions post-engagement de type inscription. |
| `total_engagement_checkout` | FLOAT | Total des conversions post-engagement de type checkout. |
| `total_engagement_lead` | FLOAT | Total des conversions post-engagement de type lead. |
| `total_click_signup` | FLOAT | Total des conversions post-clic de type inscription. |
| `total_click_checkout` | FLOAT | Total des conversions post-clic de type checkout. |
| `total_click_add_to_cart` | FLOAT | Total des conversions post-clic de type ajout au panier. |
| `total_click_lead` | FLOAT | Total des conversions post-clic de type lead. |
| `total_view_signup` | FLOAT | Total des conversions après affichage de type inscription. |
| `total_view_checkout` | FLOAT | Total des conversions après affichage de type paiement. |
| `total_view_add_to_cart` | FLOAT | Total des conversions après affichage de type ajout au panier. |
| `total_view_lead` | FLOAT | Total des conversions après affichage de type lead. |
| `total_conversions` | FLOAT | Nombre total de conversions sur la période de reporting. |
| `total_engagement_signup_value_in_micro_dollar` | FLOAT | Valeur totale des commandes des conversions post-engagement de type inscription, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `total_engagement_checkout_value_in_micro_dollar` | FLOAT | Valeur totale des commandes des conversions post-engagement de type checkout, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `total_click_signup_value_in_micro_dollar` | FLOAT | Valeur totale des commandes des conversions post-clic de type inscription, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `total_click_checkout_value_in_micro_dollar` | FLOAT | Valeur totale des commandes des conversions post-clic de type checkout, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `total_view_signup_value_in_micro_dollar` | FLOAT | Valeur totale des commandes des conversions post-view de type inscription, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `total_view_checkout_value_in_micro_dollar` | FLOAT | Valeur totale des commandes des conversions post-view de type checkout, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `web_sessions_1` | FLOAT |  |
| `web_sessions_2` | FLOAT |  |
| `total_page_visit` | FLOAT | Total des conversions de visite de page (tous types d'attribution). |
| `total_signup` | FLOAT | Total des conversions d'inscription (tous types d'attribution). |
| `total_checkout` | FLOAT | Total des conversions checkout (tous types d'attribution). |
| `total_custom` | FLOAT | Total des conversions personnalisées (tous types d'attribution). |
| `total_lead` | FLOAT | Total des conversions lead (tous types d'attribution). |
| `total_signup_value_in_micro_dollar` | FLOAT | Valeur totale des commandes des conversions inscription, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `total_checkout_value_in_micro_dollar` | FLOAT | Valeur totale des commandes des conversions checkout, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `total_custom_value_in_micro_dollar` | FLOAT | Valeur totale des commandes des conversions personnalisées, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `page_visit_cost_per_action` | FLOAT |  |
| `page_visit_roas` | FLOAT |  |
| `checkout_roas` | FLOAT |  |
| `custom_roas` | FLOAT |  |
| `video_3sec_views_2` | FLOAT |  |
| `video_p100_complete_2` | FLOAT |  |
| `video_p0_combined_2` | FLOAT |  |
| `video_p25_combined_2` | FLOAT |  |
| `video_p50_combined_2` | FLOAT |  |
| `video_p75_combined_2` | FLOAT |  |
| `video_p95_combined_2` | FLOAT |  |
| `video_spend_in_dollar` | FLOAT |  |
| `ecpv_in_dollar` | FLOAT |  |
| `ecpcv_in_dollar` | FLOAT |  |
| `ecpcv_p95_in_dollar` | FLOAT |  |
| `total_video_3sec_views` | FLOAT |  |
| `total_video_p100_complete` | FLOAT |  |
| `total_video_p0_combined` | FLOAT |  |
| `total_video_p25_combined` | FLOAT |  |
| `total_video_p50_combined` | FLOAT |  |
| `total_video_p75_combined` | FLOAT |  |
| `total_video_p95_combined` | FLOAT |  |
| `total_video_mrc_views` | FLOAT |  |
| `total_video_avg_watchtime_in_second` | FLOAT |  |
| `total_repin_rate` | FLOAT |  |
| `inapp_checkout_cost_per_action` | FLOAT |  |
| `total_offline_checkout` | FLOAT |  |
| `idea_pin_product_tag_visit_1` | FLOAT |  |
| `idea_pin_product_tag_visit_2` | FLOAT |  |
| `total_idea_pin_product_tag_visit` | FLOAT |  |
| `leads` | FLOAT |  |
| `cost_per_lead` | FLOAT |  |
| `quiz_completed` | FLOAT |  |
| `quiz_pin_result_open` | FLOAT |  |
| `quiz_completion_rate` | FLOAT |  |
| `showcase_pin_clickthrough` | FLOAT |  |
| `showcase_subpage_clickthrough` | FLOAT |  |
| `showcase_subpin_clickthrough` | FLOAT |  |
| `showcase_subpage_impression` | FLOAT |  |
| `showcase_subpin_impression` | FLOAT |  |
| `showcase_subpage_swipe_left` | FLOAT |  |
| `showcase_subpage_swipe_right` | FLOAT |  |
| `showcase_subpin_swipe_left` | FLOAT |  |
| `showcase_subpin_swipe_right` | FLOAT |  |
| `showcase_subpage_repin` | FLOAT |  |
| `showcase_subpin_repin` | FLOAT |  |
| `showcase_subpage_closeup` | FLOAT |  |
| `showcase_card_thumbnail_swipe_forward` | FLOAT |  |
| `showcase_card_thumbnail_swipe_backward` | FLOAT |  |
| `showcase_average_subpage_closeup_per_session` | FLOAT |  |
| `total_checkout_conversion_rate` | FLOAT |  |
| `total_view_category_conversion_rate` | FLOAT |  |
| `total_add_to_cart_conversion_rate` | FLOAT |  |
| `total_signup_conversion_rate` | FLOAT |  |
| `total_page_visit_conversion_rate` | FLOAT |  |
| `total_lead_conversion_rate` | FLOAT |  |
| `total_search_conversion_rate` | FLOAT |  |
| `total_watch_video_conversion_rate` | FLOAT |  |
| `total_unknown_conversion_rate` | FLOAT |  |
| `total_custom_conversion_rate` | FLOAT |  |

</details>

### Pin Promotion Report

Rapport publicitaire au niveau des pin promotions. Analyser la performance publicitaire au niveau des pin promotions (dépenses, impressions, clics, conversions).

Table: `pin_promotion_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_group_id` | STRING | ID du groupe d'annonces. |
| `advertiser_id` (clé) | STRING | ID de l'annonceur (compte publicitaire). |
| `campaign_id` (clé) | STRING | ID de la campagne. |
| `pin_promotion_id` (clé) | STRING | ID de l'annonce (épingle sponsorisée). |
| `ad_group_name` | STRING | Nom du groupe d'annonces. |
| `campaign_name` | STRING | Nom de la campagne. |
| `ad_name` | STRING | Nom de l'annonce. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `campaign_daily_spend_cap` | INTEGER |  |
| `campaign_lifetime_spend_cap` | INTEGER |  |
| `clickthrough_1` | INTEGER | Clics sur l'Épingle de l'annonce qui l'ouvrent en gros plan (événement direct de l'annonce). |
| `clickthrough_1_gross` | INTEGER |  |
| `clickthrough_2` | INTEGER | Clics sur l'épingle gagnés : clics sur l'épingle des annonces enregistrées dans le tableau d'une autre personne (événement gagné (en aval) sur les instances enregistrées de l'annonce ; l'activité gagnée n'est pas facturée aux annonceurs). |
| `cpc_in_micro_dollar` | FLOAT | Coût par clic (micro-dollars : valeur dans la devise du profil annonceur divisée par 1 000 000). |
| `cpm_in_micro_dollar` | FLOAT | Coût pour mille impressions (micro-dollars : valeur dans la devise du profil annonceur divisée par 1 000 000). |
| `ctr` | FLOAT |  |
| `ctr_2` | FLOAT |  |
| `ecpc_in_micro_dollar` | FLOAT | Coût effectif par clic (micro-dollars : valeur dans la devise du profil annonceur divisée par 1 000 000). |
| `ecpm_in_micro_dollar` | FLOAT | Coût effectif pour mille impressions (micro-dollars : valeur dans la devise du profil annonceur divisée par 1 000 000). |
| `ectr` | FLOAT |  |
| `engagement_1` | INTEGER | Engagements sur l'annonce : enregistrements, clics sur l'épingle, clics sortants, balayages de cartes de carrousel et clics sur les créations secondaires des collections (événement publicitaire de premier ordre). |
| `engagement_2` | INTEGER | Engagements sur les instances enregistrées de l'annonce : enregistrements, clics sur l'épingle, clics sortants, balayages de cartes de carrousel et clics sur les créations secondaires des collections (événement gagné (en aval) sur les instances enregistrées de l'annonce ; l'activité gagnée n'est pas facturée aux annonceurs). |
| `impression_1` | INTEGER | Nombre de fois où l'annonce a été à l'écran (événement direct de l'annonce). |
| `impression_1_gross` | INTEGER |  |
| `impression_2` | INTEGER | Nombre de fois où des instances enregistrées de l'annonce ont été à l'écran (événement acquis, en aval, sur les instances enregistrées de l'annonce ; l'activité acquise n'est pas facturée aux annonceurs). |
| `outbound_click_1` | INTEGER | Actions qui mènent les utilisateurs vers une destination hors de Pinterest (événement publicitaire de premier ordre). |
| `outbound_click_2` | INTEGER | Actions qui mènent les utilisateurs vers une destination hors de Pinterest depuis les instances enregistrées de l'annonce (événement gagné (en aval) sur les instances enregistrées de l'annonce ; l'activité gagnée n'est pas facturée aux annonceurs). |
| `paid_impression` | INTEGER |  |
| `pin_id` | INTEGER | ID de l'épingle. |
| `repin_1` | INTEGER | Nombre de fois où des personnes ont enregistré l'annonce sur un tableau (événement direct de l'annonce). |
| `repin_2` | INTEGER | Nombre de fois où des personnes ont enregistré sur un tableau des instances enregistrées de l'annonce (événement acquis, en aval, sur les instances enregistrées de l'annonce ; l'activité acquise n'est pas facturée aux annonceurs). |
| `spend_in_micro_dollar` | INTEGER | Dépenses (micro-dollars : valeur dans la devise du profil annonceur divisée par 1 000 000). |
| `total_checkout` | INTEGER | Total des conversions checkout (tous types d'attribution). |
| `total_checkout_value_in_micro_dollar` | INTEGER | Valeur totale des commandes des conversions checkout, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `total_conversions` | INTEGER | Nombre total de conversions sur la période de reporting. |
| `total_engagement` | INTEGER |  |
| `total_impression_frequency` | FLOAT |  |
| `total_impression_user` | INTEGER |  |
| `total_engagement_checkout_value_in_micro_dollar` | INTEGER | Valeur totale des commandes des conversions post-engagement de type checkout, en micro-unités (millionièmes de l'unité monétaire de l'annonceur). |
| `total_web_engagement_checkout` | INTEGER |  |
| `total_web_engagement_checkout_value_in_micro_dollar` | INTEGER |  |
| `total_engagement_checkout` | INTEGER | Total des conversions post-engagement de type checkout. |

</details>

<!-- End of the pre-built reports -->
