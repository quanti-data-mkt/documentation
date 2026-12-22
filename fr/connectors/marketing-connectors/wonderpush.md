---
title: Wonderpush connector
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
description: 'Connectez Wonderpush à QUANTI: en suivant notre guide de configuration.'
---

# Wonderpush

<a href="https://dbdiagram.io/e/65c356a8ac844320aea34431/65ce2477ac844320ae3a1b28" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Wonderpush à QUANTI:, vous avez besoin d'un compte [Wonderpush](https://www.wonderpush.com/fr/?utm_source=quanti.io\&utm_medium=partnership).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

### Trouvez la clé API

1. Connectez-vous à votre [compte Wonderpush](https://partner.wonderpush.net/login).
2. Dans l'angle supérieur droit, cliquez sur votre profil. Cliquez ensuite sur Settings > API credentials.
3. Notez l'Access token. Vous en aurez besoin dans QUANTI: pour la configuration.

### Dans QUANTI:, terminez la configuration

1. Saisissez l'Access token trouvé à l'étape 1.
2. Saisissez le nom de votre choix.
3. Sélectionnez les requêtes que vous souhaitez synchroniser.
4. Cliquez sur Save. QUANTI: prend alors le relais et synchronise vos données Wonderpush.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Campaign List

Stocke les identifiants uniques des campagnes WonderPush et leurs noms. Tenir une liste de référence de toutes les campagnes WonderPush avec leurs ID et leurs noms.

Table: `campaign_list`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `campaign_id` (clé) | STRING | ID de la campagne |
| `campaign_name` | STRING | Nom de la campagne |

</details>

## Tables de faits

### Notifications

Statistiques quotidiennes des campagnes de notifications push WonderPush, dont le nombre d'envois, de réceptions et d'ouvertures par campagne. Analyser la performance des notifications push WonderPush par campagne. Suivre les volumes envoyés, reçus et ouverts pour optimiser votre stratégie de notifications.

Table: `notifications`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des statistiques |
| `campaign_id` (clé) | STRING | ID de la campagne |
| `platform` (clé) | STRING | Plateforme (Web, iOS, Android) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `count_sended` | INTEGER | Nombre de notifications envoyées |
| `count_recieved` | INTEGER | Nombre de notifications reçues |
| `count_opened` | INTEGER | Nombre de notifications ouvertes |

</details>

### Subscriptions

Statistiques quotidiennes d'abonnement WonderPush, avec le nombre d'inscriptions (opt-in) et de désinscriptions (opt-out). Suivre la croissance des abonnés WonderPush avec le nombre quotidien d'inscriptions (opt-in) et de désinscriptions (opt-out), pour surveiller l'évolution de l'audience des notifications push.

Table: `subscriptions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date des statistiques |
| `platform` (clé) | STRING | Plateforme (Web, iOS, Android) |
| `subtype` (clé) | STRING | Sous-type d'abonnement (new, soft, invalidated, etc.) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `optin_in_count` | INTEGER | Nombre de nouveaux abonnés opt-in |
| `optin_out_count` | INTEGER | Nombre de désabonnés (opt-out) |

</details>

<!-- End of the pre-built reports -->
