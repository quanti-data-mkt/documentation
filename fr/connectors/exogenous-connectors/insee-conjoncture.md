---
description: 'Connectez INSEE Conjoncture à QUANTI: en suivant notre guide de configuration'
---

# INSEE Conjoncture

{% hint style="info" %}
**Connecteur exogène** : indicateurs macroéconomiques français de l'INSEE (confiance des ménages, prix à la consommation, climat des affaires, chiffre d'affaires de la vente à distance). Chaque rapport correspond à une série mensuelle officielle, identique pour tous les projets. Joignez-les par date pour expliquer les variations de ventes, ou utilisez-les comme variables de contrôle pour le Marketing Mix Modeling (MMM).
{% endhint %}

***

## Prérequis

* Aucun : ni compte ni identifiants ne sont nécessaires.

***

## Authentification

Aucune authentification n'est requise.

***

## Instructions de configuration

{% stepper %}
{% step %}
**Sélectionnez le pays**

Sélectionnez le pays des indicateurs macroéconomiques. **France** est la seule option.
{% endstep %}

{% step %}
**Choisissez vos indicateurs**

Choisissez les indicateurs à synchroniser. Chaque indicateur correspond à une série mensuelle.
{% endstep %}

{% step %}
**Nommez votre connecteur**

Donnez un nom au connecteur, puis cliquez sur **Create**.
{% endstep %}
{% endstepper %}

***

## Modèle de données

Chaque rapport est une série mensuelle indépendante. Joignez-les à vos propres données sur `period` (premier jour du mois).

```mermaid
erDiagram
    household_confidence {
        STRING idbank PK
        DATE period PK
        FLOAT value
    }
    consumer_price_index {
        STRING idbank PK
        DATE period PK
        FLOAT value
    }
    business_climate {
        STRING idbank PK
        DATE period PK
        FLOAT value
    }
    distance_selling_turnover {
        STRING idbank PK
        DATE period PK
        FLOAT value
    }
```

***

## Rapports disponibles

### Household confidence (France)

Indicateur synthétique de confiance des ménages, issu de l'enquête mensuelle de conjoncture auprès des ménages de l'INSEE (corrigé des variations saisonnières, base 100 = moyenne de longue période). Une ligne par mois. Série INSEE `001587668`.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `idbank` | STRING | Identifiant de la série INSEE (idBank) (clé primaire) |
| `title_en` | STRING | Titre anglais de la série INSEE |
| `period` | DATE | Mois d'observation, premier jour du mois (YYYY-MM-01) (clé primaire) |
| `freq` | STRING | Fréquence de la série (M = mensuelle) |
| `obs_status` | STRING | Statut de l'observation (A = normale/définitive) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur de l'indice de confiance (base 100 = moyenne de longue période) |

### Consumer Price Index (France)

Indice des prix à la consommation (IPC) : ensemble des ménages, France, ensemble des postes, corrigé des variations saisonnières (base 100 = année 2025, eCOICOPv2). Une ligne par mois. Série INSEE `011814131`.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `idbank` | STRING | Identifiant de la série INSEE (idBank) (clé primaire) |
| `title_en` | STRING | Titre anglais de la série INSEE |
| `period` | DATE | Mois d'observation, premier jour du mois (YYYY-MM-01) (clé primaire) |
| `freq` | STRING | Fréquence de la série (M = mensuelle) |
| `obs_status` | STRING | Statut de l'observation (A = normale/définitive) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur de l'IPC (indice, base 100 = année 2025) |

### Business climate (France)

Indicateur synthétique du climat des affaires : tous secteurs, France métropolitaine (base 100 = moyenne de longue période). Une ligne par mois. Série INSEE `001565530`.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `idbank` | STRING | Identifiant de la série INSEE (idBank) (clé primaire) |
| `title_en` | STRING | Titre anglais de la série INSEE |
| `period` | DATE | Mois d'observation, premier jour du mois (YYYY-MM-01) (clé primaire) |
| `freq` | STRING | Fréquence de la série (M = mensuelle) |
| `obs_status` | STRING | Statut de l'observation (A = normale/définitive) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur de l'indice du climat des affaires (base 100 = moyenne de longue période) |

### Distance-selling turnover (France)

Indice de chiffre d'affaires de la vente à distance : France, vente par correspondance et commerce de détail sur Internet (NAF 47.91), brut (non corrigé des variations saisonnières). Une ligne par mois. Série INSEE `010770790`.

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `idbank` | STRING | Identifiant de la série INSEE (idBank) (clé primaire) |
| `title_en` | STRING | Titre anglais de la série INSEE |
| `period` | DATE | Mois d'observation, premier jour du mois (YYYY-MM-01) (clé primaire) |
| `freq` | STRING | Fréquence de la série (M = mensuelle) |
| `obs_status` | STRING | Statut de l'observation (DEF = définitive, SD = semi-définitive) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur de l'indice de chiffre d'affaires (base 100) |

***

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Mensuelle | - |
| **Heure de synchronisation** | 3 h 00 | - |

***

## Notes

* Les données sont rafraîchies chaque mois : le mois le plus récent peut ne pas être encore disponible.
* Le calendrier de publication varie selon les séries : confiance des ménages et climat des affaires vers la fin de chaque mois, prix à la consommation en milieu de mois (provisoires, puis définitifs environ deux semaines plus tard), chiffre d'affaires de la vente à distance avec un décalage de 30 à 40 jours.
