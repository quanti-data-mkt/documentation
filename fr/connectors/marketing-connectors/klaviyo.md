# Klaviyo

<a href="https://dbdiagram.io/e/69a05c95a3f0aa31e132e756/69a05df0a3f0aa31e13313b7" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Klaviyo à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte Klaviyo** : un compte Klaviyo actif avec au moins une campagne envoyée
* **Clé API** : une Private API Key avec accès en lecture, à générer depuis **Klaviyo > Account > Settings > API Keys**
* **Autorisations** : la clé doit disposer des autorisations de lecture sur Campaigns, Lists, Segments, Profiles et Metrics

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion à Klaviyo

* Cliquez sur **Connect to Klaviyo**
* Saisissez votre Private API Key Klaviyo
* Cliquez sur **Connect** pour valider la connexion
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour plus de détails)
* Toutes les tables sont sélectionnées par défaut, vous pouvez désélectionner celles dont vous n'avez pas besoin
* Recommandation : conservez toutes les tables activées pour une analyse complète de votre marketing par e-mail
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### **Terminez la configuration**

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

Ce connecteur propose 5 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Campaigns

Campagnes d'e-mail marketing avec détails de ciblage et de programmation. Suivre les campagnes e-mail, leur configuration, leurs audiences et leur statut d'envoi, pour l'analyse de la performance marketing.

Table: `campaign`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte Klaviyo |
| `id` (clé) | STRING | Identifiant unique de la campagne |
| `name` | STRING | Nom de la campagne |
| `status` | STRING | Statut de la campagne (Draft, Scheduled, Sending, Sent, Paused, Canceled) |
| `archived` | BOOLEAN | Indique si la campagne est archivée |
| `channel` | STRING | Canal de communication (e-mail) |
| `created_at` | TIMESTAMP | Horodatage de création de la campagne |
| `scheduled_at` | TIMESTAMP | Horodatage d'envoi programmé |
| `send_time` | TIMESTAMP | Horodatage d'envoi réel |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour |
| `audiences` | STRING | Tableau JSON des listes et segments ciblés |
| `send_options` | STRING | Objet JSON avec le détail de la configuration d'envoi |
| `tracking_options` | STRING | Objet JSON avec les paramètres de tracking |

</details>

### Lists

Listes de contacts pour la segmentation e-mail marketing. Organiser et gérer les listes de contacts pour des campagnes e-mail ciblées.

Table: `list`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte Klaviyo |
| `id` (clé) | STRING | Identifiant unique de la liste |
| `name` | STRING | Nom de la liste |
| `created` | TIMESTAMP | Horodatage de création de la liste |
| `updated` | TIMESTAMP | Horodatage de la dernière mise à jour |
| `opt_in_process` | STRING | Type de processus d'opt-in (single_opt_in ou double_opt_in) |

</details>

### Profiles

Profils clients avec coordonnées et attributs. Stockez et gérez les données de contact des clients, leurs préférences et leurs attributs personnalisés pour la personnalisation.

Table: `profile`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte Klaviyo |
| `id` (clé) | STRING | Identifiant unique du profil |
| `email` | STRING | Adresse e-mail |
| `phone_number` | STRING | Numéro de téléphone |
| `external_id` | STRING | Identifiant du système externe |
| `first_name` | STRING | Prénom |
| `last_name` | STRING | Nom de famille |
| `organization` | STRING | Nom de l'organisation |
| `title` | STRING | Intitulé du poste |
| `image` | STRING | URL de l'image du profil |
| `created` | TIMESTAMP | Horodatage de création du profil |
| `updated` | TIMESTAMP | Horodatage de la dernière mise à jour |
| `location` | STRING | Objet JSON avec le détail du lieu |
| `properties` | STRING | Objet JSON avec les attributs de profil personnalisés |
| `subscriptions` | STRING | Objet JSON avec le statut d'abonnement par canal |

</details>

### Segments

Segments d'audience dynamiques fondés sur des règles et des conditions. Définir et gérer des segments dynamiques pour le ciblage et la personnalisation automatisés.

Table: `segment`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte Klaviyo |
| `id` (clé) | STRING | Identifiant unique du segment |
| `name` | STRING | Nom du segment |
| `created` | TIMESTAMP | Horodatage de création du segment |
| `updated` | TIMESTAMP | Horodatage de la dernière mise à jour |
| `definition` | STRING | Objet JSON avec les règles de segmentation |
| `is_active` | BOOLEAN | Indique si le segment est actif |
| `is_processing` | BOOLEAN | Indique si le segment est en cours de traitement |

</details>

## Tables de faits

### Campaign Performance

Métriques agrégées des campagnes avec taux de délivrabilité et d'engagement. Analyser l'efficacité des campagnes avec des métriques de performance agrégées et des taux calculés.

Table: `campaign_performance_stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `account_id` (clé) | STRING | ID du compte Klaviyo |
| `campaign_id` (clé) | STRING | Identifiant unique de la campagne |
| `campaign_name` | STRING | Nom de la campagne |
| `send_date` | DATE | Date d'envoi de la campagne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `recipients` | INTEGER | Total des destinataires (envoyés à) |
| `delivered` | INTEGER | Délivrés avec succès |
| `opened` | INTEGER | Ouvertures d'e-mails + ouvertures de push |
| `opened_unique` | INTEGER | Ouvertures uniques d'e-mail + ouvertures uniques de push |
| `clicked` | INTEGER | Clics e-mail + clics SMS |
| `clicked_unique` | INTEGER | Clics uniques sur e-mail + clics uniques sur SMS |
| `unsubscribed` | INTEGER | Désinscriptions uniques |
| `spam_complaints` | INTEGER | Plaintes pour spam |
| `open_rate` | FLOAT | Taux d'ouverture (ouverts / délivrés) |
| `click_rate` | FLOAT | Taux de clic (clicked / delivered) |
| `bounce_rate` | FLOAT | Taux de rebond (bounced / recipients) |
| `unsubscribe_rate` | FLOAT | Taux de désinscription (désinscrits / délivrés) |

</details>

<!-- End of the pre-built reports -->
