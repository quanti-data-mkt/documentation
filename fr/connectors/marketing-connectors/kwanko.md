---
description: 'Connectez Kwanko à QUANTI: en suivant notre guide de configuration.'
---

# Kwanko

<a href="https://dbdiagram.io/e/689b4f0c1d75ee360a4021c3/689b50301d75ee360a40615a" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Kwanko à QUANTI:, vous devez disposer d'un compte annonceur [Kwanko](https://advertiser.kwanko.com/#/dashboard) actif.

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Trouvez votre jeton d'API

* Connectez-vous à votre [compte Kwanko](https://advertiser.kwanko.com/#/dashboard)
* Dans le coin supérieur droit, cliquez sur **Tools** puis sur **API**
* Copiez le jeton d'API affiché sur cet écran
{% endstep %}

{% step %}
#### Connectez Kwanko dans QUANTI:

* Dans QUANTI:, cliquez sur **Connect to Kwanko**
* Collez votre jeton d'API dans le champ d'authentification
* Cliquez sur **Validate** pour confirmer la connexion
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Le nom doit être unique.
* **Dataset ID** : définissez l'ID du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}
{% endstepper %}

***

## Pre-built reports

* **campaign\_stats** : métriques de performance globales par campagne (impressions, clics, leads, ventes, téléchargements, activités bonus et dépenses associées).
* **transactions** : enregistrements individuels de transactions et de conversions (détails de la campagne, type d'appareil, source de tracking, informations sur le site web, statut de réalisation et montants dépensés).

***

<a href="https://dbdiagram.io/e/689b4f0c1d75ee360a4021c3/689b50301d75ee360a40615a" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>
