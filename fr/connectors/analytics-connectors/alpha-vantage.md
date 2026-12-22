---
description: 'Connectez Alpha Vantage à QUANTI: en suivant notre guide de configuration.'
---

# Alpha Vantage

{% hint style="info" %}
Synchronisez dans votre data warehouse les données boursières d'Alpha Vantage (cours quotidiens et données fondamentales des entreprises) pour les symboles boursiers de votre choix.
{% endhint %}

***

## Prérequis

* Une clé API Alpha Vantage **premium** : Daily Prices récupère l'historique complet des cours, qu'Alpha Vantage réserve aux clés premium.
* La liste des symboles boursiers à suivre.

***

## Authentification

Le connecteur utilise une **clé API**. Collez votre clé API Alpha Vantage dans l'écran de configuration, avec les symboles boursiers à suivre.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez votre clé API et vos symboles**

Collez votre **Alpha Vantage API Key** et saisissez les **Stock Symbols** à suivre, séparés par des virgules (par exemple `IBM,AAPL,MSFT`).
{% endstep %}

{% step %}
**Choisissez vos rapports**

Sélectionnez les rapports à synchroniser.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    company_overview {
        STRING symbol PK
        STRING name
        STRING sector
        FLOAT market_capitalization
    }
    daily_prices {
        STRING symbol PK
        FLOAT close
        INTEGER volume
    }
    company_overview ||--o{ daily_prices : "symbol"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Company Overview

Fondamentaux de l'entreprise : secteur, capitalisation boursière, PER, BPA, dividendes, recommandations des analystes et indicateurs de valorisation.

Table: `company_overview`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `symbol` (clé) | STRING | Symbole boursier |
| `name` | STRING | Nom de l'entreprise |
| `exchange` | STRING | Place boursière (NYSE, NASDAQ, etc.) |
| `currency` | STRING | Devise de cotation (USD, EUR, etc.) |
| `country` | STRING | Pays de constitution |
| `sector` | STRING | Secteur d'activité (TECHNOLOGY, FINANCE, etc.) |
| `industry` | STRING | Secteur précis au sein du secteur d'activité |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `market_capitalization` | FLOAT | Capitalisation boursière totale en USD |
| `pe_ratio` | FLOAT | Ratio cours/bénéfice sur les douze derniers mois |
| `eps` | FLOAT | Bénéfice par action (TTM) |
| `dividend_yield` | FLOAT | Rendement annuel du dividende (décimal, par ex. 0.03 = 3 %) |
| `beta` | FLOAT | Bêta de marché (volatilité par rapport à l'indice de marché) |
| `week_52_high` | FLOAT | Plus haut cours sur 52 semaines |
| `week_52_low` | FLOAT | Plus bas cours sur 52 semaines |
| `moving_avg_50d` | FLOAT | Cours moyen mobile sur 50 jours |
| `moving_avg_200d` | FLOAT | Cours moyen mobile sur 200 jours |
| `analyst_target_price` | FLOAT | Cours cible consensuel des analystes à 12 mois |
| `shares_outstanding` | FLOAT | Nombre d'actions en circulation |
| `revenue_ttm` | FLOAT | Chiffre d'affaires total (douze derniers mois glissants) en USD |
| `profit_margin` | FLOAT | Marge bénéficiaire nette (décimale, par ex. 0.12 = 12 %) |

</details>

## Tables de faits

### Daily Prices

Cours quotidiens OHLCV (ouverture, plus haut, plus bas, clôture, volume) des symboles boursiers configurés.

Table: `daily_prices`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `symbol` (clé) | STRING | Symbole boursier (par ex. IBM, AAPL) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `open` | FLOAT | Cours d'ouverture quotidien |
| `high` | FLOAT | Cours le plus haut du jour |
| `low` | FLOAT | Cours le plus bas du jour |
| `close` | FLOAT | Cours de clôture quotidien |
| `volume` | INTEGER | Volume d'échanges quotidien (nombre d'actions échangées) |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 4 h 00 | - |
| **Fenêtre de rattrapage** | 3 jours | 1, 3, 5 jours |
| **Chargement de l'historique** | Jusqu'à 20 ans | 3 mois, 12 mois, 3 ans ou dates personnalisées |

***

## Notes

* Chaque symbole consomme un appel d'API par rapport sélectionné et par synchronisation (jusqu'à deux appels par symbole).
* Les rapports quotidiens n'ont pas de colonne de date propre : le jour concerné est stocké dans la colonne `_quanti_date`, ajoutée par QUANTI:.
