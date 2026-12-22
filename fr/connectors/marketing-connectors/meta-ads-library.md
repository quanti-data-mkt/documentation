---
description: 'Connectez Meta Ads Library à QUANTI: en suivant notre guide de configuration.'
---

# Meta Ads Library

{% hint style="info" %}
Suivez les annonces Facebook et Instagram archivées, les vôtres ou celles de vos concurrents, depuis la Meta Ad Library : créations, périodes de diffusion et, lorsqu'elles sont disponibles, fourchettes de dépenses et de couverture.
{% endhint %}

***

## Prérequis

* L'**identifiant** de chaque Page Facebook à suivre (numérique, par exemple `109061981944231`). Vous le trouverez dans l'URL de la Meta Ad Library, après `view_all_page_id=` (voir « Où trouver l'identifiant d'une Page Facebook » ci-dessous).

***

## Authentification

Aucune authentification n'est requise : vous saisissez uniquement les identifiants des Pages Facebook à suivre.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez vos Pages Facebook**

Saisissez le ou les identifiants des Pages Facebook à suivre, les vôtres ou celles d'un concurrent. Les identifiants de Page sont numériques.

Ouvrez la Meta Ad Library (https://www.facebook.com/ads/library), recherchez la marque et cliquez sur sa Page dans les suggestions : l'identifiant de la Page est le nombre qui suit `view_all_page_id=` dans l'URL.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à activer.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez un nom au connecteur, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    ads_archive {
        STRING id PK
        STRING page_id
        DATETIME ad_delivery_start_time
        FLOAT spend_lower_bound
        INTEGER impressions_lower_bound
    }
```

***

## Rapports disponibles

### Ads Archive

Une ligne par annonce et par jour de diffusion : les annonces que la Page sélectionnée a diffusées chaque jour de la fenêtre de synchronisation, avec les métadonnées des créations, les fourchettes de dépenses et d'impressions pour les annonces politiques ou d'intérêt général, et la couverture dans l'UE pour les annonces diffusées dans l'UE.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant Ad Library de l'annonce. Une annonce apparaît une fois par jour de diffusion |
| `page_id` | STRING | Identifiant de la Page Facebook qui a diffusé l'annonce |
| `page_name` | STRING | Nom de la Page Facebook qui a diffusé l'annonce |
| `ad_creation_time` | DATETIME | Horodatage UTC de la création de l'annonce |
| `ad_delivery_start_time` | DATETIME | Date et heure de début de diffusion prévues de l'annonce (UTC) |
| `ad_delivery_stop_time` | DATETIME | Date et heure de fin de diffusion prévues de l'annonce (UTC). Null tant que l'annonce est active |
| `ad_creative_bodies` | STRING | Texte affiché dans chaque variante unique de carte de l'annonce (tableau JSON, sérialisé en chaîne) |
| `ad_creative_link_titles` | STRING | Titres des liens dans la zone d'appel à l'action (tableau JSON, sérialisé en chaîne) |
| `ad_creative_link_descriptions` | STRING | Descriptions des liens dans la zone d'appel à l'action (tableau JSON, sérialisé en chaîne) |
| `ad_creative_link_captions` | STRING | Légendes d'appel à l'action de chaque carte de l'annonce (tableau JSON, sérialisé en chaîne) |
| `ad_snapshot_url` | STRING | URL de l'aperçu complet de l'annonce archivée (médias inclus) |
| `publisher_platforms` | STRING | Plateformes Meta sur lesquelles l'annonce est apparue (FACEBOOK, INSTAGRAM, AUDIENCE_NETWORK, MESSENGER, THREADS) : tableau JSON, sérialisé en chaîne |
| `languages` | STRING | Langues de l'annonce, codes ISO 639-1 (tableau JSON, sérialisé en chaîne) |
| `currency` | STRING | Code ISO de la devise des dépenses, lorsqu'il est disponible |
| `bylines` | STRING | Mention de la source de financement déclarée pour les annonces politiques ou d'intérêt général |

#### Fourchettes de dépenses et de couverture

{% hint style="warning" %}
Ces fourchettes sont des valeurs cumulées depuis l'origine, répétées sur chaque jour de diffusion. Ne les additionnez pas d'un jour à l'autre : conservez une seule ligne par `id` (par exemple celle du dernier `_quanti_date`).
{% endhint %}

| Colonne | Type | Description |
|---|---|---|
| `spend_lower_bound` | FLOAT | Borne inférieure de la fourchette de dépenses estimée. Renseignée uniquement pour les POLITICAL_AND_ISSUE_ADS ou les annonces touchant l'UE (DSA), null sinon |
| `spend_upper_bound` | FLOAT | Borne supérieure de la fourchette de dépenses estimée. Renseignée uniquement pour les POLITICAL_AND_ISSUE_ADS ou les annonces touchant l'UE (DSA), null sinon |
| `impressions_lower_bound` | INTEGER | Borne inférieure de la fourchette d'impressions estimée. Renseignée uniquement pour les POLITICAL_AND_ISSUE_ADS ou les annonces touchant l'UE (DSA), null sinon |
| `impressions_upper_bound` | INTEGER | Borne supérieure de la fourchette d'impressions estimée. Renseignée uniquement pour les POLITICAL_AND_ISSUE_ADS ou les annonces touchant l'UE (DSA), null sinon |
| `estimated_audience_size_lower_bound` | INTEGER | Borne inférieure du nombre estimé de comptes répondant aux critères de ciblage. Renseignée uniquement pour les POLITICAL_AND_ISSUE_ADS ou les annonces touchant l'UE (DSA), null sinon |
| `estimated_audience_size_upper_bound` | INTEGER | Borne supérieure du nombre estimé de comptes répondant aux critères de ciblage. Renseignée uniquement pour les POLITICAL_AND_ISSUE_ADS ou les annonces touchant l'UE (DSA), null sinon |
| `eu_total_reach` | INTEGER | Couverture estimée cumulée sur l'ensemble des zones de l'UE. Renseignée uniquement pour les annonces touchant l'UE |
| `br_total_reach` | INTEGER | Couverture estimée des annonces politiques au Brésil. Renseignée uniquement pour les POLITICAL_AND_ISSUE_ADS touchant le Brésil |

***

## Requêtes personnalisées

En plus du rapport Ads Archive, vous pouvez créer des requêtes personnalisées sur l'Ad Library avec les paramètres ci-dessous.

| Paramètre | Obligatoire | Par défaut | Description |
|---|---|---|---|
| `fields` | ✅ | - | Champs de l'Ad Library à récupérer (par exemple `id`, `page_name`, `ad_creative_bodies`, `spend`, `impressions`) |
| `ad_type` | - | `ALL` | Catégorie d'annonce : `ALL`, `EMPLOYMENT_ADS`, `FINANCIAL_PRODUCTS_AND_SERVICES_ADS`, `HOUSING_ADS` ou `POLITICAL_AND_ISSUE_ADS`. Les dépenses et les impressions ne sont renvoyées que pour `POLITICAL_AND_ISSUE_ADS` |
| `ad_active_status` | - | `ALL` | Statut de diffusion : `ACTIVE`, `INACTIVE` ou `ALL` |
| `ad_reached_countries` | - | Pays de l'UE + `GB` | Codes pays ISO que l'annonce doit avoir touchés. Utilisez les codes des pays de l'UE, et non `ALL`, pour faire remonter les annonces commerciales |
| `publisher_platforms` | - | - | Restreint à certaines plateformes : `FACEBOOK`, `INSTAGRAM`, `AUDIENCE_NETWORK`, `MESSENGER`, `THREADS` |

***

## Planification

| Paramètre | Par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 6 h 00 | - |
| **Fenêtre de rattrapage** | 3 jours | 3, 7, 14, 30 jours |
| **Chargement de l'historique** | Jusqu'à 5 ans | 3, 6, 12, 24 mois ou dates personnalisées |

***

## Notes

* La table contient une ligne par annonce et par jour de diffusion : une annonce diffusée pendant 10 jours a 10 lignes.
* Les fourchettes de dépenses, d'impressions et de taille d'audience ne sont renseignées que pour les **annonces politiques ou d'intérêt général**. `eu_total_reach` n'est renseigné que pour les annonces diffusées dans l'UE.
* Une annonce commerciale (non politique) qui n'a jamais touché l'UE ne figure pas du tout dans l'archive de l'Ad Library.
* Les colonnes de type liste (`ad_creative_*`, `publisher_platforms`, `languages`) contiennent un tableau JSON sérialisé en chaîne.
* `ad_delivery_stop_time` est vide tant que l'annonce est active.

### ad_accounts : où trouver l'identifiant d'une Page Facebook

L'identifiant numérique de la Page Facebook dont vous souhaitez suivre les annonces, la vôtre ou celle d'un concurrent.

**Où le trouver**

Ouvrez la Meta Ad Library (https://www.facebook.com/ads/library), choisissez un pays et la catégorie "All ads", puis saisissez le nom de la marque et cliquez sur sa Page dans les suggestions (et non sur "Search"). L'URL se termine alors par view_all_page_id=1565057520410527 : ce nombre est l'identifiant de la Page.

**Pourquoi c'est important**

Un nombre qui n'est pas un identifiant de Page est rejeté par Meta avec le message "Invalid Page ID", et la Page ne peut pas être ajoutée. Copiez le nombre depuis view_all_page_id dans l'URL de l'Ad Library plutôt que depuis un autre lien Facebook.
