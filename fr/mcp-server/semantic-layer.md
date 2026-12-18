---
description: >-
  Décrivez chaque compte connecté pour que votre assistant IA choisisse les bonnes données.
hidden: true
---

# Semantic Layer

***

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
