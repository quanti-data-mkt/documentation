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

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 4 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Business climate (France)

Indicateur synthétique du climat des affaires, tous secteurs, France métropolitaine (INSEE, base 100 = moyenne de long terme). Une ligne par mois, valeur = indice de climat. Série mensuelle publiée par l'INSEE vers la fin de chaque mois ; actualisée chaque mois dans QUANTI:, le mois le plus récent peut donc ne pas encore être disponible. idBank 001565530. Mesurer le climat économique général en France. Utile comme contexte macroéconomique pour le storytelling et comme variable de contrôle exogène dans un MMM.

Table: `business_climate`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `idbank` (clé) | STRING | Identifiant de la série INSEE (idBank) |
| `title_en` | STRING | Titre anglais de la série INSEE |
| `period` (clé) | DATE | Mois d'observation, premier jour du mois (YYYY-MM-01) |
| `freq` | STRING | Fréquence de la série (M = mensuelle) |
| `obs_status` | STRING | Statut de l'observation (A = normal/définitif) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur de l'indice du climat des affaires (base 100 = moyenne de long terme) |

</details>

### Consumer Price Index (France)

Indice des prix à la consommation (IPC), ensemble des ménages, France, ensemble des produits, corrigé des variations saisonnières (INSEE, base 2025, eCOICOPv2). Une ligne par mois, valeur = indice des prix. Série mensuelle publiée par l'INSEE à la mi-mois (provisoire, puis définitive environ 2 semaines plus tard) ; actualisée chaque mois dans QUANTI:, le mois le plus récent peut donc ne pas encore être disponible. idBank 011814131. Mesurer l'inflation et le pouvoir d'achat. Déflater votre chiffre d'affaires en euros constants, ou expliquer l'évolution du panier moyen au regard du contexte des prix.

Table: `consumer_price_index`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `idbank` (clé) | STRING | Identifiant de la série INSEE (idBank) |
| `title_en` | STRING | Titre anglais de la série INSEE |
| `period` (clé) | DATE | Mois d'observation, premier jour du mois (YYYY-MM-01) |
| `freq` | STRING | Fréquence de la série (M = mensuelle) |
| `obs_status` | STRING | Statut de l'observation (A = normal/définitif) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur de l'IPC (indice, base 100 = année 2025) |

</details>

### Distance-selling turnover (France)

Indice de chiffre d'affaires de la vente à distance : France, vente par correspondance et commerce en ligne (INSEE, NAF 47.91). Une ligne par mois, value = indice de chiffre d'affaires (brut, non corrigé des variations saisonnières). Série mensuelle publiée avec environ 30 à 40 jours de décalage ; actualisée chaque mois dans QUANTI:, si bien que le mois le plus récent peut ne pas encore être disponible. idBank 010770790. Comparer vos propres ventes en ligne à la tendance du marché français de la vente à distance / e-commerce. Substitut ouvert INSEE aux chiffres sectoriels de la FEVAD.

Table: `distance_selling_turnover`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `idbank` (clé) | STRING | Identifiant de la série INSEE (idBank) |
| `title_en` | STRING | Titre anglais de la série INSEE |
| `period` (clé) | DATE | Mois d'observation, premier jour du mois (YYYY-MM-01) |
| `freq` | STRING | Fréquence de la série (M = mensuelle) |
| `obs_status` | STRING | Statut de l'observation (DEF = définitif, SD = semi-définitif) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur de l'indice de chiffre d'affaires (base 100) |

</details>

### Household confidence (France)

Indicateur synthétique de confiance des ménages (enquête mensuelle de conjoncture INSEE auprès des ménages, CVS, base 100 = moyenne de long terme). Une ligne par mois, valeur = indice de confiance. Série mensuelle publiée par l'INSEE vers la fin de chaque mois ; rafraîchie chaque mois dans QUANTI:, le mois le plus récent peut donc ne pas encore être disponible. idBank 001587668. Indicateur indirect de l'intention d'achat. À corréler avec vos ventes ou à utiliser comme variable de contrôle exogène dans un Marketing Mix Modeling (MMM) pour tenir compte du moral des consommateurs.

Table: `household_confidence`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `idbank` (clé) | STRING | Identifiant de la série INSEE (idBank) |
| `title_en` | STRING | Titre anglais de la série INSEE |
| `period` (clé) | DATE | Mois d'observation, premier jour du mois (YYYY-MM-01) |
| `freq` | STRING | Fréquence de la série (M = mensuelle) |
| `obs_status` | STRING | Statut de l'observation (A = normal/définitif) |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `value` | FLOAT | Valeur de l'indice de confiance (base 100 = moyenne de long terme) |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Mensuelle | - |
| **Heure de synchronisation** | 3 h 00 | - |

***

## Notes

* Les données sont rafraîchies chaque mois : le mois le plus récent peut ne pas être encore disponible.
* Le calendrier de publication varie selon les séries : confiance des ménages et climat des affaires vers la fin de chaque mois, prix à la consommation en milieu de mois (provisoires, puis définitifs environ deux semaines plus tard), chiffre d'affaires de la vente à distance avec un décalage de 30 à 40 jours.
