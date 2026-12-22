---
description: 'Connectez Ashby à QUANTI: en suivant notre guide de configuration.'
---

# Ashby

{% hint style="info" %}
Synchronisez vos données de recrutement Ashby (candidats, candidatures, postes et offres d'emploi) dans votre data warehouse.
{% endhint %}

***

## Prérequis

* Une clé API Ashby, créée par un **Organization Admin**, avec des autorisations de lecture sur les modules **Candidates**, **Jobs** et **Organization**.

***

## Authentification

Le connecteur utilise une **clé API**. Générez-la dans **Ashby > Admin > Integrations > API Credentials**, accordez-lui des autorisations de lecture sur les modules Candidates, Jobs et Organization, puis collez-la dans l'écran de configuration.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Saisissez votre clé API**

Collez votre **Ashby API Key**.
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
    candidates {
        STRING id PK
        STRING name
        STRING primary_email
    }
    applications {
        STRING id PK
        STRING candidate_id
        STRING job_id
        STRING status
    }
    jobs {
        STRING id PK
        STRING title
        STRING status
    }
    job_postings {
        STRING id PK
        STRING job_id
        STRING status
    }
    candidates ||--o{ applications : "applies"
    jobs ||--o{ applications : "receives"
    jobs ||--o{ job_postings : "published as"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 4 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Applications

Liste complète des candidatures avec étape, statut et informations de sourcing.

Table: `applications`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de la candidature |
| `candidate_id` | STRING | ID du candidat associé à cette candidature |
| `job_id` | STRING | ID du poste auquel appartient cette candidature |
| `interview_stage_id` | STRING | ID de l'étape d'entretien actuelle |
| `status` | STRING | Statut de la candidature (Active, Hired, Archived, Lead) |
| `source_id` | STRING | ID du canal de sourcing |
| `source_label` | STRING | Libellé du canal de sourcing (par ex. LinkedIn, Referral) |
| `credited_to_user_id` | STRING | ID de l'utilisateur crédité pour le sourcing de cette candidature |
| `created_at` | TIMESTAMP | Horodatage de création de l'application |
| `updated_at` | TIMESTAMP | Horodatage de dernière mise à jour de l'application |

</details>

### Candidates

Liste complète des candidats avec coordonnées et métadonnées.

Table: `candidates`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique du candidat |
| `name` | STRING | Nom complet du candidat |
| `primary_email` | STRING | Valeur de l'adresse e-mail principale |
| `primary_email_type` | STRING | Type de l'adresse e-mail principale (Work, Personal, etc.) |
| `email_addresses` | STRING | Toutes les adresses e-mail sous forme de tableau JSON |
| `phone_numbers` | STRING | Numéros de téléphone en tableau JSON |
| `social_links` | STRING | Liens vers les profils sociaux sous forme de tableau JSON |
| `tags` | STRING | Tags du candidat sous forme de tableau JSON |
| `position` | STRING | Poste/intitulé actuel |
| `company` | STRING | Entreprise employeuse actuelle |
| `school` | STRING | École ou université fréquentée |
| `application_ids` | STRING | Liste des ID de candidatures de ce candidat sous forme de tableau JSON |
| `profile_url` | STRING | URL du profil du candidat dans Ashby |
| `created_at` | TIMESTAMP | Horodatage de création de la fiche candidat |
| `updated_at` | TIMESTAMP | Horodatage de dernière mise à jour de la fiche candidat |

</details>

### Job Postings

Offres d'emploi publiées et non publiées avec type de lieu de travail et URL de candidature.

Table: `job_postings`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de l'offre d'emploi |
| `job_id` | STRING | ID du poste auquel appartient cette offre d'emploi |
| `title` | STRING | Intitulé de l'offre d'emploi |
| `status` | STRING | Statut de publication (Published, Unpublished) |
| `employment_type` | STRING | Type de contrat (FullTime, PartTime, Intern, Contract, Temporary) |
| `location_id` | STRING | ID du lieu associé à cette offre d'emploi |
| `is_remote` | BOOLEAN | Indique si le poste est entièrement en télétravail |
| `workplace_type` | STRING | Type de lieu de travail (OnSite, Remote, Hybrid) |
| `published_at` | TIMESTAMP | Horodatage de publication de l'offre |
| `apply_url` | STRING | URL pour postuler à cette offre d'emploi |
| `job_url` | STRING | URL de la page de l'offre d'emploi |

</details>

### Jobs

Liste complète des postes avec leur statut, service et lieu.

Table: `jobs`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique du poste |
| `title` | STRING | Intitulé du poste |
| `status` | STRING | Statut du poste (Draft, Open, Closed, Archived) |
| `employment_type` | STRING | Type de contrat (FullTime, PartTime, Intern, Contract, Temporary) |
| `department_id` | STRING | ID du service auquel appartient ce poste |
| `location_ids` | STRING | ID des lieux de ce poste sous forme de tableau JSON |
| `interview_plan_id` | STRING | ID du plan d'entretiens attribué à ce poste |
| `requisition_id` | STRING | ID de réquisition de ce poste (s'il est configuré) |
| `created_at` | TIMESTAMP | Horodatage de création du job |
| `updated_at` | TIMESTAMP | Horodatage de dernière mise à jour du job |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | Non disponible | - |
| **Chargement de l'historique** | Non disponible | - |

***

## Notes

* Les colonnes de type liste (`email_addresses`, `phone_numbers`, `social_links`, `tags`, `application_ids`, `location_ids`) sont stockées sous forme de tableaux JSON dans une colonne STRING.
* Tous les rapports sont des instantanés complets des données actuelles : ni fenêtre de rattrapage ni chargement de l'historique.
