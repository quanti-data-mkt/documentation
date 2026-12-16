---
description: 'Connectez Google Ads Transparency à QUANTI: en suivant notre guide de configuration'
---

# Google Ads Transparency

<a href="https://dbdiagram.io/d/[Google-Ad-Transparency-Center]-6afec9dc03a79fafab019113" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Vue d'ensemble

Le connecteur Google Ads Transparency vous donne les annonces diffusées via Google dans l'Espace économique européen (EEE) et en Turquie, telles que Google les publie dans le [Google Ads Transparency Center](https://adstransparency.google.com/) : annonceur, format d'annonce, pays de diffusion, première et dernière dates de diffusion, fourchettes d'impressions et critères de sélection de l'audience. Utilisez-le pour voir quels concurrents font de la publicité sur Google, où, depuis quand et avec quel ciblage.

{% hint style="info" %}
Google Ads Transparency est un connecteur **Market Insights** : QUANTI: charge le jeu de données public de Google une fois par jour pour tous les clients, et votre projet le lit à travers des vues limitées aux annonceurs que vous suivez. Rien ne s'exécute dans votre projet et aucune donnée n'y est copiée.
{% endhint %}

Aucune authentification n'est requise.

***

## En quoi un insight partagé diffère d'un connecteur classique

| | Connecteur classique | Google Ads Transparency (insight partagé) |
|---|---|---|
| **Qui charge les données** | Votre connecteur, dans votre projet | QUANTI:, une fois par jour pour tous les clients |
| **Ce qui arrive dans votre dataset** | Des tables | Des vues sur les données partagées par QUANTI: |
| **Planification** | Vous choisissez la fréquence, l'heure et la fenêtre de rattrapage (lookback window) | Rien à planifier : QUANTI: rafraîchit le dataset partagé une fois par jour |
| **Vos choix** | Comptes, rapports | Votre périmètre : les annonceurs que vous suivez et les rapports |
| **Page du connecteur** | Onglet Logs avec chaque exécution | Onglet **Share** : dataset partagé, vos vues, région, dernière mise à jour par QUANTI: |
| **Data warehouse** | BigQuery, Snowflake… | BigQuery uniquement pour l'instant |

{% hint style="warning" %}
L'insight doit être disponible dans la région de votre projet BigQuery. Si ce n'est pas le cas, la configuration s'arrête avec le message "This insight is not available yet in the region of your project" : contactez-nous pour l'ouvrir.
{% endhint %}

***

## Instructions de configuration

La page de configuration s'ouvre sur une bannière **Shared by Quanti** : vous n'avez qu'à choisir votre périmètre.

{% stepper %}
{% step %}
#### Saisissez les annonceurs à suivre

À l'étape **Advertisers**, saisissez l'identifiant de chaque annonceur que vous souhaitez suivre. Pour le trouver, recherchez l'annonceur sur [adstransparency.google.com](https://adstransparency.google.com/) et copiez l'identifiant depuis l'URL de la page : `adstransparency.google.com/advertiser/AR06997959995430010881` → `AR06997959995430010881`.

Un identifiant commence toujours par `AR`, suivi de 20 chiffres.

{% hint style="info" %}
Une marque peut faire de la publicité sous plusieurs identifiants d'annonceur (un par entité juridique ou par compte d'agence). Ajoutez chaque identifiant que vous souhaitez suivre.
{% endhint %}
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Parcourez les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Le nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et vos vues y seront placées.
{% endstep %}
{% endstepper %}

Une fois le connecteur créé, ouvrez son onglet **Share** pour voir le dataset partagé, vos vues et la date de la dernière mise à jour par QUANTI:. Pour suivre d'autres annonceurs par la suite, modifiez la liste dans l'onglet **Advertisers** : vos vues suivent.

***

## Pre-built reports

**creative\_stats** : une ligne par annonce, avec une entrée par pays de diffusion dans `region_stats`. La table est un instantané : Google réécrit l'intégralité de son jeu de données chaque jour, et QUANTI: remplace la table à chaque chargement. Votre vue n'affiche que les annonces des annonceurs que vous suivez.

| Colonne | Type | Description |
|---|---|---|
| `advertiser_id` | STRING | Identifiant unique de l'annonceur (`AR…`). |
| `creative_id` | STRING | Identifiant unique de l'annonce. |
| `creative_page_url` | STRING | Lien vers la page de l'annonce dans le Google Ads Transparency Center. L'annonce elle-même (texte, image, vidéo) n'est visible que là. |
| `ad_format_type` | STRING | Format de l'annonce (texte, image, vidéo). |
| `advertiser_disclosed_name` | STRING | Nom de l'annonceur utilisé pour les mentions de transparence. |
| `advertiser_legal_name` | STRING | Dénomination légale de l'annonceur. |
| `advertiser_location` | STRING | Pays de l'annonceur (code ISO 3166-1 alpha-2, par exemple `FR`). |
| `advertiser_verification_status` | STRING | Indique si l'annonceur a fait vérifier son identité par Google. |
| `region_stats` | RECORD (repeated) | Une entrée par région de diffusion. Voir ci-dessous. |
| `audience_selection_approach_info` | RECORD | Manière dont l'audience a été sélectionnée. Voir ci-dessous. |
| `topic` | STRING | Thématique de l'annonce. |
| `is_funded_by_google_ad_grants` | BOOLEAN | True si l'annonce est financée par un don en nature Google Ad Grants. |
| `ad_funded_by` | STRING | Payeur de l'annonce lorsqu'il diffère du nom déclaré de l'annonceur. |

**region\_stats** (une entrée par région, à lire avec `UNNEST`) :

| Champ | Type | Description |
|---|---|---|
| `region_code` | STRING | Pays de diffusion (code ISO 3166-1 alpha-2, par exemple `FR`), ou `EEA` pour l'ensemble de l'Espace économique européen. |
| `first_shown` | STRING | Premier jour de diffusion de l'annonce dans la région (`YYYY-MM-DD`). |
| `last_shown` | STRING | Dernier jour de diffusion de l'annonce dans la région (`YYYY-MM-DD`). |
| `times_shown_lower_bound` | INTEGER | Borne inférieure du nombre d'impressions dans la région. |
| `times_shown_upper_bound` | INTEGER | Borne supérieure du nombre d'impressions dans la région. |
| `times_shown_start_date` | STRING | Début de la période couverte par la fourchette d'impressions. |
| `times_shown_end_date` | STRING | Fin de la période couverte par la fourchette d'impressions. |
| `times_shown_availability_date` | STRING | Date à partir de laquelle la fourchette d'impressions est publiée. |
| `surface_serving_stats.surface_serving_stats` | RECORD (repeated) | Fourchettes d'impressions par surface Google : `surface`, `times_shown_lower_bound`, `times_shown_upper_bound`, `times_shown_availability_date`. |

**audience\_selection\_approach\_info** : pour chaque critère (`demographic_info`, `geo_location`, `contextual_signals`, `customer_lists`, `topics_of_interest`), l'une des valeurs `CRITERIA_INCLUDED`, `CRITERIA_EXCLUDED`, `CRITERIA_INCLUDED_AND_EXCLUDED` ou `CRITERIA_UNUSED`.

```mermaid
erDiagram
    creative_stats {
        STRING  advertiser_id PK
        STRING  creative_id PK
        STRING  creative_page_url
        STRING  ad_format_type
        STRING  advertiser_disclosed_name
        STRING  advertiser_legal_name
        STRING  advertiser_location
        STRING  advertiser_verification_status
        RECORD  region_stats "repeated, one entry per region"
        RECORD  audience_selection_approach_info
        STRING  topic
        BOOLEAN is_funded_by_google_ad_grants
        STRING  ad_funded_by
    }
```

### Exemple : annonces actives par annonceur et par pays

```sql
SELECT
  advertiser_disclosed_name,
  r.region_code,
  COUNT(DISTINCT creative_id) AS active_ads
FROM `your_dataset.creative_stats`,
  UNNEST(region_stats) AS r
WHERE r.region_code != 'EEA'
  AND DATE(r.last_shown) >= DATE_SUB(CURRENT_DATE(), INTERVAL 7 DAY)
GROUP BY 1, 2
ORDER BY active_ads DESC
```

***

<a href="https://dbdiagram.io/d/[Google-Ad-Transparency-Center]-6afec9dc03a79fafab019113" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Couverture** : toutes les annonces (pas seulement les annonces politiques) diffusées dans l'EEE et en Turquie depuis mars 2023. Un annonceur qui ne fait pas de publicité en Europe n'apparaît pas.
* **Rafraîchissement** : QUANTI: recharge l'intégralité du jeu de données une fois par jour. Les dates de diffusion (`first_shown`, `last_shown`) vont jusqu'à la veille.
* **Les impressions sont publiées tardivement** : Google publie les fourchettes d'impressions environ 90 jours après la diffusion (`times_shown_availability_date`). Utilisez les dates de diffusion pour l'activité récente, et les impressions pour les périodes plus anciennes.
* **Pas d'historique** : la table est remplacée à chaque chargement et reflète l'état actuel côté Google.
* **Région `EEA`** : l'entrée `EEA` agrège l'ensemble de la zone. Excluez-la lorsque vous faites une somme par pays, sinon vous compterez les impressions deux fois.
* **Les dates sont du texte** : les champs de date sont des `STRING` au format `YYYY-MM-DD`, comme dans le jeu de données de Google. Convertissez-les avec `DATE()` avant de les comparer.
* **Territoires d'outre-mer** : les territoires français d'outre-mer (RE, GP, MQ, GF, YT, MF) ont leur propre code de région.
* **Aucune authentification requise** : le jeu de données du Google Ads Transparency Center est public.
