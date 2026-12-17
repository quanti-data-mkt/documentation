---
description: 'Connectez Pennylane à QUANTI: en suivant notre guide de configuration.'
---

# Pennylane

<a href="https://dbdiagram.io/e/69443722e4bb1dd3a996db63/69443737e4bb1dd3a996dd95" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Pennylane à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte Pennylane** : un compte Pennylane actif avec le niveau d'accès approprié
* **Accès à l'API** : le rôle Administrateur ou Comptable, pour générer des identifiants d'API
* **Société active** : au moins une société configurée dans votre compte Pennylane
* **Données financières** : des factures, des transactions ou des données comptables existantes à synchroniser

***

## Instructions de configuration

{% stepper %}
{% step %}
**Générez un jeton d'API**

* Connectez-vous à votre compte Pennylane
* Accédez à **Settings** > **Connectivity** > **data sharing**
* Cliquez sur **Generate new API token**
* Copiez immédiatement le jeton généré (il n'est affiché qu'une seule fois)
* Conservez-le en lieu sûr

Pour terminer la configuration du connecteur dans QUANTI:, vous aurez aussi besoin de votre **Company ID**. Vous le trouverez directement dans l'URL lorsque vous naviguez dans l'application Pennylane :

```
https://app.pennylane.com/companies/{company-id}/...
```
{% endstep %}

{% step %}
**Dans QUANTI:, établissez la connexion**

* Dans QUANTI:, cliquez sur **Connect to Pennylane**
* Collez votre jeton d'API dans le champ d'authentification
* Cliquez sur **Validate** pour vérifier la connexion
* Sélectionnez la société dont vous souhaitez synchroniser les données
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Informations du connecteur**

* **Connector Name** : définissez un nom unique pour votre connecteur
* **Dataset ID** : indiquez l'identifiant du dataset BigQuery dans lequel les tables seront créées
  * Le dataset sera créé automatiquement s'il n'existe pas
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Sélectionnez les pre-built reports**

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour plus de détails)
* Toutes les tables sont sélectionnées par défaut, vous pouvez désélectionner celles dont vous n'avez pas besoin
* Recommandation : conservez toutes les tables activées pour un suivi complet des données financières
* Cliquez sur **Next**
{% endstep %}

{% step %}
**Terminez la configuration**

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window), puis cliquez sur Save
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activez la synchronisation automatique pour des synchronisations récurrentes selon vos paramètres, en cliquant sur le bouton à bascule
  * Lancez une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancez immédiatement une synchronisation manuelle en cliquant sur le bouton Sync now
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

## Pre-built reports

* **analytical\_ledger** : toutes les écritures comptables avec leurs tags analytiques, au niveau le plus fin. Inclut les informations de la société, les dates, les libellés, les montants au débit et au crédit, le détail des comptes, les codes journaux, les références des documents, les liens vers les factures, les informations sur les tiers, les tags analytiques et les horodatages de synchronisation.
* **bank\_accounts** : comptes bancaires liés à Pennylane. Contient le détail des comptes, dont les informations sur l'établissement, le type de connexion, les éléments du plan comptable associés, la devise, le statut de synchronisation, le solde et les horodatages.
* **bank\_transactions** : transactions bancaires avec leurs dates d'exécution et leur statut de paiement. Inclut le détail des transactions, les informations sur la société et le tiers, les montants en EUR et dans la devise d'origine, la source, les indicateurs de détection de doublons, les informations sur les fichiers SFTP/EBICS et les indicateurs de statut.
* **general\_ledger** : toutes les écritures de journal au niveau le plus fin, pour une comptabilité exhaustive. Contient les informations de la société, les dates, les libellés, les montants au débit et au crédit, le détail des comptes, les codes journaux, les références des documents et des factures, les informations sur les tiers et les métadonnées de création.
* **companies** : entités juridiques avec leurs informations d'immatriculation et leur configuration sur la plateforme. Inclut la raison sociale, le nom commercial, les numéros d'immatriculation, les informations de TVA, l'adresse, l'offre SaaS, les paramètres comptables (comptabilité de trésorerie, périodicité de la TVA), les informations fiscales, les codes d'activité, la forme juridique et les horodatages.
* **company\_users** : utilisateurs associés aux sociétés. Contient l'identité de l'utilisateur (e-mail, prénom, nom), la société associée, le rôle, la date de dernière activité, les informations sur le cabinet comptable, les horodatages d'invitation et les données de synchronisation.
* **customer\_invoices** : factures émises aux clients. Inclut les dates de création et d'émission, l'échéance de paiement, les informations sur la société et le client, les montants (TTC et HT), la devise, le numéro de facture, la source, le statut de paiement, le solde restant dû et les horodatages.
* **customers** : données clients avec identification et localisation. Contient le nom du client, la société associée, le taux de TVA, les éléments du plan comptable, l'adresse, les numéros d'immatriculation, les numéros de TVA, les codes d'activité, les informations juridiques et les horodatages de synchronisation.
* **fiscal\_years** : périodes des exercices fiscaux. Inclut les informations de la société, les dates de l'exercice (début et fin), le descripteur, l'horodatage de clôture et les données de synchronisation.
* **supplier\_invoices** : factures fournisseurs reçues par différents canaux. Contient les dates de création et d'émission, l'échéance de paiement, les informations sur la société et le fournisseur, les montants (TTC et HT), la devise, le numéro de facture, la source, le statut de paiement et les horodatages.
* **suppliers** : entités juridiques des fournisseurs. Inclut le nom du fournisseur, la société associée, le taux de TVA, les éléments du plan comptable, l'adresse, les numéros d'immatriculation, les numéros de TVA, les codes d'activité, les informations juridiques et les horodatages de synchronisation.
* **tax\_declarations** : déclarations fiscales transmises à l'administration fiscale. Contient les informations de la société, le type et le formulaire de déclaration, les dates de la période déclarée, les indicateurs de statut (validation de la déclaration et du paiement), le montant du paiement, les motifs de rejet le cas échéant et les horodatages.

***

<a href="https://dbdiagram.io/e/69443722e4bb1dd3a996db63/69443737e4bb1dd3a996dd95" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Actualisation des données** : les données Pennylane peuvent être synchronisées plusieurs fois par jour selon votre offre d'abonnement
* **Données historiques** : l'historique complet est disponible, sans limite d'API sur les plages de dates
* **Synchronisation en temps réel** : pour les opérations financières critiques, utilisez la synchronisation manuelle pour obtenir les données les plus à jour
* **Devise** : tous les montants sont stockés dans la devise par défaut de la société, telle qu'elle est configurée dans Pennylane
* **Taux de TVA** : les taux de TVA sont stockés sous forme de valeurs décimales (par exemple 0.20 pour 20 %)
* **Statut des factures** : les statuts de facture comprennent draft, pending, paid, partially\_paid, late, cancelled
* **Conditions de paiement** : les conditions de paiement sont stockées en jours (par exemple 30 pour « 30 jours nets »)
* **Limites de débit de l'API** : Pennylane applique des limites de débit aux requêtes d'API. QUANTI: gère automatiquement ces limites pour garantir une extraction fiable des données
* **Normes comptables** : les données suivent les normes comptables françaises (Plan Comptable Général)

{% hint style="warning" %}
**`general_ledger` et `analytical_ledger` : seules les nouvelles écritures sont récupérées automatiquement**

Ces deux tables utilisent `document_created_at` comme champ de date de synchronisation. La synchronisation incrémentale ne récupère que les écritures dont le document lié a été **créé** dans la fenêtre de synchronisation. Les écritures **modifiées** après leur création initiale ne sont pas resynchronisées automatiquement, même si leurs valeurs changent (correction, reclassement, mise à jour du lettrage…).

Pour récupérer les mises à jour d'écritures existantes, ouvrez l'onglet **Historical data** du connecteur et lancez un rechargement sur la période concernée.
{% endhint %}

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre jeton d'API est valide et n'a pas expiré
* Assurez-vous que votre compte Pennylane dispose des autorisations Administrateur ou Comptable
* Vérifiez que l'accès à l'API est activé dans votre offre d'abonnement Pennylane
* Vérifiez que la société sélectionnée est active dans Pennylane

</details>

<details>

<summary>Données manquantes</summary>

* Les factures en brouillon peuvent ne pas être synchronisées par défaut
* Les transactions ou documents archivés peuvent être exclus
* Vérifiez les filtres de date dans votre configuration de synchronisation
* Certaines données peuvent nécessiter l'activation de modules Pennylane spécifiques

</details>

<details>

<summary>Écarts de données</summary>

* Assurez-vous que toutes les factures sont validées ou finalisées dans Pennylane avant la synchronisation
* Vérifiez que les écritures de journal sont comptabilisées (et non à l'état de brouillon)
* Vérifiez que la fréquence de synchronisation couvre la plage de dates attendue
* Comparez les montants dans la devise de base si le multidevise est activé

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [https://docs.quanti.io](https://docs.quanti.io/)

</details>
