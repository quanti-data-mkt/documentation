---
description: >-
  Connectez votre connecteur Piwik Pro Analytics à QUANTI: en suivant notre
  guide de configuration.
---

# Piwik PRO

<a href="https://dbdiagram.io/e/6827015c1227bdcb4e9c1c36/6827026b1227bdcb4e9c4b5b" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:yellow;">Prérequis</mark> <a href="#pre-requisites" id="pre-requisites"></a>

Pour connecter Piwik Pro à QUANTI:, vous avez besoin d'un compte [Piwik Pro](https://piwik.pro/?pk_campaign=ecommerce-data-connector\&pk_source=quanti.io\&pk_medium=partnership).

***

## <mark style="background-color:yellow;">Instructions de configuration</mark>

### Trouvez vos identifiants d'API

1. Allez dans les paramètres de votre profil : **Menu** > **Profile** > **API Keys**

<div align="center" data-full-width="false"><figure><img src="../../.gitbook/assets/piwik1.png" alt="Accès administrateur au compte Piwik" width="241"><figcaption><p>Accès administrateur au compte Piwik</p></figcaption></figure></div>

2. Pour générer une nouvelle clé API, cliquez sur le bouton "Create a Key", mis en évidence en bleu.
3. Nommez votre instance et notez soigneusement les identifiants d'API. Ils sont indispensables à la configuration de QUANTI:.

<div data-full-width="false"><figure><img src="../../.gitbook/assets/piwik2.png" alt="Identifiants d'API dans l'administration de Piwik Pro Analytics" width="563"><figcaption><p>Identifiants d'API dans l'administration de Piwik Pro Analytics</p></figcaption></figure></div>

### Trouvez votre Website ID

1. Pour repérer votre Website ID dans Piwik Pro Analytics, rendez-vous sur votre compte Piwikpro. Votre Website ID est affiché dans l'URL pendant votre session.
2. Il s'agit de l'information située entre les termes '/analytics/' et '/dashboard/' dans l'URL.&#x20;

Exemple :  "`5678h0td6-f434-4ggt-932j-b8767cd8d5d2`".

### Configuration du connecteur

1. Autorisez votre compte
   1. Access Key et Secret Key récupérées en suivant les étapes ci-dessus.
   2. Domaine affiché dans votre barre de recherche lorsque vous êtes connecté à votre compte Piwik.
   3. Website ID récupéré en suivant les étapes ci-dessus.
2. Informations du connecteur
   1. Connector Name : nommez votre connecteur. Ce nom doit être unique.
   2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
3. Create queries : créez vos propres requêtes personnalisées. Pour vous aider, reportez-vous au chapitre « Requête personnalisée » ci-dessous."

***

## <mark style="background-color:yellow;">Pre-built reports</mark>

* **acquisition\_stats** : statistiques détaillées sur la performance des campagnes d'acquisition, couvrant les sources de trafic, les mots-clés et le comportement des utilisateurs (sessions, conversions, revenu, etc.).
* **audience\_browser\_device\_stats** : statistiques sur le comportement de l'audience, segmentées par navigateur, type d'appareil et langue, incluant les sessions, les rebonds, les conversions et le revenu.
* **pages\_stats** : statistiques de performance au niveau de la page, incluant les vues, le temps passé sur la page, les taux de rebond et de sortie.

***

<a href="https://dbdiagram.io/e/6827015c1227bdcb4e9c1c36/6827026b1227bdcb4e9c4b5b" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:yellow;">Requête personnalisée</mark>

Vous devez créer vos propres rapports. Pour vous aider dans cette étape, nous recommandons d'utiliser l'outil "Personalized report" de l'interface Piwik Pro Analytics.

<figure><img src="../../.gitbook/assets/piwik3.png" alt="Piwik Pro > rapports personnalisés" width="375"><figcaption><p>Piwik Pro > rapports personnalisés</p></figcaption></figure>

* Créez un nouveau rapport.
* Sélectionnez vos champs (dimensions et métriques).

<figure><img src="../../.gitbook/assets/piwik4.png" alt="Piwik Pro > rapports personnalisés > ajouter un nouveau rapport" width="375"><figcaption><p>Piwik Pro > rapports personnalisés > ajouter un nouveau rapport</p></figcaption></figure>

* Enregistrez votre rapport.
* Dans la barre de filtres, cliquez sur le bouton '...' (3 points), puis sur "See API call"

<figure><img src="../../.gitbook/assets/piwik5.png" alt="" width="375"><figcaption></figcaption></figure>

* Une fenêtre s'ouvre : notez le nom des champs. Vous en aurez besoin dans QUANTI: pour configurer votre requête personnalisée

<figure><img src="../../.gitbook/assets/piwik6.png" alt="" width="375"><figcaption><p>Détail de l'appel API</p></figcaption></figure>

* &#x20;À l'étape "Create queries", cliquez sur le bouton "Add custom query".
* Nommez votre requête personnalisée : ce sera le nom de la table.
* Copiez-collez les clés de vos dimensions et métriques depuis votre rapport personnalisé Piwikpro. Vous devez séparer vos champs par des virgules, sans espaces.

{% hint style="danger" %}
Le nom choisi pour votre requête personnalisée est celui qui sera donné à votre table
{% endhint %}
