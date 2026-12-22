---
description: 'Connectez PostgreSQL à QUANTI: en suivant notre guide de configuration'
---

# PostgreSQL

{% hint style="info" %}
Le connecteur PostgreSQL est actuellement en **bêta**. Contactez votre CSM pour l'activer sur votre projet.
{% endhint %}

## Prérequis

Avant de configurer le connecteur PostgreSQL, vérifiez que vous disposez des éléments suivants :

* Une **base de données PostgreSQL** accessible depuis Internet (l'hôte doit être joignable)
* Des **identifiants de connexion** : hôte, port, nom de la base de données, nom d'utilisateur et mot de passe
* Un **utilisateur de base de données disposant du privilège SELECT** sur les tables que vous souhaitez synchroniser
* Si votre base de données se trouve derrière un pare-feu, autorisez les adresses IP de QUANTI: (contactez votre CSM pour en obtenir la liste)

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez votre connexion PostgreSQL**

Saisissez les identifiants de votre base de données pour permettre à QUANTI: de se connecter à votre serveur PostgreSQL :

* **Host** : le nom d'hôte ou l'adresse IP de votre serveur PostgreSQL (par exemple `db.yourdomain.com`)
* **Port** : le port du serveur (par défaut : `5432`)
* **Database** : le nom de la base de données à laquelle se connecter
* **Username** : votre nom d'utilisateur PostgreSQL
* **Password** : votre mot de passe PostgreSQL
* **SSL Mode** (facultatif) : activez SSL pour chiffrer les connexions (recommandé pour les bases de données exposées sur l'Internet public)

Cliquez sur **Next**
{% endstep %}

{% step %}
**Informations du connecteur**

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'identifiant du dataset BigQuery dans lequel les tables seront créées (le dataset est créé automatiquement s'il n'existe pas)

Cliquez sur **Next**
{% endstep %}

{% step %}
**Sélection de la table**

Sélectionnez la table PostgreSQL à synchroniser vers BigQuery :

* **Schema** : le schéma PostgreSQL qui contient votre table (par défaut : `public`)
* **Table** : le nom de la table à synchroniser

{% hint style="info" %}
Chaque instance de connecteur synchronise une seule table. Pour synchroniser plusieurs tables, créez un connecteur par table.
{% endhint %}

Cliquez sur **Next**
{% endstep %}

{% step %}
**Comportement de synchronisation**

Choisissez la méthode d'insertion des données adaptée à votre cas d'usage :

* **Table Type** : sélectionnez le type de votre table :
  * **Fact table** : une table de faits, qui contient des métriques et des données datées (par exemple des événements, des transactions, des commandes)
  * **Dimension table** : une table de dimensions, composée exclusivement d'attributs descriptifs (par exemple des produits, des clients, des catégories)
* **Sync Method** : choisissez votre méthode d'insertion, [en savoir plus](https://docs.quanti.io/key-concepts/data-insertion-strategies)
  * [**INSERT**](https://docs.quanti.io/key-concepts/data-insertion-strategies/insert-mode) : ajoute les nouvelles lignes sans vérifier les doublons (recommandé pour les séries temporelles en ajout seul)
  * [**REPLACE**](https://docs.quanti.io/key-concepts/data-insertion-strategies/replace-mode-delete-and-insert) : supprime les lignes dans le périmètre de la table et recharge des données à jour
  * [**UPSERT**](https://docs.quanti.io/key-concepts/data-insertion-strategies/upsert-mode-update-and-insert) : met à jour les lignes existantes ou en insère de nouvelles d'après une clé primaire, sans supprimer aucune ligne

{% hint style="info" %}
Si vous avez du mal à déterminer la configuration la plus adaptée à votre cas, [consultez notre guide](https://docs.quanti.io/key-concepts/data-insertion-strategies/insertion-method-selection-guide).
{% endhint %}

Cliquez sur **Next**
{% endstep %}

{% step %}
**Configuration du mapping**

**Table Configuration**

* **Destination table name** : définissez le nom de votre table BigQuery (minuscules, tirets bas uniquement)

**Field Mapping**

Pour chaque colonne détectée dans votre table PostgreSQL :

* **Destination field name** : définissez le nom de la colonne dans BigQuery (minuscules, tirets bas recommandés)
* **Data type** : choisissez le type approprié :
  * `STRING` : valeurs texte, données alphanumériques
  * `INTEGER` : nombres entiers (par exemple 42, -10, 0)
  * `FLOAT` : nombres décimaux (par exemple 3.14, -0.5)
  * `BOOLEAN` : valeurs vrai/faux
  * `DATE` : date seule (format : YYYY-MM-DD)
  * `TIMESTAMP` : date et heure avec fuseau horaire
  * `DATETIME` : date et heure sans fuseau horaire

{% hint style="info" %}
Types propres à PostgreSQL : `NUMERIC`/`DECIMAL` → `FLOAT`, `JSONB`/`JSON` → `STRING`, `UUID` → `STRING`.
{% endhint %}

**Date Column** (obligatoire pour les tables de faits)

* Sélectionnez le champ de date utilisé pour le partitionnement de la table
* Obligatoire lorsque **Fact table** a été sélectionné
* Sert à optimiser les performances des requêtes et l'organisation des données
* Doit être un champ `DATE`, `TIMESTAMP` ou `DATETIME` valide

**Historize Changes**

* **Obligatoire** si UPSERT a été sélectionné à l'étape précédente
* **Facultatif** pour les méthodes INSERT et REPLACE
* **Champs sélectionnés** : les valeurs précédentes sont conservées (historique complet)
* **Champs désélectionnés** : les valeurs sont écrasées sans conserver d'historique

Cliquez sur **Next**
{% endstep %}

{% step %}
**Terminez la configuration**

* Enregistrez vos paramètres de synchronisation
* Vous pouvez maintenant activer la synchronisation automatique ou lancer une première synchronisation manuellement
{% endstep %}
{% endstepper %}

## Notes

* **Une table par connecteur** : chaque instance de connecteur synchronise une seule table PostgreSQL. Créez plusieurs connecteurs pour synchroniser plusieurs tables de la même base de données.
* **Accès en lecture seule** : l'utilisateur de base de données n'a besoin que de l'accès `SELECT`. Aucune autorisation d'écriture n'est requise côté PostgreSQL.
* **Accès réseau** : votre serveur PostgreSQL doit être joignable depuis l'infrastructure de QUANTI:. Contactez votre CSM pour obtenir les adresses IP à autoriser si nécessaire.
* **SSL** : l'activation de SSL est recommandée pour les bases de données accessibles sur l'Internet public.

## Dépannage

<details>

<summary>Connexion refusée (Connection refused)</summary>

* Vérifiez que le nom d'hôte ou l'adresse IP est correct
* Vérifiez que le port configuré est ouvert et n'est pas bloqué par un pare-feu
* Assurez-vous que PostgreSQL accepte les connexions externes (`listen_addresses` dans `postgresql.conf`)
* Confirmez que votre nom d'utilisateur et votre mot de passe sont valides

</details>

<details>

<summary>Autorisation refusée sur la table (Permission denied on table)</summary>

* Assurez-vous que l'utilisateur de base de données dispose du privilège `SELECT` sur la table cible
* Exécutez les commandes suivantes sur votre instance PostgreSQL :

```sql
GRANT CONNECT ON DATABASE your_db TO your_user;
GRANT USAGE ON SCHEMA public TO your_user;
GRANT SELECT ON TABLE your_table TO your_user;
```

</details>

<details>

<summary>Problèmes de correspondance des types de données</summary>

* Colonnes PostgreSQL `NUMERIC` / `DECIMAL` → utilisez `FLOAT` dans le mapping
* Colonnes PostgreSQL `JSONB` / `JSON` → utilisez `STRING` dans le mapping
* Vérifiez la présence de valeurs `NULL` dans les colonnes définies avec des types non nullables

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://docs.quanti.io

</details>
