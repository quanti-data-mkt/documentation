# Klaviyo

<a href="https://dbdiagram.io/e/69a05c95a3f0aa31e132e756/69a05df0a3f0aa31e13313b7" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Klaviyo à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte Klaviyo** : un compte Klaviyo actif avec au moins une campagne envoyée
* **Clé API** : une Private API Key avec accès en lecture, à générer depuis **Klaviyo > Account > Settings > API Keys**
* **Autorisations** : la clé doit disposer des autorisations de lecture sur Campaigns, Lists, Segments, Profiles et Metrics

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion à Klaviyo

* Cliquez sur **Connect to Klaviyo**
* Saisissez votre Private API Key Klaviyo
* Cliquez sur **Connect** pour valider la connexion
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour plus de détails)
* Toutes les tables sont sélectionnées par défaut, vous pouvez désélectionner celles dont vous n'avez pas besoin
* Recommandation : conservez toutes les tables activées pour une analyse complète de votre marketing par e-mail
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### **Terminez la configuration**

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window), puis cliquez sur Save
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activez la synchronisation automatique pour des synchronisations récurrentes selon vos paramètres, en cliquant sur le bouton à bascule
  * Lancez une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancez immédiatement une synchronisation manuelle en cliquant sur le bouton Sync now
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

## Pre-built reports

### Dimensions

* **Campaign** : campagnes e-mail avec leur statut (Draft, Scheduled, Sending, Sent, Paused, Canceled), le canal, les horodatages d'envoi, les audiences ciblées et les options d'envoi et de suivi au format JSON.
* **List** : listes de contacts utilisées pour le ciblage des campagnes, avec le type de processus d'inscription (simple ou double opt-in).
* **Segment** : segments dynamiques avec la définition de leur règle de segmentation (JSON), leur statut actif et leur état de traitement.
* **Profile** : profils de contacts avec e-mail, téléphone, identifiant externe, données démographiques, informations de localisation, propriétés personnalisées et statut d'abonnement par canal, le tout stocké sous forme d'objets JSON.

### Faits

* **Campaign\_performance\_stats** : métriques de performance agrégées par campagne : destinataires, messages délivrés, ouvertures, clics, désabonnements, signalements de spam et taux dérivés (taux d'ouverture, taux de clic, taux de rebond, taux de désabonnement).

***

<a href="https://dbdiagram.io/e/69a05c95a3f0aa31e132e756/69a05df0a3f0aa31e13313b7" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>
