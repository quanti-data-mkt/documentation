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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Locations

Informations sur les établissements : adresse, catégories, horaires et métadonnées. Tenir à jour un catalogue de tous les établissements avec leurs adresses, catégories, horaires d'ouverture et métadonnées Google. Permet l'analyse par établissement et sert de table de référence pour les avis et les métriques de performance.

Table: `location`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `name` (clé) | STRING | Identifiant unique Google (format : locations/{location_id}) |
| `language_code` | STRING | Langue de l'établissement (non modifiable) |
| `store_code` | STRING | Identifiant unique externe pour vos propres systèmes |
| `title` | STRING | Nom de l'emplacement tel qu'affiché sur la boutique en ligne |
| `primary_phone` | STRING | Numéro de téléphone principal |
| `additional_phones` | STRING | Numéros de téléphone supplémentaires (tableau JSON) |
| `primary_category_name` | STRING | ID de la catégorie principale (par ex. gcid:restaurant) |
| `primary_category_display_name` | STRING | Nom d'affichage de la catégorie principale |
| `additional_categories` | STRING | Catégories supplémentaires (tableau JSON) |
| `storefront_address_region_code` | STRING | Code pays/région (ex. FR, US) |
| `storefront_address_postal_code` | STRING | Code postal |
| `storefront_address_administrative_area` | STRING | État, province ou département |
| `storefront_address_locality` | STRING | Ville (par ex. Paris) |
| `storefront_address_address_lines` | STRING | Lignes d'adresse non structurées (tableau JSON) |
| `website_uri` | STRING | URL du site web de l'établissement |
| `regular_hours` | STRING | Horaires d'ouverture habituels (objet JSON) |
| `special_hours` | STRING | Horaires spéciaux pour les jours fériés et exceptions (objet JSON) |
| `latlng_latitude` | FLOAT | Latitude (-90.0 à +90.0) |
| `latlng_longitude` | FLOAT | Longitude (-180.0 à +180.0) |
| `open_info_status` | STRING | Statut d'ouverture (OPEN, CLOSED, etc.) |
| `metadata` | STRING | Objet de métadonnées complet (placeId, mapsUri, canDelete, etc.) en JSON |
| `profile_description` | STRING | Description de l'établissement fournie par le marchand |
| `labels` | STRING | Tags personnalisés non visibles par les clients (tableau JSON) |
| `service_items` | STRING | Services proposés par le marchand (tableau JSON) |

</details>

### Reviews

Avis clients avec notes, commentaires et réponses du marchand. Suivre les avis clients sur l'ensemble des établissements, surveiller les notes et les taux de réponse du commerçant. Permet l'analyse de sentiment et l'identification des axes d'amélioration.

Table: `review`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `name` (clé) | STRING | Nom de ressource (format : accounts/{accountId}/locations/{locationId}/reviews/{reviewId}) |
| `review_id` (clé) | STRING | Identifiant unique chiffré de l'avis |
| `location_id` | STRING | Identifiant de l'établissement extrait du nom (pour la jointure avec la table location) |
| `star_rating` | STRING | Note en étoiles (ONE, TWO, THREE, FOUR, FIVE) |
| `comment` | STRING | Texte de l'avis |
| `create_time` | TIMESTAMP | Horodatage de création de l'avis (ISO 8601) |
| `update_time` | TIMESTAMP | Horodatage de dernière mise à jour de l'avis (ISO 8601) |
| `reviewer_display_name` | STRING | Nom affiché de l'auteur de l'avis |
| `reviewer_profile_photo_url` | STRING | URL de la photo de profil de l'auteur de l'avis |
| `reviewer_is_anonymous` | BOOLEAN | Indique si l'auteur de l'avis est anonyme |
| `review_reply_comment` | STRING | Texte de la réponse du marchand |
| `review_reply_update_time` | TIMESTAMP | Horodatage de la dernière mise à jour de la réponse du marchand (ISO 8601) |

</details>

## Tables de faits

### Location Insight

Métriques quotidiennes de performance par établissement (impressions, clics, actions). Analyser la performance quotidienne des établissements : impressions sur Search et Maps, clics d'appel, clics vers le site web, demandes d'itinéraire et réservations. Une ligne par établissement, par jour et par métrique (structure dénormalisée).

Table: `location_insight`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `location_id` (clé) | STRING | Identifiant de l'établissement (extrait du paramètre de chemin de l'API) |
| `date` (clé) | DATE | Date du rapport |
| `daily_metric` (clé) | STRING | Type de métrique (BUSINESS_IMPRESSIONS_DESKTOP_MAPS, CALL_CLICKS, WEBSITE_CLICKS, etc.) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | INTEGER | Valeur de la métrique pour ce jour |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Fenêtre de rattrapage (lookback window)** : la fenêtre de rattrapage par défaut est de **7 jours**. Les métriques et les avis sont resynchronisés sur la fenêtre de rattrapage pour capter les mises à jour rétroactives.
* **Données historiques** : jusqu'à **18 mois** (540 jours) d'historique peuvent être chargés lors de la configuration initiale.
* **Granularité de `location_insight`** : les métriques sont stockées dans un format étroit (dépivoté), soit une ligne par métrique, par jour et par établissement. Utilisez un pivot dans votre outil de BI ou un `CASE WHEN` SQL pour restructurer les données par type de métrique.
