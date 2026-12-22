---
description: 'Connectez Google Ads à QUANTI: en suivant notre guide de configuration.'
---

# Google Ads

<a href="https://dbdiagram.io/e/67a6375d263d6cf9a069bf46/67a63980263d6cf9a069f135" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Google Ads à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Accès à un compte Google Ads** : vous devez avoir accès à un compte [Google Ads](https://ads.google.com/) avec les autorisations appropriées
* **Customer ID** : votre numéro client Google Ads (affiché dans l'angle supérieur droit de votre interface Google Ads)
* **Accès Admin ou Standard** : des autorisations suffisantes pour autoriser des applications tierces

### Trouver votre Customer ID

{% stepper %}
{% step %}
Connectez-vous à votre [compte Google Ads](https://ads.google.com/nav/login)
{% endstep %}

{% step %}
Dans l'angle supérieur droit de votre compte, vous verrez un numéro à 10 chiffres (format : XXX-XXX-XXXX)
{% endstep %}

{% step %}
Il s'agit de votre Customer ID Google Ads : notez-le pour la configuration
{% endstep %}
{% endstepper %}

<figure><img src="../../.gitbook/assets/image (11).png" alt="Emplacement du Customer ID Google Ads"><figcaption></figcaption></figure>

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion Google

* Cliquez sur **Connect to Google Ads**
* Vous serez redirigé vers la page d'autorisation de Google
* Connectez-vous avec les identifiants de votre compte Google
* Passez en revue les autorisations demandées et acceptez-les pour permettre à QUANTI: d'accéder à vos données Google Ads
* Cliquez sur **Allow** pour accorder l'accès
{% endstep %}

{% step %}
#### Configurez le connecteur

* **Connector Name** : saisissez un nom unique pour ce connecteur (par exemple "Google Ads - Brand Campaign")
* **Dataset ID** : définissez l'identifiant du dataset BigQuery où les données seront stockées (il sera créé automatiquement s'il n'existe pas)
* **Customer ID** : saisissez votre Customer ID Google Ads (numéro à 10 chiffres, sans tirets)
{% endstep %}

{% step %}
#### Sélectionnez les comptes

* Passez en revue la liste des comptes Google Ads accessibles avec vos identifiants
* Sélectionnez le ou les comptes que vous souhaitez synchroniser
* Vous pouvez connecter plusieurs comptes en créant des connecteurs distincts
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Tous les rapports sont sélectionnés par défaut : vous pouvez désélectionner ceux dont vous n'avez pas besoin
* Recommandé : conservez tous les rapports activés pour une analyse complète de vos campagnes
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Créez les rapports

Sélectionnez les pre-built reports que vous souhaitez activer, et/ou créez vos propres rapports personnalisés. Pour vous aider à configurer des rapports personnalisés, reportez-vous au chapitre **Rapports personnalisés** ci-dessous.
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Pour la première synchronisation, vous avez les options suivantes :
  * Activer la synchronisation automatique, pour des synchronisations récurrentes selon vos paramètres de synchronisation, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancer immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation, puis rendez-vous dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 24 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Account History

Historique de la configuration et des paramètres du compte, avec la hiérarchie des comptes administrateurs. Suivre l'historique des modifications de configuration du compte Google Ads, dont la devise, le fuseau horaire, le score d'optimisation et les liens avec les comptes administrateur. Permet d'analyser l'évolution des paramètres du compte dans le temps et de tracer les changements de configuration.

Table: `account_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID du compte client Google Ads |
| `auto_tagging_enabled` | BOOLEAN | Indique si le marquage automatique est activé pour les URL de suivi |
| `currency_code` | STRING | Code de la devise du compte au format ISO 4217 |
| `descriptive_name` | STRING | Nom descriptif du compte |
| `final_url_suffix` | STRING | Suffixe d'URL final appliqué aux URL des pages de destination |
| `manager` | BOOLEAN | Indique s'il s'agit d'un compte administrateur |
| `optimization_score` | FLOAT | Score d'optimisation du compte, de 0 à 100 |
| `pay_per_conversion_eligibility_failure_reasons` | STRING | Motifs pour lesquels le compte n'est pas éligible aux enchères au paiement par conversion |
| `test_account` | BOOLEAN | Indique s'il s'agit d'un compte de test |
| `time_zone` | STRING | Fuseau horaire du compte au format IANA |
| `tracking_url_template` | STRING | Modèle d'URL de suivi du compte |

</details>

### Ad Change History

Événements de modification au niveau des annonces issus de l'API d'historique des modifications de Google Ads. Enregistre chaque modification apportée aux annonces : mises à jour des créations, changements de statut, mises à jour de l'examen des règles et changements d'URL. Permet de corréler les changements de création avec les métriques de performance. Suivre dans le temps toutes les modifications appliquées aux annonces (contenu de la création, statut, URL, statut de conformité aux règles). Conçu pour être joint à ad_stats sur ad_id et la date, afin de corréler les changements au niveau de l'annonce avec les variations de performance. L'API change_event ne renvoie des données que sur une fenêtre glissante de 30 jours.

Table: `ad_change_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `change_date_time` (clé) | STRING | Horodatage de l'événement de modification au format ISO 8601 (YYYY-MM-DD HH:MM:SS timezone). Utilisez ce champ pour corréler les modifications avec les données de performance. |
| `customer_id` (clé) | STRING | ID du compte client Google Ads où la modification a eu lieu. |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne parente. |
| `campaign_name` | STRING | Nom de la campagne parente |
| `ad_group_id` (clé) | STRING | Identifiant unique du groupe d'annonces parent. |
| `ad_group_name` | STRING | Nom du groupe d'annonces parent |
| `ad_id` (clé) | STRING | Identifiant unique de l'annonce modifiée. Extrait de change_event.change_resource_name (segment après '~' dans customers/{customer_id}/adGroupAds/{ad_group_id}~{ad_id}). À joindre avec ad_stats.ad_id pour corréler les changements de création avec la performance. |
| `change_resource_type` | STRING | Type de ressource modifiée (AD, AD_GROUP_AD, etc.) |
| `resource_change_operation` | STRING | Type d'opération effectuée sur la ressource (CREATE, UPDATE, REMOVE) |
| `changed_fields` | STRING | Liste des champs modifiés, séparés par des virgules (par ex. ad_group_ad.status, ad_group_ad.ad.responsive_search_ad.headlines, ad_group_ad.ad.final_urls) |
| `old_resource` | STRING | Instantané JSON de l'état de l'annonce avant la modification. À parser pour extraire les titres, descriptions, URL ou statut précédents. |
| `new_resource` | STRING | Instantané JSON de l'état de l'annonce après la modification. À parser pour extraire les nouveaux titres, descriptions, URL ou statut. |
| `client_type` | STRING | Interface ou API utilisée pour effectuer la modification (GOOGLE_ADS_WEB_CLIENT, API, GOOGLE_ADS_AUTOMATED_RULE, GOOGLE_ADS_SCRIPTS, etc.) |
| `user_email` | STRING | Adresse e-mail de l'utilisateur qui a fait la modification. Vide pour les modifications automatisées (scripts, règles). |

</details>

### Ad Group Change History

Événements de modification au niveau des groupes d'annonces issus de l'API d'historique des modifications de Google Ads. Enregistre chaque modification apportée aux groupes d'annonces : changements d'enchères, mises à jour de statut, modifications du ciblage et ajustements des enchères CPC. Permet de corréler les changements de configuration des groupes d'annonces avec les métriques de performance. Suivre dans le temps toutes les modifications appliquées aux groupes d'annonces (enchères, statut, ciblage, CPC). Conçu pour être joint à ad_stats ou keyword_stats sur ad_group_id et la date, afin de corréler les changements de configuration avec les variations de performance. L'API change_event ne renvoie des données que sur une fenêtre glissante de 30 jours.

Table: `ad_group_change_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `change_date_time` (clé) | STRING | Horodatage de l'événement de modification au format ISO 8601 (YYYY-MM-DD HH:MM:SS timezone). Utilisez ce champ pour corréler les modifications avec les données de performance. |
| `customer_id` (clé) | STRING | ID du compte client Google Ads où la modification a eu lieu. |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne parente. À joindre avec campaign_stats.campaign_id pour le contexte au niveau de la campagne. |
| `campaign_name` | STRING | Nom de la campagne parente |
| `ad_group_id` (clé) | STRING | Identifiant unique du groupe d'annonces modifié. À joindre avec ad_stats.ad_group_id ou keyword_stats.ad_group_id pour corréler les changements avec la performance. |
| `ad_group_name` | STRING | Nom du groupe d'annonces modifié |
| `change_resource_type` | STRING | Type de ressource modifiée (AD_GROUP, AD_GROUP_BID_MODIFIER, AD_GROUP_CRITERION, etc.) |
| `resource_change_operation` | STRING | Type d'opération effectuée sur la ressource (CREATE, UPDATE, REMOVE) |
| `changed_fields` | STRING | Liste des champs modifiés dans cet événement de modification, séparés par des virgules (par ex. ad_group.cpc_bid_micros, ad_group.status, ad_group.target_cpa_micros) |
| `old_resource` | STRING | Instantané JSON de l'état du groupe d'annonces avant la modification. À parser pour extraire les enchères CPC, le statut ou les valeurs de ciblage précédents. |
| `new_resource` | STRING | Instantané JSON de l'état du groupe d'annonces après la modification. À parser pour extraire les nouvelles enchères CPC, le statut ou les valeurs de ciblage. |
| `client_type` | STRING | Interface ou API utilisée pour effectuer la modification (GOOGLE_ADS_WEB_CLIENT, API, GOOGLE_ADS_AUTOMATED_RULE, GOOGLE_ADS_SCRIPTS, etc.) |
| `user_email` | STRING | Adresse e-mail de l'utilisateur qui a fait la modification. Vide pour les modifications automatisées (scripts, règles). |

</details>

### Ad Group History

Historique de la configuration et des paramètres des groupes d'annonces, avec ciblage et optimisation. Suivre l'historique des modifications de configuration des groupes d'annonces, dont le statut, le mode de rotation, les restrictions de ciblage et les paramètres d'optimisation. Permet d'analyser l'évolution des groupes d'annonces dans le temps et de tracer les changements de configuration.

Table: `ad_group_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique du groupe d'annonces |
| `campaign_id` | INTEGER | Identifiant unique de la campagne parente |
| `campaign_name` | STRING | Nom de la campagne parente |
| `name` | STRING | Nom du groupe d'annonces |
| `status` | STRING | Statut du groupe d'annonces (ENABLED, PAUSED, REMOVED) |
| `type` | STRING | Type du groupe d'annonces (SEARCH_STANDARD, DISPLAY_STANDARD, etc.) |
| `ad_rotation_mode` | STRING | Mode de rotation des annonces pour optimiser leur diffusion |
| `base_ad_group_id` | STRING | ID du groupe d'annonces de base pour les tests |
| `display_custom_bid_dimension` | STRING | Dimension d'enchère personnalisée pour les campagnes display |
| `optimized_targeting_enabled` | BOOLEAN | Indique si le ciblage optimisé est activé pour le groupe d'annonces |
| `targeting_setting_target_restrictions` | STRING | Restrictions de ciblage appliquées au groupe d'annonces |
| `final_url_suffix` | STRING | Suffixe d'URL final appliqué aux URL des pages de destination |
| `tracking_url_template` | STRING | Modèle d'URL de suivi du groupe d'annonces |

</details>

### Ad History

Historique des créations, avec suivi du statut de conformité et de l'efficacité. Suivre l'historique des modifications des créations publicitaires, dont le statut, l'approbation au regard des règles, l'efficacité de l'annonce, les URL et les préférences d'appareil. Permet d'analyser l'évolution des annonces, de surveiller leur conformité aux règles et d'optimiser la performance des créations dans le temps.

Table: `ad_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique de l'annonce |
| `ad_group_id` | INTEGER | Identifiant unique du groupe d'annonces parent |
| `name` | STRING | Nom de l'annonce |
| `headline_1` | STRING | Premier titre de l'annonce responsive sur le Réseau de Recherche, utilisé comme libellé lisible quand le nom est vide |
| `type` | STRING | Type de l'annonce (TEXT_AD, RESPONSIVE_SEARCH_AD, etc.) |
| `status` | STRING | Statut de l'annonce (ENABLED, PAUSED, REMOVED) |
| `policy_summary_approval_status` | STRING | Statut d'approbation au regard des règles (APPROVED, DISAPPROVED, etc.) |
| `policy_summary_review_status` | STRING | Statut de l'examen au regard des règles (REVIEWED, UNDER_REVIEW, etc.) |
| `action_items` | STRING | Actions requises pour améliorer les performances ou la conformité de l'annonce |
| `added_by_google_ads` | BOOLEAN | Indique si l'annonce a été ajoutée automatiquement par Google Ads |
| `system_managed_resource_source` | STRING | Système source des annonces gérées par le système |
| `device_preference` | STRING | Préférence d'appareil pour la diffusion des annonces (MOBILE, etc.) |
| `display_url` | STRING | URL d'affichage visible dans l'annonce |
| `final_urls` | STRING | URL finales des pages de destination |
| `final_mobile_urls` | STRING | URL des pages de destination finales spécifiques au mobile |
| `final_app_urls` | STRING | URL des pages de destination finales propres à l'application |
| `final_url_suffix` | STRING | Suffixe d'URL final appliqué aux URL des pages de destination |
| `tracking_url_template` | STRING | Modèle d'URL de suivi de l'annonce |
| `url_collections` | STRING | Collections d'URL pour les fonctionnalités d'annonces dynamiques |

</details>

### Ad Label

Libellés attachés aux annonces, avec leur nom lisible. Exposer les libellés que les annonceurs attachent à leurs annonces, avec le nom du libellé résolu. Les annonces Search n'ont pas de champ de nom dans l'API Google Ads : les libellés sont donc le moyen prévu pour les identifier. Jointure sur ad_id avec ad_stats ou ad_history pour obtenir un identifiant lisible par annonce.

Table: `ad_label`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `customer_id` (clé) | INTEGER | Identifiant unique du compte Google Ads |
| `ad_group_id` (clé) | INTEGER | Identifiant unique du groupe d'annonces parent |
| `ad_id` (clé) | INTEGER | Identifiant unique de l'annonce à laquelle le libellé est rattaché |
| `label_id` (clé) | INTEGER | Identifiant unique du libellé |
| `label_name` | STRING | Nom du libellé, utilisé par les annonceurs pour identifier et regrouper leurs annonces |
| `label_status` | STRING | Statut du libellé (ENABLED, REMOVED, UNKNOWN) |
| `label_description` | STRING | Description courte du libellé |
| `label_background_color` | STRING | Couleur de fond du libellé au format HEX |

</details>

### Campaign Change History

Événements de modification au niveau des campagnes issus de l'API d'historique des modifications de Google Ads. Enregistre chaque modification apportée aux campagnes : changements de budget, mises à jour de la stratégie d'enchères, ajustements du CPA/ROAS cible, changements de statut et modifications de mots-clés. Permet de corréler les changements de configuration des campagnes avec les métriques de performance. Suivre dans le temps toutes les modifications appliquées aux campagnes (budget, stratégie d'enchères, CPA/ROAS cible, statut, mots-clés). Conçu pour être joint à campaign_stats sur campaign_id et la date, afin de corréler les changements de configuration avec les variations de performance. L'API change_event ne renvoie des données que sur une fenêtre glissante de 30 jours.

Table: `campaign_change_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `change_date_time` (clé) | STRING | Horodatage de l'événement de modification au format ISO 8601 (YYYY-MM-DD HH:MM:SS timezone). Utilisez ce champ pour corréler les modifications avec les données de performance. |
| `customer_id` (clé) | STRING | ID du compte client Google Ads où la modification a eu lieu. |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne modifiée. À joindre avec campaign_stats.campaign_id pour corréler les changements avec la performance. |
| `campaign_name` | STRING | Nom de la campagne modifiée |
| `change_resource_type` | STRING | Type de ressource modifiée (CAMPAIGN, AD_GROUP, AD, CRITERION, etc.) |
| `resource_change_operation` | STRING | Type d'opération effectuée sur la ressource (CREATE, UPDATE, REMOVE) |
| `changed_fields` | STRING | Liste des champs modifiés dans cet événement de modification, séparés par des virgules (par ex. campaign.campaign_budget, campaign.target_cpa.target_cpa_micros) |
| `old_resource` | STRING | Instantané JSON de l'état de la ressource avant la modification. Parser ce champ pour extraire le budget, la stratégie d'enchères ou les valeurs cibles précédents. |
| `new_resource` | STRING | Instantané JSON de l'état de la ressource après la modification. Parser ce champ pour extraire le nouveau budget, la nouvelle stratégie d'enchères ou les nouvelles valeurs cibles. |
| `client_type` | STRING | Interface ou API utilisée pour effectuer la modification (GOOGLE_ADS_WEB_CLIENT, API, GOOGLE_ADS_AUTOMATED_RULE, GOOGLE_ADS_SCRIPTS, etc.) |
| `user_email` | STRING | Adresse e-mail de l'utilisateur qui a fait la modification. Vide pour les modifications automatisées (scripts, règles). |

</details>

### Campaign History

Historique de la configuration et des paramètres des campagnes, avec suivi des optimisations. Suivre l'historique des modifications de configuration des campagnes, dont le statut, les dates, les paramètres de budget, les scores d'optimisation et les types de canal. Permet d'analyser l'évolution des campagnes dans le temps et de tracer les changements de configuration.

Table: `campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant unique de la campagne |
| `customer_id` | INTEGER | ID du compte client Google Ads |
| `name` | STRING | Nom de la campagne |
| `status` | STRING | Statut de la campagne (ENABLED, PAUSED, REMOVED) |
| `serving_status` | STRING | Statut de diffusion de la campagne |
| `ad_serving_optimization_status` | STRING | Statut d'optimisation de la diffusion des annonces de la campagne |
| `advertising_channel_type` | STRING | Type de canal publicitaire principal (SEARCH, DISPLAY, VIDEO, etc.) |
| `advertising_channel_sub_type` | STRING | Sous-type du canal publicitaire (APP_CAMPAIGN, SMART_CAMPAIGN, etc.) |
| `start_date_time` | STRING | Date et heure de début de la campagne au format YYYY-MM-DD HH:MM:SS (renommé depuis start_date dans l'API v23) |
| `end_date_time` | STRING | Date et heure de fin de la campagne au format YYYY-MM-DD HH:MM:SS (renommé depuis end_date dans l'API v23) |
| `base_campaign_id` | STRING | ID de la campagne de base pour les tests |
| `experiment_type` | STRING | Type de test de cette campagne |
| `optimization_score` | FLOAT | Score d'optimisation de la campagne, de 0 à 100 |
| `payment_mode` | STRING | Mode de paiement de la campagne |
| `final_url_suffix` | STRING | Suffixe d'URL final appliqué aux URL des pages de destination |
| `tracking_url_template` | STRING | Modèle d'URL de suivi de la campagne |
| `frequency_caps` | STRING | Réglages du plafond de répétition pour limiter les impressions publicitaires |
| `vanity_pharma_display_url_mode` | STRING | Mode d'URL d'affichage pour les URL personnalisées pharmaceutiques |
| `vanity_pharma_text` | STRING | Texte vanity pharma des campagnes pharmaceutiques |

</details>

### Criterion

Critères de ciblage du groupe d'annonces. Critères de ciblage des groupes d'annonces : mots-clés (avec types de correspondance), segments d'audience (listes de remarketing, audiences personnalisées, centres d'intérêt des utilisateurs), ciblage démographique (âge, sexe, revenus, statut parental), emplacements (URL, applications mobiles, chaînes/vidéos YouTube). Inclut les ajustements d'enchères, les niveaux de qualité, le statut d'approbation des règles et le statut de diffusion système. Permet d'analyser l'évolution de la stratégie de ciblage, l'optimisation de la qualité et le suivi de la conformité aux règles dans le temps.

Table: `criterion`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique du critère dans Google Ads |
| `ad_group_id` (clé) | STRING | Clé étrangère vers le groupe d'annonces contenant ce critère |
| `topic_constant_id` | STRING | Identifiant de constante de thème pour le ciblage par thème |
| `user_interest_id` | STRING | Identifiant de la catégorie de centres d'intérêt pour le ciblage par centres d'intérêt |
| `user_list_id` | STRING | Identifiant de la liste d'utilisateurs pour le ciblage par liste de remarketing |
| `age_range_type` | STRING | Type de ciblage par tranche d'âge (par ex. AGE_RANGE_18_24, AGE_RANGE_25_34) |
| `app_payment_model_type` | STRING | Type de ciblage par modèle de paiement de l'application (par ex. PAID) |
| `approval_status` | STRING | Statut d'approbation du critère au regard des règles (par ex. APPROVED, DISAPPROVED, UNDER_REVIEW) |
| `bid_modifier` | FLOAT | Pourcentage d'ajustement d'enchère pour ce critère (par ex. 1.5 pour une enchère à +50 %) |
| `cpc_bid_micros` | STRING | Montant de l'enchère au coût par clic en micros (1 million de micros = 1 unité de devise) |
| `cpm_bid_micros` | STRING | Montant de l'enchère au coût pour mille impressions en micros |
| `cpv_bid_micros` | STRING | Montant de l'enchère au coût par vue en micros pour les campagnes vidéo |
| `custom_affinity_id` | STRING | Identifiant de l'audience d'affinité personnalisée pour le ciblage |
| `custom_audience_id` | STRING | Identifiant de l'audience personnalisée pour le ciblage |
| `custom_intent_id` | STRING | Identifiant de l'audience d'intention personnalisée pour le ciblage |
| `display_name` | STRING | Nom lisible du critère |
| `effective_cpc_bid_micros` | STRING | Enchère CPC effective, modificateurs d'enchères et ajustements de stratégie inclus |
| `effective_cpm_bid_micros` | STRING | Enchère CPM effective, modificateurs d'enchères et ajustements de stratégie inclus |
| `effective_cpv_bid_micros` | STRING | Enchère CPV effective, modificateurs d'enchères et ajustements de stratégie inclus |
| `final_mobile_urls` | STRING | URL des pages de destination spécifiques au mobile |
| `final_urls` | STRING | URL des pages de destination pour les clics sur ce critère |
| `gender_type` | STRING | Type de ciblage par genre (MALE, FEMALE, UNDETERMINED) |
| `income_range_type` | STRING | Type de ciblage par tranche de revenus (par ex. INCOME_RANGE_50_TO_60) |
| `keyword_match_type` | STRING | Type de correspondance du mot-clé (EXACT, PHRASE, BROAD) |
| `keyword_text` | STRING | Texte du mot-clé pour le ciblage par mot-clé |
| `labels` | STRING | Libellés attachés à ce critère à des fins d'organisation |
| `mobile_app_category_id` | STRING | Identifiant de catégorie d'application mobile pour le ciblage d'applications |
| `mobile_application_app_id` | STRING | ID de l'application mobile (bundle ID) pour le ciblage d'emplacements dans les applications |
| `mobile_application_name` | STRING | Nom de l'application mobile (ciblage d'emplacements in-app) |
| `negative` | BOOLEAN | Indique s'il s'agit d'un critère négatif (exclusion) |
| `parental_status_type` | STRING | Type de ciblage par statut parental (PARENT, NOT_A_PARENT) |
| `placement_url` | STRING | URL de ciblage par emplacement géré |
| `quality_info_creative_quality_score` | STRING | Composante création du Quality Score |
| `quality_info_post_click_quality_score` | STRING | Composante expérience post-clic du Quality Score |
| `quality_info_quality_score` | INTEGER | Quality Score global (échelle de 1 à 10) |
| `quality_info_search_predicted_ctr` | STRING | Composante taux de clics attendu du Quality Score |
| `resource_name` | STRING | Nom de ressource du critère |
| `status` | STRING | Statut du critère (ENABLED, PAUSED, REMOVED) |
| `system_serving_status` | STRING | Statut de diffusion déterminé par le système, indiquant si le critère est éligible à la diffusion |
| `top_of_page_cpc_micros` | STRING | Enchère CPC estimée pour atteindre le haut de la page, en micros |
| `tracking_url_template` | STRING | Modèle de suivi servant à générer les URL de suivi avec les paramètres ValueTrack |
| `type` | STRING | Type de critère (KEYWORD, PLACEMENT, USER_LIST, AGE_RANGE, GENDER, etc.) |
| `url_custom_parameters` | STRING | Paramètres d'URL personnalisés pour le suivi, au format clé-valeur |
| `webpage_conditions` | STRING | Conditions de ciblage de pages web des annonces dynamiques du Réseau de Recherche |
| `youtube_video_id` | STRING | ID de la vidéo YouTube pour le ciblage par emplacement de vidéo |
| `youtube_channel_id` | STRING | ID de la chaîne YouTube pour le ciblage par emplacement de chaîne |

</details>

### Shopping Product

Catalogue de produits Shopping avec statut d'éligibilité et suivi des problèmes. ATTENTION : table de dimensions volumineuse, utilisez des requêtes filtrées par date et évitez les MERGE sur la table entière. Suivre l'éligibilité et le statut du catalogue produits pour les campagnes Google Ads Shopping. Utile pour repérer les problèmes produits et les pistes d'optimisation.

Table: `shopping_product`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `customer_id` (clé) | STRING | ID du compte client Google Ads |
| `resource_name` (clé) | STRING | Nom de ressource du produit Shopping |
| `item_id` | STRING | ID de l'article produit dans Merchant Center |
| `feed_label` | STRING | Libellé du flux pour les flux multi-pays |
| `merchant_center_id` | STRING | ID du compte Merchant Center |
| `channel` | STRING | Canal du produit (ONLINE, LOCAL) |
| `language_code` | STRING | Code de langue du produit |
| `status` | STRING | Statut du produit (ELIGIBLE, NOT_ELIGIBLE, etc.) |
| `title` | STRING | Titre du produit |
| `brand` | STRING | Marque du produit |
| `category_level1` | STRING | Catégorie de produit de premier niveau (taxonomie Google) |
| `category_level2` | STRING | Catégorie de produit de deuxième niveau |
| `category_level3` | STRING | Catégorie de produit de troisième niveau |
| `category_level4` | STRING | Catégorie de produit de quatrième niveau |
| `category_level5` | STRING | Catégorie de produit de cinquième niveau |
| `product_type_level1` | STRING | Type de produit, niveau 1 (défini par le marchand) |
| `product_type_level2` | STRING | Type de produit, niveau 2 (défini par le marchand) |
| `condition` | STRING | État du produit (NEW, REFURBISHED, USED) |
| `custom_attribute0` | STRING | Attribut personnalisé 0 |
| `custom_attribute1` | STRING | Attribut personnalisé 1 |
| `custom_attribute2` | STRING | Attribut personnalisé 2 |
| `custom_attribute3` | STRING | Attribut personnalisé 3 |
| `custom_attribute4` | STRING | Attribut personnalisé 4 |

</details>

## Tables de faits

### Ad Conversions

Données de conversion au niveau des annonces (actions, achats, leads, etc.), par jour et par compte publicitaire connecté. Analyser les résultats de conversion et le retour sur investissement (ROI) par annonce selon l'attribution de la plateforme (par défaut 30 jours après clic sur Google Ads). Par exemple, cette table permet d'analyser les événements de conversion en ligne remontés par les balises Google Ads, ainsi que tous les événements de conversion hors ligne importés via les événements hors ligne.

Table: `ad_conv`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | INTEGER | ID du compte client Google Ads |
| `customer_descriptive_name` | STRING | Nom descriptif du compte client |
| `campaign_id` (clé) | INTEGER | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `ad_group_id` (clé) | INTEGER | Identifiant unique du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `ad_id` (clé) | INTEGER | Identifiant unique de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `conversion_action` (clé) | STRING | Nom de ressource de l'action de conversion |
| `conversion_action_category` | STRING | Catégorie de l'action de conversion |
| `conversion_action_name` | STRING | Nom de l'action de conversion |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |
| `all_conversions` | FLOAT | Total des conversions, conversions multi-appareils et autres types de conversion compris |
| `all_conversions_value` | FLOAT | Valeur totale de toutes les conversions |
| `view_through_conversions` | INTEGER | Conversions survenues après la vue de l'annonce, sans clic |

</details>

### Ad Stats

Statistiques de performance publicitaire au niveau des annonces (impressions, clics, dépenses, couverture, etc.). Analyser les résultats de diffusion des annonces : impressions, clics, couverture et dépenses des campagnes. Comparer à l'année précédente et dans le temps.

Table: `ad_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | INTEGER | ID du compte client Google Ads |
| `customer_descriptive_name` | STRING | Nom descriptif du compte client |
| `campaign_id` (clé) | INTEGER | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `ad_group_id` (clé) | INTEGER | Identifiant unique du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `ad_id` (clé) | INTEGER | Identifiant unique de l'annonce |
| `ad_name` | STRING | Nom de l'annonce |
| `headline_1` | STRING | Premier titre de l'annonce responsive sur le Réseau de Recherche, utilisé comme libellé lisible quand le nom de l'annonce est vide |
| `device` (clé) | STRING | Type d'appareil sur lequel l'annonce a été affichée |
| `ad_network_type` (clé) | STRING | Type de réseau sur lequel l'annonce a été diffusée |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre de diffusions de l'annonce |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `cost_micros` | INTEGER | Coût en micros (diviser par 1 000 000 pour obtenir la devise) |
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |
| `interactions` | INTEGER | Nombre d'interactions avec l'annonce |
| `interaction_event_types` | STRING | Types d'interactions survenues |
| `view_through_conversions` | INTEGER | Conversions survenues après la vue de l'annonce, sans clic |
| `active_view_impressions` | INTEGER | Nombre d'impressions visibles |
| `active_view_measurability` | FLOAT | Pourcentage d'impressions dont la visibilité était mesurable |
| `active_view_measurable_cost_micros` | INTEGER | Coût des impressions mesurables en micros |
| `active_view_measurable_impressions` | INTEGER | Nombre d'impressions dont la visibilité était mesurable |
| `active_view_viewability` | FLOAT | Pourcentage d'impressions mesurables qui étaient visibles |

</details>

### Age Range Stats

Métriques de performance démographiques par ciblage de tranche d'âge. Analyser la performance des campagnes par tranche d'âge, pour optimiser le ciblage et la répartition du budget entre les tranches d'âge.

Table: `age_range_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | STRING | ID du compte client Google Ads |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `ad_group_id` (clé) | STRING | Identifiant unique du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `age_range_type` (clé) | STRING | Type de tranche d'âge (AGE_RANGE_18_24, AGE_RANGE_25_34, AGE_RANGE_35_44, AGE_RANGE_45_54, AGE_RANGE_55_64, AGE_RANGE_65_UP, AGE_RANGE_UNDETERMINED) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre de diffusions de l'annonce |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `cost_micros` | STRING | Coût en micros (diviser par 1 000 000 pour obtenir la devise) |
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |

</details>

### Asset Group Product Group View

Ciblage produit et performances des groupes d'assets Performance Max. Analyser la performance des campagnes Performance Max au niveau du ciblage produit des groupes d'assets, pour optimiser les fiches produits et les groupes d'assets.

Table: `asset_group_product_group_view`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | STRING | ID du compte client Google Ads |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `asset_group_id` (clé) | STRING | Identifiant unique du groupe d'éléments |
| `asset_group_name` | STRING | Nom du groupe d'assets |
| `asset_group_listing_group_filter_id` (clé) | STRING | Identifiant unique du filtre de groupe de fiches |
| `asset_group_listing_group_filter_type` | STRING | Type de filtre de groupe de fiches (SUBDIVISION, UNIT_INCLUDED, UNIT_EXCLUDED) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre de diffusions de l'annonce |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `cost_micros` | STRING | Coût en micros (diviser par 1 000 000 pour obtenir la devise) |
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |
| `all_conversions` | FLOAT | Toutes les conversions, y compris multi-appareils |
| `all_conversions_value` | FLOAT | Valeur de toutes les conversions, multi-appareils compris |

</details>

### Audience Stats

Métriques de performance des audiences, avec ciblage démographique et analyse des listes d'utilisateurs. Suivre les métriques de performance quotidiennes des segments d'audience, dont les listes de remarketing, les audiences personnalisées, les centres d'intérêt des utilisateurs et les audiences combinées. Permet d'analyser l'efficacité du ciblage d'audience, la performance des listes d'utilisateurs, les taux d'engagement et les métriques vidéo des campagnes display et vidéo.

Table: `audience_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | STRING | ID du compte client Google Ads |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `ad_group_id` (clé) | STRING | Identifiant unique du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `criterion_id` (clé) | STRING | Identifiant unique du critère d'audience |
| `audience_display_name` | STRING | Nom d'affichage de l'audience |
| `audience_type` | STRING | Type de critère d'audience (USER_LIST, USER_INTEREST, CUSTOM_AUDIENCE, COMBINED_AUDIENCE) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions |
| `clicks` | INTEGER | Nombre de clics |
| `cost_micros` | STRING | Coût en micros (diviser par 1 000 000 pour obtenir le montant en devise) |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `average_cpc_micros` | STRING | Coût moyen par clic en micros |
| `average_cpm_micros` | STRING | Coût moyen pour mille impressions en micros |
| `conversions` | FLOAT | Nombre de conversions |
| `conversions_value` | FLOAT | Valeur totale des conversions |
| `cost_per_conversion_micros` | STRING | Coût par conversion en micros |
| `conversions_from_interactions_rate` | FLOAT | Taux de conversion à partir des interactions (conversions / interactions) |
| `interactions` | INTEGER | Nombre d'interactions |
| `interaction_rate` | FLOAT | Taux d'interaction |
| `engagements` | INTEGER | Nombre d'engagements pour les campagnes vidéo et display |
| `video_quartile_p25_rate` | FLOAT | Part des spectateurs ayant regardé 25 % de la vidéo |
| `video_quartile_p50_rate` | FLOAT | Part des spectateurs ayant regardé 50 % de la vidéo |
| `video_quartile_p75_rate` | FLOAT | Part des spectateurs ayant regardé 75 % de la vidéo |
| `video_quartile_p100_rate` | FLOAT | Part des spectateurs ayant regardé 100 % de la vidéo |

</details>

### Campaign Conversions

Données de conversion au niveau des campagnes (actions, achats, leads, etc.). Comparer les résultats des campagnes sur des actions de conversion précises (achats, génération de leads, ajout au panier, etc.) selon l'attribution de la plateforme Google Ads.

Table: `campaign_conv`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | INTEGER | ID du compte client Google Ads |
| `customer_descriptive_name` | STRING | Nom descriptif du compte client |
| `campaign_id` (clé) | INTEGER | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `conversion_action` (clé) | STRING | Nom de ressource de l'action de conversion |
| `conversion_action_category` | STRING | Catégorie de l'action de conversion |
| `conversion_action_name` | STRING | Nom de l'action de conversion |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |
| `all_conversions` | FLOAT | Total des conversions, conversions multi-appareils et autres types de conversion compris |
| `all_conversions_value` | FLOAT | Valeur totale de toutes les conversions |
| `view_through_conversions` | INTEGER | Conversions survenues après la vue de l'annonce, sans clic |

</details>

### Campaign Stats

Statistiques de performance au niveau des campagnes, par jour. Analyser les résultats de diffusion des campagnes (impressions, clics, couverture, dépenses). Comparer à l'année précédente et dans le temps.

Table: `campaign_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | INTEGER | ID du compte client Google Ads |
| `customer_descriptive_name` | STRING | Nom descriptif du compte client |
| `campaign_id` (clé) | INTEGER | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `device` (clé) | STRING | Type d'appareil sur lequel l'annonce a été affichée |
| `ad_network_type` (clé) | STRING | Type de réseau sur lequel l'annonce a été diffusée |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre de diffusions de l'annonce |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `cost_micros` | INTEGER | Coût en micros (diviser par 1 000 000 pour obtenir la devise) |
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |
| `interactions` | INTEGER | Nombre d'interactions avec l'annonce |
| `interaction_event_types` | STRING | Types d'interactions survenues |
| `view_through_conversions` | INTEGER | Conversions survenues après la vue de l'annonce, sans clic |
| `active_view_impressions` | INTEGER | Nombre d'impressions visibles |
| `active_view_measurability` | FLOAT | Pourcentage d'impressions dont la visibilité était mesurable |
| `active_view_measurable_cost_micros` | INTEGER | Coût des impressions mesurables en micros |
| `active_view_measurable_impressions` | INTEGER | Nombre d'impressions dont la visibilité était mesurable |
| `active_view_viewability` | FLOAT | Pourcentage d'impressions mesurables qui étaient visibles |
| `search_impression_share` | FLOAT | Pourcentage d'impressions obtenues sur le total des impressions éligibles sur le Réseau de Recherche |
| `search_budget_lost_impression_share` | FLOAT | Pourcentage d'impressions perdues faute de budget suffisant sur le Réseau de Recherche |
| `search_rank_lost_impression_share` | FLOAT | Pourcentage d'impressions perdues en raison d'un classement d'annonce insuffisant sur le Réseau de Recherche |

</details>

### Gender Stats

Métriques de performance démographiques par ciblage de sexe. Analyser la performance des campagnes par sexe, pour optimiser le ciblage et la répartition du budget entre les sexes.

Table: `gender_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | STRING | ID du compte client Google Ads |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `ad_group_id` (clé) | STRING | Identifiant unique du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `gender_type` (clé) | STRING | Type de genre (MALE, FEMALE, UNDETERMINED) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre de diffusions de l'annonce |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `cost_micros` | STRING | Coût en micros (diviser par 1 000 000 pour obtenir la devise) |
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |

</details>

### Keyword Stats

Métriques de performance des mots-clés avec analyse du Quality Score et de la part d'impressions sur le Réseau de Recherche. Suivre les métriques de performance quotidiennes des mots-clés de recherche, dont les composantes du Quality Score, les montants d'enchère, les métriques de position, la part d'impressions et les données de conversion. Permet d'optimiser la stratégie d'enchères sur les mots-clés, d'améliorer la qualité et d'analyser la visibilité dans la recherche.

Table: `keyword_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | STRING | ID du compte client Google Ads |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `ad_group_id` (clé) | STRING | Identifiant unique du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `criterion_id` (clé) | STRING | Identifiant unique du critère de mot-clé |
| `keyword_text` | STRING | Texte du mot-clé |
| `keyword_match_type` | STRING | Type de correspondance du mot-clé (EXACT, PHRASE, BROAD) |
| `keyword_status` | STRING | Statut du mot-clé (ENABLED, PAUSED, REMOVED) |
| `quality_score` | INTEGER | Quality Score de 1 à 10 |
| `creative_quality_score` | STRING | Composante qualité de l'annonce (BELOW_AVERAGE, AVERAGE, ABOVE_AVERAGE) |
| `expected_ctr` | STRING | Taux de clics attendu (BELOW_AVERAGE, AVERAGE, ABOVE_AVERAGE) |
| `post_click_quality_score` | STRING | Composante qualité post-clic (BELOW_AVERAGE, AVERAGE, ABOVE_AVERAGE) |
| `cpc_bid_micros` | STRING | Montant maximal de l'enchère au CPC en micros |
| `effective_cpc_bid_micros` | STRING | Montant de l'enchère CPC effective en micros, après modificateurs d'enchères |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions |
| `clicks` | INTEGER | Nombre de clics |
| `cost_micros` | STRING | Coût en micros (diviser par 1 000 000 pour obtenir le montant en devise) |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `average_cpc_micros` | STRING | Coût moyen par clic en micros |
| `average_cpm_micros` | STRING | Coût moyen pour mille impressions en micros |
| `conversions` | FLOAT | Nombre de conversions |
| `conversions_value` | FLOAT | Valeur totale des conversions |
| `cost_per_conversion_micros` | STRING | Coût par conversion en micros |
| `conversions_from_interactions_rate` | FLOAT | Taux de conversion à partir des interactions (conversions / interactions) |
| `all_conversions` | FLOAT | Toutes les conversions, y compris multi-appareils |
| `all_conversions_value` | FLOAT | Valeur de toutes les conversions, multi-appareils compris |
| `search_impression_share` | FLOAT | Pourcentage d'impressions obtenues sur le total des impressions éligibles |
| `search_top_impression_share` | FLOAT | Pourcentage d'impressions diffusées en haut des résultats de recherche |
| `search_absolute_top_impression_share` | FLOAT | Pourcentage d'impressions diffusées en première position |
| `search_rank_lost_impression_share` | FLOAT | Pourcentage d'impressions perdues en raison d'un classement d'annonce insuffisant |
| `top_impression_percentage` | FLOAT | Pourcentage d'impressions en haut des résultats de recherche |
| `absolute_top_impression_percentage` | FLOAT | Pourcentage d'impressions en toute première position |
| `interactions` | INTEGER | Nombre d'interactions |
| `interaction_rate` | FLOAT | Taux d'interaction |

</details>

### Landing Page View

Métriques de performance des pages de destination avec analyse de la vitesse de page et de la compatibilité mobile. Analyser la performance des pages de destination, y compris les scores de vitesse et la compatibilité mobile, pour optimiser l'expérience utilisateur et les taux de conversion.

Table: `landing_page_view`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | STRING | ID du compte client Google Ads |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_advertising_channel_type` | STRING | Type de canal de la campagne (SEARCH, DISPLAY, SHOPPING, etc.) |
| `ad_group_id` (clé) | STRING | Identifiant unique du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `unexpanded_final_url` (clé) | STRING | URL de la page de destination sans expansion des paramètres ValueTrack |
| `device` (clé) | STRING | Type d'appareil sur lequel l'annonce a été affichée (MOBILE, DESKTOP, TABLET, UNKNOWN) |
| `ad_network_type` (clé) | STRING | Type de réseau sur lequel l'annonce a été diffusée (SEARCH, DISPLAY, etc.) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre de diffusions de l'annonce |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `cost_micros` | STRING | Coût en micros (diviser par 1 000 000 pour obtenir la devise) |
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |
| `all_conversions` | FLOAT | Toutes les conversions, y compris les conversions multi-appareils |
| `all_conversions_value` | FLOAT | Valeur de toutes les conversions, multi-appareils compris |
| `speed_score` | INTEGER | Score de vitesse mobile de 1 à 100, basé sur le temps de chargement de la page |
| `mobile_friendly_clicks_percentage` | FLOAT | Pourcentage de clics sur des pages de destination adaptées aux mobiles |
| `valid_accelerated_mobile_pages_clicks_percentage` | FLOAT | Pourcentage de clics sur des pages AMP (Accelerated Mobile Pages) valides |

</details>

### Product Group View

Ciblage et performances des groupes de produits pour les campagnes Shopping. Analyser la performance des campagnes Shopping au niveau des groupes de produits pour optimiser les groupes de fiches produits et les stratégies d'enchères.

Table: `product_group_view`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | STRING | ID du compte client Google Ads |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `ad_group_id` (clé) | STRING | Identifiant unique du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `criterion_id` (clé) | STRING | ID du critère de groupe de produits |
| `listing_group_type` | STRING | Type de groupe de fiches (SUBDIVISION ou UNIT) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre de diffusions de l'annonce |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `cost_micros` | STRING | Coût en micros (diviser par 1 000 000 pour obtenir la devise) |
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |
| `all_conversions` | FLOAT | Toutes les conversions, y compris multi-appareils |
| `all_conversions_value` | FLOAT | Valeur de toutes les conversions, multi-appareils compris |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `average_cpc` | STRING | Coût moyen par clic en micros |

</details>

### Search Term Stats

Métriques de performances des termes de recherche. Suivre les requêtes de recherche réelles des utilisateurs ayant déclenché des annonces, avec le type de correspondance et les métriques de position.

Table: `search_term_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de l'activité du terme de recherche |
| `customer_id` (clé) | STRING | ID du compte client |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `ad_group_id` (clé) | STRING | ID du groupe d'annonces |
| `resource_name` (clé) | STRING | Nom de ressource de la vue des termes de recherche |
| `search_term` (clé) | STRING | Requête de recherche réelle de l'utilisateur ayant déclenché l'annonce |
| `search_term_match_type` | STRING | Type de correspondance du mot-clé associé au terme de recherche (BROAD, EXACT, PHRASE) |
| `status` | STRING | Statut du terme de recherche (ADDED, EXCLUDED, NONE) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions |
| `clicks` | INTEGER | Nombre de clics |
| `cost_micros` | STRING | Coût en micros (1 million de micros = 1 unité de devise) |
| `conversions` | FLOAT | Nombre de conversions |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `average_cpc` | STRING | Coût moyen par clic en micros |
| `conversions_from_interactions_rate` | FLOAT | Taux de conversion à partir des interactions avec l'annonce (conversions / interactions) |
| `conversions_from_interactions_value_per_interaction` | FLOAT | Valeur de conversion moyenne par interaction |
| `absolute_top_impression_percentage` | FLOAT | Pourcentage d'impressions diffusées en toute première position |
| `top_impression_percentage` | FLOAT | Pourcentage d'impressions diffusées au-dessus des résultats de recherche naturels |
| `view_through_conversions` | INTEGER | Conversions après affichage (impressions ayant ensuite converti sans clic) |

</details>

### Shopping Performance View

Performance Google Ads quotidienne par campagne, groupe d'annonces, produit (item_id) et appareil. Seules les campagnes qui diffusent des produits Merchant Center via des groupes d'annonces sont incluses (ex. Shopping, Demand Gen). Les campagnes Performance Max sont exclues par nature (pas de groupes d'annonces) : utiliser le prebuild de performance Shopping au niveau campagne pour les dépenses totales par produit, PMax inclus. Les campagnes sans produits Merchant Center (Search, Display standard) n'apparaissent jamais dans cette vue. Analyser la performance des campagnes Shopping au niveau produit pour optimiser les fiches produits, les enchères et la répartition du stock.

Table: `shopping_performance_view`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | STRING | ID du compte client Google Ads |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `ad_group_id` (clé) | STRING | Identifiant unique du groupe d'annonces |
| `ad_group_name` | STRING | Nom du groupe d'annonces |
| `product_item_id` (clé) | STRING | ID de l'article produit dans Merchant Center |
| `product_title` (clé) | STRING | Titre du produit dans Merchant Center |
| `product_brand` | STRING | Marque du produit dans Merchant Center |
| `product_category_level1` | STRING | Catégorie du produit, niveau 1 (premier niveau) |
| `product_category_level2` | STRING | Catégorie du produit, niveau 2 |
| `product_category_level3` | STRING | Catégorie du produit, niveau 3 |
| `product_type_l1` | STRING | Type de produit, niveau 1 (défini par le marchand) |
| `product_type_l2` | STRING | Type de produit, niveau 2 (défini par le marchand) |
| `product_channel` (clé) | STRING | Canal du produit (ONLINE, LOCAL) |
| `product_condition` (clé) | STRING | État du produit (NEW, REFURBISHED, USED) |
| `device` (clé) | STRING | Type d'appareil sur lequel l'annonce a été affichée |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre de diffusions de l'annonce |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `cost_micros` | STRING | Coût en micros (diviser par 1 000 000 pour obtenir la devise) |
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |
| `all_conversions` | FLOAT | Toutes les conversions, y compris multi-appareils |
| `all_conversions_value` | FLOAT | Valeur de toutes les conversions, multi-appareils compris |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `average_cpc` | STRING | Coût moyen par clic en micros |

</details>

### Shopping Performance View by Campaign

Performance Google Ads quotidienne par campagne et produit (item_id), couvrant tous les types de campagnes, y compris Performance Max (pas de niveau groupe d'annonces). Utiliser cette table seule pour analyser les dépenses par produit. NE PAS l'additionner avec shopping_performance_view : les lignes Shopping et Demand Gen existent dans les deux tables et seraient comptées deux fois. Pour obtenir le détail par groupe d'annonces plus PMax, faire un UNION ALL de shopping_performance_view avec les lignes de cette table où campaign_advertising_channel_type = 'PERFORMANCE_MAX'. Analyser les dépenses, conversions et chiffre d'affaires au niveau produit sur les campagnes Shopping, Performance Max et Demand Gen, à joindre aux ventes e-commerce et à la marge par item_id.

Table: `shopping_performance_view_campaign`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport pour les métriques agrégées par jour |
| `customer_id` (clé) | STRING | ID du compte client Google Ads |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `campaign_advertising_channel_type` | STRING | Type de campagne (SHOPPING, PERFORMANCE_MAX, DEMAND_GEN...) |
| `product_item_id` (clé) | STRING | ID de l'article produit dans Merchant Center |
| `product_title` (clé) | STRING | Titre du produit dans Merchant Center |
| `product_brand` | STRING | Marque du produit dans Merchant Center |
| `product_category_level1` | STRING | Catégorie du produit, niveau 1 (premier niveau) |
| `product_category_level2` | STRING | Catégorie du produit, niveau 2 |
| `product_category_level3` | STRING | Catégorie du produit, niveau 3 |
| `product_type_l1` (clé) | STRING | Type de produit, niveau 1 (défini par le marchand) |
| `product_type_l2` (clé) | STRING | Type de produit, niveau 2 (défini par le marchand) |
| `product_custom_attribute0` (clé) | STRING | Attribut personnalisé 0 du produit (custom_label_0 de Merchant Center) |
| `product_custom_attribute1` (clé) | STRING | Attribut personnalisé 1 du produit (custom_label_1 de Merchant Center) |
| `product_custom_attribute2` (clé) | STRING | Attribut personnalisé 2 du produit (custom_label_2 de Merchant Center) |
| `product_custom_attribute3` (clé) | STRING | Attribut personnalisé 3 du produit (custom_label_3 de Merchant Center) |
| `product_custom_attribute4` (clé) | STRING | Attribut personnalisé 4 du produit (custom_label_4 de Merchant Center) |
| `product_channel` (clé) | STRING | Canal du produit (ONLINE, LOCAL) |
| `product_condition` (clé) | STRING | État du produit (NEW, REFURBISHED, USED) |
| `device` (clé) | STRING | Type d'appareil sur lequel l'annonce a été affichée |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre de diffusions de l'annonce |
| `clicks` | INTEGER | Nombre de clics sur l'annonce |
| `cost_micros` | INTEGER | Coût en micros (diviser par 1 000 000 pour obtenir la devise) |
| `conversions` | FLOAT | Nombre de conversions attribuées à l'annonce |
| `conversions_value` | FLOAT | Valeur totale des conversions dans la devise du compte |
| `all_conversions` | FLOAT | Toutes les conversions, y compris multi-appareils |
| `all_conversions_value` | FLOAT | Valeur de toutes les conversions, multi-appareils compris |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |
| `average_cpc` | FLOAT | Coût moyen par clic en micros |

</details>

<!-- End of the pre-built reports -->

## Modèle de données

Le diagramme ci-dessous présente les 24 tables pré-construites et leurs jointures. Les tables de dimensions (compte, campagne, groupe d'annonces, annonce, libellé, critère, produit, historique des modifications) sont reliées aux tables de métriques par `customer_id`, `campaign_id`, `ad_group_id`, `ad_id`, `criterion_id` et `product_item_id`. Les colonnes techniques (`_quanti_*`) ne sont pas représentées.

```mermaid
erDiagram
    account_history {
        INTEGER id PK
        BOOLEAN auto_tagging_enabled
        STRING currency_code
        STRING descriptive_name
        STRING final_url_suffix
        BOOLEAN manager
        FLOAT optimization_score
        STRING pay_per_conversion_eligibility_failure_reasons
        BOOLEAN test_account
        STRING time_zone
        STRING tracking_url_template
    }
    campaign_history {
        INTEGER id PK
        INTEGER customer_id FK
        STRING name
        STRING status
        STRING serving_status
        STRING ad_serving_optimization_status
        STRING advertising_channel_type
        STRING advertising_channel_sub_type
        STRING start_date_time
        STRING end_date_time
        STRING base_campaign_id
        STRING experiment_type
        FLOAT optimization_score
        STRING payment_mode
        STRING final_url_suffix
        STRING tracking_url_template
        STRING frequency_caps
        STRING vanity_pharma_display_url_mode
        STRING vanity_pharma_text
    }
    ad_group_history {
        INTEGER id PK
        INTEGER campaign_id FK
        STRING campaign_name
        STRING name
        STRING status
        STRING type
        STRING ad_rotation_mode
        STRING base_ad_group_id
        STRING display_custom_bid_dimension
        BOOLEAN optimized_targeting_enabled
        STRING targeting_setting_target_restrictions
        STRING final_url_suffix
        STRING tracking_url_template
    }
    ad_history {
        INTEGER id PK
        INTEGER ad_group_id FK
        STRING name
        STRING headline_1
        STRING type
        STRING status
        STRING policy_summary_approval_status
        STRING policy_summary_review_status
        STRING action_items
        BOOLEAN added_by_google_ads
        STRING system_managed_resource_source
        STRING device_preference
        STRING display_url
        STRING final_urls
        STRING final_mobile_urls
        STRING final_app_urls
        STRING final_url_suffix
        STRING tracking_url_template
        STRING url_collections
    }
    ad_label {
        INTEGER customer_id PK, FK
        INTEGER ad_group_id PK, FK
        INTEGER ad_id PK, FK
        INTEGER label_id PK
        STRING label_name
        STRING label_status
        STRING label_description
        STRING label_background_color
    }
    criterion {
        STRING id PK
        STRING ad_group_id PK, FK
        STRING topic_constant_id
        STRING user_interest_id
        STRING user_list_id
        STRING age_range_type
        STRING app_payment_model_type
        STRING approval_status
        FLOAT bid_modifier
        STRING cpc_bid_micros
        STRING cpm_bid_micros
        STRING cpv_bid_micros
        STRING custom_affinity_id
        STRING custom_audience_id
        STRING custom_intent_id
        STRING display_name
        STRING effective_cpc_bid_micros
        STRING effective_cpm_bid_micros
        STRING effective_cpv_bid_micros
        STRING final_mobile_urls
        STRING final_urls
        STRING gender_type
        STRING income_range_type
        STRING keyword_match_type
        STRING keyword_text
        STRING labels
        STRING mobile_app_category_id
        STRING mobile_application_app_id
        STRING mobile_application_name
        BOOLEAN negative
        STRING parental_status_type
        STRING placement_url
        STRING quality_info_creative_quality_score
        STRING quality_info_post_click_quality_score
        INTEGER quality_info_quality_score
        STRING quality_info_search_predicted_ctr
        STRING resource_name
        STRING status
        STRING system_serving_status
        STRING top_of_page_cpc_micros
        STRING tracking_url_template
        STRING type
        STRING url_custom_parameters
        STRING webpage_conditions
        STRING youtube_video_id
        STRING youtube_channel_id
    }
    shopping_product {
        STRING customer_id PK, FK
        STRING resource_name PK
        STRING item_id
        STRING feed_label
        STRING merchant_center_id
        STRING channel
        STRING language_code
        STRING status
        STRING title
        STRING brand
        STRING category_level1
        STRING category_level2
        STRING category_level3
        STRING category_level4
        STRING category_level5
        STRING product_type_level1
        STRING product_type_level2
        STRING condition
        STRING custom_attribute0
        STRING custom_attribute1
        STRING custom_attribute2
        STRING custom_attribute3
        STRING custom_attribute4
    }
    campaign_change_history {
        STRING change_date_time PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING change_resource_type
        STRING resource_change_operation
        STRING changed_fields
        STRING old_resource
        STRING new_resource
        STRING client_type
        STRING user_email
    }
    ad_group_change_history {
        STRING change_date_time PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING change_resource_type
        STRING resource_change_operation
        STRING changed_fields
        STRING old_resource
        STRING new_resource
        STRING client_type
        STRING user_email
    }
    ad_change_history {
        STRING change_date_time PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING ad_id PK, FK
        STRING change_resource_type
        STRING resource_change_operation
        STRING changed_fields
        STRING old_resource
        STRING new_resource
        STRING client_type
        STRING user_email
    }
    ad_stats {
        DATE date PK
        INTEGER customer_id PK, FK
        STRING customer_descriptive_name
        INTEGER campaign_id PK, FK
        STRING campaign_name
        INTEGER ad_group_id PK, FK
        STRING ad_group_name
        INTEGER ad_id PK, FK
        STRING ad_name
        STRING headline_1
        STRING device PK
        STRING ad_network_type PK
        INTEGER impressions
        INTEGER clicks
        INTEGER cost_micros
        FLOAT conversions
        FLOAT conversions_value
        INTEGER interactions
        STRING interaction_event_types
        INTEGER view_through_conversions
        INTEGER active_view_impressions
        FLOAT active_view_measurability
        INTEGER active_view_measurable_cost_micros
        INTEGER active_view_measurable_impressions
        FLOAT active_view_viewability
    }
    ad_conv {
        DATE date PK
        INTEGER customer_id PK, FK
        STRING customer_descriptive_name
        INTEGER campaign_id PK, FK
        STRING campaign_name
        INTEGER ad_group_id PK, FK
        STRING ad_group_name
        INTEGER ad_id PK, FK
        STRING ad_name
        STRING conversion_action PK
        STRING conversion_action_category
        STRING conversion_action_name
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        INTEGER view_through_conversions
    }
    campaign_stats {
        DATE date PK
        INTEGER customer_id PK, FK
        STRING customer_descriptive_name
        INTEGER campaign_id PK, FK
        STRING campaign_name
        STRING device PK
        STRING ad_network_type PK
        INTEGER impressions
        INTEGER clicks
        INTEGER cost_micros
        FLOAT conversions
        FLOAT conversions_value
        INTEGER interactions
        STRING interaction_event_types
        INTEGER view_through_conversions
        INTEGER active_view_impressions
        FLOAT active_view_measurability
        INTEGER active_view_measurable_cost_micros
        INTEGER active_view_measurable_impressions
        FLOAT active_view_viewability
        FLOAT search_impression_share
        FLOAT search_budget_lost_impression_share
        FLOAT search_rank_lost_impression_share
    }
    campaign_conv {
        DATE date PK
        INTEGER customer_id PK, FK
        STRING customer_descriptive_name
        INTEGER campaign_id PK, FK
        STRING campaign_name
        STRING conversion_action PK
        STRING conversion_action_category
        STRING conversion_action_name
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        INTEGER view_through_conversions
    }
    search_term_stats {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING ad_group_id PK, FK
        STRING resource_name PK
        STRING search_term PK
        STRING search_term_match_type
        STRING status
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT ctr
        STRING average_cpc
        FLOAT conversions_from_interactions_rate
        FLOAT conversions_from_interactions_value_per_interaction
        FLOAT absolute_top_impression_percentage
        FLOAT top_impression_percentage
        INTEGER view_through_conversions
    }
    audience_stats {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING criterion_id PK, FK
        STRING audience_display_name
        STRING audience_type
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT ctr
        STRING average_cpc_micros
        STRING average_cpm_micros
        FLOAT conversions
        FLOAT conversions_value
        STRING cost_per_conversion_micros
        FLOAT conversions_from_interactions_rate
        INTEGER interactions
        FLOAT interaction_rate
        INTEGER engagements
        FLOAT video_quartile_p25_rate
        FLOAT video_quartile_p50_rate
        FLOAT video_quartile_p75_rate
        FLOAT video_quartile_p100_rate
    }
    keyword_stats {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING criterion_id PK, FK
        STRING keyword_text
        STRING keyword_match_type
        STRING keyword_status
        INTEGER quality_score
        STRING creative_quality_score
        STRING expected_ctr
        STRING post_click_quality_score
        STRING cpc_bid_micros
        STRING effective_cpc_bid_micros
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT ctr
        STRING average_cpc_micros
        STRING average_cpm_micros
        FLOAT conversions
        FLOAT conversions_value
        STRING cost_per_conversion_micros
        FLOAT conversions_from_interactions_rate
        FLOAT all_conversions
        FLOAT all_conversions_value
        FLOAT search_impression_share
        FLOAT search_top_impression_share
        FLOAT search_absolute_top_impression_share
        FLOAT search_rank_lost_impression_share
        FLOAT top_impression_percentage
        FLOAT absolute_top_impression_percentage
        INTEGER interactions
        FLOAT interaction_rate
    }
    age_range_stats {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING age_range_type PK
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
    }
    gender_stats {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING gender_type PK
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
    }
    landing_page_view {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING campaign_advertising_channel_type
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING unexpanded_final_url PK
        STRING device PK
        STRING ad_network_type PK
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        INTEGER speed_score
        FLOAT mobile_friendly_clicks_percentage
        FLOAT valid_accelerated_mobile_pages_clicks_percentage
    }
    product_group_view {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING criterion_id PK, FK
        STRING listing_group_type
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        FLOAT ctr
        STRING average_cpc
    }
    asset_group_product_group_view {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING asset_group_id PK
        STRING asset_group_name
        STRING asset_group_listing_group_filter_id PK
        STRING asset_group_listing_group_filter_type
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
    }
    shopping_performance_view {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING ad_group_id PK, FK
        STRING ad_group_name
        STRING product_item_id PK, FK
        STRING product_title PK
        STRING product_brand
        STRING product_category_level1
        STRING product_category_level2
        STRING product_category_level3
        STRING product_type_l1
        STRING product_type_l2
        STRING product_channel PK
        STRING product_condition PK
        STRING device PK
        INTEGER impressions
        INTEGER clicks
        STRING cost_micros
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        FLOAT ctr
        STRING average_cpc
    }
    shopping_performance_view_campaign {
        DATE date PK
        STRING customer_id PK, FK
        STRING campaign_id PK, FK
        STRING campaign_name
        STRING campaign_advertising_channel_type
        STRING product_item_id PK, FK
        STRING product_title PK
        STRING product_brand
        STRING product_category_level1
        STRING product_category_level2
        STRING product_category_level3
        STRING product_type_l1 PK
        STRING product_type_l2 PK
        STRING product_custom_attribute0 PK
        STRING product_custom_attribute1 PK
        STRING product_custom_attribute2 PK
        STRING product_custom_attribute3 PK
        STRING product_custom_attribute4 PK
        STRING product_channel PK
        STRING product_condition PK
        STRING device PK
        INTEGER impressions
        INTEGER clicks
        INTEGER cost_micros
        FLOAT conversions
        FLOAT conversions_value
        FLOAT all_conversions
        FLOAT all_conversions_value
        FLOAT ctr
        FLOAT average_cpc
    }
    account_history ||--o{ campaign_history : "customer_id"
    campaign_history ||--o{ ad_group_history : "campaign_id"
    ad_group_history ||--o{ ad_history : "ad_group_id"
    account_history ||--o{ ad_label : "customer_id"
    ad_group_history ||--o{ ad_label : "ad_group_id"
    ad_history ||--o{ ad_label : "ad_id"
    ad_group_history ||--o{ criterion : "ad_group_id"
    account_history ||--o{ shopping_product : "customer_id"
    account_history ||--o{ campaign_change_history : "customer_id"
    campaign_history ||--o{ campaign_change_history : "campaign_id"
    account_history ||--o{ ad_group_change_history : "customer_id"
    campaign_history ||--o{ ad_group_change_history : "campaign_id"
    ad_group_history ||--o{ ad_group_change_history : "ad_group_id"
    account_history ||--o{ ad_change_history : "customer_id"
    campaign_history ||--o{ ad_change_history : "campaign_id"
    ad_group_history ||--o{ ad_change_history : "ad_group_id"
    ad_history ||--o{ ad_change_history : "ad_id"
    account_history ||--o{ ad_stats : "customer_id"
    campaign_history ||--o{ ad_stats : "campaign_id"
    ad_group_history ||--o{ ad_stats : "ad_group_id"
    ad_history ||--o{ ad_stats : "ad_id"
    account_history ||--o{ ad_conv : "customer_id"
    campaign_history ||--o{ ad_conv : "campaign_id"
    ad_group_history ||--o{ ad_conv : "ad_group_id"
    ad_history ||--o{ ad_conv : "ad_id"
    account_history ||--o{ campaign_stats : "customer_id"
    campaign_history ||--o{ campaign_stats : "campaign_id"
    account_history ||--o{ campaign_conv : "customer_id"
    campaign_history ||--o{ campaign_conv : "campaign_id"
    account_history ||--o{ search_term_stats : "customer_id"
    campaign_history ||--o{ search_term_stats : "campaign_id"
    ad_group_history ||--o{ search_term_stats : "ad_group_id"
    account_history ||--o{ audience_stats : "customer_id"
    campaign_history ||--o{ audience_stats : "campaign_id"
    ad_group_history ||--o{ audience_stats : "ad_group_id"
    criterion ||--o{ audience_stats : "criterion_id"
    account_history ||--o{ keyword_stats : "customer_id"
    campaign_history ||--o{ keyword_stats : "campaign_id"
    ad_group_history ||--o{ keyword_stats : "ad_group_id"
    criterion ||--o{ keyword_stats : "criterion_id"
    account_history ||--o{ age_range_stats : "customer_id"
    campaign_history ||--o{ age_range_stats : "campaign_id"
    ad_group_history ||--o{ age_range_stats : "ad_group_id"
    account_history ||--o{ gender_stats : "customer_id"
    campaign_history ||--o{ gender_stats : "campaign_id"
    ad_group_history ||--o{ gender_stats : "ad_group_id"
    account_history ||--o{ landing_page_view : "customer_id"
    campaign_history ||--o{ landing_page_view : "campaign_id"
    ad_group_history ||--o{ landing_page_view : "ad_group_id"
    account_history ||--o{ product_group_view : "customer_id"
    campaign_history ||--o{ product_group_view : "campaign_id"
    ad_group_history ||--o{ product_group_view : "ad_group_id"
    criterion ||--o{ product_group_view : "criterion_id"
    account_history ||--o{ asset_group_product_group_view : "customer_id"
    campaign_history ||--o{ asset_group_product_group_view : "campaign_id"
    account_history ||--o{ shopping_performance_view : "customer_id"
    campaign_history ||--o{ shopping_performance_view : "campaign_id"
    ad_group_history ||--o{ shopping_performance_view : "ad_group_id"
    shopping_product ||--o{ shopping_performance_view : "product_item_id"
    account_history ||--o{ shopping_performance_view_campaign : "customer_id"
    campaign_history ||--o{ shopping_performance_view_campaign : "campaign_id"
    shopping_product ||--o{ shopping_performance_view_campaign : "product_item_id"
```

<a href="https://dbdiagram.io/e/67a6375d263d6cf9a069bf46/67a63980263d6cf9a069f135" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Rapports personnalisés

{% stepper %}
{% step %}
#### Récupérez les noms de vos champs dans l'explorateur Google Ads Query Language

Le moyen le plus simple d'identifier les noms de champs et les types de rapports attendus par l'API Google Ads est d'utiliser le **[Google Ads Query Builder](https://developers.google.com/google-ads/api/docs/developer-toolkit/gaa-query-builder)**.

Cet outil est la référence officielle de Google pour construire des requêtes d'API. Il vous permet de :

* Parcourir tous les **types de rapports** disponibles (appelés _resources_ dans l'API Google Ads), tels que `campaign`, `ad_group`, `search_term_view`, `keyword_view`, `shopping_performance_view`, etc.
* Explorer les **champs**, les **métriques** et les **segments** disponibles pour chaque ressource, avec leur nom d'API exact
* Vérifier la **compatibilité des champs** : l'explorateur signale quels champs peuvent être combinés dans une même requête
* Générer une **requête GAQL** complète, qui vous servira de référence pour remplir, dans QUANTI:, votre configuration JSON

**Comment l'utiliser :**

1. Rendez-vous sur [developers.google.com/google-ads/api/docs/developer-toolkit/gaa-query-builder](https://developers.google.com/google-ads/api/docs/developer-toolkit/gaa-query-builder)
2. Sélectionnez une **resource** dans le panneau de gauche (par exemple `campaign` pour des données au niveau de la campagne, `ad_group_ad` pour des données au niveau de l'annonce)
3. Parcourez les champs disponibles et cochez ceux que vous souhaitez récupérer : l'explorateur vous avertit si deux champs sont incompatibles
4. Notez :
   * Le **nom de la ressource** → il alimentera le champ `report` de votre JSON
   * Les **noms des champs sélectionnés** (au format `resource.field_name`) → ils alimenteront la valeur `fields` de votre JSON
   * Les éventuelles conditions de **filtre ou de tri** que vous souhaitez appliquer

{% hint style="info" %}
Les noms de champs suivent le format `resource.attribute`. Par exemple, pour la ressource `campaign` : `campaign.name`, `campaign.status`, `metrics.impressions`, `metrics.clicks`, `metrics.cost_micros`, `segments.date`.
{% endhint %}
{% endstep %}

{% step %}
#### Configurez la requête du rapport personnalisé

Dans QUANTI:, à l'étape **Create reports**, cliquez sur **Add custom report**. Une fenêtre s'ouvre, avec deux étapes : **Query** et **Schema**.

À l'étape **Query** :

* Donnez un nom à votre rapport dans le champ **Query name** : ce nom deviendra le nom de la table dans votre data warehouse

{% hint style="danger" %}
Le nom choisi pour votre rapport personnalisé est celui qui nomme votre table dans le data warehouse.
{% endhint %}

* Remplissez le champ **Query configuration (JSON)** avec la structure suivante :

```json
{
  "report": "",
  "fields": "",
  "filters": [],
  "sorts": []
}
```

* **`report`** _(obligatoire)_ : le nom de la ressource de l'API Google Ads, tel qu'identifié dans l'explorateur GAQL (par exemple `"campaign"`, `"ad_group_ad"`, `"search_term_view"`).
* **`fields`** _(obligatoire)_ : une chaîne de noms de champs séparés par des virgules, copiés depuis l'explorateur GAQL.\
  Exemple : `"fields": "campaign.id, campaign.name, metrics.impressions, metrics.clicks, metrics.cost_micros, segments.date"`
* **`filters`** _(facultatif)_ : un tableau de conditions de filtre pour restreindre les données renvoyées. Chaque filtre est un objet avec `field`, `operator` et `value`.\
  Exemple : `"filters": [{"field": "campaign.status", "operator": "EQUALS", "value": "ENABLED"}]`\
  Peut rester un tableau vide `[]` si aucun filtre n'est nécessaire.
* **`sorts`** _(facultatif)_ : un tableau de conditions de tri. Chaque tri est un objet avec `field` et `order` (`ASC` ou `DESC`).\
  Exemple : `"sorts": [{"field": "metrics.impressions", "order": "DESC"}]`\
  Peut rester un tableau vide `[]`.

Une fois votre JSON rempli, cliquez sur **Next**.
{% endstep %}

{% step %}
#### Mappez vos champs (Schema)

La deuxième étape de la fenêtre est le mappage **Schema**. QUANTI: déduit le type de chaque champ et les affiche dans un tableau.

Pour chaque champ, vous pouvez :

* Ajuster le **Type** (STRING, INTEGER, FLOAT, etc.)
* Cocher **Unique identifiers** pour indiquer que le champ fait partie de la clé primaire : cela doit inclure tous les champs de dimension de votre rapport (par exemple `campaign.id`, `ad_group.id`, `segments.date`), car ils forment ensemble l'identifiant unique de chaque ligne
* Cocher **Metric** pour signaler qu'un champ est une métrique numérique

Une fois tous les champs correctement mappés, cliquez sur **Save** pour créer la table du rapport personnalisé.
{% endstep %}
{% endstepper %}

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte Google dispose des autorisations nécessaires sur le compte Google Ads
* Vérifiez que le Customer ID est saisi correctement (10 chiffres, sans tirets)
* Assurez-vous que votre compte n'est ni suspendu ni restreint
* Essayez de déconnecter puis de reconnecter l'autorisation Google

</details>

<details>

<summary>Données manquantes</summary>

* Certaines métriques peuvent ne pas être disponibles pour tous les types de campagnes (par exemple, le niveau de qualité ne s'applique qu'aux campagnes Search)
* Les données historiques de plus de 2 ans peuvent ne pas être disponibles
* Les campagnes, groupes d'annonces ou annonces supprimés peuvent ne pas apparaître dans les tables d'historique, selon les paramètres de synchronisation
* Les données des brouillons ou des expérimentations peuvent n'être que partiellement disponibles

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [www.quanti.io/learn/fr](https://www.quanti.io/learn/fr)

</details>
