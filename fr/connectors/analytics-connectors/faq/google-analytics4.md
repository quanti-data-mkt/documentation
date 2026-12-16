---
description: Questions fréquentes sur Google Analytics 4
---

# Google Analytics 4 : FAQ

***

### Pourquoi est-ce que je vois `(data not available)` ou `(not set)` comme valeurs de source dans mon rapport d'acquisition ?

**`(data not available)`** : cette valeur apparaît lorsque GA4 n'a pas encore finalisé le traitement de l'attribution pour les sessions récentes. Google met généralement de 2 à 3 jours à traiter complètement les données d'acquisition. Pendant ce délai, les lignes concernées sont renvoyées avec `(data not available)` comme valeur provisoire, puis corrigées rétroactivement une fois le traitement terminé.

Pour que cette correction s'applique dans votre table BigQuery, deux conditions doivent être réunies :
- Le connecteur doit avoir une **fenêtre de rattrapage (lookback window) d'au moins 3 jours**
- La méthode d'insertion doit être **REPLACE ou UPSERT** : avec une configuration en INSERT seul, les lignes contenant `(data not available)` ne sont jamais écrasées

**`(not set)`** : GA4 ne dispose d'aucune information d'attribution pour ces sessions. C'est définitif et cela ne changera pas avec le temps. Causes fréquentes : trafic direct (URL saisie à la main ou ouverte depuis un favori), référent bloqué par le navigateur, ou événements importés sans contexte d'acquisition.

QUANTI: n'est à l'origine d'aucune de ces deux valeurs : le connecteur renvoie les données exactement telles que l'API GA4 Data les expose.

### Pourquoi mon rapport est-il vide sur les dates anciennes, alors que les dates récentes se chargent correctement ?

GA4 ne fournit pas certaines dimensions sur les dates anciennes.
Lorsqu'un rapport contient l'une d'elles, GA4 ne renvoie **aucune ligne** pour ces dates, et pas seulement une colonne vide.
L'API le signale avec `DATA_TRUNCATION_TYPE_DATE_RANGE`.

Dimensions concernées dans les pre-built reports de QUANTI: :

| Dimension | Rapports |
|---|---|
| `browser_version` | Funnel Tech |
| `manual_creative_format`, `source_platform` | Data Driven Transaction IDs |
| `first_user_manual_creative_format`, `first_user_manual_marketing_tactic` | First User Acquisition |
| `sessionmanual_creative_format`, `sessionmanual_marketing_tactic`, `session_source_platform` | Session Acquisition |

**Pour charger votre historique**, retirez ces dimensions du rapport, puis lancez un rechargement de l'historique.

QUANTI: n'est pas à l'origine de cette limite, elle vient de Google : le connecteur renvoie les données exactement telles que l'API GA4 Data les expose.
