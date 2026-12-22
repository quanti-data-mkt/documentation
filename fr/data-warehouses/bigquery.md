---
title: Big Query Data Warehouse setup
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
description: >-
  Comment donner des droits à un compte de service dans GCP. Connectez
  QUANTI: à Google Cloud Platform en suivant notre guide de configuration.
---

# Configurer GCP

***

Lors de la création d'un projet non managé par QUANTI: (c'est-à-dire un projet pour lequel vous disposez déjà d'un data warehouse), il est nécessaire d'autoriser un compte de service qui déposera les données dans votre data warehouse.

{% hint style="warning" %}
QUANTI: n'a besoin d'accéder à votre GCP que pour y déposer les données que vous avez demandées. Le compte de service que nous utiliserons ne recevra que le niveau d'autorisations nécessaire pour utiliser le service BigQuery.
{% endhint %}

## Prérequis

Pour connecter QUANTI: à Google Cloud Platform (GCP), vous avez besoin d'un compte [GCP](https://cloud.google.com/gcp).

***

## Instructions de configuration

### 1. Création du projet

Lorsque vous créez un nouveau projet non managé, vous devez indiquer l'identifiant du projet Google Cloud Platform. Vous le trouverez en cliquant dans le champ de sélection situé dans l'en-tête de votre interface Google Cloud Platform. Saisissez l'identifiant de votre projet dans le champ prévu à cet effet dans l'interface de QUANTI:.

<figure><img src="../.gitbook/assets/bigquery1.png" alt="Identifiant du projet dans l'interface BigQuery" width="563"><figcaption><p>Identifiant du projet dans l'interface BigQuery</p></figcaption></figure>

### 2. Configuration du compte de service

Une fois la création terminée, vous êtes redirigé vers le tableau de bord du projet. À votre arrivée, une fenêtre s'ouvre et donne les instructions pour continuer : "Add the Service Account to your IAM Project".

1.  Allez dans le produit IAM & Admin de l'interface GCP. Cliquez sur l'icône Menu < IAM & Admin < IAM\
    <br>

    <figure><img src="../.gitbook/assets/bigquery2.png" alt="Accès à l'interface IAM de BigQuery" width="375"><figcaption><p>Accès à l'interface IAM de BigQuery</p></figcaption></figure>


2.  Cliquez sur le bouton GRANT ACCESS.\
    <br>

    <figure><img src="../.gitbook/assets/bigquery3.png" alt="Bouton &#x22;Grant Access&#x22; de l'interface BigQuery"><figcaption><p>Bouton "Grant Access" de l'interface BigQuery</p></figcaption></figure>


3. Copiez-collez l'adresse e-mail du compte de service, attribuez les rôles demandés et cliquez sur Save :
4. Dans l'interface de QUANTI:, cliquez sur le bouton Check pour lancer les tests de connexion.
