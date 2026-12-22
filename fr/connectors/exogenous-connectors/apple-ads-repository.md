---
description: 'Connectez Apple Ads Repository à QUANTI: en suivant notre guide de configuration.'
---

# Apple Ads Repository

<a href="https://dbdiagram.io/d/[Apple-Ads]-6b17cb4d7fe2b5c71242d188" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Vue d'ensemble

Le connecteur Apple Ads Repository vous donne les annonces diffusées par Apple sur l'App Store dans l'Union européenne, telles qu'elles sont publiées dans l'[Ad Repository](https://adrepository.apple.com/) public d'Apple au titre du Digital Services Act : application et développeur mis en avant, emplacement, format, dates de première et de dernière impression, indicateurs de ciblage et créations. Utilisez-le pour suivre les annonces App Store de vos concurrents : combien de temps elles sont diffusées, où elles apparaissent et si elles ciblent une audience.

{% hint style="info" %}
Apple Ads Repository est un connecteur **Market Insights**. Vous choisissez les applications et les développeurs à suivre, et QUANTI: charge leurs annonces dans votre data warehouse chaque jour.
{% endhint %}

Aucune authentification n'est requise : l'Ad Repository est public.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Choisissez les pays

Dans le champ **Countries**, sélectionnez de 1 à 5 pays de l'Union européenne. Seules les annonces diffusées dans ces pays sont chargées.

{% hint style="info" %}
Apple accepte au maximum 5 pays par requête. Pour couvrir davantage de pays, créez un second connecteur.
{% endhint %}
{% endstep %}

{% step %}
#### Recherchez les applications et les développeurs à suivre

À l'étape **Apps and developers**, saisissez au moins 2 caractères d'un nom. La liste affiche d'abord les développeurs correspondants, puis les applications correspondantes. Ajoutez chacun de ceux que vous souhaitez suivre.

* **Suivez un développeur** pour obtenir les annonces de toutes ses applications.
* **Suivez une application** pour obtenir uniquement les annonces de cette application.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Ce nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et vos tables y seront placées.
{% endstep %}
{% endstepper %}

Pour suivre d'autres applications ou développeurs par la suite, modifiez la liste dans l'onglet **Apps and developers** du connecteur.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose un pre-built report : une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### App Store Ads

Annonces App Store des applications et développeurs que vous suivez, dans les pays de l'UE où elles ont été diffusées, issues de l'Ad Repository public d'Apple. Une ligne par annonce et par pays, avec son dernier état sur les 12 derniers mois : application et développeur promus, emplacement, format, dates de première et dernière impression, indicateurs de ciblage et créations. Apple publie avec 7 jours de décalage ; chaque exécution remplace tout pour l'application ou le développeur suivi. Suivre les annonces App Store de vos concurrents : leur durée de diffusion, leurs emplacements et leur éventuel ciblage d'audience.

Table: `ads`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `ad_id` (clé) | STRING | Identifiant Apple de l'annonce. Une même création reçoit un ad_id différent dans chaque pays. |
| `country` (clé) | STRING | Pays où l'annonce a été diffusée (ISO 3166-1 alpha-2, ex. FR). |
| `app_id` | INTEGER | Identifiant App Store de l'application promue. |
| `app_name` | STRING | Nom de l'application promue sur l'App Store. |
| `developer_id` | INTEGER | Identifiant App Store du développeur qui a publié l'application. |
| `developer_name` | STRING | Nom du développeur affiché sur l'App Store. |
| `legal_name` | STRING | Raison sociale de l'annonceur. |
| `placement` | STRING | Emplacement où l'annonce a été affichée : APPSTORE_SEARCH_RESULTS, APPSTORE_TODAY_TAB ou APPSTORE_SEARCH_TAB. |
| `format` | STRING | Format de l'annonce, par ex. Icon + Asset Ad. |
| `sub_format` | STRING | Sous-format de l'annonce, quand Apple en fournit un. |
| `first_impression_date` | DATE | Premier jour de diffusion de l'annonce dans ce pays, selon Apple. |
| `last_impression_date` | DATE | Dernier jour où l'annonce a été diffusée dans ce pays. Apple publie avec 7 jours de décalage, les jours récents se remplissent donc plus tard. Colonne de partition de la table. |
| `age_target` | BOOLEAN | True si l'annonceur a restreint l'audience par âge. |
| `gender_target` | BOOLEAN | True si l'annonceur a restreint l'audience par genre. |
| `location_target` | BOOLEAN | True si l'annonceur a restreint l'audience par localisation au sein du pays. |
| `customer_type_target` | BOOLEAN | True si l'annonceur a ciblé un type de client (nouveaux utilisateurs, utilisateurs récurrents, utilisateurs de ses autres applications). |
| `default_language_tag` | STRING | Langue par défaut de l'annonce (balise BCP 47, ex. fr-FR). |
| `default_language_display_name` | STRING | Langue par défaut de l'annonce, nom lisible (ex. French (France)). |
| `default_preview_device` | STRING | Appareil utilisé pour l'aperçu par défaut de l'annonce (ex. iphone_6_5). |
| `ad_banner` | JSON | Bannière affichée avec l'annonce : URL de l'icône de l'application et couleurs, telles que renvoyées par Apple. |
| `ad_assets` | JSON | Créations de l'annonce (images et vidéos) avec leurs URL, tailles et orientation, telles que renvoyées par Apple. |
| `app_icon_variations` | JSON | Icônes d'application alternatives utilisées par l'annonce, telles que renvoyées par Apple. |
| `ad_locale_variations` | JSON | Déclinaisons linguistiques de l'annonce, telles que renvoyées par Apple. |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne |
| **Heure de synchronisation** | 5 h 00 | - |
| **Fenêtre de rattrapage** | - | Sans objet : chaque exécution relit les 12 derniers mois |
| **Chargement de l'historique** | - | Sans objet : chaque exécution relit les 12 derniers mois |

***

## Notes

* **Couverture** : uniquement les annonces App Store diffusées dans l'Union européenne, telles qu'Apple les publie au titre du Digital Services Act. Une application qui ne fait pas de publicité dans l'UE n'apparaît pas.
* **Délai de 7 jours** : Apple publie les annonces avec un délai de 7 jours. Les derniers jours se complètent lors des exécutions suivantes.
* **12 mois** : chaque exécution couvre les 12 derniers mois, la fenêtre la plus longue proposée par Apple. Les annonces dont la dernière impression est plus ancienne quittent la table.
* **Ni impressions ni dépenses** : l'Ad Repository ne publie ni le nombre d'impressions ni les budgets. Utilisez les dates d'impression pour mesurer la durée de diffusion d'une annonce.
* **Application et développeur suivis ensemble** : si vous suivez une application et son développeur, les annonces de cette application sont chargées deux fois. Comptez avec `COUNT(DISTINCT ad_id)` ou ne suivez que l'un des deux.
* **Aucune authentification requise** : l'Apple Ad Repository est public.
