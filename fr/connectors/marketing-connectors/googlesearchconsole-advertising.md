---
description: 'Connectez Google Search Console à QUANTI: en suivant notre guide de configuration.'
---

# Google Search Console

<a href="https://dbdiagram.io/e/68555a41f039ec6d36273bf9/685562ddf039ec6d36286cbf" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

La connexion de Google Search Console à QUANTI: nécessite un accès à un compte [Google Search Console](https://search.google.com/search-console?hl=fr) comportant au moins une propriété validée.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion Google

* Cliquez sur **Connect to Google**
* Vous êtes redirigé vers la page d'autorisation de Google
* Connectez-vous avec les identifiants de votre compte Google
* Vérifiez et acceptez les autorisations demandées
* Cliquez sur **Continue** pour accorder l'accès
{% endstep %}

{% step %}
#### Configurez le connecteur

* **Connector Name** : donnez un nom à votre connecteur. Il doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}

{% step %}
#### Sélectionnez le ou les comptes

* Choisissez la ou les propriétés Google Search Console que vous souhaitez synchroniser
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Toutes les tables sont sélectionnées par défaut : vous pouvez désélectionner celles dont vous n'avez pas besoin
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window), puis cliquez sur **Save**
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activer la synchronisation automatique, pour des synchronisations récurrentes selon vos paramètres, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancer immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 14 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="info" %}
`site_report_by_page` et `site_report_by_site` partagent les mêmes dimensions mais utilisent des méthodes d'agrégation différentes (`byPage` et `byProperty`). Google calcule les métriques différemment entre les deux : les totaux peuvent varier légèrement pour une même date et les mêmes filtres.
{% endhint %}

{% hint style="info" %}
`keyword_site_report_by_page` et `keyword_site_report_by_site` partagent les mêmes dimensions mais utilisent des méthodes d'agrégation différentes. La remarque sur les écarts de métriques faite pour les rapports de site ci-dessus s'applique ici aussi.
{% endhint %}

## Tables de dimensions

### Sitemap

Métadonnées et statut des fichiers sitemap.

Table: `sitemap`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `last_downloaded` | TIMESTAMP | Date du dernier téléchargement |
| `last_submitted` | TIMESTAMP | Date de la dernière soumission |
| `path` (clé) | STRING | Chemin du sitemap |
| `site` (clé) | STRING | URL du site |
| `type` | STRING | Type de sitemap |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `submitted` | INTEGER | Nombre d'URL soumises |
| `indexed` | INTEGER | Nombre d'URL indexées |

</details>

## Tables de faits

### Discover Stats

Métriques quotidiennes de performance Google Discover (clics, impressions, CTR).

Table: `discover_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `site` (clé) | STRING | URL de la propriété Search Console |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics depuis Google Discover |
| `impressions` | FLOAT | Nombre d'apparitions de la page dans les flux Google Discover |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |

</details>

### Discover Stats By Country

Métriques quotidiennes de performance Google Discover par pays (clics, impressions, CTR).

Table: `discover_report_by_country`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `site` (clé) | STRING | URL de la propriété Search Console |
| `country` (clé) | STRING | Code pays ISO |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics depuis Google Discover |
| `impressions` | FLOAT | Nombre d'apparitions de la page dans les flux Google Discover |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |

</details>

### Discover Stats By Page

Métriques quotidiennes de performance Google Discover par page (clics, impressions, CTR).

Table: `discover_report_by_page`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `site` (clé) | STRING | URL de la propriété Search Console |
| `page` (clé) | STRING | URL de la page |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics depuis Google Discover |
| `impressions` | FLOAT | Nombre d'apparitions de la page dans les flux Google Discover |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |

</details>

### Keyword Page Report

Performance au niveau du mot-clé par page.

Table: `keyword_page_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `search_type` (clé) | STRING | Type de recherche (web, image, video, news, discover, googleNews) |
| `site` (clé) | STRING | URL du site |
| `country` (clé) | STRING | Code pays ISO |
| `device` (clé) | STRING | Type d'appareil (desktop, mobile, tablet) |
| `page` (clé) | STRING | URL de la page |
| `query` (clé) | STRING | Mot-clé de la requête de recherche |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics |
| `impressions` | FLOAT | Nombre d'impressions |
| `ctr` | FLOAT | Taux de clic |
| `position` | FLOAT | Position moyenne |

</details>

### Keyword Report By Page

Mots-clés agrégés par page sur l'ensemble du site.

Table: `keyword_site_report_by_page`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `search_type` (clé) | STRING | Type de recherche (web, image, video, news, discover, googleNews) |
| `site` (clé) | STRING | URL du site |
| `country` (clé) | STRING | Code pays ISO |
| `device` (clé) | STRING | Type d'appareil (desktop, mobile, tablet) |
| `query` (clé) | STRING | Mot-clé de la requête de recherche |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics |
| `impressions` | FLOAT | Nombre d'impressions |
| `ctr` | FLOAT | Taux de clic |
| `position` | FLOAT | Position moyenne |

</details>

### Keyword Report By Site

Mots-clés agrégés au niveau du site.

Table: `keyword_site_report_by_site`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `search_type` (clé) | STRING | Type de recherche (web, image, video, news, discover, googleNews) |
| `site` (clé) | STRING | URL du site |
| `country` (clé) | STRING | Code pays ISO |
| `device` (clé) | STRING | Type d'appareil (desktop, mobile, tablet) |
| `query` (clé) | STRING | Mot-clé de la requête de recherche |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics |
| `impressions` | FLOAT | Nombre d'impressions |
| `ctr` | FLOAT | Taux de clic |
| `position` | FLOAT | Position moyenne |

</details>

### News Stats

Métriques quotidiennes de performance Google News (clics, impressions, CTR, position).

Table: `news_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `site` (clé) | STRING | URL de la propriété Search Console |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics depuis Google News |
| `impressions` | FLOAT | Nombre d'apparitions de la page dans Google News |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |

</details>

### News Stats By Country

Métriques quotidiennes de performance Google News par pays (clics, impressions, CTR, position).

Table: `news_report_by_country`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `site` (clé) | STRING | URL de la propriété Search Console |
| `country` (clé) | STRING | Code pays ISO |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics depuis Google News |
| `impressions` | FLOAT | Nombre d'apparitions de la page dans Google News |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |

</details>

### News Stats By Device

Métriques quotidiennes de performance Google News par appareil (clics, impressions, CTR, position).

Table: `news_report_by_device`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `site` (clé) | STRING | URL de la propriété Search Console |
| `device` (clé) | STRING | Type d'appareil (desktop, mobile, tablet) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics depuis Google News |
| `impressions` | FLOAT | Nombre d'apparitions de la page dans Google News |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |

</details>

### News Stats By Page

Métriques quotidiennes de performance Google News par page (clics, impressions, CTR, position).

Table: `news_report_by_page`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `site` (clé) | STRING | URL de la propriété Search Console |
| `page` (clé) | STRING | URL de la page |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics depuis Google News |
| `impressions` | FLOAT | Nombre d'apparitions de la page dans Google News |
| `ctr` | FLOAT | Taux de clic (clicks / impressions) |

</details>

### Page Report

Données de performances par page.

Table: `page_report`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `search_type` (clé) | STRING | Type de recherche (web, image, video, news, discover, googleNews) |
| `site` (clé) | STRING | URL du site |
| `country` (clé) | STRING | Code pays ISO |
| `device` (clé) | STRING | Type d'appareil (desktop, mobile, tablet) |
| `page` (clé) | STRING | URL de la page |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics |
| `impressions` | FLOAT | Nombre d'impressions |
| `ctr` | FLOAT | Taux de clic |
| `position` | FLOAT | Position moyenne |

</details>

### Site Report By Page

Données au niveau du site ventilées par page.

Table: `site_report_by_page`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `search_type` (clé) | STRING | Type de recherche (web, image, video, news, discover, googleNews) |
| `site` (clé) | STRING | URL du site |
| `country` (clé) | STRING | Code pays ISO |
| `device` (clé) | STRING | Type d'appareil (desktop, mobile, tablet) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics |
| `impressions` | FLOAT | Nombre d'impressions |
| `ctr` | FLOAT | Taux de clic |
| `position` | FLOAT | Position moyenne |

</details>

### Site Report By Site

Performances globales au niveau du site.

Table: `site_report_by_site`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des données |
| `search_type` (clé) | STRING | Type de recherche (web, image, video, news, discover, googleNews) |
| `site` (clé) | STRING | URL du site |
| `country` (clé) | STRING | Code pays ISO |
| `device` (clé) | STRING | Type d'appareil (desktop, mobile, tablet) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | FLOAT | Nombre de clics |
| `impressions` | FLOAT | Nombre d'impressions |
| `ctr` | FLOAT | Taux de clic |
| `position` | FLOAT | Position moyenne |

</details>

<!-- End of the pre-built reports -->

## Remarques

* **Délai de disponibilité des données** : les données Google Search Console sont généralement disponibles avec un **délai de 2 à 3 jours**. Les jours les plus récents ne sont pas alimentés immédiatement après une synchronisation : c'est une limite de l'API Google. Il est recommandé de configurer une **fenêtre de rattrapage d'au moins 3 jours** pour récupérer des données complètes et finalisées.
* **Pas de données en temps réel ni de données fraîches via l'API** : l'API Search Analytics ne renvoie que des **données finalisées**. Les « données fraîches » disponibles dans l'interface web de Google Search Console (y compris la vue sur 24 heures) ne sont pas exposées par l'API et ne sont donc pas disponibles dans QUANTI: non plus.
* **Les données peuvent changer rétroactivement** : les données des derniers jours avant finalisation peuvent légèrement changer pendant que Google poursuit son traitement. C'est un comportement attendu : la fenêtre de rattrapage garantit que ces jours sont resynchronisés et mis à jour automatiquement.
* **Agrégation `byPage` et `byProperty`** : Google calcule les métriques différemment selon le type d'agrégation. Les tables `byPage` et `byProperty` peuvent afficher, pour une même date et les mêmes dimensions, des chiffres légèrement différents pour les clics, les impressions et la position. Reportez-vous à la [documentation de Google](https://support.google.com/webmasters/answer/6155685) pour savoir comment chaque méthode calcule les données.
* **Limite de l'historique** : l'API Search Analytics fournit jusqu'à **16 mois** d'historique.
* **Limites de débit de l'API** : Google applique des quotas aux requêtes API. QUANTI: gère automatiquement ces limites pour garantir une extraction fiable des données.
