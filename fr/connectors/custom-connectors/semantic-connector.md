# Semantic View

La **Semantic View** est un connecteur personnalisé qui vous permet d'exposer au Semantic Layer de QUANTI: des tables externes déjà présentes dans votre projet BigQuery, sans déplacer ni synchroniser de données.

***

## Sa place dans l'architecture

Les connecteurs QUANTI: (File Connectors, App Connectors) alimentent automatiquement le Semantic Layer. La Semantic View comble le manque pour les données qui se trouvent déjà dans votre projet BigQuery mais que QUANTI: n'a pas chargées : par exemple un export de commandes e-commerce, un dataset CRM, une table d'analyse sur mesure ou tout flux tiers chargé en dehors de QUANTI:, quel qu'il soit.

Une fois exposées via la Semantic View, ces tables externes font partie du Semantic Layer, aux côtés de vos données QUANTI:. Le Semantic Layer est ensuite mis à la disposition du **QUANTI: MCP**, qui permet aux outils d'IA (Claude, ChatGPT, Copilot et d'autres) d'interroger et de croiser intelligemment vos données.

```mermaid
flowchart LR
    subgraph ext["Other data sources"]
        extdata["External tables\nalready in BigQuery"]
    end

    subgraph qconn["QUANTI: connectors"]
        file["File Connector\nGoogle Sheets · CSV · SFTP · Webhooks"]
        app["App Connector\nGoogle Ads · GA4 · ..."]
    end

    subgraph semantic["Quanti Semantic View"]
        sc["Semantic View"]
        sl["Semantic Layer"]
        pq["Pre-built queries"]
    end

    mcp["Quanti MCP"]

    subgraph ai["AI tools"]
        claude["Claude"]
        chatgpt["ChatGPT"]
        copilot["Copilot"]
        etc["..."]
    end

    extdata --> sc
    file --> sl
    app --> sl
    sc --> sl
    sl --> pq
    sl --> mcp
    mcp --> claude
    mcp --> chatgpt
    mcp --> copilot
    mcp --> etc
```

***

## Prérequis

* Un projet QUANTI: connecté à un dataset BigQuery
* Les tables externes que vous souhaitez exposer doivent déjà exister dans ce projet BigQuery
* Vous devez disposer des autorisations BigQuery nécessaires pour lire ces tables

***

## Configuration

Dans l'application QUANTI:, ouvrez **Custom Connectors**, cliquez sur **Add custom connector** et sélectionnez **Semantic View** dans la liste.

* **Connector Name** : donnez un nom à votre connecteur. Il doit être unique.
* **Dataset** : sélectionnez le dataset BigQuery qui contient les tables externes que vous souhaitez exposer.

Cliquez sur **Create** pour confirmer. Le connecteur est créé en une seule étape : aucune authentification ni planification n'est requise.

***

## Ajouter des tables

Une fois le connecteur créé, ouvrez l'onglet **Reports**.

* Cliquez sur **Add table**
* Sélectionnez dans le dataset la table que vous souhaitez exposer
* Choisissez les champs à inclure

Vous pouvez ajouter plusieurs tables à la même Semantic View, et exposer autant de champs que nécessaire par table.

***

## Configurer les descriptions des champs

Les descriptions des champs sont la partie la plus importante de la configuration. Elles indiquent au MCP ce que signifie chaque champ, comment il se rattache aux autres données et comment l'utiliser dans les requêtes.

Ouvrez le panneau **Semantic** de n'importe quelle table ajoutée et ajoutez une description pour chaque champ. Une bonne description doit préciser :

* Ce que le champ représente en termes métier (par exemple « Chiffre d'affaires net après retours, hors TVA »)
* L'unité ou le format lorsque c'est pertinent (par exemple « Montant en euros », « Date au format YYYY-MM-DD »)
* Les éventuelles clés de jointure qui relient cette table aux données de vos connecteurs QUANTI: (par exemple « Peut être jointe aux données Meta Ads sur `date` et `country` »)

Plus les descriptions sont riches, plus le MCP peut croiser avec précision vos données externes et les données de vos connecteurs QUANTI:.

### partition_column : Partition column, la date sur laquelle votre assistant filtre

La colonne de date que votre assistant IA utilise pour restreindre une requête à une période. C'est une indication lue via le serveur MCP : elle ne partitionne pas la table et ne la modifie pas.

**Où la trouver**

Semantic View, onglet **Reports**, panneau **Semantic** de la table, **Partition column**, sous Business Domain. La liste affiche les colonnes de type date et timestamp de la table. Choisissez celle qui date chaque ligne. Lorsque la table est partitionnée dans BigQuery, choisissez sa colonne de partitionnement. Conservez **None** lorsque la table n'a pas de date.

**Pourquoi c'est important**

L'erreur classique consiste à conserver **None**, ou à choisir une autre date, sur une table que BigQuery partitionne avec un filtre de partition obligatoire. Une requête qui ne filtre pas sur cette colonne précise est rejetée avec "Cannot query over table without a filter that can be used for partition elimination", et l'assistant doit lire le nom de la colonne dans l'erreur puis relancer la requête. Nous avons vu la première requête d'un assistant échouer sur une Semantic View parce qu'elle filtrait sur une colonne de date que la table n'avait pas.

### primary_key : Primary key, les colonnes qui rendent une ligne unique

Cochez la ou les colonnes dont les valeurs combinées identifient une ligne de la table. Votre assistant IA les lit via le serveur MCP comme la clé unique de la table. QUANTI: n'écrit pas dans cette table : cocher une case ne change donc rien à vos données.

**Où la trouver**

Semantic View, onglet **Reports**, panneau **Semantic** de la table, colonne **Key**. Cochez chaque colonne d'une clé composite, par exemple `date` et `campaign_id`, puis enregistrez.

**Pourquoi c'est important**

L'erreur classique consiste à laisser toutes les cases vides sur une table qui peut contenir plusieurs lignes pour la même entité. L'assistant ne peut alors pas distinguer un doublon d'une ligne légitime. Nous avons vu un assistant dédupliquer une telle table sur une clé qu'il avait devinée : des lignes ont été supprimées et les totaux étaient faux, sans aucun message d'erreur.
