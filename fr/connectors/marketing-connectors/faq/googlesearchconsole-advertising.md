---
description: Questions fréquentes sur Google Search Console
---

# Google Search Console : FAQ

***

### Les clics et les impressions dans QUANTI: ne correspondent pas à l'interface GSC

**Symptôme**\
Les totaux de clics et d'impressions des tables QUANTI: diffèrent de ce qu'affiche l'interface Google Search Console, même avec des filtres identiques.

**Comprendre les méthodes d'agrégation**

L'API GSC expose deux méthodes d'agrégation. Voici leur correspondance avec les tables QUANTI: concernées :

| Méthode | Tables QUANTI: | Comportement |
|---|---|---|
| `byProperty` | `*_by_site` | 1 impression/clic au maximum par requête, même si plusieurs URL apparaissent → chiffres plus bas |
| `byPage` | `*_by_page` | 1 impression/clic par URL affichée dans les résultats → chiffres plus élevés |

**L'interface GSC utilise `byProperty` par défaut** pour le graphique de performance global. Le tableau situé sous le graphique passe à `byPage` lorsque la dimension *Pages* est sélectionnée.

> ℹ️ Pour reproduire les chiffres affichés dans le graphique de l'interface GSC, utilisez les tables `*_by_site`.

**Si l'écart persiste malgré la même méthode d'agrégation**

Même méthode d'agrégation, mais des chiffres toujours différents ? Vérifiez les points suivants :

* La plage de dates est-elle strictement identique des deux côtés ?
* Les filtres (pays, appareil, type de recherche) sont-ils les mêmes ?
* Vérifiez le type de propriété GSC : une **propriété de domaine** agrège les sous-domaines, une **propriété avec préfixe d'URL** ne le fait pas.

**Référence** : [Comment les données de la Search Console sont calculées](https://support.google.com/webmasters/answer/6155685)

***

### La synchronisation échoue avec l'erreur 403 "Search Analytics load quota exceeded"

**Symptôme**\
Une synchronisation renvoie l'erreur suivante :

```
analytics request failed for web: HTTP 403: Search Analytics load quota exceeded.
```

**Explication**\
L'API Google Search Console applique des limites de débit aux requêtes sur le point d'entrée (endpoint) Search Analytics. Lorsqu'une synchronisation déclenche trop de requêtes sur une courte période (typiquement en synchronisant simultanément plusieurs propriétés, plusieurs types de rapports ou une large plage de dates), le quota est dépassé et l'API renvoie une erreur 403.

Les limites applicables sont les suivantes :

| Périmètre | Limite |
|---|---|
| Par site | 1 200 requêtes/minute |
| Par utilisateur | 1 200 requêtes/minute |
| Par projet GCP | 40 000 requêtes/minute / 30 000 000 requêtes/jour |

**Que faire**

QUANTI: relancera automatiquement la synchronisation à la prochaine exécution planifiée. Si l'erreur persiste :

* Réduisez le nombre de types de rapports activés sur le connecteur : désélectionnez les tables dont vous n'avez pas besoin
* Augmentez l'intervalle de synchronisation pour réduire la charge simultanée
* Si vous avez plusieurs connecteurs GSC sur le même projet GCP, décalez leurs horaires de synchronisation

**Référence** : [Limites d'utilisation de l'API Google Search Console](https://developers.google.com/webmaster-tools/limits?hl=fr#qps-quota)

***

### Les données d'hier ou d'avant-hier sont absentes ou incomplètes

**Symptôme**\
Les 1 à 3 derniers jours de données sont absents ou affichent des chiffres plus bas que prévu dans les tables GSC.

**Explication**\
C'est un comportement attendu et documenté par Google : il s'applique de la même façon à l'interface GSC et à l'API, qui puisent dans le même pipeline de données. Google met généralement 2 à 3 jours à finaliser les données Search Analytics. Pendant ce délai, les données des jours les plus récents peuvent être absentes ou provisoires (encore en cours de collecte et susceptibles de changer).

Ce n'est pas un problème du connecteur QUANTI: lui-même. Le connecteur récupère exactement ce que l'API expose au moment de la synchronisation.

**Que faire**\
Assurez-vous que la fenêtre de rattrapage (lookback window) du connecteur est réglée sur au moins **3 jours**, afin que les données provisoires des jours récents soient resynchronisées et mises à jour une fois finalisées par Google.

**Référence** : [Google Search Console : délais des données du rapport sur les performances](https://support.google.com/webmasters/answer/7576553)
