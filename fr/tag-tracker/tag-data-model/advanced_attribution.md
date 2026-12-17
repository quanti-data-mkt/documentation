---
description: >-
  La table advanced attribution est une table de niveau « conversion ». Elle
  enregistre toutes les conversions réalisées et les attribue aux sessions qui
  y ont participé.
---

# advanced\_attribution

<a href="https://dbdiagram.io/e/67bf2e04263d6cf9a08d27a6/67c08ae8263d6cf9a0b33078" class="button primary" data-icon="table-tree">Pre-built reports et définition  </a>

***

## <mark style="background-color:purple;">Synchronisation</mark>

La table advanced attribution est une vue.&#x20;

{% file src="../../.gitbook/assets/raw_conversions (1).sql" %}

***

## Description

### Définition technique d'une conversion

D'un point de vue technique, pour QUANTI:, une conversion est un hit dont la valeur du paramètre `conversion_id` n'est ni `null`, ni `undefined`, ni _vide_. L'une de ces conditions doit être remplie pour ajouter une nouvelle ligne dans la table advanced attribution.

### Explication des clés primaires

Les clés primaires de la table advanced attribution sont `hit_id` et `s_session_id` :&#x20;

* Nous avons décidé d'insérer dans la table un champ nommé `hit_id`, qui identifie précisément le hit de `raw_hits` ayant enregistré la conversion. Cela garantit l'intégrité de la table en réglant un éventuel problème d'unicité du `conversion_id`. `hit_id` est techniquement plus précis que le `conversion_id`.
* Le `s_session_id` est la seconde clé primaire de la table et permet de relier une session à une conversion. Plusieurs sessions peuvent participer à la même conversion, et une même session peut participer à plusieurs conversions.

Dans cette table, un même `conversion_id` peut figurer sur plusieurs lignes, car il peut avoir été généré par une série de sessions (une ligne de la table = une session pour une conversion donnée). De même, un `session_id` peut aussi figurer sur plusieurs lignes, car il peut être à l'origine de plusieurs conversions. Ce qui est maintenu, en revanche, c'est la présence d'un `session_id` unique par conversion.

### Règles d'attribution

Nous disposons de 2 façons de retrouver les sessions et d'évaluer leur contribution à la réalisation d'une conversion :

* Par **visitor\_id** : nous retenons toutes les sessions précédentes qui ont le même `visitor_id` que la session pendant laquelle la conversion a eu lieu.
* Par **user\_id** : nous retenons toutes les sessions précédentes qui ont le même `user_id` que la session pendant laquelle la conversion a eu lieu.

Les valeurs `null`, `undefined` ou _vide_ de `visitor_id` et de `user_id` sont bien entendu exclues des règles de calcul de l'attribution.

### Les parcours

Maintenant que vous avez compris que la table est constituée d'une liste de sessions ayant contribué à la réalisation d'une ou de plusieurs conversions, il est essentiel de savoir comment les distinguer d'un point de vue chronologique, et surtout comment vous allez analyser les parcours suivis par vos visiteurs et calculer la contribution de chaque session. Il y a évidemment le champ « s\_datetime », qui donne la date et l'heure exactes du début de la session, mais nous vous avons facilité la tâche en mettant en place deux champs :

* `max_index` : indique le nombre total de sessions contributrices liées à une conversion. La valeur de ce champ est la même pour chaque session (ligne) d'une conversion donnée.
* `path_index` : indique la position chronologique de la session parmi toutes les sessions contributrices menant à une conversion.

Pour une conversion qui compte plusieurs sessions contributrices, vous aurez donc dans `path_index` des numéros allant de 1 au nombre total de sessions. Puis, sur chaque ligne, vous trouverez dans `max_index` le nombre maximal, qui représente le nombre total de sessions.

<figure><img src="../../.gitbook/assets/BigQuery-–-Quanti-–-Console-Google-Cloud.png" alt="Exemple de remplissage des champs path_index et max_index"><figcaption><p>Exemple de remplissage des champs <code>path_index</code> et <code>max_index</code></p></figcaption></figure>

## <mark style="background-color:purple;">Définition des champs</mark>

### hit\_id

**Identifiant unique du hit**, créé automatiquement par QUANTI:, qui a **enregistré** la conversion.

### s\_session\_id

**Identifiant unique de la session**, créé automatiquement par QUANTI:, qui est liée à la conversion.

{% hint style="info" %}
En savoir plus sur [session\_id](raw_sessions.md#session_id).
{% endhint %}

### s\_visitor\_id

**Identifiant unique du visiteur**, créé automatiquement par QUANTI:, qui est lié à la conversion.

{% hint style="info" %}
En savoir plus sur [visitor\_id](raw_sessions.md#visitor_id).
{% endhint %}

### c\_user\_id

**Identifiant unique de l'utilisateur**, issu de la base clients / contacts, qui est lié à la conversion.

### c\_conversion\_id

**Identifiant unique de la conversion**, côté client, généré par le site et renseigné dans le tag.

### c\_conversion\_type

Le type de la conversion, généré par le site et renseigné dans le tag.

### c\_conversion\_value

Valeur monétaire de la conversion, générée par le site et renseignée dans le tag.

### c\_date

Champ de type DATE indiquant la date de génération de la conversion.

### c\_datetime

Champ de type DATETIME indiquant la date de génération de la conversion.

### s\_date

Champ de type DATE indiquant la date de la session.

### s\_source

Le champ s\_source est la valeur du paramètre **utm\_source** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_source](raw_sessions.md#s_source).
{% endhint %}

### s\_medium

Le champ s\_medium est la valeur du paramètre **utm\_medium** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_medium](raw_sessions.md#s_medium).
{% endhint %}

### s\_campaign

Le champ s\_campaign est la valeur du paramètre **utm\_campaign** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_campaign](raw_sessions.md#s_campaign).
{% endhint %}

### s\_content

Le champ s\_content est la valeur du paramètre **utm\_content** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_content](raw_sessions.md#s_content).
{% endhint %}

### s\_keyword

Le champ s\_keyword est la valeur du paramètre **utm\_term** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_keyword](raw_sessions.md#s_keyword).
{% endhint %}

### s\_utm\_id

Le champ s\_utm\_id est la valeur du paramètre **utm\_id** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_utm\_id](raw_sessions.md#s_utm_id).
{% endhint %}

### s\_consent

Le champ s\_consent est la valeur du champ **s\_consent** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_consent](raw_sessions.md#s_consent).
{% endhint %}

### s\_referrer

Le champ s\_referrer est la valeur du champ **s\_referrer** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_referrer](raw_sessions.md#s_referrer).
{% endhint %}

### s\_ad\_user\_data

Le champ s\_ad\_user\_data est la valeur du champ **s\_ad\_user\_data** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_ad\_user\_data](advanced_attribution.md#s_ad_user_data).
{% endhint %}

### s\_ad\_personalization

Le champ s\_ad\_personalization est la valeur du champ **s\_ad\_personalization** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_ad\_personalization](advanced_attribution.md#s_ad_personalization).
{% endhint %}

### s\_ad\_storage

Le champ s\_ad\_storage est la valeur du champ **s\_ad\_storage** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_ad\_storage](advanced_attribution.md#s_ad_storage).
{% endhint %}

### s\_analytics\_storage

Le champ s\_analytics\_storage est la valeur du champ **s\_analytics\_storage** de la session, issue de la table `raw_sessions`.

{% hint style="info" %}
En savoir plus sur [s\_analytics\_storage](advanced_attribution.md#s_analytics_storage).
{% endhint %}

### path\_index

Position chronologique de la session parmi toutes les sessions contributrices menant à une conversion.\
La valeur « 1 » représente la session la plus éloignée chronologiquement de la conversion. La session la plus proche de la conversion (celle pendant laquelle la conversion a eu lieu) porte le numéro le plus élevé, égal à la valeur du champ `max_index` défini ci-dessous.

### max\_index

Le nombre total de sessions contributrices liées à la conversion (définie par la valeur de hit\_id). La valeur de ce champ est la même pour chaque session (ligne) d'une conversion donnée.

### lookback\_window

Le nombre total de jours entre la date de la conversion et la date de la session.

### is\_last\_clic

Champ booléen indiquant si la session (la ligne) est celle qui a mené à la conversion. Techniquement, c'est la session pour laquelle `path_index` = `max_index`.

### is\_last\_clic\_non\_direct

Champ booléen indiquant si la session (la ligne) est celle qui a mené à la conversion, après exclusion de toutes les sessions dont la valeur de s\_source est `(direct)` et la valeur de s\_medium est `(none)`. Techniquement, c'est la session dont le `path_index` est le plus élevé (après exclusion des sources (Direct)).\
Si la conversion est réalisée en une seule session dont la valeur de s\_source est `(direct)` et la valeur de s\_medium est `(none)`, alors cette session unique est considérée comme le LCND.\
Si la conversion passe par plusieurs sessions mais que toutes ont la valeur de s\_source `(direct)` et la valeur de s\_medium `(none)`, alors la plus récente d'entre elles est considérée comme le LCND.

### is\_post\_clic\_30

Champ booléen indiquant si la session (la ligne) a eu lieu dans les 30 jours précédant la conversion. Techniquement, il s'agit de la différence entre `s_date` et `c_date`.

### is\_post\_clic\_60

Champ booléen indiquant si la session (la ligne) a eu lieu dans les 60 jours précédant la conversion. Techniquement, il s'agit de la différence entre `s_date` et `c_date`.

### is\_post\_clic\_90

Champ booléen indiquant si la session (la ligne) a eu lieu dans les 90 jours précédant la conversion. Techniquement, il s'agit de la différence entre `s_date` et `c_date`.

### is\_post\_clic\_120

Champ booléen indiquant si la session (la ligne) a eu lieu dans les 120 jours précédant la conversion. Techniquement, il s'agit de la différence entre `s_date` et `c_date`.

### is\_post\_clic\_180

Champ booléen indiquant si la session (la ligne) a eu lieu dans les 180 jours précédant la conversion. Techniquement, il s'agit de la différence entre `s_date` et `c_date`.

### is\_first\_clic\_30

Champ booléen indiquant si la session (la ligne) est la session la plus ancienne du parcours dans les 30 jours précédant la conversion. Techniquement, parmi les sessions dont la différence entre `s_date` et `c_date` est de 30 jours ou moins, c'est celle dont le `path_index` est le plus bas. Lorsqu'aucune session antérieure ne tombe dans les 30 jours, c'est la session pendant laquelle la conversion a eu lieu : chaque conversion a exactement un first click.

### is\_first\_clic\_60

Champ booléen indiquant si la session (la ligne) est la session la plus ancienne du parcours dans les 60 jours précédant la conversion. Techniquement, parmi les sessions dont la différence entre `s_date` et `c_date` est de 60 jours ou moins, c'est celle dont le `path_index` est le plus bas. Lorsqu'aucune session antérieure ne tombe dans les 60 jours, c'est la session pendant laquelle la conversion a eu lieu : chaque conversion a exactement un first click.

### is\_first\_clic\_90

Champ booléen indiquant si la session (la ligne) est la session la plus ancienne du parcours dans les 90 jours précédant la conversion. Techniquement, parmi les sessions dont la différence entre `s_date` et `c_date` est de 90 jours ou moins, c'est celle dont le `path_index` est le plus bas. Lorsqu'aucune session antérieure ne tombe dans les 90 jours, c'est la session pendant laquelle la conversion a eu lieu : chaque conversion a exactement un first click.

### is\_first\_clic\_120

Champ booléen indiquant si la session (la ligne) est la session la plus ancienne du parcours dans les 120 jours précédant la conversion. Techniquement, parmi les sessions dont la différence entre `s_date` et `c_date` est de 120 jours ou moins, c'est celle dont le `path_index` est le plus bas. Lorsqu'aucune session antérieure ne tombe dans les 120 jours, c'est la session pendant laquelle la conversion a eu lieu : chaque conversion a exactement un first click.

### is\_first\_clic\_180

Champ booléen indiquant si la session (la ligne) est la session la plus ancienne du parcours dans les 180 jours précédant la conversion. Techniquement, parmi les sessions dont la différence entre `s_date` et `c_date` est de 180 jours ou moins, c'est celle dont le `path_index` est le plus bas. Lorsqu'aucune session antérieure ne tombe dans les 180 jours, c'est la session pendant laquelle la conversion a eu lieu : chaque conversion a exactement un first click.
