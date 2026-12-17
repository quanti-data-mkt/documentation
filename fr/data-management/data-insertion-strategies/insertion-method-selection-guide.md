# Guide de choix de la méthode d'insertion

## Introduction

Le choix de la bonne méthode d'insertion est déterminant pour la qualité des données et pour les coûts. Ce guide vous aide à sélectionner la bonne méthode au moyen d'une série de questions simples.

Même si **QUANTI: sélectionne automatiquement la méthode optimale pour les connecteurs standard**, ce guide est indispensable lorsque vous configurez des **connecteurs personnalisés** ou que vous cherchez à comprendre les choix de QUANTI:.

***

## Guide de décision : 4 questions

{% stepper %}
{% step %}
#### Quel type de données synchronisez-vous ?

A) Des événements ou des transactions qui ne changent jamais une fois créés

* Exemples : clics, impressions, pages vues, achats, appels d'API
* → Allez au [mode insert](insert-mode.md)

B) Des métriques ou des mesures rattachées à une date

* Exemples : impressions quotidiennes, dépenses quotidiennes, conversions quotidiennes
* → Allez à la question 2

C) Des attributs ou des propriétés d'entités

* Exemples : noms de campagnes, prix de produits, informations client, paramètres de compte
* → Allez à la question 3
{% endstep %}

{% step %}
#### Métriques : la source recalcule-t-elle ces métriques ?

Contexte : de nombreuses plateformes publicitaires (Google Ads, Meta, etc.) recalculent les métriques rétroactivement en raison des fenêtres d'attribution, des délais de traitement ou de corrections.

A) OUI : les métriques peuvent être mises à jour pour des dates passées

* Exemples : conversions Google Ads (attribution à 7 jours), métriques GA4 (délais de traitement)
* → Allez au [mode replace](insertion-method-selection-guide.md#answer-replace-mode-for-facts)

B) NON : les métriques sont définitives une fois créées

* Exemples : données de capteurs en temps réel, logs à la minute
* → Allez au [mode insert](insert-mode.md)

C) Vous ne savez pas

* → Choisissez par défaut le [mode replace](replace-mode-delete-and-insert.md) (plus sûr pour la plupart des plateformes publicitaires et analytics)
{% endstep %}

{% step %}
#### Attributs : devez-vous suivre l'évolution de ces attributs dans le temps ?

Contexte : avez-vous besoin de connaître les valeurs historiques ? Par exemple : « Quel était le statut de la campagne le 15 janvier ? »

A) OUI : j'ai besoin de l'historique complet des changements

* → Allez au [mode upsert AVEC historisation](upsert-mode-update-and-insert.md)

B) NON : je n'ai besoin que de l'état actuel

* → Allez à la question 4
{% endstep %}

{% step %}
#### État actuel uniquement : les entités supprimées de la source doivent-elles être retirées de votre data warehouse ?

Contexte : le mode upsert conserve tous les enregistrements (même s'ils sont supprimés de la source), alors que le mode replace les retire.

A) OUI : les entités supprimées doivent être retirées immédiatement

* Exemple : le catalogue produits doit correspondre exactement à l'état actuel de la source
* → Allez au [mode replace pour les dimensions](replace-mode-delete-and-insert.md)

B) NON : je veux conserver les entités supprimées comme référence historique

* Exemple : conserver les campagnes supprimées pour préserver les données de performance historiques
* → Allez au [mode upsert SANS historisation](upsert-mode-update-and-insert.md) ⭐ **Choix par défaut recommandé**
{% endstep %}
{% endstepper %}

***

## Comparaison des méthodes

| Aspect                       | Mode insert                    | Mode replace                                                 | Mode upsert (sans hist.)       | Mode upsert (avec hist.)        |
| ---------------------------- | ------------------------------ | ------------------------------------------------------------ | ------------------------------ | ------------------------------- |
| **Fonctionnement**           | Ajoute de nouvelles lignes     | Supprime le périmètre + insère                               | Met à jour ou insère (selon la clé primaire) | Insère une nouvelle version |
| **Périmètre de suppression** | Aucun                          | <p>• Faits : date de référence<br>• Dimensions : table entière</p> | Aucun                    | Aucun                           |
| **Risque de doublons**       | ⚠️ Élevé                       | ✅ Aucun                                                      | ✅ Aucun (optimisation par hash) | ✅ Aucun                        |
| **Coût de stockage**         | ❌ Élevé (croît en continu)     | ✅ Stable                                                     | ✅ Stable                       | ❌ Élevé (les versions s'accumulent) |
| **Coût des requêtes**        | ⚠️ Élevé (déduplication nécessaire) | ✅ Faible (requêtes directes)                            | ✅ Faible (requêtes directes)   | ❌ Très élevé (parcours de toutes les versions) |
| **Coût de traitement**       | ✅ Le plus faible (pas de clause WHERE) | ⚠️ Moyen (opérations DELETE)                         | ⚠️ Moyen (MERGE + contrôle du hash) | ⚠️ Moyen (MERGE + contrôle du hash) |
| **Suivi de l'historique**    | ⚠️ Manuel (par les horodatages) | ❌ Perdu                                                     | ❌ Non                          | ✅ Complet                       |
| **Intégrité référentielle**  | ⚠️ Menacée (doublons)          | ⚠️ Menacée (suppressions)                                    | ✅ Préservée                    | ✅ Préservée                     |
| **Optimisation par hash**    | ❌ N/A                          | ❌ N/A                                                        | ✅ Ignore les lignes inchangées | ✅ Ignore les lignes inchangées  |
| **Complexité des requêtes**  | ❌ Élevée (déduplication obligatoire) | ✅ Simple                                               | ✅ Simple                       | ❌ Élevée (filtrer la dernière version) |
| **Gestion des mises à jour de la source** | ❌ Crée des doublons | ✅ Remplace proprement                                     | ✅ Met à jour proprement        | ✅ Crée une nouvelle version     |
| **Gestion des entités supprimées** | N/A                      | ✅ Les retire                                                 | ⚠️ Les conserve                | ⚠️ Les conserve                 |

***

## Quand utiliser chaque méthode

Cas d'usage et recommandations :

* Utilisez le mode insert lorsque :
  * Les événements sont réellement immuables (jamais mis à jour par la source)
  * Zone d'arrivée brute avant transformation
  * Données horodatées à forte granularité
  * Exemple : événements de clic, logs d'API, relevés de capteurs
* Utilisez le mode replace lorsque :
  * Faits : la source recalcule les métriques (avec une fenêtre de rattrapage)
  * Dimensions : les entités supprimées doivent être retirées immédiatement
  * Une table rase est nécessaire à chaque synchronisation
  * Exemple : métriques Google Ads, catalogues produits (correspondance exacte)
* Utilisez le mode upsert (sans historisation) lorsque :
  * Choix par défaut pour les tables de dimensions ⭐
  * Vous devez refléter les mises à jour tout en préservant les données
  * Vous voulez conserver les entités supprimées comme référence historique
  * La taille de la table ou le volume de requêtes rend l'historisation trop coûteuse
  * Exemple : campagnes, clients, produits (90 % des dimensions)
* Utilisez le mode upsert (avec historisation) lorsque :
  * La table est petite (< 10 000 lignes)
  * Le volume de requêtes est faible
  * Forte exigence de conformité ou d'audit
  * Vous comprenez et acceptez les conséquences sur le coût des requêtes
  * Exemple : petites hiérarchies de comptes, tables de configuration limitées

***
