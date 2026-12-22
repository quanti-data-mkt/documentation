---
description: 'Connectez Calendar à QUANTI: en suivant notre guide de configuration.'
---

# Calendar

<a href="https://dbdiagram.io/e/6a0c7e16697f99c167b3ae47/6a0c7e2e697f99c167b3afaa" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Vue d'ensemble

Le connecteur Calendar enrichit votre data warehouse avec un contexte calendaire quotidien par pays : jours fériés, vacances scolaires, événements commerciaux (Black Friday, périodes de soldes), événements locaux et grands événements sportifs. Il est conçu pour être joint à vos données marketing et de ventes pour le **marketing mix modeling (MMM)** et l'analyse de la saisonnalité.

Aucune authentification n'est requise. Sélectionnez simplement les pays que vous souhaitez couvrir.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Sélectionnez les pays

Choisissez les pays que vous souhaitez inclure. Chaque pays sélectionné génère une ligne par jour dans les tables de sortie.

Pays disponibles : **France**, **Germany**, **United Kingdom**, **Spain**, **Italy**, **Belgium**.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Le nom doit être unique.
* **Dataset ID** : définissez l'ID du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Calendar Days

Indicateurs calendaires quotidiens par pays : jours fériés, vacances scolaires, événements commerciaux, événements locaux et événements sportifs. Une ligne par jour et par pays. Conçu pour une jointure facile avec les données marketing en analyse MMM. Croiser les indicateurs du calendrier avec les données marketing pour analyser l'impact de la saisonnalité, des jours fériés et des événements sur la performance des campagnes. Indispensable pour le Marketing Mix Modeling (MMM).

Table: `calendar_days`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date calendaire |
| `country` (clé) | STRING | Code pays (ISO 3166-1 alpha-2) |
| `zone` (clé) | STRING | Sous-région ou zone (par ex. A, B, C pour les zones scolaires françaises) |
| `day_of_week` | INTEGER | Jour de la semaine (1=lundi, 7=dimanche) |
| `week_number` | INTEGER | Numéro de semaine ISO |
| `month` | INTEGER | Mois (1-12) |
| `quarter` | INTEGER | Trimestre (1-4) |
| `year` | INTEGER | Année |
| `is_weekend` | BOOLEAN | Indique si le jour tombe un week-end (samedi ou dimanche) |
| `is_holiday` | BOOLEAN | Indique si le jour est férié |
| `is_school_vacation` | BOOLEAN | Indique si le jour tombe pendant les vacances scolaires |
| `is_commercial_event` | BOOLEAN | Indique si le jour est un temps fort commercial (Black Friday, soldes, etc.) |
| `is_local_event` | BOOLEAN | Indique si le jour est un événement local (Braderie de Lille, Oktoberfest, etc.) |
| `is_sporting_event` | BOOLEAN | Indique si le jour tombe pendant un grand événement sportif |

</details>

### Calendar Events

Événements calendaires détaillés par pays : une ligne par événement et par jour. Comprend le nom, le type et la zone de l'événement. À utiliser pour l'analyse détaillée des événements ou en jointure avec calendar_days pour un contexte enrichi. Explorer les événements calendaires en détail : quels événements ont eu lieu un jour donné, leur type et leur zone. À utiliser pour une analyse fine des événements ou à croiser avec les données marketing.

Table: `calendar_events`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de l'événement |
| `country` (clé) | STRING | Code pays (ISO 3166-1 alpha-2) |
| `event_id` (clé) | STRING | Identifiant unique de l'événement (slug) |
| `event_name` | STRING | Nom d'affichage de l'événement |
| `event_type` | STRING | Type d'événement : holiday, school_vacation, commercial, local, sporting |
| `zone` | STRING | Sous-région ou zone (par ex. A, B, C pour les zones scolaires françaises) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Aucune authentification requise** : le connecteur utilise des sources de données publiques. Aucune clé API ni OAuth n'est nécessaire.
* **Fréquence de synchronisation** : les données sont actualisées **tous les mois**. Les données calendaires sont stables par nature : les événements changent rarement une fois publiés pour l'année.
* **Dimension zone** : dans certains pays, les événements sont régionaux. En France, le champ `zone` correspond aux zones de vacances scolaires (A, B, C). Pour les pays sans zones, `zone` contient le code pays.
* **Jointure avec les données marketing** : utilisez `calendar_days` comme table de dimensions. Faites la jointure sur `date` et `country` pour enrichir n'importe quelle table de performance quotidienne avec des indicateurs contextuels.
* **Pays pris en charge** : France, Allemagne, Royaume-Uni, Espagne, Italie, Belgique. D'autres pays peuvent être ajoutés sur demande.
