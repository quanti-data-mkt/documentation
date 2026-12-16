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

## Rapports disponibles

### Daily Prices

Cours d'ouverture, plus haut, plus bas, cours de clôture et volume de chaque jour, une ligne par symbole et par jour.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `symbol` | STRING | Symbole boursier (par exemple IBM, AAPL) (clé primaire) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `open` | FLOAT | Cours d'ouverture du jour |
| `high` | FLOAT | Cours le plus haut du jour |
| `low` | FLOAT | Cours le plus bas du jour |
| `close` | FLOAT | Cours de clôture du jour |
| `volume` | INTEGER | Volume d'échanges du jour (nombre d'actions échangées) |

### Company Overview

Données fondamentales des entreprises, une ligne par symbole : secteur, capitalisation boursière, ratios de valorisation, dividendes et objectif de cours des analystes.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `symbol` | STRING | Symbole boursier (clé primaire) |
| `name` | STRING | Nom de l'entreprise |
| `exchange` | STRING | Place boursière (NYSE, NASDAQ, etc.) |
| `currency` | STRING | Devise de cotation (USD, EUR, etc.) |
| `country` | STRING | Pays d'immatriculation |
| `sector` | STRING | Secteur d'activité (TECHNOLOGY, FINANCE, etc.) |
| `industry` | STRING | Branche précise au sein du secteur |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `market_capitalization` | FLOAT | Capitalisation boursière totale en USD |
| `pe_ratio` | FLOAT | Ratio cours/bénéfices sur les douze derniers mois |
| `eps` | FLOAT | Bénéfice par action (TTM) |
| `dividend_yield` | FLOAT | Rendement annuel du dividende (décimal, par exemple 0.03 = 3 %) |
| `beta` | FLOAT | Bêta de marché (volatilité par rapport à l'indice de marché) |
| `week_52_high` | FLOAT | Cours le plus haut sur 52 semaines |
| `week_52_low` | FLOAT | Cours le plus bas sur 52 semaines |
| `moving_avg_50d` | FLOAT | Moyenne mobile du cours sur 50 jours |
| `moving_avg_200d` | FLOAT | Moyenne mobile du cours sur 200 jours |
| `analyst_target_price` | FLOAT | Objectif de cours à 12 mois, consensus des analystes |
| `shares_outstanding` | FLOAT | Nombre d'actions en circulation |
| `revenue_ttm` | FLOAT | Chiffre d'affaires total (douze derniers mois) en USD |
| `profit_margin` | FLOAT | Marge bénéficiaire nette (décimal, par exemple 0.12 = 12 %) |

***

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
