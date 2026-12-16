---
description: 'Connectez Stripe à QUANTI: en suivant notre guide de configuration.'
---

# Stripe

<a href="https://dbdiagram.io/e/698c5794bd82f5fce25fed7f/698c5875bd82f5fce26009fe" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter Stripe à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Compte Stripe** : un compte Stripe actif (Standard ou Express)
* **Accès à l'API** : un accès administrateur à votre Stripe Dashboard
* **Clés API** : la possibilité de générer des clés API restreintes avec des autorisations de lecture
* **Live mode** : pour les données de production, assurez-vous d'utiliser des clés API en live mode (le test mode est aussi pris en charge pour le développement)

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Générez une clé API Stripe

* Connectez-vous à votre [Stripe Dashboard](https://dashboard.stripe.com/)
* Accédez à **Developers** > **API keys**
* Cliquez sur **Create restricted key**
* Stripe vous demande comment vous utiliserez la clé : choisissez **Send this key to a third-party application**. QUANTI: est ce tiers
* Stripe demande ensuite le **name** et l'**URL** de ce tiers : saisissez `QUANTI Integration` et `https://app.quanti.io`. Ce sont deux libellés : Stripe les conserve à côté de la clé dans votre liste de clés API pour que vous puissiez savoir plus tard qui détient quelle clé. Aucun des deux ne restreint les endroits où la clé peut être utilisée
* Cochez **Customise permissions for this key**, puis configurez les autorisations de lecture suivantes :
  * Account : Read (**obligatoire**). QUANTI: appelle `/v1/account` pour vérifier la clé et identifier votre compte. Sans cette autorisation, Stripe renvoie un 403 et la clé est rejetée comme invalide
  * Customers : Read
  * Payment Intents : Read
  * Refunds : Read
  * Disputes : Read
  * Setup Intents : Read
  * Products : Read
  * Prices : Read
  * Shipping Rates : Read
  * Subscriptions : Read
  * Subscription Items : Read
  * Usage Records : Read (nécessaire au rapport **usage_record_summaries**)
  * Orders : Read (nécessaire au rapport **order_returns**)
* Ces deux rapports sont sélectionnés par défaut. Si vous omettez l'une de ces deux autorisations, désélectionnez le rapport correspondant à l'étape suivante, sinon il échoue avec un 403 à chaque synchronisation
* Laissez toutes les autres autorisations sur **None**
* Copiez la clé API générée et conservez-la en lieu sûr
{% endstep %}

{% step %}
#### Dans QUANTI:, établissez la connexion

* Dans QUANTI:, accédez à **Connectors**
* Sélectionnez **Stripe** parmi les connecteurs disponibles
* Collez votre clé API Stripe dans le champ d'authentification
* Choisissez votre environnement :
  * **Live mode** : pour les données de production
  * **Test mode** : pour le développement et les tests
* Cliquez sur **Verify Connection**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour plus de détails)
* Toutes les tables sont sélectionnées par défaut, vous pouvez désélectionner celles dont vous n'avez pas besoin
* Tables recommandées pour la plupart des cas d'usage :
  * **Customers** : données de référence des clients
  * **Payment Intents** : toutes les transactions de paiement
  * **Subscriptions** : suivi des revenus récurrents
  * **Refunds** : analyse des remboursements
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Cliquez sur **Save**
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activez la synchronisation automatique pour des synchronisations récurrentes selon vos paramètres, en cliquant sur le bouton à bascule
  * Lancez une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancez immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation. Rendez-vous ensuite dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

## Pre-built reports

### Tables de dimensions

* **customers** : données de référence des clients, dont les informations de facturation, les adresses de livraison, les remises et le solde. Contient le profil du client, ses coordonnées, ses moyens de paiement par défaut et ses informations fiscales.
* **products** : catalogue de produits avec les descriptions, les informations de prix, les dimensions d'expédition et les codes fiscaux. Inclut les images des produits, les URL et des métadonnées pour une catégorisation flexible.
* **prices** : plans tarifaires des produits, avec les modes de facturation ponctuelle et récurrente. Définit la devise, les intervalles de facturation, les paliers et les périodes d'essai des produits par abonnement.
* **shipping\_rates** : tarifs d'expédition configurés, avec les délais de livraison estimés, la tarification (fixe ou dynamique) et le comportement fiscal. Utilisé pour le traitement des commandes e-commerce.
* **subscription\_items** : lignes individuelles des abonnements, qui relient les prix aux abonnements. Suit la quantité, les seuils de facturation et la configuration de la facturation à l'usage.

### Tables de faits

* **payment\_intents** : cycle de vie complet des transactions de paiement, dont les montants, les statuts (succeeded, failed, canceled), les moyens de paiement et les références clients. Table centrale pour l'analyse du chiffre d'affaires et le suivi des paiements.
* **refunds** : transactions de remboursement avec les montants, les motifs, les statuts et les références aux payment intents d'origine. Indispensable pour l'analyse des remboursements et les ajustements de chiffre d'affaires.
* **disputes** : litiges de paiement et rétrofacturations avec les montants, les motifs, les statuts, les dates limites de transmission des preuves et les paiements associés. Essentiel pour la surveillance de la fraude et la gestion des litiges.
* **subscriptions** : données du cycle de vie des abonnements, dont les cycles de facturation, les périodes d'essai, les dates de résiliation et les informations de renouvellement. Table clé pour l'analyse du MRR (Monthly Recurring Revenue).
* **setup\_intents** : tentatives de configuration d'un moyen de paiement pour de futurs paiements, avec le suivi du statut et le détail des erreurs. Sert à analyser le taux de réussite de l'enregistrement des moyens de paiement.
* **order\_returns** : retours de produits liés aux commandes (API en bêta), dont les montants, les devises et les références des remboursements. Pour l'analyse des retours e-commerce.
* **usage\_record\_summaries** : données d'usage agrégées pour les abonnements facturés à la consommation, qui suivent l'usage total par période de facturation. Indispensable pour le reporting des revenus à l'usage.

***

<a href="https://dbdiagram.io/e/698c5794bd82f5fce25fed7f/698c5875bd82f5fce26009fe" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Notes

* **Données historiques** : l'API de Stripe donne accès à tout l'historique, sans limite de date. Toutefois, les premières synchronisations de gros volumes de données peuvent prendre plusieurs heures.

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre clé API est correcte et n'a pas été révoquée
* Assurez-vous que la clé API dispose des autorisations de lecture requises pour toutes les tables sélectionnées
* Vérifiez que vous utilisez le bon mode (test ou live), en cohérence avec votre clé API
* Confirmez que votre compte Stripe est actif et non restreint

</details>

<details>

<summary>Données manquantes</summary>

* Certains objets peuvent être filtrés par l'API de Stripe selon la configuration du compte
* Vérifiez que la plage de dates de votre synchronisation inclut la période attendue

</details>

<details>

<summary>Performance de la synchronisation</summary>

* Les gros volumes de données (plusieurs millions d'enregistrements) peuvent nécessiter plusieurs heures pour la synchronisation initiale
* Envisagez de réduire la fenêtre de rattrapage pour des synchronisations incrémentales plus rapides
* Désélectionnez les tables inutilisées pour améliorer la performance de la synchronisation

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [https://docs.quanti.io](https://docs.quanti.io/)

Pour les questions propres à l'API de Stripe, reportez-vous à la [documentation officielle de Stripe](https://stripe.com/docs/api)

</details>

### apiKey : quelle clé Stripe créer, et avec quelles autorisations

Authentifie chaque appel que QUANTI: adresse à l'API de Stripe. Le connecteur ne fait que lire, et n'écrit jamais rien dans votre compte Stripe.

**Où la trouver**

Stripe Dashboard > Developers > API keys > Create restricted key. Stripe vous demande d'abord comment vous utiliserez la clé : choisissez **Send this key to a third-party application**, QUANTI: étant ce tiers. Il demande ensuite le **name** et l'**URL** de ce tiers : saisissez `QUANTI Integration` et `https://app.quanti.io`. Ce sont deux libellés que Stripe conserve à côté de la clé dans votre liste de clés API, et aucun des deux ne restreint les endroits où la clé peut être utilisée. Cochez ensuite **Customise permissions for this key** et accordez **Read** sur : Account, Customers, PaymentIntents, Refunds, Disputes, SetupIntents, Products, Prices, Shipping rates, Subscriptions, Subscription items, Usage records et Orders. Usage records alimente le rapport **usage_record_summaries** et Orders alimente le rapport **order_returns**. Ces deux rapports sont sélectionnés par défaut : si vous omettez l'une de ces autorisations, désélectionnez le rapport correspondant au moment de choisir vos pre-built reports. Laissez toutes les autres autorisations sur **None**. Copiez la clé, qui commence par `rk_live_` (ou `rk_test_` en test mode). **Account : Read n'est pas facultatif** : QUANTI: appelle `/v1/account` à l'étape de vérification pour identifier et nommer votre compte Stripe, si bien qu'une clé qui ne peut pas lire les informations du compte est rejetée comme clé invalide.

**Pourquoi c'est important**

Ignorer **Usage records** ou **Orders** parce qu'ils semblent facultatifs. La clé est acceptée et la plupart des rapports se synchronisent, la configuration paraît donc terminée. Mais les rapports usage_record_summaries et order_returns échouent à chaque exécution avec un 403 "Permission denied", et l'erreur de Stripe nomme l'autorisation manquante (`usage_record_read`, `order_read`). Ajoutez l'autorisation à la clé existante depuis la page des clés API de Stripe, ou désélectionnez le rapport. Coller la clé secrète standard (`sk_live_...`) au lieu d'une clé restreinte. Le champ de QUANTI: l'accepte et la synchronisation fonctionne parfaitement, rien ne signale donc jamais de problème. Mais cette clé donne un accès complet en écriture à votre compte Stripe, et elle se trouve désormais dans une intégration tierce. Dans la toute première boîte de dialogue, **Power an integration you built** et **Authorize an AI agent** produisent tous deux une clé utilisable, le mauvais choix n'apparaît donc jamais comme une erreur. Seul **Send this key to a third-party application** décrit ce qu'est réellement QUANTI:, et garde la piste d'audit de Stripe fidèle quant à l'identité du détenteur de la clé. Enfin, le champ **URL** ressemble à un paramètre de sécurité : soit les utilisateurs y saisissent leur propre site web, ce qui rend la liste des clés illisible le jour où ils vérifient qui détient quoi, soit ils s'arrêtent et contactent le support. C'est un libellé, rien de plus. Ce qui limite la clé, c'est l'ensemble des autorisations que vous avez accordées.

