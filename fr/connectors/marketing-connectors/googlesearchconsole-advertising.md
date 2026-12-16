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

## Pre-built reports

### Performances de recherche

**site\_report\_by\_page** : trafic de recherche au niveau du site, avec des métriques agrégées selon la méthode `byPage`. Chaque enregistrement représente un jour pour un pays, un appareil et un type de recherche donnés. Métriques : clics, impressions, CTR, position.

**site\_report\_by\_site** : trafic de recherche au niveau du site, avec des métriques agrégées selon la méthode `byProperty`. Mêmes dimensions que `site_report_by_page`. Métriques : clics, impressions, CTR, position.

{% hint style="info" %}
`site_report_by_page` et `site_report_by_site` partagent les mêmes dimensions mais utilisent des méthodes d'agrégation différentes (`byPage` et `byProperty`). Google calcule les métriques différemment entre les deux : les totaux peuvent varier légèrement pour une même date et les mêmes filtres.
{% endhint %}

**page\_report** : trafic de recherche par page individuelle. Chaque enregistrement montre comment une page précise est apparue dans les résultats de recherche un jour donné. Dimensions : date, type de recherche, site, pays, appareil, page. Métriques : clics, impressions, CTR, position.

**keyword\_site\_report\_by\_page** : trafic de recherche au niveau du mot-clé, à l'échelle du site, agrégé selon la méthode `byPage`. Chaque enregistrement montre comment le site est apparu pour une requête de recherche précise un jour donné. Dimensions : date, type de recherche, site, pays, appareil, requête. Métriques : clics, impressions, CTR, position.

**keyword\_site\_report\_by\_site** : trafic de recherche au niveau du mot-clé, à l'échelle du site, agrégé selon la méthode `byProperty`. Mêmes dimensions que `keyword_site_report_by_page`.

{% hint style="info" %}
`keyword_site_report_by_page` et `keyword_site_report_by_site` partagent les mêmes dimensions mais utilisent des méthodes d'agrégation différentes. La remarque sur les écarts de métriques faite pour les rapports de site ci-dessus s'applique ici aussi.
{% endhint %}

**keyword\_page\_report** : la table de recherche la plus granulaire, avec le trafic au niveau du mot-clé par page individuelle. Chaque enregistrement montre comment une page précise est apparue pour une requête précise un jour donné. Dimensions : date, type de recherche, site, pays, appareil, page, requête. Métriques : clics, impressions, CTR, position.

***

### Discover

**discover\_report** : performances quotidiennes de Google Discover au niveau du site. Discover est le flux de recommandation de contenus de Google : cette table suit l'engagement global sur cette surface. Dimensions : date, site. Métriques : clics, impressions, CTR.

**discover\_report\_by\_country** : performances de Google Discover ventilées par pays. Dimensions : date, site, pays. Métriques : clics, impressions, CTR.

**discover\_report\_by\_page** : performances de Google Discover ventilées par page. Dimensions : date, site, page. Métriques : clics, impressions, CTR.

***

### News

**news\_report** : performances quotidiennes de Google News au niveau du site. Suit la façon dont les contenus apparaissent sur la surface Google News. Dimensions : date, site. Métriques : clics, impressions, CTR.

**news\_report\_by\_country** : performances de Google News ventilées par pays. Dimensions : date, site, pays. Métriques : clics, impressions, CTR.

**news\_report\_by\_device** : performances de Google News ventilées par appareil. Dimensions : date, site, appareil. Métriques : clics, impressions, CTR.

**news\_report\_by\_page** : performances de Google News ventilées par page. Dimensions : date, site, page. Métriques : clics, impressions, CTR.

***

### Sitemap

**sitemap** : table de dimensions contenant les métadonnées des fichiers sitemap. Chaque enregistrement représente un sitemap soumis dans Google Search Console : chemin, type, date de dernière soumission, date de dernier téléchargement, nombre d'URL soumises et d'URL indexées.

***

```mermaid
erDiagram
    site_report_by_page {
        DATE   _quanti_date PK
        STRING search_type PK
        STRING site PK
        STRING country PK
        STRING device PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
        FLOAT  position
    }
    site_report_by_site {
        DATE   _quanti_date PK
        STRING search_type PK
        STRING site PK
        STRING country PK
        STRING device PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
        FLOAT  position
    }
    page_report {
        DATE   _quanti_date PK
        STRING search_type PK
        STRING site PK
        STRING country PK
        STRING device PK
        STRING page PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
        FLOAT  position
    }
    keyword_site_report_by_page {
        DATE   _quanti_date PK
        STRING search_type PK
        STRING site PK
        STRING country PK
        STRING device PK
        STRING query PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
        FLOAT  position
    }
    keyword_site_report_by_site {
        DATE   _quanti_date PK
        STRING search_type PK
        STRING site PK
        STRING country PK
        STRING device PK
        STRING query PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
        FLOAT  position
    }
    keyword_page_report {
        DATE   _quanti_date PK
        STRING search_type PK
        STRING site PK
        STRING country PK
        STRING device PK
        STRING page PK
        STRING query PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
        FLOAT  position
    }
    discover_report {
        DATE   _quanti_date PK
        STRING site PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
    }
    discover_report_by_country {
        DATE   _quanti_date PK
        STRING site PK
        STRING country PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
    }
    discover_report_by_page {
        DATE   _quanti_date PK
        STRING site PK
        STRING page PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
    }
    news_report {
        DATE   _quanti_date PK
        STRING site PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
    }
    news_report_by_country {
        DATE   _quanti_date PK
        STRING site PK
        STRING country PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
    }
    news_report_by_device {
        DATE   _quanti_date PK
        STRING site PK
        STRING device PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
    }
    news_report_by_page {
        DATE   _quanti_date PK
        STRING site PK
        STRING page PK
        FLOAT  clicks
        FLOAT  impressions
        FLOAT  ctr
    }
    sitemap {
        TIMESTAMP _quanti_loaded_at PK
        STRING    path PK
        STRING    site PK
        STRING    type
        TIMESTAMP last_submitted
        TIMESTAMP last_downloaded
        INTEGER   submitted
        INTEGER   indexed
    }

    site_report_by_page    ||--o{ page_report              : "site"
    site_report_by_page    ||--o{ keyword_site_report_by_page : "site"
    keyword_site_report_by_page ||--o{ keyword_page_report : "site"
    discover_report        ||--o{ discover_report_by_country : "site"
    discover_report        ||--o{ discover_report_by_page   : "site"
    news_report            ||--o{ news_report_by_country   : "site"
    news_report            ||--o{ news_report_by_device    : "site"
    news_report            ||--o{ news_report_by_page      : "site"
```

***

<a href="https://dbdiagram.io/e/68555a41f039ec6d36273bf9/685562ddf039ec6d36286cbf" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Remarques

* **Délai de disponibilité des données** : les données Google Search Console sont généralement disponibles avec un **délai de 2 à 3 jours**. Les jours les plus récents ne sont pas alimentés immédiatement après une synchronisation : c'est une limite de l'API Google. Il est recommandé de configurer une **fenêtre de rattrapage d'au moins 3 jours** pour récupérer des données complètes et finalisées.
* **Pas de données en temps réel ni de données fraîches via l'API** : l'API Search Analytics ne renvoie que des **données finalisées**. Les « données fraîches » disponibles dans l'interface web de Google Search Console (y compris la vue sur 24 heures) ne sont pas exposées par l'API et ne sont donc pas disponibles dans QUANTI: non plus.
* **Les données peuvent changer rétroactivement** : les données des derniers jours avant finalisation peuvent légèrement changer pendant que Google poursuit son traitement. C'est un comportement attendu : la fenêtre de rattrapage garantit que ces jours sont resynchronisés et mis à jour automatiquement.
* **Agrégation `byPage` et `byProperty`** : Google calcule les métriques différemment selon le type d'agrégation. Les tables `byPage` et `byProperty` peuvent afficher, pour une même date et les mêmes dimensions, des chiffres légèrement différents pour les clics, les impressions et la position. Reportez-vous à la [documentation de Google](https://support.google.com/webmasters/answer/6155685) pour savoir comment chaque méthode calcule les données.
* **Limite de l'historique** : l'API Search Analytics fournit jusqu'à **16 mois** d'historique.
* **Limites de débit de l'API** : Google applique des quotas aux requêtes API. QUANTI: gère automatiquement ces limites pour garantir une extraction fiable des données.
