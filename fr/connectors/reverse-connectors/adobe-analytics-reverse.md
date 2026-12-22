---
description: 'Envoyez des Classifications et des données hors ligne vers Adobe Analytics avec QUANTI: en suivant notre guide de configuration.'
---

# Adobe Analytics (Reverse)

{% hint style="info" %}
Ce connecteur remplace les deux connecteurs distincts qui géraient auparavant **Adobe Analytics - Classification** et **Adobe Analytics - Data Source**. Les deux types de push sont désormais disponibles dans un seul connecteur.
{% endhint %}

{% hint style="warning" %}
Adobe Analytics met du temps à traiter les imports, et n'indique pas la durée de ce traitement. Les données importées ne sont **pas immédiatement visibles** dans l'interface.

Nous recommandons de synchroniser ce connecteur **au maximum une fois par jour**, pour laisser à Adobe un temps de traitement suffisant.
{% endhint %}

***

## Présentation

Le connecteur Adobe Analytics Reverse envoie des données **de votre data warehouse vers Adobe Analytics**. Il prend en charge deux types de push :

* **Classification** : enrichit une dimension Adobe Analytics en important une table de correspondance (par exemple code de suivi → nom de campagne, canal…)
* **Data Source** : importe des données métier hors ligne (CRM, centre d'appels, transactions en magasin) pour unifier l'attribution entre les canaux en ligne et hors ligne

En termes de data warehouse : les Classifications alimentent des **tables de dimensions** et les Data Sources alimentent des **tables de faits**. Adobe les rapproche à l'aide d'une clé primaire commune (le code de suivi).

***

## Prérequis

* Un compte **Adobe Experience Cloud** avec accès à Adobe Analytics
* Un accès à l'[Adobe Developer Console](https://developer.adobe.com/console) pour créer des identifiants OAuth Server-to-Server

***

## Instructions de configuration

{% stepper %}
{% step %}
**Créez vos identifiants d'API**

Dans l'[Adobe Developer Console](https://developer.adobe.com/console/home) :

1. Créez un nouveau projet (ou ouvrez un projet existant)
2. Cliquez sur **Add API** et sélectionnez **Adobe Analytics**
3. Choisissez **OAuth Server-to-Server** comme méthode d'authentification
4. Donnez un nom à votre projet (par exemple `Quanti Reverse Connector`)
5. Sélectionnez votre organisation et cliquez sur **Save configured API**

Notez votre **Client ID** (API Key) et votre **Client Secret** : vous aurez besoin des deux à l'étape suivante. Votre **Global Company ID** sera détecté automatiquement.
{% endstep %}

{% step %}
**Autorisez votre connexion Adobe Analytics**

Dans QUANTI:, saisissez les identifiants que vous avez récupérés :

* **Client ID** : il se trouve sur la page de présentation du projet dans l'Adobe Developer Console
* **Client Secret** : cliquez sur *OAuth Server-to-Server → Retrieve Client Secret*

QUANTI: détectera automatiquement le **Global Company ID** associé à vos identifiants.
{% endstep %}

{% step %}
**Sélectionnez vos Report Suites**

Choisissez les Report Suites Adobe Analytics vers lesquelles les classifications et les données hors ligne seront envoyées.
{% endstep %}

{% step %}
**Choisissez votre type de push**

Sélectionnez les modèles de push à activer :

* **Classification** : pour enrichir une dimension Adobe Analytics (import d'une table de correspondance)
* **Data Source - Offline import** : pour importer des événements et des transactions hors ligne

Vous pouvez activer les deux dans un seul connecteur. Le mappage des champs se configure dans l'onglet **Mapping**, une fois le connecteur créé.
{% endstep %}

{% step %}
**Informations du connecteur**

* **Connector name** : dans votre projet QUANTI:, ce nom doit être unique

Les requêtes source et les mappages de champs de chaque type de push activé se configurent dans l'onglet **Mapping**, après la création.
{% endstep %}
{% endstepper %}

***

## Types de push

### Classification

Importe une table de correspondance qui enrichit une dimension Adobe Analytics. Chaque ligne associe une **clé** (valeur de dimension, par exemple un code de suivi) à une ou plusieurs colonnes de classification (par exemple Channel, Campaign Name).

Adobe rapproche les clés importées des valeurs de dimension collectées dans votre report suite.

**Champs disponibles :**

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `key` | STRING | ✅ | La valeur de dimension à classifier (par exemple code de suivi, identifiant de produit). Clé primaire utilisée par Adobe pour le rapprochement avec les données collectées. |
| `channel` | STRING | - | Exemple de colonne de classification : renommez-la ou remplacez-la pour qu'elle corresponde aux sous-attributs de votre dimension dans Adobe. |
| `campaign_name` | STRING | - | Exemple de colonne de classification : renommez-la ou remplacez-la pour qu'elle corresponde aux sous-attributs de votre dimension dans Adobe. |

{% hint style="info" %}
Les colonnes de classification sont flexibles : ajoutez-en ou renommez-les pour refléter exactement votre jeu de données de classification dans Adobe Analytics. Le seul champ obligatoire est `key`.
{% endhint %}

**Avant d'activer Classification**, vous devez déclarer vos champs de classification dans Adobe Analytics :

1. Dans Adobe Analytics, allez dans **Admin → Report Suites → \[select your suite\] → Edit Settings → Conversion → Conversion Classifications**
2. Sélectionnez le Classification Type (par exemple **Campaign**) et ajoutez les noms de vos champs de classification
3. Notez les noms des champs : ils doivent correspondre, dans QUANTI:, aux noms de colonnes que vous configurez

📖 [Documentation de l'API Adobe Classifications](https://developer.adobe.com/analytics-apis/docs/2.0/guides/endpoints/classifications/)

***

### Data Source - Offline import

Importe des événements hors ligne (conversions CRM, données de centre d'appels, transactions en magasin) dans Adobe Analytics via l'API Data Sources 2.0. Permet une attribution unifiée entre les campagnes digitales et les conversions hors ligne.

**Champs disponibles :**

| Champ | Type | Obligatoire | Description |
|---|---|---|---|
| `row_id` | STRING | ✅ | Identifiant interne de la ligne, utilisé comme clé d'idempotence pour le lot d'import. |
| `date` | DATE | ✅ | Date de l'événement hors ligne (date de la transaction, date de l'appel…). Envoyée à Adobe au format MM/DD/YYYY. |
| `visitor_id` | STRING | - | Identifiant visiteur Adobe Analytics (MCID / ECID). Sert à rattacher l'événement hors ligne à une session en ligne lorsqu'il est disponible. |
| `campaign` | STRING | - | Code de suivi (variable campaign) pour rattacher l'attribution hors ligne aux campagnes digitales. |
| `events` | STRING | - | Liste, séparée par des virgules, des événements Adobe Analytics déclenchés par cette ligne. |
| `revenue` | FLOAT | - | Chiffre d'affaires de la transaction, marge ou valeur du lead. |
| `currency` | STRING | - | Code de devise ISO 4217 (par exemple `EUR`, `USD`). |
| `products` | STRING | - | Chaîne de produits au format Adobe Analytics. |

{% hint style="info" %}
Le champ `campaign` est la clé de jointure entre vos lignes Data Source et votre table de correspondance Classification : Adobe l'utilise pour rattacher les attributs de classification (canal, nom de campagne…) à chaque événement hors ligne.
{% endhint %}

**Avant d'activer Data Source**, vous devez créer la data source et déclarer vos métriques personnalisées dans Adobe Analytics :

1. Allez dans **Admin → Data Sources → \[select your suite\] → Create**
2. Sélectionnez **Ad Campaigns** puis **Generic Pay-Per-Click Service**
3. Nommez votre data source et indiquez une adresse e-mail de notification
4. Mappez vos métriques personnalisées et vos champs de code de suivi comme demandé

Déclarez ensuite les métriques personnalisées dans **Admin → Report Suites → Edit Settings → Conversion → Success Events**.

📖 [Documentation de l'API Adobe Data Sources](https://developer.adobe.com/analytics-apis/docs/2.0/guides/endpoints/data-sources/)

***

## Comment Classification et Data Source fonctionnent ensemble

Adobe Analytics rapproche vos deux imports en utilisant le **code de suivi** comme clé primaire commune :

* La ligne **Data Source** porte le champ `campaign` (code de suivi) + les métriques (chiffre d'affaires, événements…)
* La ligne **Classification** porte la même `key` (code de suivi) + les attributs de dimension (canal, nom de campagne…)

Adobe les joint dans l'interface, ce qui vous donne une vue entièrement enrichie de vos conversions hors ligne, segmentée par campagne, par canal et par toute autre dimension de classification que vous avez configurée.

***

## Planification

* **Fréquence par défaut** : quotidienne (recommandé, à 3 h du matin)
* **Fenêtre de rattrapage (lookback window)** : 2, 7 ou 30 jours (par défaut : 7 jours)
* **Chargement de l'historique** : 3, 6 ou 12 mois, ou une plage de dates personnalisée (jusqu'à 365 jours)

***

## Dépannage

<details>

<summary>Données importées mais pas encore visibles dans Adobe Analytics</summary>

Adobe Analytics traite les imports de manière asynchrone et ne communique pas de délai de traitement. Attendez au moins quelques heures après une synchronisation avant de vérifier dans l'interface. Évitez de déclencher plusieurs synchronisations coup sur coup.

</details>

<details>

<summary>Les clés de classification ne correspondent pas</summary>

Vérifiez que les valeurs de `key` dans votre mappage QUANTI: correspondent exactement aux valeurs de dimension collectées dans Adobe Analytics (la casse est prise en compte). En cas d'écart, Adobe ne peut pas rattacher les attributs de classification à ces lignes.

</details>

<details>

<summary>Erreur d'authentification / Identifiants invalides</summary>

* Vérifiez que votre **Client ID** et votre **Client Secret** sont corrects et que l'identifiant OAuth Server-to-Server est actif dans l'Adobe Developer Console
* Assurez-vous que l'API Adobe Analytics a été ajoutée au projet et qu'elle est réglée sur **OAuth Server-to-Server**

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://www.quanti.io/learn/fr

</details>
