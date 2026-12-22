# Créer et partager un tableau de bord

***

## Comment ça marche

Dans QUANTI:, les tableaux de bord sont **générés par IA**, par votre propre assistant IA connecté à QUANTI: par le [serveur MCP](../mcp-server/mcp-set-up.md). QUANTI: ne fournit pas l'assistant. Vous décrivez ce que vous voulez voir (les métriques, la période, la mise en page) et votre assistant construit le tableau de bord pour vous. En coulisses, chaque tableau de bord est une spécification déclarative qui relie des requêtes SQL à des blocs visuels. Vous n'écrivez jamais de HTML ni de JavaScript.

Chaque tableau de bord :
- exécute ses requêtes **en direct** sur votre data warehouse à l'ouverture
- affiche toujours des **données à jour** (fenêtres temporelles relatives, et non des plages de dates figées)
- est accessible par une **URL permanente** que vous pouvez partager avec votre équipe

***

## Créer un tableau de bord

Pour créer un tableau de bord, ouvrez votre assistant IA (avec le serveur MCP QUANTI: connecté) et décrivez ce que vous voulez :

> *« Crée un tableau de bord qui montre la performance de nos Meta Ads sur les 30 derniers jours (dépenses, CPC, CTR et ROAS), avec un graphique de tendance quotidienne et un tableau de répartition par campagne. »*

L'assistant va :
1. Identifier les tables pertinentes dans votre data warehouse
2. Estimer le coût des requêtes avant de construire
3. Générer le tableau de bord et renvoyer son URL

Vous pouvez demander des modifications à tout moment : l'assistant met à jour le tableau de bord existant au lieu d'en créer un nouveau, ce qui conserve son URL et ses paramètres de partage.

{% hint style="info" %}
Plus votre demande est précise, meilleur est le résultat. Indiquez les métriques qui vous intéressent, la période et la façon dont vous voulez regrouper les données (par campagne, par canal, par jour…).
{% endhint %}

***

## Structure d'un tableau de bord

Un tableau de bord est organisé en **pages** (onglets). Chaque page contient des **blocs** disposés verticalement.

### Types de blocs

**Cartes KPI**

Affichent une seule métrique clé, avec en option une comparaison à la période précédente et une courbe de tendance (sparkline). À placer de préférence en haut de page, pour les 3 ou 4 chiffres les plus importants.

**Graphiques**

Visualisent les tendances et les comparaisons. Types de graphiques disponibles : courbe, aires, barres, barres empilées, secteurs, anneau, nuage de points. Les graphiques utilisent par défaut des fenêtres temporelles relatives, pour rester à jour.

**Tableaux**

Affichent des données détaillées ligne par ligne, avec tri et filtrage en option. Les colonnes peuvent être mises en forme en nombres, pourcentages, devises ou badges.

**Grilles de cartes**

Affichent une carte par ligne de données : utile pour les vues catalogue, les fiches de score de campagne ou tout classement où chaque élément mérite son propre bloc visuel. Les cartes peuvent contenir des images, des badges de statut à code couleur et plusieurs métriques.

**Blocs éditoriaux**

Ajoutez du contexte à votre tableau de bord avec des titres, du texte (markdown), des encadrés (info, succès, avertissement, erreur) et des séparateurs.

***

## Fenêtres temporelles

Les tableaux de bord utilisent toujours des **fenêtres temporelles relatives** : les données sont calculées par rapport à aujourd'hui à chaque ouverture du tableau de bord. Un tableau de bord construit aujourd'hui affichera donc toujours les bons « 30 derniers jours » dans six mois, sans aucune mise à jour manuelle.

Si vous avez besoin d'une période fixe (par exemple « janvier 2026 uniquement »), demandez-le explicitement à la création du tableau de bord.

***

## Partage et autorisations

Les tableaux de bord peuvent être partagés avec n'importe quel membre de votre espace de travail QUANTI:. Seul le **propriétaire** du tableau de bord peut gérer le partage.

Pour partager un tableau de bord, demandez à votre assistant IA :

> *« Partage le tableau de bord [nom ou URL] avec user@example.com en tant que lecteur. »*

Deux rôles sont disponibles :

| Rôle | Peut consulter | Peut modifier |
|---|:---:|:---:|
| Lecteur | ✅ | ❌ |
| Éditeur | ✅ | ✅ |

La personne invitée reçoit une notification sur sa page d'accueil QUANTI:. Elle n'a pas besoin d'être membre du projet, seulement membre de l'espace de travail.

{% hint style="warning" %}
Partager un tableau de bord ne donne pas accès au data warehouse sous-jacent. Le tableau de bord affiche uniquement des résultats de requêtes déjà calculés.
{% endhint %}

***

## Modifier un tableau de bord

Pour mettre à jour un tableau de bord existant, demandez à votre assistant IA de le modifier en le désignant par son nom ou son URL. L'assistant lit l'état actuel du tableau de bord avant toute modification, vous pouvez donc demander des mises à jour incrémentales :

> *« Ajoute une répartition hebdomadaire par pays au tableau de bord Meta Ads. »*
> *« Remplace le graphique en barres par des barres empilées, regroupées par type de campagne. »*

L'URL du tableau de bord, ses paramètres de partage et sa structure de pages sont conservés d'une mise à jour à l'autre.
