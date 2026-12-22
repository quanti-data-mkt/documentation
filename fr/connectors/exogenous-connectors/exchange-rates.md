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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Currencies

Liste de référence des devises avec code ISO et nom anglais officiel, filtrée sur les devises couvertes par ce connecteur (devises sélectionnées + EUR). Table de correspondance entre les codes ISO des devises et leur nom officiel. Jointure avec exchange_rates_daily ou les codes devises d'autres connecteurs pour des libellés lisibles.

Table: `currencies`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `currency_code` (clé) | STRING | Code ISO 4217 de la devise (ex. SEK) |
| `currency_name` | STRING | Nom anglais officiel de la devise (par ex. Swedish krona) |
| `is_ecb_reference` | BOOLEAN | Indique si la BCE publie actuellement un taux de référence quotidien face à l'EUR pour cette devise |

</details>

### Exchange Rates Latest

Dernier taux de change de référence publié par la Banque centrale européenne pour chaque devise sélectionnée, exprimé par rapport à la devise de base choisie dans vos paramètres. Une ligne par devise, toujours la publication la plus récente, rafraîchie à chaque exécution. Convertir un montant actuel dans la devise de base de votre choix au dernier taux BCE connu, sans avoir à calculer vous-même un report de la dernière valeur (QUALIFY ROW_NUMBER) sur exchange_rates_daily. Idéal pour une conversion rapide dans un dashboard ou un total multidevise en direct.

Table: `exchange_rates_latest`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` | DATE | Date de publication de ce dernier taux (jour ouvré TARGET) |
| `base_currency` (clé) | STRING | Devise par rapport à laquelle le taux est exprimé (ISO 4217). Toutes les bases sont chargées ; votre vue garde la base choisie dans les réglages du connecteur (EUR par défaut). |
| `quote_currency` (clé) | STRING | Code ISO 4217 de la devise cotée (par ex. SEK, USD) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `rate` | FLOAT | Unités de la devise de cotation pour 1 unité de la devise de base (1 base_currency = rate quote_currency) |
| `inverse_rate` | FLOAT | Unités de la devise de base pour 1 unité de la devise de cotation (1 quote_currency = inverse_rate base_currency). Calculé par le proc comme 1/rate, non renvoyé par l'API. |

</details>

## Tables de faits

### Exchange Rates Daily

Taux de référence quotidiens de la BCE pour les devises sélectionnées, exprimés par rapport à votre devise de base (onglet Currencies). Une ligne par jour de publication BCE et par devise : 1 base_currency = rate quote_currency. Aucune ligne les week-ends et jours fériés TARGET : utiliser le dernier taux disponible pour ces jours. Les taux pour une base autre que EUR sont calculés via l'EUR. Convertir jour par jour des montants en devise étrangère (commandes, dépenses publicitaires) dans la devise de base de votre choix, avec les taux de référence officiels de la BCE.

Table: `exchange_rates_daily`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Jour de publication de la BCE (jours ouvrés uniquement). |
| `base_currency` (clé) | STRING | Devise par rapport à laquelle le taux est exprimé (ISO 4217), telle que choisie dans l'onglet Currencies (EUR par défaut). |
| `quote_currency` (clé) | STRING | Code ISO 4217 de la devise cotée (par ex. SEK, USD) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `rate` | FLOAT | Unités de la devise de cotation pour 1 unité de la devise de base (1 base_currency = rate quote_currency) |
| `inverse_rate` | FLOAT | Unités de la devise de base pour 1 unité de la devise de cotation (1/rate). |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Actualisation** : QUANTI: charge les nouveaux taux une fois par jour, le soir, après la publication de la BCE. Chaque chargement relit le dernier jour.
* **Historique** : 3 ans de taux quotidiens sont disponibles dès le départ.
* **Devise de base comme destination** : une devise n'a jamais de ligne par rapport à elle-même (le taux vaudrait toujours 1).
* **Jours manquants** : pour convertir des montants datés d'un week-end ou d'un jour férié, utilisez le dernier taux disponible avant cette date.
* **Aucune authentification requise** : le portail de données de la BCE est public.
