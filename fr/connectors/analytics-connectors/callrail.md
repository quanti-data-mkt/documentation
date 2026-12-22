---
description: 'Connectez CallRail à QUANTI: en suivant notre guide de configuration.'
---

# CallRail

{% hint style="info" %}
Synchronisez vos données de suivi d'appels CallRail (appels, soumissions de formulaires, sociétés, trackers) dans votre data warehouse pour l'attribution marketing et l'analyse des leads.
{% endhint %}

***

## Prérequis

* Un compte CallRail avec accès à **Integrations > API Keys**.
* Votre **Account ID** CallRail : le nombre à neuf chiffres situé après `/a/` dans l'URL de votre tableau de bord CallRail.

***

## Authentification

Le connecteur utilise une **clé API**, envoyée dans l'en-tête Authorization de chaque requête, accompagnée de votre Account ID.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Générez une clé API**

Dans CallRail, sélectionnez **Integrations** dans le menu de navigation de gauche, puis **Data Access > API Keys**, et cliquez sur **Create New API v3 Key**. La clé n'est affichée qu'une seule fois.
{% endstep %}

{% step %}
**Saisissez votre clé API et votre Account ID**

Saisissez la **API Key** et votre **Account ID** (le nombre à neuf chiffres situé après `/a/` dans l'URL de votre tableau de bord CallRail).
{% endstep %}

{% step %}
**Choisissez vos rapports**

Choisissez les rapports à synchroniser.
{% endstep %}
{% endstepper %}

***

## Modèle de données

```mermaid
erDiagram
    companies {
        STRING id PK
        STRING name
        STRING status
    }
    trackers {
        STRING id PK
        STRING company_id
        STRING type
    }
    calls {
        STRING id PK
        TIMESTAMP start_time
        STRING company_id
        STRING tracker_id
        INTEGER duration
    }
    form_submissions {
        STRING id PK
        TIMESTAMP start_time
        STRING company_id
        STRING tracker_id
    }
    companies ||--o{ trackers : "owns"
    companies ||--o{ calls : "receives"
    companies ||--o{ form_submissions : "receives"
    trackers ||--o{ calls : "tracks"
    trackers ||--o{ form_submissions : "tracks"
```

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 4 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

## Tables de dimensions

### Companies

Liste des entreprises (sous-comptes) du compte CallRail.

Table: `companies`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de l'entreprise (préfixe COM) |
| `name` | STRING | Nom de l'entreprise |
| `status` | STRING | Statut de l'entreprise (active, désactivée) |
| `created_at` | TIMESTAMP | Horodatage de création de l'entreprise (ISO 8601) |
| `disabled_at` | TIMESTAMP | Horodatage de désactivation de l'entreprise (ISO 8601), null si active |

</details>

### Trackers

Liste des numéros de call tracking (trackers de source et de session) configurés dans le compte.

Table: `trackers`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique du tracker (préfixe TRK) |
| `name` | STRING | Nom du tracker |
| `type` | STRING | Type de tracker : source (statique) ou session (pool dynamique) |
| `status` | STRING | Statut du tracker (active, disabled) |
| `company_id` | STRING | ID de l'entreprise à laquelle appartient ce tracker (préfixe COM) |
| `company_name` | STRING | Nom de l'entreprise à laquelle appartient ce tracker |
| `source_name` | STRING | Nom de la source de tracking associée à ce tracker |
| `created_at` | TIMESTAMP | Horodatage de création du tracker (ISO 8601) |

</details>

## Tables de faits

### Calls

Appels entrants et sortants quotidiens avec attribution, durée et informations client.

Table: `calls`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de l'appel (préfixe CAL) |
| `answered` | BOOLEAN | Indique si l'appel a été décroché |
| `direction` | STRING | Sens de l'appel : entrant ou sortant |
| `start_time` | TIMESTAMP | Horodatage de début de l'appel (ISO 8601 avec fuseau horaire) |
| `customer_name` | STRING | Nom de l'appelant |
| `customer_phone_number` | STRING | Numéro de téléphone de l'appelant au format E.164 |
| `customer_city` | STRING | Ville de l'appelant, d'après la géolocalisation du numéro de téléphone |
| `customer_state` | STRING | État de l'appelant (abréviation à 2 caractères) |
| `customer_country` | STRING | Code pays de l'appelant |
| `tracking_phone_number` | STRING | Numéro de téléphone de suivi ayant reçu l'appel (E.164) |
| `business_phone_number` | STRING | Numéro de téléphone de l'entreprise ayant répondu à l'appel (E.164) |
| `voicemail` | BOOLEAN | Indique si l'appel s'est terminé sur la messagerie vocale |
| `recording_duration` | STRING | Durée de l'enregistrement en secondes (chaîne, peut être null) |
| `source` | STRING | Catégorie de la source de trafic à l'origine de l'appel |
| `source_name` | STRING | Nom de la source de tracking (par ex. Google Ads, Organic Search) |
| `campaign` | STRING | Nom de la campagne associée à l'appel |
| `keywords` | STRING | Mots-clés de recherche ayant déclenché l'appel |
| `lead_status` | STRING | Statut de qualification du lead (good_lead, not_a_lead, not_scored) |
| `tracker_id` | STRING | ID du numéro de tracking (préfixe TRK) |
| `company_id` | STRING | ID de l'entreprise associée à l'appel (préfixe COM) |
| `first_call` | BOOLEAN | Indique s'il s'agit du premier appel de l'appelant vers ce numéro |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `duration` | INTEGER | Durée de l'appel en secondes |

</details>

### Form Submissions

Soumissions de formulaires quotidiennes avec attribution et informations client.

Table: `form_submissions`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` (clé) | STRING | Identifiant unique de l'envoi du formulaire |
| `company_id` | STRING | ID de l'entreprise associée à la soumission de formulaire (préfixe COM) |
| `company_name` | STRING | Nom de l'entreprise associée |
| `start_time` | TIMESTAMP | Horodatage de soumission du formulaire (ISO 8601 avec fuseau horaire) |
| `customer_name` | STRING | Nom de l'expéditeur du formulaire |
| `customer_phone_number` | STRING | Numéro de téléphone de l'expéditeur du formulaire au format E.164 |
| `customer_city` | STRING | Ville de l'expéditeur du formulaire |
| `customer_state` | STRING | État de l'expéditeur du formulaire (abréviation à 2 caractères) |
| `customer_country` | STRING | Code pays de l'expéditeur du formulaire |
| `tracking_phone_number` | STRING | Numéro de téléphone de suivi associé au formulaire (E.164) |
| `landing_page_url` | STRING | URL de la page où le formulaire est apparu |
| `source_name` | STRING | Nom de la source de tracking (par ex. Google Ads, Organic Search) |
| `source` | STRING | Catégorie de la source de trafic à l'origine de l'envoi du formulaire |
| `campaign` | STRING | Nom de la campagne associée à l'envoi du formulaire |
| `keywords` | STRING | Mots-clés de recherche ayant déclenché l'envoi du formulaire |
| `lead_status` | STRING | Statut de qualification du lead (good_lead, not_a_lead, not_scored) |
| `utm_source` | STRING | Paramètre UTM source de l'URL d'envoi du formulaire |
| `utm_medium` | STRING | Paramètre UTM medium de l'URL d'envoi du formulaire |
| `utm_campaign` | STRING | Paramètre UTM campaign de l'URL d'envoi du formulaire |
| `tracker_id` | STRING | ID du numéro de tracking associé au formulaire (préfixe TRK) |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne, hebdomadaire |
| **Heure de synchronisation** | 3 h 00 | - |
| **Fenêtre de rattrapage** | 5 jours | 1, 3, 5 jours |
| **Chargement de l'historique** | Jusqu'à 365 jours | 3, 6, 12 mois ou dates personnalisées |

***

## Notes

* `recording_duration` est stocké sous forme de texte (STRING), contrairement à `duration`.
