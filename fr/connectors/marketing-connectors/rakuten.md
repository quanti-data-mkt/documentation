---
title: Rakuten connector
lead: ''
date: 2020-11-16T12:59:39.000Z
lastmod: 2020-11-16T12:59:39.000Z
draft: false
images: []
menu:
  docs:
    parent: prologue
weight: 110
toc: true
description: 'Connectez Rakuten à QUANTI: en suivant notre guide de configuration.'
---

# Rakuten Advertising

<a href="https://dbdiagram.io/e/68371607c07db17e778a23a0/68371711c07db17e778a5f0a" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Rakuten à QUANTI:, vous devez disposer d'un compte [Rakuten Advertising](https://rakutenadvertising.com/fr-fr/?utm_source=quanti.io\&utm_medium=partnership). Dans la dernière version de ce connecteur, vous ne pouvez pas récupérer les données de n'importe quel rapport. Vous devez suivre les étapes ci-dessous, en respectant notamment les champs demandés dans le rapport Rakuten.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

### Créez un rapport Rakuten et trouvez le lien généré

1. Connectez-vous à votre [compte Rakuten](https://auth.rakutenmarketing.com/auth/realms/rakuten-advertising/protocol/openid-connect/auth?client_id=security-admin-console\&redirect_uri=https%3A%2F%2Fauth.rakutenmarketing.com%2Fauth%2Fadmin%2Frakuten-advertising%2Fconsole%2F\&state=0bfc7308-d6d6-411a-a3a2-c858f86852ac\&response_mode=fragment\&response_type=code\&scope=openid\&nonce=37498c3d-5f4c-4dbd-826f-da13d0cb7827\&code_challenge=isEfEnMMx8QHWhWZptlAkdHIxfB3UrcJcjFMuWFf07o\&code_challenge_method=S256).
2.  Cliquez sur l'onglet Reporting > Statistics\
    <br>

    <figure><img src="../../.gitbook/assets/rakuten1.png" alt="Chemin d'accès à l'outil de rapport personnalisé"><figcaption><p>Chemin d'accès à l'outil de rapport personnalisé</p></figcaption></figure>


3.  Cliquez sur le bouton "+ Build a new report"\
    <br>

    <figure><img src="../../.gitbook/assets/rakuten2.png" alt="Créer un nouveau rapport" width="563"><figcaption><p>Créer un nouveau rapport</p></figcaption></figure>


4.  Cliquez sur le bouton "Add and Remove columns" et ajoutez uniquement la liste ci-dessous, dans son intégralité :<br>

    * Transaction Date
    * \# of impressions
    * \# of Clicks
    * \# of orders
    * Gross Commissions
    * Total Commissions
    * Sales
    * Order ID
    * Sub-Publihser ID
    * Sub-Publisher Name
    * Sub-Publisher URL
    * Publisher Group ID
    * Publisher Group Name
    * Publisher ID
    * Publisher Name
    * Publisher URL
    * Offer ID
    * Offer Name
    * Link Id
    * Link Name<br>

    <figure><img src="../../.gitbook/assets/rakuten3.png" alt="Fenêtre &#x22;Add and Remove Columns&#x22;" width="306"><figcaption><p>Fenêtre "Add and Remove Columns"</p></figcaption></figure>


5.  À côté du bouton bleu "View Report", cliquez sur la flèche puis sur "Get API" et copiez l'URL générée.\
    <br>

    <figure><img src="../../.gitbook/assets/rakuten4.png" alt="Chemin d'accès au lien généré"><figcaption><p>Chemin d'accès au lien généré</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/LinkShare-08-01-2025_03_31_PM.png" alt=""><figcaption></figcaption></figure>

### Information importante

Si vous avez plusieurs comptes Rakuten et souhaitez alimenter une table unique, vous devez bien sûr créer plusieurs connecteurs Rakuten, et surtout respecter l'ordre de la liste et les noms des métriques. Vous pouvez modifier l'ordre de la liste en déplaçant les en-têtes de colonnes.\
<br>

<figure><img src="../../.gitbook/assets/rakuten5.png" alt="" width="563"><figcaption></figcaption></figure>

### Finalisez la configuration dans QUANTI:

```bash
//ran-reporting.rakutenmarketing.com/en/reports/[<API-REPORT>]/filters?
date_range=this-month&include_summary=Y&tz=GMT&date_type=transaction&token=[<API-KEY>]
```



1. Dans le formulaire de configuration du connecteur, saisissez le nom de votre choix.
2. Collez la Report key issue de l'URL générée.
3. Collez l'API token issu de l'URL générée.

<figure><img src="../../.gitbook/assets/Quanti-App-08-01-2025_03_29_PM.png" alt=""><figcaption></figcaption></figure>

1. Settings : dans la plupart des cas, vous devrez utiliser&#x20;
   1. Date type : transaction
   2. Timezone : UTC
2. Cliquez sur Save & Test. QUANTI: prend ensuite le relais et synchronise vos données Rakuten.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose un pre-built report : une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Affiliate Report

Rapport de performances d'affiliation Rakuten avec impressions, clics, commandes, commissions et détails des éditeurs. Analyser la performance d'affiliation Rakuten (impressions, clics, commandes, commissions). Comparer la performance par éditeur, offre et lien de suivi.

Table: `affiliate_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `transactionDate` (clé) | DATE | Date du rapport |
| `linkId` (clé) | STRING | ID du lien de suivi |
| `linkName` | STRING | Nom du lien de suivi |
| `offerId` (clé) | INTEGER | ID de l'offre |
| `orderId` (clé) | STRING | ID de la commande |
| `publisherGroupId` (clé) | INTEGER | ID du groupe d'éditeurs |
| `publisherGroupName` | STRING | Nom du groupe d'éditeurs |
| `publisherId` (clé) | INTEGER | ID de l'éditeur |
| `publisherName` | STRING | Nom de l'éditeur |
| `publisherUrl` | STRING | URL de l'éditeur |
| `subPublisherId` (clé) | STRING | ID du sous-éditeur |
| `subPublisherName` | STRING | Nom du sous-éditeur |
| `subPublisherUrl` | STRING | URL du sous-éditeur |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions |
| `clicks` | INTEGER | Nombre de clics |
| `orders` | INTEGER | Nombre de commandes |
| `sales` | FLOAT | Montant des ventes |
| `grossCommissions` | FLOAT | Montant brut des commissions |
| `totalCommission` | FLOAT | Montant total de la commission |

</details>

<!-- End of the pre-built reports -->
