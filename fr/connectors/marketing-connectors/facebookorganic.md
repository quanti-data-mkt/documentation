---
description: 'Connectez Facebook Organic à QUANTI: en suivant notre guide de configuration.'
---

# Facebook Organic

<a href="https://dbdiagram.io/e/6943dbc1e4bb1dd3a98c5af8/6944301ee4bb1dd3a9961b6b" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## Prérequis

Avant de connecter Facebook Organic à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Accès à la Page Facebook** : un accès Administrateur ou Éditeur à la ou aux Pages Facebook que vous souhaitez connecter
* **Compte Facebook Business** : un compte Facebook Business lié à votre ou vos Pages
* **Page Facebook active** : votre Page doit avoir publié du contenu pour que les statistiques puissent être récupérées

***

## Instructions de configuration

{% stepper %}
{% step %}
### Autorisez la connexion à Facebook

* Cliquez sur **Connect to Facebook**
* Vous êtes redirigé vers la page d'autorisation de Facebook
* Connectez-vous avec les identifiants de votre compte Facebook
* Vérifiez et acceptez les autorisations demandées :
* Cliquez sur **Continue** pour accorder l'accès
{% endstep %}

{% step %}
### **Informations du connecteur**

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'identifiant du dataset BigQuery dans lequel les tables seront créées
  * Le dataset sera créé automatiquement s'il n'existe pas
* Cliquez sur **Next**
{% endstep %}

{% step %}
### Sélectionnez la ou les Pages Facebook

* Après l'autorisation, la liste de vos Pages Facebook s'affiche
* Sélectionnez la ou les Pages que vous souhaitez connecter à QUANTI:
* Vous pouvez sélectionner plusieurs Pages pour suivre le contenu organique de différentes sources
* Cliquez sur **Next**
{% endstep %}

{% step %}
### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour plus de détails)
* Toutes les tables sont sélectionnées par défaut, vous pouvez désélectionner celles dont vous n'avez pas besoin
* Recommandation : conservez toutes les tables activées pour un suivi complet de la performance organique
* Cliquez sur **Next**
{% endstep %}

{% step %}
### **Terminez la configuration**

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window), puis cliquez sur Save
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activez la synchronisation automatique pour des synchronisations récurrentes selon vos paramètres, en cliquant sur le bouton à bascule
  * Lancez une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancez immédiatement une synchronisation manuelle en cliquant sur le bouton Sync now
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 6 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Lifetime page info

Informations de base sur les Pages Facebook.

Table: `lifetime_page_info`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `page_id` (clé) | STRING | ID représentant une Page Facebook. |
| `page_name` (clé) | STRING | Nom de la Page. |
| `category` (clé) | STRING | Catégorie de la Page, par exemple Product/Service ou Computers/Technology. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `fan_count` (clé) | INTEGER | Nombre d'utilisateurs qui aiment la Page. |
| `followers_count` (clé) | INTEGER | Nombre d'abonnés de la Page. |

</details>

### Lifetime Post Insights

Métriques d'engagement cumulées des publications individuelles (compatible API v24.0).

Table: `lifetime_post_insights`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `post_id` (clé) | STRING | ID de la publication de la Page. |
| `reactions_like` (clé) | INTEGER | Nombre de réactions « j'aime » (like) sur la publication, extrait de post_reactions_by_type_total. |
| `reactions_love` (clé) | INTEGER | Nombre de réactions « j'adore » (love) sur la publication, extrait de post_reactions_by_type_total. |
| `reactions_wow` (clé) | INTEGER | Nombre de réactions « wouah » (wow) sur la publication, extrait de post_reactions_by_type_total. |
| `reactions_haha` (clé) | INTEGER | Nombre de réactions « haha » sur la publication, extrait de post_reactions_by_type_total. |
| `reactions_sorry` (clé) | INTEGER | Nombre de réactions « triste » (sorry) sur la publication, extrait de post_reactions_by_type_total. |
| `reactions_anger` (clé) | INTEGER | Nombre de réactions « grrr » (anger) sur la publication, extrait de post_reactions_by_type_total. |
| `activity_like` (clé) | INTEGER | Nombre de stories « j'aime » (like) créées à propos de la publication, extrait de post_activity_by_action_type. |
| `activity_share` (clé) | INTEGER | Nombre de stories « partage » (share) créées à propos de la publication, extrait de post_activity_by_action_type. |
| `activity_comment` (clé) | INTEGER | Nombre de stories « commentaire » (comment) créées à propos de la publication, extrait de post_activity_by_action_type. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `post_total_media_view_unique` (clé) | INTEGER | Nombre total de spectateurs uniques des médias de la publication (lifetime). |
| `post_clicks` (clé) | INTEGER | Nombre de fois où des personnes ont cliqué n'importe où sur la publication sans générer de story (lifetime). |
| `post_reactions` (clé) | STRING | Total des réactions à la publication, ventilées par type de réaction (post_reactions_by_type_total, lifetime). |
| `post_activity_by_action` (clé) | STRING | Nombre de stories créées à propos de la publication de la Page, regroupées par type d'action (post_activity_by_action_type, lifetime). |

</details>

### Lifetime video insights

Métriques de performance cumulées des publications vidéo (cumul, pas quotidien).

Table: `lifetime_video_insights`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `video_id` (clé) | STRING | ID de la vidéo de la Page. |
| `likes_by_reaction_type` (clé) | STRING | Métrique Reels : nombre de j'aime sur un reel (post_video_likes_by_reaction_type, sur toute la durée de vie). |
| `social_actions` (clé) | STRING | Métrique Reels combinant le nombre de commentaires sur un reel et le nombre de partages (post_video_social_actions, sur toute la durée de vie). |
| `video_reactions_like` (clé) | INTEGER | Nombre de réactions « j'aime » (like) sur la vidéo, extrait de post_video_likes_by_reaction_type. |
| `video_reactions_love` (clé) | INTEGER | Nombre de réactions « j'adore » (love) sur la vidéo, extrait de post_video_likes_by_reaction_type. |
| `video_reactions_wow` (clé) | INTEGER | Nombre de réactions « wouah » (wow) sur la vidéo, extrait de post_video_likes_by_reaction_type. |
| `video_reactions_haha` (clé) | INTEGER | Nombre de réactions « haha » sur la vidéo, extrait de post_video_likes_by_reaction_type. |
| `video_reactions_sorry` (clé) | INTEGER | Nombre de réactions « triste » (sorry) sur la vidéo, extrait de post_video_likes_by_reaction_type. |
| `video_reactions_anger` (clé) | INTEGER | Nombre de réactions « grrr » (anger) sur la vidéo, extrait de post_video_likes_by_reaction_type. |
| `video_actions_like` (clé) | INTEGER | Nombre d'actions sociales « j'aime » (like) sur la vidéo, extrait de post_video_social_actions. |
| `video_actions_share` (clé) | INTEGER | Nombre d'actions sociales « partage » (share) sur la vidéo, extrait de post_video_social_actions. |
| `video_actions_comment` (clé) | INTEGER | Nombre d'actions sociales « commentaire » (comment) sur la vidéo, extrait de post_video_social_actions. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_plays` (clé) | INTEGER | Nombre de fois où le reel commence à être lu après qu'une impression a été comptée (fb_reels_total_plays, lifetime). Les relectures au cours de la même session sont incluses. |
| `impressions_unique` (clé) | INTEGER | Nombre de personnes distinctes ayant vu le reel au moins une fois (post_impressions_unique, lifetime). Ce chiffre est estimé. |
| `avg_time_watched_ms` (clé) | INTEGER | Temps de visionnage moyen de la vidéo en millisecondes (post_video_avg_time_watched). |
| `total_view_time_ms` (clé) | INTEGER | Durée totale de visionnage de la vidéo en millisecondes, vues courtes et rediffusions comprises (post_video_view_time). |
| `replay_count` (clé) | INTEGER | Nombre de fois où le reel recommence à être lu après une première lecture (fb_reels_replay_count). |

</details>

### Page post

Publications sur les Pages Facebook.

Table: `page_posts`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `post_id` (clé) | STRING | ID de la publication de la Page. |
| `message` (clé) | STRING | Message rédigé dans la publication. |
| `created_time` (clé) | TIMESTAMP | Date et heure de publication de la publication. |
| `permalink_url` (clé) | STRING | URL statique permanente de la publication sur www.facebook.com. |

</details>

## Tables de faits

### Daily page insight

Métriques Insights quotidiennes des pages Facebook.

Table: `daily_page_insights`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date à laquelle s'applique la valeur de la métrique. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `page_media_view` | INTEGER | Nombre de fois où votre contenu a été lu ou affiché. Le contenu comprend les vidéos, publications, stories et annonces. |
| `page_total_media_view_unique` | INTEGER | Nombre total de spectateurs uniques des médias de la Page. |
| `page_post_engagements` | INTEGER | Nombre de fois où des personnes ont interagi avec vos publications via des réactions, commentaires, partages, etc. |
| `page_follows` | INTEGER | Nombre total d'abonnés de la Page : personnes ayant commencé à la suivre moins celles qui se sont désabonnées depuis la création de la Page. |

</details>

### Daily page views

Métriques quotidiennes de pages vues.

Table: `daily_page_views`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date à laquelle s'applique la valeur de la métrique. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `page_views_total` | INTEGER | Nombre de fois où le profil de la Page a été consulté par des personnes connectées ou non. |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Actualisation des données** : les données Facebook Organic sont généralement mises à jour une fois par jour
* **Limites de l'historique** : l'API de Facebook limite la récupération des données historiques. Certaines métriques peuvent n'être disponibles que pour les 90 derniers jours
* **Métriques cumulées et métriques quotidiennes** : notez que les statistiques des vidéos et des publications sont des métriques cumulées depuis l'origine, tandis que les statistiques de page sont agrégées par jour
* **Champs JSON** : certains champs (réactions, activités) sont stockés sous forme de chaînes JSON pour permettre une analyse flexible
* **Limites de débit de l'API** : Facebook applique des limites de débit aux requêtes d'API. QUANTI: gère automatiquement ces limites pour garantir une extraction fiable des données
* **Détection des vidéos** : seules les publications identifiées comme du contenu vidéo apparaissent dans la table `lifetime_video_insights`

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte Facebook Business dispose des autorisations nécessaires
* Assurez-vous que votre Page n'est ni restreinte ni désactivée
* Vérifiez que les autorisations d'API n'ont pas été révoquées

</details>

<details>

<summary>Données manquantes</summary>

* Certaines métriques peuvent ne pas être disponibles pour tous les types de publication
* Les données historiques de plus de 90 jours peuvent être limitées
* Les publications privées ou non publiées ne sont pas incluses

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse support@quanti.io ou consultez notre documentation complète sur https://www.quanti.io/learn/fr

</details>
