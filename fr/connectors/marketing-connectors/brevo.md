---
description: 'Connectez Brevo à QUANTI: en suivant notre guide de configuration.'
---

# Brevo

<a href="https://dbdiagram.io/e/694c1666b8f7d8688612560d/694c1685b8f7d86886125905" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Pour connecter Brevo à QUANTI:, il vous faut :

* Un compte [Brevo](https://app.brevo.com) actif
* Au moins une campagne e-mail créée

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Générez une clé API

* Dans Brevo, allez dans **Settings** > **SMTP & API** > **API Keys & MCP**
* Cliquez sur **Generate API Key**
* Saisissez un nom reconnaissable (par exemple "QUANTI Integration") et sélectionnez **No expiration**
* Cliquez sur **Generate**
* Copiez la valeur affichée dans le champ **API key** : c'est la seule fois où elle sera affichée

{% hint style="warning" %}
N'activez pas l'option **Create MCP server API key**. QUANTI: a besoin d'une clé API standard, pas d'une clé MCP.
{% endhint %}
{% endstep %}

{% step %}
#### Connectez-vous à QUANTI:

* Dans QUANTI:, cliquez sur **Connect to Brevo**
* Collez votre clé API dans le champ d'authentification
* Cliquez sur **Validate** pour confirmer la connexion
{% endstep %}

{% step %}
#### Informations du connecteur

* **Connector Name** : nommez votre connecteur. Ce nom doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

Passez en revue les pre-built reports disponibles et sélectionnez ceux que vous souhaitez activer.
{% endstep %}
{% endstepper %}

***

## Pre-built reports

* **campaigns** : dimensions des campagnes e-mail (configuration, informations sur l'expéditeur, paramétrage des tests A/B et paramètres UTM).
* **campaign\_stats** : métriques de performance agrégées globales par campagne (toutes listes confondues).
* **campaign\_lists\_stats** : performance des campagnes ventilée par liste de destinataires.
* **contact\_lists** : métadonnées des listes de contacts (noms, organisation en dossiers et type de liste).
* **contacts** : contacts individuels avec adresses e-mail, statut d'abonnement, appartenance aux listes et attributs personnalisés.

***

<a href="https://dbdiagram.io/e/694c1666b8f7d8688612560d/694c1685b8f7d86886125905" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Limite sur les données historiques

{% hint style="warning" %}
**`campaign_stats` ne couvre que les 6 derniers mois de données.**

Il s'agit d'une contrainte de l'API de Brevo : le point d'entrée qui liste les campagnes ne renvoie pas de statistiques pour les événements de plus de 6 mois. Les campagnes envoyées avant cette période afficheront `NULL` ou `0` pour toutes les métriques de performance (vues, clics, désabonnements, rebonds, etc.), quelle que soit leur performance réelle.

**Si vous avez besoin de données au-delà de 6 mois, utilisez plutôt `campaign_lists_stats`.** Cette table récupère les statistiques campagne par campagne via un point d'entrée Brevo dédié, qui n'est pas soumis à la restriction des 6 mois et offre une couverture historique complète.
{% endhint %}

***

## Notes

* **Limites de débit** : Brevo impose une limite de 600 requêtes par tranche de 10 minutes. QUANTI: la gère automatiquement.
* **Synchronisation incrémentale** : la table `contacts` utilise une synchronisation incrémentale, seuls les contacts modifiés depuis la dernière synchronisation sont récupérés.
* **Tests A/B** : les dimensions des campagnes incluent la configuration complète des tests A/B (objets, règle de répartition, critères de sélection du gagnant).
* **Attributs personnalisés** : les attributs de contact varient selon le compte et sont stockés en JSON.
* **Métrique `deferred`** : disponible uniquement dans `campaign_lists_stats`, pas dans `campaign_stats`.
* **Champs obsolètes** : `totalBlacklisted`, `totalSubscribers` et `uniqueSubscribers` sont dépréciés par Brevo et ne sont pas collectés.
* **`clickers` ou `clicks`** : l'API Brevo expose `clickers` (nombre de personnes uniques ayant cliqué au moins une fois) et `unique_clicks` (nombre total de clics uniques). La réponse de l'API ne contient aucun champ nommé `clicks` : si vous observez dans votre data warehouse une colonne `clicks` qui renvoie `NULL`, il s'agit d'un champ non mappé. Utilisez `clickers` ou `unique_clicks` selon la métrique dont vous avez besoin.
* **Déduplication** : si vous utilisez `campaign_stats` ou `campaign_lists_stats` dans un tableau de bord ou un modèle agrégé, filtrez sur le `_quanti_process_id` le plus récent pour éviter de compter les lignes en double issues de plusieurs synchronisations le même jour.
