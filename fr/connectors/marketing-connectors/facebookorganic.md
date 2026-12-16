---
description: 'Connectez Facebook Organic à QUANTI: en suivant notre guide de configuration.'
---

# Facebook Organic

<a href="https://dbdiagram.io/e/6943dbc1e4bb1dd3a98c5af8/6944301ee4bb1dd3a9961b6b" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## Prérequis

Avant de connecter Facebook Organic à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Accès à la Page Facebook** : un accès Administrateur ou Éditeur à la ou aux Pages Facebook que vous souhaitez connecter
* **Compte Facebook Business** : un compte Facebook Business lié à votre ou vos Pages
* **Page Facebook active** : votre Page doit avoir publié du contenu pour que les statistiques puissent être récupérées

***

## Instructions de configuration

{% stepper %}
{% step %}
### Autorisez la connexion à Facebook

* Cliquez sur **Connect to Facebook**
* Vous êtes redirigé vers la page d'autorisation de Facebook
* Connectez-vous avec les identifiants de votre compte Facebook
* Vérifiez et acceptez les autorisations demandées :
* Cliquez sur **Continue** pour accorder l'accès
{% endstep %}

{% step %}
### **Informations du connecteur**

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'identifiant du dataset BigQuery dans lequel les tables seront créées
  * Le dataset sera créé automatiquement s'il n'existe pas
* Cliquez sur **Next**
{% endstep %}

{% step %}
### Sélectionnez la ou les Pages Facebook

* Après l'autorisation, la liste de vos Pages Facebook s'affiche
* Sélectionnez la ou les Pages que vous souhaitez connecter à QUANTI:
* Vous pouvez sélectionner plusieurs Pages pour suivre le contenu organique de différentes sources
* Cliquez sur **Next**
{% endstep %}

{% step %}
### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour plus de détails)
* Toutes les tables sont sélectionnées par défaut, vous pouvez désélectionner celles dont vous n'avez pas besoin
* Recommandation : conservez toutes les tables activées pour un suivi complet de la performance organique
* Cliquez sur **Next**
{% endstep %}

{% step %}
### **Terminez la configuration**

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

* **Lifetime\_page\_info** : informations de base sur les Pages Facebook, dont l'identifiant de la page, son nom, sa catégorie et les métriques d'abonnés.
* **Page\_posts** : publications mises en ligne sur les Pages Facebook, avec le contenu du message, la date de création et le lien permanent.
* **Daily\_page\_insights** : statistiques agrégées par jour pour les Pages Facebook, dont les impressions, la couverture et l'engagement.
* **Daily\_post\_insights** : métriques d'engagement cumulées depuis l'origine pour chaque publication, dont la couverture, les clics, les réactions et le détail de l'activité.
* **Daily\_page\_views** : métriques quotidiennes de vues de page, qui suivent le nombre total de visites de la Page Facebook.
* **Lifetime\_video\_insights** : métriques de performance cumulées depuis l'origine pour les publications vidéo, dont les lectures, la durée de visionnage, les relectures, les réactions et les actions sociales (données cumulées, non quotidiennes).

***

<a href="https://dbdiagram.io/e/6943dbc1e4bb1dd3a98c5af8/6944301ee4bb1dd3a9961b6b" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## Notes

* **Actualisation des données** : les données Facebook Organic sont généralement mises à jour une fois par jour
* **Limites de l'historique** : l'API de Facebook limite la récupération des données historiques. Certaines métriques peuvent n'être disponibles que pour les 90 derniers jours
* **Métriques cumulées et métriques quotidiennes** : notez que les statistiques des vidéos et des publications sont des métriques cumulées depuis l'origine, tandis que les statistiques de page sont agrégées par jour
* **Champs JSON** : certains champs (réactions, activités) sont stockés sous forme de chaînes JSON pour permettre une analyse flexible
* **Limites de débit de l'API** : Facebook applique des limites de débit aux requêtes d'API. QUANTI: gère automatiquement ces limites pour garantir une extraction fiable des données
* **Détection des vidéos** : seules les publications identifiées comme du contenu vidéo apparaissent dans la table `lifetime_video_insights`

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte Facebook Business dispose des autorisations nécessaires
* Assurez-vous que votre Page n'est ni restreinte ni désactivée
* Vérifiez que les autorisations d'API n'ont pas été révoquées

</details>

<details>

<summary>Données manquantes</summary>

* Certaines métriques peuvent ne pas être disponibles pour tous les types de publication
* Les données historiques de plus de 90 jours peuvent être limitées
* Les publications privées ou non publiées ne sont pas incluses

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse support@quanti.io ou consultez notre documentation complète sur https://docs.quanti.io

</details>
