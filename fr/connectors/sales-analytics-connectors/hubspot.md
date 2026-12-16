---
description: 'Connectez Hubspot à QUANTI: en suivant notre guide de configuration.'
---

# Hubspot

<a href="https://dbdiagram.io/e/67aa29e6263d6cf9a0a7bd09/67aa2dd5263d6cf9a0a82d44" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter HubSpot à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Accès à un compte HubSpot** : vous devez avoir accès à un compte [HubSpot](https://app.hubspot.com/login) avec les autorisations appropriées
* **Accès Super Admin ou Marketing/Sales Hub** : des autorisations suffisantes pour autoriser des applications tierces et accéder aux données du CRM
* **Données CRM actives** : au moins quelques contacts, transactions ou autres objets CRM dans votre compte HubSpot
* **Marketing Hub** (facultatif) : nécessaire pour accéder aux formulaires et aux données de soumission de formulaires

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion à HubSpot

* Cliquez sur **Connect to HubSpot**
* Vous êtes redirigé vers la page d'autorisation de HubSpot
* Connectez-vous avec les identifiants de votre compte HubSpot
* Vérifiez et acceptez les autorisations demandées pour permettre à QUANTI: d'accéder à vos données HubSpot
* Sélectionnez le compte HubSpot que vous souhaitez connecter (si vous en avez plusieurs)
* Cliquez sur **Grant access** pour autoriser
{% endstep %}

{% step %}
#### Configurez le connecteur

* **Connector Name** : saisissez un nom unique pour ce connecteur (par exemple "HubSpot CRM - Production")
* **Dataset ID** : définissez l'identifiant du dataset BigQuery dans lequel les données seront stockées (il sera créé automatiquement s'il n'existe pas)
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour plus de détails)
* Sélectionnez les tables que vous souhaitez synchroniser :
  * **Core CRM** : Deals, Contacts, Leads (indispensable)
  * **Associations** : relations Deal-Contact et Lead-Contact (recommandé pour l'analyse des relations)
  * **Pipeline** : étapes du Deal Pipeline (recommandé pour l'analyse du tunnel de vente)
  * **Marketing** : Forms et Form Submissions (si vous utilisez HubSpot Marketing Hub)
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activez la synchronisation automatique pour des synchronisations récurrentes selon vos paramètres, en cliquant sur le bouton à bascule
  * Lancez une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancez immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation, puis rendez-vous dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

## Pre-built reports

{% hint style="warning" %}
**Avertissement sur les schémas dynamiques** : certaines tables (Deals, Contacts, Leads) ont un schéma dynamique qui dépend des propriétés natives et personnalisées configurées dans votre compte HubSpot. Les champs réellement présents dans ces tables varient selon votre configuration HubSpot. Toutes les propriétés standard de HubSpot sont incluses, ainsi que toutes les propriétés personnalisées que vous avez créées.
{% endhint %}

### Objets CRM (entités principales)

Ces tables contiennent vos données CRM principales et ont un schéma dynamique qui s'adapte à la configuration de vos propriétés HubSpot.

* **Deals** : enregistrements complets des transactions de votre CRM HubSpot, avec toutes leurs propriétés (standard et personnalisées). Les propriétés standard comprennent le nom de la transaction, le montant, la date de clôture, la phase de la transaction, le pipeline, le propriétaire de la transaction, la date de création, la date de dernière modification et la source de la transaction. Les propriétés personnalisées que vous avez créées (par exemple des champs propres à votre processus métier, des données d'intégration, des champs calculés) sont incluses automatiquement. Indispensable pour l'analyse du pipeline de vente, les prévisions de chiffre d'affaires et l'analyse des transactions gagnées et perdues. Le schéma s'adapte à votre configuration HubSpot, les nouvelles propriétés sont donc synchronisées automatiquement.
* **Contacts** : enregistrements complets des contacts avec toutes leurs propriétés, dont les champs standard (e-mail, prénom, nom, entreprise, téléphone, phase du cycle de vie, statut du lead, source d'origine, date de création, date de dernière activité) et toutes les propriétés personnalisées que vous avez définies (données démographiques personnalisées, scores de qualification, métriques d'engagement, données d'intégration). Essentiel pour l'analyse marketing, le scoring des leads, la segmentation et le suivi du parcours client. Permet d'analyser le comportement des contacts, les chemins de conversion et les schémas d'engagement.
* **Leads** : enregistrements des leads de votre compte HubSpot avec toutes leurs propriétés. Dans HubSpot, les leads peuvent représenter différentes étapes ou différents types de prospects selon la configuration de votre processus de vente. Inclut les propriétés standard des leads et les champs personnalisés propres à leur qualification et à leur routage. Utilisé pour l'analyse de la génération de leads, le suivi du tunnel de qualification et l'attribution des sources de leads.
* **Forms** : configuration et métadonnées des formulaires marketing et non marketing. Contient le détail des formulaires, dont le GUID du formulaire (identifiant unique), son nom, son type (intégré, autonome, pop-up), la date de création, la date de dernière mise à jour, l'URL de redirection, les paramètres de notification des soumissions, la configuration des champs, les paramètres de style, le message de remerciement et les métriques de performance du formulaire. Indispensable pour comprendre la structure des formulaires, suivre leurs modifications dans le temps et analyser quels formulaires génèrent des conversions. Se rattache à la table Form Submissions pour une analyse complète des soumissions.

### Tables d'association (relations)

Ces tables décrivent les relations entre les différents objets CRM, ce qui permet des analyses portant sur plusieurs objets et le suivi des relations.

* **Deal Contact Associations** : relie les transactions aux contacts associés, en établissant la relation plusieurs-à-plusieurs entre ces entités. Contient des paires identifiant de transaction et identifiant de contact, avec les horodatages d'association. Indispensable pour comprendre qui intervient dans chaque transaction, analyser l'influence des contacts sur l'issue des transactions et construire des réseaux de relations. Permet des analyses comme « quels contacts sont associés aux transactions gagnées » ou « nombre moyen de contacts par transaction selon la taille de la transaction ».
* **Lead Contact Associations** : décrit la relation entre les leads et les contacts dans votre CRM HubSpot. Contient des paires identifiant de lead et identifiant de contact. Utile pour suivre les chemins de conversion des leads en contacts, comprendre les hiérarchies de relations et analyser comment les leads sont qualifiés et convertis en contacts actifs. Sert à l'analyse du nurturing des leads et à l'optimisation du tunnel de conversion.

### Pipeline et phases

Ces tables fournissent la structure du pipeline de vente et le suivi des phases, pour analyser la progression des transactions.

* **Deal Pipeline** : configuration du pipeline de vente et phase actuelle des transactions. Contient l'identifiant de la transaction, l'identifiant du pipeline, l'identifiant de la phase, le libellé de la phase, l'ordre d'affichage de la phase, la probabilité (pourcentage de chances de gain pour la phase), l'indicateur de transaction gagnée et les horodatages des phases. Indispensable pour l'analyse du tunnel de vente, le calcul des taux de conversion par phase, le suivi de la vélocité des transactions et la surveillance de la santé du pipeline. Permet d'analyser les schémas de progression entre phases, d'identifier les goulots d'étranglement et de mesurer la précision des prévisions par phase du pipeline.

### Tables de transactions (événements et activités)

Ces tables enregistrent les événements horodatés et les activités des utilisateurs dans HubSpot.

* **Form Submissions** : événements de soumission de formulaire, avec les valeurs des champs saisies et le contexte de la page. Contient le GUID du formulaire (lien vers la table Forms), l'identifiant de conversion (identifiant unique de la soumission), l'horodatage de la soumission, l'URL de la page où le formulaire a été soumis, le titre de la page, les valeurs des champs soumis (au format JSON), l'identifiant du contact (s'il est connu) et les informations de source. Essentiel pour l'analyse de la performance des formulaires, le suivi des chemins de conversion, l'attribution des sources de leads et la compréhension des contenus qui incitent à remplir les formulaires. Permet de calculer les taux de conversion des formulaires, les tendances des soumissions dans le temps et d'analyser quelles pages génèrent le plus de soumissions.

***

<a href="https://dbdiagram.io/e/67aa29e6263d6cf9a0a7bd09/67aa2dd5263d6cf9a0a82d44" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte HubSpot dispose des autorisations nécessaires (Super Admin recommandé)
* Vérifiez que le compte est actif et non suspendu
* Assurez-vous d'autoriser avec le bon compte HubSpot si vous en avez plusieurs
* Essayez de déconnecter puis de reconnecter l'autorisation HubSpot
* Vérifiez que l'accès à l'API est activé dans les paramètres de votre compte HubSpot

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support de QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [https://docs.quanti.io](https://docs.quanti.io/)

</details>

### hubId : quel portail HubSpot ce connecteur lit

Identifie le portail HubSpot (Hub ID) dont ce connecteur synchronise les données CRM. La même valeur est écrite dans la colonne adAccount de chaque ligne synchronisée.

**Où le trouver**

Dans HubSpot, le menu du compte en haut à droite affiche le Hub ID sous le nom de votre compte, et il apparaît dans toutes les URL de l'application (app.hubspot.com/contacts/<hubId>). QUANTI: le lit automatiquement dans le jeton renvoyé lors de l'autorisation : vous ne le saisissez jamais.

**Pourquoi c'est important**

Autoriser alors que votre navigateur est connecté à un autre portail (une sandbox, un portail partenaire ou d'agence, ou une seconde marque). L'écran de consentement lie silencieusement le connecteur à ce portail : la synchronisation réussit, les tables se remplissent, et l'écart n'apparaît que plus tard, sous la forme d'identifiants d'enregistrements inconnus et d'un Hub ID étranger dans la colonne adAccount. Connectez-vous au bon portail dans HubSpot avant de cliquer sur Continue with HubSpot. Changer de portail après coup revient à créer un nouveau connecteur, pas à modifier celui-ci.

### scopes : autorisations demandées lors de l'autorisation

L'ensemble des scopes HubSpot que demande QUANTI: (accès en lecture aux contacts, transactions, leads, entreprises et à leurs schémas, ainsi qu'aux formulaires et à business-intelligence).

**Où le trouver**

Ils sont listés sur l'écran de consentement HubSpot lorsque vous cliquez sur Continue with HubSpot, et ensuite dans HubSpot, à l'entrée QUANTI: de Settings → Integrations → Connected Apps.

**Pourquoi c'est important**

Laisser un utilisateur sans accès à Marketing Hub accorder le consentement. Le scope forms n'est pas accordé, et les rapports Forms et Form Submissions échouent avec un 403 à chaque exécution, tandis que les tables CRM continuent de se remplir normalement. Le connecteur semble en bon état et ces deux tables restent vides. Accordez l'accès avec un Super Admin dont le compte couvre tous les hubs que vous comptez lire.

### form-submissions : Form Submissions dépend de Forms

Synchronise les événements de soumission de formulaire (identifiant de conversion, horodatage de la soumission, URL de la page et valeurs des champs soumis) pour chaque formulaire de votre portail.

**Où le trouver**

Il se sélectionne dans la liste des rapports à l'étape des pre-built reports. Dans HubSpot, les mêmes données se trouvent sous Marketing → Forms, dans l'onglet des soumissions de chaque formulaire.

**Pourquoi c'est important**

Activer Form Submissions sans activer Forms. Les soumissions sont récupérées formulaire par formulaire, à partir des GUID de formulaires que le rapport Forms collecte pendant la même exécution : si Forms est désactivé, il n'y a pas de liste de GUID, l'exécution se termine quand même en succès et la table form_submissions reste vide. Gardez les deux activés : désactiver Forms plus tard a le même effet.

### lookback : ce que la fenêtre de rattrapage filtre réellement

Définit le nombre de jours en arrière que chaque synchronisation planifiée relit, afin que les enregistrements mis à jour après leur première synchronisation soient récupérés à nouveau.

**Où le trouver**

À la dernière étape de la configuration, à côté de la fréquence de synchronisation. Modifiable ensuite dans les paramètres de planification du connecteur.

**Pourquoi c'est important**

La lire comme une fenêtre sur la date de clôture ou la date de création. Le filtre porte sur hs_lastmodifieddate : une transaction créée l'an dernier et modifiée hier revient dans la synchronisation d'aujourd'hui, alors qu'une transaction clôturée hier et non modifiée depuis ne revient pas. Limite associée : l'API de recherche de HubSpot renvoie au maximum 10 000 enregistrements par fenêtre. Le connecteur découpe la fenêtre par dichotomie jusqu'à une minute, si bien qu'un workflow en masse ou un import CSV qui touche plus de 10 000 enregistrements dans la même minute laisse l'excédent non récupéré.
