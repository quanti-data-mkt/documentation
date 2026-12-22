---
description: 'Connectez Criteo à QUANTI: en suivant notre guide de configuration.'
---

# Criteo

<a href="https://dbdiagram.io/e/67aa0d57263d6cf9a0a4115e/67aa17c7263d6cf9a0a58734" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Criteo à QUANTI:, vous devez avoir accès à un compte [Criteo](https://marketing.criteo.com/).

#### Trouver le Client ID et le Client Secret <a href="#findclientidandclientsecret" id="findclientidandclientsecret"></a>

1. Connectez-vous à votre [compte Criteo](https://www.criteo.com/login/).
2. [Créez votre organisation](https://developers.criteo.com/retail-media/docs/create-your-organization).
3. Cliquez sur **Create a new app** pour créer une application.
4.  Sélectionnez une **Authentication Method**.

    > REMARQUE : ce choix ne peut plus être modifié une fois envoyé.
5.  Choisissez le **Service**.

    > REMARQUE : ce choix ne peut plus être modifié une fois envoyé.
6.  Dans la section **Authorization**, réglez chaque option de domaine sur le niveau d'accès Read ou supérieur. Cliquez sur **Save**.

    > REMARQUE : chaque domaine exige au minimum un accès Read pour que la connexion aboutisse. Ce choix ne peut plus être modifié une fois envoyé.
7.  Faites défiler jusqu'au milieu de la page et cliquez sur **Create API key**.

    > REMARQUE : le fichier contenant le Client ID et le Client Secret ne sera chargé _qu'une seule_ _fois_. Vous en aurez besoin pour configurer le connecteur. Téléchargez et enregistrez le fichier.
8. Cliquez sur le bouton Copy pour copier le lien. Vous devez envoyer ce lien à l'administrateur de votre compte.
9. Appelez le point d'entrée (endpoint) portfolio avec vos identifiants pour vérifier que vous avez désormais accès aux comptes.
10. (Facultatif) (Pour les annonceurs, les marques ou les éditeurs) Cliquez sur le lien partagé et choisissez **Portfolio access**.

    > REMARQUE : pour en savoir plus, consultez la [Onboarding Checklist](https://developers.criteo.com/marketing-solutions/docs/onboarding-checklist) et la documentation [Authorization requests](https://developers.criteo.com/retail-media/docs/authorization-requests) de Criteo.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

* Connector information
  1. Nommez votre connecteur
     1. Connector Name : nommez votre connecteur. Ce nom doit être unique.
     2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
  2. Connector information
     1. Client ID et Client secret récupérés en suivant les étapes ci-dessus.
     2. Sélectionnez le code de la devise dans le menu déroulant Currency.
     3. Sélectionnez le Report Timezone.
  3. Advertiser ID(s)
     1. Cliquez sur + Add an advertiser et sélectionnez celui ou ceux que vous souhaitez synchroniser.
* Select queries : vous pouvez sélectionner les requêtes prédéfinies que vous souhaitez synchroniser.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### AdSet Stats Report

Performance publicitaire au niveau des ensembles de publicités.

Table: `adset_stats_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `_quanti_currency` | STRING | Devise |
| `adset` | STRING | Nom de l'ensemble de publicités |
| `adset_id` (clé) | STRING | ID de l'ensemble de publicités |
| `advertiser` | STRING | Nom de l'annonceur |
| `advertiser_id` (clé) | STRING | ID de l'annonceur |
| `campaign` | STRING | Nom de la campagne |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `category` | STRING | Nom de la catégorie |
| `category_id` (clé) | STRING | ID de la catégorie |
| `day` (clé) | DATE | Date du rapport |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `advertiser_all_value` | FLOAT | Valeur totale générée par l'annonceur |
| `advertiser_cost` | FLOAT | Coût total supporté par l'annonceur |
| `audience` | FLOAT | Utilisateurs potentiels pouvant recevoir une annonce |
| `average_cart_all_client_attribution` | FLOAT | Valeur moyenne du panier pour toute l'attribution client |
| `clicks` | INTEGER | Nombre de clics générés par les annonces |
| `click_through_rate` | FLOAT | Taux auquel les utilisateurs cliquent depuis une annonce vers une page de destination |
| `conversion_rate_all_client_attribution` | FLOAT | Taux de conversion pour toute l'attribution client |
| `cpc` | FLOAT | Coût par clic |
| `cost_of_advertiser_value_all` | FLOAT | Coût de la valeur annonceur pour toutes les métriques |
| `cost_per_order_all_client_attribution` | FLOAT | Coût par commande pour toute l'attribution client |
| `cost_per_order_all_pc_30d_pv_24h` | FLOAT | Coût par commande, en cumulant 30 jours après clic et 24 heures après vue |
| `cost_per_order_all_pv_24h` | FLOAT | Coût par commande sur les dernières 24 heures |
| `displays` | INTEGER | Nombre de fois où vos annonces ont été affichées à l'écran |
| `e_cos_all_client_attribution` | FLOAT | Coût effectif des ventes pour toute l'attribution client |
| `e_cos_all_pc_30d_pv_24h` | FLOAT | Coût effectif des ventes, en cumulant 30 jours après clic et 24 heures après vue |
| `e_cos_all_pv_24h` | FLOAT | Coût effectif des ventes sur les dernières 24 heures |
| `exposed_users` | FLOAT | Nombre d'utilisateurs exposés à une annonce |
| `overall_competition_win` | FLOAT | Pourcentage d'enchères remportées face à la concurrence |
| `reach` | FLOAT | Part des utilisateurs potentiels à qui une annonce a été diffusée |
| `revenue_generated_all_client_attribution` | FLOAT | Chiffre d'affaires généré par toutes les sources d'attribution client |
| `revenue_generated_all_pc_30d` | FLOAT | Chiffre d'affaires généré en post-clic sur 30 jours |
| `revenue_generated_all_pc_30d_pv_24h` | FLOAT | Chiffre d'affaires, en cumulant 30 jours après clic et 24 heures après vue |
| `revenue_generated_all_pv_24h` | FLOAT | Chiffre d'affaires généré au cours des dernières 24 heures |
| `roas_all_client_attribution` | FLOAT | Retour sur dépenses publicitaires pour toute l'attribution client |
| `sales_all_client_attribution` | FLOAT | Ventes attribuées à tous les canaux client, métriques modélisées comprises |
| `sales_all_pc_30d` | INTEGER | Ventes en post-clic sur 30 jours |
| `sales_all_pc_30d_pv_24h` | INTEGER | Ventes combinant le post-clic sur 30 jours et le post-vue sur 24 heures |
| `sales_all_pv_24h` | INTEGER | Ventes en post-vue sur 24 heures |
| `sales_client_attribution` | INTEGER | Ventes issues de l'attribution client |

</details>

### AdSet Transactions Report

Performance des conversions au niveau de l'ensemble de publicités.

Table: `adset_transactions_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `_quanti_currency` | STRING | Devise |
| `adset_name` | STRING | Nom de l'ensemble de publicités |
| `adset_id` (clé) | STRING | ID de l'ensemble de publicités |
| `advertiser_id` (clé) | STRING | ID de l'annonceur |
| `advertiser_name` | STRING | Nom de l'annonceur |
| `attributed_transaction` | STRING | Indicateur de transaction attribuée |
| `cross_device_transaction` | STRING | Indicateur de transaction multi-appareils |
| `currency` | STRING | Code de la devise |
| `event_date` | STRING | Date de l'événement |
| `event_type` | STRING | Type d'événement |
| `transaction_date` (clé) | STRING | Date de la transaction |
| `transaction_id` (clé) | STRING | ID de la transaction |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant de la transaction |

</details>

<!-- End of the pre-built reports -->
