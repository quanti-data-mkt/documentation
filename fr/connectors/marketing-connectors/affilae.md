---
title: Affilae connector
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
description: Suivez notre guide de configuration pour connecter votre connecteur Affilae
---

# Affilae

<a href="https://dbdiagram.io/e/682704361227bdcb4e9c9d5b/6827045e1227bdcb4e9ca579" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Affilae à QUANTI:, il vous faut un compte [Affilae](https://affilae.com/fr/logiciel-affiliation/?utm_source=quanti.io\&utm_medium=partnership).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

### Trouvez la clé API

1. Connectez-vous à votre [compte Affilae](https://app.affilae.com/fr/login).
2.  Dans l'angle inférieur gauche, cliquez sur « **My account** », puis sélectionnez « **API keys** ».\
    <br>

    <figure><img src="../../.gitbook/assets/affilae1.png" alt="Chemin d'accès à la clé API dans l'interface d'Affilae" width="325"><figcaption><p>Chemin d'accès à la clé API dans l'interface d'Affilae</p></figcaption></figure>


3. Vous trouverez votre clé API dans cette section. Si le niveau d'autorisation n'est pas adapté, adressez une demande à votre account manager.
4. Conservez votre clé API pour terminer votre configuration dans QUANTI:.

### Configuration du connecteur

1. Dans le formulaire de configuration du connecteur, saisissez le **nom** de votre choix.
2. Saisissez la **clé API** trouvée à l'étape 1.
3. Cliquez sur « **Save & Test** »

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Partnerships history

Contient le détail des partenariats annonceur-éditeur : profils d'affiliés, programmes, suivi et informations de statut. Lister les partenariats annonceur-éditeur avec leurs programmes, leur tracking et leur statut pour l'analyse par dimension.

Table: `partnerships_history`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `partnership_id` (clé) | STRING | Identifiant du partenariat |
| `advertiser` | STRING | Identifiant de l'annonceur |
| `publisher` | STRING | Identifiant de l'éditeur |
| `affiliate_profile_id` | STRING | Identifiant du profil d'affilié |
| `affiliate_profile_name` | STRING | Nom du profil d'affilié |
| `program_id` | STRING | Identifiant du programme |
| `program_name` | STRING | Nom du programme |
| `program_currency` | STRING | Devise du programme |
| `group_id` | STRING | Identifiant du groupe |
| `group_name` | STRING | Nom du groupe |
| `tracking_id` | STRING | Identifiant de suivi |
| `weight` | FLOAT | Poids du partenariat |
| `minimum_amount` | FLOAT | Montant minimal |
| `has_custom_rules` | STRING | Indique si le partenariat a des règles personnalisées |
| `created_at` | TIMESTAMP | Date de création |
| `deleted_at` | TIMESTAMP | Date de suppression |
| `status_updated_at` | TIMESTAMP | Date de dernière mise à jour du statut |
| `status` | STRING | Statut du partenariat |

</details>

## Tables de faits

### Commissions

Enregistre les métriques de performances des partenariats (clics, conversions, commissions, impressions et chiffre d'affaires) par date et profil d'affilié. Suivre la performance quotidienne de l'affiliation (clics, conversions, commissions, chiffre d'affaires) par partenariat et par programme.

Table: `commissions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `affiliate_profile_id` (clé) | STRING | Identifiant du profil d'affilié |
| `affiliate_profile_name` | STRING | Nom du profil d'affilié |
| `partnership_id` (clé) | STRING | Identifiant du partenariat |
| `program_id` (clé) | STRING | Identifiant du programme |
| `program_name` | STRING | Nom du programme |
| `currency` (clé) | STRING | Devise des métriques monétaires |
| `date` | DATE | Date des statistiques |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `clicks` | INTEGER | Nombre de clics |
| `commissions_cpc` | FLOAT | Montant des commissions au coût par clic |
| `commissions_total` | FLOAT | Montant total des commissions |
| `conversions_cpa` | INTEGER | Nombre de conversions au coût par acquisition |
| `conversions_cpl` | INTEGER | Nombre de conversions au coût par lead |
| `conversions_total` | INTEGER | Nombre total de conversions |
| `impressions` | INTEGER | Nombre d'impressions |
| `revenue` | FLOAT | Chiffre d'affaires généré |

</details>

<!-- End of the pre-built reports -->
