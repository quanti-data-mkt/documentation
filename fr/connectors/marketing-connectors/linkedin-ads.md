---
description: 'Connectez Linkedin Ads à QUANTI: en suivant notre guide de configuration.'
---

# Linkedin Ads

<a href="https://dbdiagram.io/e/682b4daf1227bdcb4eff888a/682b4fa51227bdcb4effdd6c" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Prérequis

Avant de connecter LinkedIn Ads à QUANTI:, assurez-vous de disposer des éléments suivants :

* **Accès à LinkedIn Campaign Manager** : vous devez avoir accès à un compte [LinkedIn Campaign Manager](https://www.linkedin.com/campaignmanager/accounts) avec les autorisations appropriées
* **Rôle Account Manager ou Campaign Manager** : des autorisations suffisantes pour autoriser des applications tierces et accéder aux données de campagne
* **Campagnes actives** : au moins un compte LinkedIn Ads comportant des campagnes (passées ou actives)

***

## Instructions de configuration

{% stepper %}
{% step %}
#### Autorisez la connexion LinkedIn

* Cliquez sur **Connect to LinkedIn Ads**
* Vous êtes redirigé vers la page d'autorisation de LinkedIn
* Connectez-vous avec les identifiants de votre compte LinkedIn (celui qui a accès à Campaign Manager)
* Vérifiez et acceptez les autorisations demandées pour permettre à QUANTI: d'accéder à vos données LinkedIn Ads
* Cliquez sur **Allow** pour accorder l'accès
{% endstep %}

{% step %}
#### Configurez le connecteur

* **Connector Name** : saisissez un nom unique pour ce connecteur (par exemple "LinkedIn Ads - North America Campaigns")
* **Dataset ID** : définissez l'identifiant du dataset BigQuery où les données seront stockées (il sera créé automatiquement s'il n'existe pas)
{% endstep %}

{% step %}
#### Sélectionnez les comptes

* Passez en revue la liste des comptes LinkedIn Ads accessibles avec vos identifiants
* Sélectionnez le ou les comptes que vous souhaitez synchroniser
* Vous pouvez connecter plusieurs comptes en créant des connecteurs distincts
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Sélectionnez les pre-built reports

* Passez en revue les pre-built reports disponibles (voir la section ci-dessous pour le détail)
* Toutes les tables sont sélectionnées par défaut : vous pouvez désélectionner celles dont vous n'avez pas besoin
* Configurations recommandées :
  * **Configuration de base** : historiques Account, Campaign et Creative, plus les tables de performance principales
  * **Configuration avancée** : ajoutez les tables de répartition démographique pour l'analyse d'audience
* Cliquez sur **Next**
{% endstep %}

{% step %}
#### Terminez la configuration

* Définissez une fréquence de synchronisation et une fenêtre de rattrapage (lookback window)
* Pour la première synchronisation, vous disposez des options suivantes :
  * Activer la synchronisation automatique, pour des synchronisations récurrentes selon vos paramètres, en cliquant sur l'interrupteur
  * Lancer une récupération de l'historique en choisissant les dates souhaitées dans l'onglet des données historiques
  * Lancer immédiatement une synchronisation manuelle en cliquant sur le bouton **Sync now**
* Attendez la fin de la synchronisation, puis rendez-vous dans votre data warehouse pour vérifier que les tables sont alimentées
* Consultez le tableau de bord du connecteur pour connaître le statut de la synchronisation et les éventuelles erreurs
{% endstep %}
{% endstepper %}

***

## Pre-built reports

### Tables de dimensions

Ces tables suivent la structure et la configuration de votre compte LinkedIn Ads. Elles donnent du contexte à l'analyse de performance et permettent de constituer des pistes d'audit.

* **Account History** : configuration au niveau du compte, avec la devise, le type de compte, les préférences de notification (optimisation de campagne, approbation ou rejet des créations, alertes de fin de campagne), les statuts de diffusion et le suivi des versions. Indispensable pour gérer plusieurs comptes et comprendre les réglages de compte qui influent sur la diffusion des campagnes.
* **Campaign Group History** : informations sur les groupes de campagnes (auparavant appelés campagnes), avec le nom, le statut, les statuts de diffusion, les dates de début de la période de diffusion, les horodatages de création et de modification avec leur auteur, les types de campagnes autorisés, l'indicateur de test et le statut de backfill. Les groupes de campagnes réunissent plusieurs campagnes sous un budget et un objectif communs, ce qui permet une analyse au niveau du portefeuille.
* **Campaign History** : configuration complète des campagnes, avec la référence du compte, le rattachement au groupe de campagnes, les réglages d'expansion d'audience, le budget quotidien (montant et devise), le format de campagne, le type d'objectif (notoriété de la marque, visites du site web, engagement, vues de vidéo, génération de leads, conversions sur le site web, candidatures), la locale (pays et langue), le type de cible d'optimisation, la stratégie de rythme de diffusion, le mode de sélection des créations, le type de coût, les statuts de diffusion, le statut, le type de campagne, le coût unitaire, la période de diffusion, les réglages de diffusion hors site, les restrictions d'éditeurs, et une piste d'audit complète avec les horodatages de création et de modification. Table centrale pour comprendre la stratégie de campagne et l'évolution de la configuration.
* **Creative History** : détail de chaque création, avec les références du compte et de la campagne, la référence du contenu, les horodatages de création et de modification avec leur auteur, les motifs de suspension de diffusion, le statut de diffusion et le statut souhaité. Suit le cycle de vie des créations publicitaires, de la création à la diffusion en passant par l'approbation. Indispensable pour analyser la performance des créations et savoir lesquelles sont actives.

### Tables de référence (dimensions)

Ces tables de référence standardisées fournissent des données de classification démographique et de ciblage à joindre aux tables de performance.

* **Job Function** : taxonomie standardisée des fonctions professionnelles LinkedIn, avec l'identifiant de la fonction, le nom en anglais et le nom localisé. Sert au ciblage et au reporting par rôle professionnel (par exemple Accounting, Engineering, Marketing, Sales). Indispensable pour l'analyse d'audience B2B et pour savoir quelles fonctions répondent le mieux aux campagnes.
* **Industries** : classification standardisée des secteurs d'activité de LinkedIn, avec l'identifiant du secteur, le nom en anglais et le nom localisé. Couvre tous les secteurs LinkedIn, de la technologie à la santé en passant par la finance. Essentielle pour analyser la performance des campagnes par secteur ciblé et optimiser par secteur.
* **Job Title** : référentiel complet des intitulés de poste LinkedIn, avec l'identifiant de l'intitulé, le nom, la catégorie (par exemple C-level, Director, Manager, Entry level), le niveau hiérarchique (classement numérique) et le nom localisé. Permet d'analyser finement quels niveaux hiérarchiques et quels intitulés précis donnent les meilleurs résultats de campagne.
* **Geo Location** : données de référence géographiques, avec l'identifiant du lieu, le type de lieu (pays, région, ville), le nom en anglais et le nom localisé. Sert au ciblage géographique et à l'analyse de performance par lieu. Permet de comparer les performances régionales et de répartir le budget par lieu.
* **Organization** : profils des organisations (entreprises) LinkedIn, avec l'identifiant de l'organisation, le nom localisé, le nom en anglais, le nom personnalisé (URL personnalisée), l'URL du logo et l'URL localisée du site web. Se relie aux données démographiques d'entreprise des membres dans les tables de performance, ce qui permet l'analyse en account-based marketing et de savoir quelles entreprises interagissent avec vos annonces.

### Tables de métriques

Ces tables contiennent des métriques de performance agrégées à différents niveaux. Elles constituent la base de l'analyse et de l'optimisation des campagnes.

* **Ad Analytics by Creative** : métriques de performance quotidiennes agrégées par création, avec les impressions, les clics, le coût, les métriques d'engagement (mentions J'aime, commentaires, partages, abonnements), les métriques vidéo (vues, lectures complètes, démarrages), les métriques de conversion (leads, autres conversions), le taux de clics, le coût par clic, le coût par impression, les métriques virales (impressions virales, clics viraux, engagement viral) et des métriques propres à LinkedIn comme les ouvertures et les envois de formulaires de leads. Indispensable pour optimiser la performance des créations et savoir lesquelles donnent les meilleurs résultats.
* **Ad Analytics by Creative with Conversion Breakdown** : performance au niveau de la création, avec une répartition détaillée par type de conversion. Contient toutes les métriques statistiques des créations ainsi que des données propres aux conversions : identifiant de la conversion, nom de la conversion, type de conversion, valeur de conversion, conversions post-clic, conversions post-affichage et taux de conversion. Essentielle pour comprendre le ROI par action de conversion et optimiser les campagnes vers des objectifs précis comme les envois de formulaires, les téléchargements ou les achats.
* **Ad Analytics by Campaign** : métriques de performance au niveau de la campagne, agrégées sur toutes les créations et tous les groupes d'annonces. Inclut les impressions, les clics, le coût, l'engagement, les métriques vidéo, les conversions, les métriques d'efficacité (CTR, CPC, CPM), les métriques virales et les événements de conversion propres à LinkedIn (envois de formulaires de leads, abonnements, actions sur le site web). Donne une vue d'ensemble de la performance des campagnes pour la gestion du budget et les décisions d'optimisation stratégique.

### Tables de répartition démographique

Ces tables segmentent la performance selon les dimensions démographiques professionnelles de LinkedIn. Elles permettent de mieux connaître l'audience et d'optimiser le ciblage.

* **Ad Analytics by Member Company** : performance des campagnes segmentée par l'entreprise où travaillent les membres LinkedIn. Inclut toutes les métriques de performance standard ainsi que l'identifiant de l'entreprise du membre (lié à la table Organization). Indispensable pour l'account-based marketing, l'identification des entreprises à forte valeur et l'optimisation du ciblage sur des organisations précises. Permet des analyses comme « quelles entreprises génèrent le plus de leads » ou « quel est notre CPL pour les entreprises du Fortune 500 ».
* **Ad Analytics by Member Company Size** : performance des campagnes ventilée par tranche de taille d'entreprise (1-10, 11-50, 51-200, 201-500, 501-1000, 1001-5000, 5001-10000, 10001+ salariés, indépendants). Indique si vos campagnes fonctionnent mieux auprès des PME, des entreprises de taille intermédiaire ou des grands comptes. Essentielle pour optimiser les stratégies de ciblage et la répartition du budget par segment de taille d'entreprise.
* **Ad Analytics by Member Country** : performance des campagnes segmentée par pays des membres LinkedIn. Inclut toutes les métriques de performance ainsi que le pays du membre (lié à la table Geo). Permet l'analyse géographique de la performance, l'identification des marchés les plus performants et l'optimisation de la stratégie de localisation. Indispensable pour les campagnes internationales et la planification de l'expansion sur de nouveaux marchés.
* **Ad Analytics by Member Industry** : performance des campagnes ventilée par secteur d'activité des membres LinkedIn (lié à la table de référence Industries). Montre quels secteurs sont les plus engagés et les plus rentables. Essentielle pour les campagnes B2B qui ciblent des secteurs précis et pour comprendre les tendances de performance entre secteurs.
* **Ad Analytics by Member Job Function** : performance des campagnes segmentée par fonction professionnelle (liée à la table de référence Job Function). Identifie les fonctions (par exemple Marketing, Sales, IT, HR) qui répondent le mieux à vos campagnes. Indispensable pour optimiser le ciblage par rôle et comprendre les comportements d'achat par fonction.
* **Ad Analytics by Member Job Title** : performance des campagnes ventilée par intitulé de poste précis (lié à la table de référence Job Title). Donne une vision fine des intitulés et des niveaux hiérarchiques qui donnent les meilleurs résultats. Permet d'optimiser précisément le ciblage des décideurs et d'analyser l'engagement par niveau de carrière.
* **Ad Analytics by Member Region** : performance des campagnes segmentée par région géographique à l'intérieur des pays (par exemple Californie, Ontario, Bavière). Plus fine que l'analyse par pays, utile pour les campagnes régionales et pour comprendre les tendances de performance infranationales. Permet des stratégies d'optimisation et de répartition du budget propres à chaque région.

***

<a href="https://dbdiagram.io/e/682b4daf1227bdcb4eff888a/682b4fa51227bdcb4effdd6c" class="button primary" data-icon="table-tree">Pre-built reports et définitions</a>

***

## Dépannage

<details>

<summary>Problèmes de connexion</summary>

* Vérifiez que votre compte LinkedIn a accès à Campaign Manager
* Vérifiez que vous disposez des autorisations appropriées (rôle Account Manager ou Campaign Manager)
* Assurez-vous que votre compte n'est ni suspendu ni restreint
* Essayez de déconnecter puis de reconnecter l'autorisation LinkedIn
* Vérifiez que vous utilisez le bon compte LinkedIn, celui qui a accès aux comptes publicitaires souhaités

</details>

<details>

<summary>Données manquantes</summary>

* Les données de campagne et de création nécessitent que les campagnes aient été actives et diffusées
* Les répartitions démographiques peuvent être limitées pour les campagnes à petite audience (protection de la vie privée)
* Les données de conversion nécessitent une implémentation correcte du LinkedIn Insight Tag
* Les données historiques dépendent de la date de création des campagnes et du début de leur diffusion
* Les données de référence (fonctions, secteurs, intitulés de poste) sont standardisées par LinkedIn et peuvent ne pas inclure toutes les variantes

</details>

<details>

<summary>Écarts de métriques</summary>

* De légères différences entre LinkedIn Campaign Manager et les données QUANTI: peuvent apparaître pour les raisons suivantes :
  * Différences de fuseau horaire (LinkedIn utilise l'heure du Pacifique)
  * Moment de l'agrégation des données
  * Conversions de devises
  * Calcul différent des métriques virales
* La somme des répartitions démographiques correspond aux totaux de campagne, mais un même membre peut être compté dans plusieurs segments démographiques

</details>

<details>

<summary>Besoin d'aide ?</summary>

Contactez le support QUANTI: à l'adresse [support@quanti.io](mailto:support@quanti.io) ou consultez notre documentation complète sur [https://docs.quanti.io](https://docs.quanti.io/)

</details>
