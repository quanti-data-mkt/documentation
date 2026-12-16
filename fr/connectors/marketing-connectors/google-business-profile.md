---
description: 'Connectez Google Business Profile à QUANTI: en suivant notre guide de configuration.'
---

# Google Business Profile

<a href="https://dbdiagram.io/e/6a0c63899f1f8ec47b5182ca/6a0c63e99f1f8ec47b518a1d" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Google Business Profile à QUANTI:, il vous faut :

* Un compte [Google Business Profile](https://business.google.com) avec au moins un établissement validé
* Un compte Google disposant d'un accès **Owner** ou **Manager** au Business Profile

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez votre compte Google

* Cliquez sur **Continue with Google**
* Vous êtes redirigé vers la page d'autorisation de Google
* Connectez-vous avec les identifiants de votre compte Google
* Vérifiez et acceptez les autorisations demandées
* Vous êtes ensuite redirigé automatiquement vers QUANTI:
{% endstep %}

{% step %}
#### Sélectionnez votre Business Account

Sélectionnez le Business Account que vous souhaitez synchroniser. Chaque Business Account peut contenir plusieurs établissements.

{% hint style="info" %}
Un seul Business Account peut être sélectionné par connecteur. Pour synchroniser plusieurs Business Accounts, créez un connecteur par compte.
{% endhint %}
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : donnez un nom à votre connecteur. Il doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}
{% endstepper %}

***

## Pre-built reports

**location** : données de référence des établissements : adresse (région, code postal, ville, lignes d'adresse), catégories principale et supplémentaires, coordonnées (téléphone, site web), horaires d'ouverture (habituels et exceptionnels), coordonnées GPS, statut ouvert/fermé, description du profil, libellés et prestations. Une ligne par établissement, mise à jour à chaque synchronisation.

**review** : avis clients déposés sur Google Maps pour chaque établissement : note en étoiles (de ONE à FIVE), texte du commentaire, horodatages de création et de mise à jour, nom affiché de l'auteur, indicateur d'anonymat et réponse du commerçant (commentaire et date de mise à jour). Une nouvelle ligne est insérée à chaque synchronisation pour chaque avis, ce qui permet de suivre l'historique des avis.

**location\_insight** : métriques de performance quotidiennes par établissement et par type de métrique. Chaque ligne représente une métrique pour un établissement et un jour donnés. Dimensions : location\_id, date, daily\_metric. Métrique : value.

Les valeurs de `daily_metric` disponibles sont notamment :

* `BUSINESS_IMPRESSIONS_DESKTOP_MAPS` : impressions sur Google Maps (ordinateur)
* `BUSINESS_IMPRESSIONS_DESKTOP_SEARCH` : impressions sur la recherche Google (ordinateur)
* `BUSINESS_IMPRESSIONS_MOBILE_MAPS` : impressions sur Google Maps (mobile)
* `BUSINESS_IMPRESSIONS_MOBILE_SEARCH` : impressions sur la recherche Google (mobile)
* `BUSINESS_DIRECTION_REQUESTS` : clics sur "Get directions"
* `CALL_CLICKS` : clics sur le numéro de téléphone
* `WEBSITE_CLICKS` : clics sur l'URL du site web
* `BUSINESS_BOOKINGS` : réservations effectuées via le profil
* `BUSINESS_FOOD_ORDERS` : commandes de repas passées via le profil
* `BUSINESS_CONVERSATIONS` : conversations engagées via le profil

```mermaid
erDiagram
    location {
        TIMESTAMP _quanti_loaded_at PK
        STRING    name PK
        STRING    language_code
        STRING    store_code
        STRING    title
        STRING    primary_phone
        STRING    primary_category_display_name
        STRING    storefront_address_region_code
        STRING    storefront_address_postal_code
        STRING    storefront_address_locality
        STRING    storefront_address_address_lines
        STRING    website_uri
        STRING    regular_hours
        FLOAT     latlng_latitude
        FLOAT     latlng_longitude
        STRING    open_info_status
        STRING    profile_description
    }
    review {
        TIMESTAMP _quanti_loaded_at PK
        STRING    name PK
        STRING    review_id PK
        STRING    location_id
        STRING    star_rating
        STRING    comment
        TIMESTAMP create_time
        TIMESTAMP update_time
        STRING    reviewer_display_name
        BOOLEAN   reviewer_is_anonymous
        STRING    review_reply_comment
    }
    location_insight {
        STRING  _quanti_ad_account
        DATE    _quanti_date PK
        STRING  location_id PK
        DATE    date PK
        STRING  daily_metric PK
        INTEGER value
    }

    location ||--o{ review          : "name / location_id"
    location ||--o{ location_insight : "name / location_id"
```

***

<a href="https://dbdiagram.io/e/6a0c63899f1f8ec47b5182ca/6a0c63e99f1f8ec47b518a1d" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Fenêtre de rattrapage (lookback window)** : la fenêtre de rattrapage par défaut est de **7 jours**. Les métriques et les avis sont resynchronisés sur la fenêtre de rattrapage pour capter les mises à jour rétroactives.
* **Données historiques** : jusqu'à **18 mois** (540 jours) d'historique peuvent être chargés lors de la configuration initiale.
* **Granularité de `location_insight`** : les métriques sont stockées dans un format étroit (dépivoté), soit une ligne par métrique, par jour et par établissement. Utilisez un pivot dans votre outil de BI ou un `CASE WHEN` SQL pour restructurer les données par type de métrique.
