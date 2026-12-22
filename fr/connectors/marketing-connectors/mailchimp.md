---
description: 'Connectez Mailchimp à QUANTI: en suivant notre guide de configuration.'
---

# Mailchimp

<a href="https://dbdiagram.io/e/684ae5df1dff20a534caede9/684ae84a1dff20a534cb4a46" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

La connexion de Mailchimp à QUANTI: nécessite l'accès à un compte [Mailchimp](https://login.mailchimp.com/?locale=en).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

* Autorisez votre compte : connectez votre compte Mailchimp pour permettre à QUANTI: d'accéder à vos données
* Informations du connecteur
  1. Connector Name : donnez un nom à votre connecteur. Il doit être unique.
  2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
* Sélectionnez les requêtes : vous pouvez sélectionner les requêtes prédéfinies que vous souhaitez synchroniser.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 5 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Campaigns history

Table contenant la configuration complète et les métadonnées de toutes les campagnes e-mail (newsletters, promotions, tests A/B, RSS). Stocke des attributs tels que le type de campagne, les paramètres d'envoi, les options de suivi, les réglages de personnalisation et les résultats des tests multivariés.

Table: `campaigns_history`

<details>
<summary>Colonnes</summary>

</details>

### Lists history

Contient l'historique des listes/audiences e-mail : coordonnées, paramètres par défaut des campagnes et paramètres d'abonnement.

Table: `lists_history`

<details>
<summary>Colonnes</summary>

</details>

## Tables de faits

### Campaign recipient activity

Enregistre les actions des destinataires sur les campagnes e-mail, dont ouvertures, clics et rebonds, avec horodatages et adresses IP.

Table: `campaigns_recipient_activity`

<details>
<summary>Colonnes</summary>

</details>

### Campaign recipient history

Liste les destinataires ciblés par chaque campagne avec leurs associations de campagne, de membre et de liste.

Table: `campaigns_recipient_history`

<details>
<summary>Colonnes</summary>

</details>

### Members history

Suit le détail des abonnés et leurs listes, dont l'e-mail, la localisation, le statut d'abonnement et les métriques d'engagement.

Table: `members_history`

<details>
<summary>Colonnes</summary>

</details>

<!-- End of the pre-built reports -->
