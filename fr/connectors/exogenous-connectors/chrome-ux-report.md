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
#### Activez l'API

Dans la [console Google Cloud](https://console.cloud.google.com/), ouvrez **APIs & Services > Library**, recherchez **Chrome UX Report API** et cliquez sur **Enable**.
{% endstep %}

{% step %}
#### Créez la clé

Ouvrez **APIs & Services > Credentials**, cliquez sur **Create credentials > API key** et copiez la clé (elle commence par `AIza`).
{% endstep %}

{% step %}
#### Restreignez la clé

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

## Pre-built reports

Chaque valeur couvre une **fenêtre de 28 jours** de chargements de pages. L'API Chrome UX Report n'a pas de paramètre de date : elle renvoie toujours la dernière fenêtre, que Google actualise une fois par jour, avec environ deux jours de retard sur la date du jour. Le connecteur charge donc un **instantané** à chaque exécution :

* `core_web_vitals` et `crux_metrics` reçoivent la dernière fenêtre, de sorte qu'une exécution quotidienne construit au fil du temps un historique jour par jour.
* `core_web_vitals_weekly` reçoit des fenêtres hebdomadaires issues de l'API History. « Hebdomadaire » désigne le rythme auquel Google publie un nouveau point : chaque point couvre toujours 28 jours et se termine un samedi, si bien que deux points voisins ont trois semaines en commun. Une exécution quotidienne ajoute la dernière semaine publiée par Google. Un chargement d'historique ajoute les semaines qui se terminent dans sa plage de dates, dans la limite des 40 dernières semaines (environ 9 mois).

Utilisez `core_web_vitals` pour la valeur la plus récente, et `core_web_vitals_weekly` pour voir la tendance sur les mois passés.

Chaque site est interrogé pour quatre appareils : `PHONE`, `DESKTOP`, `TABLET`, et `ALL` pour tous les appareils réunis. `collection_last_date` identifie la fenêtre de chaque ligne.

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

**core\_web\_vitals** : une ligne par site, appareil et exécution. Le 75e centile et les parts « good », « needs improvement » et « poor » des Core Web Vitals et des principales métriques de chargement.

| Colonne | Type | Description |
|---|---|---|
| `form_factor` | STRING | Appareil couvert par la mesure : PHONE, DESKTOP, TABLET ou ALL. |
| `collection_first_date` | DATE | Premier jour de la fenêtre de 28 jours (heure du Pacifique). |
| `collection_last_date` | DATE | Dernier jour de la fenêtre de 28 jours (heure du Pacifique). |
| `lcp_p75` | FLOAT | Largest Contentful Paint au 75e centile, en ms. |
| `lcp_good` / `lcp_needs_improvement` / `lcp_poor` | FLOAT | Part des chargements de pages dans chaque tranche LCP, entre 0 et 1. |
| `inp_p75` | FLOAT | Interaction to Next Paint au 75e centile, en ms. |
| `inp_good` / `inp_needs_improvement` / `inp_poor` | FLOAT | Part des chargements de pages dans chaque tranche INP, entre 0 et 1. |
| `cls_p75` | FLOAT | Cumulative Layout Shift au 75e centile (score sans unité). |
| `cls_good` / `cls_needs_improvement` / `cls_poor` | FLOAT | Part des chargements de pages dans chaque tranche CLS, entre 0 et 1. |
| `fcp_p75` | FLOAT | First Contentful Paint au 75e centile, en ms. |
| `fcp_good` / `fcp_needs_improvement` / `fcp_poor` | FLOAT | Part des chargements de pages dans chaque tranche FCP, entre 0 et 1. |
| `ttfb_p75` | FLOAT | Time to First Byte au 75e centile, en ms. |
| `ttfb_good` / `ttfb_needs_improvement` / `ttfb_poor` | FLOAT | Part des chargements de pages dans chaque tranche TTFB, entre 0 et 1. |

Les trois tranches sont celles que Google renvoie pour chaque métrique ; la somme de leurs parts vaut environ 1.

**crux\_metrics** : la distribution complète de chaque métrique Chrome UX Report. Une ligne par site, appareil, exécution, métrique et tranche : les tranches d'histogramme avec leur part et le 75e centile de la métrique, plus les métriques de type fraction comme les types de navigation.

| Colonne | Type | Description |
|---|---|---|
| `form_factor` | STRING | Appareil couvert par la mesure : PHONE, DESKTOP, TABLET ou ALL. |
| `metric` | STRING | Nom de la métrique Chrome UX Report, par exemple `largest_contentful_paint`, `navigation_types`. |
| `bin_label` | STRING | Tranche : `start-end` pour un histogramme (par exemple `0-2500`, `4000+`), ou la catégorie pour une métrique de type fraction (par exemple `navigate`, `reload`). |
| `bin_start` | FLOAT | Borne inférieure de la tranche d'histogramme, dans l'unité de la métrique. Vide pour les métriques de type fraction. |
| `bin_end` | FLOAT | Borne supérieure de la tranche d'histogramme. Vide pour la dernière tranche et pour les métriques de type fraction. |
| `density` | FLOAT | Part des chargements de pages dans cette tranche, entre 0 et 1. |
| `p75` | FLOAT | 75e centile de la métrique, répété sur chacune de ses tranches : ne l'additionnez pas. Vide pour les métriques de type fraction. |
| `collection_first_date` | DATE | Premier jour de la fenêtre de 28 jours (heure du Pacifique). |
| `collection_last_date` | DATE | Dernier jour de la fenêtre de 28 jours (heure du Pacifique). |

**core\_web\_vitals\_weekly** : l'historique hebdomadaire des Core Web Vitals, issu de l'API History de Chrome UX Report. Une ligne par site, appareil et semaine, chacune sur une fenêtre de 28 jours se terminant un samedi. Par exemple, la semaine qui se termine le samedi 14 novembre couvre la période du 18 octobre au 14 novembre, et la semaine précédente celle du 11 octobre au 7 novembre. Une exécution quotidienne ajoute la dernière semaine ; un chargement d'historique ajoute les semaines qui se terminent dans sa plage de dates, dans la limite des 40 dernières semaines. Mêmes colonnes que `core_web_vitals`. Une semaine sans trafic Chrome suffisant reste vide.

| Colonne | Type | Description |
|---|---|---|
| `form_factor` | STRING | Appareil couvert par la mesure : PHONE, DESKTOP, TABLET ou ALL. |
| `collection_first_date` | DATE | Premier jour de la fenêtre de 28 jours (heure du Pacifique). |
| `collection_last_date` | DATE | Dernier jour de la fenêtre de 28 jours, toujours un samedi (heure du Pacifique). |
| `lcp_p75` … `ttfb_poor` | FLOAT | Les mêmes 20 colonnes de métriques que `core_web_vitals`. |

Google ajoute une nouvelle semaine chaque lundi.

```mermaid
erDiagram
    core_web_vitals {
        STRING _quanti_ad_account PK "website origin"
        DATE   collection_last_date PK "last day of the window"
        STRING form_factor PK
        DATE   collection_first_date
        FLOAT  lcp_p75
        FLOAT  inp_p75
        FLOAT  cls_p75
        FLOAT  fcp_p75
        FLOAT  ttfb_p75
        FLOAT  lcp_good "and needs_improvement, poor for each metric"
    }
    crux_metrics {
        STRING _quanti_ad_account PK "website origin"
        DATE   collection_last_date PK "last day of the window"
        STRING form_factor PK
        STRING metric PK
        STRING bin_label PK
        FLOAT  bin_start
        FLOAT  bin_end
        FLOAT  density
        FLOAT  p75
    }
    core_web_vitals_weekly {
        STRING _quanti_ad_account PK "website origin"
        DATE   collection_last_date PK "a Saturday"
        STRING form_factor PK
        DATE   collection_first_date
        FLOAT  lcp_p75
        FLOAT  inp_p75
        FLOAT  cls_p75
    }
    core_web_vitals ||--o{ crux_metrics : "_quanti_ad_account, collection_last_date, form_factor"
```

***

<a href="https://dbdiagram.io/d/[Chrome-UX-Report]-6afdd823d4a729077d2de1ef" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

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
