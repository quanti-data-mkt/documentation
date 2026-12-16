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

## Rapports disponibles

### Candidates

Une ligne par candidat, avec ses coordonnées et ses métadonnées.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique du candidat (clé primaire) |
| `name` | STRING | Nom complet du candidat |
| `primary_email` | STRING | Valeur de l'adresse e-mail principale |
| `primary_email_type` | STRING | Type de l'adresse e-mail principale (Work, Personal, etc.) |
| `email_addresses` | STRING | Toutes les adresses e-mail, sous forme de tableau JSON |
| `phone_numbers` | STRING | Numéros de téléphone, sous forme de tableau JSON |
| `social_links` | STRING | Liens vers les profils sociaux, sous forme de tableau JSON |
| `tags` | STRING | Tags du candidat, sous forme de tableau JSON |
| `position` | STRING | Poste ou intitulé de fonction actuel |
| `company` | STRING | Employeur actuel |
| `school` | STRING | École ou université fréquentée |
| `application_ids` | STRING | Liste des identifiants de candidatures de ce candidat, sous forme de tableau JSON |
| `profile_url` | STRING | URL du profil du candidat dans Ashby |
| `created_at` | TIMESTAMP | Horodatage de la création de la fiche candidat |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour de la fiche candidat |

### Applications

Une ligne par candidature, avec son étape, son statut et sa source.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la candidature (clé primaire) |
| `candidate_id` | STRING | Identifiant du candidat associé à cette candidature |
| `job_id` | STRING | Identifiant du poste auquel se rattache cette candidature |
| `interview_stage_id` | STRING | Identifiant de l'étape d'entretien en cours |
| `status` | STRING | Statut de la candidature (Active, Hired, Archived, Lead) |
| `source_id` | STRING | Identifiant du canal de sourcing |
| `source_label` | STRING | Libellé du canal de sourcing (par exemple LinkedIn, Referral) |
| `credited_to_user_id` | STRING | Identifiant de l'utilisateur crédité du sourcing de cette candidature |
| `created_at` | TIMESTAMP | Horodatage de la création de la candidature |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour de la candidature |

### Jobs

Une ligne par poste, avec son statut, son département et sa localisation.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique du poste (clé primaire) |
| `title` | STRING | Intitulé du poste |
| `status` | STRING | Statut du poste (Draft, Open, Closed, Archived) |
| `employment_type` | STRING | Type de contrat (FullTime, PartTime, Intern, Contract, Temporary) |
| `department_id` | STRING | Identifiant du département auquel se rattache ce poste |
| `location_ids` | STRING | Identifiants des localisations de ce poste, sous forme de tableau JSON |
| `interview_plan_id` | STRING | Identifiant du plan d'entretien attribué à ce poste |
| `requisition_id` | STRING | Identifiant de la demande de recrutement de ce poste (si configurée) |
| `created_at` | TIMESTAMP | Horodatage de la création du poste |
| `updated_at` | TIMESTAMP | Horodatage de la dernière mise à jour du poste |

### Job Postings

Une ligne par offre d'emploi, publiée ou non.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de l'offre d'emploi (clé primaire) |
| `job_id` | STRING | Identifiant du poste auquel se rattache cette offre |
| `title` | STRING | Intitulé de l'offre d'emploi |
| `status` | STRING | Statut de l'offre (Published, Unpublished) |
| `employment_type` | STRING | Type de contrat (FullTime, PartTime, Intern, Contract, Temporary) |
| `location_id` | STRING | Identifiant de la localisation associée à cette offre |
| `is_remote` | BOOLEAN | Indique si le poste est entièrement à distance |
| `workplace_type` | STRING | Type de lieu de travail (OnSite, Remote, Hybrid) |
| `published_at` | TIMESTAMP | Horodatage de la publication de l'offre |
| `apply_url` | STRING | URL pour postuler à cette offre d'emploi |
| `job_url` | STRING | URL de la page de l'offre d'emploi |

***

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
