---
description: 'Follow our setup guide to connect CSP to QUANTI:'
---

# CSP

<a href="https://dbdiagram.io/e/6a0c7eb1697f99c167b3b678/6a0c7ec5697f99c167b3b7ba" class="button primary" data-icon="table-tree">Prebuilt reports and definition</a>

***

## Overview

The CSP connector loads socio-professional category (CSP/PCS) distribution data by territory into your data warehouse. It is designed to enrich your customer and order data with socio-demographic context — enabling you to cross-reference postal codes with population profiles to better understand your audience and optimize targeting.

Currently supports **France** at the **IRIS level** (the smallest INSEE geographic unit, corresponding to neighbourhoods of ~2,000 inhabitants).

No authentication is required.

***

## Setup instructions

{% stepper %}
{% step %}
#### Select country

Select the country for which you want to load CSP data. Currently only **France** is available.
{% endstep %}

{% step %}
#### Select prebuilt reports

Review the available prebuilt reports and select the ones you want to activate.
{% endstep %}

{% step %}
#### Connector information

* **Connector Name**: Name your connector. It must be unique.
* **Dataset ID**: Define the ID of the dataset. It must not exist yet, as it will be created and data will be sent there.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

This connector comes with one pre-built report: a table in your data warehouse, with the columns listed below. Columns marked (key) identify a row.

### CSP France (IRIS)

Socio-professional category (CSP/PCS) distribution at IRIS level from the French census. One row per IRIS territory with population breakdown by 8 categories: farmers, craftsmen, executives, intermediate professions, employees, workers, retirees, and inactive. Includes postal code for easy JOIN with order/customer data. Cross-reference order postal codes with socio-professional categories to understand customer profiles by territory. Essential as an exogenous variable for Marketing Mix Modeling (MMM) to control for socio-demographic factors.

Table: `csp_france_iris`

<details>
<summary>Columns</summary>

#### Dimensions

| Column | Type | Description |
|---|---|---|
| `iris_code` (key) | STRING | Code IRIS (9 characters: 5-digit commune code + 4-digit IRIS number) |
| `iris_label` | STRING | IRIS territory label (neighbourhood name) |
| `commune_code` | STRING | INSEE commune code (5 characters) |
| `postal_code` | STRING | Primary postal code for the commune (from La Poste correspondence table) |
| `departement` | STRING | Department code |
| `region` | STRING | Region code (INSEE) |
| `census_year` (key) | STRING | Census year (millesime) |

#### Metrics

| Column | Type | Description |
|---|---|---|
| `population_15plus` | FLOAT | Total population aged 15 and over |
| `pct_agriculteurs` | FLOAT | Percentage of farmers (PCS 1 - Agriculteurs exploitants) |
| `pct_artisans` | FLOAT | Percentage of craftsmen, shopkeepers and business owners (PCS 2 - Artisans, commercants, chefs d'entreprise) |
| `pct_cadres` | FLOAT | Percentage of executives and senior professionals (PCS 3 - Cadres et professions intellectuelles superieures) |
| `pct_prof_intermediaires` | FLOAT | Percentage of intermediate professions (PCS 4 - Professions intermediaires) |
| `pct_employes` | FLOAT | Percentage of employees (PCS 5 - Employes) |
| `pct_ouvriers` | FLOAT | Percentage of workers (PCS 6 - Ouvriers) |
| `pct_retraites` | FLOAT | Percentage of retirees (PCS 7 - Retraites) |
| `pct_sans_activite` | FLOAT | Percentage of inactive persons (PCS 8 - Autres personnes sans activite professionnelle) |
| `pct_csp_plus` | FLOAT | Percentage of CSP+ (PCS 2+3+4: craftsmen/business owners + executives + intermediate professions) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **No authentication required**: The connector uses public INSEE census data — no API key or OAuth is needed.
* **Sync frequency**: Data is refreshed **monthly**. The underlying census data changes only when INSEE publishes a new census vintage.
* **Full replace sync**: Each sync fully replaces the table — the data is static by nature.
* **Joining with order data**: Use `postal_code` to join `csp_france_iris` with your order or customer tables. Note that one postal code can correspond to multiple IRIS — aggregate CSP metrics across IRIS for a given postal code to get a representative profile.
* **IRIS granularity**: IRIS is the smallest statistical unit in France (~2,000 inhabitants per zone). It provides more precise socio-demographic targeting than postal codes or departments alone.
* **Additional countries**: Only France is currently supported. Other countries may be added in future versions.
