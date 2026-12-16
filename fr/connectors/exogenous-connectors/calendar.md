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

## Pre-built reports

**calendar\_days** : indicateurs calendaires quotidiens par pays et par zone. Une ligne par jour, par pays et par zone. Chaque ligne contient un ensemble d'indicateurs booléens décrivant la nature du jour, idéal pour un JOIN direct avec les données marketing sur `date` et `country`. Dimensions : date, country, zone. Champs supplémentaires : day\_of\_week, week\_number, month, quarter, year. Indicateurs : is\_weekend, is\_holiday, is\_school\_vacation, is\_commercial\_event, is\_local\_event, is\_sporting\_event.

**calendar\_events** : événements calendaires détaillés, une ligne par événement et par jour. Contient le nom de l'événement, son type (holiday, school\_vacation, commercial, local, sporting) et sa zone. À utiliser pour une analyse détaillée au niveau de l'événement ou à joindre à `calendar_days` pour un contexte enrichi. Dimensions : date, country, event\_id, event\_name, event\_type, zone.

```mermaid
erDiagram
    calendar_days {
        TIMESTAMP _quanti_loaded_at PK
        DATE      date PK
        STRING    country PK
        STRING    zone PK
        INTEGER   day_of_week
        INTEGER   week_number
        INTEGER   month
        INTEGER   quarter
        INTEGER   year
        BOOLEAN   is_weekend
        BOOLEAN   is_holiday
        BOOLEAN   is_school_vacation
        BOOLEAN   is_commercial_event
        BOOLEAN   is_local_event
        BOOLEAN   is_sporting_event
    }
    calendar_events {
        TIMESTAMP _quanti_loaded_at PK
        DATE      date PK
        STRING    country PK
        STRING    event_id PK
        STRING    event_name
        STRING    event_type
        STRING    zone
    }

    calendar_days ||--o{ calendar_events : "date + country"
```

***

<a href="https://dbdiagram.io/e/6a0c7e16697f99c167b3ae47/6a0c7e2e697f99c167b3afaa" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Aucune authentification requise** : le connecteur utilise des sources de données publiques. Aucune clé API ni OAuth n'est nécessaire.
* **Fréquence de synchronisation** : les données sont actualisées **tous les mois**. Les données calendaires sont stables par nature : les événements changent rarement une fois publiés pour l'année.
* **Dimension zone** : dans certains pays, les événements sont régionaux. En France, le champ `zone` correspond aux zones de vacances scolaires (A, B, C). Pour les pays sans zones, `zone` contient le code pays.
* **Jointure avec les données marketing** : utilisez `calendar_days` comme table de dimensions. Faites la jointure sur `date` et `country` pour enrichir n'importe quelle table de performance quotidienne avec des indicateurs contextuels.
* **Pays pris en charge** : France, Allemagne, Royaume-Uni, Espagne, Italie, Belgique. D'autres pays peuvent être ajoutés sur demande.
