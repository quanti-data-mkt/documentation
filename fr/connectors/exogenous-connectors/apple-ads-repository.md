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

## Pre-built reports

**ads** : une ligne par annonce et par pays, qui contient son dernier état sur les 12 derniers mois. Chaque exécution relit toutes les annonces de chaque application ou développeur suivi et remplace ses lignes.

| Colonne | Type | Description |
|---|---|---|
| `ad_id` | STRING | Identifiant Apple de l'annonce. Une même création reçoit un `ad_id` différent dans chaque pays. |
| `country` | STRING | Pays où l'annonce a été diffusée (code ISO 3166-1 alpha-2, par exemple `FR`). |
| `app_id` | INTEGER | Identifiant App Store de l'application mise en avant. |
| `app_name` | STRING | Nom de l'application mise en avant sur l'App Store. |
| `developer_id` | INTEGER | Identifiant App Store du développeur qui a publié l'application. |
| `developer_name` | STRING | Nom du développeur affiché sur l'App Store. |
| `legal_name` | STRING | Dénomination légale de l'annonceur. |
| `placement` | STRING | Emplacement où l'annonce a été affichée : `APPSTORE_SEARCH_RESULTS`, `APPSTORE_TODAY_TAB` ou `APPSTORE_SEARCH_TAB`. |
| `format` | STRING | Format de l'annonce, par exemple Icon + Asset Ad. |
| `sub_format` | STRING | Sous-format de l'annonce lorsque Apple en fournit un. |
| `first_impression_date` | DATE | Premier jour où l'annonce a été affichée dans ce pays. |
| `last_impression_date` | DATE | Dernier jour où l'annonce a été affichée dans ce pays. Colonne de partition de la table. |
| `age_target` | BOOLEAN | True si l'annonceur a restreint l'audience par âge. |
| `gender_target` | BOOLEAN | True si l'annonceur a restreint l'audience par genre. |
| `location_target` | BOOLEAN | True si l'annonceur a restreint l'audience par zone géographique à l'intérieur du pays. |
| `customer_type_target` | BOOLEAN | True si l'annonceur a ciblé un type de client (nouveaux utilisateurs, utilisateurs connus, utilisateurs de ses autres applications). |
| `default_language_tag` | STRING | Langue par défaut de l'annonce (balise BCP 47, par exemple `fr-FR`). |
| `default_language_display_name` | STRING | Langue par défaut de l'annonce, nom lisible (par exemple French (France)). |
| `default_preview_device` | STRING | Appareil utilisé pour l'aperçu par défaut de l'annonce (par exemple `iphone_6_5`). |
| `ad_banner` | JSON | Bannière affichée avec l'annonce : URL de l'icône de l'application et couleurs, telles que renvoyées par Apple. |
| `ad_assets` | JSON | Créations de l'annonce (images et vidéos) avec leurs URL, leurs dimensions et leur orientation, telles que renvoyées par Apple. |
| `app_icon_variations` | JSON | Icônes d'application alternatives utilisées par l'annonce, telles que renvoyées par Apple. |
| `ad_locale_variations` | JSON | Variantes linguistiques de l'annonce, telles que renvoyées par Apple. |

```mermaid
erDiagram
    ads {
        STRING  ad_id PK
        STRING  country PK
        INTEGER app_id
        STRING  app_name
        INTEGER developer_id
        STRING  developer_name
        STRING  legal_name
        STRING  placement
        STRING  format
        STRING  sub_format
        DATE    first_impression_date
        DATE    last_impression_date "partition"
        BOOLEAN age_target
        BOOLEAN gender_target
        BOOLEAN location_target
        BOOLEAN customer_type_target
        STRING  default_language_tag
        STRING  default_language_display_name
        STRING  default_preview_device
        JSON    ad_banner
        JSON    ad_assets
        JSON    app_icon_variations
        JSON    ad_locale_variations
    }
```

### Exemple : annonces diffusées au cours des 30 derniers jours, par application et par emplacement

```sql
SELECT
  app_name,
  placement,
  COUNT(DISTINCT ad_id) AS ads
FROM `your_dataset.ads`
WHERE last_impression_date >= DATE_SUB(CURRENT_DATE(), INTERVAL 30 DAY)
GROUP BY 1, 2
ORDER BY ads DESC
```

***

<a href="https://dbdiagram.io/d/[Apple-Ads]-6b17cb4d7fe2b5c71242d188" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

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
