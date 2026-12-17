---
description: 'Connectez Salesforce à QUANTI: en suivant notre guide de configuration.'
---

# Salesforce

{% hint style="info" %}
Synchronisez vos données CRM Salesforce (comptes, contacts, leads, opportunités, campagnes, activités, produits, commandes et leur historique) dans votre data warehouse pour analyser votre pipeline commercial, votre attribution et vos revenus.
{% endhint %}

***

## Prérequis

* Une organisation Salesforce avec un **accès API**. L'accès API est inclus dans les éditions Enterprise, Unlimited, Performance et Developer. L'édition Professional nécessite le module complémentaire API. Les éditions Group et Essentials n'ont pas d'accès API.
* Un administrateur Salesforce, pour créer une External Client App dans votre organisation.
* Un **utilisateur d'intégration** dédié, sous l'identité duquel le connecteur s'exécutera. Nous recommandons un utilisateur disposant d'un accès en lecture seule aux objets que vous souhaitez synchroniser.

***

## Authentification

Le connecteur utilise le **flux OAuth 2.0 Client Credentials**, que Salesforce a conçu pour les intégrations de serveur à serveur qui s'exécutent sous une seule identité d'intégration.

Vous créez une External Client App dans votre propre organisation Salesforce et vous fournissez trois valeurs à QUANTI: : votre **My Domain URL**, la **Consumer Key** de l'application et son **Consumer Secret**. Le connecteur lit ensuite les données avec les autorisations de l'utilisateur d'intégration que vous avez choisi. Aucune connexion d'utilisateur Salesforce ni aucun jeton d'actualisation n'intervient.

{% hint style="warning" %}
Toute personne qui détient la Consumer Key et le Consumer Secret peut accéder à votre organisation en tant qu'utilisateur d'intégration. Choisissez un utilisateur avec des autorisations en lecture seule, jamais un administrateur.
{% endhint %}

***

## Instructions de configuration

{% stepper %}
{% step %}
**Préparez un utilisateur d'intégration**

Dans **Setup** de Salesforce, allez dans **Users** et choisissez l'utilisateur sous l'identité duquel le connecteur s'exécutera. Nous recommandons un utilisateur dédié avec le profil **Minimum Access - API Only Integrations** (licence Salesforce Integration, lorsque votre édition l'inclut) et des ensembles d'autorisations qui accordent un accès en lecture aux objets que vous souhaitez synchroniser (Accounts, Contacts, Leads, Opportunities, Campaigns, Tasks, Events, Products, Orders…).
{% endstep %}

{% step %}
**Créez une External Client App**

1. Dans **Setup**, saisissez **External Client App Manager** dans la zone Quick Find et ouvrez-le.
2. Cliquez sur **New External Client App**.
3. Saisissez un **Label** (par exemple `QUANTI Integration`). L'**API Name** se remplit automatiquement. Saisissez votre **Contact Email**.
4. Réglez **Distribution State** sur **Local**. L'application n'est alors utilisable que dans cette organisation.

Guide Salesforce : [créer une External Client App](https://developer.salesforce.com/docs/platform/mobile-sdk/guide/eca-create.html).
{% endstep %}

{% step %}
**Activez OAuth et le flux Client Credentials**

Toujours dans le formulaire de création, dans la section **API (Enable OAuth Settings)** :

1. Sélectionnez **Enable OAuth**.
2. Dans **Callback URL**, saisissez `https://login.salesforce.com`. Salesforce exige une URL de rappel valide, mais le flux Client Credentials ne l'utilise jamais.
3. Dans **OAuth Scopes**, sélectionnez **Manage user data via APIs (api)**. Aucune autre étendue n'est nécessaire.
4. Dans **Flow Enablement**, sélectionnez uniquement **Enable Client Credentials Flow**.
5. Cliquez sur **Create**.

Guide Salesforce : [paramètres OAuth](https://help.salesforce.com/s/articleView?id=sf.configure_external_client_app_oauth_settings.htm&language=en_US).
{% endstep %}

{% step %}
**Définissez l'utilisateur d'intégration dans les stratégies de l'application**

1. Ouvrez l'application et allez dans l'onglet **Policies**, puis cliquez sur **Edit**.
2. Dans **OAuth Policies**, sous **OAuth Flows and External Client App Enhancements**, vérifiez que **Enable Client Credentials Flow** est sélectionné.
3. Dans **Run As (Username)**, saisissez le nom d'utilisateur de l'utilisateur d'intégration préparé à l'étape 1. Chaque jeton émis pour QUANTI: agit en tant que cet utilisateur.
4. Si votre organisation restreint les plages d'adresses IP de connexion, allez dans **App Authorization** et réglez **IP Relaxation** sur **Relax IP restrictions**.
5. Cliquez sur **Save**. Les changements de stratégie peuvent mettre quelques minutes à s'appliquer.

Guide Salesforce : [stratégies du flux client credentials](https://help.salesforce.com/s/articleView?id=xcloud.policies_configure_client_credentials_flow_for_external_client_apps.htm&language=en_US&type=5).
{% endstep %}

{% step %}
**Copiez la Consumer Key et le Consumer Secret**

1. Ouvrez l'application et allez dans l'onglet **Settings**.
2. Dépliez **OAuth Settings** et cliquez sur **Consumer Key and Secret**. Salesforce vous envoie un code de vérification par e-mail.
3. Copiez la **Consumer Key** et le **Consumer Secret**.

Guide Salesforce : [flux OAuth 2.0 client credentials](https://help.salesforce.com/s/articleView?id=xcloud.remoteaccess_oauth_client_credentials_flow.htm&language=en_US&type=5).
{% endstep %}

{% step %}
**Trouvez votre My Domain URL**

Dans **Setup**, saisissez **My Domain** dans la zone Quick Find. Copiez la **My Domain URL** : elle commence par `https://` et se termine par `my.salesforce.com`, sans aucun chemin à la suite.

* Production : `https://MyDomainName.my.salesforce.com`
* Sandbox : `https://MyDomainName--SandboxName.sandbox.my.salesforce.com`

{% hint style="warning" %}
**Sandboxes** : l'actualisation d'une sandbox ne copie pas les applications qui y ont été créées. Après une actualisation, recréez l'application dans la sandbox et mettez à jour le connecteur avec les nouvelles clés.
{% endhint %}
{% endstep %}

{% step %}
**Dans QUANTI:, saisissez vos identifiants**

Saisissez votre **My Domain URL** (avec `https://`), la **Consumer Key** et le **Consumer Secret**.

{% hint style="info" %}
Utilisez votre My Domain URL. Les adresses `login.salesforce.com`, `test.salesforce.com` et `lightning.force.com` ne sont pas prises en charge par le flux Client Credentials.
{% endhint %}
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser, puis créez le connecteur.
{% endstep %}
{% endstepper %}


{% hint style="info" %}
**Facultatif : n'autorisez que l'adresse IP de QUANTI: à se connecter.** Si votre politique de sécurité l'exige, réglez les **Login IP Ranges** du profil de l'utilisateur d'intégration sur `51.158.117.103`, l'adresse d'où QUANTI: lance toutes ses synchronisations.
{% endhint %}

***

## Modèle de données

Les tables principales et la façon dont elles se joignent. Les tables de référence (étapes, statuts, types d'enregistrement, rôles, périodes) se joignent sur leur `id` ou sur leur valeur.

```mermaid
erDiagram
    account {
        STRING id PK
        STRING parent_id FK
        STRING owner_id FK
    }
    contact {
        STRING id PK
        STRING account_id FK
    }
    lead {
        STRING id PK
        STRING converted_opportunity_id FK
    }
    opportunity {
        STRING id PK
        STRING account_id FK
        STRING campaign_id FK
        STRING owner_id FK
    }
    user {
        STRING id PK
        STRING user_role_id FK
    }
    campaign {
        STRING id PK
    }
    campaign_member {
        STRING id PK
        STRING campaign_id FK
        STRING lead_id FK
        STRING contact_id FK
    }
    opportunity_line_item {
        STRING id PK
        STRING opportunity_id FK
        STRING product_id FK
    }
    product {
        STRING id PK
    }
    opportunity_history {
        STRING id PK
        STRING opportunity_id FK
    }
    task {
        STRING id PK
        STRING who_id FK
        STRING what_id FK
    }
    orders {
        STRING id PK
        STRING account_id FK
        STRING opportunity_id FK
    }
    order_item {
        STRING id PK
        STRING order_id FK
        STRING product_id FK
    }
    account ||--o{ contact : "has"
    account ||--o{ opportunity : "has"
    user ||--o{ opportunity : "owns"
    lead }o--o| opportunity : "converts to"
    campaign ||--o{ campaign_member : "has"
    campaign ||--o{ opportunity : "sources"
    opportunity ||--o{ opportunity_line_item : "has"
    product ||--o{ opportunity_line_item : "sold in"
    opportunity ||--o{ opportunity_history : "changes"
    opportunity ||--o{ task : "activities"
    account ||--o{ orders : "places"
    orders ||--o{ order_item : "has"
```

`task.what_id` et `event.what_id` pointent vers une opportunité (identifiant commençant par `006`) ou vers un compte (`001`). `who_id` pointe vers un lead (`00Q`) ou vers un contact (`003`).

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 24 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="info" %}
La plupart des rapports rechargent tous les enregistrements à chaque synchronisation et ne conservent que l'état actuel de chaque enregistrement. **Tasks** et **Events** conservent une ligne par version d'un enregistrement : gardez la ligne la plus récente par `id`. **Opportunity history**, **Opportunity field history** et **Lead history** conservent une ligne par modification.
{% endhint %}

{% hint style="warning" %}
Certains rapports dépendent d'une fonctionnalité Salesforce : **Products** (opportunity products, products), **Orders** (orders, order products), **field history tracking** (opportunity field history, lead history), **Customizable Campaign Influence** (campaign influence) et **Collaborative Forecasts with quotas** (quotas). Lorsque la fonctionnalité n'est pas activée dans votre organisation, le rapport reste vide et la synchronisation n'échoue pas.
{% endhint %}

## Tables de dimensions

### Accounts

Entreprises et organisations : secteur, taille, chiffre d'affaires et propriétaire.

Table: `account`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du compte |
| `name` | STRING | Nom du compte |
| `type` | STRING | Type de compte (client, partenaire…) |
| `industry` | STRING | Secteur d'activité |
| `account_source` | STRING | Source du compte |
| `rating` | STRING | Évaluation (hot, warm, cold) |
| `number_of_employees` | INTEGER | Nombre de salariés |
| `website` | STRING | Site web |
| `billing_city` | STRING | Ville de facturation |
| `billing_country` | STRING | Pays de facturation |
| `parent_id` | STRING | ID du compte parent |
| `owner_id` | STRING | ID de l'utilisateur propriétaire de l'enregistrement |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `annual_revenue` | FLOAT | Chiffre d'affaires annuel estimé |

</details>

### Campaign influence

Campagnes créditées sur chaque opportunité, avec leur part du chiffre d'affaires (nécessite Customizable Campaign Influence).

Table: `campaign_influence`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de l'influence de campagne (clé primaire) |
| `campaign_id` | STRING | ID de la campagne |
| `opportunity_id` | STRING | ID de l'opportunité |
| `contact_id` | STRING | ID du contact |
| `model_id` | STRING | ID du modèle d'attribution |
| `influence` | FLOAT | Pourcentage d'influence |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `revenue_share` | FLOAT | Part du montant de l'opportunité attribuée à la campagne |

</details>

### Campaign members

Leads et contacts liés à une campagne, avec leur statut de réponse.

Table: `campaign_member`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du membre de campagne (clé primaire) |
| `campaign_id` | STRING | ID de la campagne |
| `lead_id` | STRING | ID du lead, si le membre est un lead |
| `contact_id` | STRING | ID du contact, si le membre est un contact |
| `lead_or_contact_id` | STRING | ID du lead ou du contact |
| `status` | STRING | Statut du membre |
| `has_responded` | BOOLEAN | Indique si le membre a répondu |
| `first_responded_date` | DATE | Date de la première réponse |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

### Campaigns

Campagnes marketing : type, statut, dates, budget, coût et résultats.

Table: `campaign`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de la campagne (clé primaire) |
| `name` | STRING | Nom de la campagne |
| `parent_id` | STRING | ID de la campagne parente |
| `type` | STRING | Type de campagne |
| `status` | STRING | Statut de la campagne |
| `start_date` | DATE | Date de début |
| `end_date` | DATE | Date de fin |
| `is_active` | BOOLEAN | Indique si la campagne est active |
| `expected_response` | FLOAT | Taux de réponse attendu (pourcentage) |
| `owner_id` | STRING | ID de l'utilisateur propriétaire de l'enregistrement |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `budgeted_cost` | FLOAT | Coût budgété |
| `actual_cost` | FLOAT | Coût réel |
| `expected_revenue` | FLOAT | Chiffre d'affaires attendu |
| `number_sent` | FLOAT | Nombre de personnes ciblées |
| `number_of_leads` | INTEGER | Nombre de leads |
| `number_of_converted_leads` | INTEGER | Nombre de leads convertis |
| `number_of_contacts` | INTEGER | Nombre de contacts |
| `number_of_responses` | INTEGER | Nombre de réponses |
| `number_of_opportunities` | INTEGER | Nombre d'opportunités |
| `number_of_won_opportunities` | INTEGER | Nombre d'opportunités gagnées |
| `amount_all_opportunities` | FLOAT | Montant de toutes les opportunités |
| `amount_won_opportunities` | FLOAT | Montant des opportunités gagnées |

</details>

### Contacts

Personnes liées aux comptes : identité, coordonnées et source du lead.

Table: `contact`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du contact |
| `account_id` | STRING | ID du compte associé |
| `first_name` | STRING | Prénom |
| `last_name` | STRING | Nom de famille |
| `name` | STRING | Nom complet |
| `email` | STRING | Adresse e-mail |
| `phone` | STRING | Numéro de téléphone |
| `title` | STRING | Intitulé du poste |
| `lead_source` | STRING | Source du lead |
| `mailing_city` | STRING | Ville de l'adresse postale |
| `mailing_country` | STRING | Pays de l'adresse postale |
| `owner_id` | STRING | ID de l'utilisateur propriétaire de l'enregistrement |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

### Fiscal periods

Exercices fiscaux, trimestres et mois de l'organisation.

Table: `period`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de la période (clé primaire) |
| `fiscal_year_settings_id` | STRING | ID de l'exercice comptable |
| `type` | STRING | Type de période (année, trimestre, mois…) |
| `start_date` | DATE | Date de début |
| `end_date` | DATE | Date de fin |
| `number` | INTEGER | Numéro de la période dans sa période parente |
| `period_label` | STRING | Libellé de la période |
| `quarter_label` | STRING | Libellé du trimestre |
| `is_forecast_period` | BOOLEAN | Indique si la période sert aux prévisions |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

### Lead statuses

Statuts de lead de l'organisation : ordre et indication de conversion.

Table: `lead_status`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du statut de lead (clé primaire) |
| `api_name` | STRING | Valeur du statut, telle que stockée dans lead.status |
| `master_label` | STRING | Libellé du statut |
| `sort_order` | INTEGER | Position dans le processus de lead |
| `is_default` | BOOLEAN | Indique s'il s'agit du statut par défaut |
| `is_converted` | BOOLEAN | Indique si le statut signifie converti |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

### Leads

Prospects pas encore convertis : statut, source et liens de conversion.

Table: `lead`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du lead |
| `first_name` | STRING | Prénom |
| `last_name` | STRING | Nom de famille |
| `name` | STRING | Nom complet |
| `company` | STRING | Nom de l'entreprise |
| `email` | STRING | Adresse e-mail |
| `status` | STRING | Statut du lead |
| `lead_source` | STRING | Source du lead |
| `industry` | STRING | Secteur d'activité |
| `rating` | STRING | Évaluation (hot, warm, cold) |
| `city` | STRING | Ville |
| `country` | STRING | Pays |
| `is_converted` | BOOLEAN | Indique si le lead a été converti |
| `converted_date` | DATE | Date de la conversion |
| `converted_account_id` | STRING | ID du compte créé lors de la conversion |
| `converted_contact_id` | STRING | ID du contact créé lors de la conversion |
| `converted_opportunity_id` | STRING | ID de l'opportunité créée lors de la conversion |
| `owner_id` | STRING | ID de l'utilisateur propriétaire de l'enregistrement |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

### Opportunities

Pipeline commercial : étape, montant, probabilité et date de clôture.

Table: `opportunity`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de l'opportunité |
| `account_id` | STRING | ID du compte associé |
| `name` | STRING | Nom de l'opportunité |
| `stage_name` | STRING | Étape de vente |
| `probability` | FLOAT | Probabilité de gain (pourcentage) |
| `close_date` | DATE | Date de clôture prévue ou réelle |
| `type` | STRING | Type d'opportunité |
| `lead_source` | STRING | Source du lead |
| `forecast_category` | STRING | Catégorie de prévision |
| `is_closed` | BOOLEAN | Indique si l'opportunité est clôturée |
| `is_won` | BOOLEAN | Indique si l'opportunité est gagnée |
| `campaign_id` | STRING | ID de la campagne principale |
| `owner_id` | STRING | ID de l'utilisateur propriétaire de l'enregistrement |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant total estimé |

</details>

### Opportunity contact roles

Contacts impliqués dans chaque opportunité et leur rôle.

Table: `opportunity_contact_role`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du rôle du contact (clé primaire) |
| `opportunity_id` | STRING | ID de l'opportunité |
| `contact_id` | STRING | ID du contact |
| `role` | STRING | Rôle du contact |
| `is_primary` | BOOLEAN | Indique s'il s'agit du contact principal |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

### Opportunity products

Produits vendus sur chaque opportunité : quantité, prix et total (nécessite Products).

Table: `opportunity_line_item`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du produit de l'opportunité (clé primaire) |
| `opportunity_id` | STRING | ID de l'opportunité |
| `product_id` | STRING | ID du produit |
| `pricebook_entry_id` | STRING | ID de l'entrée du catalogue de prix |
| `product_code` | STRING | Code du produit |
| `name` | STRING | Nom de la ligne |
| `unit_price` | FLOAT | Prix de vente unitaire |
| `list_price` | FLOAT | Prix catalogue unitaire |
| `discount` | FLOAT | Remise (pourcentage) |
| `service_date` | DATE | Date du service |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `quantity` | FLOAT | Quantité |
| `total_price` | FLOAT | Prix total |

</details>

### Opportunity stages

Étapes de vente de l'org : ordre, probabilité et indication de clôture ou de gain.

Table: `opportunity_stage`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de l'étape (clé primaire) |
| `api_name` | STRING | Valeur de l'étape, telle que stockée dans opportunity.stage_name |
| `master_label` | STRING | Libellé de l'étape |
| `sort_order` | INTEGER | Position dans le processus de vente |
| `is_active` | BOOLEAN | Indique si l'étape est active |
| `is_closed` | BOOLEAN | Indique si l'étape clôture l'opportunité |
| `is_won` | BOOLEAN | Indique si l'étape signifie gagné |
| `default_probability` | FLOAT | Probabilité par défaut (pourcentage) |
| `forecast_category_name` | STRING | Catégorie de prévision |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

### Order products

Produits de chaque commande : quantité, prix et total (nécessite Orders).

Table: `order_item`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du produit de la commande (clé primaire) |
| `order_id` | STRING | ID de la commande |
| `product_id` | STRING | ID du produit |
| `pricebook_entry_id` | STRING | ID de l'entrée du catalogue de prix |
| `unit_price` | FLOAT | Prix unitaire |
| `list_price` | FLOAT | Prix catalogue unitaire |
| `service_date` | DATE | Date de début |
| `end_date` | DATE | Date de fin |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `quantity` | FLOAT | Quantité |
| `total_price` | FLOAT | Prix total |

</details>

### Orders

Commandes enregistrées après signature : compte, statut, dates et montant (nécessite Orders).

Table: `orders`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de la commande (clé primaire) |
| `order_number` | STRING | Numéro de commande |
| `account_id` | STRING | ID du compte |
| `opportunity_id` | STRING | ID de l'opportunité |
| `contract_id` | STRING | ID du contrat |
| `status` | STRING | Statut de la commande |
| `type` | STRING | Type de commande |
| `effective_date` | DATE | Date de début |
| `end_date` | DATE | Date de fin |
| `activated_date` | TIMESTAMP | Date et heure d'activation |
| `owner_id` | STRING | ID de l'utilisateur propriétaire de l'enregistrement |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `total_amount` | FLOAT | Montant total |

</details>

### Products

Catalogue produits : nom, code, famille et statut (nécessite Products).

Table: `product`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du produit (clé primaire) |
| `name` | STRING | Nom du produit |
| `product_code` | STRING | Code du produit |
| `family` | STRING | Famille de produits |
| `description` | STRING | Description |
| `is_active` | BOOLEAN | Indique si le produit est actif |
| `quantity_unit_of_measure` | STRING | Unité de mesure |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

### Quotas

Quotas de vente par utilisateur et par période (nécessite Collaborative Forecasts avec quotas).

Table: `forecasting_quota`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du quota (clé primaire) |
| `quota_owner_id` | STRING | ID de l'utilisateur auquel s'applique le quota |
| `period_id` | STRING | ID de la période |
| `start_date` | DATE | Date de début de la période de quota |
| `forecasting_type_id` | STRING | ID du type de prévision |
| `product_family` | STRING | Famille de produits |
| `is_amount` | BOOLEAN | Indique si le quota est un montant |
| `is_quantity` | BOOLEAN | Indique si le quota est une quantité |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `quota_amount` | FLOAT | Montant du quota |
| `quota_quantity` | FLOAT | Quantité du quota |

</details>

### Record types

Types d'enregistrement de l'org, utilisés pour séparer les pipelines et les processus.

Table: `record_type`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du type d'enregistrement (clé primaire) |
| `name` | STRING | Nom du type d'enregistrement |
| `developer_name` | STRING | Nom API |
| `sobject_type` | STRING | Objet auquel s'applique le type d'enregistrement |
| `description` | STRING | Description |
| `is_active` | BOOLEAN | Indique si le type d'enregistrement est actif |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

### User roles

Hiérarchie des rôles de l'org, pour regrouper les utilisateurs par équipe ou par région.

Table: `user_role`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID du rôle (clé primaire) |
| `name` | STRING | Nom du rôle |
| `developer_name` | STRING | Nom API |
| `parent_role_id` | STRING | ID du rôle parent |
| `rollup_description` | STRING | Libellé utilisé dans les rapports |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

### Users

Utilisateurs Salesforce : commerciaux et propriétaires des enregistrements CRM.

Table: `user`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de l'utilisateur |
| `name` | STRING | Nom complet |
| `first_name` | STRING | Prénom |
| `last_name` | STRING | Nom de famille |
| `email` | STRING | Adresse e-mail |
| `username` | STRING | Nom d'utilisateur de connexion |
| `is_active` | BOOLEAN | Indique si l'utilisateur est actif |
| `title` | STRING | Intitulé du poste |
| `department` | STRING | Service |
| `user_type` | STRING | Catégorie de licence de l'utilisateur |
| `user_role_id` | STRING | ID du rôle utilisateur |
| `profile_id` | STRING | ID du profil |
| `manager_id` | STRING | ID du manager |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

</details>

## Tables de faits

### Events

Réunions et événements d'agenda saisis par les commerciaux, une ligne par version (garder la ligne la plus récente par id).

Table: `event`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de l'événement |
| `who_id` | STRING | ID du lead ou du contact associé |
| `what_id` | STRING | ID de l'enregistrement associé (opportunité, compte…) |
| `account_id` | STRING | ID du compte associé |
| `owner_id` | STRING | ID de l'utilisateur propriétaire de l'enregistrement |
| `subject` | STRING | Objet |
| `type` | STRING | Type |
| `event_subtype` | STRING | Sous-type |
| `activity_date` | DATE | Date de l'événement |
| `start_date_time` | TIMESTAMP | Date et heure de début |
| `end_date_time` | TIMESTAMP | Date et heure de fin |
| `is_all_day_event` | BOOLEAN | Indique si l'événement dure toute la journée |
| `is_archived` | BOOLEAN | Indique si Salesforce a archivé l'événement |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `duration_in_minutes` | INTEGER | Durée en minutes |

</details>

### Lead history

Modifications des champs de lead suivis dans l'org, comme le statut (nécessite le suivi de l'historique des champs).

Table: `lead_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de la ligne d'historique (clé primaire) |
| `lead_id` | STRING | ID du lead |
| `field` | STRING | Nom API du champ modifié |
| `data_type` | STRING | Type de données du champ |
| `old_value` | STRING | Valeur avant la modification |
| `new_value` | STRING | Valeur après la modification |
| `created_by_id` | STRING | ID de l'utilisateur qui a effectué la modification |
| `created_date` | TIMESTAMP | Date et heure de création |

</details>

### Opportunity field history

Modifications des champs d'opportunité suivis dans l'org (nécessite le suivi de l'historique des champs).

Table: `opportunity_field_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de la ligne d'historique (clé primaire) |
| `opportunity_id` | STRING | ID de l'opportunité |
| `field` | STRING | Nom API du champ modifié |
| `data_type` | STRING | Type de données du champ |
| `old_value` | STRING | Valeur avant la modification |
| `new_value` | STRING | Valeur après la modification |
| `created_by_id` | STRING | ID de l'utilisateur qui a effectué la modification |
| `created_date` | TIMESTAMP | Date et heure de création |

</details>

### Opportunity history

Chaque changement d'étape, de montant, de date de clôture ou de probabilité d'une opportunité.

Table: `opportunity_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de la ligne d'historique (clé primaire) |
| `opportunity_id` | STRING | ID de l'opportunité |
| `stage_name` | STRING | Étape après la modification |
| `close_date` | DATE | Date de clôture après la modification |
| `probability` | FLOAT | Probabilité après la modification (pourcentage) |
| `forecast_category` | STRING | Catégorie de prévision après la modification |
| `created_by_id` | STRING | ID de l'utilisateur qui a effectué la modification |
| `created_date` | TIMESTAMP | Date et heure de création |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `amount` | FLOAT | Montant après la modification |
| `expected_revenue` | FLOAT | Chiffre d'affaires attendu après la modification |

</details>

### Tasks

Appels, e-mails et tâches enregistrés par les commerciaux, une ligne par version (garder la dernière ligne par id).

Table: `task`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | ID de la tâche |
| `who_id` | STRING | ID du lead ou du contact associé |
| `what_id` | STRING | ID de l'enregistrement associé (opportunité, compte…) |
| `account_id` | STRING | ID du compte associé |
| `owner_id` | STRING | ID de l'utilisateur propriétaire de l'enregistrement |
| `subject` | STRING | Objet |
| `status` | STRING | Statut |
| `priority` | STRING | Priorité |
| `task_subtype` | STRING | Sous-type (call, email, task…) |
| `type` | STRING | Type |
| `activity_date` | DATE | Date d'échéance |
| `is_closed` | BOOLEAN | Indique si la tâche est clôturée |
| `call_type` | STRING | Type d'appel (entrant, sortant…) |
| `call_disposition` | STRING | Résultat de l'appel |
| `is_archived` | BOOLEAN | Indique si Salesforce a archivé la tâche |
| `completed_date_time` | TIMESTAMP | Date et heure d'achèvement |
| `created_date` | TIMESTAMP | Date et heure de création |
| `last_modified_date` | TIMESTAMP | Date et heure de la dernière modification par un utilisateur |
| `system_modstamp` | TIMESTAMP | Date et heure de la dernière modification, par un utilisateur ou un processus automatisé |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `call_duration_in_seconds` | INTEGER | Durée de l'appel en secondes |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 3 jours | 1, 3, 7 ou 30 jours |
| **Chargement de l'historique** | - | 12 ou 36 mois, ou dates personnalisées (jusqu'à 3 ans) |

Les données Salesforce sont en temps réel, mais chaque synchronisation relit des objets entiers en puisant dans l'allocation quotidienne d'appels API partagée de votre organisation. Les synchronisations s'exécutent donc une fois par jour ou par semaine, et non plusieurs fois par jour.

Par défaut, Salesforce conserve l'historique des champs (opportunity field history, lead history) pendant 18 mois via l'API. Le connecteur conserve chaque modification qu'il a déjà chargée.

***

## Dépannage

**"client credentials token request failed"** : vérifiez que **Enable Client Credentials Flow** est coché dans les onglets **Settings** et **Policies** de l'application, qu'un utilisateur **Run As** est défini et que la Consumer Key et le Consumer Secret sont corrects. Une nouvelle application peut mettre quelques minutes à devenir active.

**"my_domain must be your org's My Domain"** : remplacez `login.salesforce.com` par votre My Domain URL, affichée dans **Setup > My Domain**.

**"API access check failed"** : votre édition Salesforce ou l'utilisateur Run As n'a pas d'accès API. Vérifiez votre édition et accordez à l'utilisateur l'autorisation **API Enabled**.

**Une colonne est toujours vide** : l'utilisateur Run As ne peut pas lire ce champ, ou votre organisation ne le possède pas. Le connecteur laisse ces champs vides au lieu de faire échouer le rapport. Si vous en avez besoin, accordez l'accès en lecture au champ dans les ensembles d'autorisations de l'utilisateur.

**Un rapport reste vide** : la fonctionnalité Salesforce dont il dépend n'est pas activée dans votre organisation, ou l'utilisateur Run As ne peut pas lire cet objet. Accordez l'accès en lecture à l'objet dans les ensembles d'autorisations de l'utilisateur.

**"INVALID_SESSION_ID"** : dans **Setup > Session Settings**, décochez **Lock sessions to the IP address from which they originated**.

**Votre organisation restreint les plages d'adresses IP de connexion** : ouvrez l'application, onglet **Policies**, et sous **App Authorization** réglez **IP Relaxation** sur **Relax IP restrictions**, ou autorisez `51.158.117.103`.
