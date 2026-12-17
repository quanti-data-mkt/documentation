# Date et partitionnement

La **date de référence** (ou date de synchronisation) définit le **périmètre temporel** de chaque synchronisation.

## Comment ça marche

QUANTI: traite les requêtes et les insertions **date par date**. Pour chaque synchronisation, une date de référence est définie (par exemple `2025-01-15`), et toutes les données de ce jour sont traitées ensemble.

## Exemple pratique

Si vous synchronisez des métriques publicitaires pour le **15 janvier 2025** :

* Date de référence = `2025-01-15`
* Toutes les données de ce jour sont récupérées depuis la plateforme source
* Ces données sont ensuite insérées dans votre data warehouse avec cette date de référence

## Partitionnement et optimisation

Sur les **tables de faits (métriques)**, QUANTI: utilise cette date de référence pour partitionner les tables par le champ `_quanti_date`.

Comment ça marche ?

```
campaign_stats table partitioned on _quanti_date

Partition 2025-01-13: [data from 01/13]
Partition 2025-01-14: [data from 01/14]
Partition 2025-01-15: [data from 01/15]  ← only this partition is affected
Partition 2025-01-16: [data from 01/16]
```

Lors d'une synchronisation pour le `2025-01-15`, seule la partition correspondante est visée :

* Les requêtes SQL parcourent **uniquement la partition concernée**
* Les opérations d'insertion et de suppression sont **isolées** dans cette partition
* Les autres partitions ne sont ni lues ni modifiées

{% hint style="success" %}
Le partitionnement par date avec `_quanti_date` vous permet de :

* **Optimiser les performances** : les requêtes SQL ne parcourent que les données strictement nécessaires + _quand where quanti_\_date \[>= <=, <, > =} est utilisé
* **Réduire les coûts** : moins de données parcourues = une facturation réduite sur votre data warehouse
* **Accélérer les synchronisations** : les opérations sont plus rapides car elles visent un sous-ensemble de données
* **Faciliter la maintenance** : possibilité de retraiter un jour précis sans toucher aux autres dates
* **Déterminer le périmètre de suppression** dans certaines méthodes d'insertion (mode REPLACE) : seules les données de cette date sont concernées
{% endhint %}

{% hint style="info" %}
Le partitionnement par `_quanti_date` est surtout utilisé sur les **tables de faits** (métriques, événements), où la notion de date est intrinsèque aux données. Les **tables de dimensions** (attributs) ne sont généralement pas partitionnées, car elles représentent un état global plutôt qu'une série temporelle.
{% endhint %}
