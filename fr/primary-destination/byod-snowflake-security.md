---
description: >-
  Ce que le script d'installation Snowflake de QUANTI: accorde, comment
  partager vos propres tables, comment couper l'accès, et ce que cela coûte.
---

# Snowflake : sécurité et coûts

Mise en place du projet : [Snowflake](byod-snowflake.md).

## Ce que fait le script

Le script crée **qui** est QUANTI: dans votre compte (un utilisateur), et **ce que** QUANTI: peut y faire (deux rôles). Rien d'autre.

```
ACCOUNTADMIN ──creates──▶ QUANTI_<ID>_ROLE ◀──held by── QUANTI_<ID>_USER (public key)
                              │                                 │
                              ├─ USAGE                  → your warehouse  (run loads)
                              ├─ USAGE + CREATE SCHEMA  → your database   (1 schema per source)
                              └─ EXECUTE (MANAGED) TASK → account         (webhook visits, optional)
                                                                │
ACCOUNTADMIN ──creates──▶ QUANTI_<ID>_READER ◀──held by─────────┘
                              ├─ USAGE                  → your warehouse  (AI assistant queries)
                              ├─ USAGE                  → your database
                              └─ SELECT, granted by QUANTI: → only the schemas QUANTI: creates
```

1. **Les lignes `SET`** sont des variables de feuille de calcul (worksheet), utilisées uniquement pendant l'exécution du script. `identifier($x)` transforme une variable en nom d'objet.
2. **`USE ROLE ACCOUNTADMIN`** : le script en a besoin pour accorder les privilèges de la tâche des webhooks, que seul ACCOUNTADMIN peut accorder. QUANTI: ne l'utilise jamais.
3. **`CREATE ROLE`** : les privilèges de QUANTI: sont accordés à ce rôle, pas à l'utilisateur. Ce rôle porte tous les privilèges dont QUANTI: a besoin pour charger les données.
4. **`GRANT ROLE … TO ROLE SYSADMIN`** : SYSADMIN hérite du rôle de QUANTI:, jamais l'inverse. Dans Snowflake, un objet appartient au rôle qui l'a créé, et même SYSADMIN ne peut pas le voir autrement. Avec cette attribution, vos administrateurs voient et gèrent tous les schémas et toutes les tables que QUANTI: crée. QUANTI: n'y gagne rien.
5. **`CREATE USER … TYPE = SERVICE`** : l'identité avec laquelle QUANTI: se connecte. Un utilisateur de service ne peut pas se connecter avec un mot de passe : seule la clé fonctionne.
   * `DEFAULT_ROLE` : le rôle utilisé quand QUANTI: se connecte.
   * `DEFAULT_WAREHOUSE` : le warehouse sur lequel QUANTI: exécute ses chargements.
   * `DEFAULT_SECONDARY_ROLES = ()` : aucun rôle secondaire n'est actif par défaut, si bien qu'une session QUANTI: ne cumule pas les privilèges de tous les rôles de l'utilisateur.
   * `RSA_PUBLIC_KEY` : la signature de QUANTI: est vérifiée par Snowflake avec cette clé.
6. **`GRANT ROLE … TO USER`** : sans cette ligne, l'utilisateur se connecte sans aucun privilège.
7. **`USAGE` sur le warehouse** : y exécuter des requêtes. QUANTI: ne peut ni le redimensionner ni le modifier.
8. **`USAGE`, `CREATE SCHEMA` sur la base de données** : entrer dans la base et créer un schéma par source de données. QUANTI: est propriétaire de ce qu'il crée et ne touche jamais à vos autres schémas.
9. **`EXECUTE MANAGED TASK`, `EXECUTE TASK`** : webhooks uniquement, voir [Webhooks : visites](byod-snowflake.md#webhooks-visits).
10. **Le rôle en lecture seule `QUANTI_<ID>_READER`** : le serveur MCP QUANTI:, utilisé par votre propre assistant IA, interroge vos données avec ce rôle, jamais avec le rôle de chargement. Le script ne lui donne aucun droit de lecture : chaque fois que QUANTI: crée un schéma, il accorde à ce rôle `SELECT` sur les tables et les vues de ce schéma, et rien d'autre. L'assistant ne peut donc pas écrire, et ne peut pas lire vos propres schémas, sauf si vous les lui ouvrez vous-même (voir **Les tables que vous avez créées vous-même**).
11. **`WITH MANAGED ACCESS`** : QUANTI: crée ses schémas dans ce mode. Seul le propriétaire du schéma, le rôle de chargement de QUANTI:, ou un rôle doté du privilège `MANAGE GRANTS` peut donner accès à ses tables. C'est ce qui permet à QUANTI: de les ouvrir au rôle en lecture seule sans aucun privilège à l'échelle du compte.

## Les tables que vous avez créées vous-même

QUANTI: voit les schémas et les tables qu'il crée : ils appartiennent à son rôle. Une table que vous avez créée vous-même, dans `PUBLIC` ou dans tout autre schéma, appartient à **votre** rôle, et QUANTI: ne peut pas la voir. Donnez un accès en lecture au rôle qui en a besoin :

| Pour… | Accordez à |
|---|---|
| envoyer la table vers une destination avec un **connecteur reverse** | `QUANTI_<ID>_ROLE`, le rôle de chargement |
| la déclarer dans une **vue sémantique**, pour que votre assistant IA puisse l'interroger | `QUANTI_<ID>_READER`, le rôle en lecture seule |

Votre assistant IA ne lit qu'avec `QUANTI_<ID>_READER` : une table accordée à `QUANTI_<ID>_ROLE` seul lui reste invisible. Pour les deux usages, accordez l'accès aux deux rôles.

Donnez un accès en lecture, rien de plus : `USAGE` sur le schéma, `SELECT` sur la table. Exécutez ces lignes en tant qu'ACCOUNTADMIN, ou avec le rôle propriétaire de la table. Pour le connecteur reverse :

```sql
GRANT USAGE  ON SCHEMA NEW_DB.PUBLIC        TO ROLE QUANTI_P2F89CC8E_ROLE;
GRANT SELECT ON TABLE  NEW_DB.PUBLIC.ADOBE1 TO ROLE QUANTI_P2F89CC8E_ROLE;
```

Pour votre assistant IA, les mêmes lignes avec le rôle en lecture seule :

```sql
GRANT USAGE  ON SCHEMA NEW_DB.PUBLIC        TO ROLE QUANTI_P2F89CC8E_READER;
GRANT SELECT ON TABLE  NEW_DB.PUBLIC.ADOBE1 TO ROLE QUANTI_P2F89CC8E_READER;
```

Pour toutes les tables d'un schéma, y compris celles que vous créerez plus tard (remplacez `_ROLE` par `_READER` pour votre assistant IA) :

```sql
GRANT USAGE  ON SCHEMA NEW_DB.PUBLIC                    TO ROLE QUANTI_P2F89CC8E_ROLE;
GRANT SELECT ON ALL TABLES    IN SCHEMA NEW_DB.PUBLIC   TO ROLE QUANTI_P2F89CC8E_ROLE;
GRANT SELECT ON FUTURE TABLES IN SCHEMA NEW_DB.PUBLIC   TO ROLE QUANTI_P2F89CC8E_ROLE;
GRANT SELECT ON ALL VIEWS     IN SCHEMA NEW_DB.PUBLIC   TO ROLE QUANTI_P2F89CC8E_ROLE;
GRANT SELECT ON FUTURE VIEWS  IN SCHEMA NEW_DB.PUBLIC   TO ROLE QUANTI_P2F89CC8E_ROLE;
```

Dans Snowsight, vous pouvez aussi ouvrir la table sous **Catalog » Explorer**, puis, dans **Privileges**, sélectionner **+ Privilege**, choisir le rôle de QUANTI: et le privilège `SELECT` ; le schéma a tout de même besoin de `USAGE`.

{% hint style="info" %}
Exécutez les lignes `FUTURE` en tant qu'ACCOUNTADMIN : dans un schéma ordinaire (qui n'a pas été créé `WITH MANAGED ACCESS`), Snowflake les refuse au propriétaire du schéma.
{% endhint %}

{% hint style="warning" %}
N'accordez jamais `OWNERSHIP` ni de privilèges d'écriture sur vos tables : QUANTI: ne fait que les lire.
{% endhint %}

## Couper l'accès de QUANTI: ou le retirer

Pour le couper immédiatement, de façon réversible :

```sql
ALTER USER QUANTI_P2F89CC8E_USER SET DISABLED = TRUE;
```

Quand vous supprimez le projet dans QUANTI:, son utilisateur et son rôle restent dans votre compte. Retirez-les vous-même :

```sql
DROP USER IF EXISTS QUANTI_P2F89CC8E_USER;
DROP ROLE IF EXISTS QUANTI_P2F89CC8E_ROLE;
DROP ROLE IF EXISTS QUANTI_P2F89CC8E_READER;
```

Les schémas que QUANTI: a créés restent dans votre base de données, avec vos données : ne les supprimez que si vous n'en avez plus besoin.

## Coût

Tout ce que QUANTI: exécute dans votre compte Snowflake est facturé à votre compte.

1. **Les chargements des connecteurs** tournent sur votre warehouse. Chaque chargement le réactive : Snowflake facture au moins 60 secondes, puis chaque seconde jusqu'à la suspension du warehouse. Son délai `AUTO_SUSPEND` est facturé après chaque chargement : avec 300 secondes, un chargement de 20 secondes est facturé environ 5 minutes. Voir [Warehouse considerations](https://docs.snowflake.com/en/user-guide/warehouses-considerations).
2. **Les visites des webhooks** sont calculées une fois par nuit, à 02:30 UTC, par une tâche serverless, facturée à votre compte comme du calcul serverless.
3. **La vérification de l'accès** lit des métadonnées, puis crée et supprime un schéma de test vide : elle ne démarre jamais votre warehouse.

Si rien d'autre n'exige que votre warehouse reste allumé, réduisez son délai :

```sql
SHOW WAREHOUSES LIKE 'MY_WAREHOUSE';   -- auto_suspend column, in seconds
ALTER WAREHOUSE MY_WAREHOUSE SET AUTO_SUSPEND = 30;
```
