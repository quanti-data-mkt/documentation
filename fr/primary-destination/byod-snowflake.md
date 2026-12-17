---
description: >-
  Créez un projet QUANTI: qui charge vos données dans votre propre compte
  Snowflake.
---

# Snowflake

**BYOD Snowflake** (Bring Your Own Data Warehouse) : QUANTI: charge vos données dans votre propre compte Snowflake. Vous gardez vos données, votre data warehouse et votre facture.

Le principe est le même que pour un projet BigQuery qui vous appartient : vous fournissez l'endroit où les données arrivent, QUANTI: fournit son identité, vous donnez accès à cette identité.

| | BigQuery (votre projet) | Snowflake |
|---|---|---|
| Vous fournissez | un projet GCP | une base de données et un warehouse |
| Identité de QUANTI: | un compte de service créé par QUANTI: | un utilisateur que vous créez avec le script fourni par QUANTI: |
| Accès que vous accordez | BigQuery Data Editor, BigQuery Job User | `USAGE` sur le warehouse, `USAGE` et `CREATE SCHEMA` sur la base de données |
| QUANTI: crée | un dataset par source de données | un schéma par source de données |

Il vous faut :

* un **warehouse** et une **base de données** Snowflake qui existent déjà : QUANTI: ne les crée pas, vous saisissez leurs noms dans le formulaire ;
* le rôle **ACCOUNTADMIN**, pour l'étape 2 uniquement.

## Étape 1. Dans QUANTI:, créez le projet

1. Démarrez un nouveau projet, nommez-le, sélectionnez **Snowflake**, cliquez sur **Next**.
2. Remplissez le formulaire :

| Champ | Ce qu'il faut saisir |
|---|---|
| **Host** | L'hôte de votre compte, par exemple `myorg-myaccount.snowflakecomputing.com`. |
| **Database** | La base de données dans laquelle QUANTI: écrit. |
| **Warehouse** | Le warehouse sur lequel QUANTI: exécute ses chargements. |

3. Vérifiez le récapitulatif, puis cliquez sur **Create your project**.

QUANTI: génère une paire de clés pour ce projet. La clé privée reste dans QUANTI:, elle n'est jamais affichée. Vous ne manipulez que la clé publique, qui ne permet pas de se connecter.

## Étape 2. Exécutez le script d'installation dans Snowflake

Quand vous ouvrez le projet, une fenêtre affiche un **script d'installation** complet : votre base de données, votre warehouse, l'utilisateur et le rôle de votre projet, ainsi que sa clé publique y figurent déjà. Il n'y a rien à modifier.

1. Cliquez sur **Copy the script**.
2. Ouvrez une feuille de calcul (worksheet) dans Snowsight et collez-y le script.
3. Exécutez-le tel quel, avec le rôle **ACCOUNTADMIN**.

Le script crée uniquement l'utilisateur de QUANTI: et ses deux rôles, l'un qui charge et l'autre qui ne fait que lire, et leur donne accès à la base de données et au warehouse du formulaire. Voici à quoi il ressemble, pour un projet `P2F89CC8E` avec la base de données `SHOP` et le warehouse `LOAD_WH` :

```sql
-- Run as ACCOUNTADMIN.
SET warehouse_name = 'LOAD_WH';
SET database_name  = 'SHOP';
SET role_name      = 'QUANTI_P2F89CC8E_ROLE';
SET user_name      = 'QUANTI_P2F89CC8E_USER';

USE ROLE ACCOUNTADMIN;

CREATE ROLE IF NOT EXISTS identifier($role_name);
GRANT ROLE identifier($role_name) TO ROLE SYSADMIN;

CREATE USER IF NOT EXISTS identifier($user_name)
  TYPE = SERVICE
  DEFAULT_ROLE = $role_name
  DEFAULT_WAREHOUSE = $warehouse_name
  DEFAULT_SECONDARY_ROLES = ()
  RSA_PUBLIC_KEY = 'MIIBIjANBgkqh...';
GRANT ROLE identifier($role_name) TO USER identifier($user_name);

GRANT USAGE ON WAREHOUSE identifier($warehouse_name) TO ROLE identifier($role_name);
GRANT USAGE, CREATE SCHEMA ON DATABASE identifier($database_name) TO ROLE identifier($role_name);

-- Read-only role for the QUANTI: MCP server (used by your AI assistant): it only reads the schemas QUANTI: creates.
SET reader_role_name = 'QUANTI_P2F89CC8E_READER';
CREATE ROLE IF NOT EXISTS identifier($reader_role_name);
GRANT ROLE identifier($reader_role_name) TO USER identifier($user_name);
GRANT USAGE ON WAREHOUSE identifier($warehouse_name) TO ROLE identifier($reader_role_name);
GRANT USAGE ON DATABASE identifier($database_name) TO ROLE identifier($reader_role_name);

-- Webhooks only: a nightly serverless task computes the visits. Uncomment if you use webhooks.
-- GRANT EXECUTE MANAGED TASK, EXECUTE TASK ON ACCOUNT TO ROLE identifier($role_name);

-- To cut QUANTI:'s access at any time:
-- ALTER USER identifier($user_name) SET DISABLED = TRUE;
```

{% hint style="warning" %}
Chaque projet a son **propre** utilisateur et ses propres rôles. Ne les remplacez pas par un utilisateur que vous avez déjà : QUANTI: se connecterait avec tous les rôles de cet utilisateur.
{% endhint %}

## Étape 3. Vérifiez l'accès

De retour dans QUANTI:, cliquez sur **Check**. QUANTI: se connecte avec sa clé et vérifie, sans démarrer votre warehouse :

| Vérification | Ce que cela signifie | En cas d'échec |
|---|---|---|
| **Sign in with QUANTI:'s key** | QUANTI: se connecte avec la clé du script d'installation. | Le script n'a pas été exécuté, ou l'a été sur un autre compte. Exécutez-le de nouveau, en tant qu'ACCOUNTADMIN. |
| **Role QUANTI_…_ROLE** | L'utilisateur de QUANTI: travaille uniquement avec ce rôle, celui que le script crée. | Le rôle n'est pas accordé à l'utilisateur. Exécutez de nouveau la ligne `GRANT ROLE … TO USER`. |
| **USAGE on the user's default warehouse** | Les chargements tournent sur ce warehouse. | Le warehouse du formulaire n'existe pas, ou le script a échoué sur ce warehouse. Vérifiez son nom dans Snowsight, sous **Compute » Warehouses**. |
| **USAGE, CREATE SCHEMA on database …** | QUANTI: crée un schéma par source dans cette base de données, jamais ailleurs. | Le nom de la base de données diffère de celui du formulaire, ou l'attribution des privilèges a échoué. |
| **QUANTI:'s user has no admin role** | Pour votre sécurité, QUANTI: refuse un utilisateur qui peut prendre un rôle d'administration. | L'utilisateur détient ACCOUNTADMIN, SECURITYADMIN, SYSADMIN, USERADMIN ou ORGADMIN. Révoquez ce rôle : QUANTI: n'en a pas besoin. |

Quand toutes les vérifications réussissent, la fenêtre se ferme : ajoutez votre première source de données.

{% hint style="info" %}
Ce que chaque ligne du script accorde, comment ouvrir vos propres tables à QUANTI:, comment couper l'accès, et ce que cela coûte : [Snowflake : sécurité et coûts](byod-snowflake-security.md).
{% endhint %}

## Webhooks : visites

Sur Snowflake, une tâche serverless de votre compte regroupe les hits en **visites** une fois par nuit, à **02:30 UTC**, pour la journée UTC précédente. Les visites d'aujourd'hui apparaissent demain après 02:30 UTC, soit jusqu'à environ 26 heures après le hit. Sur BigQuery, les visites sont mises à jour toutes les 15 minutes. La tâche tourne sur le calcul serverless de Snowflake, pas sur votre warehouse.

Elle a besoin d'un privilège supplémentaire, une fois par projet. L'onglet **Install code** de votre webhook affiche la commande, avec votre rôle déjà renseigné :

```sql
GRANT EXECUTE MANAGED TASK, EXECUTE TASK ON ACCOUNT TO ROLE QUANTI_P2F89CC8E_ROLE;
```

Exécutez-la en tant qu'ACCOUNTADMIN. Sans elle, les hits sont toujours collectés, mais aucune visite n'est calculée. Vous pouvez aussi décommenter cette ligne dans le script d'installation avant de l'exécuter.

***

## Référence des champs

### host : l'hôte de votre compte Snowflake

Le nom d'hôte du compte Snowflake auquel QUANTI: se connecte, par exemple `myorg-myaccount.snowflakecomputing.com`.

**Où le trouver**

Dans Snowsight, ouvrez le sélecteur de compte, puis sélectionnez **View account details**. Dans la boîte de dialogue **Account Details**, copiez le champ **Account/Server URL**, par exemple `myorg-myaccount.snowflakecomputing.com`. Voir [Account identifiers](https://docs.snowflake.com/en/user-guide/admin-account-identifier).

**Pourquoi c'est important**

Saisir uniquement le nom du compte, ou une autre adresse. QUANTI: n'accepte que les hôtes qui se terminent par `.snowflakecomputing.com`, y compris ceux de PrivateLink, et se connecte toujours sur le port 443.

### database : la base de données dans laquelle QUANTI: écrit

Votre base de données Snowflake, dans laquelle QUANTI: crée un schéma par source de données, puis ses tables.

**Où la trouver**

QUANTI: ne crée pas la base de données : elle doit exister avant que vous ne créiez le projet.

* **Base de données existante** : dans Snowsight, **Catalog » Explorer** liste vos bases de données. Copiez son nom.
* **Nouvelle base de données** : exécutez ceci en tant qu'`ACCOUNTADMIN`, ou avec un rôle autorisé à créer des bases de données, puis saisissez `QUANTI_DB` dans le formulaire. Ne mettez pas le nom entre guillemets doubles.

```sql
CREATE DATABASE QUANTI_DB;
```

Le script d'installation accorde au rôle de QUANTI: `USAGE` et `CREATE SCHEMA` sur cette base.

**Erreur classique**

Une base de données créée avec un nom en minuscules entre guillemets, comme `"quanti_db"`. QUANTI: convertit le nom en majuscules et cherche `QUANTI_DB`, qui n'existe pas : la vérification échoue. Utilisez une base de données créée sans guillemets doubles.

### warehouse : le warehouse sur lequel QUANTI: exécute ses chargements

Le warehouse sur lequel QUANTI: exécute ses chargements. L'utilisateur de QUANTI: l'a comme warehouse par défaut.

**Où le trouver**

Dans Snowsight, **Compute » Warehouses** liste vos warehouses : copiez le nom affiché dans la liste. Il doit déjà exister : QUANTI: ne le crée pas. Vous pouvez en créer un depuis la même page.

**Pourquoi c'est important**

Un warehouse suspendu avec la reprise automatique désactivée : les chargements échouent avec `No active warehouse`. Activez `AUTO_RESUME`, ou accordez au rôle de QUANTI: le privilège `OPERATE` sur ce warehouse.

***

## Dépannage

| Message | Que faire |
|---|---|
| `Enter your Snowflake host, for example myorg-myaccount.snowflakecomputing.com` | L'hôte ne se termine pas par `.snowflakecomputing.com`. |
| `Snowflake access is not complete` | L'une des vérifications a échoué : voir [Étape 3](#étape-3-vérifiez-laccès). |
| `Can't load the setup script` | Rechargez la page. Si le problème persiste, contactez le support. |
| Les chargements échouent avec `No active warehouse` | Le warehouse est suspendu avec la reprise automatique désactivée : activez `AUTO_RESUME`, ou accordez au rôle de QUANTI: le privilège `OPERATE` sur ce warehouse. |
