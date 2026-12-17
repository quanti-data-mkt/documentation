# Data Refresh

**Data Refresh** est la fonctionnalité de planification de QUANTI:, qui vous permet de programmer et d'automatiser le lancement récurrent de vos synchronisations de données.

Avec l'offre Free, les synchronisations doivent être déclenchées manuellement. À partir de l'offre Pro, Data Refresh les automatise selon une planification quotidienne. L'offre Enterprise étend cette possibilité à une planification horaire.

| Offre | Data Refresh |
|---|---|
| Free | Manuel uniquement |
| Pro | Quotidien |
| Growth | Quotidien |
| Expert | Quotidien |
| Enterprise | Quotidien ou horaire |

### sync_schedule — Choisir l'heure de lancement de votre synchronisation

Définit l'heure de la journée à laquelle Data Refresh lance ce connecteur, ce qui détermine ce que sa source contient déjà au moment où il la lit.

**Où le trouver**

Dans l'onglet Sync du connecteur, à côté de la fréquence. Pour la choisir, ouvrez les connecteurs qui alimentent celui-ci et relevez l'heure de fin de leurs dernières exécutions dans leur historique d'exécution : votre synchronisation doit démarrer après la plus tardive d'entre elles, et non à la même heure.

**Pourquoi c'est important**

Laisser tous les connecteurs sur la même heure par défaut. C'est sans conséquence tant que chacun lit une plateforme externe, mais tout connecteur qui lit une table écrite par un autre la lira alors en plein rafraîchissement. Il ne renvoie aucune ligne, l'exécution se termine au vert et rien n'est signalé : une source vide et une source sans nouveauté se ressemblent en tout point. Mesuré sur un push reverse qui lisait une vue du data warehouse à 03:00, alors que la table des commandes qu'il joint finissait de se charger à 03:13 et la table des marges à 06:40. Quatre nuits de suite ont renvoyé zéro, et 45 événements d'achat n'ont jamais été envoyés à la plateforme publicitaire. Les mêmes fenêtres rejouées à la main à 07:00 les ont envoyés sans un seul rejet.
