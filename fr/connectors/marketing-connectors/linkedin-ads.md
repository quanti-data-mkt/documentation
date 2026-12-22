---
description: 'Connectez Linkedin Ads à QUANTI: en suivant notre guide de configuration.'
---

# Linkedin Ads

<a href="https://dbdiagram.io/e/682b4daf1227bdcb4eff888a/682b4fa51227bdcb4effdd6c" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter LinkedIn Ads à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Accès à LinkedIn Campaign Manager** : vous devez avoir accès à un compte [LinkedIn Campaign Manager](https://www.linkedin.com/campaignmanager/accounts) avec les autorisations appropriées
* **Rôle Account Manager ou Campaign Manager** : des autorisations suffisantes pour autoriser des applications tierces et accéder aux données de campagne
* **Campagnes actives** : au moins un compte LinkedIn Ads comportant des campagnes (passées ou actives)

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion LinkedIn

* Cliquez sur **Connect to LinkedIn Ads**
* Vous êtes redirigé vers la page d'autorisation de LinkedIn
* Connectez-vous avec les identifiants de votre compte LinkedIn (celui qui a accès à Campaign Manager)
* Vérifiez et acceptez les autorisations demandées pour permettre à QUANTI: d'accéder à vos données LinkedIn Ads
* Cliquez sur **Allow** pour accorder l'accès
{% endstep %}

{% step %}
#### Configurez le connecteur

* **Connector Name** : saisissez un nom unique pour ce connecteur (par exemple "LinkedIn Ads - North America Campaigns")
* **Dataset ID** : définissez l'identifiant du dataset BigQuery où les données seront stockées (il sera créé automatiquement s'il n'existe pas)
{% endstep %}

{% step %}
#### Sélectionnez les comptes

* Passez en revue la liste des comptes LinkedIn Ads accessibles avec vos identifiants
* Sélectionnez le ou les comptes que vous souhaitez synchroniser
* Vous pouvez connecter plusieurs comptes en créant des connecteurs distincts
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Toutes les tables sont sélectionnées par défaut : vous pouvez désélectionner celles dont vous n'avez pas besoin
* Configurations recommandées :
  * **Configuration de base** : historiques Account, Campaign et Creative, plus les tables de performance principales
  * **Configuration avancée** : ajoutez les tables de répartition démographique pour l'analyse d'audience
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activer la synchronisation automatique, pour des synchronisations récurrentes selon vos paramètres, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancer immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation, puis rendez-vous dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 19 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Account History

Stocke les détails et le statut des comptes. Suit la configuration des comptes publicitaires LinkedIn, les paramètres de devise, les préférences de notification et le statut opérationnel, pour la gestion multi-comptes et l'analyse de la facturation.

Table: `account_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `currency` (clé) | STRING | Code de devise ISO à trois caractères (par ex. USD, EUR, GBP) représentant la devise de facturation du compte. |
| `id` (clé) | INTEGER | Identifiant numérique unique de l'enregistrement. Généré par le système et immuable. |
| `name` (clé) | STRING | Libellé lisible attribué à des fins d'identification et d'organisation. |
| `notifiedOnCampaignOptimization` (clé) | BOOLEAN | Indicateur booléen précisant si les contacts de la campagne reçoivent les notifications d'opportunités d'optimisation. |
| `notifiedOnCreativeApproval` (clé) | BOOLEAN | Indicateur booléen précisant si les contacts de la création reçoivent les notifications d'approbation. |
| `notifiedOnCreativeRejection` (clé) | BOOLEAN | Indicateur booléen précisant si les contacts de la création reçoivent les notifications de rejet. |
| `notifiedOnEndOfCampaign` (clé) | BOOLEAN | Indicateur booléen précisant si les contacts de la campagne reçoivent les notifications de fin de campagne. |
| `reference` (clé) | STRING | URN identifiant l'entité pour le compte de laquelle le compte fait de la publicité (personne ou organisation). |
| `servingStatuses` (clé) | STRING | Tableau de valeurs de statut contrôlées par le système indiquant la capacité de diffusion ou les problèmes. |
| `status` (clé) | STRING | Indicateur de statut opérationnel géré par l'utilisateur. |
| `type` (clé) | STRING | Indicateur de classification ou de catégorie. |
| `version_version_tag` (clé) | STRING | Numéro de version incrémenté à chaque mise à jour, pour le suivi des modifications. |

</details>

### Campaign Group History

Stocke les informations et le statut des groupes de campagnes. Capture la hiérarchie des groupes de campagnes, les allocations de budget, la programmation et les pistes d'audit pour organiser les campagnes et analyser leur performance au niveau du portefeuille.

Table: `campaign_group_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `run_schedule_start` (clé) | TIMESTAMP | Horodatage Unix indiquant la date/heure de début incluse. |
| `change_audit_stamps_created_time` (clé) | TIMESTAMP | Horodatage Unix de la création. |
| `change_audit_stamps_last_modified_time` (clé) | TIMESTAMP | Horodatage Unix de la dernière modification. |
| `name` (clé) | STRING | Libellé lisible attribué à des fins d'identification et d'organisation. |
| `test` (clé) | BOOLEAN | Indicateur booléen du statut de compte de test. |
| `serving_statuses` (clé) | STRING | Tableau de valeurs de statut système indiquant l'éligibilité à la diffusion. |
| `allowed_campaign_types` (clé) | STRING | Tableau des types de formats de campagne autorisés pour les comptes ENTERPRISE. |
| `backfilled` (clé) | BOOLEAN | Indicateur booléen distinguant une origine générée par le système d'une création par l'utilisateur. |
| `id` (clé) | INTEGER | Identifiant numérique unique de l'enregistrement. Généré par le système et immuable. |
| `account` (clé) | STRING | URN identifiant le compte publicitaire parent. |
| `status` (clé) | STRING | Indicateur de statut opérationnel géré par l'utilisateur. |

</details>

### Campaign History

Stocke les paramètres des campagnes et les données d'audit. Conserve la configuration complète des campagnes (ciblage, budgets, stratégies d'enchères, objectifs et calendrier) pour l'analyse détaillée des campagnes et le suivi de leur optimisation.

Table: `campaign_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account` (clé) | STRING | URN identifiant le compte publicitaire parent. |
| `associated_entity` (clé) | STRING | URN identifiant la marque ou la personne bénéficiaire de la campagne. |
| `audience_expansion_enabled` (clé) | STRING | Booléen activant l'extension d'audience au-delà du ciblage défini. |
| `campaign_group` (clé) | STRING | URN identifiant le groupe de campagnes parent. |
| `change_audit_stamps_created_actor` (clé) | STRING | URN de la personne ayant créé l'enregistrement. |
| `change_audit_stamps_created_time` (clé) | INTEGER | Horodatage Unix de la création. |
| `change_audit_stamps_last_modified_actor` (clé) | STRING | URN de la dernière personne ayant modifié l'enregistrement. |
| `change_audit_stamps_last_modified_time` (clé) | INTEGER | Horodatage Unix de la dernière modification. |
| `connected_television_only` (clé) | STRING | Indicateur booléen des campagnes exclusivement Connected TV. |
| `cost_type` (clé) | STRING | Modèle de tarification : CPM, CPC ou CPV, qui détermine le calcul du coût. |
| `creative_selection` (clé) | STRING | Stratégie de rotation des créations : OPTIMIZED ou ROUND_ROBIN. |
| `daily_budget_amount` (clé) | FLOAT | Montant maximal de dépenses quotidiennes en devise locale. |
| `daily_budget_currency_code` (clé) | STRING | Code devise ISO du budget quotidien. |
| `format` (clé) | STRING | Spécification du format ou de la mise en page de la création. |
| `id` (clé) | INTEGER | Identifiant numérique unique de l'enregistrement. Généré par le système et immuable. |
| `locale_country` (clé) | STRING | Code pays à deux lettres (ISO-3166) du principal marché géographique. |
| `locale_language` (clé) | STRING | Code langue à deux lettres (ISO-639) de la langue principale. |
| `name` (clé) | STRING | Libellé lisible attribué à des fins d'identification et d'organisation. |
| `objective_type` (clé) | STRING | Objectif business de la campagne : BRAND_AWARENESS, ENGAGEMENT, WEBSITE_VISITS, etc. |
| `offsite_delivery_enabled` (clé) | STRING | Booléen activant la diffusion sur LinkedIn Audience Network, au-delà de LinkedIn.com. |
| `offsite_preferences_iab_categories_exclude` (clé) | STRING | Tableau d'URN de catégories de contenu IAB à exclure pour la brand safety. |
| `offsite_preferences_publisher_restriction_files_exclude` (clé) | STRING | Tableau d'URN de listes d'exclusion d'éditeurs. |
| `offsite_preferences_publisher_restriction_files_include` (clé) | STRING | Tableau d'URN de listes d'autorisation d'éditeurs. |
| `optimization_target_type` (clé) | STRING | Stratégie d'enchères : NONE, MAX_IMPRESSION, MAX_CLICK, MAX_CONVERSION, etc. |
| `pacing_strategy` (clé) | STRING | Stratégie de diffusion du budget : LIFETIME ou ACCELERATED. |
| `run_schedule_start` (clé) | INTEGER | Horodatage Unix indiquant la date/heure de début incluse. |
| `serving_statuses` (clé) | STRING | Tableau de valeurs de statut système indiquant l'éligibilité à la diffusion. |
| `status` (clé) | STRING | Indicateur de statut opérationnel géré par l'utilisateur. |
| `story_delivery_enabled` (clé) | STRING | Booléen activant l'emplacement LinkedIn Stories. |
| `type` (clé) | STRING | Indicateur de classification ou de catégorie. |
| `unit_cost_amount` (clé) | FLOAT | Montant d'enchère utilisé comme enchère manuelle, coût cible ou plafond de coût. |
| `unit_cost_currency_code` (clé) | STRING | Code devise ISO du montant de l'enchère. |
| `version_version_tag` (clé) | STRING | Numéro de version incrémenté à chaque mise à jour, pour le suivi des modifications. |

</details>

### Creative History

Stocke les détails et le statut des assets de création. Conserve les métadonnées des créations (statut de diffusion, pistes d'audit et références de contenu) pour l'analyse de performance des créations et le suivi du workflow d'approbation.

Table: `creative_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `created_at` (clé) | TIMESTAMP | Horodatage Unix de la création. |
| `serving_hold_reasons` (clé) | STRING | Tableau des raisons empêchant la diffusion : STOPPED, UNDER_REVIEW, REJECTED, etc. |
| `last_modified_at` (clé) | TIMESTAMP | Horodatage Unix de la dernière modification. |
| `created_by` (clé) | STRING | URN de la personne ayant créé l'enregistrement. |
| `is_serving` (clé) | BOOLEAN | Booléen indiquant l'éligibilité actuelle à la diffusion. |
| `last_modified_by` (clé) | STRING | URN de la dernière personne ayant modifié l'enregistrement. |
| `campaign` (clé) | STRING | URN identifiant la campagne parente. |
| `id` (clé) | STRING | Identifiant unique de l'enregistrement. Généré par le système et immuable. |
| `intended_status` (clé) | STRING | Statut géré par l'utilisateur : ACTIVE, PAUSED, DRAFT, etc. |
| `account` (clé) | STRING | URN identifiant le compte publicitaire parent. |
| `content_reference` (clé) | STRING | URN référençant l'élément de contenu sponsorisé. |

</details>

### Geo Location

Données de référence des zones géographiques pour le ciblage démographique et le reporting. Table de correspondance pour résoudre les URN géographiques des analyses démographiques en noms de lieux lisibles. Permet le reporting par lieu, l'analyse de performance régionale et la segmentation géographique des audiences par pays, région et ville.

Table: `geo`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant numérique unique de la zone géographique. |
| `urn` | STRING | URN géographique standardisé au format urn:li:geo:{id}. |
| `name` | STRING | Nom lisible et localisé de la zone géographique (par ex. 'San Francisco Bay Area', 'France'). |
| `locale_country` | STRING | Code pays à deux lettres majuscules (ISO-3166) de la locale utilisée pour le nom. |
| `locale_language` | STRING | Code de langue à deux lettres en minuscules (ISO-639) de la locale utilisée pour le nom. |

</details>

### Industries

Données de référence standardisées des secteurs d'activité pour l'analyse démographique. Table de correspondance pour résoudre les URN de secteurs des analyses démographiques en noms de secteurs lisibles, dans plusieurs locales. Permet le reporting par marché vertical et les insights d'audience par secteur.

Table: `industry`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant numérique unique du secteur. Généré par le système et immuable. |
| `urn` | STRING | URN de secteur standardisé au format urn:li:industry:{id}. Identifiant de ressource universel utilisé dans les API LinkedIn. |
| `name_localized` | STRING | Nom de secteur localisé sous forme d'objet JSON associant des codes de locale aux noms traduits (par ex. {"en_US":"Technology","de_DE":"Technologie"}). Stocké en STRING sérialisée. |

</details>

### Job Function

Données de référence standardisées des fonctions pour l'analyse démographique. Table de correspondance pour résoudre les URN de fonctions des analyses démographiques en noms de fonctions lisibles, dans plusieurs locales. Permet le reporting par fonction et une meilleure compréhension de l'audience.

Table: `job_function`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant numérique unique de la fonction. Généré par le système et immuable. |
| `urn` | STRING | URN de fonction standardisé au format urn:li:function:{id}. Identifiant de ressource universel utilisé dans les API LinkedIn. |
| `name_localized` | STRING | Nom de fonction localisé sous forme d'objet JSON associant des codes de locale aux noms traduits (par ex. {"en_US":"Engineering","fr_FR":"Ingénierie"}). Stocké en STRING sérialisée. |

</details>

### Job Title

Données de référence standardisées des intitulés de poste pour l'analyse démographique. Table de correspondance pour résoudre les URN d'intitulés de poste des analyses démographiques en intitulés lisibles, avec leurs relations hiérarchiques. Permet le reporting par niveau hiérarchique, l'identification des décideurs et la segmentation de l'audience par intitulé de poste.

Table: `job_title`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant numérique unique de l'intitulé de poste. Généré par le système et immuable. |
| `urn` | STRING | URN d'intitulé standardisé au format urn:li:title:{id}. Identifiant de ressource universel utilisé dans les API LinkedIn. |
| `name_localized` | STRING | Intitulé de poste localisé sous forme d'objet JSON associant des codes de locale aux intitulés traduits (par ex. {"en_US":"Chief Executive Officer","es_ES":"Director Ejecutivo"}). Stocké en STRING sérialisée. |
| `function` | STRING | URN de fonction (urn:li:function:{id}) indiquant la catégorie de fonction à laquelle appartient cet intitulé de poste. Relie les intitulés à des domaines fonctionnels plus larges. |
| `super_title` | STRING | URN de l'intitulé de poste parent (urn:li:title:{id}) si cet intitulé fait partie d'une taxonomie hiérarchique. Null pour les intitulés de premier niveau. |
| `name_preferred_locale_country` | STRING | Code pays de la locale préférée, pour l'affichage de repli. |
| `name_preferred_locale_language` | STRING | Code de langue de la locale préférée pour l'affichage de repli. |

</details>

### Organization

Profils d'organisation avec informations sur l'entreprise et éléments de marque. Table de correspondance pour résoudre les URN d'organisations des analyses démographiques en informations de profil d'entreprise : noms localisés, sites web, éléments de marque, sièges et type d'organisation.

Table: `organization`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | Identifiant numérique unique de l'organisation. |
| `urn` | STRING | URN d'organisation standardisé au format urn:li:organization:{id}. |
| `localized_name` | STRING | Nom de l'organisation propre à la locale. |
| `vanity_name` | STRING | Nom unique utilisé dans l'URL LinkedIn de l'organisation (par exemple linkedin.com/company/{vanityName}). |
| `primary_organization_type` | STRING | Type principal d'organisation : SCHOOL, BRAND ou NONE. |
| `localized_website` | STRING | URL du site web de l'organisation propre à la locale. |

</details>

## Tables de faits

### Ad Analytics by Campaign

Données analytiques des campagnes avec métriques quotidiennes. Fournit les métriques quotidiennes de performance au niveau de la campagne pour suivre le budget, surveiller l'atteinte des objectifs et évaluer l'efficacité des campagnes.

Table: `ad_analytics_by_campaign`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | Identifiant URN de la campagne issu de la dimension pivot. |
| `video_starts` | INTEGER | Nombre de vidéos publicitaires lancées par les utilisateurs. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Nombre de clics sur les boutons d'action de Sponsored Messaging. |
| `ad_unit_clicks` | INTEGER | Nombre de clics sur les blocs d'annonce affichés à côté de Sponsored Messaging. |
| `card_clicks` | INTEGER | Nombre de clics par carte de carrousel (pivots non démographiques uniquement). |
| `card_impressions` | INTEGER | Nombre d'impressions par carte de carrousel (pivots non démographiques uniquement). |
| `clicks` | INTEGER | Nombre de clics facturables selon l'objectif de la campagne. |
| `comment_likes` | INTEGER | Nombre de « J'aime » sur les commentaires du Sponsored Content. |
| `comments` | INTEGER | Nombre de commentaires sur le Sponsored Content. |
| `company_page_clicks` | INTEGER | Nombre de clics pour voir la page LinkedIn de l'entreprise. |
| `conversion_value_in_local_currency` | FLOAT | Valeur de conversion dans la devise locale du compte (pivots non démographiques). |
| `cost_in_local_currency` | FLOAT | Coût publicitaire total dans la devise locale du compte. |
| `cost_in_usd` | FLOAT | Coût publicitaire total converti en USD. |
| `external_website_conversions` | INTEGER | Total des conversions après un clic ou une vue d'annonce. |
| `external_website_post_click_conversions` | INTEGER | Conversions survenues spécifiquement après un clic sur une annonce. |
| `external_website_post_view_conversions` | INTEGER | Conversions survenues spécifiquement après la vue d'une annonce. |
| `follows` | INTEGER | Nombre d'abonnements issus des annonces. |
| `full_screen_plays` | INTEGER | Nombre de lectures de vidéo en plein écran. |
| `impressions` | INTEGER | Nombre d'impressions de l'annonce (ou « envois » pour Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Nombre de clics menant les utilisateurs vers la page de destination de la création. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Nombre de partages de coordonnées via les formulaires Lead Gen. |
| `lead_generation_mail_interested_clicks` | INTEGER | Nombre de clics d'intérêt dans Sponsored Messaging. |
| `likes` | INTEGER | Nombre de « J'aime » sur le Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Nombre d'ouvertures de formulaires One Click Lead Gen. |
| `one_click_leads` | INTEGER | Nombre de leads générés via One Click Lead Gen. |
| `opens` | INTEGER | Nombre d'ouvertures des annonces Sponsored Messaging. |
| `other_engagements` | INTEGER | Nombre des autres interactions des utilisateurs avec le bloc d'annonce. |
| `sends` | INTEGER | Nombre d'envois des annonces Sponsored Messaging. |
| `shares` | INTEGER | Nombre de partages du Sponsored Content. |
| `text_url_clicks` | INTEGER | Nombre de clics sur les liens du corps de texte de Sponsored Messaging. |
| `total_engagements` | INTEGER | Nombre total d'interactions des utilisateurs avec le bloc d'annonce. |
| `video_completions` | INTEGER | Nombre de vidéos lues à 97-100 %. |
| `video_first_quartile_completions` | INTEGER | Nombre de vidéos lues sur les premiers 25 %. |
| `video_midpoint_completions` | INTEGER | Nombre de vidéos lues jusqu'à 50 %. |
| `video_third_quartile_completions` | INTEGER | Nombre de vidéos lues jusqu'à 75 %. |
| `video_views` | INTEGER | Nombre de vidéos lues ≥2 secondes à 50 % de visibilité, ou clic sur le CTA. |
| `viral_card_clicks` | INTEGER | Clics sur les cartes de carrousel issus des impressions virales. |
| `viral_card_impressions` | INTEGER | Impressions des cartes du carrousel issues des impressions virales. |
| `viral_clicks` | INTEGER | Clics issus des partages des utilisateurs dans leurs réseaux. |
| `viral_comment_likes` | INTEGER | J'aime sur des commentaires issus des impressions virales. |
| `viral_comments` | INTEGER | Commentaires issus des impressions virales. |
| `viral_company_page_clicks` | INTEGER | Clics sur la page entreprise issus des impressions virales. |
| `viral_external_website_conversions` | INTEGER | Total des conversions issues des impressions virales. |
| `viral_external_website_post_click_conversions` | INTEGER | Conversions après clic issues des impressions virales. |
| `viral_external_website_post_view_conversions` | INTEGER | Conversions après affichage issues des impressions virales. |
| `viral_follows` | INTEGER | Abonnements issus des impressions virales. |
| `viral_full_screen_plays` | INTEGER | Lectures vidéo en plein écran issues des impressions virales. |
| `viral_impressions` | INTEGER | Impressions issues des partages des utilisateurs auprès de leurs réseaux. |
| `viral_landing_page_clicks` | INTEGER | Clics vers la page de destination issus des impressions virales. |
| `viral_likes` | INTEGER | J'aime issus des impressions virales. |
| `viral_one_click_lead_form_opens` | INTEGER | Ouvertures de formulaires de lead issues des impressions virales. |
| `viral_one_click_leads` | INTEGER | Leads générés à partir des impressions virales. |
| `viral_other_engagements` | INTEGER | Autres interactions issues des impressions virales. |
| `viral_shares` | INTEGER | Partages issus des impressions virales. |
| `viral_total_engagements` | INTEGER | Toutes les interactions issues des impressions virales. |
| `viral_video_completions` | INTEGER | Vues de vidéo complètes issues des impressions virales. |
| `viral_video_first_quartile_completions` | INTEGER | Vues des premiers 25 % de la vidéo issues des impressions virales. |
| `viral_video_midpoint_completions` | INTEGER | Vues de vidéo à 50 % issues des impressions virales. |
| `viral_video_starts` | INTEGER | Lancements de vidéo issus des impressions virales. |
| `viral_video_third_quartile_completions` | INTEGER | Vues de vidéo à 75 % issues des impressions virales. |
| `viral_video_views` | INTEGER | Vues de vidéo standard issues des impressions virales. |
| `approximate_unique_impressions` | INTEGER | Estimation des membres uniques ayant eu au moins une impression (≤92 jours). |

</details>

### Ad Analytics by Creative

Agrège les métriques de performance par création. Agrège les métriques de performance quotidiennes au niveau des créations (impressions, clics, conversions, engagement, vues de vidéo et coûts) pour une optimisation fine des créations et l'analyse du ROI.

Table: `ad_analytics_by_creative`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `creative_id` (clé) | STRING | Identifiant URN de la création issu de la dimension de pivot. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Nombre de clics sur les boutons d'action de Sponsored Messaging. |
| `ad_unit_clicks` | INTEGER | Nombre de clics sur les blocs d'annonce affichés à côté de Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimation des membres uniques ayant eu au moins une impression (≤92 jours). |
| `card_clicks` | INTEGER | Nombre de clics par carte de carrousel (pivots non démographiques uniquement). |
| `card_impressions` | INTEGER | Nombre d'impressions par carte de carrousel (pivots non démographiques uniquement). |
| `clicks` | INTEGER | Nombre de clics facturables selon l'objectif de la campagne. |
| `comment_likes` | INTEGER | Nombre de « J'aime » sur les commentaires du Sponsored Content. |
| `comments` | INTEGER | Nombre de commentaires sur le Sponsored Content. |
| `company_page_clicks` | INTEGER | Nombre de clics pour voir la page LinkedIn de l'entreprise. |
| `conversion_value_in_local_currency` | FLOAT | Valeur de conversion dans la devise locale du compte (pivots non démographiques). |
| `cost_in_local_currency` | FLOAT | Coût publicitaire total dans la devise locale du compte. |
| `cost_in_usd` | FLOAT | Coût publicitaire total converti en USD. |
| `external_website_conversions` | INTEGER | Total des conversions après un clic ou une vue d'annonce. |
| `external_website_post_click_conversions` | INTEGER | Conversions survenues spécifiquement après un clic sur une annonce. |
| `external_website_post_view_conversions` | INTEGER | Conversions survenues spécifiquement après la vue d'une annonce. |
| `follows` | INTEGER | Nombre d'abonnements issus des annonces. |
| `full_screen_plays` | INTEGER | Nombre de lectures de vidéo en plein écran. |
| `impressions` | INTEGER | Nombre d'impressions de l'annonce (ou « envois » pour Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Nombre de clics menant les utilisateurs vers la page de destination de la création. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Nombre de partages de coordonnées via les formulaires Lead Gen. |
| `lead_generation_mail_interested_clicks` | INTEGER | Nombre de clics d'intérêt dans Sponsored Messaging. |
| `likes` | INTEGER | Nombre de « J'aime » sur le Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Nombre d'ouvertures de formulaires One Click Lead Gen. |
| `one_click_leads` | INTEGER | Nombre de leads générés via One Click Lead Gen. |
| `opens` | INTEGER | Nombre d'ouvertures des annonces Sponsored Messaging. |
| `other_engagements` | INTEGER | Nombre des autres interactions des utilisateurs avec le bloc d'annonce. |
| `sends` | INTEGER | Nombre d'envois des annonces Sponsored Messaging. |
| `shares` | INTEGER | Nombre de partages du Sponsored Content. |
| `text_url_clicks` | INTEGER | Nombre de clics sur les liens du corps de texte de Sponsored Messaging. |
| `total_engagements` | INTEGER | Nombre total d'interactions des utilisateurs avec le bloc d'annonce. |
| `video_completions` | INTEGER | Nombre de vidéos lues à 97-100 %. |
| `video_first_quartile_completions` | INTEGER | Nombre de vidéos lues sur les premiers 25 %. |
| `video_midpoint_completions` | INTEGER | Nombre de vidéos lues jusqu'à 50 %. |
| `video_starts` | INTEGER | Nombre de vidéos publicitaires lancées par les utilisateurs. |
| `video_third_quartile_completions` | INTEGER | Nombre de vidéos lues jusqu'à 75 %. |
| `video_views` | INTEGER | Nombre de vidéos lues ≥2 secondes à 50 % de visibilité, ou clic sur le CTA. |
| `viral_card_clicks` | INTEGER | Clics sur les cartes de carrousel issus des impressions virales. |
| `viral_card_impressions` | INTEGER | Impressions des cartes du carrousel issues des impressions virales. |
| `viral_clicks` | INTEGER | Clics issus des partages des utilisateurs dans leurs réseaux. |
| `viral_comment_likes` | INTEGER | J'aime sur des commentaires issus des impressions virales. |
| `viral_comments` | INTEGER | Commentaires issus des impressions virales. |
| `viral_company_page_clicks` | INTEGER | Clics sur la page entreprise issus des impressions virales. |
| `viral_external_website_conversions` | INTEGER | Total des conversions issues des impressions virales. |
| `viral_external_website_post_click_conversions` | INTEGER | Conversions après clic issues des impressions virales. |
| `viral_external_website_post_view_conversions` | INTEGER | Conversions après affichage issues des impressions virales. |
| `viral_follows` | INTEGER | Abonnements issus des impressions virales. |
| `viral_full_screen_plays` | INTEGER | Lectures vidéo en plein écran issues des impressions virales. |
| `viral_impressions` | INTEGER | Impressions issues des partages des utilisateurs auprès de leurs réseaux. |
| `viral_landing_page_clicks` | INTEGER | Clics vers la page de destination issus des impressions virales. |
| `viral_likes` | INTEGER | J'aime issus des impressions virales. |
| `viral_one_click_lead_form_opens` | INTEGER | Ouvertures de formulaires de lead issues des impressions virales. |
| `viral_one_click_leads` | INTEGER | Leads générés à partir des impressions virales. |
| `viral_other_engagements` | INTEGER | Autres interactions issues des impressions virales. |
| `viral_shares` | INTEGER | Partages issus des impressions virales. |
| `viral_total_engagements` | INTEGER | Toutes les interactions issues des impressions virales. |
| `viral_video_completions` | INTEGER | Vues de vidéo complètes issues des impressions virales. |
| `viral_video_first_quartile_completions` | INTEGER | Vues des premiers 25 % de la vidéo issues des impressions virales. |
| `viral_video_midpoint_completions` | INTEGER | Vues de vidéo à 50 % issues des impressions virales. |
| `viral_video_starts` | INTEGER | Lancements de vidéo issus des impressions virales. |
| `viral_video_third_quartile_completions` | INTEGER | Vues de vidéo à 75 % issues des impressions virales. |
| `viral_video_views` | INTEGER | Vues de vidéo standard issues des impressions virales. |
| `approximate_member_reach` | INTEGER | Estimation des membres uniques touchés (≤92 jours, pivots limités). |

</details>

### Ad Analytics by Creative with Conversion Breakdown

Agrège les métriques des créations avec une ventilation des conversions. Fournit les métriques de performances des créations segmentées par action de conversion, pour l'analyse d'attribution et des stratégies d'optimisation propres à chaque conversion.

Table: `ad_analytics_by_creative_with_conversion_breakdown`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `conversion_id` (clé) | STRING | Identifiant URN de l'action de conversion issu de la dimension pivot. |
| `creative_id` (clé) | STRING | Identifiant URN de la création issu de la dimension de pivot. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Nombre de clics sur les boutons d'action de Sponsored Messaging. |
| `ad_unit_clicks` | INTEGER | Nombre de clics sur les blocs d'annonce affichés à côté de Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimation des membres uniques ayant eu au moins une impression (≤92 jours). |
| `card_clicks` | INTEGER | Nombre de clics par carte de carrousel (pivots non démographiques uniquement). |
| `card_impressions` | INTEGER | Nombre d'impressions par carte de carrousel (pivots non démographiques uniquement). |
| `clicks` | INTEGER | Nombre de clics facturables selon l'objectif de la campagne. |
| `comment_likes` | INTEGER | Nombre de « J'aime » sur les commentaires du Sponsored Content. |
| `comments` | INTEGER | Nombre de commentaires sur le Sponsored Content. |
| `company_page_clicks` | INTEGER | Nombre de clics pour voir la page LinkedIn de l'entreprise. |
| `conversion_value_in_local_currency` | FLOAT | Valeur de conversion dans la devise locale du compte (pivots non démographiques). |
| `cost_in_local_currency` | FLOAT | Coût publicitaire total dans la devise locale du compte. |
| `cost_in_usd` | FLOAT | Coût publicitaire total converti en USD. |
| `external_website_conversions` | INTEGER | Total des conversions après un clic ou une vue d'annonce. |
| `external_website_post_click_conversions` | INTEGER | Conversions survenues spécifiquement après un clic sur une annonce. |
| `external_website_post_view_conversions` | INTEGER | Conversions survenues spécifiquement après la vue d'une annonce. |
| `follows` | INTEGER | Nombre d'abonnements issus des annonces. |
| `full_screen_plays` | INTEGER | Nombre de lectures de vidéo en plein écran. |
| `impressions` | INTEGER | Nombre d'impressions de l'annonce (ou « envois » pour Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Nombre de clics menant les utilisateurs vers la page de destination de la création. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Nombre de partages de coordonnées via les formulaires Lead Gen. |
| `lead_generation_mail_interested_clicks` | INTEGER | Nombre de clics d'intérêt dans Sponsored Messaging. |
| `likes` | INTEGER | Nombre de « J'aime » sur le Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Nombre d'ouvertures de formulaires One Click Lead Gen. |
| `one_click_leads` | INTEGER | Nombre de leads générés via One Click Lead Gen. |
| `opens` | INTEGER | Nombre d'ouvertures des annonces Sponsored Messaging. |
| `other_engagements` | INTEGER | Nombre des autres interactions des utilisateurs avec le bloc d'annonce. |
| `sends` | INTEGER | Nombre d'envois des annonces Sponsored Messaging. |
| `shares` | INTEGER | Nombre de partages du Sponsored Content. |
| `text_url_clicks` | INTEGER | Nombre de clics sur les liens du corps de texte de Sponsored Messaging. |
| `total_engagements` | INTEGER | Nombre total d'interactions des utilisateurs avec le bloc d'annonce. |
| `video_completions` | INTEGER | Nombre de vidéos lues à 97-100 %. |
| `video_first_quartile_completions` | INTEGER | Nombre de vidéos lues sur les premiers 25 %. |
| `video_midpoint_completions` | INTEGER | Nombre de vidéos lues jusqu'à 50 %. |
| `video_starts` | INTEGER | Nombre de vidéos publicitaires lancées par les utilisateurs. |
| `video_third_quartile_completions` | INTEGER | Nombre de vidéos lues jusqu'à 75 %. |
| `video_views` | INTEGER | Nombre de vidéos lues ≥2 secondes à 50 % de visibilité, ou clic sur le CTA. |
| `viral_card_clicks` | INTEGER | Clics sur les cartes de carrousel issus des impressions virales. |
| `viral_card_impressions` | INTEGER | Impressions des cartes du carrousel issues des impressions virales. |
| `viral_clicks` | INTEGER | Clics issus des partages des utilisateurs dans leurs réseaux. |
| `viral_comment_likes` | INTEGER | J'aime sur des commentaires issus des impressions virales. |
| `viral_comments` | INTEGER | Commentaires issus des impressions virales. |
| `viral_company_page_clicks` | INTEGER | Clics sur la page entreprise issus des impressions virales. |
| `viral_external_website_conversions` | INTEGER | Total des conversions issues des impressions virales. |
| `viral_external_website_post_click_conversions` | INTEGER | Conversions après clic issues des impressions virales. |
| `viral_external_website_post_view_conversions` | INTEGER | Conversions après affichage issues des impressions virales. |
| `viral_follows` | INTEGER | Abonnements issus des impressions virales. |
| `viral_full_screen_plays` | INTEGER | Lectures vidéo en plein écran issues des impressions virales. |
| `viral_impressions` | INTEGER | Impressions issues des partages des utilisateurs auprès de leurs réseaux. |
| `viral_landing_page_clicks` | INTEGER | Clics vers la page de destination issus des impressions virales. |
| `viral_likes` | INTEGER | J'aime issus des impressions virales. |
| `viral_one_click_lead_form_opens` | INTEGER | Ouvertures de formulaires de lead issues des impressions virales. |
| `viral_one_click_leads` | INTEGER | Leads générés à partir des impressions virales. |
| `viral_other_engagements` | INTEGER | Autres interactions issues des impressions virales. |
| `viral_shares` | INTEGER | Partages issus des impressions virales. |
| `viral_total_engagements` | INTEGER | Toutes les interactions issues des impressions virales. |
| `viral_video_completions` | INTEGER | Vues de vidéo complètes issues des impressions virales. |
| `viral_video_first_quartile_completions` | INTEGER | Vues des premiers 25 % de la vidéo issues des impressions virales. |
| `viral_video_midpoint_completions` | INTEGER | Vues de vidéo à 50 % issues des impressions virales. |
| `viral_video_starts` | INTEGER | Lancements de vidéo issus des impressions virales. |
| `viral_video_third_quartile_completions` | INTEGER | Vues de vidéo à 75 % issues des impressions virales. |
| `viral_video_views` | INTEGER | Vues de vidéo standard issues des impressions virales. |
| `approximate_member_reach` | INTEGER | Estimation des membres uniques touchés (≤92 jours, pivots limités). |

</details>

### Ad Analytics by Member Company

Agrège les métriques de performance selon l'entreprise des membres. Segmente les performances quotidiennes des campagnes par entreprise pour identifier les comptes B2B à forte valeur, orienter les stratégies de ciblage et mesurer la pénétration et l'engagement au niveau de l'entreprise. Limité aux 100 premières valeurs par création et par jour, avec un délai de reporting de 12 à 24 h.

Table: `ad_analytics_by_member_company`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING |  |
| `member_company` (clé) | STRING | Identifiant URN de l'organisation issu du pivot démographique (par ex. urn:li:organization:1234). Représente l'entreprise des membres LinkedIn ayant interagi avec les annonces. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Nombre de clics sur les boutons d'action de Sponsored Messaging. |
| `ad_unit_clicks` | INTEGER | Nombre de clics sur les blocs d'annonce affichés à côté de Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimation des membres uniques ayant eu au moins une impression (≤92 jours). |
| `card_clicks` | INTEGER | Nombre de clics par carte de carrousel (pivots non démographiques uniquement). |
| `card_impressions` | INTEGER | Nombre d'impressions par carte de carrousel (pivots non démographiques uniquement). |
| `clicks` | INTEGER | Nombre de clics facturables selon l'objectif de la campagne. |
| `comment_likes` | INTEGER | Nombre de « J'aime » sur les commentaires du Sponsored Content. |
| `comments` | INTEGER | Nombre de commentaires sur le Sponsored Content. |
| `company_page_clicks` | INTEGER | Nombre de clics pour voir la page LinkedIn de l'entreprise. |
| `conversion_value_in_local_currency` | FLOAT | Valeur de conversion dans la devise locale du compte (pivots non démographiques). |
| `cost_in_local_currency` | FLOAT | Coût publicitaire total dans la devise locale du compte. |
| `cost_in_usd` | FLOAT | Coût publicitaire total converti en USD. |
| `external_website_conversions` | INTEGER | Total des conversions après un clic ou une vue d'annonce. |
| `external_website_post_click_conversions` | INTEGER | Conversions survenues spécifiquement après un clic sur une annonce. |
| `external_website_post_view_conversions` | INTEGER | Conversions survenues spécifiquement après la vue d'une annonce. |
| `follows` | INTEGER | Nombre d'abonnements issus des annonces. |
| `full_screen_plays` | INTEGER | Nombre de lectures de vidéo en plein écran. |
| `impressions` | INTEGER | Nombre d'impressions de l'annonce (ou « envois » pour Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Nombre de clics menant les utilisateurs vers la page de destination de la création. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Nombre de partages de coordonnées via les formulaires Lead Gen. |
| `lead_generation_mail_interested_clicks` | INTEGER | Nombre de clics d'intérêt dans Sponsored Messaging. |
| `likes` | INTEGER | Nombre de « J'aime » sur le Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Nombre d'ouvertures de formulaires One Click Lead Gen. |
| `one_click_leads` | INTEGER | Nombre de leads générés via One Click Lead Gen. |
| `opens` | INTEGER | Nombre d'ouvertures des annonces Sponsored Messaging. |
| `other_engagements` | INTEGER | Nombre des autres interactions des utilisateurs avec le bloc d'annonce. |
| `sends` | INTEGER | Nombre d'envois des annonces Sponsored Messaging. |
| `shares` | INTEGER | Nombre de partages du Sponsored Content. |
| `text_url_clicks` | INTEGER | Nombre de clics sur les liens du corps de texte de Sponsored Messaging. |
| `total_engagements` | INTEGER | Nombre total d'interactions des utilisateurs avec le bloc d'annonce. |
| `video_completions` | INTEGER | Nombre de vidéos lues à 97-100 %. |
| `video_first_quartile_completions` | INTEGER | Nombre de vidéos lues sur les premiers 25 %. |
| `video_midpoint_completions` | INTEGER | Nombre de vidéos lues jusqu'à 50 %. |
| `video_starts` | INTEGER | Nombre de vidéos publicitaires lancées par les utilisateurs. |
| `video_third_quartile_completions` | INTEGER | Nombre de vidéos lues jusqu'à 75 %. |
| `video_views` | INTEGER | Nombre de vidéos lues ≥2 secondes à 50 % de visibilité, ou clic sur le CTA. |
| `viral_card_clicks` | INTEGER | Clics par carte de carrousel issus des impressions virales. |
| `viral_card_impressions` | INTEGER | Impressions par carte du carrousel issues des partages viraux. |
| `viral_clicks` | INTEGER | Clics issus des partages des utilisateurs dans leurs réseaux. |
| `viral_comment_likes` | INTEGER | J'aime sur des commentaires issus des impressions virales. |
| `viral_comments` | INTEGER | Commentaires issus des impressions virales. |
| `viral_company_page_clicks` | INTEGER | Clics sur la page entreprise issus des impressions virales. |
| `viral_external_website_conversions` | INTEGER | Total des conversions issues des impressions virales. |
| `viral_external_website_post_click_conversions` | INTEGER | Conversions après clic issues des impressions virales. |
| `viral_external_website_post_view_conversions` | INTEGER | Conversions après affichage issues des impressions virales. |
| `viral_follows` | INTEGER | Abonnements issus des impressions virales. |
| `viral_full_screen_plays` | INTEGER | Lectures vidéo en plein écran issues des impressions virales. |
| `viral_impressions` | INTEGER | Impressions issues des partages des utilisateurs auprès de leurs réseaux. |
| `viral_landing_page_clicks` | INTEGER | Clics vers la page de destination issus des impressions virales. |
| `viral_likes` | INTEGER | J'aime issus des impressions virales. |
| `viral_one_click_lead_form_opens` | INTEGER | Ouvertures de formulaires de lead issues des impressions virales. |
| `viral_one_click_leads` | INTEGER | Leads générés à partir des impressions virales. |
| `viral_other_engagements` | INTEGER | Autres interactions issues des impressions virales. |
| `viral_shares` | INTEGER | Partages issus des impressions virales. |
| `viral_total_engagements` | INTEGER | Toutes les interactions issues des impressions virales. |
| `viral_video_completions` | INTEGER | Vues de vidéo complètes issues des impressions virales. |
| `viral_video_first_quartile_completions` | INTEGER | Vues des premiers 25 % de la vidéo issues des impressions virales. |
| `viral_video_midpoint_completions` | INTEGER | Vues de vidéo à 50 % issues des impressions virales. |
| `viral_video_starts` | INTEGER | Lancements de vidéo issus des impressions virales. |
| `viral_video_third_quartile_completions` | INTEGER | Vues de vidéo à 75 % issues des impressions virales. |
| `viral_video_views` | INTEGER | Vues de vidéo standard issues des impressions virales. |

</details>

### Ad Analytics by Member Company Size

Agrège les métriques de performance selon la taille de l'entreprise des membres. Segmente les performances quotidiennes des campagnes par taille d'entreprise pour identifier les segments les plus porteurs, orienter les stratégies de ciblage selon la taille des organisations et mesurer la pénétration auprès des audiences PME et grands comptes. Remarque : données limitées aux 100 premières valeurs par création et par jour, avec un délai de reporting de 12 à 24 heures.

Table: `ad_analytics_by_member_company_size`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING |  |
| `member_company_size` (clé) | STRING | Catégorie de taille d'entreprise issue du pivot démographique. Valeurs standard : SIZE_1_10, SIZE_11_50, SIZE_51_200, SIZE_201_500, SIZE_501_1000, SIZE_1001_5000, SIZE_5001_10000, SIZE_10001_OR_MORE. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Nombre de clics sur les boutons d'action de Sponsored Messaging. |
| `ad_unit_clicks` | INTEGER | Nombre de clics sur les blocs d'annonce affichés à côté de Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimation des membres uniques ayant eu au moins une impression (≤92 jours). |
| `card_clicks` | INTEGER | Nombre de clics par carte de carrousel (pivots non démographiques uniquement). |
| `card_impressions` | INTEGER | Nombre d'impressions par carte de carrousel (pivots non démographiques uniquement). |
| `clicks` | INTEGER | Nombre de clics facturables selon l'objectif de la campagne. |
| `comment_likes` | INTEGER | Nombre de « J'aime » sur les commentaires du Sponsored Content. |
| `comments` | INTEGER | Nombre de commentaires sur le Sponsored Content. |
| `company_page_clicks` | INTEGER | Nombre de clics pour voir la page LinkedIn de l'entreprise. |
| `conversion_value_in_local_currency` | FLOAT | Valeur de conversion dans la devise locale du compte (pivots non démographiques). |
| `cost_in_local_currency` | FLOAT | Coût publicitaire total dans la devise locale du compte. |
| `cost_in_usd` | FLOAT | Coût publicitaire total converti en USD. |
| `external_website_conversions` | INTEGER | Total des conversions après un clic ou une vue d'annonce. |
| `external_website_post_click_conversions` | INTEGER | Conversions survenues spécifiquement après un clic sur une annonce. |
| `external_website_post_view_conversions` | INTEGER | Conversions survenues spécifiquement après la vue d'une annonce. |
| `follows` | INTEGER | Nombre d'abonnements issus des annonces. |
| `full_screen_plays` | INTEGER | Nombre de lectures de vidéo en plein écran. |
| `impressions` | INTEGER | Nombre d'impressions de l'annonce (ou « envois » pour Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Nombre de clics menant les utilisateurs vers la page de destination de la création. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Nombre de partages de coordonnées via les formulaires Lead Gen. |
| `lead_generation_mail_interested_clicks` | INTEGER | Nombre de clics d'intérêt dans Sponsored Messaging. |
| `likes` | INTEGER | Nombre de « J'aime » sur le Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Nombre d'ouvertures de formulaires One Click Lead Gen. |
| `one_click_leads` | INTEGER | Nombre de leads générés via One Click Lead Gen. |
| `opens` | INTEGER | Nombre d'ouvertures des annonces Sponsored Messaging. |
| `other_engagements` | INTEGER | Nombre des autres interactions des utilisateurs avec le bloc d'annonce. |
| `sends` | INTEGER | Nombre d'envois des annonces Sponsored Messaging. |
| `shares` | INTEGER | Nombre de partages du Sponsored Content. |
| `text_url_clicks` | INTEGER | Nombre de clics sur les liens du corps de texte de Sponsored Messaging. |
| `total_engagements` | INTEGER | Nombre total d'interactions des utilisateurs avec le bloc d'annonce. |
| `video_completions` | INTEGER | Nombre de vidéos lues à 97-100 %. |
| `video_first_quartile_completions` | INTEGER | Nombre de vidéos lues sur les premiers 25 %. |
| `video_midpoint_completions` | INTEGER | Nombre de vidéos lues jusqu'à 50 %. |
| `video_starts` | INTEGER | Nombre de vidéos publicitaires lancées par les utilisateurs. |
| `video_third_quartile_completions` | INTEGER | Nombre de vidéos lues jusqu'à 75 %. |
| `video_views` | INTEGER | Nombre de vidéos lues ≥2 secondes à 50 % de visibilité, ou clic sur le CTA. |
| `viral_card_clicks` | INTEGER | Clics par carte de carrousel issus des impressions virales. |
| `viral_card_impressions` | INTEGER | Impressions par carte du carrousel issues des partages viraux. |
| `viral_clicks` | INTEGER | Clics issus des partages des utilisateurs dans leurs réseaux. |
| `viral_comment_likes` | INTEGER | J'aime sur des commentaires issus des impressions virales. |
| `viral_comments` | INTEGER | Commentaires issus des impressions virales. |
| `viral_company_page_clicks` | INTEGER | Clics sur la page entreprise issus des impressions virales. |
| `viral_external_website_conversions` | INTEGER | Total des conversions issues des impressions virales. |
| `viral_external_website_post_click_conversions` | INTEGER | Conversions après clic issues des impressions virales. |
| `viral_external_website_post_view_conversions` | INTEGER | Conversions après affichage issues des impressions virales. |
| `viral_follows` | INTEGER | Abonnements issus des impressions virales. |
| `viral_full_screen_plays` | INTEGER | Lectures vidéo en plein écran issues des impressions virales. |
| `viral_impressions` | INTEGER | Impressions issues des partages des utilisateurs auprès de leurs réseaux. |
| `viral_landing_page_clicks` | INTEGER | Clics vers la page de destination issus des impressions virales. |
| `viral_likes` | INTEGER | J'aime issus des impressions virales. |
| `viral_one_click_lead_form_opens` | INTEGER | Ouvertures de formulaires de lead issues des impressions virales. |
| `viral_one_click_leads` | INTEGER | Leads générés à partir des impressions virales. |
| `viral_other_engagements` | INTEGER | Autres interactions issues des impressions virales. |
| `viral_shares` | INTEGER | Partages issus des impressions virales. |
| `viral_total_engagements` | INTEGER | Toutes les interactions issues des impressions virales. |
| `viral_video_completions` | INTEGER | Vues de vidéo complètes issues des impressions virales. |
| `viral_video_first_quartile_completions` | INTEGER | Vues des premiers 25 % de la vidéo issues des impressions virales. |
| `viral_video_midpoint_completions` | INTEGER | Vues de vidéo à 50 % issues des impressions virales. |
| `viral_video_starts` | INTEGER | Lancements de vidéo issus des impressions virales. |
| `viral_video_third_quartile_completions` | INTEGER | Vues de vidéo à 75 % issues des impressions virales. |
| `viral_video_views` | INTEGER | Vues de vidéo standard issues des impressions virales. |

</details>

### Ad Analytics by Member Country

Agrège les métriques de performance selon le pays des membres. Segmente les performances quotidiennes des campagnes par pays pour identifier les opportunités géographiques, optimiser le ciblage régional et mesurer la pénétration sur les marchés internationaux. Remarque : données limitées aux 100 premières valeurs par création et par jour, avec un délai de reporting de 12 à 24 heures.

Table: `ad_analytics_by_member_country`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING |  |
| `member_country` (clé) | STRING | Identifiant URN du pays issu du pivot démographique (ex. urn:li:country:us). Représente le pays des membres LinkedIn ayant interagi avec les annonces. À résoudre via l'API geo. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Nombre de clics sur les boutons d'action de Sponsored Messaging. |
| `ad_unit_clicks` | INTEGER | Nombre de clics sur les blocs d'annonce affichés à côté de Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimation des membres uniques ayant eu au moins une impression (≤92 jours). |
| `card_clicks` | INTEGER | Nombre de clics par carte de carrousel (pivots non démographiques uniquement). |
| `card_impressions` | INTEGER | Nombre d'impressions par carte de carrousel (pivots non démographiques uniquement). |
| `clicks` | INTEGER | Nombre de clics facturables selon l'objectif de la campagne. |
| `comment_likes` | INTEGER | Nombre de « J'aime » sur les commentaires du Sponsored Content. |
| `comments` | INTEGER | Nombre de commentaires sur le Sponsored Content. |
| `company_page_clicks` | INTEGER | Nombre de clics pour voir la page LinkedIn de l'entreprise. |
| `conversion_value_in_local_currency` | FLOAT | Valeur de conversion dans la devise locale du compte (pivots non démographiques). |
| `cost_in_local_currency` | FLOAT | Coût publicitaire total dans la devise locale du compte. |
| `cost_in_usd` | FLOAT | Coût publicitaire total converti en USD. |
| `external_website_conversions` | INTEGER | Total des conversions après un clic ou une vue d'annonce. |
| `external_website_post_click_conversions` | INTEGER | Conversions survenues spécifiquement après un clic sur une annonce. |
| `external_website_post_view_conversions` | INTEGER | Conversions survenues spécifiquement après la vue d'une annonce. |
| `follows` | INTEGER | Nombre d'abonnements issus des annonces. |
| `full_screen_plays` | INTEGER | Nombre de lectures de vidéo en plein écran. |
| `impressions` | INTEGER | Nombre d'impressions de l'annonce (ou « envois » pour Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Nombre de clics menant les utilisateurs vers la page de destination de la création. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Nombre de partages de coordonnées via les formulaires Lead Gen. |
| `lead_generation_mail_interested_clicks` | INTEGER | Nombre de clics d'intérêt dans Sponsored Messaging. |
| `likes` | INTEGER | Nombre de « J'aime » sur le Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Nombre d'ouvertures de formulaires One Click Lead Gen. |
| `one_click_leads` | INTEGER | Nombre de leads générés via One Click Lead Gen. |
| `opens` | INTEGER | Nombre d'ouvertures des annonces Sponsored Messaging. |
| `other_engagements` | INTEGER | Nombre des autres interactions des utilisateurs avec le bloc d'annonce. |
| `sends` | INTEGER | Nombre d'envois des annonces Sponsored Messaging. |
| `shares` | INTEGER | Nombre de partages du Sponsored Content. |
| `text_url_clicks` | INTEGER | Nombre de clics sur les liens du corps de texte de Sponsored Messaging. |
| `total_engagements` | INTEGER | Nombre total d'interactions des utilisateurs avec le bloc d'annonce. |
| `video_completions` | INTEGER | Nombre de vidéos lues à 97-100 %. |
| `video_first_quartile_completions` | INTEGER | Nombre de vidéos lues sur les premiers 25 %. |
| `video_midpoint_completions` | INTEGER | Nombre de vidéos lues jusqu'à 50 %. |
| `video_starts` | INTEGER | Nombre de vidéos publicitaires lancées par les utilisateurs. |
| `video_third_quartile_completions` | INTEGER | Nombre de vidéos lues jusqu'à 75 %. |
| `video_views` | INTEGER | Nombre de vidéos lues ≥2 secondes à 50 % de visibilité, ou clic sur le CTA. |
| `viral_card_clicks` | INTEGER | Clics par carte de carrousel issus des impressions virales. |
| `viral_card_impressions` | INTEGER | Impressions par carte du carrousel issues des partages viraux. |
| `viral_clicks` | INTEGER | Clics issus des partages des utilisateurs dans leurs réseaux. |
| `viral_comment_likes` | INTEGER | J'aime sur des commentaires issus des impressions virales. |
| `viral_comments` | INTEGER | Commentaires issus des impressions virales. |
| `viral_company_page_clicks` | INTEGER | Clics sur la page entreprise issus des impressions virales. |
| `viral_external_website_conversions` | INTEGER | Total des conversions issues des impressions virales. |
| `viral_external_website_post_click_conversions` | INTEGER | Conversions après clic issues des impressions virales. |
| `viral_external_website_post_view_conversions` | INTEGER | Conversions après affichage issues des impressions virales. |
| `viral_follows` | INTEGER | Abonnements issus des impressions virales. |
| `viral_full_screen_plays` | INTEGER | Lectures vidéo en plein écran issues des impressions virales. |
| `viral_impressions` | INTEGER | Impressions issues des partages des utilisateurs auprès de leurs réseaux. |
| `viral_landing_page_clicks` | INTEGER | Clics vers la page de destination issus des impressions virales. |
| `viral_likes` | INTEGER | J'aime issus des impressions virales. |
| `viral_one_click_lead_form_opens` | INTEGER | Ouvertures de formulaires de lead issues des impressions virales. |
| `viral_one_click_leads` | INTEGER | Leads générés à partir des impressions virales. |
| `viral_other_engagements` | INTEGER | Autres interactions issues des impressions virales. |
| `viral_shares` | INTEGER | Partages issus des impressions virales. |
| `viral_total_engagements` | INTEGER | Toutes les interactions issues des impressions virales. |
| `viral_video_completions` | INTEGER | Vues de vidéo complètes issues des impressions virales. |
| `viral_video_first_quartile_completions` | INTEGER | Vues des premiers 25 % de la vidéo issues des impressions virales. |
| `viral_video_midpoint_completions` | INTEGER | Vues de vidéo à 50 % issues des impressions virales. |
| `viral_video_starts` | INTEGER | Lancements de vidéo issus des impressions virales. |
| `viral_video_third_quartile_completions` | INTEGER | Vues de vidéo à 75 % issues des impressions virales. |
| `viral_video_views` | INTEGER | Vues de vidéo standard issues des impressions virales. |

</details>

### Ad Analytics by Member Industry

Agrège les métriques de performance selon le secteur d'activité des membres. Segmente les performances quotidiennes des campagnes par secteur d'activité pour identifier les opportunités verticales, optimiser le ciblage sectoriel et mesurer la pénétration par secteur afin d'adapter les messages. Remarque : données limitées aux 100 premières valeurs par création et par jour, avec un délai de reporting de 12 à 24 heures.

Table: `ad_analytics_by_member_industry`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING |  |
| `member_industry` (clé) | STRING | Identifiant URN de secteur issu du pivot démographique (par ex. urn:li:industry:4). Représente le secteur des membres LinkedIn ayant interagi avec les annonces. À résoudre via l'API industries. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Nombre de clics sur les boutons d'action de Sponsored Messaging. |
| `ad_unit_clicks` | INTEGER | Nombre de clics sur les blocs d'annonce affichés à côté de Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimation des membres uniques ayant eu au moins une impression (≤92 jours). |
| `card_clicks` | INTEGER | Nombre de clics par carte de carrousel (pivots non démographiques uniquement). |
| `card_impressions` | INTEGER | Nombre d'impressions par carte de carrousel (pivots non démographiques uniquement). |
| `clicks` | INTEGER | Nombre de clics facturables selon l'objectif de la campagne. |
| `comment_likes` | INTEGER | Nombre de « J'aime » sur les commentaires du Sponsored Content. |
| `comments` | INTEGER | Nombre de commentaires sur le Sponsored Content. |
| `company_page_clicks` | INTEGER | Nombre de clics pour voir la page LinkedIn de l'entreprise. |
| `conversion_value_in_local_currency` | FLOAT | Valeur de conversion dans la devise locale du compte (pivots non démographiques). |
| `cost_in_local_currency` | FLOAT | Coût publicitaire total dans la devise locale du compte. |
| `cost_in_usd` | FLOAT | Coût publicitaire total converti en USD. |
| `external_website_conversions` | INTEGER | Total des conversions après un clic ou une vue d'annonce. |
| `external_website_post_click_conversions` | INTEGER | Conversions survenues spécifiquement après un clic sur une annonce. |
| `external_website_post_view_conversions` | INTEGER | Conversions survenues spécifiquement après la vue d'une annonce. |
| `follows` | INTEGER | Nombre d'abonnements issus des annonces. |
| `full_screen_plays` | INTEGER | Nombre de lectures de vidéo en plein écran. |
| `impressions` | INTEGER | Nombre d'impressions de l'annonce (ou « envois » pour Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Nombre de clics menant les utilisateurs vers la page de destination de la création. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Nombre de partages de coordonnées via les formulaires Lead Gen. |
| `lead_generation_mail_interested_clicks` | INTEGER | Nombre de clics d'intérêt dans Sponsored Messaging. |
| `likes` | INTEGER | Nombre de « J'aime » sur le Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Nombre d'ouvertures de formulaires One Click Lead Gen. |
| `one_click_leads` | INTEGER | Nombre de leads générés via One Click Lead Gen. |
| `opens` | INTEGER | Nombre d'ouvertures des annonces Sponsored Messaging. |
| `other_engagements` | INTEGER | Nombre des autres interactions des utilisateurs avec le bloc d'annonce. |
| `sends` | INTEGER | Nombre d'envois des annonces Sponsored Messaging. |
| `shares` | INTEGER | Nombre de partages du Sponsored Content. |
| `text_url_clicks` | INTEGER | Nombre de clics sur les liens du corps de texte de Sponsored Messaging. |
| `total_engagements` | INTEGER | Nombre total d'interactions des utilisateurs avec le bloc d'annonce. |
| `video_completions` | INTEGER | Nombre de vidéos lues à 97-100 %. |
| `video_first_quartile_completions` | INTEGER | Nombre de vidéos lues sur les premiers 25 %. |
| `video_midpoint_completions` | INTEGER | Nombre de vidéos lues jusqu'à 50 %. |
| `video_starts` | INTEGER | Nombre de vidéos publicitaires lancées par les utilisateurs. |
| `video_third_quartile_completions` | INTEGER | Nombre de vidéos lues jusqu'à 75 %. |
| `video_views` | INTEGER | Nombre de vidéos lues ≥2 secondes à 50 % de visibilité, ou clic sur le CTA. |
| `viral_card_clicks` | INTEGER | Clics par carte de carrousel issus des impressions virales. |
| `viral_card_impressions` | INTEGER | Impressions par carte du carrousel issues des partages viraux. |
| `viral_clicks` | INTEGER | Clics issus des partages des utilisateurs dans leurs réseaux. |
| `viral_comment_likes` | INTEGER | J'aime sur des commentaires issus des impressions virales. |
| `viral_comments` | INTEGER | Commentaires issus des impressions virales. |
| `viral_company_page_clicks` | INTEGER | Clics sur la page entreprise issus des impressions virales. |
| `viral_external_website_conversions` | INTEGER | Total des conversions issues des impressions virales. |
| `viral_external_website_post_click_conversions` | INTEGER | Conversions après clic issues des impressions virales. |
| `viral_external_website_post_view_conversions` | INTEGER | Conversions après affichage issues des impressions virales. |
| `viral_follows` | INTEGER | Abonnements issus des impressions virales. |
| `viral_full_screen_plays` | INTEGER | Lectures vidéo en plein écran issues des impressions virales. |
| `viral_impressions` | INTEGER | Impressions issues des partages des utilisateurs auprès de leurs réseaux. |
| `viral_landing_page_clicks` | INTEGER | Clics vers la page de destination issus des impressions virales. |
| `viral_likes` | INTEGER | J'aime issus des impressions virales. |
| `viral_one_click_lead_form_opens` | INTEGER | Ouvertures de formulaires de lead issues des impressions virales. |
| `viral_one_click_leads` | INTEGER | Leads générés à partir des impressions virales. |
| `viral_other_engagements` | INTEGER | Autres interactions issues des impressions virales. |
| `viral_shares` | INTEGER | Partages issus des impressions virales. |
| `viral_total_engagements` | INTEGER | Toutes les interactions issues des impressions virales. |
| `viral_video_completions` | INTEGER | Vues de vidéo complètes issues des impressions virales. |
| `viral_video_first_quartile_completions` | INTEGER | Vues des premiers 25 % de la vidéo issues des impressions virales. |
| `viral_video_midpoint_completions` | INTEGER | Vues de vidéo à 50 % issues des impressions virales. |
| `viral_video_starts` | INTEGER | Lancements de vidéo issus des impressions virales. |
| `viral_video_third_quartile_completions` | INTEGER | Vues de vidéo à 75 % issues des impressions virales. |
| `viral_video_views` | INTEGER | Vues de vidéo standard issues des impressions virales. |

</details>

### Ad Analytics by Member Job Function

Agrège les métriques de performance selon la fonction des membres. Segmente les performances quotidiennes des campagnes par fonction pour identifier les rôles professionnels engagés, optimiser le ciblage par rôle et mesurer la pénétration par domaine fonctionnel pour un marketing par persona. Remarque : données limitées aux 100 premières valeurs par création et par jour, avec un délai de reporting de 12 à 24 heures.

Table: `ad_analytics_by_member_job_function`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING |  |
| `member_job_function` (clé) | STRING | Identifiant URN de fonction issu du pivot démographique (par ex. urn:li:function:8). Représente la catégorie de fonction des membres LinkedIn ayant interagi avec les annonces. À résoudre via l'API functions. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Nombre de clics sur les boutons d'action de Sponsored Messaging. |
| `ad_unit_clicks` | INTEGER | Nombre de clics sur les blocs d'annonce affichés à côté de Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimation des membres uniques ayant eu au moins une impression (≤92 jours). |
| `card_clicks` | INTEGER | Nombre de clics par carte de carrousel (pivots non démographiques uniquement). |
| `card_impressions` | INTEGER | Nombre d'impressions par carte de carrousel (pivots non démographiques uniquement). |
| `clicks` | INTEGER | Nombre de clics facturables selon l'objectif de la campagne. |
| `comment_likes` | INTEGER | Nombre de « J'aime » sur les commentaires du Sponsored Content. |
| `comments` | INTEGER | Nombre de commentaires sur le Sponsored Content. |
| `company_page_clicks` | INTEGER | Nombre de clics pour voir la page LinkedIn de l'entreprise. |
| `conversion_value_in_local_currency` | FLOAT | Valeur de conversion dans la devise locale du compte (pivots non démographiques). |
| `cost_in_local_currency` | FLOAT | Coût publicitaire total dans la devise locale du compte. |
| `cost_in_usd` | FLOAT | Coût publicitaire total converti en USD. |
| `external_website_conversions` | INTEGER | Total des conversions après un clic ou une vue d'annonce. |
| `external_website_post_click_conversions` | INTEGER | Conversions survenues spécifiquement après un clic sur une annonce. |
| `external_website_post_view_conversions` | INTEGER | Conversions survenues spécifiquement après la vue d'une annonce. |
| `follows` | INTEGER | Nombre d'abonnements issus des annonces. |
| `full_screen_plays` | INTEGER | Nombre de lectures de vidéo en plein écran. |
| `impressions` | INTEGER | Nombre d'impressions de l'annonce (ou « envois » pour Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Nombre de clics menant les utilisateurs vers la page de destination de la création. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Nombre de partages de coordonnées via les formulaires Lead Gen. |
| `lead_generation_mail_interested_clicks` | INTEGER | Nombre de clics d'intérêt dans Sponsored Messaging. |
| `likes` | INTEGER | Nombre de « J'aime » sur le Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Nombre d'ouvertures de formulaires One Click Lead Gen. |
| `one_click_leads` | INTEGER | Nombre de leads générés via One Click Lead Gen. |
| `opens` | INTEGER | Nombre d'ouvertures des annonces Sponsored Messaging. |
| `other_engagements` | INTEGER | Nombre des autres interactions des utilisateurs avec le bloc d'annonce. |
| `sends` | INTEGER | Nombre d'envois des annonces Sponsored Messaging. |
| `shares` | INTEGER | Nombre de partages du Sponsored Content. |
| `text_url_clicks` | INTEGER | Nombre de clics sur les liens du corps de texte de Sponsored Messaging. |
| `total_engagements` | INTEGER | Nombre total d'interactions des utilisateurs avec le bloc d'annonce. |
| `video_completions` | INTEGER | Nombre de vidéos lues à 97-100 %. |
| `video_first_quartile_completions` | INTEGER | Nombre de vidéos lues sur les premiers 25 %. |
| `video_midpoint_completions` | INTEGER | Nombre de vidéos lues jusqu'à 50 %. |
| `video_starts` | INTEGER | Nombre de vidéos publicitaires lancées par les utilisateurs. |
| `video_third_quartile_completions` | INTEGER | Nombre de vidéos lues jusqu'à 75 %. |
| `video_views` | INTEGER | Nombre de vidéos lues ≥2 secondes à 50 % de visibilité, ou clic sur le CTA. |
| `viral_card_clicks` | INTEGER | Clics par carte de carrousel issus des impressions virales. |
| `viral_card_impressions` | INTEGER | Impressions par carte du carrousel issues des partages viraux. |
| `viral_clicks` | INTEGER | Clics issus des partages des utilisateurs dans leurs réseaux. |
| `viral_comment_likes` | INTEGER | J'aime sur des commentaires issus des impressions virales. |
| `viral_comments` | INTEGER | Commentaires issus des impressions virales. |
| `viral_company_page_clicks` | INTEGER | Clics sur la page entreprise issus des impressions virales. |
| `viral_external_website_conversions` | INTEGER | Total des conversions issues des impressions virales. |
| `viral_external_website_post_click_conversions` | INTEGER | Conversions après clic issues des impressions virales. |
| `viral_external_website_post_view_conversions` | INTEGER | Conversions après affichage issues des impressions virales. |
| `viral_follows` | INTEGER | Abonnements issus des impressions virales. |
| `viral_full_screen_plays` | INTEGER | Lectures vidéo en plein écran issues des impressions virales. |
| `viral_impressions` | INTEGER | Impressions issues des partages des utilisateurs auprès de leurs réseaux. |
| `viral_landing_page_clicks` | INTEGER | Clics vers la page de destination issus des impressions virales. |
| `viral_likes` | INTEGER | J'aime issus des impressions virales. |
| `viral_one_click_lead_form_opens` | INTEGER | Ouvertures de formulaires de lead issues des impressions virales. |
| `viral_one_click_leads` | INTEGER | Leads générés à partir des impressions virales. |
| `viral_other_engagements` | INTEGER | Autres interactions issues des impressions virales. |
| `viral_shares` | INTEGER | Partages issus des impressions virales. |
| `viral_total_engagements` | INTEGER | Toutes les interactions issues des impressions virales. |
| `viral_video_completions` | INTEGER | Vues de vidéo complètes issues des impressions virales. |
| `viral_video_first_quartile_completions` | INTEGER | Vues des premiers 25 % de la vidéo issues des impressions virales. |
| `viral_video_midpoint_completions` | INTEGER | Vues de vidéo à 50 % issues des impressions virales. |
| `viral_video_starts` | INTEGER | Lancements de vidéo issus des impressions virales. |
| `viral_video_third_quartile_completions` | INTEGER | Vues de vidéo à 75 % issues des impressions virales. |
| `viral_video_views` | INTEGER | Vues de vidéo standard issues des impressions virales. |

</details>

### Ad Analytics by Member Job Title

Agrège les métriques de performance selon l'intitulé de poste des membres. Segmente les performances quotidiennes des campagnes par intitulé de poste pour identifier les décideurs à forte valeur, optimiser le ciblage par niveau hiérarchique et mesurer la pénétration par intitulé pour un ciblage d'audience précis. Remarque : données limitées aux 100 premières valeurs par création et par jour, avec un délai de reporting de 12 à 24 heures.

Table: `ad_analytics_by_member_job_title`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING |  |
| `member_job_title` (clé) | STRING | Identifiant URN d'intitulé de poste issu du pivot démographique (par ex. urn:li:title:9). Représente l'intitulé de poste des membres LinkedIn ayant interagi avec les annonces. À résoudre via l'API titles. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Nombre de clics sur les boutons d'action de Sponsored Messaging. |
| `ad_unit_clicks` | INTEGER | Nombre de clics sur les blocs d'annonce affichés à côté de Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimation des membres uniques ayant eu au moins une impression (≤92 jours). |
| `card_clicks` | INTEGER | Nombre de clics par carte de carrousel (pivots non démographiques uniquement). |
| `card_impressions` | INTEGER | Nombre d'impressions par carte de carrousel (pivots non démographiques uniquement). |
| `clicks` | INTEGER | Nombre de clics facturables selon l'objectif de la campagne. |
| `comment_likes` | INTEGER | Nombre de « J'aime » sur les commentaires du Sponsored Content. |
| `comments` | INTEGER | Nombre de commentaires sur le Sponsored Content. |
| `company_page_clicks` | INTEGER | Nombre de clics pour voir la page LinkedIn de l'entreprise. |
| `conversion_value_in_local_currency` | FLOAT | Valeur de conversion dans la devise locale du compte (pivots non démographiques). |
| `cost_in_local_currency` | FLOAT | Coût publicitaire total dans la devise locale du compte. |
| `cost_in_usd` | FLOAT | Coût publicitaire total converti en USD. |
| `external_website_conversions` | INTEGER | Total des conversions après un clic ou une vue d'annonce. |
| `external_website_post_click_conversions` | INTEGER | Conversions survenues spécifiquement après un clic sur une annonce. |
| `external_website_post_view_conversions` | INTEGER | Conversions survenues spécifiquement après la vue d'une annonce. |
| `follows` | INTEGER | Nombre d'abonnements issus des annonces. |
| `full_screen_plays` | INTEGER | Nombre de lectures de vidéo en plein écran. |
| `impressions` | INTEGER | Nombre d'impressions de l'annonce (ou « envois » pour Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Nombre de clics menant les utilisateurs vers la page de destination de la création. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Nombre de partages de coordonnées via les formulaires Lead Gen. |
| `lead_generation_mail_interested_clicks` | INTEGER | Nombre de clics d'intérêt dans Sponsored Messaging. |
| `likes` | INTEGER | Nombre de « J'aime » sur le Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Nombre d'ouvertures de formulaires One Click Lead Gen. |
| `one_click_leads` | INTEGER | Nombre de leads générés via One Click Lead Gen. |
| `opens` | INTEGER | Nombre d'ouvertures des annonces Sponsored Messaging. |
| `other_engagements` | INTEGER | Nombre des autres interactions des utilisateurs avec le bloc d'annonce. |
| `sends` | INTEGER | Nombre d'envois des annonces Sponsored Messaging. |
| `shares` | INTEGER | Nombre de partages du Sponsored Content. |
| `text_url_clicks` | INTEGER | Nombre de clics sur les liens du corps de texte de Sponsored Messaging. |
| `total_engagements` | INTEGER | Nombre total d'interactions des utilisateurs avec le bloc d'annonce. |
| `video_completions` | INTEGER | Nombre de vidéos lues à 97-100 %. |
| `video_first_quartile_completions` | INTEGER | Nombre de vidéos lues sur les premiers 25 %. |
| `video_midpoint_completions` | INTEGER | Nombre de vidéos lues jusqu'à 50 %. |
| `video_starts` | INTEGER | Nombre de vidéos publicitaires lancées par les utilisateurs. |
| `video_third_quartile_completions` | INTEGER | Nombre de vidéos lues jusqu'à 75 %. |
| `video_views` | INTEGER | Nombre de vidéos lues ≥2 secondes à 50 % de visibilité, ou clic sur le CTA. |
| `viral_card_clicks` | INTEGER | Clics par carte de carrousel issus des impressions virales. |
| `viral_card_impressions` | INTEGER | Impressions par carte du carrousel issues des partages viraux. |
| `viral_clicks` | INTEGER | Clics issus des partages des utilisateurs dans leurs réseaux. |
| `viral_comment_likes` | INTEGER | J'aime sur des commentaires issus des impressions virales. |
| `viral_comments` | INTEGER | Commentaires issus des impressions virales. |
| `viral_company_page_clicks` | INTEGER | Clics sur la page entreprise issus des impressions virales. |
| `viral_external_website_conversions` | INTEGER | Total des conversions issues des impressions virales. |
| `viral_external_website_post_click_conversions` | INTEGER | Conversions après clic issues des impressions virales. |
| `viral_external_website_post_view_conversions` | INTEGER | Conversions après affichage issues des impressions virales. |
| `viral_follows` | INTEGER | Abonnements issus des impressions virales. |
| `viral_full_screen_plays` | INTEGER | Lectures vidéo en plein écran issues des impressions virales. |
| `viral_impressions` | INTEGER | Impressions issues des partages des utilisateurs auprès de leurs réseaux. |
| `viral_landing_page_clicks` | INTEGER | Clics vers la page de destination issus des impressions virales. |
| `viral_likes` | INTEGER | J'aime issus des impressions virales. |
| `viral_one_click_lead_form_opens` | INTEGER | Ouvertures de formulaires de lead issues des impressions virales. |
| `viral_one_click_leads` | INTEGER | Leads générés à partir des impressions virales. |
| `viral_other_engagements` | INTEGER | Autres interactions issues des impressions virales. |
| `viral_shares` | INTEGER | Partages issus des impressions virales. |
| `viral_total_engagements` | INTEGER | Toutes les interactions issues des impressions virales. |
| `viral_video_completions` | INTEGER | Vues de vidéo complètes issues des impressions virales. |
| `viral_video_first_quartile_completions` | INTEGER | Vues des premiers 25 % de la vidéo issues des impressions virales. |
| `viral_video_midpoint_completions` | INTEGER | Vues de vidéo à 50 % issues des impressions virales. |
| `viral_video_starts` | INTEGER | Lancements de vidéo issus des impressions virales. |
| `viral_video_third_quartile_completions` | INTEGER | Vues de vidéo à 75 % issues des impressions virales. |
| `viral_video_views` | INTEGER | Vues de vidéo standard issues des impressions virales. |

</details>

### Ad Analytics by Member Region

Agrège les métriques de performance selon la région des membres. Segmente les performances quotidiennes des campagnes par région géographique pour identifier les opportunités infranationales, optimiser le ciblage régional au sein des pays et mesurer la pénétration sur les marchés locaux. Remarque : données limitées aux 100 premières valeurs par création et par jour, avec un délai de reporting de 12 à 24 heures.

Table: `ad_analytics_by_member_region`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING |  |
| `member_region` (clé) | STRING | Identifiant URN de la région issu du pivot démographique (par ex. urn:li:region:104565322). Représente la région géographique des membres LinkedIn ayant interagi avec les annonces. À résoudre via l'API geo. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `action_clicks` | INTEGER | Nombre de clics sur les boutons d'action de Sponsored Messaging. |
| `ad_unit_clicks` | INTEGER | Nombre de clics sur les blocs d'annonce affichés à côté de Sponsored Messaging. |
| `approximate_unique_impressions` | INTEGER | Estimation des membres uniques ayant eu au moins une impression (≤92 jours). |
| `card_clicks` | INTEGER | Nombre de clics par carte de carrousel (pivots non démographiques uniquement). |
| `card_impressions` | INTEGER | Nombre d'impressions par carte de carrousel (pivots non démographiques uniquement). |
| `clicks` | INTEGER | Nombre de clics facturables selon l'objectif de la campagne. |
| `comment_likes` | INTEGER | Nombre de « J'aime » sur les commentaires du Sponsored Content. |
| `comments` | INTEGER | Nombre de commentaires sur le Sponsored Content. |
| `company_page_clicks` | INTEGER | Nombre de clics pour voir la page LinkedIn de l'entreprise. |
| `conversion_value_in_local_currency` | FLOAT | Valeur de conversion dans la devise locale du compte (pivots non démographiques). |
| `cost_in_local_currency` | FLOAT | Coût publicitaire total dans la devise locale du compte. |
| `cost_in_usd` | FLOAT | Coût publicitaire total converti en USD. |
| `external_website_conversions` | INTEGER | Total des conversions après un clic ou une vue d'annonce. |
| `external_website_post_click_conversions` | INTEGER | Conversions survenues spécifiquement après un clic sur une annonce. |
| `external_website_post_view_conversions` | INTEGER | Conversions survenues spécifiquement après la vue d'une annonce. |
| `follows` | INTEGER | Nombre d'abonnements issus des annonces. |
| `full_screen_plays` | INTEGER | Nombre de lectures de vidéo en plein écran. |
| `impressions` | INTEGER | Nombre d'impressions de l'annonce (ou « envois » pour Sponsored Messaging). |
| `landing_page_clicks` | INTEGER | Nombre de clics menant les utilisateurs vers la page de destination de la création. |
| `lead_generation_mail_contact_info_shares` | INTEGER | Nombre de partages de coordonnées via les formulaires Lead Gen. |
| `lead_generation_mail_interested_clicks` | INTEGER | Nombre de clics d'intérêt dans Sponsored Messaging. |
| `likes` | INTEGER | Nombre de « J'aime » sur le Sponsored Content. |
| `one_click_lead_form_opens` | INTEGER | Nombre d'ouvertures de formulaires One Click Lead Gen. |
| `one_click_leads` | INTEGER | Nombre de leads générés via One Click Lead Gen. |
| `opens` | INTEGER | Nombre d'ouvertures des annonces Sponsored Messaging. |
| `other_engagements` | INTEGER | Nombre des autres interactions des utilisateurs avec le bloc d'annonce. |
| `sends` | INTEGER | Nombre d'envois des annonces Sponsored Messaging. |
| `shares` | INTEGER | Nombre de partages du Sponsored Content. |
| `text_url_clicks` | INTEGER | Nombre de clics sur les liens du corps de texte de Sponsored Messaging. |
| `total_engagements` | INTEGER | Nombre total d'interactions des utilisateurs avec le bloc d'annonce. |
| `video_completions` | INTEGER | Nombre de vidéos lues à 97-100 %. |
| `video_first_quartile_completions` | INTEGER | Nombre de vidéos lues sur les premiers 25 %. |
| `video_midpoint_completions` | INTEGER | Nombre de vidéos lues jusqu'à 50 %. |
| `video_starts` | INTEGER | Nombre de vidéos publicitaires lancées par les utilisateurs. |
| `video_third_quartile_completions` | INTEGER | Nombre de vidéos lues jusqu'à 75 %. |
| `video_views` | INTEGER | Nombre de vidéos lues ≥2 secondes à 50 % de visibilité, ou clic sur le CTA. |
| `viral_card_clicks` | INTEGER | Clics par carte de carrousel issus des impressions virales. |
| `viral_card_impressions` | INTEGER | Impressions par carte du carrousel issues des partages viraux. |
| `viral_clicks` | INTEGER | Clics issus des partages des utilisateurs dans leurs réseaux. |
| `viral_comment_likes` | INTEGER | J'aime sur des commentaires issus des impressions virales. |
| `viral_comments` | INTEGER | Commentaires issus des impressions virales. |
| `viral_company_page_clicks` | INTEGER | Clics sur la page entreprise issus des impressions virales. |
| `viral_external_website_conversions` | INTEGER | Total des conversions issues des impressions virales. |
| `viral_external_website_post_click_conversions` | INTEGER | Conversions après clic issues des impressions virales. |
| `viral_external_website_post_view_conversions` | INTEGER | Conversions après affichage issues des impressions virales. |
| `viral_follows` | INTEGER | Abonnements issus des impressions virales. |
| `viral_full_screen_plays` | INTEGER | Lectures vidéo en plein écran issues des impressions virales. |
| `viral_impressions` | INTEGER | Impressions issues des partages des utilisateurs auprès de leurs réseaux. |
| `viral_landing_page_clicks` | INTEGER | Clics vers la page de destination issus des impressions virales. |
| `viral_likes` | INTEGER | J'aime issus des impressions virales. |
| `viral_one_click_lead_form_opens` | INTEGER | Ouvertures de formulaires de lead issues des impressions virales. |
| `viral_one_click_leads` | INTEGER | Leads générés à partir des impressions virales. |
| `viral_other_engagements` | INTEGER | Autres interactions issues des impressions virales. |
| `viral_shares` | INTEGER | Partages issus des impressions virales. |
| `viral_total_engagements` | INTEGER | Toutes les interactions issues des impressions virales. |
| `viral_video_completions` | INTEGER | Vues de vidéo complètes issues des impressions virales. |
| `viral_video_first_quartile_completions` | INTEGER | Vues des premiers 25 % de la vidéo issues des impressions virales. |
| `viral_video_midpoint_completions` | INTEGER | Vues de vidéo à 50 % issues des impressions virales. |
| `viral_video_starts` | INTEGER | Lancements de vidéo issus des impressions virales. |
| `viral_video_third_quartile_completions` | INTEGER | Vues de vidéo à 75 % issues des impressions virales. |
| `viral_video_views` | INTEGER | Vues de vidéo standard issues des impressions virales. |

</details>

<!-- End of the pre-built reports -->

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte LinkedIn a accès à Campaign Manager
* Vérifiez que vous disposez des autorisations appropriées (rôle Account Manager ou Campaign Manager)
* Assurez-vous que votre compte n'est ni suspendu ni restreint
* Essayez de déconnecter puis de reconnecter l'autorisation LinkedIn
* Vérifiez que vous utilisez le bon compte LinkedIn, celui qui a accès aux comptes publicitaires souhaités

</details>

<details>

<summary>Données manquantes</summary>

* Les données de campagne et de création nécessitent que les campagnes aient été actives et diffusées
* Les répartitions démographiques peuvent être limitées pour les campagnes à petite audience (protection de la vie privée)
* Les données de conversion nécessitent une implémentation correcte du LinkedIn Insight Tag
* Les données historiques dépendent de la date de création des campagnes et du début de leur diffusion
* Les données de référence (fonctions, secteurs, intitulés de poste) sont standardisées par LinkedIn et peuvent ne pas inclure toutes les variantes

</details>

<details>

<summary>Écarts de métriques</summary>

* De légères différences entre LinkedIn Campaign Manager et les données QUANTI: peuvent apparaître pour les raisons suivantes :
  * Différences de fuseau horaire (LinkedIn utilise l'heure du Pacifique)
  * Moment de l'agrégation des données
  * Conversions de devises
  * Calcul différent des métriques virales
* La somme des répartitions démographiques correspond aux totaux de campagne, mais un même membre peut être compté dans plusieurs segments démographiques

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [www.quanti.io/learn/fr](https://www.quanti.io/learn/fr)

</details>
