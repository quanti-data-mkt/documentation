---
description: 'Connectez Google Sheet à QUANTI: en suivant notre guide de configuration.'
---

# Google Sheets

## Prérequis

Pour connecter un Google Sheet à QUANTI:, vous devez :

* Avoir accès à un compte [Google Drive](https://drive.google.com/drive/u/0/home)
* Disposer d'un accès en modification au Google Sheet que vous souhaitez utiliser
* Créer une plage nommée dans votre Google Sheet (voir les instructions ci-dessous)

#### Plage nommée

Ouvrez votre Google Sheet, puis allez dans **Data** > **Named ranges** et créez une plage nommée.

**Étapes pour créer une plage nommée :**

{% stepper %}
{% step %}
1. Sélectionnez la plage que vous souhaitez synchroniser, **ligne d'en-tête comprise**
{% endstep %}

{% step %}
2. Allez dans **Data** > **Named ranges**
{% endstep %}

{% step %}
3. Donnez-lui le nom de votre choix
{% endstep %}

{% step %}
4. Vérifiez que la plage sélectionnée comprend :

* La ligne d'en-tête, avec un nom **unique et non vide** pour chaque colonne
* Toutes les lignes de données que vous souhaitez synchroniser

{% hint style="warning" %}
**Les en-têtes vides ne sont pas pris en charge.** Si plusieurs colonnes ont un en-tête vide, elles sont lues comme une seule et même colonne et une seule d'entre elles est conservée. Donnez un nom à chaque colonne, ou excluez les colonnes inutilisées de la plage nommée.
{% endhint %}
{% endstep %}

{% step %}
5. Cliquez sur **Done**
{% endstep %}
{% endstepper %}

***

## Instructions de configuration

{% stepper %}
{% step %}
#### **Autorisez la connexion Google**

* Cliquez sur **Connect to Google Sheets**
* Vous êtes redirigé vers la page d'autorisation de Google
* Connectez-vous avec les identifiants de votre compte Google
* Vérifiez et acceptez les autorisations demandées
* Cliquez sur **Allow** pour autoriser QUANTI: à accéder à vos Google Sheets

Cliquez sur **Next**
{% endstep %}

{% step %}
#### **Informations du connecteur**

* **Connector Name** : donnez un nom à votre connecteur. Il doit être unique.
* **Dataset ID** : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.

Cliquez sur **Next**
{% endstep %}

{% step %}
#### **Sélectionnez le Google Sheet et la plage**

* **Browse** : utilisez le Google Picker pour sélectionner votre Google Sheet dans votre Google Drive.
* **Named Range** : sélectionnez la plage nommée que vous souhaitez synchroniser
  * La plage nommée doit avoir été créée au préalable dans votre Google Sheet
  * La première ligne de la plage sert d'en-têtes de colonnes

Cliquez sur **Next**
{% endstep %}

{% step %}
#### **Comportement de la synchronisation**

Choisissez la méthode d'insertion des données adaptée à votre cas d'usage :

* **Table Type** : sélectionnez votre type de table :
  * **Fact table** : une table contenant des métriques et des données datées (par exemple ventes, événements, transactions)
  * **Dimension table** : une table composée exclusivement d'attributs descriptifs (par exemple produits, clients, catégories)
* **Sync Method** : choisissez votre méthode d'insertion : [En savoir plus](https://docs.quanti.io/data-management/data-insertion-strategies).
  * [**INSERT**](https://docs.quanti.io/data-management/data-insertion-strategies/insert-mode) : ajoute les nouvelles lignes sans vérifier les doublons (recommandé pour les séries temporelles)
  * [**REPLACE**](https://docs.quanti.io/data-management/data-insertion-strategies/replace-mode-delete-and-insert) : supprime les lignes comprises dans le périmètre de la table et recharge les nouvelles lignes
  * [**UPSERT**](https://docs.quanti.io/data-management/data-insertion-strategies/upsert-mode-update-and-insert) : met à jour les lignes existantes ou en insère de nouvelles d'après la clé primaire (nécessite un identifiant unique), sans supprimer aucune ligne

{% hint style="info" %}
Si vous avez du mal à déterminer la configuration la plus adaptée à votre cas, [découvrez notre guide](https://docs.quanti.io/data-management/data-insertion-strategies/insertion-method-selection-guide).
{% endhint %}

Cliquez sur **Next**
{% endstep %}

{% step %}
#### **Configuration du mapping**

**Table Configuration**

* **Destination table name** : définissez le nom de votre table BigQuery (minuscules et underscores uniquement)

**Field Mapping**

Pour chaque colonne détectée dans votre fichier d'exemple :

* **Destination field name** : définissez le nom de la colonne dans BigQuery (minuscules, underscores recommandés)
  * Chaque **Destination field name** doit être **unique**. Deux champs mappés sur le même nom font échouer la synchronisation.
* **Data type** : choisissez le type approprié :
  * `STRING` - Valeurs textuelles, données alphanumériques
  * `INTEGER` - Nombres entiers (par exemple 42, -10, 0)
  * `FLOAT` - Nombres décimaux (par exemple 3.14, -0.5)
  * `BOOLEAN` - Valeurs vrai/faux
  * `DATE` - Date seule (format : YYYY-MM-DD)
  * `TIMESTAMP` - Date et heure avec fuseau horaire
  * `DATETIME` - Date et heure sans fuseau horaire

**Date Column** (obligatoire pour les tables de faits)

* Sélectionnez le champ de date utilisé pour le partitionnement de la table
* Ce champ est **obligatoire** pour toutes les méthodes lorsque **Fact table** a été sélectionné à l'étape 2
* Il sert à optimiser les performances des requêtes et l'organisation des données
* Il doit s'agir d'un champ de date ou d'horodatage valide dans vos données

**Historize Changes**

* **Obligatoire** si UPSERT a été sélectionné à l'étape 2 (Sync Behavior)
* **Facultatif** pour les méthodes INSERT et REPLACE
* **Champs sélectionnés** : les valeurs sont historisées (les versions précédentes sont conservées)
* **Champs désélectionnés** : les valeurs sont mises à jour sans conserver d'historique

Cliquez sur **Next**
{% endstep %}

{% step %}
**Terminez la configuration**

* Enregistrez vos paramètres de synchronisation
* Vous pouvez maintenant activer la synchronisation automatique ou lancer une synchronisation immédiatement.
{% endstep %}
{% endstepper %}

***

## Dépannage

| Problème | Cause | Solution |
|---|---|---|
| Colonnes manquantes ou valeurs dans la mauvaise colonne | Plusieurs colonnes ont un en-tête vide | Nommez chaque colonne dans la ligne d'en-tête, ou réduisez la plage nommée pour exclure les colonnes vides |
| La configuration ou la synchronisation échoue à l'étape de mapping | Le même nom de champ de destination est utilisé deux fois | Renommez les champs pour que chaque nom de destination soit unique |

### mapping_source : les colonnes Source viennent de votre ligne d'en-tête

Chaque entrée Source est un en-tête de colonne lu dans la première ligne de la plage nommée que vous avez sélectionnée ; ses valeurs sont importées sous cette colonne.

**Où le trouver**

Dans votre Google Sheet, la première ligne de la plage nommée (Data > Named ranges indique les cellules qu'elle couvre). Pour modifier un nom de Source, modifiez la cellule d'en-tête dans la feuille, puis relancez la détection des colonnes.

**Pourquoi c'est important**

Laisser plusieurs colonnes avec un en-tête vide. Elles sont toutes lues comme une seule et même colonne : une seule d'entre elles est donc conservée et les autres sont perdues sans avertissement. Donnez à chaque colonne un en-tête unique et non vide, ou réduisez la plage nommée pour qu'elle exclue les colonnes inutilisées.

### mapping_destination : les noms de Destination doivent être uniques

Chaque Destination est le nom de la colonne créée dans la table de votre data warehouse pour la colonne Source correspondante.

**Où le trouver**

Il est prérempli à partir de l'en-tête Source, en snake_case (minuscules, underscores). Vous pouvez le renommer directement dans le tableau de mapping avant d'enregistrer.

**Pourquoi c'est important**

Donner le même nom de Destination à deux champs, par exemple en renommant deux colonnes en "date". Une table ne peut pas contenir deux colonnes portant le même nom : la synchronisation échoue donc. Renommez les champs pour que chaque nom de Destination soit unique.
