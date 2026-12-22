# Mode replace : suppression puis insertion

## Fonctionnement

Le mode replace suit un processus en deux étapes : supprimer les données existantes dans un périmètre défini, puis insérer les nouvelles données.

Chaque synchronisation produit ainsi des données propres, puisque les anciennes valeurs sont retirées avant l'écriture des nouvelles.

Mise en œuvre technique :

{% stepper %}
{% step %}
### Suppression (étape 1)

Une instruction DELETE avec une clause WHERE retire les données du périmètre de synchronisation.
{% endstep %}

{% step %}
### Insertion (étape 2)

Une instruction INSERT ajoute les nouvelles données.
{% endstep %}
{% endstepper %}

La différence essentielle tient au périmètre de suppression, qui varie selon le type de table.

Représentation visuelle :

```
Step 1 - DELETE: Remove data matching the scope
Step 2 - INSERT: Add new data
Result: Only new data remains in the scope
```

***

## Périmètre de suppression selon le type de table

En mode replace, il est indispensable de bien comprendre le périmètre de suppression :

### Tables de faits (métriques)

Périmètre : uniquement la date de référence en cours de synchronisation

Exemple avec une table de métriques quotidiennes :

```
Existing data:
| date       | campaign_id | impressions | clicks |
|------------|-------------|-------------|--------|
| 2025-01-14 | camp_123    | 900         | 45     |
| 2025-01-15 | camp_123    | 1000        | 50     | ← will be deleted
| 2025-01-15 | camp_456    | 800         | 30     | ← will be deleted
| 2025-01-16 | camp_123    | 1100        | 55     |

Synchronization for 2025-01-15 with new data:
DELETE WHERE date = '2025-01-15'  -- Only this date

New data inserted:
| date       | campaign_id | impressions | clicks |
|------------|-------------|-------------|--------|
| 2025-01-15 | camp_123    | 1050        | 52     |
| 2025-01-15 | camp_456    | 820         | 31     |

Final result:
| date       | campaign_id | impressions | clicks |
|------------|-------------|-------------|--------|
| 2025-01-14 | camp_123    | 900         | 45     | ← preserved
| 2025-01-15 | camp_123    | 1050        | 52     | ← replaced
| 2025-01-15 | camp_456    | 820         | 31     | ← replaced
| 2025-01-16 | camp_123    | 1100        | 55     | ← preserved
```

### Tables de dimensions (attributs)

Périmètre : la table entière

Exemple avec une table d'attributs de campagne :

```
Existing data:
| campaign_id | name              | status | budget |
|-------------|-------------------|--------|--------|
| camp_123    | Summer Campaign   | ACTIVE | 5000   | ← will be deleted
| camp_456    | Winter Campaign   | PAUSED | 3000   | ← will be deleted
| camp_789    | Spring Campaign   | ACTIVE | 4000   | ← will be deleted

Synchronization with new data:
DELETE FROM campaigns  -- Entire table deleted

New data inserted (current state from source):
| campaign_id | name              | status | budget |
|-------------|-------------------|--------|--------|
| camp_123    | Summer Campaign   | PAUSED | 5500   | ← updated values
| camp_456    | Winter Campaign   | PAUSED | 3000   | ← same values
| camp_890    | Fall Campaign     | ACTIVE | 6000   | ← new campaign

Final result:
| campaign_id | name              | status | budget |
|-------------|-------------------|--------|--------|
| camp_123    | Summer Campaign   | PAUSED | 5500   |
| camp_456    | Winter Campaign   | PAUSED | 3000   |
| camp_890    | Fall Campaign     | ACTIVE | 6000   |

Note: camp_789 is gone (deleted from source)
```

***

{% hint style="success" %}
## Avantages

✅ Des données propres, par construction

* Aucun doublon possible dans le périmètre de synchronisation
* Chaque synchronisation repart d'une base propre
* La cohérence des données est assurée pour chaque date de référence

✅ Prise en compte des corrections de la source

* Si la plateforme source recalcule ses métriques, les nouvelles valeurs remplacent les anciennes
* Parfait pour les métriques qui peuvent être ajustées rétroactivement
* Idéal en combinaison avec des fenêtres de rattrapage (lookback windows)

✅ Des dimensions fidèles à l'instant présent

* Les tables de dimensions reflètent toujours l'état actuel de la source
* Les entités supprimées dans la source sont retirées automatiquement
* Aucun enregistrement périmé ou obsolète

✅ Une taille de table prévisible

* Tables de faits : la taille est stable par partition (une date = un nombre de lignes fixe)
* Tables de dimensions : la taille reflète le nombre actuel d'entités dans la source
* Pas de croissance incontrôlée

✅ Des requêtes simples

* Aucune logique de déduplication nécessaire
* Accès direct aux données les plus récentes
* Des agrégations sans détour
{% endhint %}

***

##

{% hint style="warning" %}
## Inconvénients



❌ Perte complète de l'historique sur les dimensions

* Les valeurs précédentes des attributs sont définitivement supprimées
* Impossible de suivre l'évolution du statut d'une campagne dans le temps
* Aucune piste d'audit des modifications
* Impossible de répondre à « quelle était la valeur à la date X ? »

❌ Risque en cas d'échec partiel

* Si la suppression réussit mais que l'insertion échoue, les données sont perdues
* Exige une gestion des erreurs et des transactions robuste
* Des stratégies de sauvegarde et de restauration sont indispensables

❌ Coûts de traitement plus élevés

* Les opérations DELETE imposent de parcourir les données (évaluation de la clause WHERE)
* Plus coûteux que le mode insert
* L'impact augmente avec la taille de la table

❌ Impact sur les performances des grandes tables de dimensions

* La suppression d'une table entière peut être lente
* L'insertion de gros volumes de données prend du temps
* Peut créer des verrous pendant la synchronisation

❌ Aucune analyse historique pour les dimensions

* Impossible d'analyser dans le temps les changements d'attributs
* Impossible de reconstituer les états passés
* Des capacités d'analyse limitées pour la business intelligence
{% endhint %}

## Cas d'usage

Idéal pour :

📊 Les tables de faits dont les métriques sont recalculées

```
Example: Daily advertising metrics (impressions, clicks, conversions)
Reason: Platforms recalculate metrics with attribution windows
Benefit: Lookback window ensures latest values replace old ones
```

📊 Les tables de dimensions qui n'ont besoin que de l'état actuel

```
Example: Current campaign configurations, active product catalog
Reason: Only current state matters, history not needed
Benefit: Always reflects exact source state, deleted items removed
```

📊 Les données agrégées susceptibles d'être retraitées

```
Example: Daily summary tables, pre-aggregated reports
Reason: Source may recalculate aggregations
Benefit: Clean replacement ensures accuracy
```

📊 Les corrections de qualité des données

```
Example: Correcting malformed data, reprocessing with fixes
Reason: Need to replace incorrect data completely
Benefit: Clean slate for each sync scope
```

Ne convient pas pour :

❌ Les tables de dimensions qui exigent un suivi historique

```
Problem: All previous values are lost permanently
Example: Cannot track campaign status changes over time
Alternative: Use UPSERT mode with historization
```

❌ Les synchronisations très fréquentes sur de grandes tables

```
Problem: Delete + insert on large tables is expensive
Example: Hourly syncs on million-row dimension tables
Alternative: Use UPSERT mode or optimize sync frequency
```

❌ Les journaux d'événements ou les transactions immuables

```
Problem: Events should never be deleted
Example: Click events, payment transactions
Alternative: Use INSERT mode
```

❌ Les exigences de conformité ou d'audit

```
Problem: Complete data history may be legally required
Example: Financial transactions, medical records
Alternative: Use UPSERT mode or INSERT mode with archival
```

***

## Bonnes pratiques

{% stepper %}
{% step %}
### Comprenez clairement votre périmètre de suppression

* Tables de faits : seule la partition de la date de référence est concernée
* Tables de dimensions : la table entière est remplacée
* Documentez ce comportement pour les utilisateurs des données
{% endstep %}

{% step %}
### Associez-le à des fenêtres de rattrapage adaptées

* Utilisez la fenêtre de rattrapage pour capter les corrections de la plateforme source
* Trouvez l'équilibre entre exactitude des données et coûts de traitement
* Valeur courante : de 3 à 7 jours pour les plateformes publicitaires
{% endstep %}

{% step %}
### Mettez en place une gestion des erreurs robuste

* Utilisez des transactions lorsque c'est possible
* Surveillez les échecs partiels
* Tenez prêtes des procédures de retour arrière et de restauration
{% endstep %}

{% step %}
### Réfléchissez à la stratégie de partitionnement

* Assurez-vous que les tables de faits sont partitionnées par `_quanti_date`
* Vérifiez que l'élagage des partitions (partition pruning) fonctionne correctement
* Surveillez les coûts au niveau des partitions
{% endstep %}

{% step %}
### Évaluez vos besoins en données historiques

* Si l'historique est nécessaire pour les dimensions, utilisez plutôt le mode upsert
* Pour les tables de faits, le mode replace est souvent adapté
* Documentez l'arbitrage retenu
{% endstep %}

{% step %}
### Surveillez les performances de synchronisation

* Suivez les durées des opérations DELETE + INSERT
* Déclenchez des alertes sur les échecs ou les ralentissements
* Optimisez si les plages de synchronisation deviennent problématiques
{% endstep %}

{% step %}
### Sauvegardez les tables de dimensions critiques

* Avant de migrer vers le mode replace, sauvegardez les données historiques
* Envisagez d'archiver des instantanés à intervalles réguliers
* Mettez en place des politiques de rétention si nécessaire
{% endstep %}
{% endstepper %}

***

## Exemple : mode replace avec fenêtre de rattrapage

Scénario : des métriques Google Ads avec une fenêtre d'attribution de 7 jours

```
Day 1 (2025-01-15): Initial sync
| date       | campaign_id | conversions |
|------------|-------------|-------------|
| 2025-01-15 | camp_123    | 10          |

Day 8 (2025-01-22): Sync with 7-day lookback
- Source platform attributes 3 additional conversions to 2025-01-15
- Lookback window retrieves data for 2025-01-15 through 2025-01-22
- REPLACE mode deletes 2025-01-15 data
- New value inserted:

| date       | campaign_id | conversions |
|------------|-------------|-------------|
| 2025-01-15 | camp_123    | 13          | ← updated (10 + 3)
| 2025-01-16 | camp_123    | 15          |
| ...        | ...         | ...         |
| 2025-01-22 | camp_123    | 12          |
```

Sans le mode replace : vous auriez des lignes en double pour le 2025-01-15, avec des valeurs de conversion différentes.

Avec le mode replace : des données propres, avec les valeurs les plus exactes.

***

## Comparaison : tables de faits et tables de dimensions

| Aspect                  | Tables de faits          | Tables de dimensions        |
| ----------------------- | ------------------------ | --------------------------- |
| **Périmètre de suppression** | Date de référence uniquement | Table entière          |
| **Données conservées**  | Les autres dates ne sont pas touchées | Rien n'est conservé |
| **Suivi historique**    | ✅ Oui (par date)         | ❌ Non                       |
| **Taille habituelle**   | Très grande              | Petite à moyenne            |
| **Fréquence de synchronisation** | Quotidienne     | Quotidienne à hebdomadaire  |
| **Impact sur les performances** | Faible (au niveau de la partition) | Moyen à élevé (table entière) |
| **Cas d'usage**         | Métriques avec corrections | Instantanés de l'état actuel |
