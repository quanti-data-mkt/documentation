---
description: >-
  QUANTI: synchronise des pre-built reports pour simplifier l'analyse des
  données. Passons aux transformations.
hidden: true
---

# Semantic Layer

***

## Pourquoi des transformations pre-built ?

QUANTI: gère certaines transformations, toujours utiles pour 100 % de nos clients.

<figure><img src="../.gitbook/assets/Capture d’écran 2024-05-18 à 09.40.21.png" alt=""><figcaption></figcaption></figure>

## Comment

Ce chapitre traite de la **transformation** et du travail d'agrégation, aussi appelé [**RÉCONCILIATION**](../transformations/the-principle-of-reconciliation.md)**.** Cela est rendu possible grâce à :

* Une parfaite connaissance des spécificités des API des partenaires publicitaires, qui nous permet d'extraire correctement les données et de centraliser leur stockage dans des data warehouses dédiés à chaque client.
* Une méthode pour standardiser et harmoniser des données qui proviennent à l'origine de plateformes publicitaires différentes.
* Une méthode pour aligner les données de navigation (site-centric, par exemple Google Analytics 4) sur les données de campagne (ad-centric, par exemple Meta), afin d'automatiser le calcul des indicateurs clés de performance (par exemple le Return On Ads Spend).

<figure><img src="../.gitbook/assets/Capture d’écran 2024-05-15 à 10.38.14.png" alt=""><figcaption><p>Réconciliation = champs calculés automatiques</p></figcaption></figure>

L'idée générale de cette étape de transformation est de rendre les données plus digestes et plus exploitables pour la visualisation, l'analyse et la prise de décision.

## Pre-built reports

{% content-ref url="../transformations/pre-built-tables/ads_import.md" %}
[ads\_import.md](../transformations/pre-built-tables/ads_import.md)
{% endcontent-ref %}

{% content-ref url="../transformations/pre-built-tables/ads_import_conv.md" %}
[ads\_import\_conv.md](../transformations/pre-built-tables/ads_import_conv.md)
{% endcontent-ref %}

{% content-ref url="../transformations/pre-built-tables/quanti_ids.md" %}
[quanti\_ids.md](../transformations/pre-built-tables/quanti_ids.md)
{% endcontent-ref %}

## Décrire un compte connecté

Deux champs, dans l'onglet **Reports** de tout compte connecté. Ils sont lus par votre assistant IA (par le serveur MCP), pas par le pipeline : rien ne change dans vos données si vous les laissez vides, mais les réponses que vous obtenez, elles, changent.

### account\_description : ce que contient ce compte connecté

Une phrase qui décrit ce que ce compte précis apporte : quel périmètre, quel marché, quelle marque.

**Où le trouver**

Connecteur → onglet **Reports** → _Description_, en haut de la page. Il est enregistré par compte connecté, pas par connecteur.

**Pourquoi c'est important**

Quand un projet compte plusieurs comptes du même connecteur (deux comptes Google Ads, un par pays, ou trois Google Sheets), l'assistant n'a aucun moyen de les distinguer sans ce champ. Si on lui demande « les dépenses du mois dernier », il en choisit un, et le chiffre paraît tout à fait plausible alors qu'il porte sur le mauvais périmètre. Laissé vide, l'erreur est silencieuse ; renseigné, elle ne peut pas se produire.

### account\_purpose : à quoi sert ce compte

Ce à quoi servent les données : quelle décision, quel reporting, quelle équipe.

**Où le trouver**

Connecteur → onglet **Reports** → _Purpose_, juste sous la description.

**Pourquoi c'est important**

La description dit ce que les données _sont_, le champ Purpose dit ce à quoi elles _servent_. C'est ce second champ qui permet à l'assistant de choisir entre deux comptes qui contiennent des données similaires mais répondent à des questions différentes : un compte paid media alimenté pour l'arbitrage budgétaire, et un second conservé pour le rapprochement des factures.
