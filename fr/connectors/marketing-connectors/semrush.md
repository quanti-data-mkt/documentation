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

## Schéma des données

[Voir le schéma sur dbdiagram.io](https://dbdiagram.io/e/6a905637698f76ad5cd2a902/6a905647698f76ad5cd2a9d7)

### Domain Overview : `domain_ranks`

Instantané quotidien de la visibilité Semrush d'un domaine sur l'ensemble des bases de données régionales : rang, mots-clés organiques et payants, trafic et coût.

```mermaid
erDiagram
    domain_ranks {
        date _quanti_date PK
        string database PK
        string domain
        int rank
        int organic_keywords
        int organic_traffic
        float organic_cost
        int adwords_keywords
        int adwords_traffic
        float adwords_cost
        int pla_keywords
        int pla_uniques
    }
```

### Organic Search Keywords : `domain_organic`

Instantané quotidien des mots-clés sur lesquels un domaine est positionné dans les premiers résultats organiques de Google, avec position, volume de recherche, CPC et part de trafic.

```mermaid
erDiagram
    domain_organic {
        date _quanti_date PK
        string phrase PK
        int position
        int previous_position
        int search_volume
        float cpc
        string url
        float traffic_percent
        float traffic_cost_percent
        float competition
        int number_of_results
    }
```

### Organic Competitors : `domain_organic_competitors`

Instantané quotidien des domaines concurrents en recherche organique, avec score de pertinence et mots-clés communs.

```mermaid
erDiagram
    domain_organic_competitors {
        date _quanti_date PK
        string competitor_domain PK
        float competitor_relevance
        int common_keywords
        int organic_keywords
        int organic_traffic
        float organic_cost
        int adwords_keywords
    }
```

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

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://docs.quanti.io

</details>
