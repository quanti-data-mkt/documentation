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

## Rapports disponibles

### Calls

Enregistrements quotidiens des appels entrants et sortants, avec attribution, durée et informations sur le client.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de l'appel, préfixe CAL (clé primaire) |
| `answered` | BOOLEAN | Indique si l'appel a été décroché |
| `direction` | STRING | Sens de l'appel : inbound ou outbound |
| `start_time` | TIMESTAMP | Horodatage du début de l'appel (ISO 8601 avec fuseau horaire) |
| `customer_name` | STRING | Nom associé au numéro de l'appelant |
| `customer_phone_number` | STRING | Numéro de téléphone de l'appelant au format E.164 |
| `customer_city` | STRING | Ville de l'appelant, d'après la géolocalisation du numéro de téléphone |
| `customer_state` | STRING | État de l'appelant (abréviation à 2 caractères) |
| `customer_country` | STRING | Code pays de l'appelant |
| `tracking_phone_number` | STRING | Numéro de suivi qui a reçu l'appel (E.164) |
| `business_phone_number` | STRING | Numéro de l'entreprise qui a répondu à l'appel (E.164) |
| `voicemail` | BOOLEAN | Indique si l'appel s'est terminé sur la messagerie vocale |
| `recording_duration` | STRING | Durée de l'enregistrement en secondes (chaîne de caractères, peut être nulle) |
| `source` | STRING | Catégorie de source de trafic à l'origine de l'appel |
| `source_name` | STRING | Nom de la source de suivi (par exemple Google Ads, Organic Search) |
| `campaign` | STRING | Nom de la campagne associée à l'appel |
| `keywords` | STRING | Mots-clés de recherche qui ont déclenché l'appel |
| `lead_status` | STRING | Statut de qualification du lead (good_lead, not_a_lead, not_scored) |
| `tracker_id` | STRING | ID du numéro de suivi, préfixe TRK |
| `company_id` | STRING | ID de la société associée à l'appel, préfixe COM |
| `first_call` | BOOLEAN | Indique s'il s'agit du premier appel de l'appelant vers ce numéro |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `duration` | INTEGER | Durée de l'appel en secondes |

### Form Submissions

Enregistrements quotidiens des soumissions de formulaires, avec attribution et informations sur le client.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la soumission de formulaire (clé primaire) |
| `company_id` | STRING | ID de la société associée à la soumission de formulaire, préfixe COM |
| `company_name` | STRING | Nom de la société associée |
| `start_time` | TIMESTAMP | Horodatage de la soumission du formulaire (ISO 8601 avec fuseau horaire) |
| `customer_name` | STRING | Nom de la personne qui a soumis le formulaire |
| `customer_phone_number` | STRING | Numéro de téléphone de la personne qui a soumis le formulaire, au format E.164 |
| `customer_city` | STRING | Ville de la personne qui a soumis le formulaire |
| `customer_state` | STRING | État de la personne qui a soumis le formulaire (abréviation à 2 caractères) |
| `customer_country` | STRING | Code pays de la personne qui a soumis le formulaire |
| `tracking_phone_number` | STRING | Numéro de suivi associé au formulaire (E.164) |
| `landing_page_url` | STRING | URL de la page où le formulaire était affiché |
| `source_name` | STRING | Nom de la source de suivi (par exemple Google Ads, Organic Search) |
| `source` | STRING | Catégorie de source de trafic à l'origine de la soumission de formulaire |
| `campaign` | STRING | Nom de la campagne associée à la soumission de formulaire |
| `keywords` | STRING | Mots-clés de recherche qui ont déclenché la soumission de formulaire |
| `lead_status` | STRING | Statut de qualification du lead (good_lead, not_a_lead, not_scored) |
| `utm_source` | STRING | Paramètre UTM source de l'URL de la soumission de formulaire |
| `utm_medium` | STRING | Paramètre UTM medium de l'URL de la soumission de formulaire |
| `utm_campaign` | STRING | Paramètre UTM campaign de l'URL de la soumission de formulaire |
| `tracker_id` | STRING | ID du numéro de suivi associé au formulaire, préfixe TRK |

### Companies

Sociétés (sous-comptes) du compte CallRail.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique de la société, préfixe COM (clé primaire) |
| `name` | STRING | Nom de la société |
| `status` | STRING | Statut de la société (active, disabled) |
| `created_at` | TIMESTAMP | Horodatage de création de la société (ISO 8601) |
| `disabled_at` | TIMESTAMP | Horodatage de désactivation de la société (ISO 8601), nul si elle est active |

### Trackers

Numéros de suivi d'appels (trackers de source et de session) configurés dans le compte.

| Colonne | Type | Description |
|---|---|---|
| `id` | STRING | Identifiant unique du tracker, préfixe TRK (clé primaire) |
| `name` | STRING | Nom du tracker |
| `type` | STRING | Type de tracker : source (statique) ou session (pool dynamique) |
| `status` | STRING | Statut du tracker (active, disabled) |
| `company_id` | STRING | ID de la société à laquelle appartient ce tracker, préfixe COM |
| `company_name` | STRING | Nom de la société à laquelle appartient ce tracker |
| `source_name` | STRING | Nom de la source de suivi associée à ce tracker |
| `created_at` | TIMESTAMP | Horodatage de création du tracker (ISO 8601) |

***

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
