---
description: 'Connectez Apsis One à QUANTI: en suivant notre guide de configuration.'
---

# Apsis One

{% hint style="info" %}
Synchronisez vos données d'audience Apsis One (sections, segments et nombre quotidien de profils par segment) dans votre data warehouse.
{% endhint %}

***

## Prérequis

* Un utilisateur Apsis One disposant des droits **Admin**.
* Une clé API (Client ID et Client Secret).

***

## Authentification

Le connecteur utilise les **identifiants client OAuth 2.0 (client credentials)**. Créez une clé API dans **Profile icon > Account settings > API Management**, puis saisissez son **Client ID** et son **Client Secret**. Le secret n'est affiché qu'une seule fois, à la création.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez votre clé API**

Saisissez votre **Client ID** et votre **Client Secret**, puis sélectionnez votre **Region** : Europe (`api.apsis.one`) ou Asie-Pacifique (`api-apac.apsis.one`).
{% endstep %}

{% step %}
**Choisissez vos rapports**

Sélectionnez les rapports à synchroniser.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    sections {
        STRING discriminator PK
        STRING name
    }
    segments {
        STRING discriminator PK
        STRING name
    }
    segment_trends {
        STRING section_discriminator PK
        STRING segment_discriminator PK
        INTEGER known_profiles
        INTEGER unknown_profiles
    }
    sections ||--o{ segment_trends : "section"
    segments ||--o{ segment_trends : "segment"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Sections

Liste des sections d'audience Apsis One (groupes d'abonnement / espaces de travail).

Table: `sections`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `discriminator` (clé) | STRING | Identifiant unique de la section (slug) |
| `name` | STRING | Nom d'affichage de la rubrique |
| `description` | STRING | Description de la rubrique |
| `id` | STRING | Identifiant numérique de la rubrique |

</details>

### Segments

Liste des segments d'audience Apsis One (sous-ensembles d'audience dynamiques).

Table: `segments`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `discriminator` (clé) | STRING | Identifiant unique du segment (slug) |
| `name` | STRING | Nom d'affichage du segment |
| `description` | STRING | Description du segment |

</details>

## Tables de faits

### Segment Trends

Instantané quotidien du nombre de profils correspondants par section et segment.

Table: `segment_trends`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `section_discriminator` (clé) | STRING | Identifiant de la rubrique dans laquelle la tendance du segment a été mesurée |
| `segment_discriminator` (clé) | STRING | Identifiant du segment |
| `segment_name` | STRING | Nom d'affichage du segment |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `known_profiles` | INTEGER | Nombre de profils identifiés correspondant au segment dans cette rubrique |
| `unknown_profiles` | INTEGER | Nombre de profils anonymes correspondant au segment dans cette section |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3, 5 jours |
| **Chargement de l'historique** | Jusqu'à 1 an | 3 mois, 6 mois, 12 mois ou dates personnalisées |

***

## Notes

* Les rapports quotidiens n'ont pas de colonne de date qui leur soit propre : le jour du rapport est stocké dans la colonne `_quanti_date`, que QUANTI: ajoute.
