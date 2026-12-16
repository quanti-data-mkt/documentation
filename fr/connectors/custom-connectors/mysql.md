---
description: 'Connectez MySQL à QUANTI: en suivant notre guide de configuration.'
---

# MySQL

## Prérequis

Avant de configurer le connecteur MySQL, assurez-vous de disposer des éléments suivants :

* Une **base de données MySQL** accessible depuis Internet (l'hôte doit être joignable)
* Des **identifiants de connexion** : hôte, port, nom de la base de données, nom d'utilisateur et mot de passe
* Un **utilisateur de base de données disposant du privilège SELECT** sur les tables que vous souhaitez synchroniser
* Si votre base de données est derrière un pare-feu, autorisez les connexions entrantes depuis l'adresse IP de QUANTI: **`51.158.117.103`**

## Instructions de configuration

{% stepper %}
{% step %}
**Connexion à la base de données**

Saisissez vos identifiants MySQL pour permettre à QUANTI: de se connecter à votre serveur :

* **Host** : le nom d'hôte ou l'adresse IP de votre serveur MySQL (par exemple `db.yourdomain.com` ou `127.0.0.1`)
* **Port** : le port du serveur (par défaut : `3306`)
* **User** : votre nom d'utilisateur MySQL (par exemple `quanti_readonly`)
* **Password** : votre mot de passe MySQL
* **Database** : le nom de la base de données à laquelle se connecter
* **SSL Mode** : choisissez le niveau de sécurité SSL de la connexion :
  * `required` : connexion chiffrée, sans vérification du certificat (valeur par défaut recommandée)
  * `verify-ca` : connexion chiffrée, avec vérification de l'autorité de certification du serveur
  * `verify-identity` : connexion chiffrée, avec vérification du certificat et du nom d'hôte du serveur
  * `preferred` : chiffre la connexion si le serveur le prend en charge, sinon bascule sur une connexion non chiffrée
  * `disabled` : pas de SSL (environnements locaux ou de développement uniquement, déconseillé en production)

Cliquez sur **Save** pour créer le connecteur.
{% endstep %}

{% step %}
**Ajoutez les tables à synchroniser**

Une fois le connecteur créé, ouvrez l'onglet **Reports** et cliquez sur **Add table** pour configurer chaque table que vous souhaitez synchroniser :

* **Table** : sélectionnez la table MySQL à synchroniser (le connecteur affiche toutes les tables accessibles de la base de données connectée)
* **Destination table name** : définissez le nom de la table BigQuery (minuscules et underscores uniquement)
* **Table Type** : sélectionnez le type de votre table :
  * **Fact table** : une table contenant des métriques et des données datées (par exemple des événements, des transactions, des commandes)
  * **Dimension table** : une table composée exclusivement d'attributs descriptifs (par exemple des produits, des clients, des catégories)
* **Sync Method** : choisissez votre méthode d'insertion. [En savoir plus](https://docs.quanti.io/key-concepts/data-insertion-strategies)
  * [**INSERT**](https://docs.quanti.io/key-concepts/data-insertion-strategies/insert-mode) : ajoute les nouvelles lignes sans vérifier les doublons (recommandé pour les séries temporelles en ajout seul)
  * [**REPLACE**](https://docs.quanti.io/key-concepts/data-insertion-strategies/replace-mode-delete-and-insert) : supprime les lignes dans le périmètre de la table et recharge des données fraîches
  * [**UPSERT**](https://docs.quanti.io/key-concepts/data-insertion-strategies/upsert-mode-update-and-insert) : met à jour les lignes existantes ou en insère de nouvelles d'après une clé primaire, sans supprimer aucune ligne

{% hint style="info" %}
Vous pouvez ajouter autant de tables que nécessaire depuis la même base de données : chaque table est configurée indépendamment, avec sa propre méthode de synchronisation et son propre mapping.
{% endhint %}

{% hint style="info" %}
Si vous avez du mal à déterminer la configuration la plus adaptée à votre cas, [consultez notre guide](https://docs.quanti.io/key-concepts/data-insertion-strategies/insertion-method-selection-guide).
{% endhint %}
{% endstep %}

{% step %}
**Mapping des champs**

Pour chaque table, associez les colonnes MySQL aux champs BigQuery :

* **Destination field name** : définissez le nom de la colonne dans BigQuery (minuscules, underscores recommandés)
* **Data type** : choisissez le type approprié :
  * `STRING` : valeurs textuelles, données alphanumériques
  * `INTEGER` : nombres entiers (par exemple 42, -10, 0)
  * `FLOAT` : nombres décimaux (par exemple 3.14, -0.5)
  * `BOOLEAN` : valeurs vrai/faux
  * `DATE` : date seule (format : YYYY-MM-DD)
  * `TIMESTAMP` : date et heure stockées en UTC
  * `DATETIME` : date et heure sans fuseau horaire

{% hint style="info" %}
Correspondances de types propres à MySQL : `DECIMAL`/`NUMERIC` → `FLOAT`, `TINYINT(1)` → `BOOLEAN`, `JSON` → `STRING`, `ENUM`/`SET` → `STRING`, `BLOB`/`LONGTEXT` → `STRING`.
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

Cliquez sur **Save** pour appliquer la configuration de la table.
{% endstep %}

{% step %}
**Paramètres de synchronisation**

* **Sync frequency** : choisissez la fréquence à laquelle QUANTI: synchronise vos données (toutes les 3, 6 ou 12 heures, chaque jour, chaque semaine ou chaque mois)
* **Lookback window** : la fenêtre de rattrapage (lookback window), soit le nombre de jours à resynchroniser à chaque exécution pour capter les mises à jour tardives (par défaut : 3 jours)
* Vous pouvez aussi lancer une **récupération de l'historique** pour charger les données passées (jusqu'à 3, 6 ou 12 mois, ou une plage de dates personnalisée)

Cliquez sur **Save**, puis activez la synchronisation automatique ou lancez une première synchronisation manuellement.
{% endstep %}
{% endstepper %}

## Remarques

* **Plusieurs tables par connecteur** : un même connecteur MySQL peut synchroniser plusieurs tables de la même base de données. Ajoutez des tables depuis l'onglet **Reports** une fois le connecteur créé.
* **Accès en lecture seule** : l'utilisateur de base de données n'a besoin que de l'accès `SELECT`, aucune autorisation d'écriture n'est requise.
* **Accès réseau** : votre serveur MySQL doit être joignable depuis l'infrastructure de QUANTI:. Autorisez les connexions entrantes depuis l'adresse IP **`51.158.117.103`**.
* **SSL** : l'utilisation de `required` ou de `verify-ca` est fortement recommandée pour les bases de données accessibles depuis l'Internet public.
* **Synchronisation incrémentale** : si la table possède une colonne `TIMESTAMP` ou `DATETIME`, QUANTI: peut ne synchroniser que les lignes modifiées depuis la dernière exécution (incrémental). Sinon, un rechargement complet est effectué.

## Dépannage

<details>

<summary>Connexion refusée</summary>

* Vérifiez que le nom d'hôte ou l'adresse IP est correct
* Vérifiez que le port `3306` (ou votre port personnalisé) est ouvert et n'est pas bloqué par un pare-feu
* Assurez-vous que MySQL accepte les connexions externes (`bind-address = 0.0.0.0` dans `my.cnf`)
* Confirmez que votre nom d'utilisateur et votre mot de passe sont valides

</details>

<details>

<summary>Autorisation refusée sur la table</summary>

* Assurez-vous que l'utilisateur de base de données dispose du privilège `SELECT` sur la table cible
* Exécutez les commandes suivantes sur votre instance MySQL :

```sql
GRANT SELECT ON your_db.your_table TO 'your_user'@'%';
FLUSH PRIVILEGES;
```

* Pour donner accès à toutes les tables de la base de données :

```sql
GRANT SELECT ON your_db.* TO 'your_user'@'%';
FLUSH PRIVILEGES;
```

</details>

<details>

<summary>Erreur de connexion SSL</summary>

* Si le serveur n'a pas de certificat SSL valide, passez à `required` au lieu de `verify-ca` ou de `verify-identity`
* Si SSL n'est pas configuré sur le serveur, utilisez `preferred` ou `disabled` (développement uniquement)
* Vérifiez que la version du serveur MySQL prend en charge SSL (SSL est activé par défaut à partir de MySQL 5.7.11)

</details>

<details>

<summary>Problèmes de correspondance des types de données</summary>

* Colonnes MySQL `DECIMAL` / `NUMERIC` → utilisez `FLOAT` dans le mapping
* Colonnes MySQL `TINYINT(1)` → utilisez `BOOLEAN` dans le mapping
* Colonnes MySQL `JSON` → utilisez `STRING` dans le mapping
* Colonnes MySQL `ENUM` / `SET` → utilisez `STRING` dans le mapping
* Recherchez les valeurs `NULL` dans les colonnes définies avec des types non nullables

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse support@quanti.io ou consultez notre documentation sur https://docs.quanti.io

</details>
