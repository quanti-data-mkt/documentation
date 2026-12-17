---
description: 'Connectez ChartMogul à QUANTI: en suivant notre guide de configuration.'
---

# ChartMogul

{% hint style="info" %}
Synchronisez vos données d'analyse d'abonnements ChartMogul (MRR, ARR, churn, LTV, clients) dans votre data warehouse.
{% endhint %}

***

## Prérequis

* Un compte **ChartMogul** avec accès à **Profile > View Profile > API Keys**.

***

## Authentification

Le connecteur utilise une **clé API**, créée dans ChartMogul sous **Profile > View Profile > API Keys**.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Créez une clé API**

Dans ChartMogul, allez dans **Profile > View Profile > API Keys** et cliquez sur **Add API Key**.
{% endstep %}

{% step %}
**Saisissez votre clé API**

Saisissez la **ChartMogul API Key**.
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser : clients, métriques clés et détail du MRR.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez un nom au connecteur, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    customers {
        STRING uuid PK
        STRING external_id
        STRING status
        FLOAT mrr
    }
    key_metrics {
        DATE date PK
        INTEGER mrr
        INTEGER customers
        FLOAT customer_churn_rate
    }
    mrr {
        DATE date PK
        INTEGER mrr
        INTEGER mrr_new_business
        INTEGER mrr_churn
    }
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Customers

État actuel de tous les clients avec leur statut d'abonnement, leur localisation et leur MRR.

Table: `customers`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `uuid` (clé) | STRING | UUID du client ChartMogul |
| `external_id` | STRING | ID externe issu du système de facturation |
| `name` | STRING | Nom d'affichage du client |
| `email` | STRING | Adresse e-mail du client |
| `company` | STRING | Nom de l'entreprise |
| `status` | STRING | Statut de l'abonnement (Active, Cancelled, Past_Due, etc.) |
| `lead_status` | STRING | Statut du lead (New_Lead, Qualified_Lead, etc.) |
| `customer_since` | TIMESTAMP | Date à laquelle le client est devenu client payant |
| `currency` | STRING | Code de devise du compte |
| `billing_system_type` | STRING | Type de système de facturation (Stripe, Recurly, Custom, etc.) |
| `country` | STRING | Code pays du client (ISO 3166-1 Alpha-2) |
| `city` | STRING | Ville du client |
| `last_seen` | TIMESTAMP | Date de dernière activité dans ChartMogul |
| `data_source_uuid` | STRING | UUID de la source de données (intégration du système de facturation) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `mrr` | FLOAT | Monthly Recurring Revenue actuel dans la devise du compte |
| `arr` | FLOAT | Annual Recurring Revenue actuel dans la devise du compte |

</details>

## Tables de faits

### Key Metrics

Toutes les métriques clés d'abonnement par jour : MRR, ARR, taux de churn, LTV, clients, ASP, ARPA.

Table: `key_metrics`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de fin de l'intervalle |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `mrr` | INTEGER | Monthly Recurring Revenue en centimes |
| `mrr_percentage_change` | FLOAT | Variation en pourcentage du MRR par rapport à l'intervalle précédent |
| `arr` | INTEGER | Revenu annuel récurrent (Annual Recurring Revenue) en centimes |
| `arr_percentage_change` | FLOAT | Variation en pourcentage de l'ARR par rapport à l'intervalle précédent |
| `customer_churn_rate` | FLOAT | Taux d'attrition des clients en pourcentage |
| `customer_churn_rate_percentage_change` | FLOAT | Variation en pourcentage du taux d'attrition des clients par rapport à l'intervalle précédent |
| `mrr_churn_rate` | FLOAT | Taux de churn net du MRR en pourcentage |
| `mrr_churn_rate_percentage_change` | FLOAT | Variation en pourcentage du taux de churn net du MRR par rapport à l'intervalle précédent |
| `ltv` | INTEGER | Lifetime Value en centimes |
| `ltv_percentage_change` | FLOAT | Variation en pourcentage de la LTV par rapport à l'intervalle précédent |
| `customers` | INTEGER | Nombre de clients actifs à la fin de l'intervalle |
| `customers_percentage_change` | FLOAT | Variation en pourcentage du nombre de clients par rapport à l'intervalle précédent |
| `asp` | INTEGER | Prix de vente moyen (Average Sale Price) en centimes |
| `asp_percentage_change` | FLOAT | Variation en pourcentage de l'ASP par rapport à l'intervalle précédent |
| `arpa` | INTEGER | Revenu moyen par compte (Average Revenue Per Account) en centimes |
| `arpa_percentage_change` | FLOAT | Variation en pourcentage de l'ARPA par rapport à l'intervalle précédent |

</details>

### MRR

Ventilation quotidienne du MRR : nouveau business, expansion, contraction, attrition, réactivation.

Table: `mrr`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de fin de l'intervalle |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `mrr` | INTEGER | Monthly Recurring Revenue en centimes |
| `percentage_change` | FLOAT | Variation en pourcentage du MRR par rapport à l'intervalle précédent |
| `mrr_new_business` | INTEGER | MRR des nouveaux clients en centimes |
| `mrr_expansion` | INTEGER | MRR d'expansion en centimes (montées en gamme) |
| `mrr_contraction` | INTEGER | MRR de contraction en centimes (downgrades) |
| `mrr_churn` | INTEGER | MRR de churn en centimes (résiliations) |
| `mrr_reactivation` | INTEGER | MRR de réactivation en centimes (clients revenus) |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 3 jours | 1, 3, 7 jours |
| **Chargement de l'historique** | Jusqu'à 3 ans | 3, 6, 12 mois ou dates personnalisées |

***

## Notes

* Les montants sont en **centimes** dans tous les rapports (Key Metrics, MRR et les colonnes `mrr`/`arr` de Customers) : divisez par 100.
* Key Metrics et MRR comptent une ligne par jour ; Customers donne l'état actuel de tous les clients.
