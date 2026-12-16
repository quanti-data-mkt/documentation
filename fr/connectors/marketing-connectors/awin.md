---
title: Awin connector
lead: ''
date: 2020-11-16T12:59:39.000Z
lastmod: 2020-11-16T12:59:39.000Z
draft: false
images: []
menu:
  docs:
    parent: prologue
weight: 110
toc: true
description: 'Connectez Awin à QUANTI: en suivant notre guide de configuration.'
---

# Awin

<a href="https://dbdiagram.io/e/682706f31227bdcb4e9d14aa/682707e41227bdcb4e9d3d4d" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>

***

## <mark style="background-color:blue;">Prérequis</mark>

Pour connecter Awin à QUANTI:, il vous faut un compte [Awin](https://www.awin.com/fr?utm_source=quanti.io\&utm_medium=partnership) avec un accès à l'API.

***

## <mark style="background-color:blue;">Instructions de configuration</mark>

### Trouvez le jeton d'API

1. Connectez-vous à votre [compte Awin](https://www.awin.com/fr?utm_source=quanti.io\&utm_medium=partnership\&utm_campaign=awin_connector).
2.  Dans l'angle supérieur droit, cliquez sur le nom de votre profil, puis sélectionnez API Credentials.\
    <br>

    <figure><img src="../../.gitbook/assets/awin1.png" alt="Chemin d'accès à la clé API dans l'interface d'Awin" width="327"><figcaption><p>Chemin d'accès à la clé API dans l'interface d'Awin</p></figcaption></figure>


3. Dans le champ **Password**, saisissez votre mot de passe de connexion.
4.  Cliquez sur  « **Show my API token** »\
    <br>

    <figure><img src="../../.gitbook/assets/awin2.png" alt=""><figcaption></figcaption></figure>


5. Conservez et enregistrez votre jeton d'API. Vous en aurez besoin dans QUANTI: pour configurer votre connecteur

### Trouvez l'Advertiser ID

1. Dans l'angle supérieur droit, lorsque vous survolez l'onglet Dashboard, la liste de vos comptes s'affiche
2.  Les numéros entre parenthèses sont les Advertiser ID dont vous avez besoin.\
    <br>

    <figure><img src="../../.gitbook/assets/awin3.png" alt="Chemin d'accès pour trouver l'Advertiser ID"><figcaption><p>Chemin d'accès pour trouver l'Advertiser ID</p></figcaption></figure>


3. Veillez à conserver l'**Advertiser ID** en lieu sûr, car il est nécessaire pour configurer votre connecteur dans QUANTI:.

### Terminez la configuration dans QUANTI:

1. Dans le formulaire de configuration du connecteur, saisissez le nom de votre choix.
2. Saisissez le jeton d'API trouvé à l'étape 1.
3. Saisissez les Advertiser ID trouvés à l'étape 2. Vous pouvez ajouter tous vos identifiants, séparés par des virgules.
4. Cliquez sur Save & Test. QUANTI: prend ensuite le relais et synchronise vos données Awin.

***

## <mark style="background-color:blue;">Pre-built reports</mark>

* **transactions\_import :** enregistrements détaillés des transactions, avec les données de commission et de vente.
* **stats\_by\_creative\_import :** statistiques synthétisées par élément créatif.
* **stats\_by\_publisher\_import :** statistiques synthétisées par éditeur.

***

<a href="https://dbdiagram.io/e/682706f31227bdcb4e9d14aa/682707e41227bdcb4e9d3d4d" class="button primary" data-icon="table-tree">Pre-built reports et définitions  </a>
