---
title: TimeOne connector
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
description: 'Connectez TimeOne à QUANTI: en suivant notre guide de configuration'
---

# TimeOne

<a href="https://dbdiagram.io/e/682b50671227bdcb4efffd62/682b50e91227bdcb4e00141e" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter TimeOne à QUANTI:, vous avez besoin d'un compte [TimeOne](https://www.timeone.io/en/?utm_source=quanti.io\&utm_medium=partnership).

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

### Trouvez vos identifiants

1. Connectez-vous à votre [plateforme TimeOne](https://login.timeonegroup.com/).
2.  Votre Advertiser Id est affiché dans la barre d'en-tête lorsque vous arrivez sur la page d'accueil du tableau de bord.\
    <br>

    <figure><img src="../../.gitbook/assets/timeone1.png" alt="Identifiant annonceur"><figcaption><p>Identifiant annonceur</p></figcaption></figure>


3. Votre uniqId vous est fourni par votre account manager. Veuillez vous adresser à lui.

### Dans QUANTI:, terminez la configuration

1. Dans le formulaire de configuration du connecteur, saisissez le nom de votre choix.
2. Saisissez les identifiants trouvés à l'étape 1.
3. Cliquez sur Save & Test. QUANTI: prend le relais et synchronise vos données TimeOne.

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Performances

Statistiques quotidiennes agrégées des programmes d'affiliation (impressions, clics, ventes, leads, commissions), ventilées par éditeur et par programme. Analyser les performances quotidiennes d'affiliation TimeOne (impressions, clics, ventes, leads, commissions). Comparer les résultats par éditeur et par programme.

Table: `performances`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `action_date` (clé) | DATE | Date des statistiques |
| `devise` | STRING | Devise |
| `partid` (clé) | INTEGER | ID de l'éditeur |
| `country` | STRING | Code pays |
| `nomsite` | STRING | Nom du site de l'éditeur |
| `typologie` | STRING | Typologie de l'éditeur |
| `progid` (clé) | INTEGER | ID du programme |
| `group_name` | STRING | Nom du groupe |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `stat_imp` | INTEGER | Nombre d'impressions |
| `stat_clic` | INTEGER | Nombre total de clics |
| `stat_clic_p` | INTEGER | Clics payants |
| `stat_clic_p_value` | FLOAT | Valeur des clics payants |
| `stat_d_b` | INTEGER | Nombre de leads base de données |
| `stat_d_b_value` | FLOAT | Valeur des leads base de données |
| `stat_vente_pc` | INTEGER | Nombre de ventes post-clic |
| `stat_vente_value_pc` | FLOAT | Valeur des ventes post-clic |
| `stat_vente_cancel_pc` | INTEGER | Nombre de ventes annulées après clic |
| `stat_vente_value_cancel_pc` | FLOAT | Valeur des ventes annulées après clic |
| `stat_vente_pw` | INTEGER | Nombre de ventes post-vue |
| `stat_vente_value_pw` | FLOAT | Valeur des ventes post-vue |
| `stat_vente_cancel_pw` | INTEGER | Nombre de ventes annulées après vue |
| `stat_vente_value_cancel_pw` | FLOAT | Valeur des ventes annulées après vue |
| `stat_form_pc` | INTEGER | Nombre de leads formulaire après clic |
| `stat_form_value_pc` | FLOAT | Valeur des leads formulaire après clic |
| `stat_form_cancel_pc` | INTEGER | Nombre de leads formulaire annulés après clic |
| `stat_form_value_cancel_pc` | FLOAT | Valeur des leads formulaire annulés après clic |
| `stat_form_pw` | INTEGER | Nombre de leads formulaire après vue |
| `stat_form_value_pw` | FLOAT | Valeur des leads formulaire après vue |
| `stat_form_cancel_pw` | INTEGER | Nombre de leads formulaire annulés après vue |
| `stat_form_value_cancel_pw` | FLOAT | Valeur des leads formulaire annulés après vue |
| `stat_coreg` | INTEGER | Nombre de co-registrations |
| `stat_coreg_value` | FLOAT | Valeur des co-registrations |
| `stat_coreg_cancel` | INTEGER | Nombre de co-registrations annulées |
| `stat_coreg_value_cancel` | FLOAT | Valeur des co-registrations annulées |
| `stat_total_value` | FLOAT | Valeur totale de la statistique |
| `stat_total_value_cancel` | FLOAT | Valeur totale annulée |
| `ca_value_pc` | FLOAT | Chiffre d'affaires post-clic |
| `ca_value_pw` | FLOAT | Chiffre d'affaires post-vue |
| `ca_value_cancel_pc` | FLOAT | Chiffre d'affaires annulé après clic |
| `ca_value_cancel_pw` | FLOAT | Chiffre d'affaires annulé après vue |
| `ipt` | INTEGER | Nombre de pages inactives suivies |
| `stat_bonus` | INTEGER | Nombre d'événements de bonus |
| `stat_bonus_value` | FLOAT | Valeur des événements de bonus |
| `stat_cpm` | INTEGER | Nombre CPM |
| `stat_cpm_value` | FLOAT | Valeur CPM |
| `stat_vente_wait_pc` | INTEGER | Nombre de ventes en attente post-clic |
| `stat_vente_wait_value_pc` | FLOAT | Valeur des ventes en attente post-clic |
| `stat_vente_wait_pw` | INTEGER | Nombre de ventes en attente post-vue |
| `stat_vente_wait_value_pw` | FLOAT | Valeur des ventes en attente post-vue |
| `stat_form_wait_pc` | INTEGER | Nombre de leads formulaire en attente post-clic |
| `stat_form_wait_value_pc` | FLOAT | Valeur des leads formulaire en attente post-clic |
| `stat_form_wait_pw` | INTEGER | Nombre de leads formulaire en attente post-vue |
| `stat_form_wait_value_pw` | FLOAT | Valeur des leads formulaire en attente post-vue |
| `stat_vente` | INTEGER | Nombre total de ventes |
| `stat_vente_cancel` | INTEGER | Nombre total de ventes annulées |
| `stat_form` | INTEGER | Nombre total de leads de formulaire |
| `stat_form_cancel` | INTEGER | Nombre total de leads de formulaire annulés |
| `stat_vente_value` | FLOAT | Valeur totale des ventes |
| `stat_vente_value_cancel` | FLOAT | Valeur totale des ventes annulées |
| `stat_form_value` | FLOAT | Valeur totale des leads de formulaire |
| `stat_form_value_cancel` | FLOAT | Valeur totale des leads de formulaire annulés |
| `stat_vente_wait` | INTEGER | Nombre de ventes en attente |
| `stat_form_wait` | INTEGER | Nombre de leads formulaire en attente |
| `stat_vente_wait_value` | FLOAT | Valeur des ventes en attente |
| `stat_form_wait_value` | FLOAT | Valeur des leads formulaire en attente |
| `stat_coreg_wait` | INTEGER | Nombre de co-enregistrements en attente |
| `stat_coreg_wait_value` | FLOAT | Valeur des co-enregistrements en attente |
| `ca_wait_value_pc` | FLOAT | Chiffre d'affaires en attente post-clic |
| `ca_wait_value_pw` | FLOAT | Chiffre d'affaires en attente post-vue |
| `ca_value` | FLOAT | Chiffre d'affaires total |
| `ca_wait_value` | FLOAT | Chiffre d'affaires total en attente |
| `ca_value_cancel` | FLOAT | Chiffre d'affaires total annulé |

</details>

### Transactions

Transactions d'affiliation détaillées : ventes/leads avec informations éditeur, prix, commission et statut de validation. Analyser en détail les transactions d'affiliation TimeOne (ventes/leads avec commissions, statut de validation) par éditeur et par programme.

Table: `transactions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `action_date` (clé) | DATE | Date du rapport (jour de traitement de la transaction) |
| `progid` (clé) | INTEGER | ID du programme |
| `progname` | STRING | Nom du programme |
| `data` | STRING | Données supplémentaires de la transaction |
| `partid` (clé) | INTEGER | ID de l'éditeur |
| `country` | STRING | Code pays |
| `nomsite` | STRING | Nom du site de l'éditeur |
| `devise` | STRING | Devise |
| `etat` | STRING | Statut de la transaction |
| `buydate` | DATETIME | Date d'achat |
| `date_cookie` | DATETIME | Date de dépôt du cookie |
| `vdate` | DATETIME | Date de validation |
| `refus_date` | STRING | Date du refus |
| `postview` | INTEGER | Indicateur post-vue (1 si la conversion est attribuée à une vue) |
| `title` | STRING | Intitulé de la transaction |
| `uniqid` (clé) | INTEGER | ID unique de la transaction |
| `comid` (clé) | INTEGER | ID de la commission |
| `group_name` | STRING | Nom du groupe |
| `promoid` (clé) | INTEGER | ID de la promotion |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `com_total_value` | FLOAT | Montant total de la commission |
| `price` | FLOAT | Prix soldé |

</details>

<!-- End of the pre-built reports -->
