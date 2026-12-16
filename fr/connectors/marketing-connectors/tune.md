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

## Pre-built reports

Le connecteur fournit **3 tables prédéfinies** organisées en deux groupes : offres et performance.

### Modèle de données

<a href="https://dbdiagram.io/e/6a9ad9345450bea1bef104c4/6a9ad9435450bea1bef1057b" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

```mermaid
erDiagram
    offers {
        integer id PK
        string name
        string status
        string payout_type
        float default_payout
    }
    stats {
        date stat_date PK
        integer offer_id PK
        integer impressions
        integer clicks
        integer conversions
        float payout
        float cpa
        float cpc
        float ctr
    }
    conversions {
        integer id PK
        timestamp datetime
        integer offer_id
        float payout
        string status
        string advertiser_info
        string affiliate_info1
        timestamp session_datetime
        string currency
    }

    offers ||--o{ stats : "offer_id"
    offers ||--o{ conversions : "offer_id"
```

### Offres

| Table | Description |
|---|---|
| `offers` | Liste des offres approuvées pour ce compte partenaire, avec le nom, le statut, le type de rémunération et la rémunération par défaut. Actualisée à chaque exécution (append-only). |

### Performance

| Table | Description |
|---|---|
| `stats` | Statistiques quotidiennes de performance du partenaire regroupées par offre : impressions, clics, conversions, rémunération, CPA, CPC, CTR. Clé : `stat_date` + `offer_id`. Actualisée en delete-insert. |
| `conversions` | Enregistrements de conversion individuels avec l'offre, le montant de la rémunération, le statut (approved / pending / rejected), les paramètres de suivi personnalisés et l'horodatage de la session de clic. Clé : `id` (identifiant unique de la conversion). Actualisée en delete-insert sur `datetime`. |

***

<a href="https://dbdiagram.io/e/6a9ad9345450bea1bef104c4/6a9ad9435450bea1bef1057b" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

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

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://docs.quanti.io

</details>
