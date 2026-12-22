---
description: 'Connectez CSP à QUANTI: en suivant notre guide de configuration.'
---

# CSP

<a href="https://dbdiagram.io/e/6a0c7eb1697f99c167b3b678/6a0c7ec5697f99c167b3b7ba" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Vue d'ensemble

Le connecteur CSP charge dans votre data warehouse les données de répartition des catégories socioprofessionnelles (CSP/PCS) par territoire. Il est conçu pour enrichir vos données clients et commandes d'un contexte sociodémographique : vous pouvez ainsi croiser les codes postaux avec des profils de population pour mieux comprendre votre audience et optimiser votre ciblage.

Il prend actuellement en charge la **France** au **niveau IRIS** (la plus petite unité géographique de l'INSEE, qui correspond à des quartiers d'environ 2 000 habitants).

Aucune authentification n'est requise.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Sélectionnez le pays

Sélectionnez le pays pour lequel vous souhaitez charger les données CSP. Seule la **France** est disponible actuellement.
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

### CSP France (IRIS)

Répartition par catégorie socioprofessionnelle (CSP/PCS) au niveau IRIS, issue du recensement français. Une ligne par territoire IRIS avec la population ventilée en 8 catégories : agriculteurs, artisans, cadres, professions intermédiaires, employés, ouvriers, retraités et inactifs. Inclut le code postal pour faciliter la JOINTURE avec les données de commandes et de clients. Croiser les codes postaux des commandes avec les catégories socioprofessionnelles pour comprendre les profils clients par territoire. Indispensable comme variable exogène en Marketing Mix Modeling (MMM) pour contrôler les facteurs sociodémographiques.

Table: `csp_france_iris`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `iris_code` (clé) | STRING | Code IRIS (9 caractères : code commune à 5 chiffres + numéro IRIS à 4 chiffres) |
| `iris_label` | STRING | Libellé du territoire IRIS (nom du quartier) |
| `commune_code` | STRING | Code commune INSEE (5 caractères) |
| `postal_code` | STRING | Code postal principal de la commune (issu de la table de correspondance de La Poste) |
| `departement` | STRING | Code du département |
| `region` | STRING | Code de la région (INSEE) |
| `census_year` (clé) | STRING | Année du recensement (millésime) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `population_15plus` | FLOAT | Population totale âgée de 15 ans ou plus |
| `pct_agriculteurs` | FLOAT | Pourcentage d'agriculteurs exploitants (PCS 1 - Agriculteurs exploitants) |
| `pct_artisans` | FLOAT | Pourcentage d'artisans, commerçants et chefs d'entreprise (PCS 2 - Artisans, commercants, chefs d'entreprise) |
| `pct_cadres` | FLOAT | Pourcentage de cadres et professions intellectuelles supérieures (PCS 3 - Cadres et professions intellectuelles superieures) |
| `pct_prof_intermediaires` | FLOAT | Pourcentage de professions intermédiaires (PCS 4 - Professions intermediaires) |
| `pct_employes` | FLOAT | Pourcentage d'employés (PCS 5 - Employes) |
| `pct_ouvriers` | FLOAT | Pourcentage d'ouvriers (PCS 6 - Ouvriers) |
| `pct_retraites` | FLOAT | Pourcentage de retraités (PCS 7 - Retraites) |
| `pct_sans_activite` | FLOAT | Pourcentage de personnes sans activité professionnelle (PCS 8 - Autres personnes sans activite professionnelle) |
| `pct_csp_plus` | FLOAT | Pourcentage de CSP+ (PCS 2+3+4 : artisans/chefs d'entreprise + cadres + professions intermédiaires) |

</details>

<!-- End of the pre-built reports -->

## Notes

* **Aucune authentification requise** : le connecteur utilise les données publiques du recensement de l'INSEE. Aucune clé API ni OAuth n'est nécessaire.
* **Fréquence de synchronisation** : les données sont actualisées **chaque mois**. Les données de recensement sous-jacentes ne changent que lorsque l'INSEE publie un nouveau millésime du recensement.
* **Synchronisation en remplacement complet** : chaque synchronisation remplace entièrement la table, les données étant statiques par nature.
* **Jointure avec les données de commandes** : utilisez `postal_code` pour joindre `csp_france_iris` à vos tables de commandes ou de clients. Notez qu'un code postal peut correspondre à plusieurs IRIS : agrégez les métriques CSP sur les IRIS d'un même code postal pour obtenir un profil représentatif.
* **Granularité IRIS** : l'IRIS est la plus petite unité statistique en France (environ 2 000 habitants par zone). Il offre un ciblage sociodémographique plus précis que les seuls codes postaux ou départements.
* **Autres pays** : seule la France est prise en charge actuellement. D'autres pays pourront être ajoutés dans de futures versions.
