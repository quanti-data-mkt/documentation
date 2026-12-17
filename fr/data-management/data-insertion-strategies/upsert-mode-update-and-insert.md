# Mode upsert : mettre à jour et insérer

## Comment ça marche

Le **mode UPSERT** combine les opérations UPDATE et INSERT : **les lignes existantes (identifiées par leur clé primaire) sont mises à jour, et les nouvelles lignes sont insérées. Aucune donnée n'est supprimée.**

C'est la **méthode d'insertion privilégiée** de QUANTI:, car elle offre le meilleur équilibre entre préservation et exactitude des données.

{% stepper %}
{% step %}
### Mise en œuvre technique

Le mode UPSERT utilise une instruction `MERGE` (ou équivalente) qui :

* Fait correspondre les lignes sur les champs de la clé primaire (par `_quanti_id`)
* Vérifie si les données ont réellement changé (par comparaison de `_quanti_hash`)
* Met à jour ou insère les lignes correspondantes uniquement si les données ont changé
* Insère les lignes sans correspondance comme nouveaux enregistrements
{% endstep %}

{% step %}
### Optimisation par détection des changements

QUANTI: utilise deux champs techniques pour optimiser les opérations :

* **`_quanti_id`** : identifiant composite créé en concaténant tous les champs de la clé primaire (les champs avec `quantiId: true`)
* **`_quanti_hash`** : hash de tous les champs de la table, utilisé comme empreinte des données

Quand une ligne avec le même `_quanti_id` est trouvée, QUANTI: compare le `_quanti_hash` :

* S'il est **différent** → les données ont changé → UPDATE.
* S'il est **identique** → les données n'ont pas changé → **SKIP** (aucune opération effectuée)

Cela évite les insertions inutiles quand les données sources n'ont pas changé, ce qui réduit nettement les coûts de stockage et le temps de traitement.
{% endstep %}
{% endstepper %}

**Représentation visuelle :**

```
Existing data based on PK:
  Row A (PK=1): [old values] hash: abc123
  Row B (PK=2): [old values] hash: def456

New data:
  Row A (PK=1): [new values] hash: xyz789  ← PK matches, hash different → UPDATE
  Row B (PK=2): [old values] hash: def456  ← PK matches, hash identical → SKIP
  Row C (PK=3): [new values] hash: ghi012  ← PK new → INSERT

Result:
  Row A (PK=1): [new values] hash: xyz789  ← updated
  Row B (PK=2): [old values] hash: def456  ← unchanged (no operation)
  Row C (PK=3): [new values] hash: ghi012  ← inserted
```

**Exemple concret avec une table de dimensions :**

```
Existing data (campaigns table):
| campaign_id | name            | status | budget | _quanti_hash | _quanti_loaded_at   |
|-------------|-----------------|--------|--------|--------------|---------------------|
| camp_123    | Summer Campaign | ACTIVE | 5000   | abc123       | 2025-01-15 10:00:00 |
| camp_456    | Winter Campaign | PAUSED | 3000   | def456       | 2025-01-15 10:00:00 |

Primary Key: (campaign_id)

New data from synchronization:
| campaign_id | name            | status | budget |
|-------------|-----------------|--------|--------|
| camp_123    | Summer Campaign | PAUSED | 5500   | → hash: xyz789 (different)
| camp_456    | Winter Campaign | PAUSED | 3000   | → hash: def456 (identical)
| camp_789    | Fall Campaign   | ACTIVE | 6000   | → hash: ghi012 (new)

Result:
| campaign_id | name            | status | budget | _quanti_hash | _quanti_loaded_at   |
|-------------|-----------------|--------|--------|--------------|---------------------|
| camp_123    | Summer Campaign | PAUSED | 5500   | xyz789       | 2025-01-20 14:00:00 | ← updated
| camp_456    | Winter Campaign | PAUSED | 3000   | def456       | 2025-01-15 10:00:00 | ← skipped (unchanged)
| camp_789    | Fall Campaign   | ACTIVE | 6000   | ghi012       | 2025-01-20 14:00:00 | ← inserted
```

**Exemple d'impact :**\
Si vous synchronisez 10 000 campagnes par jour et que seules 500 changent chaque jour, QUANTI: n'effectue des opérations que sur ces 500 lignes et ignore entièrement les 9 500 lignes inchangées.

{% hint style="danger" %}
#### ⚠️ Point critique : impact sur les performances des tables de dimensions

Les tables de dimensions ne sont généralement PAS partitionnées (contrairement aux tables de faits). Les tables de dimensions historisées imposent donc de parcourir TOUTE la table pour trouver la dernière version de chaque entité, ce qui entraîne de fortes hausses du coût des requêtes et du stockage, et des performances dégradées.

Exemples de conséquences :

* Croissance de la taille de la table : 10 000 lignes → 500 000 lignes (50 changements/campagne/an)
* Lignes parcourues par les requêtes : 10 000 lignes → 500 000 lignes (50 fois plus cher)
* Exemple de coût mensuel : \~5 $ → \~250 $ (multiplié par 50)

Pourquoi cela ne touche pas les tables de faits :

* Les tables de faits sont partitionnées par date (`_quanti_date`) et les requêtes incluent généralement des filtres de date, si bien que l'élagage des partitions (partition pruning) réduit les données parcourues.
{% endhint %}

***

## Caractéristique essentielle : aucune suppression

**⚠️ Le mode UPSERT ne supprime JAMAIS de lignes de votre table.**

C'est une différence fondamentale avec le mode REPLACE.

Ce qui se passe quand des entités sont supprimées de la source : les lignes correspondantes restent dans votre table (UPSERT ne les retire pas). Cela préserve l'intégrité référentielle et les pistes d'audit, mais peut créer avec le temps des enregistrements orphelins ou périmés.

***

## Le mode UPSERT pour l'historisation

Le mode UPSERT peut être configuré pour **conserver les valeurs historiques** au lieu de mettre à jour les lignes en place. Une nouvelle ligne est alors créée à chaque changement, et les anciennes valeurs sont gardées.

**Exemple d'historisation :**

```
Existing data (campaigns table):
| campaign_id | name            | status | budget | _quanti_loaded_at   |
|-------------|-----------------|--------|--------|---------------------|
| camp_123    | Summer Campaign | ACTIVE | 5000   | 2025-01-15 10:00:00 |
| camp_456    | Winter Campaign | PAUSED | 3000   | 2025-01-15 10:00:00 |

New data from synchronization:
| campaign_id | name            | status | budget |
|-------------|-----------------|--------|--------|
| camp_123    | Summer Campaign | PAUSED | 5500   | ← status changed

Result WITH historization:
| campaign_id | name            | status | budget | _quanti_loaded_at   |
|-------------|-----------------|--------|--------|---------------------|
| camp_123    | Summer Campaign | ACTIVE | 5000   | 2025-01-15 10:00:00 | ← old version kept
| camp_456    | Winter Campaign | PAUSED | 3000   | 2025-01-15 10:00:00 |
| camp_123    | Summer Campaign | PAUSED | 5500   | 2025-01-20 14:00:00 | ← new version inserted
```

Avec l'historisation, le champ `_quanti_loaded_at` devient essentiel pour identifier la version la plus récente de chaque entité.

**Interroger une table historisée :**

```sql
-- Get current state (most recent version of each campaign)
SELECT *
FROM campaigns
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY campaign_id
  ORDER BY _quanti_loaded_at DESC
) = 1
```

***

## Quand historiser

**✅ Historisez quand :**

* Des exigences de conformité ou d'audit imposent un historique complet
* L'analyse métier demande de suivre les changements d'attributs dans le temps
* La table de dimensions est petite (< 10 000 lignes) et change rarement
* Le volume de requêtes sur cette table est faible

**❌ Évitez l'historisation quand :**

* La table de dimensions est grande (> 100 000 lignes) ou change souvent
* Le volume de requêtes sur cette table est élevé
* Seul l'état courant compte pour les besoins métier
* Les coûts de stockage et de requêtes sont un sujet de préoccupation
* Il n'existe aucun besoin précis de suivi historique

***

## Comment configurer l'historisation

En mode UPSERT, l'historisation se pilote par la **configuration de la clé primaire** pendant la configuration du connecteur (étape Mapping). En choisissant les champs qui forment l'identifiant unique de votre table, vous décidez quels changements créent de nouvelles lignes d'historique et lesquels mettent à jour les lignes existantes.

#### Le principe de la clé primaire

Quand vous configurez le mapping de votre table, vous sélectionnez les champs qui font partie de la **clé primaire** en cochant leur case à l'étape Mapping. Ce choix détermine directement le comportement d'historisation.

**Notion clé :**

* Champs **cochés comme clé primaire** → les changements sur ces champs créent de **nouvelles lignes** (historisation)
* Champs **non cochés** → les changements sur ces champs **mettent à jour les lignes existantes** (pas d'historisation)

**Qu'est-ce qu'une clé primaire ?** La clé primaire est la combinaison de champs qui identifie de façon unique chaque ligne de votre table. Par exemple, pour une table de campagnes, `campaign_id` identifie chaque campagne de façon unique. Si vous voulez suivre l'évolution de cette campagne dans le temps, vous pouvez ajouter d'autres champs à la clé primaire (comme `date` ou `status`), ce qui créera une nouvelle ligne pour chaque combinaison distincte.

#### Exemple 1 : configuration standard (pas d'historisation)

**Scénario :** ne garder que l'état courant de chaque campagne

**Configuration du mapping :**

```
Table: campaigns

Field Name      | Type    | Primary Key
----------------|---------|-------------
campaign_id     | STRING  | ☑ (checked)
name            | STRING  | ☐
status          | STRING  | ☐
budget          | NUMERIC | ☐
```

**Clé primaire sélectionnée :** `campaign_id` uniquement

**Comportement :**

```
Initial data:
| campaign_id | name            | status | budget |
|-------------|-----------------|--------|--------|
| camp_123    | Summer Campaign | ACTIVE | 5000   |

Sync with status change:
| campaign_id | name            | status | budget |
|-------------|-----------------|--------|--------|
| camp_123    | Summer Campaign | PAUSED | 5000   |

Result (Primary Key matches → row is UPDATED):
| campaign_id | name            | status | budget |
|-------------|-----------------|--------|--------|
| camp_123    | Summer Campaign | PAUSED | 5000   | ← updated in place
```

**Résultat :** seul l'état courant est conservé. Aucun historique du changement de statut.

***

#### Exemple 2 : suivre les changements dans le temps avec la date

**Scénario :** créer un instantané quotidien pour suivre l'évolution des attributs des campagnes

**Configuration du mapping :**

```
Table: campaigns

Field Name      | Type    | Primary Key
----------------|---------|-------------
campaign_id     | STRING  | ☑ (checked)
date            | DATE    | ☑ (checked)  ← Added to Primary Key
name            | STRING  | ☐
status          | STRING  | ☐
budget          | NUMERIC | ☐
```

**Clé primaire sélectionnée :** `campaign_id` + `date`

**Comportement :**

```
Initial data (2025-01-15):
| campaign_id | date       | name            | status | budget |
|-------------|------------|-----------------|--------|--------|
| camp_123    | 2025-01-15 | Summer Campaign | ACTIVE | 5000   |

Sync with status change (2025-01-20):
| campaign_id | date       | name            | status | budget |
|-------------|------------|-----------------|--------|--------|
| camp_123    | 2025-01-20 | Summer Campaign | PAUSED | 5000   |

Result (Primary Key different → new row INSERTED):
| campaign_id | date       | name            | status | budget |
|-------------|------------|-----------------|--------|--------|
| camp_123    | 2025-01-15 | Summer Campaign | ACTIVE | 5000   | ← kept
| camp_123    | 2025-01-20 | Summer Campaign | PAUSED | 5000   | ← new row
```

**Résultat :** l'historique complet est conservé. Vous pouvez voir le statut de la campagne à n'importe quelle date.

***

#### Exemple 3 : suivre uniquement les changements de statut

**Scénario :** créer une nouvelle ligne seulement quand le statut change, et mettre à jour les autres champs en place

**Configuration du mapping :**

```
Table: campaigns

Field Name      | Type    | Primary Key
----------------|---------|-------------
campaign_id     | STRING  | ☑ (checked)
status          | STRING  | ☑ (checked)  ← Include field to track changes
name            | STRING  | ☐
budget          | NUMERIC | ☐
```

**Clé primaire sélectionnée :** `campaign_id` + `status`

**Comportement :**

```
Initial data:
| campaign_id | status | name            | budget |
|-------------|--------|-----------------|--------|
| camp_123    | ACTIVE | Summer Campaign | 5000   |

Sync 1 - Budget change only:
| campaign_id | status | name            | budget |
|-------------|--------|-----------------|--------|
| camp_123    | ACTIVE | Summer Campaign | 5500   |

Result (Primary Key matches → row UPDATED):
| campaign_id | status | name            | budget |
|-------------|--------|-----------------|--------|
| camp_123    | ACTIVE | Summer Campaign | 5500   | ← updated

Sync 2 - Status change:
| campaign_id | status | name            | budget |
|-------------|--------|-----------------|--------|
| camp_123    | PAUSED | Summer Campaign | 5500   |

Result (Primary Key different → new row INSERTED):
| campaign_id | status | name            | budget |
|-------------|--------|-----------------|--------|
| camp_123    | ACTIVE | Summer Campaign | 5500   | ← kept
| camp_123    | PAUSED | Summer Campaign | 5500   | ← new row
```

**Résultat :**

* Changements de statut → nouvelles lignes (suivis dans le temps)
* Changements de nom ou de budget → mise à jour de la ligne existante (non suivis)

{% hint style="danger" %}
#### ⚠️ Point critique : impact sur les performances des tables de dimensions

Les tables de dimensions ne sont généralement PAS partitionnées (contrairement aux tables de faits). Les tables de dimensions historisées imposent donc de parcourir TOUTE la table pour trouver la dernière version de chaque entité, ce qui entraîne de fortes hausses du coût des requêtes et du stockage, et des performances dégradées.

Exemples de conséquences :

* Croissance de la taille de la table : 10 000 lignes → 500 000 lignes (50 changements/campagne/an)
* Lignes parcourues par les requêtes : 10 000 lignes → 500 000 lignes (50 fois plus cher)
* Exemple de coût mensuel : \~5 $ → \~250 $ (multiplié par 50)

Pourquoi cela ne touche pas les tables de faits :

* Les tables de faits sont partitionnées par date (`_quanti_date`) et les requêtes incluent généralement des filtres de date, si bien que l'élagage des partitions (partition pruning) réduit les données parcourues.
{% endhint %}

***

{% hint style="success" %}
## Avantages

* ✅ Aucune perte de données : les lignes existantes absentes des nouvelles données sont conservées
* ✅ Gère bien les mises à jour : les changements sur les entités existantes sont répercutés immédiatement, sans doublons
* ✅ Prend en charge l'historisation : peut suivre les changements d'attributs dans le temps (en tenant compte des performances)
* ✅ Souple et robuste : fonctionne pour les tables de faits comme pour les tables de dimensions ; résiste à des données sources partielles
* ✅ Optimisé par comparaison de hash : ignore entièrement les lignes inchangées (comparaison de \_quanti\_hash)
{% endhint %}

***

{% hint style="warning" %}
## Inconvénients

* ❌ Coûts de traitement modérés : les opérations `MERGE` demandent une correspondance sur la clé primaire et un parcours des données
* ❌ Croissance de la table avec l'historisation : les coûts de stockage augmentent à chaque changement
* ❌ Requêtes complexes avec l'historisation : il faut filtrer la dernière version à l'aide de `_quanti_loaded_at`
* ❌ Dépendance à la clé primaire : demande une définition exacte de la clé primaire (`_quanti_id`)
* ❌ Ne peut pas retirer les entités supprimées : les enregistrements orphelins restent, sauf nettoyage manuel
{% endhint %}

***

## Cas d'usage

Idéal pour :

* Les tables de dimensions (campagnes, groupes d'annonces, produits, clients) : répercuter les mises à jour tout en préservant l'intégrité référentielle (évitez l'historisation sur les grandes tables de dimensions qui changent souvent)
* Les données de référence (master data) et les tables de référence (hiérarchies de comptes, structures d'organisation)
* Les tables de faits où des mises à jour sont attendues (statut de commande, suivi des conversions) : le partitionnement atténue l'impact de l'historisation
* Les tables soumises à des exigences de conformité ou de piste d'audit (autorisations des utilisateurs, changements de configuration)
* Les scénarios mixtes (nouveautés + mises à jour + lignes inchangées), par exemple les catalogues de produits

Inadapté pour :

* Les purs flux d'événements ou les journaux (les événements doivent être en INSERT seul)
* Les tables qui demandent une suppression explicite d'entités (utilisez le mode REPLACE)
* Les grandes tables de dimensions qui changent très souvent, avec historisation (envisagez REPLACE ou des instantanés)

***

***

## Avec ou sans historisation

<table><thead><tr><th width="169.67578125">Aspect</th><th align="right">Avec historisation</th><th align="right">Sans historisation</th></tr></thead><tbody><tr><td>Comportement à la mise à jour</td><td align="right">Nouvelle ligne insérée</td><td align="right">Ligne existante mise à jour en place</td></tr><tr><td>Suivi historique</td><td align="right">✅ Historique complet conservé</td><td align="right">❌ État courant uniquement</td></tr><tr><td>Croissance de la table</td><td align="right">📈 Grossit à chaque changement</td><td align="right">📊 Stable (une ligne par entité)</td></tr><tr><td>Complexité des requêtes</td><td align="right">⚠️ Il faut filtrer la dernière version</td><td align="right">✅ Accès direct à l'état courant</td></tr><tr><td>Coût de stockage</td><td align="right">❌ Plus élevé (plusieurs versions)</td><td align="right">✅ Plus faible (une seule version)</td></tr><tr><td>Coût des requêtes (tables de dimensions)</td><td align="right">❌❌ TRÈS ÉLEVÉ (parcours complets de la table)</td><td align="right">✅ Faible</td></tr><tr><td>Capacité d'audit</td><td align="right">✅ Piste d'audit complète</td><td align="right">❌ Aucune piste d'audit</td></tr><tr><td>Analyse temporelle</td><td align="right">✅ Requêtes « état à l'instant X »</td><td align="right">❌ Impossible</td></tr><tr><td>Impact sur les performances</td><td align="right">❌❌ Sévère sur les dimensions</td><td align="right">✅ Minimal</td></tr><tr><td>Cas d'usage</td><td align="right">Petites tables, conformité, requêtes rares</td><td align="right">La plupart des tables de dimensions</td></tr></tbody></table>

***
