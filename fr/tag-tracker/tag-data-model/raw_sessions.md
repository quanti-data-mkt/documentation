---
description: >-
  La table raw_sessions est une table de niveau « session ». Elle enregistre toutes les sessions
  de tous les utilisateurs, définies par une succession d'événements dans un temps donné.
---

# raw\_sessions

***

## <mark style="background-color:purple;">Synchronisation</mark>

Les nouvelles sessions apparaissent dans la table `raw_sessions` une fois la session expirée, c'est-à-dire après **30 minutes** d'inactivité suivant le dernier hit.

***

[Tables et définition](https://dbdiagram.io/e/67bf2e04263d6cf9a08d27a6/67c08ae8263d6cf9a0b33078) :link:[ ](https://dbdiagram.io/e/65c0ca08ac844320ae7740d3/67a5e256263d6cf9a06049b8)

<figure><img src="../../.gitbook/assets/image (1) (1).png" alt=""><figcaption><p>Source : <a href="https://dbdiagram.io/e/67bf2e04263d6cf9a08d27a6/67c08ae8263d6cf9a0b33078">https://dbdiagram.io/e/67bf2e04263d6cf9a08d27a6/67c08ae8263d6cf9a0b33078</a></p></figcaption></figure>

***

## <mark style="background-color:purple;">Définition des champs</mark>

### datetime&#x20;

Date et heure du début de la session. Le datetime d'une session est calculé à partir de la table `raw_hits` : QUANTI: prend la valeur de datetime du premier hit de la session.

### session\_id

**Identifiant unique de session**. Une session (aussi appelée visite) est un ensemble d'événements d'un même visiteur dans un laps de temps donné. Elle se termine quand le tag n'enregistre aucun événement pendant 30 minutes. **session\_id** est créé automatiquement par QUANTI:. Un visiteur peut effectuer plusieurs sessions. **session\_id** peut être remplacé

### visitor\_id

**Identifiant unique de visiteur**. Créé automatiquement par QUANTI: à partir de la valeur du cookie déposé dans le navigateur de l'utilisateur par le tag lui-même. Un visiteur = un navigateur. Un visiteur peut effectuer plusieurs hits et plusieurs sessions. Sa valeur peut être remplacée si besoin.

### user\_id

**Identifiant unique d'utilisateur** issu de la base clients / contacts. Cet identifiant doit être renseigné dans le tag. Il repose généralement sur une version hachée de l'adresse e-mail de l'utilisateur (avec **SHA256**, par exemple).\
Le **user\_id** d'une session est calculé à partir de la table `raw_hits`. QUANTI: prend la dernière valeur connue  (différente des valeurs `empty` ou `null`).

{% hint style="info" %}
Un utilisateur (identifié par un **user\_id**) peut effectuer des sessions (identifiées par plusieurs **session\_id**) sur plusieurs appareils, et donc dans plusieurs navigateurs (identifiés par des **visitors\_id** différents). Pour chaque utilisateur, des pages et des événements sont enregistrés  (identifiés par des **hit\_id** différents).
{% endhint %}

<figure><img src="../../.gitbook/assets/userr.jpg" alt="Explication des différents types d'identifiants"><figcaption><p>Explication des différents types d'identifiants</p></figcaption></figure>

### device\_type

Le type d'appareil utilisé pour naviguer. 3 valeurs possibles : **desktop**, **mobile** ou **tablet**. Le device\_type d'une session est calculé à partir de la table `raw_hits`. Pour chaque session, la valeur est prise sur le dernier hit.

### landing\_url

**Première** page d'une session. Le landing\_url d'une session est calculé à partir de la table `raw_hits`.

### exit\_url

Dernière page d'une session. Le exit\_url d'une session est calculé à partir de la table `raw_hits`.&#x20;

### s\_source

Le champ s\_source est la source de trafic d'une session. Il est calculé à partir de la table `raw_hits`. QUANTI: applique des règles pour déterminer sa valeur à partir des informations contenues dans le [champ url](raw_hits.md#url) et le [champ referrer](raw_hits.md#referrer) du **premier** hit de la session.

{% hint style="info" %}
Pour en savoir plus sur les **règles de calcul des paramètres de campagne**, lisez ces [règles de calcul de l'attribution](rules-for-calculated-attribution.md).
{% endhint %}

### s\_medium

Le champ s\_medium est le support de trafic (medium) d'une session. Il est calculé à partir de la table `raw_hits`. QUANTI: applique des règles pour déterminer sa valeur à partir des informations contenues dans le [champ url](raw_hits.md#url) et le [champ referrer](raw_hits.md#referrer) du premier hit de la session.

{% hint style="info" %}
Pour en savoir plus sur les **règles de calcul des paramètres de campagne**, lisez cet [article](rules-for-calculated-attribution.md).
{% endhint %}

### s\_campaign

Le s\_campaign d'une session est calculé à partir de la table `raw_hits`. QUANTI: extrait la valeur du paramètre **utm\_campaign** du premier hit de la session.

### s\_content

Le s\_content d'une session est calculé à partir de la table `raw_hits`. QUANTI: extrait la valeur du paramètre **utm\_content** du premier hit de la session.

### s\_keyword

Le s\_keyword d'une session est calculé à partir de la table `raw_hits`. QUANTI: extrait la valeur du paramètre **utm\_term** du premier hit de la session.

### s\_utmid

Le s\_utmid d'une session est calculé à partir de la table `raw_hits`. QUANTI: extrait la valeur du paramètre **utm\_id** du premier hit de la session.

### s\_consent

La valeur du consentement donné par l'utilisateur à son arrivée, par l'intermédiaire de votre plateforme de gestion du consentement. Le s\_consent d'une session est calculé à partir de la table `raw_hits`. QUANTI: garde la dernière valeur connue parmi les hits de la session.

### s\_referrer

Le referrer est la page d'origine du visiteur, autrement dit la page qui précède l'ouverture de la session. Le s\_referrer d'une session est calculé à partir de la table `raw_hits` : QUANTI: prend la valeur du [referrer](raw_hits.md#referrer) du premier hit de la session.

### page\_views

Le nombre de pages vues comptées pendant la session.

### events

Le nombre d'événements comptés pendant la session.

### total\_conversions

Le nombre de conversions comptées pendant la session.

### total\_conversion\_values

La somme des valeurs de conversion comptées pendant la session.

### account\_id

Identifiant unique de compte attribué par QUANTI: à la création du tag. Il ne peut pas être modifié.

### s\_ad\_user\_data

Calculé à partir de la table `raw_hits`. Pour chaque session, nous gardons la dernière valeur connue.

### s\_ad\_personalization

Calculé à partir de la table `raw_hits`. Pour chaque session, nous gardons la dernière valeur connue.

### s\_ad\_storage

Calculé à partir de la table `raw_hits`. Pour chaque session, nous gardons la dernière valeur connue.

### s\_analytics\_storage

Calculé à partir de la table `raw_hits`. Pour chaque session, nous gardons la dernière valeur connue.

