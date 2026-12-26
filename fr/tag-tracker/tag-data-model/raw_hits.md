---
description: >-
  La table raw_hits est une table de niveau « hit ». Elle enregistre donc tous
  les appels de tag entrants (page_view ou event).
---

# raw\_hits

***

## <mark style="background-color:purple;">Synchronisation</mark>

Les hits apparaissent dans la table `raw_hits` une fois que la session à laquelle ils appartiennent a expiré, ce qui se produit après **30 minutes** d'inactivité à la suite du dernier hit.

***

[Tables et définition](https://dbdiagram.io/e/67bf2e04263d6cf9a08d27a6/67c08ae8263d6cf9a0b33078) :link:[ ](https://dbdiagram.io/e/65c0ca08ac844320ae7740d3/67a5e256263d6cf9a06049b8)

<figure><img src="https://dbdiagram.io/e/65c0ca08ac844320ae7740d3/67a5e256263d6cf9a06049b8" alt=""><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/image (1) (1) (1).png" alt=""><figcaption><p>Source : <a href="https://dbdiagram.io/e/67bf2e04263d6cf9a08d27a6/67c08ae8263d6cf9a0b33078">https://dbdiagram.io/e/67bf2e04263d6cf9a08d27a6/67c08ae8263d6cf9a0b33078</a></p></figcaption></figure>

***

## <mark style="background-color:purple;">Définition des champs</mark>

### datetime

Date et heure d'enregistrement du hit. Créé automatiquement par QUANTI:, mais peut être remplacé si nécessaire.

### hit\_id

Identifiant unique du hit. QUANTI: le crée automatiquement.

### session\_id

Identifiant unique de la session (aussi appelée visite). Une session est un ensemble d'événements provenant du même visiteur. Elle se termine lorsque le tag n'enregistre aucun événement pendant 30 minutes. `session_id` est créé automatiquement par QUANTI: à partir de la valeur d'un cookie déposé par le tag dans le navigateur de l'utilisateur. Un visiteur peut effectuer plusieurs sessions. `session_id` peut être modifié : vous pouvez le remplacer en envoyant votre propre valeur dans le tag.

### visitor\_id

Identifiant unique du visiteur. Créé automatiquement par QUANTI: à partir de la valeur d'un cookie déposé par le tag dans le navigateur de l'utilisateur. Un visiteur = un navigateur. Un `visitor_id` peut être associé à plusieurs `hit_id` et `session_id`. Il peut être remplacé si nécessaire, par exemple dans une configuration server-side.

### user\_id

Identifiant unique de l'utilisateur. Cet identifiant doit être renseigné dans le tag. En général, la valeur repose sur une version hachée de l'adresse e-mail de l'utilisateur (avec SHA256, par exemple).

{% hint style="info" %}
Un utilisateur (identifié par un user\_id) peut avoir plusieurs appareils, et donc plusieurs navigateurs (identifiés par plusieurs visitors\_id). Il peut avoir plusieurs sessions (identifiées par plusieurs session\_id) pendant lesquelles il navigue de page en page et enregistre plusieurs événements, event et page\_view (identifiés par plusieurs hit\_id).
{% endhint %}

<figure><img src="../../.gitbook/assets/userr.jpg" alt="Explication des différents types d'identifiants"><figcaption><p>Explication des différents types d'identifiants</p></figcaption></figure>

### device\_type

Le type d'appareil, récupéré automatiquement par le tag au moment de l'enregistrement du hit. 3 valeurs possibles : desktop, mobile ou tablet. Il peut être remplacé si nécessaire, par exemple dans une configuration server-side.

### url

L'URL courante de la page, récupérée automatiquement par le tag au moment de l'enregistrement du hit, mais qui peut être remplacée si nécessaire, par exemple dans une configuration server-side.

### conversion\_id

Identifiant unique de la conversion. Cet identifiant est généralement généré par votre site ou votre back-end et doit être renseigné dans le tag. Il permet d'identifier chaque conversion. Ce champ n'est logiquement renseigné que sur le hit qui a enregistré la conversion.

### conversion\_value

Valeur monétaire de la conversion, générée par le site et renseignée dans le tag. Ce champ n'est logiquement renseigné que sur le hit qui a enregistré la conversion.

### conversion\_type

Le type de la conversion, généré par le site et renseigné dans le tag. Il peut s'agir d'un lead, d'un achat, d'une conversion secondaire, etc. Ce champ n'est logiquement renseigné que sur le hit qui a enregistré la conversion.

### consent

La valeur du consentement exprimé par l'utilisateur à son arrivée sur le site et conservé tout au long de sa navigation. Elle est générée par le site et renseignée dans le tag. Ce champ peut servir à produire des statistiques sur le consentement des utilisateurs, en y renseignant la liste des fournisseurs ou des typologies de cookies acceptés par l'utilisateur.

### event

Le type d'événement. Il peut s'agir d'un '**event**' ou d'un '**pageView**', selon ce qui a été indiqué dans le tag au moment de l'enregistrement du hit.

### event\_category

Un paramètre utile pour catégoriser les événements. En général, l'objet avec lequel l'utilisateur a interagi. Il doit être renseigné dans le tag.

### event\_action

Un paramètre utile pour catégoriser les événements. En général, le type d'interaction. Il doit être renseigné dans le tag.

### event\_label

Un paramètre utile pour catégoriser les événements. En général, le libellé donné à l'événement. Il doit être renseigné dans le tag.

### event\_value

Valeur numérique associée à l'événement. Elle doit être renseignée dans le tag.

### account\_id

Identifiant unique du compte, attribué par QUANTI: lors de la création du tag. Il ne peut pas être modifié.

### referrer

Le referrer est la page d'origine du visiteur. Autrement dit, c'est la page qui précède l'appel du tag. Récupéré automatiquement par le tag lors du hit, mais peut être remplacé si nécessaire, par exemple dans une configuration server-side.

### user\_agent

Informations techniques sur votre navigateur. Récupéré automatiquement par le tag lors du hit, mais peut être remplacé si nécessaire, par exemple dans une configuration server-side.

### product\_ids

Un paramètre utile pour récupérer des informations sur les produits. En général, un JSON est envoyé dans ce champ.

### ad\_user\_data

Contrôle l'envoi de données permettant d'identifier l'utilisateur à des fins publicitaires.

### ad\_storage

Contrôle l'utilisation du stockage local à des fins publicitaires (par exemple cookies marketing).

### ad\_personalization

Contrôle l'utilisation des données pour la publicité personnalisée (par exemple remarketing, ciblage d'audience).

### analytics\_storage

Contrôle l'utilisation du stockage pour les données d'analyse.

Avec le tag Quanti côté serveur, `ad_storage` et `analytics_storage` valent `granted` ou `denied`, lus dans le Consent Mode de Google quand l'option *Retrieve Consent Mode values* du tag est cochée (c'est le réglage par défaut). `ad_user_data` et `ad_personalization` ne sont remplis que si le site les envoie en paramètres de l'événement.
