---
description: 'Connectez Google Ads à QUANTI: en suivant notre guide de configuration.'
---

# Google Ads

<a href="https://dbdiagram.io/e/67a6375d263d6cf9a069bf46/67a63980263d6cf9a069f135" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Google Ads à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Accès à un compte Google Ads** : vous devez avoir accès à un compte [Google Ads](https://ads.google.com/) avec les autorisations appropriées
* **Customer ID** : votre numéro client Google Ads (affiché dans l'angle supérieur droit de votre interface Google Ads)
* **Accès Admin ou Standard** : des autorisations suffisantes pour autoriser des applications tierces

### Trouver votre Customer ID

{% stepper %}
{% step %}
Connectez-vous à votre [compte Google Ads](https://ads.google.com/nav/login)
{% endstep %}

{% step %}
Dans l'angle supérieur droit de votre compte, vous verrez un numéro à 10 chiffres (format : XXX-XXX-XXXX)
{% endstep %}

{% step %}
Il s'agit de votre Customer ID Google Ads : notez-le pour la configuration
{% endstep %}
{% endstepper %}

<figure><img src="../../.gitbook/assets/image (11).png" alt="Emplacement du Customer ID Google Ads"><figcaption></figcaption></figure>

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion Google

* Cliquez sur **Connect to Google Ads**
* Vous serez redirigé vers la page d'autorisation de Google
* Connectez-vous avec les identifiants de votre compte Google
* Passez en revue les autorisations demandées et acceptez-les pour permettre à QUANTI: d'accéder à vos données Google Ads
* Cliquez sur **Allow** pour accorder l'accès
{% endstep %}

{% step %}
#### Configurez le connecteur

* **Connector Name** : saisissez un nom unique pour ce connecteur (par exemple "Google Ads - Brand Campaign")
* **Dataset ID** : définissez l'identifiant du dataset BigQuery où les données seront stockées (il sera créé automatiquement s'il n'existe pas)
* **Customer ID** : saisissez votre Customer ID Google Ads (numéro à 10 chiffres, sans tirets)
{% endstep %}

{% step %}
#### Sélectionnez les comptes

* Passez en revue la liste des comptes Google Ads accessibles avec vos identifiants
* Sélectionnez le ou les comptes que vous souhaitez synchroniser
* Vous pouvez connecter plusieurs comptes en créant des connecteurs distincts
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Tous les rapports sont sélectionnés par défaut : vous pouvez désélectionner ceux dont vous n'avez pas besoin
* Recommandé : conservez tous les rapports activés pour une analyse complète de vos campagnes
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Créez les rapports

Sélectionnez les pre-built reports que vous souhaitez activer, et/ou créez vos propres rapports personnalisés. Pour vous aider à configurer des rapports personnalisés, reportez-vous au chapitre **Rapports personnalisés** ci-dessous.
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Pour la première synchronisation, vous avez les options suivantes :
  * Activer la synchronisation automatique, pour des synchronisations récurrentes selon vos paramètres de synchronisation, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancer immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation, puis rendez-vous dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

## Pre-built reports

#### Tables de dimensions

Ces tables retracent l'évolution dans le temps de la structure et de la configuration de votre compte Google Ads. Elles permettent de disposer de pistes d'audit et d'analyser l'effet des changements de paramètres sur la performance au fil du temps.

* **Account History** : configuration et paramètres au niveau du compte, dont la devise, le fuseau horaire, le statut du marquage automatique, le score d'optimisation et les relations avec les comptes administrateur. Indique si le compte est un compte de test, le statut d'éligibilité au paiement et les modèles de suivi d'URL. Indispensable pour la gestion multicompte et les pistes d'audit de configuration.
* **Campaign History** : historique de la configuration des campagnes, dont le statut (activée, mise en veille, supprimée), le statut de diffusion, les dates de campagne, le type de canal publicitaire (Search, Display, Video, Shopping, etc.), les sous-types de canal, les scores d'optimisation, les paramètres d'expérimentation, les modes de paiement, les modèles de suivi d'URL, les limites de fréquence et les paramètres de brand safety vidéo. Permet d'analyser l'évolution des campagnes et de suivre les tests A/B.
* **Ad Group History** : configuration des groupes d'annonces, dont le statut, le type (search standard, display standard, etc.), le mode de rotation des annonces, les paramètres de ciblage optimisé, les dimensions d'enchères personnalisées display, les restrictions de ciblage, les modèles de suivi d'URL et les relations avec le groupe d'annonces de base des expérimentations. Retrace l'évolution des paramètres des groupes d'annonces dans le temps pour l'analyse d'optimisation.
* **Ad History** : historique de chaque création publicitaire, dont le type d'annonce (annonce textuelle, annonce responsive sur le Réseau de Recherche, etc.), le statut, le statut d'approbation et d'examen au regard des règles, les actions à mener pour la conformité, les indicateurs d'annonces gérées par le système, les préférences d'appareil, les URL à afficher, les URL finales (ordinateur, mobile, application), les suffixes d'URL, les modèles de suivi et les collections d'URL. Essentiel pour analyser la performance des créations et surveiller la conformité aux règles.
* **Campaign Change History** : événements de modification au niveau des campagnes, issus de l'API d'historique des modifications Google Ads. Enregistre chaque modification apportée aux campagnes : changements de budget, mises à jour de la stratégie d'enchères, ajustements du CPA ou du ROAS cible, changements de statut. Chaque ligne comprend le type d'opération (ADD, SET, REMOVE), la liste des champs modifiés, l'ancien et le nouvel état de la ressource (en JSON) et l'utilisateur ou le type de client à l'origine de la modification. Permet de corréler les changements de configuration des campagnes avec les métriques de performance.
* **Ad Group Change History** : événements de modification au niveau des groupes d'annonces, issus de l'API d'historique des modifications Google Ads. Enregistre chaque modification apportée aux groupes d'annonces : changements d'enchères, mises à jour de statut, modifications du ciblage, ajustements des enchères au CPC. Même structure que Campaign Change History, avec les identifiants de campagne et de groupe d'annonces. Permet de corréler les changements de configuration des groupes d'annonces avec les métriques de performance.
* **Ad Change History** : événements de modification au niveau des annonces, issus de l'API d'historique des modifications Google Ads. Enregistre chaque modification apportée aux annonces : mises à jour des créations, changements de statut, mises à jour de l'examen au regard des règles, changements d'URL. La plus granulaire des trois tables d'historique des modifications, qui ajoute `ad_id` à la clé composite. Essentiel pour suivre les itérations créatives et corréler les changements de création avec les variations de performance.
* **Criterion** : critères de ciblage au niveau du groupe d'annonces, dont les mots-clés, les audiences, les emplacements, les thèmes et les autres méthodes de ciblage. Contient la configuration détaillée des critères, dont le type, le texte, le type de correspondance (pour les mots-clés), les ajustements d'enchères, le statut, les niveaux de qualité, les URL finales, les modèles de suivi et les informations sur les listes d'utilisateurs. Indispensable pour comprendre ce qui déclenche la diffusion des annonces et pour optimiser les stratégies de ciblage.
* **Shopping Product** : catalogue de produits Shopping avec le statut d'éligibilité et le suivi des problèmes. Comprend l'identifiant de l'article, le compte Merchant Center, le canal (en ligne ou en magasin), la langue, le statut (éligible, non éligible), le titre, la marque, les catégories de la taxonomie Google (jusqu'à 5 niveaux), les types de produits définis par le marchand, l'état et les attributs personnalisés (de 0 à 4). Utile pour repérer les problèmes de produits et les possibilités d'optimisation. ⚠️ Table de dimensions volumineuse : utilisez des requêtes filtrées par date et évitez le MERGE sur la table entière.

#### Tables de métriques

Ce sont les tables de performance essentielles, qui fournissent des métriques quotidiennes à différents niveaux d'agrégation. Elles constituent la base de l'analyse standard de la performance des campagnes.

* **Ad Stats** : métriques quotidiennes de performance publicitaire au niveau de l'annonce, dont les impressions, les clics, le coût (en micros), les conversions, la valeur de conversion, les interactions, les conversions après affichage et les métriques Active View (impressions visibles, mesurabilité, pourcentages de visibilité). Segmentées par type d'appareil (ordinateur, mobile, tablette) et par type de réseau publicitaire (Search, Display, YouTube). Indispensable pour analyser la performance de chaque création publicitaire et les répartitions par appareil et par réseau. Comprend les types d'événements d'interaction pour comprendre les schémas d'engagement.
* **Ad Conversions** : données de conversion quotidiennes au niveau de l'annonce, ventilées par type d'action de conversion. Contient le nom de ressource de l'action de conversion, la catégorie (achat, lead, inscription, etc.), le nom de l'action, le nombre de conversions, les valeurs de conversion, toutes les conversions (y compris multi-appareils) et les conversions après affichage. Utilise l'attribution de la plateforme Google Ads (par défaut 30 jours après le clic). Essentiel pour comprendre quelles annonces génèrent tel ou tel type de conversion et pour calculer le ROI par action de conversion. Permet d'analyser à la fois les événements de conversion en ligne issus des balises Google Ads et les conversions hors ligne importées via les événements hors ligne.
* **Campaign Stats** : métriques quotidiennes de performance au niveau de la campagne, agrégées sur l'ensemble des groupes d'annonces et des annonces. Comprend les impressions, les clics, le coût, les conversions, la valeur de conversion, les interactions, les conversions après affichage et les métriques Active View. Segmentées par appareil et par type de réseau publicitaire. Donne une vue d'ensemble de la performance des campagnes pour analyser rapidement leur diffusion, suivre les dépenses et faire des comparaisons d'une année sur l'autre. Bien adapté aux tableaux de bord de direction et à la gestion des budgets au niveau de la campagne.
* **Campaign Conversions** : métriques de conversion quotidiennes au niveau de la campagne, ventilées par action de conversion. Contient les mêmes détails sur les actions de conversion que les conversions par annonce (nom de l'action, catégorie, nombres, valeurs), mais agrégés au niveau de la campagne. Permet de comparer rapidement les campagnes qui génèrent les actions de conversion les plus précieuses et d'analyser le ROI par campagne. Utile pour décider de l'allocation des budgets d'après la performance de conversion plutôt que d'après les seuls clics ou impressions.
* **Search Term Stats** : requêtes de recherche réelles des utilisateurs qui ont déclenché vos annonces. Contient les termes de recherche exacts (et pas seulement les mots-clés correspondants), le type de correspondance utilisé, le statut du terme de recherche (ajouté comme mot-clé, exclu ou aucun), les impressions, les clics, le coût, les conversions, le CTR, le CPC moyen, les taux de conversion, les métriques de position (pourcentages d'impressions en première position absolue et en haut de page) et les conversions après affichage. Essentiel pour explorer les requêtes de recherche, découvrir des mots-clés à exclure et comprendre l'intention des utilisateurs par rapport au ciblage par mots-clés.
* **Audience Stats** : métriques de performance segmentées par ciblage d'audience. Comprend les noms de ressource des audiences, le détail des listes d'utilisateurs, les identifiants de critère, les informations sur les audiences combinées, les audiences d'affinité ou d'intention personnalisées, les segments démographiques (âge, genre, revenu, statut parental) et les métriques de performance standard. Permet d'analyser quels segments d'audience obtiennent les meilleurs résultats et le meilleur ROI, par ciblage démographique ou comportemental.
* **Keyword Stats** : performance complète au niveau du mot-clé, dont le texte du mot-clé, le type de correspondance (large, expression, exact), le statut d'approbation, les composantes du niveau de qualité (niveau de qualité, pertinence de l'annonce, expérience sur la page de destination, CTR attendu), les estimations de CPC pour la première page, les estimations de CPC pour le haut de page, les niveaux de qualité historiques, les métriques de taux d'impressions sur le Réseau de Recherche, les taux d'impressions perdues à cause du budget, les taux d'impressions perdues à cause du classement, le pourcentage d'impressions en première position absolue, le pourcentage d'impressions en haut de page et toutes les métriques de performance standard. Indispensable pour l'optimisation des mots-clés, la gestion des enchères et l'amélioration du niveau de qualité.
* **Age Range Stats** : métriques de performance quotidiennes ventilées par ciblage par tranche d'âge (18-24, 25-34, 35-44, 45-54, 55-64, 65+, indéterminé) au niveau du groupe d'annonces. Comprend les impressions, les clics, le coût (micros), les conversions et la valeur de conversion. Utile pour optimiser les ajustements d'enchères et l'allocation des budgets entre tranches d'âge.
* **Gender Stats** : métriques de performance quotidiennes ventilées par ciblage par genre (homme, femme, indéterminé) au niveau du groupe d'annonces. Comprend les impressions, les clics, le coût (micros), les conversions et la valeur de conversion. Permet d'analyser les écarts de performance selon le genre pour affiner les stratégies de ciblage.
* **Landing Page View** : métriques de performance quotidiennes des pages de destination, segmentées par URL, appareil et type de réseau publicitaire. Comprend les métriques de trafic standard (impressions, clics, coût, conversions) ainsi que des indicateurs de qualité de la page : score de vitesse sur mobile (de 1 à 100), pourcentage de clics sur des pages adaptées aux mobiles et pourcentage de clics sur des pages AMP valides. Utile pour repérer les pages de destination peu performantes et prioriser les améliorations d'expérience utilisateur.
* **Product Group View** : métriques de performance quotidiennes des groupes de fiches produit dans les campagnes Shopping. Segmentées par campagne, groupe d'annonces, critère et type de groupe de fiches (subdivision ou unité). Comprend les impressions, les clics, le coût (micros), les conversions, la valeur de conversion, toutes les conversions, le CTR et le CPC moyen. Utile pour optimiser les enchères des groupes de produits et la structure des campagnes Shopping.
* **Asset Group Product Group View** : métriques de performance quotidiennes du ciblage de produits dans les campagnes Performance Max, au niveau du groupe d'assets et du filtre de groupe de fiches. Comprend les impressions, les clics, le coût (micros), les conversions, la valeur de conversion et toutes les conversions. Permet d'analyser finement quels groupes de produits sont les plus performants au sein des groupes d'assets PMax.
* **Shopping Performance View** : métriques de performance des campagnes Shopping agrégées au niveau du produit. Comprend les attributs du produit (identifiant de l'article, titre, marque, catégorie, étiquettes personnalisées, état, canal, langue, pays) ainsi que les métriques de performance standard (impressions, clics, coût, conversions, valeur de conversion, toutes les conversions). Indispensable pour repérer les produits les plus performants et optimiser le flux de produits et les stratégies d'enchères.

***

<a href="https://dbdiagram.io/e/67a6375d263d6cf9a069bf46/67a63980263d6cf9a069f135" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Rapports personnalisés

{% stepper %}
{% step %}
#### Récupérez les noms de vos champs dans l'explorateur Google Ads Query Language

Le moyen le plus simple d'identifier les noms de champs et les types de rapports attendus par l'API Google Ads est d'utiliser le **[Google Ads Query Builder](https://developers.google.com/google-ads/api/docs/developer-toolkit/gaa-query-builder)**.

Cet outil est la référence officielle de Google pour construire des requêtes d'API. Il vous permet de :

* Parcourir tous les **types de rapports** disponibles (appelés _resources_ dans l'API Google Ads), tels que `campaign`, `ad_group`, `search_term_view`, `keyword_view`, `shopping_performance_view`, etc.
* Explorer les **champs**, les **métriques** et les **segments** disponibles pour chaque ressource, avec leur nom d'API exact
* Vérifier la **compatibilité des champs** : l'explorateur signale quels champs peuvent être combinés dans une même requête
* Générer une **requête GAQL** complète, qui vous servira de référence pour remplir, dans QUANTI:, votre configuration JSON

**Comment l'utiliser :**

1. Rendez-vous sur [developers.google.com/google-ads/api/docs/developer-toolkit/gaa-query-builder](https://developers.google.com/google-ads/api/docs/developer-toolkit/gaa-query-builder)
2. Sélectionnez une **resource** dans le panneau de gauche (par exemple `campaign` pour des données au niveau de la campagne, `ad_group_ad` pour des données au niveau de l'annonce)
3. Parcourez les champs disponibles et cochez ceux que vous souhaitez récupérer : l'explorateur vous avertit si deux champs sont incompatibles
4. Notez :
   * Le **nom de la ressource** → il alimentera le champ `report` de votre JSON
   * Les **noms des champs sélectionnés** (au format `resource.field_name`) → ils alimenteront la valeur `fields` de votre JSON
   * Les éventuelles conditions de **filtre ou de tri** que vous souhaitez appliquer

{% hint style="info" %}
Les noms de champs suivent le format `resource.attribute`. Par exemple, pour la ressource `campaign` : `campaign.name`, `campaign.status`, `metrics.impressions`, `metrics.clicks`, `metrics.cost_micros`, `segments.date`.
{% endhint %}
{% endstep %}

{% step %}
#### Configurez la requête du rapport personnalisé

Dans QUANTI:, à l'étape **Create reports**, cliquez sur **Add custom report**. Une fenêtre s'ouvre, avec deux étapes : **Query** et **Schema**.

À l'étape **Query** :

* Donnez un nom à votre rapport dans le champ **Query name** : ce nom deviendra le nom de la table dans votre data warehouse

{% hint style="danger" %}
Le nom choisi pour votre rapport personnalisé est celui qui nomme votre table dans le data warehouse.
{% endhint %}

* Remplissez le champ **Query configuration (JSON)** avec la structure suivante :

```json
{
  "report": "",
  "fields": "",
  "filters": [],
  "sorts": []
}
```

* **`report`** _(obligatoire)_ : le nom de la ressource de l'API Google Ads, tel qu'identifié dans l'explorateur GAQL (par exemple `"campaign"`, `"ad_group_ad"`, `"search_term_view"`).
* **`fields`** _(obligatoire)_ : une chaîne de noms de champs séparés par des virgules, copiés depuis l'explorateur GAQL.\
  Exemple : `"fields": "campaign.id, campaign.name, metrics.impressions, metrics.clicks, metrics.cost_micros, segments.date"`
* **`filters`** _(facultatif)_ : un tableau de conditions de filtre pour restreindre les données renvoyées. Chaque filtre est un objet avec `field`, `operator` et `value`.\
  Exemple : `"filters": [{"field": "campaign.status", "operator": "EQUALS", "value": "ENABLED"}]`\
  Peut rester un tableau vide `[]` si aucun filtre n'est nécessaire.
* **`sorts`** _(facultatif)_ : un tableau de conditions de tri. Chaque tri est un objet avec `field` et `order` (`ASC` ou `DESC`).\
  Exemple : `"sorts": [{"field": "metrics.impressions", "order": "DESC"}]`\
  Peut rester un tableau vide `[]`.

Une fois votre JSON rempli, cliquez sur **Next**.
{% endstep %}

{% step %}
#### Mappez vos champs (Schema)

La deuxième étape de la fenêtre est le mappage **Schema**. QUANTI: déduit le type de chaque champ et les affiche dans un tableau.

Pour chaque champ, vous pouvez :

* Ajuster le **Type** (STRING, INTEGER, FLOAT, etc.)
* Cocher **Unique identifiers** pour indiquer que le champ fait partie de la clé primaire : cela doit inclure tous les champs de dimension de votre rapport (par exemple `campaign.id`, `ad_group.id`, `segments.date`), car ils forment ensemble l'identifiant unique de chaque ligne
* Cocher **Metric** pour signaler qu'un champ est une métrique numérique

Une fois tous les champs correctement mappés, cliquez sur **Save** pour créer la table du rapport personnalisé.
{% endstep %}
{% endstepper %}

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte Google dispose des autorisations nécessaires sur le compte Google Ads
* Vérifiez que le Customer ID est saisi correctement (10 chiffres, sans tirets)
* Assurez-vous que votre compte n'est ni suspendu ni restreint
* Essayez de déconnecter puis de reconnecter l'autorisation Google

</details>

<details>

<summary>Données manquantes</summary>

* Certaines métriques peuvent ne pas être disponibles pour tous les types de campagnes (par exemple, le niveau de qualité ne s'applique qu'aux campagnes Search)
* Les données historiques de plus de 2 ans peuvent ne pas être disponibles
* Les campagnes, groupes d'annonces ou annonces supprimés peuvent ne pas apparaître dans les tables d'historique, selon les paramètres de synchronisation
* Les données des brouillons ou des expérimentations peuvent n'être que partiellement disponibles

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [https://docs.quanti.io](https://docs.quanti.io/)

</details>
