# Stratégies d'insertion des données

## Introduction

Quand vous synchronisez les données de vos plateformes sources vers votre data warehouse, une question de fond se pose : **comment les nouvelles données doivent-elles interagir avec les données existantes ?**

La réponse tient au choix de la **stratégie d'insertion** adaptée. Ce choix détermine si les données sont ajoutées, remplacées ou mises à jour, et il a des conséquences directes sur la qualité des données, les coûts de stockage et les capacités d'analyse.

Les trois stratégies d'insertion utilisées par QUANTI: sont les suivantes :

{% tabs %}
{% tab title="INSERT Mode" %}
* Ajouter les nouvelles données sans rien supprimer.

Cas d'usage : quand vous voulez garder une piste d'audit complète de chaque enregistrement tel qu'il a été ingéré, et que les doublons sont acceptables ou dédupliqués plus tard.

Avantages : simple, en ajout seul ; risque minimal de perte de données accidentelle.

Limites : peut produire des lignes en double, des besoins de stockage plus importants et une logique de déduplication en aval plus complexe.
{% endtab %}

{% tab title="REPLACE Mode" %}
* Supprimer les données existantes dans un périmètre défini, puis insérer les nouvelles données.

Cas d'usage : quand des partitions ou des plages entières (par exemple un jour, un mois) doivent être remplacées de façon atomique par des données rafraîchies.

Avantages : garantit que le périmètre visé ne contient que les données rafraîchies ; plus simple à raisonner pour les rafraîchissements par partition.

Limites : risque de perte de données si le remplacement est partiel ou incorrect ; peut être plus perturbant et demande de délimiter le périmètre avec soin.
{% endtab %}

{% tab title="UPSERT Mode" %}
* Mettre à jour les lignes existantes ou en insérer de nouvelles en fonction de la clé primaire.

Cas d'usage : quand les enregistrements doivent rester à jour sans dupliquer les entités identifiées par une clé primaire.

Avantages : préserve les lignes existantes tout en appliquant les mises à jour ; équilibre la préservation et l'exactitude des données.

Limites : demande une clé primaire définie et la prise en charge par le système cible ; peut être plus coûteux ou plus complexe que l'ajout seul.
{% endtab %}
{% endtabs %}

{% hint style="info" %}
QUANTI: sélectionne automatiquement la méthode d'insertion la plus adaptée pour chaque table de ses connecteurs. La méthode privilégiée est le **mode UPSERT**, qui offre le meilleur équilibre entre préservation des données et mises à jour. Cependant, selon la nature des données et les besoins métier, les méthodes **INSERT** ou **REPLACE** peuvent mieux convenir.
{% endhint %}

{% hint style="danger" %}
#### ⚠️ Point critique : impact sur les performances des tables de dimensions

Les tables de dimensions ne sont généralement PAS partitionnées (contrairement aux tables de faits). Les tables de dimensions historisées imposent donc de parcourir TOUTE la table pour trouver la dernière version de chaque entité, ce qui entraîne de fortes hausses du coût des requêtes et du stockage, et des performances dégradées.

Exemples de conséquences :

* Croissance de la taille de la table : 10 000 lignes → 500 000 lignes (50 changements/campagne/an)
* Lignes parcourues par les requêtes : 10 000 lignes → 500 000 lignes (50 fois plus cher)
* Exemple de coût mensuel : \~5 $ → \~250 $ (multiplié par 50)

Pourquoi cela ne touche pas les tables de faits :

* Les tables de faits sont partitionnées par date (`_quanti_date`) et les requêtes incluent généralement des filtres de date, si bien que l'élagage des partitions (partition pruning) réduit les données parcourues.
{% endhint %}

## Pourquoi c'est important

Comprendre les stratégies d'insertion est essentiel pour :

* Comprendre le comportement de vos données dans le temps
* Anticiper la façon dont les mises à jour et les corrections sont traitées
* Identifier les risques potentiels (doublons, perte de données, problèmes de performance)
* Prendre des décisions éclairées lors de la configuration de connecteurs personnalisés
* Résoudre efficacement les incohérences de données

## Ce que vous allez apprendre

Cette section explique en détail chaque méthode d'insertion, notamment :

* Le fonctionnement technique de chaque méthode
* Quand utiliser chaque méthode
* Les avantages et les limites
* Des exemples concrets avec des tables de faits et de dimensions
* L'impact sur les performances et les coûts du data warehouse
