---
description: 'Connectez Chrome UX Report à QUANTI: en suivant notre guide de configuration.'
---

# Chrome UX Report

<a href="https://dbdiagram.io/d/[Chrome-UX-Report]-6afdd823d4a729077d2de1ef" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Présentation

Le connecteur Chrome UX Report vous donne les performances web en conditions réelles des sites que vous suivez, les vôtres et ceux de vos concurrents, telles que Google les mesure auprès des utilisateurs de Chrome via l'API [Chrome UX Report](https://developer.chrome.com/docs/crux) (CrUX). Utilisez-le pour suivre vos Core Web Vitals (LCP, INP, CLS) jour après jour, voir comment ils ont évolué sur les 9 derniers mois, comparer votre vitesse de chargement et votre réactivité à celles de vos concurrents, et les rapprocher de vos résultats SEO et de conversion.

{% hint style="info" %}
Chrome UX Report est un connecteur **Market Insights** qui s'exécute dans votre propre projet : il utilise **votre** clé API Google et charge les données dans votre propre dataset, comme un connecteur classique.
{% endhint %}

***

## Prérequis

* Un projet Google Cloud dans lequel vous pouvez activer des API et créer des identifiants.
* Les sites à suivre doivent être publics et recevoir suffisamment de trafic Chrome. Google ne publie pas le seuil : un site situé en dessous ne renvoie aucune donnée.

***

## Authentification

Le connecteur s'authentifie avec une clé API Google. La même clé lit l'API quotidienne Chrome UX Report et son API History. Les deux sont gratuites et partagent un quota de 150 requêtes par minute et par projet Google Cloud.

{% stepper %}
{% step %}
#### Comment activer l'API ?

Dans la [console Google Cloud](https://console.cloud.google.com/), ouvrez **APIs & Services > Library**, recherchez **Chrome UX Report API** et cliquez sur **Enable**.
{% endstep %}

{% step %}
#### Comment créer la clé ?

Ouvrez **APIs & Services > Credentials**, cliquez sur **Create credentials > API key** et copiez la clé (elle commence par `AIza`).
{% endstep %}

{% step %}
#### Comment restreindre la clé ?

Cliquez sur la clé, réglez **API restrictions** sur **Restrict key**, sélectionnez **Chrome UX Report API** et enregistrez. La clé ne peut alors plus être utilisée pour aucune autre API Google.
{% endstep %}
{% endstepper %}

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Saisissez votre clé API

Collez votre clé API Google. QUANTI: la vérifie avec une requête de test avant d'aller plus loin.
{% endstep %}

{% step %}
#### Ajoutez les sites à suivre

Ajoutez chaque site sous la forme d'une **origin** : `https://` suivi de l'hôte exact, sans aucun chemin, par exemple `https://www.example.com`. Chrome UX Report traite `https://www.example.com` et `https://example.com` comme deux sites différents : saisissez celui sur lequel vos visiteurs arrivent réellement.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Ce nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et vos tables y seront placées.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 3 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

{% hint style="info" %}
Chaque exécution est **ajoutée à la suite** : deux exécutions qui voient la même fenêtre donnent plusieurs copies de la même ligne. Une nouvelle semaine sort une fois par semaine, donc les exécutions quotidiennes intermédiaires chargent de nouveau la même semaine. Conservez la copie la plus récente par site, appareil et fenêtre avant d'agréger :

```sql
SELECT * FROM core_web_vitals_weekly
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY _quanti_ad_account, form_factor, collection_last_date
  ORDER BY _quanti_loaded_at DESC) = 1
```

Pour `crux_metrics`, ajoutez `metric` et `bin_label` au `PARTITION BY`.
{% endhint %}

### Core Web Vitals

Core Web Vitals de chaque site que vous suivez, mesurés par Google sur de vrais utilisateurs de Chrome sur une fenêtre glissante de 28 jours. Une ligne par site, appareil et jour : 75e percentile et parts « bon » / « à améliorer » / « mauvais » de LCP, INP, CLS, FCP et TTFB. Google met à jour la fenêtre chaque jour avec environ deux jours de retard ; les jours passés ne peuvent pas être rechargés. Suivre jour par jour la vitesse de chargement et la réactivité réelles de votre site et les comparer à celles de vos concurrents.

Table: `core_web_vitals`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `form_factor` (clé) | STRING | Appareil couvert par la mesure : PHONE, DESKTOP, TABLET, ou ALL pour tous les appareils confondus. |
| `collection_first_date` | DATE | Premier jour de la fenêtre de 28 jours agrégée par Google (heure du Pacifique). |
| `collection_last_date` (clé) | DATE | Dernier jour de la fenêtre de 28 jours agrégée par Google (heure du Pacifique). C'est aussi le _quanti_date de la ligne. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `lcp_p75` | FLOAT | Largest Contentful Paint au 75e percentile (ms) : 75 % des chargements de page ont fait au moins aussi bien. |
| `lcp_good` | FLOAT | Part des chargements de page avec un bon Largest Contentful Paint (inférieur à 2500 ms), entre 0 et 1. |
| `lcp_needs_improvement` | FLOAT | Part des chargements de page dont le Largest Contentful Paint est à améliorer (de 2500 ms à 4000 ms), entre 0 et 1. |
| `lcp_poor` | FLOAT | Part des chargements de page avec un mauvais Largest Contentful Paint (supérieur à 4000 ms), entre 0 et 1. |
| `inp_p75` | FLOAT | Interaction to Next Paint au 75e percentile (ms) : 75 % des chargements de page ont fait au moins aussi bien. |
| `inp_good` | FLOAT | Part des chargements de page avec une bonne Interaction to Next Paint (inférieure à 200 ms), entre 0 et 1. |
| `inp_needs_improvement` | FLOAT | Part des chargements de page dont l'Interaction to Next Paint est à améliorer (de 200 ms à 500 ms), entre 0 et 1. |
| `inp_poor` | FLOAT | Part des chargements de page avec une mauvaise Interaction to Next Paint (supérieure à 500 ms), entre 0 et 1. |
| `cls_p75` | FLOAT | Cumulative Layout Shift au 75e percentile (score sans unité) : 75 % des chargements de page ont fait au moins aussi bien. |
| `cls_good` | FLOAT | Part des chargements de page avec un bon Cumulative Layout Shift (inférieur à 0.1), entre 0 et 1. |
| `cls_needs_improvement` | FLOAT | Part des chargements de page dont le Cumulative Layout Shift est à améliorer (de 0.1 à 0.25), entre 0 et 1. |
| `cls_poor` | FLOAT | Part des chargements de page avec un mauvais Cumulative Layout Shift (supérieur à 0.25), entre 0 et 1. |
| `fcp_p75` | FLOAT | First Contentful Paint au 75e percentile (ms) : 75 % des chargements de page ont fait au moins aussi bien. |
| `fcp_good` | FLOAT | Part des chargements de page avec un bon First Contentful Paint (inférieur à 1800 ms), entre 0 et 1. |
| `fcp_needs_improvement` | FLOAT | Part des chargements de page dont le First Contentful Paint est à améliorer (de 1800 ms à 3000 ms), entre 0 et 1. |
| `fcp_poor` | FLOAT | Part des chargements de page avec un mauvais First Contentful Paint (supérieur à 3000 ms), entre 0 et 1. |
| `ttfb_p75` | FLOAT | Time to First Byte au 75e percentile (ms) : 75 % des chargements de page ont fait au moins aussi bien. |
| `ttfb_good` | FLOAT | Part des chargements de page avec un bon Time to First Byte (inférieur à 800 ms), entre 0 et 1. |
| `ttfb_needs_improvement` | FLOAT | Part des chargements de page dont le Time to First Byte est à améliorer (de 800 ms à 1800 ms), entre 0 et 1. |
| `ttfb_poor` | FLOAT | Part des chargements de page avec un mauvais Time to First Byte (supérieur à 1800 ms), entre 0 et 1. |

</details>

### Core Web Vitals (weekly history)

Historique hebdomadaire des Core Web Vitals de chaque site suivi, issu de l'API Chrome UX Report History. Une ligne par site, appareil et semaine : 75e centile et parts bon / à améliorer / mauvais de LCP, INP, CLS, FCP et TTFB, chacun sur une fenêtre de 28 jours se terminant un samedi. Une exécution quotidienne ajoute la dernière semaine publiée par Google ; une exécution d'historique ajoute les semaines se terminant dans sa plage, jusqu'aux 40 dernières semaines (environ 9 mois). Une même semaine peut être ajoutée plusieurs fois : garder le _quanti_loaded_at le plus récent par site, appareil et collection_last_date ; une semaine sans trafic Chrome suffisant reste vide. Voyez comment la vitesse de chargement et la réactivité réelles de votre site ont évolué ces derniers mois, et comparez-les à celles de vos concurrents, dès la première exécution.

Table: `core_web_vitals_weekly`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `form_factor` (clé) | STRING | Appareil couvert par la mesure : PHONE, DESKTOP, TABLET, ou ALL pour tous les appareils confondus. |
| `collection_first_date` | DATE | Premier jour de la fenêtre de 28 jours agrégée par Google (heure du Pacifique). |
| `collection_last_date` (clé) | DATE | Dernier jour de la fenêtre de 28 jours agrégée par Google (heure du Pacifique). C'est aussi le _quanti_date de la ligne. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `lcp_p75` | FLOAT | Largest Contentful Paint au 75e percentile (ms) : 75 % des chargements de page ont fait au moins aussi bien. |
| `lcp_good` | FLOAT | Part des chargements de page avec un bon Largest Contentful Paint (inférieur à 2500 ms), entre 0 et 1. |
| `lcp_needs_improvement` | FLOAT | Part des chargements de page dont le Largest Contentful Paint est à améliorer (de 2500 ms à 4000 ms), entre 0 et 1. |
| `lcp_poor` | FLOAT | Part des chargements de page avec un mauvais Largest Contentful Paint (supérieur à 4000 ms), entre 0 et 1. |
| `inp_p75` | FLOAT | Interaction to Next Paint au 75e percentile (ms) : 75 % des chargements de page ont fait au moins aussi bien. |
| `inp_good` | FLOAT | Part des chargements de page avec une bonne Interaction to Next Paint (inférieure à 200 ms), entre 0 et 1. |
| `inp_needs_improvement` | FLOAT | Part des chargements de page dont l'Interaction to Next Paint est à améliorer (de 200 ms à 500 ms), entre 0 et 1. |
| `inp_poor` | FLOAT | Part des chargements de page avec une mauvaise Interaction to Next Paint (supérieure à 500 ms), entre 0 et 1. |
| `cls_p75` | FLOAT | Cumulative Layout Shift au 75e percentile (score sans unité) : 75 % des chargements de page ont fait au moins aussi bien. |
| `cls_good` | FLOAT | Part des chargements de page avec un bon Cumulative Layout Shift (inférieur à 0.1), entre 0 et 1. |
| `cls_needs_improvement` | FLOAT | Part des chargements de page dont le Cumulative Layout Shift est à améliorer (de 0.1 à 0.25), entre 0 et 1. |
| `cls_poor` | FLOAT | Part des chargements de page avec un mauvais Cumulative Layout Shift (supérieur à 0.25), entre 0 et 1. |
| `fcp_p75` | FLOAT | First Contentful Paint au 75e percentile (ms) : 75 % des chargements de page ont fait au moins aussi bien. |
| `fcp_good` | FLOAT | Part des chargements de page avec un bon First Contentful Paint (inférieur à 1800 ms), entre 0 et 1. |
| `fcp_needs_improvement` | FLOAT | Part des chargements de page dont le First Contentful Paint est à améliorer (de 1800 ms à 3000 ms), entre 0 et 1. |
| `fcp_poor` | FLOAT | Part des chargements de page avec un mauvais First Contentful Paint (supérieur à 3000 ms), entre 0 et 1. |
| `ttfb_p75` | FLOAT | Time to First Byte au 75e percentile (ms) : 75 % des chargements de page ont fait au moins aussi bien. |
| `ttfb_good` | FLOAT | Part des chargements de page avec un bon Time to First Byte (inférieur à 800 ms), entre 0 et 1. |
| `ttfb_needs_improvement` | FLOAT | Part des chargements de page dont le Time to First Byte est à améliorer (de 800 ms à 1800 ms), entre 0 et 1. |
| `ttfb_poor` | FLOAT | Part des chargements de page avec un mauvais Time to First Byte (supérieur à 1800 ms), entre 0 et 1. |

</details>

### CrUX Metrics (detailed)

Distribution complète de chaque métrique du Chrome UX Report pour chaque site que vous suivez, sur une fenêtre glissante de 28 jours. Une ligne par site, appareil, jour, métrique et compartiment : compartiments d'histogramme avec leur part et le 75e percentile, plus des métriques de fraction comme les types de navigation. Google met à jour la fenêtre chaque jour avec environ deux jours de retard ; les jours passés ne peuvent pas être rechargés. Aller au-delà des Core Web Vitals : voir la distribution complète de chaque métrique et la façon dont les visiteurs naviguent sur votre site.

Table: `crux_metrics`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `form_factor` (clé) | STRING | Appareil couvert par la mesure : PHONE, DESKTOP, TABLET, ou ALL pour tous les appareils confondus. |
| `metric` (clé) | STRING | Nom de la métrique CrUX tel que renvoyé par Google (ex. largest_contentful_paint, navigation_types). |
| `bin_label` (clé) | STRING | Tranche de la distribution : 'start-end' pour un histogramme (par ex. 0-2500, 4000+), ou le nom de la catégorie pour une métrique de fraction (par ex. navigate, reload). |
| `bin_start` | FLOAT | Borne inférieure de l'intervalle de l'histogramme, dans l'unité de la métrique. Vide pour les métriques en fraction. |
| `bin_end` | FLOAT | Borne supérieure de la tranche de l'histogramme, dans l'unité de la métrique. Vide pour la dernière tranche et pour les métriques en fraction. |
| `p75` | FLOAT | 75e centile de la métrique, répété sur chacune de ses tranches. Vide pour les métriques de fraction. |
| `collection_first_date` | DATE | Premier jour de la fenêtre de 28 jours agrégée par Google (heure du Pacifique). |
| `collection_last_date` (clé) | DATE | Dernier jour de la fenêtre de 28 jours agrégée par Google (heure du Pacifique). C'est aussi le _quanti_date de la ligne. |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `density` | FLOAT | Part des chargements de page dans cette tranche, entre 0 et 1. Les tranches d'une même métrique totalisent environ 1. |

</details>

<!-- End of the pre-built reports -->

## Planification

| Paramètre | Valeur par défaut | Options |
|---|---|---|
| **Fréquence** | Quotidienne | Quotidienne |
| **Heure de synchronisation** | 6 h 00 | - |
| **Fenêtre de rattrapage** | - | Non disponible |
| **Chargement de l'historique** | - | 3, 6 ou 9 mois, ou dates personnalisées, jusqu'à 280 jours (40 semaines). Les semaines passées ne vont que dans `core_web_vitals_weekly` |

{% hint style="warning" %}
L'API Chrome UX Report ne renvoie que la fenêtre de 28 jours en cours, sans paramètre de date. L'historique quotidien de `core_web_vitals` et de `crux_metrics` commence le jour où vous créez le connecteur, et un jour qui n'a pas été chargé ne peut pas être rechargé plus tard. Pour le passé, lancez un chargement d'historique : il remplit `core_web_vitals_weekly` avec les points hebdomadaires de la plage que vous choisissez.
{% endhint %}

***

## Notes

* **Aucune donnée pour un site ou un appareil** : Google ne publie que les sites qui reçoivent suffisamment de trafic Chrome. Un site ou un appareil situé sous le seuil est ignoré et n'obtient aucune ligne pour la journée ; la synchronisation réussit tout de même.
* **Utilisateurs réels uniquement** : les valeurs proviennent des utilisateurs de Chrome qui ont accepté de partager leurs statistiques d'utilisation, et non de tests en laboratoire comme les scores PageSpeed Insights.
* **Arrondi** : Google arrondit les parts à 4 décimales.
* **Attribution** : les données Chrome UX Report de Google sont sous licence [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Mentionnez « Chrome UX Report, Google » lorsque vous les partagez.
