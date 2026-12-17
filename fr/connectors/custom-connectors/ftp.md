# (S)FTP

## Prérequis

Avant de configurer le connecteur (S)FTP, assurez-vous de disposer des éléments suivants :

* **Accès à un serveur FTP ou SFTP** : des identifiants valides pour vous connecter à votre serveur
* **Fichiers CSV** : le format de fichier pris en charge pour l'ingestion des données
* **Ligne d'en-tête** : vos fichiers doivent contenir les noms de colonnes sur la première ligne
* **Structure de données propre** : des types de données cohérents d'une ligne à l'autre pour chaque colonne

## Instructions de configuration

{% stepper %}
{% step %}
**Autorisez votre compte (S)FTP**

Ajoutez vos identifiants pour permettre à QUANTI: de télécharger vos données :

* **Protocol** : choisissez entre FTP et SFTP
* **File Type** : sélectionnez CSV (tous les fichiers seront traités selon le type de fichier sélectionné)
* **Server Host Address** : le nom d'hôte ou l'adresse IP de votre serveur (par exemple sftp.yourhostname.com)
* **Server Port** : le port du serveur (par défaut : 21 pour FTP, 22 pour SFTP)
* **Server Username** : votre nom d'utilisateur FTP/SFTP
* **Server Password** : votre mot de passe FTP/SFTP
* **Folder Path** : indiquez le chemin du dossier où récupérer les fichiers (par exemple quanti/csv). Laissez vide pour utiliser le répertoire racine.
* **File Pattern** (facultatif) : expression régulière pour filtrer les fichiers (par exemple `^.*\.csv$`). Si ce champ est laissé vide, tous les fichiers du dossier indiqué seront synchronisés.

Cliquez sur **Next**
{% endstep %}

{% step %}
**Informations du connecteur**

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'identifiant du dataset BigQuery dans lequel les tables seront créées
  * Le dataset sera créé automatiquement s'il n'existe pas

Cliquez sur **Next**
{% endstep %}

{% step %}
**Comportement de synchronisation**

Choisissez la méthode d'insertion des données adaptée à votre cas d'usage :

{% stepper %}
{% step %}
### Type de table

Sélectionnez votre type de table :

* **Fact table** : une table contenant des métriques et des données datées (par exemple ventes, événements, transactions)
* **Dimension table** : une table composée exclusivement d'attributs descriptifs (par exemple produits, clients, catégories)
{% endstep %}

{% step %}
### Méthode de synchronisation

Choisissez votre méthode d'insertion : [En savoir plus](https://docs.quanti.io/data-management/data-insertion-strategies).

* [**INSERT**](https://docs.quanti.io/data-management/data-insertion-strategies/insert-mode) : ajoute de nouvelles lignes sans vérifier les doublons (recommandé pour les séries temporelles)
* [**REPLACE**](https://docs.quanti.io/data-management/data-insertion-strategies/replace-mode-delete-and-insert) : supprime les lignes dans le périmètre de la table et recharge les nouvelles lignes
* [**UPSERT**](https://docs.quanti.io/data-management/data-insertion-strategies/upsert-mode-update-and-insert) : met à jour les lignes existantes ou en insère de nouvelles selon la clé primaire (nécessite un identifiant unique). Aucune ligne n'est supprimée
{% endstep %}
{% endstepper %}

{% hint style="info" %}
Si vous avez du mal à déterminer la configuration la plus adaptée à votre cas, [découvrez notre guide](https://docs.quanti.io/data-management/data-insertion-strategies/insertion-method-selection-guide).
{% endhint %}

Cliquez sur **Next**
{% endstep %}

{% step %}
**Configuration du mapping**

**Importez un fichier d'exemple**

* Sélectionnez un fichier CSV d'exemple dont la structure correspond à celle de vos fichiers entrants
* **Détection du délimiteur** : le connecteur propose automatiquement un délimiteur d'après votre fichier (virgule, point-virgule, tabulation, barre verticale, etc.)
* **Important** : le fichier importé sert **uniquement à configurer le mapping**, aucune donnée n'est insérée à ce stade

**Configuration de la table**

* **Destination table name** : définissez le nom de votre table BigQuery (minuscules et tirets bas uniquement)
* **Delimiter** : proposé automatiquement d'après le fichier importé, mais il est recommandé de vérifier la sélection

**Mapping des champs**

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

* Sélectionnez le champ de date servant au partitionnement de la table
* Ce champ est **obligatoire** pour toutes les méthodes lorsque **Fact table** a été sélectionné à l'étape 2
* Il sert à optimiser les performances des requêtes et l'organisation des données
* Il doit s'agir d'un champ de date ou d'horodatage valide dans vos données

**Historize Changes**

* **Obligatoire** si UPSERT a été sélectionné à l'étape 2 (Comportement de synchronisation)
* **Facultatif** pour les méthodes INSERT et REPLACE
* **Champs sélectionnés** : les valeurs sont historisées (les versions précédentes sont conservées)
* **Champs désélectionnés** : les valeurs sont mises à jour sans conservation de l'historique

Cliquez sur **Next**
{% endstep %}
{% endstepper %}

## Notes

* **Format de fichier** : seul le format CSV est pris en charge
* **Folder Path** : indiquez le chemin du dossier où récupérer les fichiers. Laissez vide pour utiliser le répertoire racine
* **File Pattern** : expression régulière facultative pour filtrer les fichiers. Si ce champ est laissé vide, tous les fichiers du dossier indiqué seront synchronisés
* **Détection du délimiteur** : proposition automatique d'après le fichier importé, mais il est recommandé de vérifier la sélection
* **Délai de traitement** : les fichiers sont traités selon votre planification de synchronisation
* **Fichiers multiples** : tous les fichiers CSV correspondant au motif dans le chemin configuré sont traités
* **Sécurité de la connexion** : SFTP est recommandé pour un transfert de données chiffré

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que le nom d'hôte ou l'adresse IP de votre serveur est correct
* Vérifiez que le port est accessible (non bloqué par un pare-feu)
* Assurez-vous que votre nom d'utilisateur et votre mot de passe sont valides
* Vérifiez que le chemin existe sur le serveur
* Pour SFTP, vérifiez que les clés SSH sont correctement configurées (le cas échéant)

</details>

<details>

<summary>Les fichiers ne se synchronisent pas</summary>

* Vérifiez que des fichiers CSV sont présents dans le chemin configuré
* Vérifiez que les droits sur les fichiers autorisent la lecture
* Assurez-vous que les fichiers ont la bonne structure (ligne d'en-tête, colonnes cohérentes)
* Vérifiez que le délimiteur est correctement détecté
* Vérifiez que la planification de synchronisation est active

</details>

<details>

<summary>Erreurs de type de données</summary>

* Revoyez la configuration de votre mapping : les types de données doivent correspondre aux données réelles
* Recherchez les valeurs non numériques dans les colonnes INTEGER/FLOAT
* Vérifiez que les formats de date correspondent à vos colonnes DATE/TIMESTAMP
* Recherchez les caractères spéciaux ou les problèmes d'encodage

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse support@quanti.io ou consultez notre documentation complète sur https://docs.quanti.io

</details>
