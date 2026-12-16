---
description: 'Connectez Apple Search Ads à QUANTI: en suivant notre guide de configuration.'
---

# Apple Search Ads

{% hint style="info" %}
Synchronisez dans votre data warehouse vos performances Apple Search Ads (campagnes, groupes d'annonces et mots-clés).
{% endhint %}

***

## Prérequis

* Un utilisateur Apple Ads doté d'un rôle API, invité par un administrateur du compte.
* Une clé publique importée dans **Apple Ads > Account Settings > API**, et la clé privée correspondante (`.p8`).
* Votre **Organization ID**.

***

## Authentification

Le connecteur utilise des **identifiants client OAuth 2.0** signés avec votre clé privée. Importez une clé publique dans **Apple Ads > Account Settings > API** pour obtenir vos **Client ID**, **Team ID** et **Key ID**, puis saisissez-les avec votre **Organization ID** et votre **Private Key (.p8)**. Vous générez vous-même la clé privée (par exemple avec OpenSSL) et n'importez que la clé publique.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez vos identifiants**

Renseignez **Client ID**, **Team ID**, **Key ID**, **Organization ID** et collez le contenu de votre **Private Key (.p8)**.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Sélectionnez les rapports à synchroniser.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    campaign_reports {
        INTEGER campaign_id PK
        STRING campaign_name
        INTEGER impressions
        FLOAT local_spend
    }
    adgroup_reports {
        INTEGER adgroup_id PK
        INTEGER campaign_id
        INTEGER taps
        FLOAT local_spend
    }
    keyword_reports {
        INTEGER keyword_id PK
        INTEGER adgroup_id
        INTEGER campaign_id
        INTEGER installs
        FLOAT local_spend
    }
    campaign_reports ||--o{ adgroup_reports : "contains"
    adgroup_reports ||--o{ keyword_reports : "contains"
```

***

## Rapports disponibles

### Campaign Reports

Performances quotidiennes, une ligne par campagne et par jour.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` | INTEGER | Identifiant unique de la campagne (clé primaire) |
| `campaign_name` | STRING | Nom de la campagne |
| `status` | STRING | Statut de diffusion de la campagne (ENABLED, PAUSED, DELETED) |
| `adam_id` | INTEGER | Identifiant de l'application App Store liée à la campagne |
| `currency` | STRING | Code de la devise des métriques de dépense et de coût (par exemple USD) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions de l'annonce |
| `taps` | INTEGER | Nombre de touchers sur l'annonce |
| `installs` | INTEGER | Nombre total d'installations de l'application |
| `new_downloads` | INTEGER | Nombre de premiers téléchargements de l'application |
| `redownloads` | INTEGER | Nombre de retéléchargements de l'application |
| `lat_on_installs` | INTEGER | Installations provenant d'utilisateurs ayant activé Limit Ad Tracking (LAT) |
| `lat_off_installs` | INTEGER | Installations provenant d'utilisateurs ayant désactivé Limit Ad Tracking (LAT) |
| `ttr` | FLOAT | Taux de toucher (touchers divisés par les impressions) |
| `conversion_rate` | FLOAT | Taux de conversion (installations divisées par les touchers) |
| `local_spend` | FLOAT | Dépense totale dans la devise locale du compte |
| `avg_cpa` | FLOAT | Coût moyen par acquisition dans la devise du compte |
| `avg_cpt` | FLOAT | Coût moyen par toucher dans la devise du compte |
| `avg_cpm` | FLOAT | Coût moyen pour mille impressions dans la devise du compte |

### Ad Group Reports

Performances quotidiennes, une ligne par groupe d'annonces et par jour.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `adgroup_id` | INTEGER | Identifiant unique du groupe d'annonces (clé primaire) |
| `adgroup_name` | STRING | Nom du groupe d'annonces |
| `campaign_id` | INTEGER | Identifiant unique de la campagne parente |
| `status` | STRING | Statut de diffusion du groupe d'annonces (ENABLED, PAUSED, DELETED) |
| `pricing_model` | STRING | Modèle de tarification des enchères du groupe d'annonces (CPC ou CPT) |
| `default_bid_amount` | FLOAT | Montant de l'enchère par défaut du groupe d'annonces dans la devise du compte |
| `currency` | STRING | Code de la devise des métriques de dépense et de coût (par exemple USD) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions de l'annonce |
| `taps` | INTEGER | Nombre de touchers sur l'annonce |
| `installs` | INTEGER | Nombre total d'installations de l'application |
| `new_downloads` | INTEGER | Nombre de premiers téléchargements de l'application |
| `redownloads` | INTEGER | Nombre de retéléchargements de l'application |
| `ttr` | FLOAT | Taux de toucher (touchers divisés par les impressions) |
| `conversion_rate` | FLOAT | Taux de conversion (installations divisées par les touchers) |
| `local_spend` | FLOAT | Dépense totale dans la devise locale du compte |
| `avg_cpa` | FLOAT | Coût moyen par acquisition dans la devise du compte |
| `avg_cpt` | FLOAT | Coût moyen par toucher dans la devise du compte |
| `avg_cpm` | FLOAT | Coût moyen pour mille impressions dans la devise du compte |

### Keyword Reports

Performances quotidiennes, une ligne par mot-clé et par jour.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `keyword_id` | INTEGER | Identifiant unique du mot-clé (clé primaire) |
| `keyword` | STRING | Texte du mot-clé utilisé pour le ciblage |
| `match_type` | STRING | Type de correspondance du mot-clé (BROAD ou EXACT) |
| `status` | STRING | Statut de diffusion du mot-clé (ACTIVE, PAUSED, DELETED) |
| `adgroup_id` | INTEGER | Identifiant unique du groupe d'annonces parent |
| `campaign_id` | INTEGER | Identifiant unique de la campagne parente |
| `bid_amount` | FLOAT | Montant de l'enchère du mot-clé dans la devise du compte |
| `currency` | STRING | Code de la devise des métriques de dépense et de coût (par exemple USD) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions de l'annonce pour ce mot-clé |
| `taps` | INTEGER | Nombre de touchers sur l'annonce pour ce mot-clé |
| `installs` | INTEGER | Nombre total d'installations de l'application attribuées à ce mot-clé |
| `new_downloads` | INTEGER | Nombre de premiers téléchargements de l'application attribués à ce mot-clé |
| `redownloads` | INTEGER | Nombre de retéléchargements de l'application attribués à ce mot-clé |
| `ttr` | FLOAT | Taux de toucher pour ce mot-clé |
| `conversion_rate` | FLOAT | Taux de conversion pour ce mot-clé |
| `local_spend` | FLOAT | Dépense totale pour ce mot-clé dans la devise locale du compte |
| `avg_cpa` | FLOAT | Coût moyen par acquisition pour ce mot-clé dans la devise du compte |
| `avg_cpt` | FLOAT | Coût moyen par toucher pour ce mot-clé dans la devise du compte |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 4 h 00 | - |
| **Fenêtre de rattrapage** | 3 jours | 1, 3, 7 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3 mois, 6 mois, 12 mois ou dates personnalisées |

***

## Remarques

* Les métriques de dépense et de coût sont exprimées dans la devise du compte, indiquée dans la colonne `currency`.
* Les rapports quotidiens n'ont pas de colonne de date propre : le jour du rapport est stocké dans la colonne `_quanti_date`, que QUANTI: ajoute.
