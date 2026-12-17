---
title: Stylight connector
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
description: 'Connectez Stylight à QUANTI: en suivant notre guide de configuration.'
---

# Stylight

<a href="https://dbdiagram.io/e/65c0b938ac844320ae75cb9c/65ce2459ac844320ae3a1803" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Stylight à QUANTI:, vous devez disposer d'un compte [Stylight](https://partner.stylight.com/?utm_source=quanti.io\&utm_medium=partnership) avec accès à l'API.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

### Trouvez l'e-mail et le mot de passe

1. L'e-mail et le mot de passe nécessaires sont simplement les identifiants de compte que vous utilisez pour vous connecter à votre [plateforme Stylight](https://partner.stylight.net/login).

### Finalisez la configuration dans QUANTI:

1. Saisissez les identifiants de compte trouvés à l'étape 1.
2. Saisissez le nom de votre choix.
3. Cliquez sur Save & Test. QUANTI: prend ensuite le relais et synchronise vos données Stylight.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose un pre-built report : une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### PPC Performance Report

Performance PPC Stylight quotidienne : volume de clickouts et commission, ventilés par verticale produit et type d'appareil. Analyse de la performance d'affiliation sur Stylight : suivre le volume de clickouts et le chiffre d'affaires des commissions par verticale et par appareil dans le temps.

Table: `ppc_performance`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `vertical` (clé) | STRING | Secteur du produit (par ex. Mode, Maison, Beauté). |
| `device_type` (clé) | STRING | Type d'appareil du clickout (ex. Desktop, Mobile, Tablet). |
| `currency` (clé) | STRING | Code devise ISO du montant de la commission (peut être vide pour certains partenaires). |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `ppc_clickout_count` | INTEGER | Nombre de clickouts PPC (clics envoyés à l'annonceur) à cette date pour ce vertical/appareil. |
| `ppc_commission` | FLOAT | Montant de commission PPC généré à cette date pour ce secteur/cet appareil. |

</details>

<!-- End of the pre-built reports -->
