---
description: 'Connectez TikTok Organic à QUANTI: en suivant notre guide de configuration.'
---

# TikTok Organic

<a href="https://dbdiagram.io/e/69bd5d7d78c6c4bc7a302be3/69bd5ddefb2db18e3bcabd49" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter TikTok Organic à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte TikTok Business** : votre profil TikTok doit être un compte Business. Les comptes Personal et Creator ne sont pas pris en charge.
  * Pour le convertir : ouvrez l'application TikTok → Settings → Manage account → Switch to Professional account → Business
* **Un seul compte par connecteur** : l'API de TikTok n'autorise qu'un compte Business par connecteur. Pour synchroniser plusieurs comptes, créez un connecteur par compte.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez votre compte TikTok Business

* Cliquez sur **Continue with TikTok Business**
* Vous êtes redirigé vers la page d'autorisation de TikTok
* Connectez-vous avec les identifiants de votre compte TikTok Business
* Vérifiez et approuvez les autorisations demandées
* Vous êtes automatiquement redirigé vers QUANTI: ensuite

{% hint style="warning" %}
Veillez à vous connecter avec un compte **TikTok Business**. Si votre compte n'est pas un compte Business, une erreur s'affiche. Vous pouvez convertir votre compte dans l'application TikTok, sous Settings → Manage account → Switch to Professional account → Business.
{% endhint %}
{% endstep %}

{% step %}
#### Confirmez votre compte

* QUANTI: affiche le détail du compte authentifié : nom d'affichage, nom d'utilisateur, avatar et type de compte
* Vérifiez qu'il s'agit du bon compte et cliquez sur **Continue**

{% hint style="info" %}
Un seul compte TikTok Business peut être connecté par connecteur. Pour synchroniser un autre compte, créez un nouveau connecteur.
{% endhint %}
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Tous les rapports sont sélectionnés par défaut : désélectionnez ceux dont vous n'avez pas besoin
* Au moins un rapport doit être sélectionné pour continuer
* Cliquez sur **Continue**
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : un nom unique pour ce connecteur (par défaut : `TikTok Organic - {display_name}`)
* **Dataset ID** : l'identifiant du dataset BigQuery dans lequel les tables seront créées (par défaut : `tiktokorganic_{username}`)
  * Il doit être en minuscules, commencer par une lettre et ne contenir que des lettres, des chiffres et des underscores
  * Le dataset sera créé automatiquement s'il n'existe pas
* Cliquez sur **Save** pour créer le connecteur
{% endstep %}

{% step %}
#### Terminez la configuration

* Pour la première synchronisation, vous avez les options suivantes :
  * Activer la synchronisation automatique, pour des synchronisations récurrentes (quotidiennes ou hebdomadaires), en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique : **60 jours** d'historique disponibles au maximum
  * Lancer immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 4 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Profile

Attributs et informations du profil du compte.

Table: `profile`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `username` (clé) | STRING | Nom d'utilisateur du compte TikTok (identifiant). |
| `display_name` | STRING | Nom d'affichage du compte (surnom). |
| `bio_description` | STRING | Biographie du profil. |
| `profile_image` | STRING | URL temporaire de la photo de profil (avec paramètre d'expiration). |
| `profile_deep_link` | STRING | Lien profond vers la page de profil TikTok. |
| `is_verified` | BOOLEAN | Statut de vérification du compte (badge vérifié). |
| `is_business_account` | BOOLEAN | Indique si le compte est un compte TikTok Business. |

</details>

### Profile snapshot metric

Métriques cumulées actuelles du compte.

Table: `profile_snapshot_metric`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `username` (clé) | STRING | Nom d'utilisateur du compte TikTok (clé primaire composite). |
| `_quanti_sync_date` (clé) | TIMESTAMP | Date et heure de la collecte (clé primaire composite pour l'historisation). |
| `audience_countries` | STRING | Répartition géographique des abonnés par pays (stockée sous forme de tableau JSON). |
| `audience_cities` | STRING | Répartition géographique des abonnés par ville (stockée sous forme de tableau JSON). |
| `audience_ages` | STRING | Répartition démographique des abonnés par tranche d'âge (stockée en tableau JSON). |
| `audience_genders` | STRING | Répartition démographique des abonnés par sexe (stockée en tableau JSON). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `followers_count` | INTEGER | Nombre total d'abonnés. |
| `following_count` | INTEGER | Nombre total de comptes suivis. |
| `total_likes` | INTEGER | Nombre total de J'aime reçus sur l'ensemble des vidéos publiées. |
| `videos_count` | INTEGER | Nombre total de vidéos publiques publiées. |

</details>

### Video snapshot metric

Métriques instantanées au niveau de la vidéo, relevées au moment de la synchronisation.

Table: `video_snapshot_metric`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `item_id` (clé) | STRING | Identifiant unique du post TikTok. |
| `_quanti_sync_date` (clé) | TIMESTAMP | Date et heure de la collecte (clé primaire composite pour l'historisation). |
| `media_type` | STRING | Type de post : VIDEO ou PHOTO. |
| `create_time` | TIMESTAMP | Date et heure de publication du post (converties depuis un timestamp Unix). |
| `caption` | STRING | Légende/description de la publication. |
| `thumbnail_url` | STRING | URL temporaire de la miniature de la publication. |
| `embed_url` | STRING | URL intégrable du post. |
| `share_url` | STRING | URL de partage public de la publication. |
| `video_duration` | FLOAT | Durée de la vidéo en secondes. |
| `impression_sources` | STRING | Répartition par source de trafic (tableau JSON : For You, Follow, Sound, Personal Profile, Search, Others, Direct Message). |
| `audience_genders` | STRING | Répartition des spectateurs par sexe (tableau JSON : Female, Male, Other). |
| `audience_countries` | STRING | Principaux pays/régions des spectateurs (tableau JSON, 10 max, ISO 3166-1 alpha-2). |
| `audience_cities` | STRING | Principales villes des spectateurs (tableau JSON, 10 max). |
| `audience_types` | STRING | Répartition par type de spectateur (tableau JSON : NEW_VIEWER, RETURN_VIEWER, FOLLOWER_PERCENT, NON_FOLLOWER_PERCENT). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `likes` | INTEGER | Nombre total de J'aime sur la publication (lifetime). |
| `comments` | INTEGER | Nombre total de commentaires sur la publication (lifetime). |
| `shares` | INTEGER | Nombre total de partages de la publication (lifetime, externes + internes compris). |
| `favorites` | INTEGER | Nombre total d'ajouts de la publication aux favoris. |
| `video_views` | INTEGER | Nombre total de vues de vidéo (organiques + payantes comprises). |
| `reach` | INTEGER | Nombre d'utilisateurs uniques ayant regardé la publication au moins une fois. |
| `total_time_watched` | FLOAT | Temps de lecture total en secondes sur l'ensemble des vues. Nécessite le scope video.insights. |
| `average_time_watched` | FLOAT | Temps de visionnage moyen par vue en secondes. Nécessite le scope video.insights. |
| `full_video_watched_rate` | FLOAT | Part des spectateurs ayant regardé la vidéo en entier (de 0 à 1). Nécessite le scope video.insights. |
| `new_followers` | INTEGER | Nombre de spectateurs qui se sont abonnés après avoir vu la publication. Nécessite le scope video.insights. |
| `profile_views` | INTEGER | Vues du profil par des utilisateurs venus via cette publication. Comptes professionnels uniquement. |
| `website_clicks` | INTEGER | Clics sur le lien du site web par les utilisateurs ayant visité le profil via cette publication. Comptes Business enregistrés uniquement. |
| `phone_number_clicks` | INTEGER | Clics sur le numéro de téléphone par les utilisateurs ayant visité le profil via cette publication. Comptes Business enregistrés uniquement. |
| `lead_submissions` | INTEGER | Total des leads collectés auprès d'utilisateurs ayant visité le profil via cette publication. Comptes Business enregistrés uniquement. |
| `app_download_clicks` | INTEGER | Clics sur le lien de téléchargement de l'application par les utilisateurs ayant visité le profil via cette publication. Comptes Business enregistrés uniquement. |
| `email_clicks` | INTEGER | Clics sur le bouton E-mail par les utilisateurs ayant vu cette publication. Comptes Business enregistrés uniquement. |
| `address_clicks` | INTEGER | Clics sur le bouton Adresse par les utilisateurs ayant vu cette publication. Comptes Business enregistrés uniquement. |

</details>

## Tables de faits

### Profile daily metric

Métriques quotidiennes d'engagement et d'activité.

Table: `profile_daily_metric`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `username` (clé) | STRING | Nom d'utilisateur du compte TikTok (clé primaire composite). |
| `date` (clé) | DATE | Date des métriques quotidiennes au format YYYY-MM-DD (clé primaire composite). |
| `followers_count` | INTEGER | Instantané du nombre total d'abonnés à cette date. |
| `audience_activity` | STRING | Activité horaire des abonnés (stockée sous forme de tableau JSON avec ventilation par heure et nombre). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `video_views` | INTEGER | Nombre quotidien de vues de vidéos. |
| `unique_video_views` | INTEGER | Nombre quotidien d'utilisateurs uniques ayant vu au moins une vidéo. |
| `profile_views` | INTEGER | Nombre quotidien de vues du profil. |
| `likes` | INTEGER | Nombre quotidien de « J'aime » reçus sur les vidéos. |
| `comments` | INTEGER | Nombre quotidien de commentaires reçus sur les vidéos. |
| `shares` | INTEGER | Nombre quotidien de partages de vidéos. |
| `daily_new_followers` | INTEGER | Nombre quotidien de nouveaux abonnés gagnés. |
| `daily_lost_followers` | INTEGER | Nombre quotidien d'abonnés perdus. |
| `daily_total_followers` | INTEGER | Croissance nette quotidienne des abonnés (nouveaux abonnés moins abonnés perdus). |
| `engaged_audience` | INTEGER | Nombre quotidien d'utilisateurs ayant interagi avec au moins une vidéo. |
| `phone_number_clicks` | INTEGER | Nombre quotidien de clics sur le numéro de téléphone du profil (Registered Business Accounts uniquement). |
| `lead_submissions` | INTEGER | Nombre quotidien de leads collectés (Registered Business Accounts uniquement). |
| `app_download_clicks` | INTEGER | Nombre quotidien de clics sur le lien de téléchargement de l'app (Registered Business Accounts uniquement). |
| `bio_link_clicks` | INTEGER | Nombre quotidien de clics sur le lien de la bio. |
| `email_clicks` | INTEGER | Nombre quotidien de clics sur le bouton e-mail du profil (Registered Business Accounts uniquement). |
| `address_clicks` | INTEGER | Nombre quotidien de clics sur le bouton d'adresse du profil (Registered Business Accounts uniquement). |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Actualisation des données** : les synchronisations s'exécutent chaque jour (par défaut à 3 h 00) ou chaque semaine. La fenêtre de rattrapage (lookback window) par défaut est de 5 jours, pour capter les ajustements rétroactifs des métriques.
* **Récupération de l'historique** : la récupération de l'historique est limitée à **60 jours** au maximum.
* **Délai des métriques** : certaines métriques peuvent mettre de 24 à 48 heures avant d'être disponibles via l'API de TikTok.
* **Gestion des jetons** : la TikTok Business API émet des jetons de longue durée qui n'expirent pas automatiquement. L'utilisateur peut révoquer les jetons à la main dans TikTok → Settings → Security → Third-party apps. Si un jeton est révoqué, vous devrez reconnecter le connecteur.
* **Métriques réservées aux comptes Business** : les champs tels que `phone_number_clicks`, `lead_submissions`, `app_download_clicks`, `email_clicks` et `address_clicks` dans `profile_daily_metric` ne sont renseignés que pour les comptes enregistrés comme compte TikTok Business et dont le profil professionnel est configuré.
* **Rapports personnalisés** : ce connecteur ne prend pas en charge les requêtes personnalisées. Seuls les pre-built reports ci-dessus sont disponibles.

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte TikTok est un compte Business (et non un compte Creator ou Personal)
* Pour le convertir : application TikTok → Settings → Manage account → Switch to Professional account → Business
* Si un avertissement "Unverified app" s'affiche pendant l'autorisation, c'est normal : cliquez sur **Continue** pour poursuivre
* Si la connexion échoue, vérifiez que vous n'avez pas révoqué les autorisations de l'application dans TikTok Settings → Security → Third-party apps

</details>

<details>

<summary>Données manquantes</summary>

* L'historique est limité aux 60 derniers jours : les données plus anciennes ne peuvent pas être récupérées
* Certaines métriques peuvent ne pas être disponibles immédiatement après la publication (délai de 24 à 48 heures)
* Les métriques réservées aux comptes Business (clics sur le téléphone, leads, etc.) seront vides si votre compte n'a pas de profil professionnel configuré
* La table `video_snapshot_metric` ne contient que les vidéos qui étaient publiques au moment de la synchronisation

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [www.quanti.io/learn/fr](https://www.quanti.io/learn/fr)

</details>
