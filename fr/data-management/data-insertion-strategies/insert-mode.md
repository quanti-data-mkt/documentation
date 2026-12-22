# Mode insert : insérer sans supprimer

## Comment ça marche

Le **mode INSERT** suit un principe simple : **les nouvelles données sont ajoutées aux données existantes, sans aucune suppression**.

Chaque synchronisation ajoute des lignes à la table, que des données similaires ou identiques existent déjà ou non.

**Mise en œuvre technique :**

Le mode INSERT utilise de simples instructions SQL `INSERT`, **sans aucune clause `WHERE`**. Cela signifie :

* Pas besoin de parcourir les données existantes pour chercher des doublons
* Pas d'opérations complexes de filtrage ou de comparaison
* Une insertion directe dans la table

**Représentation visuelle :**

```
Existing data: [A, B, C]
New data:      [D, E]
Result:        [A, B, C, D, E]
```

**Exemple concret avec une table de faits :**

```
Initial state (campaign_stats table):
| date       | campaign_id | impressions | clicks | _quanti_loaded_at   |
|------------|-------------|-------------|--------|---------------------|
| 2025-01-15 | camp_123    | 1000        | 50     | 2025-01-16 08:00:00 |
| 2025-01-15 | camp_456    | 800         | 30     | 2025-01-16 08:00:00 |

After synchronization (same reference date):
| date       | campaign_id | impressions | clicks | _quanti_loaded_at   |
|------------|-------------|-------------|--------|---------------------|
| 2025-01-15 | camp_123    | 1000        | 50     | 2025-01-16 08:00:00 |
| 2025-01-15 | camp_456    | 800         | 30     | 2025-01-16 08:00:00 |
| 2025-01-15 | camp_123    | 1050        | 52     | 2025-01-17 09:00:00 | ← new row
| 2025-01-15 | camp_456    | 820         | 31     | 2025-01-17 09:00:00 | ← new row
```

**Caractéristiques clés :**

* Aucune opération de suppression
* Aucune mise à jour des lignes existantes
* Chaque synchronisation ajoute de nouvelles lignes
* La table grossit en continu

***

{% hint style="success" %}
#### Avantages

* ✅ Coûts d'insertion minimaux
  * **Pas de clause `WHERE` dans les requêtes INSERT** = pas besoin de parcourir les données existantes
  * Insertion nettement plus rapide qu'en UPSERT ou en REPLACE
  * Coûts de traitement plus faibles pendant la synchronisation
  * **Transfert de coût : du traitement vers le stockage**. Stocker des données coûte toujours moins cher que les traiter
* ✅ Préservation maximale des données
  * Aucun risque de perdre accidentellement des données historiques
  * Chaque synchronisation est enregistrée de façon sûre
  * Idéal pour les pistes d'audit et les exigences de conformité
* ✅ Simplicité et performance
  * Méthode d'insertion la plus rapide (aucune opération DELETE ou UPDATE)
  * Impact minimal sur les ressources de la base de données
  * Aucun verrou sur les données existantes
* ✅ Un modèle naturellement en ajout seul
  * Conforme aux principes des données immuables
  * Parfait pour les architectures pilotées par les événements
  * Facile à mettre en œuvre et à comprendre
* ✅ Reconstruction de l'unicité grâce à \_quanti\_loaded\_at
  * Le champ `_quanti_loaded_at` enregistre l'horodatage exact de l'insertion de la ligne
  * **Permet de recréer l'unicité de la table a posteriori**, avant les étapes de transformation
  * Vous pouvez toujours identifier la version la plus récente de chaque enregistrement
  * Facilite la construction, en aval, de vues dédupliquées ou de tables matérialisées
{% endhint %}

{% hint style="warning" %}
#### Inconvénients

* ❌ Croissance importante de la table
  * Le volume de stockage augmente à chaque synchronisation
  * Même si les données sources n'ont pas changé, de nouvelles lignes sont ajoutées
  * **Compromis : coûts de traitement plus faibles → coûts de stockage plus élevés** (mais le stockage reste moins cher)
  * Peut vite conduire à de très grosses tables
* ❌ Risque élevé de doublons
  * Si les mêmes données sont synchronisées deux fois, elles apparaissent deux fois dans la table
  * Aucun mécanisme de déduplication intégré au moment de l'insertion
  * Demande une logique de déduplication dans la couche de transformation
* ❌ Requêtes complexes nécessaires
  * Les requêtes d'analyse doivent traiter les doublons explicitement
  * Il faut déterminer quelle ligne est la « bonne » à l'aide de `_quanti_loaded_at`
  * Les agrégations peuvent donner des résultats faux sans un filtrage adapté
* ❌ Inadapté aux mises à jour
  * Ne peut pas refléter proprement les changements apportés aux enregistrements existants
  * Si le statut d'une campagne change, l'ancienne et la nouvelle valeur coexistent
  * Impossible d'obtenir une vue propre de l'« état courant » sans déduplication
{% endhint %}

***

## Cas d'usage

Idéal pour :

*   Les journaux d'événements et les flux d'activité

    ```
    Example: Click events, impression logs, user actions
    Reason: Events are immutable facts that should never be modified
    ```
*   Les enregistrements de transactions

    ```
    Example: Payment transactions, order completions, API calls
    Reason: Each transaction is a unique occurrence in time
    ```
*   Les métriques horodatées à forte granularité

    ```
    Example: Real-time sensor data, minute-level analytics
    Reason: Each timestamp represents a distinct measurement
    ```
*   Les zones d'arrivée des données brutes

    ```
    Example: Initial data ingestion before transformation (bronze layer)
    Reason: Preserve complete historical record of all incoming data
    Cost optimization: Cheaper insertion, deduplication handled in transformation
    ```

Inadapté pour :

*   Les tables de dimensions (attributs)

    ```
    Problem: Multiple versions of the same entity without clear "current" state
    Example: A campaign with 10 status changes creates 10 rows
    ```
*   Les métriques agrégées par jour susceptibles d'être recalculées

    ```
    Problem: Duplicates make it impossible to know which values are correct
    Example: Same date appears multiple times with different values
    ```
*   Les données de référence (master data) ou les tables de référence

    ```
    Problem: No way to update existing records
    Example: Cannot reflect changes to campaign names or budgets
    ```

***

## Bonnes pratiques

{% stepper %}
{% step %}
### Appuyez-vous sur \_quanti\_loaded\_at pour la déduplication

* Utilisez systématiquement `_quanti_loaded_at` dans les requêtes de transformation pour identifier la dernière version.
* Ce champ est la clé pour recréer l'unicité.
* Documentez la logique de déduplication pour les consommateurs des données.
{% endstep %}

{% step %}
### Mettez en place la déduplication dans la couche de transformation

* Créez en aval des vues ou des tables dédupliquées.
* Utilisez `ROW_NUMBER()` avec `PARTITION BY` sur les champs de la clé primaire.
* Triez par `_quanti_loaded_at DESC` pour obtenir la version la plus récente.
{% endstep %}

{% step %}
### Assurez-vous d'une vraie immuabilité

* N'utilisez le mode INSERT que pour des données qui ne changent réellement jamais une fois créées.
* Vérifiez que votre plateforme source ne met pas à jour les enregistrements historiques.
* Si des mises à jour ont lieu, le mode INSERT créera des doublons sans moyen clair de les départager.
{% endstep %}

{% step %}
### Surveillez la croissance des tables

* Configurez des alertes en cas d'augmentation inattendue de la taille des tables.
* Mettez en place des politiques de rétention des données si nécessaire.
* Envisagez d'archiver ou de partitionner les anciennes données.
* Mettez en balance les coûts de stockage et les économies de coûts de traitement.
{% endstep %}

{% step %}
### Documentez le choix

* Expliquez clairement aux consommateurs des données pourquoi le mode INSERT est utilisé.
* Fournissez des exemples de requêtes qui montrent comment traiter les doublons.
* Expliquez le modèle de données et la stratégie de déduplication.
{% endstep %}
{% endstepper %}

***

## Exemple : recréer l'unicité avec \_quanti\_loaded\_at

Le champ `_quanti_loaded_at` vous permet de reconstruire l'unicité de la table avant les transformations.

Obtenir la version la plus récente de chaque enregistrement :

```sql
SELECT *
FROM campaign_stats
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY date, campaign_id  -- Primary Key fields
  ORDER BY _quanti_loaded_at DESC -- Most recent insertion first
) = 1
```

Créer une vue dédupliquée :

```sql
CREATE VIEW campaign_stats_unique AS
SELECT 
  date,
  campaign_id,
  impressions,
  clicks,
  _quanti_loaded_at
FROM campaign_stats
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY date, campaign_id
  ORDER BY _quanti_loaded_at DESC
) = 1
```

Agréger uniquement les événements uniques :

```sql
SELECT 
  date,
  campaign_id,
  SUM(impressions) as total_impressions,
  SUM(clicks) as total_clicks
FROM (
  SELECT *
  FROM campaign_stats
  QUALIFY ROW_NUMBER() OVER (
    PARTITION BY date, campaign_id
    ORDER BY _quanti_loaded_at DESC
  ) = 1
)
GROUP BY date, campaign_id
```

***

## Synthèse de l'optimisation des coûts

**Mode INSERT = coûts de traitement plus faibles + coûts de stockage plus élevés**

| Aspect        | Impact            | Explication                            |
| ------------- | ----------------- | -------------------------------------- |
| **Insertion** | ✅ Moins cher      | Pas de clause `WHERE` = aucune donnée à parcourir |
| **Stockage**  | ❌ Plus cher       | La table grossit à chaque synchronisation |
| **Requêtes**  | ⚠️ Plus cher      | Plus de lignes à parcourir, et une déduplication à faire |
| **Global**    | ✅ Bilan positif   | Le stockage coûte moins cher que le calcul |

Meilleur cas d'usage : les couches d'ingestion de données brutes, où la déduplication est traitée en aval dans les pipelines de transformation.
