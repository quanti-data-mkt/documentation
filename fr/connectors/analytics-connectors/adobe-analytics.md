---
description: 'Connectez Adobe Analytics à QUANTI: en suivant notre guide de configuration.'
---

# Adobe Analytics

<a href="https://dbdiagram.io/e/69cd3699fb2db18e3b5a416b/69cd36b5fb2db18e3b5a42d9" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Adobe Analytics à QUANTI:, il vous faut :

* Un compte [Adobe Analytics](https://business.adobe.com/products/analytics/adobe-analytics.html)
* Un accès à [Adobe Developer Console](https://developer.adobe.com/console) pour créer un projet OAuth Server-to-Server et récupérer vos identifiants d'API

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Récupérez vos identifiants d'API

Dans [Adobe Developer Console](https://developer.adobe.com/console) :

1. Créez un nouveau projet (ou ouvrez un projet existant)
2. Cliquez sur **Add API** et sélectionnez **Adobe Analytics**
3. Choisissez **OAuth Server-to-Server** comme méthode d'authentification
4. Notez votre **Client ID** et votre **Client Secret**

Votre **Global Company ID** se trouve dans Adobe Analytics, sous **Admin > Company Settings**.
{% endstep %}

{% step %}
#### Autorisez votre compte

Dans QUANTI:, saisissez les identifiants récupérés à l'étape précédente :

* **Client ID**
* **Client Secret**
* **Global Company ID**
{% endstep %}

{% step %}
#### Sélectionnez les Report Suites

Choisissez les Report Suites Adobe Analytics que vous souhaitez synchroniser.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Sélectionnez les pre-built reports que vous souhaitez activer, et/ou créez vos propres rapports personnalisés. Pour vous aider à configurer des rapports personnalisés, reportez-vous au chapitre **Rapports personnalisés** ci-dessous.
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : donnez un nom à votre connecteur. Il doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}
{% endstepper %}

***

<!-- Pre-built reports: written by scripts/build_report_sections.py from the connector definitions. Edit the connector, then run the script. -->
## Pre-built reports

Ce connecteur propose 2 pre-built reports. Chaque rapport est une table de votre data warehouse, avec les colonnes listées ci-dessous. Les colonnes marquées (clé) identifient une ligne.

### Campaign Performance

Visites, visiteurs, rebonds, chiffre d'affaires et commandes par code de suivi (campagne). Analyser la performance des campagnes : visites, visiteurs, rebonds, chiffre d'affaires et commandes par code de suivi.

Table: `campaign_performance`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `campaign` (clé) | STRING | Code de suivi / Campagne |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `visits` | FLOAT | Nombre de visites |
| `visitors` | FLOAT | Visiteurs uniques |
| `bounces` | FLOAT | Nombre de rebonds |
| `revenue` | FLOAT | Chiffre d'affaires total |
| `orders` | FLOAT | Nombre de commandes |
| `pageviews` | FLOAT | Nombre de pages vues |

</details>

### Pages Performance

Pages vues, visiteurs, visites, sorties et rebonds par page. Analyser la performance des pages : pages vues, visiteurs, visites, sorties et rebonds par nom de page.

Table: `pages_performance`

<details>
<summary>Colonnes</summary>

#### Dimensions

| Colonne | Type | Description |
|---|---|---|
| `date` (clé) | DATE | Date du rapport |
| `page` (clé) | STRING | Nom de la page |

#### Métriques

| Colonne | Type | Description |
|---|---|---|
| `pageviews` | FLOAT | Nombre de pages vues |
| `visitors` | FLOAT | Visiteurs uniques |
| `visits` | FLOAT | Nombre de visites |
| `exits` | FLOAT | Nombre de sorties |
| `bounces` | FLOAT | Nombre de rebonds |

</details>

<!-- End of the pre-built reports -->

## Rapports personnalisés

Les rapports personnalisés Adobe Analytics vous permettent d'interroger n'importe quelle combinaison de dimensions et de métriques disponibles dans votre Report Suite, via l'[API Adobe Analytics Reporting 2.0](https://developer.adobe.com/analytics-apis/docs/2.0/).

#### Trouvez les dimensions et métriques disponibles

La référence complète des dimensions et métriques disponibles est la documentation officielle de l'API Adobe Analytics :
👉 [developer.adobe.com/analytics-apis/docs/2.0/](https://developer.adobe.com/analytics-apis/docs/2.0/)

Les dimensions suivent le modèle `variables/<name>` (par exemple `variables/campaign`, `variables/page`) et les métriques suivent le modèle `metrics/<name>` (par exemple `metrics/visits`, `metrics/pageviews`).

{% hint style="info" %}
**Utilisez un assistant IA pour accélérer la configuration.** Décrivez le rapport que vous souhaitez reproduire, tel que vous le voyez dans l'interface d'Adobe Analytics, à un assistant IA (Claude, ChatGPT…). Par exemple :

> *« Je veux créer un rapport personnalisé Adobe Analytics qui affiche les visites, les rebonds et le chiffre d'affaires par canal marketing. Quelle dimension et quelles métriques dois-je utiliser dans le format JSON de QUANTI: `{ "dimension": "", "metrics": [] }` ? »*

L'IA identifiera pour vous la bonne valeur de `dimension` et le tableau `metrics` exact.
{% endhint %}

#### Configurez le rapport personnalisé

Dans QUANTI:, à l'étape **Select pre-built reports**, cliquez sur **Add custom report**. Renseignez le JSON suivant :

```json
{
  "dimension": "",
  "metrics": []
}
```

* **`dimension`** *(obligatoire)* : l'identifiant de la dimension Adobe Analytics (par exemple `"variables/campaign"`, `"variables/page"`, `"variables/browser"`)
* **`metrics`** *(obligatoire)* : tableau des identifiants de métriques à récupérer (par exemple `["metrics/visits", "metrics/pageviews", "metrics/bounces"]`)

#### Mappez vos champs (Schema)

Une fois la requête configurée, l'étape **Schema** vous permet de définir la façon dont les champs sont stockés dans votre data warehouse :

* Ajustez le **Type** (STRING, INTEGER, FLOAT…) de chaque champ
* Cochez **Unique identifiers** pour indiquer que des champs de dimension font partie de la clé primaire : ensemble, ils forment l'identifiant unique de chaque ligne

Une fois tous les champs mappés, cliquez sur **Save** pour créer la table du rapport personnalisé.
