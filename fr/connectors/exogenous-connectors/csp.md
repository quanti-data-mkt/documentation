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

## Pre-built reports

**csp\_france\_iris** : répartition des catégories socioprofessionnelles au niveau IRIS, issue du recensement français de l'INSEE. Une ligne par territoire IRIS et par année de recensement. Inclut le code postal de la commune pour faciliter les JOIN avec les données de commandes et de clients.

Champs : `iris_code` (code à 9 caractères : 5 chiffres pour la commune + 4 chiffres pour le numéro IRIS), `iris_label` (nom du quartier), `commune_code`, `postal_code`, `departement`, `region`, `census_year`.

Métriques de population (pourcentage de la population âgée de 15 ans et plus) :

| Champ | Catégorie CSP |
|---|---|
| `pct_agriculteurs` | PCS 1 : agriculteurs |
| `pct_artisans` | PCS 2 : artisans, commerçants, chefs d'entreprise |
| `pct_cadres` | PCS 3 : cadres et professions intellectuelles supérieures |
| `pct_prof_intermediaires` | PCS 4 : professions intermédiaires |
| `pct_employes` | PCS 5 : employés |
| `pct_ouvriers` | PCS 6 : ouvriers |
| `pct_retraites` | PCS 7 : retraités |
| `pct_sans_activite` | PCS 8 : personnes sans activité |
| `pct_csp_plus` | Agrégat CSP+ (PCS 2+3+4) |

```mermaid
erDiagram
    csp_france_iris {
        TIMESTAMP _quanti_loaded_at PK
        STRING    iris_code PK
        STRING    census_year PK
        STRING    iris_label
        STRING    commune_code
        STRING    postal_code
        STRING    departement
        STRING    region
        FLOAT     population_15plus
        FLOAT     pct_agriculteurs
        FLOAT     pct_artisans
        FLOAT     pct_cadres
        FLOAT     pct_prof_intermediaires
        FLOAT     pct_employes
        FLOAT     pct_ouvriers
        FLOAT     pct_retraites
        FLOAT     pct_sans_activite
        FLOAT     pct_csp_plus
    }
```

***

<a href="https://dbdiagram.io/e/6a0c7eb1697f99c167b3b678/6a0c7ec5697f99c167b3b7ba" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Aucune authentification requise** : le connecteur utilise les données publiques du recensement de l'INSEE. Aucune clé API ni OAuth n'est nécessaire.
* **Fréquence de synchronisation** : les données sont actualisées **chaque mois**. Les données de recensement sous-jacentes ne changent que lorsque l'INSEE publie un nouveau millésime du recensement.
* **Synchronisation en remplacement complet** : chaque synchronisation remplace entièrement la table, les données étant statiques par nature.
* **Jointure avec les données de commandes** : utilisez `postal_code` pour joindre `csp_france_iris` à vos tables de commandes ou de clients. Notez qu'un code postal peut correspondre à plusieurs IRIS : agrégez les métriques CSP sur les IRIS d'un même code postal pour obtenir un profil représentatif.
* **Granularité IRIS** : l'IRIS est la plus petite unité statistique en France (environ 2 000 habitants par zone). Il offre un ciblage sociodémographique plus précis que les seuls codes postaux ou départements.
* **Autres pays** : seule la France est prise en charge actuellement. D'autres pays pourront être ajoutés dans de futures versions.
