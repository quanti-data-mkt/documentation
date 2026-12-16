---
description: 'Connectez les pièces jointes de vos e-mails à QUANTI: en suivant ce guide de configuration.'
---

# Email

## Prérequis

Avant de configurer le connecteur Email, vérifiez les points suivants :

* **CSV** : formats de fichier pris en charge pour l'ingestion des données
* **Ligne d'en-tête** : votre fichier doit contenir les noms de colonnes sur la première ligne
* **Structure de données propre** : types de données cohérents d'une ligne à l'autre pour chaque colonne

## Instructions de configuration

{% stepper %}
{% step %}
#### Informations du connecteur

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'ID du dataset BigQuery dans lequel les tables seront créées
  * Le dataset est créé automatiquement s'il n'existe pas

Cliquez sur **Next**
{% endstep %}

{% step %}
#### Comportement de synchronisation

Choisissez la méthode d'insertion des données adaptée à votre cas d'usage :

1. **Table Type** : sélectionnez votre type de table :
   * **Fact table** : une table contenant des métriques et des données datées (par exemple ventes, événements, transactions)
   * **Dimension table** : une table composée exclusivement d'attributs descriptifs (par exemple produits, clients, catégories)
2. **Sync Method** : choisissez votre méthode d'insertion : [En savoir plus](../../data-management/data-insertion-strategies/).
   * [**INSERT**](https://docs.quanti.io/connect/data-insertion-strategies/insert-mode) : ajoute les nouvelles lignes sans vérifier les doublons (recommandé pour les séries temporelles)
   * [**REPLACE**](https://docs.quanti.io/connect/data-insertion-strategies/replace-mode-delete-and-insert) : supprime les lignes dans le périmètre de la table puis recharge les nouvelles lignes
   * [**UPSERT**](https://docs.quanti.io/connect/data-insertion-strategies/upsert-mode-update-and-insert) : met à jour les lignes existantes ou en insère de nouvelles selon la clé primaire (nécessite un identifiant unique). Aucune ligne n'est supprimée

{% hint style="info" %}
Si vous avez du mal à déterminer la configuration la plus adaptée à votre cas, [consultez notre guide](https://docs.quanti.io/connect/data-insertion-strategies/insertion-method-selection-guide).
{% endhint %}

Cliquez sur **Next**
{% endstep %}

{% step %}
#### **Configuration du mapping**

**Upload Sample File**

* Sélectionnez un fichier CSV d'exemple dont la structure correspond à celle de vos futurs fichiers
* **Détection du délimiteur** : le connecteur propose automatiquement un délimiteur d'après votre fichier (virgule, point-virgule, tabulation, barre verticale, etc.)
* **Important** : le fichier importé sert **uniquement à configurer le mapping**. Aucune donnée n'est insérée à cette étape

**Table Configuration**

* **Destination table name** : définissez le nom de votre table BigQuery (minuscules et tirets bas uniquement)
* **Delimiter** : proposé automatiquement d'après le fichier importé, mais il est recommandé de vérifier la sélection

**Field Mapping**

Pour chaque colonne détectée dans votre fichier d'exemple :

* **Destination field name** : définissez le nom de la colonne dans BigQuery (minuscules, tirets bas recommandés)
* **Data type** : choisissez le type approprié :
  * `STRING` : valeurs textuelles, données alphanumériques
  * `INTEGER` : nombres entiers (par exemple 42, -10, 0)
  * `FLOAT` : nombres décimaux (par exemple 3.14, -0.5)
  * `BOOLEAN` : valeurs True/False
  * `DATE` : date seule (format : YYYY-MM-DD)
  * `TIMESTAMP` : date et heure avec fuseau horaire
  * `DATETIME` : date et heure sans fuseau horaire

**Date Column** (obligatoire pour les tables de faits)

* Sélectionnez le champ de date utilisé pour le partitionnement de la table
* Ce champ est **obligatoire** pour toutes les méthodes lorsque **Fact table** a été sélectionné à l'étape 2
* Il sert à optimiser les performances des requêtes et l'organisation des données
* Il doit s'agir d'un champ de date ou d'horodatage valide dans vos données

**Historize Changes**

* **Obligatoire** si UPSERT a été sélectionné à l'étape 2 (Comportement de synchronisation)
* **Facultatif** pour les méthodes INSERT et REPLACE
* **Champs sélectionnés** : les valeurs sont historisées (les versions précédentes sont conservées)
* **Champs désélectionnés** : les valeurs sont mises à jour sans conserver d'historique

Cliquez sur **Next**
{% endstep %}

{% step %}
#### Finalisation de la configuration

**Récupérez votre adresse e-mail dédiée :**

* Rendez-vous dans l'onglet **Overview** de la page de détails du connecteur
* Copiez l'adresse e-mail unique fournie par QUANTI:
* Envoyez vos fichiers CSV en pièces jointes à cette adresse
{% endstep %}
{% endstepper %}

### Notes

* **Format de fichier** : seul le format CSV est pris en charge
* **Détection du délimiteur** : détection automatique de la virgule, du point-virgule, de la tabulation, de la barre verticale et des autres délimiteurs courants, mais il est recommandé de vérifier
* **Délai de traitement** : les fichiers sont traités dans les minutes qui suivent leur réception
* **Adresse e-mail** : disponible dans l'onglet **Overview** de la page de détails de votre connecteur
* **Fichiers multiples** : vous pouvez envoyer plusieurs fichiers dans le même e-mail, chacun est traité indépendamment

## Dépannage

<details>

<summary>L'e-mail n'est pas traité</summary>

* Vérifiez que vous envoyez l'e-mail à la bonne adresse (voir l'onglet **Overview**)
* Assurez-vous que le fichier est en pièce jointe (et non intégré au corps de l'e-mail)
* Vérifiez que le fichier est au format CSV
* Vérifiez que le délimiteur est correct
* Vérifiez qu'une ligne d'en-tête est présente dans le fichier CSV

</details>
