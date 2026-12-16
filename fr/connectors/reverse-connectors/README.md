---
description: 'Comment les connecteurs reverse de QUANTI: envoient les données de votre data warehouse vers les plateformes publicitaires et analytics'
---

# Connecteurs reverse

Un connecteur reverse envoie des données **depuis** votre data warehouse **vers** une plateforme : une audience vers Google Ads ou Meta, des conversions vers Google Ads, des événements vers un Meta Pixel, des données vers Adobe Analytics. C'est l'inverse d'un connecteur classique, qui fait entrer des données **dans** votre data warehouse.

## Comment fonctionne un push

Chaque connecteur reverse propose un ou plusieurs **pushs**. Un push comporte :

* une **source** : une table ou une vue de votre data warehouse ;
* un **mapping** : quelle colonne de la source alimente quel champ de la destination (e-mail, téléphone, valeur de conversion…) ;
* un **mode de synchronisation**, fixé par le push lui-même et affiché sur sa carte : il détermine ce que chaque synchronisation envoie.

Les pushs s'exécutent avec le connecteur : selon la planification **Auto-sync**, ou à la demande avec **Sync now**.

## Deux familles de pushs

Les pushs se répartissent en deux familles, qui ne se comportent pas de la même façon. Le mode de synchronisation affiché sur la carte du push indique à laquelle il appartient.

### Les pushs qui maintiennent une destination synchronisée : Mirror, Add only, Remove only

Le push **crée un objet** sur la plateforme et le maintient aligné sur votre source : par exemple une liste Customer Match dans Google Ads ou une Custom Audience dans Meta.

* **À la première synchronisation**, QUANTI: crée la destination sous le **Destination name** du push. Choisissez un nom qui n'est pas déjà utilisé dans le compte publicitaire : QUANTI: adopte une destination existante portant le même nom et écrit dedans.
* QUANTI: **conserve un instantané** de ce qui a été envoyé. Chaque synchronisation suivante compare la source à cet instantané et n'envoie **que les différences**.
* La destination est ensuite **suivie par son identifiant**. Vous pouvez la renommer sur la plateforme, la synchronisation continue de fonctionner. Dans QUANTI:, le Destination name est **verrouillé après la première synchronisation** : le modifier ne renommerait plus rien sur la plateforme.

| Mode de synchronisation | Ce que chaque synchronisation envoie |
| --- | --- |
| Mirror | les lignes ajoutées à la source et retirées de la source depuis la dernière synchronisation |
| Add only | les lignes ajoutées à la source depuis la dernière synchronisation, jamais de retrait |
| Remove only | les lignes retirées de la source depuis la dernière synchronisation, jamais d'ajout |

Un push utilise **Add only** pour envoyer des événements plutôt que pour maintenir une destination : **Google Analytics 4 - Custom event**. Il ne crée rien sur la plateforme ; l'instantané garantit seulement que chaque événement est envoyé une seule fois, puisque GA4 compte chaque événement qu'il reçoit. Voir [Google Analytics 4 (Reverse)](google-analytics-4-reverse.md#each-custom-event-is-sent-once).

### Les pushs qui envoient des événements : Insert

Le push **alimente un objet que vous possédez déjà** : une action de conversion dans Google Ads, un Meta Pixel, une source de données Adobe. Rien n'est créé et rien n'est supprimé sur la plateforme.

Selon la façon dont la source est configurée, une synchronisation envoie soit **toutes les lignes** de la source, soit uniquement les lignes ajoutées depuis la dernière synchronisation. Si votre source conserve les mêmes événements d'un jour à l'autre, les mêmes événements sont renvoyés à chaque synchronisation : vérifiez comment la plateforme traite un événement qu'elle a déjà reçu.

## Resynchronisation complète

Comme un push Mirror ou Add only n'envoie que les différences, une destination incomplète sur la plateforme ne se remplit pas d'elle-même : les synchronisations suivantes continuent d'envoyer les changements du jour. Cela se produit lorsque la destination est supprimée sur la plateforme puis recréée par QUANTI:, ou lorsqu'une synchronisation antérieure n'a pas pu la livrer en entier. La solution consiste à renvoyer une fois la source entière.

### reverse_resync : Full resync

Envoie une fois toutes les lignes de la source à la plateforme, au lieu des seuls changements depuis la dernière synchronisation, pour reconstruire une destination qui contient beaucoup moins de données sur la plateforme que dans votre data warehouse.

**Où le trouver**

Sur chaque carte de push de l'onglet Mapping, sous Active. Il est utilisable sur les pushs Mirror et Add only une fois la première synchronisation effectuée ; d'ici là il est grisé, puisque rien n'a encore été envoyé. Il reste grisé sur les pushs Insert, qui ne gardent aucune trace de ce qu'ils ont envoyé, sur les pushs Remove only, où une resynchronisation n'enverrait que des ajouts que le mode ignore, et sur les pushs Google Analytics 4, où chaque événement serait compté deux fois (survolez le bouton pour voir pourquoi). L'action lance une synchronisation immédiatement, et elle est refusée tant qu'une synchronisation est en cours.

**Pourquoi c'est important**

Supprimer la destination sur la plateforme (une audience dans le compte publicitaire, par exemple) et s'attendre à ce que QUANTI: la reconstruise. À la synchronisation suivante, QUANTI: en crée une nouvelle sous le même nom, mais ne lui envoie que les changements du jour : elle reste presque vide alors que chaque synchronisation s'affiche comme réussie. Lancez un Full resync une fois qu'elle a été recréée. Notez qu'une resynchronisation complète ne supprime jamais rien : les lignes qui ont quitté votre source depuis la dernière synchronisation restent sur la plateforme jusqu'à ce que vous les y supprimiez.
