---
description: 'Connectez Brevo à QUANTI: en suivant notre guide de configuration.'
---

# Brevo

<a href="https://dbdiagram.io/e/694c1666b8f7d8688612560d/694c1685b8f7d86886125905" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Brevo à QUANTI:, il vous faut :

* Un compte [Brevo](https://app.brevo.com) actif
* Au moins une campagne e-mail créée

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Générez une clé API

* Dans Brevo, allez dans **Settings** > **SMTP & API** > **API Keys & MCP**
* Cliquez sur **Generate API Key**
* Saisissez un nom reconnaissable (par exemple "QUANTI Integration") et sélectionnez **No expiration**
* Cliquez sur **Generate**
* Copiez la valeur affichée dans le champ **API key** : c'est la seule fois où elle sera affichée

{% hint style="warning" %}
N'activez pas l'option **Create MCP server API key**. QUANTI: a besoin d'une clé API standard, pas d'une clé MCP.
{% endhint %}
{% endstep %}

{% step %}
#### Connectez-vous à QUANTI:

* Dans QUANTI:, cliquez sur **Connect to Brevo**
* Collez votre clé API dans le champ d'authentification
* Cliquez sur **Validate** pour confirmer la connexion
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Ce nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 6 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Campaigns

Table de dimensions contenant les attributs des campagnes e-mail.

Table: `campaigns`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de la campagne |
| `name` | STRING | Nom de la campagne |
| `subject` | STRING | Objet de l'e-mail |
| `preview_text` | STRING | Texte d'aperçu |
| `type` | STRING | Type de campagne (classic, trigger, automation) |
| `status` | STRING | Statut de la campagne |
| `scheduled_at` | TIMESTAMP | Date d'envoi programmée |
| `test_sent` | BOOLEAN | E-mail de test envoyé |
| `ab_testing` | BOOLEAN | Test A/B activé |
| `subject_a` | STRING | Variante A de l'objet (A/B testing) |
| `subject_b` | STRING | Variante B de l'objet (A/B testing) |
| `split_rule` | INTEGER | Pourcentage de répartition (A/B testing) |
| `winner_criteria` | STRING | Critère de victoire (test A/B) |
| `winner_delay` | INTEGER | Délai de désignation du gagnant (test A/B) |
| `send_at_best_time` | BOOLEAN | Envoi au meilleur moment activé |
| `sender_name` | STRING | Nom de l'expéditeur |
| `sender_email` | STRING | E-mail de l'expéditeur |
| `sender_id` | INTEGER | ID de l'expéditeur |
| `reply_to` | STRING | Adresse e-mail de réponse |
| `to_field` | STRING | Champ À |
| `html_content` | STRING | Contenu HTML |
| `share_link` | STRING | URL du lien de partage |
| `tag` | STRING | Tag de la campagne |
| `created_at` | TIMESTAMP | Date de création |
| `modified_at` | TIMESTAMP | Date de dernière modification |
| `inline_image_activation` | BOOLEAN | Images intégrées activées |
| `mirror_active` | BOOLEAN | Page miroir active |
| `recurring` | BOOLEAN | Campagne récurrente |
| `header` | STRING | En-tête de l'e-mail |
| `footer` | STRING | Pied de page de l'e-mail |
| `params` | STRING | Paramètres de personnalisation (JSON) |
| `utm_campaign` | STRING | Valeur UTM campaign |
| `utm_source` | STRING | Valeur UTM source |
| `utm_medium` | STRING | Valeur UTM medium |
| `attached_files` | STRING | Fichiers joints (tableau JSON) |
| `recipients_lists` | STRING | ID des listes de destinataires (tableau JSON) |
| `recipients_exclusion_lists` | STRING | ID des listes d'exclusion (tableau JSON) |

</details>

### Contact Lists

Listes de contacts avec leurs métadonnées.

Table: `contact_lists`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de la liste |
| `name` | STRING | Nom de la liste |
| `folder_id` | INTEGER | ID du dossier parent |
| `created_at` | TIMESTAMP | Date de création |
| `dynamic_list` | BOOLEAN | Indicateur de liste dynamique |

</details>

### Contacts

Contacts avec leurs attributs et leur statut d'abonnement.

Table: `contacts`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID du contact |
| `email` | STRING | Adresse e-mail |
| `email_blacklisted` | BOOLEAN | E-mail sur liste noire |
| `sms_blacklisted` | BOOLEAN | Inscrit sur liste noire SMS |
| `created_at` | TIMESTAMP | Date de création |
| `modified_at` | TIMESTAMP | Date de dernière modification |
| `list_ids` | STRING | ID des listes (tableau JSON) |
| `list_unsubscribed` | STRING | ID des listes désinscrites (tableau JSON) |
| `attributes` | STRING | Attributs personnalisés (JSON) |

</details>

### Contacts in Lists

Relation plusieurs-à-plusieurs entre contacts et listes.

Table: `contacts_in_lists`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `list_id` (clé) | INTEGER | ID de la liste |
| `contact_id` (clé) | INTEGER | ID du contact |
| `email` | STRING | Adresse e-mail |
| `email_blacklisted` | BOOLEAN | E-mail sur liste noire |
| `sms_blacklisted` | BOOLEAN | Inscrit sur liste noire SMS |
| `modified_at` | TIMESTAMP | Date de dernière modification |
| `attributes` | STRING | Attributs personnalisés (JSON) |
| `created_at` | TIMESTAMP | Date de création du contact |
| `list_unsubscribed` | STRING | Statut de désinscription de la liste |

</details>

## Tables de faits

### Campaign Lists Stats

Instantané quotidien de la performance des campagnes de listes de diffusion.

Table: `campaign_lists_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de la campagne |
| `list_id` (clé) | INTEGER | ID de la liste |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `unique_clicks` | INTEGER | Clics uniques |
| `clickers` | INTEGER | Nombre de cliqueurs |
| `complaints` | INTEGER | Plaintes pour spam |
| `delivered` | INTEGER | E-mails délivrés |
| `sent` | INTEGER | E-mails envoyés |
| `soft_bounces` | INTEGER | Soft bounces |
| `hard_bounces` | INTEGER | Rebonds définitifs (hard bounces) |
| `unique_views` | INTEGER | Vues uniques |
| `trackable_views` | INTEGER | Vues mesurables |
| `unsubscriptions` | INTEGER | Désinscriptions |
| `viewed` | INTEGER | Total des vues |
| `apple_mpp_opens` | INTEGER | Ouvertures Apple MPP |
| `opens_rate` | FLOAT | Taux d'ouverture (%) |
| `deferred` | INTEGER | E-mails différés (propre à campaignStats) |

</details>

### Campaign Stats

Instantané quotidien de la performance des campagnes.

Table: `campaign_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de la campagne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `unique_clicks` | INTEGER | Clics uniques |
| `clickers` | INTEGER | Nombre de cliqueurs |
| `complaints` | INTEGER | Plaintes pour spam |
| `delivered` | INTEGER | E-mails délivrés |
| `sent` | INTEGER | E-mails envoyés |
| `soft_bounces` | INTEGER | Soft bounces |
| `hard_bounces` | INTEGER | Rebonds définitifs (hard bounces) |
| `unique_views` | INTEGER | Vues uniques |
| `trackable_views` | INTEGER | Vues mesurables |
| `unsubscriptions` | INTEGER | Désinscriptions |
| `viewed` | INTEGER | Total des vues |
| `apple_mpp_opens` | INTEGER | Ouvertures Apple MPP |
| `opens_rate` | FLOAT | Taux d'ouverture (%) |
| `trackable_views_rate` | FLOAT | Taux de vues mesurables (%) |
| `estimated_views` | INTEGER | Vues estimées |

</details>

<!-- End of the pre-built reports -->

## Limite sur les données historiques

{% hint style="warning" %}
**`campaign_stats` ne couvre que les 6 derniers mois de données.**

Il s'agit d'une contrainte de l'API de Brevo : le point d'entrée qui liste les campagnes ne renvoie pas de statistiques pour les événements de plus de 6 mois. Les campagnes envoyées avant cette période afficheront `NULL` ou `0` pour toutes les métriques de performance (vues, clics, désabonnements, rebonds, etc.), quelle que soit leur performance réelle.

**Si vous avez besoin de données au-delà de 6 mois, utilisez plutôt `campaign_lists_stats`.** Cette table récupère les statistiques campagne par campagne via un point d'entrée Brevo dédié, qui n'est pas soumis à la restriction des 6 mois et offre une couverture historique complète.
{% endhint %}

***

## Notes

* **Limites de débit** : Brevo impose une limite de 600 requêtes par tranche de 10 minutes. QUANTI: la gère automatiquement.
* **Synchronisation incrémentale** : la table `contacts` utilise une synchronisation incrémentale, seuls les contacts modifiés depuis la dernière synchronisation sont récupérés.
* **Tests A/B** : les dimensions des campagnes incluent la configuration complète des tests A/B (objets, règle de répartition, critères de sélection du gagnant).
* **Attributs personnalisés** : les attributs de contact varient selon le compte et sont stockés en JSON.
* **Métrique `deferred`** : disponible uniquement dans `campaign_lists_stats`, pas dans `campaign_stats`.
* **Champs obsolètes** : `totalBlacklisted`, `totalSubscribers` et `uniqueSubscribers` sont dépréciés par Brevo et ne sont pas collectés.
* **`clickers` ou `clicks`** : l'API Brevo expose `clickers` (nombre de personnes uniques ayant cliqué au moins une fois) et `unique_clicks` (nombre total de clics uniques). La réponse de l'API ne contient aucun champ nommé `clicks` : si vous observez dans votre data warehouse une colonne `clicks` qui renvoie `NULL`, il s'agit d'un champ non mappé. Utilisez `clickers` ou `unique_clicks` selon la métrique dont vous avez besoin.
* **Déduplication** : si vous utilisez `campaign_stats` ou `campaign_lists_stats` dans un tableau de bord ou un modèle agrégé, filtrez sur le `_quanti_process_id` le plus récent pour éviter de compter les lignes en double issues de plusieurs synchronisations le même jour.
