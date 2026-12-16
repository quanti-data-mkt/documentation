---
description: 'Créez des vues pré-agrégées de vos données via le serveur MCP QUANTI:, avec votre propre assistant IA'
---

# Aggregation Views

{% hint style="info" %}
Pré-agrégez des données cross-canal dans votre data warehouse, pour accélérer vos analyses ou pour alimenter un envoi vers une plateforme publicitaire. Seul votre propre assistant IA, connecté au serveur MCP QUANTI:, peut créer des vues d'agrégation : demandez-lui d'en construire une pour vous.
{% endhint %}

***

## Prérequis

* Un projet QUANTI: dont le data warehouse est **BigQuery**. Les vues d'agrégation ne sont pas encore disponibles sur les projets Snowflake.
* Le serveur MCP QUANTI: connecté à votre assistant IA. Voir [Configuration du MCP](https://docs.quanti.io/ask-ai/mcp-set-up).
* Pour votre première vue : un emplacement de connecteur libre dans votre offre. La première vue crée le connecteur **Aggregation Views** dans votre projet.

***

## Authentification

Aucune authentification n'est requise. Les vues sont créées dans votre data warehouse avec les identifiants que votre projet QUANTI: utilise déjà.

***

## Instructions de configuration

Ce connecteur n'a pas d'écran de configuration. Votre assistant IA crée chaque vue avec l'outil MCP `create_aggregation_view`.

{% stepper %}
{% step %}
**Connectez le serveur MCP QUANTI:**

Connectez le serveur MCP QUANTI: à votre assistant IA en suivant [Configuration du MCP](https://docs.quanti.io/ask-ai/mcp-set-up).
{% endstep %}

{% step %}
**Décrivez l'agrégation dont vous avez besoin**

Indiquez à l'assistant ce que la vue doit calculer. Par exemple :

> Crée une vue d'agrégation avec les dépenses, les clics et les impressions hebdomadaires par canal, en combinant mes données Google Ads et Meta.
{% endstep %}

{% step %}
**Relisez le SQL et les descriptions de colonnes**

L'assistant rédige l'instruction `CREATE MATERIALIZED VIEW` et décrit chaque colonne de sortie : nom, type, signification métier, et s'il s'agit d'une métrique ou d'une dimension. Ces descriptions alimentent la [Semantic Layer](https://docs.quanti.io/ask-ai/semantic-layer).
{% endstep %}

{% step %}
**Créez la vue**

L'assistant appelle `create_aggregation_view`. La vue est créée dans votre data warehouse et listée comme un rapport du connecteur **Aggregation Views** dans votre projet.
{% endstep %}
{% endstepper %}

```mermaid
flowchart LR
    A[AI assistant] -->|create_aggregation_view| B[quanti_agg.llm_* in BigQuery]
    B --> C[Aggregation Views connector]
    C --> D[Semantic layer]
    C --> E[Push to ad platforms]
```

### Règles

| Règle | Valeur |
|---|---|
| **Dataset** | `quanti_agg`, créé automatiquement s'il n'existe pas |
| **Nom** | Doit commencer par `llm_` (par exemple `quanti_agg.llm_weekly_channel_spend`) |
| **Instructions** | `CREATE MATERIALIZED VIEW`, `CREATE OR REPLACE MATERIALIZED VIEW`, `CREATE PROCEDURE` |
| **Descriptions de colonnes** | Obligatoires pour les vues matérialisées |
| **Limite** | 20 vues actives par projet |
| **Nom existant** | Utilisez `OR REPLACE` pour mettre à jour une vue qui existe déjà |

***

## Gestion des vues

Demandez-le à l'assistant en langage courant. Il utilise les outils MCP suivants.

| Outil | Ce qu'il fait |
|---|---|
| `list_aggregation_views` | Liste les vues du projet avec leur identifiant, leur nom complet, leur type, leur description, leur SQL, leur statut et leur date de création |
| `create_aggregation_view` | Crée une vue, ou la remplace lorsque le SQL utilise `OR REPLACE` |
| `unregister_aggregation_view` | Retire une vue de QUANTI: et libère l'un des 20 emplacements |

{% hint style="warning" %}
`unregister_aggregation_view` ne supprime **pas** l'objet de votre data warehouse. Une vue matérialisée continue de se rafraîchir, et de générer des coûts BigQuery, tant que vous ne la supprimez pas vous-même :

```sql
DROP MATERIALIZED VIEW IF EXISTS `quanti_agg`.`llm_weekly_channel_spend`
```
{% endhint %}

***

## Modèle de données

Les vues d'agrégation n'ont **pas de schéma fixe**. Les colonnes de chaque vue sont définies par son propre SQL, et décrites une à une lorsque l'assistant la crée.

Pour voir les colonnes d'une vue existante, demandez à l'assistant de lister vos vues d'agrégation, ou ouvrez la vue dans BigQuery, dans le dataset `quanti_agg`.

***

## Rafraîchissement

Ce connecteur n'a pas de planification de synchronisation : QUANTI: ne charge pas de données dans ces vues.

* Les **vues matérialisées** sont rafraîchies par BigQuery toutes les 12 heures. QUANTI: définit cet intervalle lorsque le SQL n'a pas de clause `OPTIONS`, à la place de la valeur par défaut de BigQuery (30 minutes), afin de limiter les coûts de rafraîchissement.
* Les **procédures** sont créées, pas exécutées. Elles ne s'exécutent que lorsqu'elles sont appelées.

***

## Notes

* Une vue utilisée comme source d'un envoi vers une plateforme publicitaire est renvoyée par `create_aggregation_view` avec les identifiants nécessaires à la configuration de l'envoi.
* Remplacer une vue avec `OR REPLACE` conserve dans QUANTI: la même entrée.
