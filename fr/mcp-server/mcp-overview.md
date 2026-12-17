---
description: >-
  Les principales fonctionnalités, les outils et les ressources du MCP QUANTI:
  sont décrits sur cette page
---

# Présentation du MCP

## Qu'est-ce qu'un MCP ?

Le serveur MCP QUANTI: implémente le protocole MCP (Model Context Protocol), ce qui permet à vos assistants IA préférés d'interroger directement votre data warehouse marketing.

Concrètement, cela signifie que vous pouvez poser des questions à Claude, ChatGPT ou Copilot et obtenir instantanément des analyses de vos données publicitaires, marketing et commerciales.

> 💬 « Quelles sont mes 10 meilleures campagnes Google Ads ce mois-ci en termes de ROAS ? »

Votre assistant IA génère automatiquement la requête SQL, l'exécute sur votre data warehouse et présente les résultats clairement.

## Fonctionnalités



* Du langage naturel au SQL : posez vos questions comme elles vous viennent
* Data warehouse : BigQuery, ClickHouse (bientôt disponible)
* Compatible avec tous les assistants IA : Claude, ChatGPT, Copilot, Le Chat
* Découverte automatique du schéma : l'IA comprend vos tables et vos colonnes par RAG
* Use cases réutilisables : enregistrez vos analyses préférées
* Sécurisé : OAuth 2.0, requêtes en lecture seule, contrôle d'accès au niveau du projet

## Prérequis

Avant de commencer, assurez-vous de disposer des éléments suivants :

* Un compte QUANTI: avec accès à au moins un projet
* Un data warehouse connecté (BigQuery, Snowflake, Redshift ou Azure Synapse)
* Un assistant IA compatible MCP (voir la section Installation)

## URL du serveur MCP

{% hint style="info" %}
L'URL pour connecter votre assistant IA est la suivante :

```
https://ai.quanti.io/mcp
```
{% endhint %}

## Outils disponibles

Une fois connecté, votre assistant IA a accès aux outils suivants :

| Outil                    | Description                                                              |
| ------------------------ | ------------------------------------------------------------------------ |
| `list_projects`          | Liste les projets QUANTI: auxquels vous avez accès                       |
| `get_project_context`    | Récupère le contexte du projet (connecteurs, datasets, plages de dates)  |
| `get_schema_context`     | Construit par RAG le contexte de schéma pour votre question              |
| `execute_query`          | Exécute des requêtes SQL en lecture seule sur votre data warehouse       |
| `get_use_cases`          | Recherche des modèles d'analyse pertinents                               |
| `list_my_use_cases`      | Liste vos analyses personnelles enregistrées                             |
| `list_project_use_cases` | Liste les analyses partagées avec l'équipe                               |
| `create_use_case`        | Enregistre une analyse pour la réutiliser                                |
| `update_use_case`        | Met à jour un use case existant                                          |
| `delete_use_case`        | Supprime un use case                                                     |
| `collect_feedback`       | Transmet un retour sur les résultats                                     |

## Exemples de questions

Voici quelques exemples de questions que vous pouvez poser :

<details>

<summary>Exemples de prompts</summary>

* « Quelles sont mes 10 meilleures campagnes en conversions ce mois-ci ? »
* « Montre-moi l'évolution des dépenses quotidiennes Google Ads sur les 30 derniers jours »
* « Compare les performances de Meta et de Google Ads ce trimestre »
* « Quel est mon ROAS par canal d'acquisition ? »
* « Identifie les campagnes dont le CPA dépasse 50 € »

</details>

## Sources de données prises en charge

QUANTI: connecte plus de 50 sources marketing, notamment :

* Marketing : Google Ads, Meta Ads, LinkedIn Ads, TikTok Ads, Microsoft Ads, Pinterest Ads, Snapchat Ads, Brevo, Mailchimp, Klaviyo.
* Analytics : Google Analytics 4, Adobe Analytics, Matomo
* Connecteurs ventes et business : Shopify, PrestaShop, Magento
* Tags de suivi :&#x20;

## Sécurité

* Authentification OAuth 2.0 : connexion sécurisée avec votre compte QUANTI:
* Lecture seule : aucune modification de vos données n'est possible
* Contrôle d'accès au niveau du projet : vous n'accédez qu'aux projets pour lesquels vous êtes autorisé
* Infrastructure 100 % française : données hébergées en France, conformité RGPD
