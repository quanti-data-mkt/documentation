---
title: Effinity connector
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
description: 'Connectez Effinity à QUANTI: en suivant notre guide de configuration.'
---

# Effinity

<a href="https://dbdiagram.io/e/65577c543be149578735ccf9/65cf2b18ac844320ae4a3ed6" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Effinity à QUANTI:, il vous faut un compte [Effinity](https://www.effinity.fr/?utm_source=quanti.io\&utm_medium=partnership\&utm_campaign=effinity_data_connector).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

### Trouvez la clé API

1. Connectez-vous à votre [compte Effinity](https://sso.effinity.fr/auth/sign/affilieur?lg=fr).
2. Dans l'angle supérieur droit, dans les paramètres du compte, vous trouverez la clé API.
3. Vous pouvez aussi la demander directement à votre account manager.
4. **Important : conservez votre clé API en lieu sûr.** Vous en aurez besoin pour la configuration dans QUANTI:.

### Terminez la configuration dans QUANTI:

1. Saisissez la clé API de l'étape 1. Vous pouvez ajouter plusieurs clés si nécessaire.
2. Saisissez le nom de votre choix.
3. Sélectionnez les requêtes que vous souhaitez synchroniser.
4. Cliquez sur Save. QUANTI: prend ensuite le relais et synchronise vos données Effinity.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose un pre-built report : une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Performances

Métriques de performance quotidiennes agrégées. Suivre la performance des programmes d'affiliation (impressions, clics, commissions, redevances) par programme et par éditeur.

Table: `performances`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `lineid` | INTEGER | ID de ligne issu de la ligne du rapport Effinity. |
| `date` (clé) | STRING | Date du rapport (YYYY-MM-DD). |
| `program_id` (clé) | INTEGER | ID du programme (annonceur) Effinity. |
| `program` | STRING | Nom du programme (annonceur) Effinity. |
| `publisher_id` (clé) | INTEGER | ID de l'éditeur (affilié) Effinity. |
| `publisher` | STRING | Nom de l'éditeur (affilié) Effinity. |
| `url` | STRING | URL de suivi de cette ligne du rapport. |
| `typeaffilie` (clé) | STRING | Segment du type d'affiliation. |
| `currency` (clé) | STRING | Devise des montants de cette ligne. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `shows` | INTEGER | Nombre d'impressions d'annonces (vues). |
| `clics` | INTEGER | Nombre de clics. |
| `com_traffic` | INTEGER | Commission sur le trafic. |
| `roy_traffic` | FLOAT | Redevance sur le trafic. |
| `nb_pending` | INTEGER | Nombre de transactions en attente. |
| `ca_pending` | INTEGER | Chiffre d'affaires en attente (CA). |
| `com_pending` | FLOAT | Commission en attente. |
| `roy_pending` | FLOAT | Redevance en attente. |
| `nb_canceled` | INTEGER | Nombre de transactions annulées. |
| `ca_canceled` | INTEGER | Chiffre d'affaires annulé (CA). |
| `com_canceled` | INTEGER | Commission annulée. |
| `roy_canceled` | FLOAT | Redevance annulée. |
| `nb_validated` | INTEGER | Nombre de transactions validées. |
| `ca_validated` | INTEGER | Chiffre d'affaires validé (CA). |
| `com_validated` | INTEGER | Commission validée. |
| `roy_validated` | FLOAT | Redevance validée. |
| `com_extra` | FLOAT | Commission supplémentaire. |
| `roy_extra` | FLOAT | Redevance supplémentaire. |

</details>

<!-- End of the pre-built reports -->
