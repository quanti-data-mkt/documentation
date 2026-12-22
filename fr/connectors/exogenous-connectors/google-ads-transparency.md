---
description: 'Connectez Google Ads Transparency à QUANTI: en suivant notre guide de configuration'
---

# Google Ads Transparency

<a href="https://dbdiagram.io/d/[Google-Ad-Transparency-Center]-6afec9dc03a79fafab019113" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Vue d'ensemble

Le connecteur Google Ads Transparency vous donne les annonces diffusées via Google dans l'Espace économique européen (EEE), en Turquie et au Brésil, telles que Google les publie dans le [Google Ads Transparency Center](https://adstransparency.google.com/) : annonceur, format d'annonce, pays de diffusion, première et dernière dates de diffusion, fourchettes d'impressions et critères de sélection de l'audience. Utilisez-le pour voir quels concurrents font de la publicité sur Google, où, depuis quand et avec quel ciblage.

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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose un pre-built report : une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Creative Stats

Instantané des annonces diffusées via Google dans l'Espace économique européen, en Turquie et au Brésil (jeu de données public du Google Ads Transparency Center), réécrit chaque jour par Google. Une ligne par annonce. Suivre les annonces Google des concurrents : quels formats ils diffusent, dans quels pays, depuis quand et avec quels critères d'audience.

Table: `creative_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `advertiser_id` (clé) | STRING | Identifiant unique de l'annonceur. Colonne de clustering de la table. |
| `creative_id` (clé) | STRING | Identifiant unique de l'annonce. |
| `creative_page_url` | STRING | Lien vers la page de l'annonce dans le Centre de transparence des annonces Google Ads. |
| `ad_format_type` | STRING | Format de l'annonce : TEXT, IMAGE ou VIDEO. |
| `advertiser_disclosed_name` | STRING | Nom de l'annonceur utilisé pour les mentions de transparence. |
| `advertiser_legal_name` | STRING | Raison sociale de l'annonceur. |
| `advertiser_location` | STRING | Pays de l'annonceur (code ISO 3166-1 alpha-2, par ex. FR). |
| `advertiser_verification_status` | STRING | Indique si l'annonceur a validé son identité auprès de Google. |
| `region_stats` | JSON | Enregistrement répété dans l'entrepôt (à lire avec UNNEST) : une entrée par région de diffusion, avec region_code, first_shown, last_shown, les bornes basse et haute de times_shown et leur période, et surface_serving_stats. Régions couvertes : Espace économique européen, Turquie et Brésil. Les impressions sont comptées depuis le 1er mars 2023 : une annonce diffusée avant cette date indique le 1er mars 2023 comme first_shown. times_shown vaut NULL quand l'annonce n'a eu aucune impression sur la période. |
| `audience_selection_approach_info` | JSON | Record dans le data warehouse : comment demographic_info, geo_location, contextual_signals, customer_lists et topics_of_interest ont servi à sélectionner l'audience (CRITERIA_INCLUDED, CRITERIA_EXCLUDED, CRITERIA_INCLUDED_AND_EXCLUDED, CRITERIA_UNUSED). |
| `topic` | STRING | Thème de l'annonce. |
| `is_funded_by_google_ad_grants` | BOOLEAN | True si l'annonce est financée par un don en nature Google Ad Grants. |
| `ad_funded_by` | STRING | Payeur de l'annonce lorsqu'il diffère du nom d'annonceur déclaré. |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Couverture** : toutes les annonces (pas seulement les annonces politiques) diffusées dans l'EEE, en Turquie et au Brésil depuis le 1er mars 2023. Un annonceur qui ne fait pas de publicité dans ces régions n'apparaît pas.
* **Rafraîchissement** : QUANTI: recharge l'intégralité du jeu de données une fois par jour. Les dates de diffusion (`first_shown`, `last_shown`) vont jusqu'à la veille.
* **Les impressions sont publiées tardivement** : Google publie les fourchettes d'impressions environ 90 jours après la diffusion (`times_shown_availability_date`). Utilisez les dates de diffusion pour l'activité récente, et les impressions pour les périodes plus anciennes.
* **Pas d'historique** : la table est remplacée à chaque chargement et reflète l'état actuel côté Google.
* **Région `EEA`** : l'entrée `EEA` agrège l'ensemble de la zone. Excluez-la lorsque vous faites une somme par pays, sinon vous compterez les impressions deux fois.
* **Les dates sont du texte** : les champs de date sont des `STRING` au format `YYYY-MM-DD`, comme dans le jeu de données de Google. Convertissez-les avec `DATE()` avant de les comparer.
* **Territoires d'outre-mer** : les territoires français d'outre-mer (RE, GP, MQ, GF, YT, MF) ont leur propre code de région.
* **Aucune authentification requise** : le jeu de données du Google Ads Transparency Center est public.
