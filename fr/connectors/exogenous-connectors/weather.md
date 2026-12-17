---
description: 'Connectez Weather à QUANTI: en suivant notre guide de configuration.'
---

# Weather

<a href="https://dbdiagram.io/e/6a0c7f169f1f8ec47b538ce9/6a0c7f22697f99c167b3bdab" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Vue d'ensemble

Le connecteur Weather charge dans votre data warehouse les données météorologiques quotidiennes d'[Open-Meteo](https://open-meteo.com) : température, précipitations, heures d'ensoleillement, vitesse du vent et un indicateur de mauvais temps précalculé, par pays. Il est conçu pour être joint à vos données marketing et de ventes, pour le **marketing mix modeling (MMM)** et l'analyse de l'impact du climat.

Aucune authentification n'est requise.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Sélectionnez les pays

Choisissez les pays pour lesquels vous souhaitez charger des données météorologiques. Chaque pays sélectionné génère une ligne par jour dans la table de sortie.

Pays disponibles : **France**, **Germany**, **United Kingdom**, **Spain**, **Italy**, **Belgium**.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Ce nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose un pre-built report : une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Weather Daily

Métriques météo quotidiennes par pays : température (moy./min./max.), précipitations, heures d'ensoleillement, vitesse du vent et indicateur de mauvais temps. Une ligne par jour et par pays. Conçu pour une jointure facile avec les données marketing en analyse MMM. Croiser les métriques météo avec les données marketing pour analyser l'impact des conditions climatiques sur la performance des campagnes. Indispensable pour le Marketing Mix Modeling (MMM) comme variable exogène.

Table: `weather_daily`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date de l'observation météo |
| `country` (clé) | STRING | Code pays (ISO 3166-1 alpha-2) |
| `is_bad_weather` | BOOLEAN | Indique si le jour a connu de mauvaises conditions météo (fortes pluies >10mm, faible ensoleillement <2h ou vent fort >50km/h) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `temperature_avg` | FLOAT | Température quotidienne moyenne en degrés Celsius |
| `temperature_min` | FLOAT | Température minimale du jour en degrés Celsius |
| `temperature_max` | FLOAT | Température maximale du jour en degrés Celsius |
| `precipitation` | FLOAT | Précipitations journalières totales en millimètres |
| `sunshine_hours` | FLOAT | Durée totale d'ensoleillement en heures |
| `wind_speed_max` | FLOAT | Vitesse maximale du vent du jour en km/h |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Aucune authentification requise** : le connecteur utilise [Open-Meteo](https://open-meteo.com), une API météo gratuite et ouverte. Aucune clé API n'est nécessaire.
* **Fréquence de synchronisation** : quotidienne (par défaut) ou hebdomadaire. Les données météorologiques sont mises à jour chaque jour, à mesure que de nouvelles observations sont disponibles.
* **Récupération de l'historique** : jusqu'à **36 mois** d'historique peuvent être chargés lors de la configuration initiale, ou une plage de dates personnalisée peut être définie.
* **Indicateur `is_bad_weather`** : indicateur pratique précalculé, qui vaut `true` si précipitations > 10 mm **ou** ensoleillement < 2 heures **ou** vitesse du vent > 50 km/h. Utile pour segmenter rapidement dans les modèles MMM sans combiner les conditions à la main.
* **Agrégation géographique** : les données météorologiques sont agrégées au niveau du pays à partir d'une station représentative. Pour une analyse MMM à l'échelle d'un pays, cela fournit un signal fiable ; pour des cas d'usage très régionaux, la granularité peut être limitée.
* **Jointure avec les données marketing** : faites la jointure de `weather_daily` sur `date` et `country` pour enrichir n'importe quelle table de performance quotidienne avec le contexte climatique.
* **Pays pris en charge** : France, Germany, United Kingdom, Spain, Italy, Belgium. D'autres pays peuvent être ajoutés sur demande.
