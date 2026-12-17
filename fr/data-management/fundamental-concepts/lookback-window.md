# Fenêtre de rattrapage (lookback window)

La **fenêtre de rattrapage** (lookback window) définit la **période** sur laquelle un connecteur récupère des données à chaque synchronisation, par rapport à la date de référence.

{% hint style="info" %}
Pourquoi utiliser une fenêtre de rattrapage ?

Les données des plateformes sources (Google Ads, Meta, etc.) ne sont pas toujours finalisées immédiatement. Plusieurs facteurs peuvent entraîner des modifications rétroactives :

* **Délais de traitement des données** : les métriques peuvent être mises à jour des heures ou des jours après l'événement réel
* **Ajustements d'attribution** : des conversions peuvent être attribuées rétroactivement à des clics antérieurs
* **Corrections de la plateforme** : les plateformes sources peuvent corriger ou recalculer des données historiques
* **Différences de fuseau horaire** : les événements proches de minuit peuvent être réaffectés à la bonne date
{% endhint %}

{% stepper %}
{% step %}
### Fonctionnement

Au lieu de synchroniser uniquement les données de la date de référence, le connecteur récupère les données d'une **période incluant des jours passés** (la fenêtre de rattrapage) afin de capter les mises à jour rétroactives.
{% endstep %}

{% step %}
### Exemple avec une fenêtre de rattrapage de 7 jours

Date du jour : 2025-01-22\
Date de référence : 2025-01-15\
Fenêtre de rattrapage : 7 jours

Données récupérées pour les dates :

* 2025-01-15 (date de référence)
* 2025-01-14
* 2025-01-13
* 2025-01-12
* 2025-01-11
* 2025-01-10
* 2025-01-09 (date de référence - 6 jours)

Toutes les données de ces 7 jours sont récupérées et synchronisées, ce qui garantit que toute mise à jour rétroactive est captée.
{% endstep %}

{% step %}
### Exemple pratique

Synchronisation initiale le 16/01 :

```
| date       | campaign_id | clicks |
| 2025-01-15 | camp_123    | 100    |
```

Synchronisation le 20/01 avec une fenêtre de rattrapage de 7 jours :

```
| date       | campaign_id | clicks |
| 2025-01-15 | camp_123    | 105    | ← updated (5 additional clicks attributed retroactively)
```
{% endstep %}

{% step %}
### Impact selon la méthode d'insertion

La fenêtre de rattrapage interagit différemment avec chaque méthode d'insertion :

* **Mode replace** : les données précédentes comprises dans la fenêtre de rattrapage sont supprimées et remplacées par des données fraîches venues de la source.
* **Mode upsert** : les lignes sont mises à jour avec les nouvelles valeurs, en préservant l'historique si cela est configuré.
* **Mode insert** : peut créer des doublons si les mêmes données sont récupérées plusieurs fois (déconseillé avec une fenêtre de rattrapage).
{% endstep %}

{% step %}
### Valeurs typiques de fenêtre de rattrapage

| Type de plateforme                        | Fenêtre courante | Raison                                           |
| ----------------------------------------- | ---------------- | ------------------------------------------------ |
| Plateformes publicitaires (Google Ads, Meta) | De 3 à 7 jours | Fenêtres d'attribution, délais de conversion     |
| Plateformes analytics (GA4)               | De 1 à 3 jours   | Délais de traitement, clôture des sessions       |
| CRM et ventes (Salesforce, HubSpot)       | De 1 à 2 jours   | Délais de saisie, mises à jour par lots          |
| E-commerce (Shopify, WooCommerce)         | De 1 à 2 jours   | Mises à jour de commandes, remboursements        |
{% endstep %}

{% step %}
### Compromis

<table><thead><tr><th width="160.20703125">Critère</th><th>Fenêtre de rattrapage plus longue</th><th>Fenêtre de rattrapage plus courte</th></tr></thead><tbody><tr><td><strong>Complétude des données</strong></td><td>✅ Données plus complètes et plus exactes</td><td>⚠️ Risque de manquer des mises à jour rétroactives</td></tr><tr><td><strong>Modifications rétroactives</strong></td><td>✅ Capte toutes les corrections de la plateforme</td><td>❌ Peut manquer une attribution tardive ou des corrections</td></tr><tr><td><strong>Durée de synchronisation</strong></td><td>❌ Temps de traitement plus long</td><td>✅ Synchronisations plus rapides</td></tr><tr><td><strong>Coûts du data warehouse</strong></td><td>❌ Plus élevés (davantage de partitions lues ou écrites)</td><td>✅ Plus faibles (moins de partitions touchées)</td></tr><tr><td><strong>Cohérence des données</strong></td><td>✅ Plus fiable pour le reporting</td><td>⚠️ Incohérences possibles dans le temps</td></tr><tr><td><strong>Cas d'usage</strong></td><td>Métriques critiques, analyse d'attribution</td><td>Données à fort volume, métriques stables</td></tr></tbody></table>
{% endstep %}

{% step %}
### Bonnes pratiques

* Configurez la fenêtre de rattrapage en fonction de la **fenêtre d'attribution de la plateforme**.
* Surveillez la stabilité des données : si les valeurs changent sensiblement après plusieurs jours, allongez la fenêtre de rattrapage.
* Pour les métriques critiques, préférez une fenêtre de rattrapage plus longue afin de garantir l'exactitude des données.
* Pour les tables à fort volume dont les données sont stables, une fenêtre de rattrapage plus courte peut suffire.
{% endstep %}

{% step %}
### Configuration dans QUANTI:

La fenêtre de rattrapage se configure au niveau du connecteur et peut être ajustée selon vos exigences de qualité des données et le comportement propre à chaque plateforme.
{% endstep %}
{% endstepper %}

### reverse_lookback — Fenêtre de rattrapage d'un push reverse

Sur un connecteur reverse, la fenêtre de rattrapage fixe le nombre de jours de lignes renvoyés à la plateforme de destination à chaque exécution, ce qui n'est pas la même chose que rafraîchir des jours dans votre data warehouse.

**Où la trouver**

Dans l'onglet Sync du connecteur reverse, le même sélecteur que sur un connecteur pull. Elle s'applique à la colonne de date déclarée comme champ de date source du push.

**Pourquoi c'est important**

Recopier la valeur utilisée sur les connecteurs pull, où 7 jours est une valeur ordinaire. Un push en mode insert ne garde aucun instantané de ce qu'il a déjà envoyé : toute la fenêtre repart à chaque exécution, et c'est à la destination d'écarter les répétitions. Meta ne le fait que pour les événements reçus dans les 48 heures qui suivent le premier événement portant un event_id donné : une fenêtre de 3 jours ou plus renvoie donc le jour le plus ancien après l'expiration de la déduplication, et le même achat est compté deux fois, ce qui gonfle les conversions que la plateforme rapporte et les enchères qu'elle place dessus. Deux jours couvrent deux exécutions quotidiennes, ce qui est le plafond en pratique. Une fenêtre plus longue ne rend pas non plus rattrapable un jour manqué : corrigez plutôt l'heure à laquelle la synchronisation s'exécute.
