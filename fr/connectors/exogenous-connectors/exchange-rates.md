---
description: 'Connectez Exchange Rates à QUANTI: en suivant notre guide de configuration.'
---

# Exchange Rates

<a href="https://dbdiagram.io/d/[Exchange-rate-currency]-6af5f32cdec310ec25f2c0ed" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Vue d'ensemble

Le connecteur Exchange Rates vous donne les taux de change de référence quotidiens publiés par la [Banque centrale européenne](https://data.ecb.europa.eu/data/datasets/EXR) (BCE) pour 29 devises, exprimés par rapport à la devise de base de votre choix. Utilisez-le pour convertir le revenu et les dépenses média d'une devise à l'autre directement dans votre data warehouse, pour un reporting financier consolidé ou comme variable de contrôle en marketing mix modeling (MMM).

{% hint style="info" %}
Exchange Rates est un connecteur **Market Insights** : QUANTI: charge les taux de la BCE une fois par jour pour tous les clients, et votre projet les lit à travers des vues limitées à votre devise de base et aux devises que vous sélectionnez. Rien ne s'exécute dans votre projet et aucune donnée n'y est copiée.
{% endhint %}

Aucune authentification n'est requise.

***

## En quoi un insight partagé diffère d'un connecteur classique

| | Connecteur classique | Exchange Rates (insight partagé) |
|---|---|---|
| **Qui charge les données** | Votre connecteur, dans votre projet | QUANTI:, une fois par jour pour tous les clients |
| **Ce qui arrive dans votre dataset** | Des tables | Des vues sur les données que QUANTI: partage |
| **Planification** | Vous choisissez la fréquence, l'heure et la fenêtre de rattrapage (lookback window) | Rien à planifier : QUANTI: actualise le dataset partagé une fois par jour |
| **Vos choix** | Comptes, rapports | Votre périmètre : devise de base, devises de destination et rapports |
| **Page du connecteur** | Onglet Logs avec chaque exécution | Onglet **Share** : dataset partagé, vos vues, région, date à laquelle QUANTI: a fait la dernière mise à jour |
| **Data warehouse** | BigQuery, Snowflake… | BigQuery uniquement pour l'instant |

{% hint style="warning" %}
L'insight doit être disponible dans la région de votre projet BigQuery. Si ce n'est pas le cas, la configuration s'arrête avec le message "This insight is not available yet in the region of your project" : contactez-nous pour l'ouvrir.
{% endhint %}

***

## Instructions de configuration

La page de configuration s'ouvre sur un bandeau **Shared by Quanti** : vous n'avez qu'à choisir votre périmètre.

{% stepper %}
{% step %}
#### Choisissez vos devises

À l'étape **Currencies**, choisissez d'abord votre **base currency** : la devise par rapport à laquelle tous les taux sont exprimés (par défaut **EUR**), `1 base_currency = rate quote_currency`. L'EUR ou n'importe laquelle des 29 devises ci-dessous peut servir de base.

Sélectionnez ensuite vos **destination currencies** : les devises pour lesquelles vous voulez des taux. Vos vues de taux n'affichent que ces devises, par rapport à votre devise de base.

Devises disponibles : USD, JPY, CZK, DKK, GBP, HUF, PLN, RON, SEK, CHF, ISK, NOK, TRY, AUD, BRL, CAD, CNY, HKD, IDR, ILS, INR, KRW, MXN, MYR, NZD, PHP, SGD, THB, ZAR.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Ce nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et vos vues y seront placées.
{% endstep %}
{% endstepper %}

Une fois le connecteur créé, ouvrez son onglet **Share** pour voir le dataset partagé, vos vues et la date à laquelle QUANTI: a fait la dernière mise à jour. Pour modifier votre périmètre par la suite, changez la devise de base et les devises dans l'onglet **Currencies**, ou les rapports dans l'onglet **Reports** : vos vues suivent, historique compris.

***

## Pre-built reports

Tous les taux sont exprimés par rapport à la devise de base choisie dans l'onglet **Currencies** : `1 base_currency = rate quote_currency`. La BCE ne publie que des taux par rapport à l'euro ; pour toute autre base, QUANTI: calcule le taux croisé (`rate(base → X) = rate(EUR → X) / rate(EUR → base)`) pour chaque base, si bien que changer de devise de base ne demande aucun rechargement.

**exchange\_rates\_daily** : une ligne par jour de publication de la BCE et par devise. Faites la jointure sur `date` et `quote_currency` pour convertir n'importe quel montant quotidien. La BCE ne publie que les jours ouvrés TARGET : les week-ends et les jours fériés TARGET n'ont donc aucune ligne.

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Jour de la publication de la BCE (jours ouvrés uniquement). |
| `base_currency` | STRING | Votre devise de base (ISO 4217, par exemple `EUR`). |
| `quote_currency` | STRING | Code ISO 4217 de la devise cotée (par exemple `USD`). |
| `rate` | FLOAT | Unités de devise cotée pour 1 unité de devise de base. |
| `inverse_rate` | FLOAT | Unités de devise de base pour 1 unité de devise cotée (`1 / rate`, valeur que QUANTI: calcule). |

**exchange\_rates\_latest** : le taux le plus récent de chaque devise, une ligne par devise par rapport à votre devise de base. La table est entièrement remplacée à chaque chargement.

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de publication de ce dernier taux. |
| `base_currency` | STRING | Votre devise de base. |
| `quote_currency` | STRING | Code ISO 4217 de la devise cotée. |
| `rate` | FLOAT | Unités de devise cotée pour 1 unité de devise de base. |
| `inverse_rate` | FLOAT | Unités de devise de base pour 1 unité de devise cotée. |

**currencies** : liste de référence des devises couvertes par le connecteur, avec leur nom officiel en anglais. La table est entièrement remplacée à chaque chargement.

| Colonne | Type | Description |
|---|---|---|
| `currency_code` | STRING | Code ISO 4217 (par exemple `SEK`). |
| `currency_name` | STRING | Nom officiel en anglais (par exemple Swedish krona). |
| `is_ecb_reference` | BOOLEAN | Indique si la BCE publie actuellement un taux de référence quotidien pour cette devise. |

```mermaid
erDiagram
    exchange_rates_daily {
        DATE   date PK
        STRING base_currency PK "your base"
        STRING quote_currency PK
        FLOAT  rate
        FLOAT  inverse_rate
    }
    exchange_rates_latest {
        DATE   date
        STRING base_currency PK "your base"
        STRING quote_currency PK
        FLOAT  rate
        FLOAT  inverse_rate
    }
    currencies {
        STRING  currency_code PK
        STRING  currency_name
        BOOLEAN is_ecb_reference
    }
    currencies ||--o{ exchange_rates_daily : "currency_code = quote_currency"
    currencies ||--o{ exchange_rates_latest : "currency_code = quote_currency"
```

***

<a href="https://dbdiagram.io/d/[Exchange-rate-currency]-6af5f32cdec310ec25f2c0ed" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Actualisation** : QUANTI: charge les nouveaux taux une fois par jour, le soir, après la publication de la BCE. Chaque chargement relit le dernier jour.
* **Historique** : 3 ans de taux quotidiens sont disponibles dès le départ.
* **Devise de base comme destination** : une devise n'a jamais de ligne par rapport à elle-même (le taux vaudrait toujours 1).
* **Jours manquants** : pour convertir des montants datés d'un week-end ou d'un jour férié, utilisez le dernier taux disponible avant cette date.
* **Aucune authentification requise** : le portail de données de la BCE est public.
