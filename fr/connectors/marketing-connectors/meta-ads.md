---
description: 'Connectez Meta à QUANTI: en suivant notre guide de configuration.'
---

# Meta Ads

<a href="https://dbdiagram.io/e/65c0ca08ac844320ae7740d3/67a5e256263d6cf9a06049b8" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Facebook Ads à QUANTI:, vous avez besoin des éléments suivants :

Un compte **Meta Ads Manager** actif disposant des autorisations suivantes pour les comptes que vous souhaitez synchroniser :

* Une autorisation `ads_read` pour synchroniser les informations des rapports publicitaires de tous les comptes publicitaires que vous possédez ou auxquels cette autorisation vous donne accès.
* Une autorisation `ads_management` pour synchroniser les métadonnées des comptes publicitaires. Cette autorisation demande aussi les champs `id` et `account_timezone` des comptes publicitaires. Le champ `account_timezone` est nécessaire pour enregistrer la bonne date de rapport dans la destination.
* Une autorisation `business_management`, obligatoire pour que la configuration aboutisse. Sans cette autorisation, les tests de configuration échouent

Les [breakdowns](https://developers.facebook.com/docs/marketing-api/insights/breakdowns) et les [champs](https://developers.facebook.com/docs/marketing-api/insights) que vous souhaitez synchroniser.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

1. Connectez votre compte Facebook pour autoriser QUANTI: à accéder à vos données
2. Informations du connecteur
   1. Connector Name : nommez votre connecteur. Le nom doit être unique.
   2. Dataset ID : définissez l'ID du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
3. Sélectionnez les comptes à synchroniser.
4. Créez des requêtes : vous pouvez soit sélectionner des requêtes pre-built, soit créer vos propres requêtes personnalisées.

{% hint style="warning" %}
### Expiration du jeton

Les jetons d'authentification des plateformes tierces peuvent expirer pour diverses raisons. D'après la documentation de Meta, les jetons de longue durée sont valables 60 jours. En pratique, toutefois, le comportement des jetons peut être irrégulier : certains se renouvellent automatiquement tandis que d'autres expirent à la date prévue. Une utilisation régulière de l'API réduit généralement le risque d'expiration, sans que cela soit garanti.

Si le renouvellement automatique échoue, les membres du projet reçoivent une notification par e-mail leur demandant de se réauthentifier depuis le tableau de bord du connecteur.
{% endhint %}

***

## Requêtes pre-built

#### Statistiques et conversions

* **ad\_stats** : performances publicitaires au niveau de l'annonce.
* **ad\_conv** : performances de conversion au niveau de l'annonce.
* **adset\_stats** : performances publicitaires au niveau de l'ensemble de publicités (ad set).
* **adset\_conv** : performances de conversion au niveau de l'ensemble de publicités.
* **campaign\_stats** : performances publicitaires au niveau de la campagne.
* **campaign\_conv** : performances de conversion au niveau de la campagne.

#### Tables de dimensions (historique)

* **account\_history** : historique des métadonnées au niveau du compte.
* **creative\_history** : historique des métadonnées au niveau de la création publicitaire.
* **ad\_image\_history** : historique des métadonnées des images publicitaires (URL, dimensions, statut).
* **campaign\_history** : historique des métadonnées au niveau de la campagne.
* **ad\_set\_history** : historique des métadonnées au niveau de l'ensemble de publicités.
* **ad\_history** : historique des métadonnées au niveau de l'annonce.
* **ad\_video\_history** : métadonnées des vidéos publicitaires (miniature, durée, statut) par compte publicitaire.

```mermaid
erDiagram
    ad_video_history {
        string id PK
        string title
        string description
        string picture
        string permalink_url
        float length
        timestamp created_time
        timestamp updated_time
    }
```

#### Breakdowns

* **ad\_stats\_age\_gender** : performances des annonces ventilées par âge et par genre.
* **ad\_conv\_age\_gender** : données de conversion ventilées par âge et par genre.
* **ad\_stats\_country\_region** : performances des annonces ventilées par pays et par région.
* **ad\_conv\_country\_region** : données de conversion ventilées par pays et par région.
* **ad\_stats\_device\_platform\_placement** : performances des annonces ventilées par appareil, plateforme et emplacement.
* **ad\_conv\_device\_platform\_placement** : données de conversion ventilées par appareil, plateforme et emplacement.

{% hint style="warning" %}
Lors d'un chargement de l'historique, les tables account\_history et campaign\_history ignorent la date de début sélectionnée : elles récupèrent toutes les données disponibles depuis la création du compte publicitaire.

À l'inverse, les tables creative\_history, ad\_history et adset\_history ne chargent que les éléments modifiés après la date de début indiquée.

Ce comportement est conçu pour optimiser les performances et réduire les temps de chargement.

Par conséquent, un élément qui n'a pas changé pendant la période sélectionnée n'apparaît pas dans ces tables \_history.

Nous recommandons de lancer deux chargements d'historique distincts :

* Un pour les statistiques de performance des campagnes
* Un autre pour les tables de dimensions (les tables \_history)

Veillez à choisir une date de début suffisamment ancienne pour que tous les éléments pertinents soient bien récupérés.
{% endhint %}

***

<a href="https://dbdiagram.io/e/65c0ca08ac844320ae7740d3/67a5e256263d6cf9a06049b8" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Requête personnalisée</mark>

Les rapports personnalisés vous permettent de construire vos propres requêtes sur la [Meta Ads Insights API](https://developers.facebook.com/docs/marketing-api/insights), avec un contrôle complet sur les champs, les breakdowns et les fenêtres d'attribution collectés. Chaque rapport personnalisé produit une table dédiée dans votre dataset.

Pour valider les combinaisons de champs et de breakdowns avant de les configurer dans QUANTI:, utilisez le [Facebook Graph API Explorer](https://developers.facebook.com/docs/graph-api/guides/explorer/) : il indique quels champs sont compatibles avec quels breakdowns et fait remonter les erreurs avant toute collecte de données.

### Construire un rapport personnalisé

Dans la configuration du connecteur, cliquez sur **Add custom report** et configurez :

* **Fields** : métriques et dimensions de la Meta Insights API (par exemple `impressions`, `spend`, `clicks`, `actions`, `conversions`, `reach`, `frequency`, `cpm`, `cpc`, `ctr`…). La liste complète est disponible dans la [documentation de Meta](https://developers.facebook.com/docs/marketing-api/insights/parameters/v21.0#fields).
* **Breakdowns** : dimensions supplémentaires facultatives selon lesquelles ventiler les résultats (par exemple `age`, `gender`, `country`, `region`, `device_platform`, `publisher_platform`, `impression_device`, `placement`…). Les breakdowns doivent être compatibles avec les champs sélectionnés : le Graph API Explorer signale les combinaisons incompatibles.
* **Level** : granularité du rapport, soit `ad`, `adset`, `campaign` ou `account`.
* **Action attribution windows** : définit la fenêtre de conversion utilisée pour attribuer les actions aux annonces. Voir la section ci-dessous.

### Fenêtres d'attribution des actions

Le paramètre `action_attribution_windows` détermine quelles fenêtres de clic et de vue servent à compter les conversions (`actions`, `conversions`, `action_values`…). Depuis le **12 janvier 2026**, l'Ads Insights API ne renvoie des données que pour les fenêtres suivantes, en cohérence avec Meta Ads Manager :

| Fenêtre | Description |
|---|---|
| `1d_click` | Conversions dans un délai de 1 jour après un clic |
| `7d_click` | Conversions dans un délai de 7 jours après un clic |
| `28d_click` | Conversions dans un délai de 28 jours après un clic |
| `1d_view` | Conversions dans un délai de 1 jour après une vue de l'annonce |
| `1d_ev` | Conversions dans un délai de 1 jour après une vue engagée (vidéo) |

Si aucune fenêtre n'est précisée, Meta applique le paramètre d'attribution de chaque ensemble de publicités.

{% hint style="warning" %}
**`7d_view` et `28d_view` ne renvoient plus de données.** Meta a retiré ces deux fenêtres post-vue de l'Ads Insights API le 12 janvier 2026, pour toutes les campagnes et toutes les versions de l'API. Les rapports personnalisés qui les demandent encore renvoient des valeurs vides pour ces fenêtres. Utilisez `1d_view` ou une fenêtre de clic à la place.
{% endhint %}

{% hint style="info" %}
**Campagnes d'applications iOS 14+** : ces campagnes reposent sur SKAdNetwork d'Apple. Leurs résultats suivent le paramètre d'attribution de l'ensemble de publicités plutôt que les fenêtres demandées via `action_attribution_windows`.
{% endhint %}

Sources :

* [Meta, Ads Insights API Metric Availability Updates (octobre 2025)](https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/)
* [Meta, Marketing API 2025 Out-of-cycle changes](https://developers.facebook.com/docs/marketing-api/out-of-cycle-changes/occ-2025)
* [Meta, Graph API changelog, 19 janvier 2021 (changements iOS 14)](https://developers.facebook.com/docs/graph-api/changelog/non-versioned-changes/jan-19-2021/)

### Paramètres dépréciés

Depuis le **10 juin 2025**, Meta a déprécié les deux paramètres suivants. Ils sont ignorés silencieusement par l'API quelle que soit la valeur transmise : Meta applique désormais automatiquement ses propres valeurs par défaut :

* **`action_report_time`** : Meta utilise désormais automatiquement `mixed` (basé sur l'impression pour les actions sur Meta, basé sur la conversion pour les actions hors Meta). Ce paramètre n'a plus aucun effet.
* **`use_unified_attribution_setting`** : Meta s'aligne désormais automatiquement sur les paramètres d'attribution de l'ensemble de publicités. Ce paramètre n'a plus aucun effet.

Ces paramètres ont été retirés des pre-built reports et de la configuration des rapports personnalisés de QUANTI:. Si vous avez des rapports personnalisés existants qui les incluaient, ils continuent de fonctionner : les paramètres sont simplement ignorés par l'API.
