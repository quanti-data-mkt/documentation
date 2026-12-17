# Clé primaire

La **clé primaire (Primary Key, PK)** est l'ensemble des champs qui identifient **de manière unique** une ligne de votre table.

**Exemples concrets :**

**Table de métriques quotidiennes** (table de faits)

```
Primary Key: (date, campaign_id, ad_id)
```

| date       | campaign\_id | ad\_id  | impressions | clicks |
| ---------- | ------------ | ------- | ----------- | ------ |
| 2025-01-15 | camp\_123    | ad\_456 | 1000        | 50     |
| 2025-01-15 | camp\_123    | ad\_789 | 800         | 30     |

Chaque combinaison (date + campaign\_id + ad\_id) identifie une ligne unique.

**Table des attributs de campagne** (table de dimensions)

```
Primary Key: (campaign_id)
```

| campaign\_id | name            | status | budget |
| ------------ | --------------- | ------ | ------ |
| camp\_123    | Summer Campaign | ACTIVE | 5000   |
| camp\_456    | Winter Campaign | PAUSED | 3000   |

Chaque campaign\_id identifie une campagne unique.

{% hint style="info" %}
Pourquoi est-ce important ?

Le concept de clé primaire vous permet de définir quels attributs de la table rendent chaque ligne unique. C'est essentiel pour :

* **Déterminer le comportement de la méthode UPSERT** : faut-il mettre à jour une ligne existante ou insérer une nouvelle ligne ?
* **Éviter les doublons** dans vos tables
* **Garantir l'unicité de chaque ligne et l'intégrité des données**, deux concepts essentiels en gestion des données
{% endhint %}
