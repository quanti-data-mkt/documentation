---
description: 'Connectez Semrush à QUANTI: en suivant notre guide de configuration.'
---

# Semrush

{% hint style="info" %}
Le connecteur Semrush est actuellement en **bêta**. Contactez votre CSM pour l'activer sur votre projet.
{% endhint %}

## Vue d'ensemble

Le connecteur Semrush récupère les données de visibilité SEO depuis la [Semrush Analytics API](https://developer.semrush.com/api/) : positions des mots-clés organiques, estimations de trafic et analyse des concurrents, pour un seul domaine.

## Prérequis

Avant de configurer le connecteur Semrush, vérifiez que vous disposez des éléments suivants :

* Un **compte Semrush** avec l'accès à l'API activé
* Votre **clé API Semrush**, disponible dans _Subscription info → API units_ de votre tableau de bord Semrush
* Le **domaine à analyser** (sans protocole, par exemple `example.com`)

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez votre connexion Semrush**

Saisissez vos identifiants Semrush pour autoriser QUANTI: à interroger l'API en votre nom :

* **API Key** : votre clé API Semrush, disponible dans _Subscription info → API units_
* **Domain** : le domaine à analyser, sans protocole (par exemple `example.com`). Tous les rapports portent sur ce domaine
* **Regional database** _(facultatif)_ : le code de la base de données régionale Semrush pour les rapports portant sur une seule base (par exemple `us`, `fr`, `uk` ; valeur par défaut : `us`)

Cliquez sur **Next**
{% endstep %}

{% step %}
**Choisissez les rapports**

Sélectionnez les rapports Semrush à synchroniser dans BigQuery :

* **Domain Overview (All Databases)** : instantané quotidien de la visibilité sur l'ensemble des bases de données régionales
* **Organic Search Keywords** : rapport quotidien des positions des mots-clés, avec positions, volume de recherche et part de trafic
* **Organic Competitors** : paysage concurrentiel quotidien, avec mots-clés communs et estimations de trafic

{% hint style="info" %}
Vous pouvez activer plusieurs rapports dans un même connecteur. Chaque rapport crée sa propre table BigQuery.
{% endhint %}

Cliquez sur **Next**
{% endstep %}

{% step %}
**Finalisez la configuration**

* Définissez le nom de votre connecteur et le dataset BigQuery
* Enregistrez vos paramètres de synchronisation
* Vous pouvez maintenant activer la synchronisation automatique ou lancer manuellement une première synchronisation
{% endstep %}
{% endstepper %}

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Domain Overview (All Databases)

Instantané quotidien de la visibilité Semrush d'un domaine sur toutes les bases régionales : rang, mots-clés naturels et payants, trafic et coût. Suivre dans le temps l'empreinte SEO/SEA globale d'un domaine sur Semrush et comparer sa visibilité entre les bases de données régionales.

Table: `domain_ranks`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `database` (clé) | STRING | Code de la base de données régionale Semrush (par ex. us, fr, uk). |
| `domain` | STRING | Domaine analysé. |
| `rank` | INTEGER | Rang Semrush du domaine dans la base de données régionale indiquée. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `organic_keywords` | INTEGER | Nombre de mots-clés sur lesquels le domaine est classé en recherche naturelle. |
| `organic_traffic` | INTEGER | Trafic de recherche naturelle mensuel estimé vers le domaine. |
| `organic_cost` | FLOAT | Valeur monétaire estimée du trafic naturel du domaine. |
| `adwords_keywords` | INTEGER | Nombre de mots-clés achetés par le domaine en recherche payante. |
| `adwords_traffic` | INTEGER | Trafic de recherche payante mensuel estimé vers le domaine. |
| `adwords_cost` | FLOAT | Budget mensuel estimé de recherche payante du domaine. |
| `pla_keywords` | INTEGER | Nombre de mots-clés que le domaine promeut via des Product Listing Ads. |
| `pla_uniques` | INTEGER | Nombre de Product Listing Ads uniques pour le domaine. |

</details>

### Organic Competitors

Instantané quotidien des domaines concurrents du domaine analysé en recherche naturelle, avec pertinence et mots-clés communs. Cartographier le paysage concurrentiel organique d'un domaine : identifier les concurrents, les mots-clés communs et leur poids en trafic.

Table: `domain_organic_competitors`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `competitor_domain` (clé) | STRING | Domaine concurrent en recherche organique. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `competitor_relevance` | FLOAT | Niveau de concurrence entre le domaine analysé et le concurrent (0-1). |
| `common_keywords` | INTEGER | Nombre de mots-clés sur lesquels les deux domaines sont classés en recherche naturelle. |
| `organic_keywords` | INTEGER | Nombre total de mots-clés organiques sur lesquels le concurrent est positionné. |
| `organic_traffic` | INTEGER | Trafic naturel mensuel estimé du concurrent. |
| `organic_cost` | FLOAT | Valeur monétaire estimée du trafic naturel du concurrent. |
| `adwords_keywords` | INTEGER | Nombre de mots-clés payants achetés par le concurrent en recherche payante. |

</details>

### Organic Search Keywords

Instantané quotidien des mots-clés pour lesquels un domaine se classe dans les meilleurs résultats naturels de Google, avec position, volume de recherche, CPC et part de trafic. Suivre le portefeuille de mots-clés organiques d'un domaine : positions, volume de recherche et part de trafic, pour piloter la stratégie SEO.

Table: `domain_organic`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `phrase` (clé) | STRING | Expression de mot-clé sur laquelle le domaine est positionné. |
| `position` | INTEGER | Position actuelle du domaine dans les résultats naturels pour le mot-clé. |
| `previous_position` | INTEGER | Position du domaine pour le mot-clé sur la période précédente. |
| `url` | STRING | URL du domaine classée pour le mot-clé. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `search_volume` | INTEGER | Nombre moyen de recherches mensuelles pour le mot-clé. |
| `cpc` | FLOAT | Coût par clic moyen du mot-clé en search payant. |
| `traffic_percent` | FLOAT | Part du trafic organique du domaine générée par ce mot-clé (%). |
| `traffic_cost_percent` | FLOAT | Part du coût du trafic organique du domaine générée par ce mot-clé (%). |
| `competition` | FLOAT | Densité concurrentielle des annonceurs enchérissant sur le mot-clé (0-1). |
| `number_of_results` | INTEGER | Nombre de résultats naturels renvoyés par le moteur de recherche pour le mot-clé. |

</details>

<!-- End of the pre-built reports -->

## Planification

* **Fréquence** : quotidienne ou hebdomadaire (quotidienne recommandée pour suivre les changements de position)
* **Fenêtre de rattrapage (lookback window)** : 1, 3, 5, 7, 14 ou 30 jours (valeur par défaut : 7 jours)
* **Données historiques** : jusqu'à 3 ans. Chargement par tranches de 3, 6 ou 12 mois, ou avec une plage de dates personnalisée

## Notes

* **Un domaine par connecteur** : chaque instance de connecteur analyse un seul domaine. Créez plusieurs connecteurs pour suivre plusieurs domaines.
* **Consommation d'unités API** : chaque synchronisation consomme des unités API Semrush. Suivez votre consommation dans _Subscription info → API units_.
* **Base de données régionale** : le champ `database` de `domain_ranks` indique à quelle base de données régionale Semrush la ligne appartient. L'identifiant facultatif limite les rapports portant sur une seule base à une région précise ; s'il est laissé vide, `us` est utilisé.
* **Limite d'affichage** : les rapports sur les mots-clés organiques et les concurrents renvoient jusqu'à 1 000 lignes par date de synchronisation.

## Dépannage

<details>

<summary>Erreur d'authentification / clé API invalide</summary>

* Vérifiez que votre clé API est correcte et active dans votre compte Semrush
* Assurez-vous que votre abonnement Semrush inclut l'accès à l'API (les unités API doivent être > 0)

</details>

<details>

<summary>Aucune donnée renvoyée</summary>

* Vérifiez que le domaine est saisi sans protocole (`example.com`, et non `https://example.com`)
* Vérifiez que le domaine existe dans la base de données régionale Semrush sélectionnée
* Assurez-vous que votre offre Semrush inclut l'accès au type de rapport demandé

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>
