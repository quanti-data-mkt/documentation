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

## Pre-built reports

### Profile

**profile** : attributs du profil du compte, c'est-à-dire les données descriptives statiques du compte TikTok Business. Une ligne par compte, mise à jour à chaque synchronisation. Dimensions : username. Champs : display\_name, bio\_description, profile\_image, profile\_deep\_link, is\_verified, is\_business\_account.

**profile\_snapshot\_metric** : métriques cumulées du compte, relevées au moment de chaque synchronisation. Une nouvelle ligne est insérée à chaque synchronisation pour historiser l'évolution des KPI du compte. Dimensions : username, \_quanti\_sync\_date. Métriques : followers\_count, following\_count, total\_likes, videos\_count. Inclut aussi les données démographiques de l'audience sous forme de tableaux JSON : audience\_countries, audience\_cities, audience\_ages, audience\_genders.

**profile\_daily\_metric** : métriques d'engagement quotidiennes au niveau du compte. Chaque ligne représente un jour pour un compte. Dimensions : username, date. Métriques : video\_views, unique\_video\_views, profile\_views, likes, comments, shares, daily\_new\_followers, daily\_lost\_followers, daily\_total\_followers, engaged\_audience, bio\_link\_clicks. Métriques réservées aux comptes Business (renseignées uniquement pour les comptes dont le profil professionnel est configuré) : phone\_number\_clicks, lead\_submissions, app\_download\_clicks, email\_clicks, address\_clicks. Inclut aussi audience\_activity (activité des abonnés heure par heure, stockée sous forme de tableau JSON).

***

### Video

**video\_snapshot\_metric** : métriques au niveau de la vidéo, relevées au moment de chaque synchronisation. Une nouvelle ligne est insérée par vidéo à chaque synchronisation pour suivre l'évolution de l'engagement dans le temps. Dimensions : item\_id, \_quanti\_sync\_date. Champs : create\_time, caption, thumbnail\_url, embed\_url, share\_url. Métriques cumulées sur toute la durée de vie : likes, comments, shares, video\_views, reach, video\_duration, total\_time\_watched, average\_time\_watched, full\_video\_watched\_rate. Inclut aussi impression\_sources et audience\_countries (stockés sous forme de tableaux JSON).

***

```mermaid
erDiagram
    profile {
        TIMESTAMP _quanti_loaded_at PK
        STRING    username PK
        STRING    display_name
        STRING    bio_description
        BOOLEAN   is_verified
        BOOLEAN   is_business_account
    }
    profile_snapshot_metric {
        TIMESTAMP _quanti_loaded_at PK
        STRING    username PK
        TIMESTAMP _quanti_sync_date PK
        INTEGER   followers_count
        INTEGER   following_count
        INTEGER   total_likes
        INTEGER   videos_count
        STRING    audience_countries
        STRING    audience_ages
        STRING    audience_genders
    }
    profile_daily_metric {
        STRING  _quanti_ad_account
        DATE    _quanti_date PK
        STRING  _quanti_id
        STRING  username PK
        DATE    date PK
        INTEGER video_views
        INTEGER unique_video_views
        INTEGER profile_views
        INTEGER likes
        INTEGER comments
        INTEGER shares
        INTEGER daily_new_followers
        INTEGER daily_lost_followers
        INTEGER daily_total_followers
        INTEGER engaged_audience
        INTEGER bio_link_clicks
        STRING  audience_activity
    }
    video_snapshot_metric {
        TIMESTAMP _quanti_loaded_at PK
        STRING    item_id PK
        TIMESTAMP _quanti_sync_date PK
        TIMESTAMP create_time
        STRING    caption
        INTEGER   likes
        INTEGER   comments
        INTEGER   shares
        INTEGER   video_views
        INTEGER   reach
        FLOAT     video_duration
        FLOAT     total_time_watched
        FLOAT     average_time_watched
        FLOAT     full_video_watched_rate
        STRING    impression_sources
        STRING    audience_countries
    }

    profile ||--o{ profile_snapshot_metric : "username"
    profile ||--o{ profile_daily_metric    : "username"
```

***

<a href="https://dbdiagram.io/e/69bd5d7d78c6c4bc7a302be3/69bd5ddefb2db18e3bcabd49" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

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

Contactez le support QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [https://docs.quanti.io](https://docs.quanti.io/)

</details>
