---
description: 'Connectez Piano à QUANTI: en suivant notre guide de configuration.'
---

# Piano Analytics

<a href="https://dbdiagram.io/e/684ae2df1dff20a534ca7171/684ae3f71dff20a534ca9d5f" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

{% hint style="warning" %}
**Piano Analytics limite à 1 500 000 le nombre de lignes renvoyées par requête.**\
Nous découpons nos requêtes par jour et par compte, mais il est important de comprendre que si une seule requête pour un compte dépasse 1 500 000 lignes, l'API renvoie une erreur.\
La requête échoue alors, et les données ne sont pas insérées dans notre système.

Pour l'éviter, utilisez la fonctionnalité de filtrage afin de réduire le nombre de lignes renvoyées et de rester dans les limites de l'API.
{% endhint %}

## Prérequis

La connexion de Piano à QUANTI: nécessite un compte [Piano](https://piano.io/fr/?utm_source=quanti.io\&utm_medium=partnership\&utlm_campaign=campaign=ecommerce-data-connector).

## Instructions de configuration

### Trouvez vos identifiants

{% stepper %}
{% step %}
#### Accédez aux paramètres de votre profil

Accédez aux paramètres de votre profil, en haut à droite : See profile < API Key<br>

<figure><img src="../../.gitbook/assets/piano1.png" alt="Chemin d'accès aux clés API dans l'interface Piano"><figcaption><p>Chemin d'accès aux clés API dans l'interface Piano<br></p></figcaption></figure>
{% endstep %}

{% step %}
#### Créez une nouvelle clé API

Créez une nouvelle clé API en cliquant sur le bouton bleu "Create a new API Key".<br>

<figure><img src="../../.gitbook/assets/piano2.png" alt="Bouton de génération d'une nouvelle clé API dans l'interface Piano" width="263"><figcaption><p>Bouton de génération d'une nouvelle clé API</p></figcaption></figure>
{% endstep %}

{% step %}
#### Donnez-lui un nom et une description

Donnez-lui un nom et une description. Laissez la case cochée et enregistrez.<br>

<figure><img src="../../.gitbook/assets/piano3.png" alt="Fenêtre de description de la clé API dans l'interface Piano" width="563"><figcaption><p>Fenêtre de description de la clé API</p></figcaption></figure>
{% endstep %}

{% step %}
#### Notez les identifiants de l'API

Notez les identifiants de l'API. Vous en aurez besoin pour configurer QUANTI: par la suite.
{% endstep %}
{% endstepper %}

### Trouvez votre Website ID

Votre **Website ID** figure dans l'URL lorsque vous êtes connecté à votre compte Piano. C'est la valeur du paramètre **site**.

`https://explorer.atinternet-solutions.com/core/#/overview/overview/020202?period.shortcut=yesterday&period.granularity=3&site=`**`612329`**`&graph.options.defaultlist=minmax&graph.options.comparisonlist=nocomparison&graph.options.eventloglist=eventlog&isIgnoreNullProperties=false`

### Configuration du connecteur

{% stepper %}
{% step %}
#### Autorisez votre compte

1. Access Key et Secret Key récupérées en suivant les étapes ci-dessus.
2. Site ID récupéré en suivant les étapes ci-dessus.
{% endstep %}

{% step %}
#### Informations du connecteur

1. Connector Name : donnez un nom à votre connecteur. Il doit être unique.
2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}

{% step %}
#### Créez les rapports

Sélectionnez les pre-built reports que vous souhaitez activer, et/ou créez vos propres rapports personnalisés. Pour vous aider à configurer des rapports personnalisés, reportez-vous au chapitre « Rapports personnalisés » ci-dessous.
{% endstep %}
{% endstepper %}

## Pre-built reports

Toutes les tables des pre-built reports sont des tables de métriques partitionnées par `_quanti_date` (delete-insert par jour).

### Contenu et navigation

* **content\_pages** : contient les enregistrements quotidiens des interactions des utilisateurs pour chaque page du site, ce qui permet de suivre la performance au niveau du contenu.
* **traffic\_sources** : décrit la façon dont les utilisateurs arrivent sur le site, avec le détail de l'origine du trafic, des campagnes et des référents.
* **internal\_search** : performance de la recherche interne du site, avec les mots-clés recherchés et la page de résultats consultée, ainsi que le nombre de visiteurs uniques.
* **marketing\_campaigns** : vue consolidée du trafic et des conversions par campagne marketing (source UTM, nom de campagne, contenu, terme).

### Commerce et conversions

* **transaction\_source** : stocke les données transactionnelles avec les champs d'attribution marketing, pour éclairer la source et le contexte de chaque achat.
* **product\_cart\_funnel** : entonnoir produit et panier, avec les vues de pages produit, les ajouts et retraits du panier et les achats, par identifiant de produit et par catégorie. Complète `transaction_source`, qui ne capture que la transaction finale.

### Audience et comportement

* **geo\_breakdown** : répartition de l'audience et du chiffre d'affaires par zone géographique (pays, région, ville).
* **device\_tech** : répartition de l'audience par type d'appareil, système d'exploitation, famille de navigateur et résolution d'écran.
* **visitor\_loyalty** : métriques de fidélité des visiteurs, avec les nouveaux visiteurs et les visiteurs récurrents ventilés par la dimension `visitor_new_return`.

### Publicité

* **onsite\_ads\_performance** : performance de la publicité sur site et de l'autopromotion (impressions, clics) par campagne, type, emplacement, format et annonceur.
* **publisher\_ad\_revenue** : revenus publicitaires tiers pour les éditeurs, avec les clics par annonceur, format et emplacement.

### Médias

* **video\_engagement** : engagement sur les contenus vidéo et audio (lectures, complétion, temps de visionnage) par nom de média, type (vidéo / audio / direct) et chaîne.

## Rapports personnalisés

{% hint style="warning" %}
**Piano Analytics limite à 1 500 000 le nombre de lignes renvoyées par requête.**\
Nous découpons nos requêtes par jour et par compte, mais il est important de comprendre que si une seule requête pour un compte dépasse 1 500 000 lignes, l'API renvoie une erreur.\
La requête échoue alors, et les données ne sont pas insérées dans notre système.

Pour l'éviter, utilisez la fonctionnalité de filtrage afin de réduire le nombre de lignes renvoyées et de rester dans les limites de l'API.
{% endhint %}

{% stepper %}
{% step %}
#### Récupérez les noms de vos champs dans Piano Analytics

Le moyen le plus simple d'identifier les noms de champs attendus par l'API Piano est d'utiliser l'outil **Data Query** directement dans l'interface de Piano Analytics.

* Dans Piano Analytics, ouvrez **Data Query** (en haut à droite, icône à 4 carrés)

<figure><img src="../../.gitbook/assets/image (6).png" alt=""></figure>

* Construisez le rapport que vous souhaitez extraire avec le connecteur QUANTI: en sélectionnant vos dimensions et vos métriques

<figure><img src="../../.gitbook/assets/image (7).png" alt=""></figure>

* Une fois votre rapport configuré, cliquez sur le **bouton copier/coller** en haut à droite, puis sélectionnez **Copy the API body (POST)**<br>

<figure><img src="../../.gitbook/assets/image (4).png" alt=""></figure>

* Une fenêtre s'ouvre avec le corps complet de la requête API. Récupérez :
  * Le contenu de l'objet `columns` → il alimentera le tableau `fields` de votre JSON
  * Le contenu de l'objet `filter` (s'il existe) → il alimentera le champ `filter` de votre JSON

<figure><img src="../../.gitbook/assets/image (10).png" alt=""></figure>
{% endstep %}

{% step %}
#### Configurez la requête du rapport personnalisé

Dans QUANTI:, à l'étape **Create reports**, cliquez sur **Add custom report**. Une fenêtre s'ouvre avec deux étapes : **Query** et **Schema**.

À l'étape **Query** :

* Donnez un nom à votre rapport dans le champ **Query name** : ce nom deviendra le nom de la table dans votre data warehouse

{% hint style="danger" %}
Le nom choisi pour votre rapport personnalisé est celui qui nomme votre table dans le data warehouse.
{% endhint %}

* Renseignez le champ **Query configuration (JSON)** avec la structure suivante :

```json
{
  "fields": [],
  "sort": [],
  "filter": ""
}
```

* **`fields`** _(obligatoire)_ : collez les noms de champs récupérés dans Piano Analytics. Chaque nom de champ doit être une chaîne entre guillemets, séparée des autres par une virgule.\
  Exemple : `"fields": ["src", "page", "m_visits", "m_page_loads"]`
* **`sort`** _(facultatif)_ : liste des champs de tri. Peut rester vide.
* **`filter`** _(facultatif)_ : collez l'expression de filtre copiée depuis le corps de la requête API Piano. Peut rester une chaîne vide si aucun filtre n'est nécessaire.

Une fois votre JSON renseigné, cliquez sur **Next**.
{% endstep %}

{% step %}
#### Associez vos champs (Schema)

La seconde étape de la fenêtre est l'association **Schema**. QUANTI: déduit le type de chaque champ et les affiche dans un tableau.

Pour chaque champ, vous pouvez :

* Ajuster le **Type** (STRING, INTEGER, FLOAT, etc.)
* Cocher **Unique identifiers** pour marquer le champ comme faisant partie de la clé primaire : cela doit inclure tous les champs de dimension de votre rapport, car ils forment ensemble l'identifiant unique de chaque ligne
* Cocher **Metric** pour signaler un champ comme métrique numérique

Une fois tous les champs correctement associés, cliquez sur **Save** pour créer la table du rapport personnalisé.
{% endstep %}
{% endstepper %}

{% hint style="info" %}
**Limites**

* 50 dimensions et métriques au maximum par rapport personnalisé
* Piano Analytics limite à 1 500 000 le nombre de lignes renvoyées par requête : utilisez des filtres pour rester sous cette limite
{% endhint %}
