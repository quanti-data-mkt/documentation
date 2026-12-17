---
description: 'Connectez Criteo à QUANTI: en suivant notre guide de configuration.'
---

# Criteo

<a href="https://dbdiagram.io/e/67aa0d57263d6cf9a0a4115e/67aa17c7263d6cf9a0a58734" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Criteo à QUANTI:, vous devez avoir accès à un compte [Criteo](https://marketing.criteo.com/).

#### Trouver le Client ID et le Client Secret <a href="#findclientidandclientsecret" id="findclientidandclientsecret"></a>

1. Connectez-vous à votre [compte Criteo](https://www.criteo.com/login/).
2. [Créez votre organisation](https://developers.criteo.com/retail-media/docs/create-your-organization).
3. Cliquez sur **Create a new app** pour créer une application.
4.  Sélectionnez une **Authentication Method**.

    > REMARQUE : ce choix ne peut plus être modifié une fois envoyé.
5.  Choisissez le **Service**.

    > REMARQUE : ce choix ne peut plus être modifié une fois envoyé.
6.  Dans la section **Authorization**, réglez chaque option de domaine sur le niveau d'accès Read ou supérieur. Cliquez sur **Save**.

    > REMARQUE : chaque domaine exige au minimum un accès Read pour que la connexion aboutisse. Ce choix ne peut plus être modifié une fois envoyé.
7.  Faites défiler jusqu'au milieu de la page et cliquez sur **Create API key**.

    > REMARQUE : le fichier contenant le Client ID et le Client Secret ne sera chargé _qu'une seule_ _fois_. Vous en aurez besoin pour configurer le connecteur. Téléchargez et enregistrez le fichier.
8. Cliquez sur le bouton Copy pour copier le lien. Vous devez envoyer ce lien à l'administrateur de votre compte.
9. Appelez le point d'entrée (endpoint) portfolio avec vos identifiants pour vérifier que vous avez désormais accès aux comptes.
10. (Facultatif) (Pour les annonceurs, les marques ou les éditeurs) Cliquez sur le lien partagé et choisissez **Portfolio access**.

    > REMARQUE : pour en savoir plus, consultez la [Onboarding Checklist](https://developers.criteo.com/marketing-solutions/docs/onboarding-checklist) et la documentation [Authorization requests](https://developers.criteo.com/retail-media/docs/authorization-requests) de Criteo.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

* Connector information
  1. Nommez votre connecteur
     1. Connector Name : nommez votre connecteur. Ce nom doit être unique.
     2. Dataset ID : définissez l'identifiant du dataset. Il ne doit pas encore exister, car il sera créé et les données y seront envoyées.
  2. Connector information
     1. Client ID et Client secret récupérés en suivant les étapes ci-dessus.
     2. Sélectionnez le code de la devise dans le menu déroulant Currency.
     3. Sélectionnez le Report Timezone.
  3. Advertiser ID(s)
     1. Cliquez sur + Add an advertiser et sélectionnez celui ou ceux que vous souhaitez synchroniser.
* Select queries : vous pouvez sélectionner les requêtes prédéfinies que vous souhaitez synchroniser.

***

## <mark style="background-color:blue;">Pre-built reports</mark>

* AdSet Stats Report : performance publicitaire au niveau de l'adset (**Impressions, Clicks, Spend**)
* AdSet Transactions Report : performance de conversion au niveau de l'adset (**Transaction ID, amount**)

***

<a href="https://dbdiagram.io/e/682704361227bdcb4e9c9d5b/6827045e1227bdcb4e9ca579" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>
