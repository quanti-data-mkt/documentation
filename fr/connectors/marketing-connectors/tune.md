---
description: 'Connectez Tune à QUANTI: en suivant notre guide de configuration.'
---

# Tune

{% hint style="info" %}
Ce connecteur utilise la [Tune (HasOffers) Affiliate API](https://developers.tune.com/affiliate/) avec une authentification par clé API. Il récupère les données du **point de vue de l'affilié ou du partenaire** au sein du réseau de l'annonceur.
{% endhint %}

***

## Vue d'ensemble

Le connecteur Tune récupère les données de performance d'affiliation de votre compte partenaire Tune (HasOffers) et les charge dans votre data warehouse. Il couvre les offres approuvées, les statistiques agrégées par jour et les enregistrements de conversion individuels.

Les données se répartissent en deux types :

* **Table de dimensions** (`offers`) : liste des offres approuvées pour ce compte partenaire, actualisée à chaque exécution par insertion en append-only.
* **Tables de performance** (`stats`, `conversions`) : statistiques quotidiennes et événements de conversion individuels, actualisés en delete-insert sur une fenêtre de rattrapage (lookback window) configurable.

***

## Prérequis

* Un **compte d'affilié Tune / HasOffers** actif
* Votre **Network ID** : la partie sous-domaine de `NETWORKID.api.hasoffers.com`
* Une **Partner API Key** : demandez-la depuis votre compte d'affilié (l'approbation de l'administrateur du réseau peut être nécessaire)

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez vos identifiants d'API**

Indiquez votre **Network ID** et votre **Partner API Key**. Le Network ID est le sous-domaine de votre instance HasOffers (par exemple `mynetwork` dans `mynetwork.api.hasoffers.com`).
{% endstep %}

{% step %}
**Sélectionnez vos pre-built reports**

Choisissez les pre-built reports à activer. Vous pouvez activer tous les rapports ou sélectionner uniquement ceux qui correspondent à votre cas d'usage. Consultez la section [Pre-built reports](#pre-built-reports) pour une description de chaque table.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez au connecteur un nom unique au sein de votre projet QUANTI:, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Offers

Liste des offres approuvées pour ce compte partenaire, avec détail de la rémunération et statut.

Table: `offers`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID de l'offre |
| `name` | STRING | Nom de l'offre |
| `status` | STRING | Statut de l'offre (active, paused, deleted) |
| `payout_type` | STRING | Type de rémunération (cpa_flat, cpa_percentage, cpc, cpm) |
| `default_payout` | FLOAT | Montant de rémunération par défaut |

</details>

## Tables de faits

### Conversions

Enregistrements de conversions individuels avec offre, rémunération et détails de tracking.

Table: `conversions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | INTEGER | ID unique de la conversion |
| `datetime` | TIMESTAMP | Horodatage de la conversion (YYYY-MM-DD HH:MM:SS) |
| `offer_id` | INTEGER | ID de l'offre |
| `status` | STRING | Statut de la conversion (approved, pending, rejected) |
| `advertiser_info` | STRING | Informations de suivi personnalisées de l'annonceur |
| `affiliate_info1` | STRING | Paramètre de suivi affilié personnalisé 1 |
| `session_datetime` | TIMESTAMP | Horodatage de la session de clic |
| `currency` | STRING | Code de la devise (ISO 4217) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `payout` | FLOAT | Montant versé pour cette conversion |

</details>

### Stats

Statistiques quotidiennes de performance des partenaires, regroupées par offre.

Table: `stats`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `stat_date` | DATE | Date de l'enregistrement des statistiques |
| `offer_id` (clé) | INTEGER | ID de l'offre |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `impressions` | INTEGER | Nombre d'impressions d'annonces |
| `clicks` | INTEGER | Nombre de clics |
| `conversions` | INTEGER | Nombre de conversions |
| `payout` | FLOAT | Montant total versé aux affiliés |
| `cpa` | FLOAT | Coût par action |
| `cpc` | FLOAT | Coût par clic |
| `ctr` | FLOAT | Taux de clic |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Options |
|---|---|
| **Fréquence** | Quotidienne (recommandée) ou hebdomadaire |
| **Fenêtre de rattrapage** | 1, 3 ou 5 jours (par défaut : 5) |
| **Chargement de l'historique** | Jusqu'à 730 jours (≈2 ans) |

{% hint style="info" %}
`stats` et `conversions` utilisent une stratégie **delete-insert** sur la fenêtre de rattrapage afin de tenir compte des changements de statut tardifs (par exemple des conversions passant de `pending` à `approved` ou `rejected`). La table `offers` utilise une insertion en **append-only**.
{% endhint %}

***

## Dépannage

<details>

<summary>Erreur d'authentification : identifiants invalides</summary>

Vérifiez votre **Network ID** (le sous-domaine uniquement, sans `.api.hasoffers.com`) et votre **Partner API Key**. Les clés API sont propres à un réseau : la clé d'un réseau ne fonctionne pas sur un autre. Si l'erreur persiste, régénérez votre clé API depuis votre compte d'affilié ou contactez l'administrateur de votre réseau.

</details>

<details>

<summary>La table conversions n'affiche que des conversions en attente</summary>

La fenêtre de rattrapage détermine jusqu'où les conversions sont récupérées à nouveau dans le passé. Si vous devez capturer des changements de statut (par exemple une conversion en attente approuvée au bout de plusieurs jours), utilisez une fenêtre de rattrapage d'au moins 5 jours ou déclenchez un rechargement de l'historique couvrant toute la période d'approbation attendue.

</details>

<details>

<summary>La table stats ou conversions est vide après la première exécution</summary>

Vérifiez que votre compte partenaire a de l'activité dans la fenêtre de rattrapage configurée. Si votre compte a été approuvé récemment ou si les offres sélectionnées n'ont pas encore de trafic, les tables seront vides. Allongez la fenêtre de rattrapage ou déclenchez un chargement de l'historique.

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>
