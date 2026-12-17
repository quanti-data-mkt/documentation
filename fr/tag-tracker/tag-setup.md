---
description: 'Intégrez le tag QUANTI: en suivant notre guide de configuration'
---

# Configuration du tag

***

## <mark style="background-color:purple;">Prérequis</mark>

Pour connecter le tag QUANTI:, il est recommandé de disposer d'un Tag Manager.

***

## <mark style="background-color:purple;">Instructions de configuration</mark>

<mark style="background-color:purple;">Informations sur l'event tracker</mark>

1. **Event tracker name** : donnez un nom distinctif, qui permet de comprendre facilement son périmètre.\
   Exemple de modèle : \{{site\}} - \{{country\}}
2. **Dataset ID** : nom du dataset où charger les données.

<mark style="background-color:purple;">Informations sur le tag</mark>

1. **Allowed domains :** regex, en correspondance complète, des noms de domaine inclus.\
   Exemple de regex : `(payment|www)\.quanti\.io` inclut les hits du domaine `www.quanti.io` et du sous-domaine `payment.quanti.io`
2. **Excluded referrers** : regex, en correspondance complète, des domaines dont vous ne voulez pas identifier le trafic comme du referral. Un referrer mis en liste noire entraîne un recalcul des valeurs s\_source et s\_medium dans vos tables raw\_sessions et raw\_conversions.&#x20;

```bash
s_referrer = {{blacklisted domain}}
→ s_source = (direct)
→ s_medium = (none)
```

{% hint style="info" %}
Dans ce champ, vous pouvez ajouter vos différents domaines (y compris les plateformes de paiement) pour exclure le trafic interne.
{% endhint %}

3. **Session timeout** : une session démarre quand une app est ouverte au premier plan ou quand une page web est chargée. Elle se termine après une période d'inactivité de l'utilisateur. Le délai par défaut est de 30 minutes, mais il peut être ajusté ici. La durée du délai peut être exprimée en secondes (s), en minutes (m) ou en heures (h).
4. **Session restart on new UTM** : si la valeur est true, chaque fois qu'un nouveau utm\_source est détecté dans l'URL pendant une session, une nouvelle session est créée automatiquement, c'est-à-dire qu'une nouvelle valeur de session\_id est générée. Les nouvelles valeurs UTM servent alors à caractériser la source de cette nouvelle session.

### Après l'enregistrement

* Un account ID est créé.
* Les datasets et les tables sont créés automatiquement.
* Le code JavaScript et le modèle server-side sont désormais disponibles.

***

## <mark style="background-color:purple;">Installation du tag client-side</mark>

Le tag QUANTI: est un tag basé sur les événements.\
Il peut être intégré sur un serveur [client-side](tag-setup.md#client-side-installation) ou sur un serveur [server-side](tag-setup.md#server-side-installation).

### Bibliothèque JS

La bibliothèque JS doit être déclenchée en premier, avant les événements.

{% code overflow="wrap" %}
```javascript
<script type="text/javascript">
  window._quantiDataLayer = window._quantiDataLayer || [];
  function _quantiTag() {
    _quantiDataLayer.push(arguments);
  }
  _quantiTag('trackerUrl', "{{trackerUrl}}"); // Provided by Quanti
  _quantiTag('domain', "{{.domain.com}}"); // To customize
  _quantiTag('accountId', {{Account ID}}); // Provided by Quanti
</script>
<script async src="https://cdn.jsdelivr.net/gh/quantiio/quanti-tag-js@v1.0.1/dist/src.min.js"></script>
```
{% endcode %}

`TrackerUrl`, `Domain` , `accountId` doivent être personnalisés. Reportez-vous à votre « Generated JS Code » dans votre écran « Tag Details ».

### page\_view

```javascript
_quantiTag('hit', 'page_view', {
    {{custom_object}}
});
```

### event

```javascript
_quantiTag('hit', 'event', {
    {{custom_object}}
});
```

#### Référence des champs de \{{Custom\_object\}}

{% hint style="info" %}
`{custom_object}` est facultatif.
{% endhint %}

Exemple de `{{custom_object}}` pour un hit page\_view (valable aussi pour un hit event).

```javascript
_quantiTag('hit', 'page_view', {
    user_id : "",
    conversion_id : "",
    conversion_value : "",
    conversion_type : "",
    consent : "",
    event_category : "",
    event_action : "",
    event_label : "",
    event_value : "",
    product_ids : ""
});
```

***

## <mark style="background-color:purple;">Installation du tag server-side</mark>

Pour installer le tag dans un conteneur GTM **serveur**, téléchargez le modèle QUANTI: depuis
l'application QUANTI: : ouvrez la page du webhook, onglet *Server-side*, ou téléchargez-le directement sur
[app.quanti.io/quanti\_tag\_template\_server\_side.tpl](https://app.quanti.io/quanti_tag_template_server_side.tpl).
Prenez-le toujours à cet endroit : c'est la version à jour.

Dans le conteneur serveur : *Templates* → *Tag Templates* → *New* → ⋮ → *Import*, puis créez un
tag à partir du modèle :

* **Quanti webhook URL** : l'URL de votre webhook. Le compte est lu à partir de cette URL.
* **Visitor ID** : par défaut, le modèle dépose son propre cookie first-party (`_quanti_vid`,
  13 mois, écrit par le serveur). Cela demande que le serveur tourne sur un sous-domaine de votre
  site. Vous pouvez utiliser le client ID GA4 à la place.
* **Consent** : les valeurs du Consent Mode sont lues par défaut dans le hit GA4. Une chaîne de
  consentement personnalisée peut être ajoutée.
* **Allowed domains** et **URL parameters to exclude** : filtres facultatifs.
* **Conversions** : `purchase` est envoyé par défaut, avec `transaction_id` comme ID de conversion et
  `value` comme valeur de conversion. Ajoutez d'autres événements si besoin.

Déclenchez-le sur les événements GA4 reçus par le conteneur (par exemple *Client Name equals
GA4*) : le modèle fonctionne uniquement avec le **client GA4**. La session est calculée par QUANTI:.

{% hint style="warning" %}
Si le même webhook reçoit aussi des hits depuis la page (tag JavaScript), utilisez l'un ou
l'autre, jamais les deux : chaque hit serait compté deux fois.
{% endhint %}

***

## <mark style="background-color:purple;">Configuration des champs</mark>

<table data-full-width="true"><thead><tr><th width="175">Nom</th><th width="109">Type</th><th width="119">Remplaçable</th><th width="170">Exemple de valeur</th><th>Description</th></tr></thead><tbody><tr><td>user_id</td><td>STRING</td><td>Oui</td><td>example@yopmail.com</td><td>L'identifiant utilisé pour reconnaître un utilisateur connecté</td></tr><tr><td>conversion_id</td><td>STRING</td><td>Oui</td><td>ABCD1234</td><td>L'identifiant unique d'une conversion</td></tr><tr><td>conversion_value</td><td>STRING</td><td>Oui</td><td>123.45</td><td>La valeur monétaire de la conversion</td></tr><tr><td>conversion_type</td><td>STRING</td><td>Oui</td><td>purchase</td><td>Le type de conversion</td></tr><tr><td>consent</td><td>STRING</td><td>Oui</td><td>analytics:yes;marketing:yes;retargeting:no</td><td>Consentement recueilli auprès de l'utilisateur</td></tr><tr><td>event_category</td><td>STRING</td><td>Oui</td><td>video</td><td>Généralement l'objet avec lequel l'utilisateur a interagi</td></tr><tr><td>event_action</td><td>STRING</td><td>Oui</td><td>play</td><td>Le type d'interaction</td></tr><tr><td>event_label</td><td>STRING</td><td>Oui</td><td>spring campaign</td><td>Utile pour catégoriser les événements </td></tr><tr><td>event_value</td><td>STRING</td><td>Oui</td><td>42.23</td><td>Valeur numérique associée à l'événement</td></tr><tr><td>product_ids</td><td>STRING</td><td>Oui</td><td>[ { "product_id":"ID123", "price":"123.34", "quantity":"2", "amount":"246.68" } ]</td><td>tableau de produits avec des champs personnalisés</td></tr><tr><td>datetime</td><td>STRING</td><td>Oui</td><td>2023-11-06T05:53:11</td><td>Date et heure du hit, renseignées automatiquement par le tag mais remplaçables si besoin*</td></tr><tr><td>visitor_id</td><td>STRING</td><td>Oui</td><td>1hehirh3h0.d003ebc3</td><td>Identifiant de visiteur, renseigné automatiquement par le tag mais remplaçable si besoin*</td></tr><tr><td>session_id</td><td>STRING</td><td>Oui</td><td>45d01d5a-4df9-457d-9c6c-af7d707756f2</td><td>Identifiant de visite, renseigné automatiquement par le tag mais remplaçable si besoin*</td></tr><tr><td>device_type</td><td>STRING</td><td>Oui</td><td>mobile</td><td>type d'appareil du hit, renseigné automatiquement par le tag mais remplaçable si besoin*</td></tr><tr><td>url</td><td>STRING</td><td>Oui</td><td>https://www.shoes.com</td><td>La page qui a chargé le hit, renseignée automatiquement par le tag mais remplaçable si besoin*</td></tr><tr><td>referrer</td><td>STRING</td><td>Oui</td><td>https://www.google.com</td><td>La page d'où vient le visiteur, renseignée automatiquement par le tag mais remplaçable si besoin*</td></tr><tr><td>user_agent</td><td>STRING</td><td>Oui</td><td>Mozilla/5.0 (iPad; CPU OS 17_0_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) </td><td>Informations sur votre navigateur, renseignées automatiquement par le tag mais remplaçables si besoin*</td></tr><tr><td>ad_user_data</td><td>STRING</td><td>Oui</td><td>granted ou denied</td><td>Contrôle l'envoi de données permettant d'identifier l'utilisateur à des fins publicitaires.</td></tr><tr><td>ad_personalization</td><td>STRING</td><td>Oui</td><td>granted ou denied</td><td>Contrôle l'utilisation des données pour la publicité personnalisée (par exemple remarketing, ciblage d'audiences).</td></tr><tr><td>ad_storage</td><td>STRING</td><td>Oui</td><td>granted ou denied</td><td>Contrôle l'utilisation du stockage local à des fins publicitaires (par exemple cookies marketing).</td></tr><tr><td>analytics_storage</td><td>STRING</td><td>Oui</td><td>granted ou denied</td><td>Contrôle l'utilisation du stockage pour les données d'analytics.</td></tr></tbody></table>



{% hint style="info" %}
\*Renseignés automatiquement par le tag JavaScript. Avec le modèle server-side, ils sont lus dans l'événement GA4 (URL de la page, referrer, user agent, user ID, items), le type d'appareil est déduit du user agent et la session est calculée par QUANTI:. N'importe quel champ peut tout de même être forcé dans les *Parameter overrides* du modèle.
{% endhint %}
