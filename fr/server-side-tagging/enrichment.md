---
description: "Enrichissez vos événements server-side avec les données de votre data warehouse, pendant le traitement du hit."
---

# Enrichment

Avec Enrichment, vos tags lisent des données de votre data warehouse pendant le traitement d'un hit : la marge et le stock d'un produit, le segment d'un client, tout champ que votre site ne connaît pas ou ne doit pas exposer.

Les enregistrements sont conservés sur votre serveur de tagging lui-même. Une variable de votre conteneur serveur Tag Manager les lit pendant le hit, et vos tags utilisent le résultat comme n'importe quelle autre variable.

Enrichment est une option d'un serveur hébergé par QUANTI:. Elle s'active serveur par serveur, depuis l'onglet **Enrichment**.

## À quoi ça sert

**Enchérissez sur le profit, pas sur le chiffre d'affaires.** Envoyez la marge de la commande comme valeur de conversion à vos plateformes publicitaires, sans jamais publier vos marges dans la page.

**Complétez vos événements e-commerce.** Ajoutez des champs à chaque item d'un événement : marge, état du stock, catégorie, marque, tout ce que votre data warehouse contient par produit.

**Ajoutez ce que vous savez d'un client.** Lisez un enregistrement par sa clé, par exemple le segment d'un utilisateur connecté à partir de l'identifiant utilisateur envoyé par le site.

## Comment ça marche

1. Vous déclarez des **collections**. Une collection est une table ou une vue de votre data warehouse, avec un enregistrement par clé : vous choisissez la source, sa colonne clé et les champs dont vos tags ont besoin.
2. QUANTI: copie chaque collection sur votre serveur et la rafraîchit chaque jour.
3. Dans votre conteneur serveur, la variable **QUANTI: Enrichment Lookup** lit les enregistrements pendant le hit.

Les enregistrements ne quittent jamais votre serveur au moment de la lecture : la variable appelle une adresse qui n'existe qu'à l'intérieur du serveur et qui n'est pas joignable depuis Internet.

## Mise en place

1. Ouvrez votre serveur dans QUANTI:, puis l'onglet **Enrichment**, et activez l'option.
2. Cliquez sur **Create a collection**. La page du connecteur d'enrichissement de votre serveur s'ouvre : chaque collection y est créée et mappée dans l'onglet **Mapping**, comme pour tout connecteur reverse. Choisissez la table ou la vue source, la colonne clé et les champs à ajouter.
3. Nommez la collection. Il n'y a pas de noms prédéfinis : le nom est celui que vous lui donnez ici, en lettres minuscules, chiffres et tirets bas, 32 caractères au plus. `products` et `users` ne sont que des exemples dans cette page. C'est ce nom que vous saisirez dans Tag Manager, et il ne peut plus être modifié après le premier rafraîchissement.
4. De retour dans l'onglet **Enrichment**, téléchargez le modèle de variable. Le fichier téléchargé liste les collections de votre serveur et leurs champs dans l'aide du paramètre **Collection**.
5. Dans votre conteneur serveur, ouvrez **Templates**, créez un nouveau modèle de variable, puis utilisez le menu ⋮ et **Import** pour charger le fichier.
6. Créez une variable par besoin (voir ci-dessous), puis utilisez-la dans vos tags.

{% hint style="info" %}
Un serveur créé avant l'existence de l'enrichissement affiche un message vous invitant à contacter le support QUANTI:. Nous y installons l'enrichissement sans modifier son adresse ni ses enregistrements DNS. Ne supprimez pas le serveur pour le recréer.
{% endhint %}

## Les trois types de variable

Le paramètre **Returns** de la variable définit ce qu'elle renvoie.

### The event items, enriched

Renvoie les `items` d'un événement e-commerce, avec les champs de la collection ajoutés à chaque item.

| Paramètre | Ce qu'il faut saisir |
|---|---|
| Collection | Le nom de la collection, exactement tel qu'il apparaît dans l'onglet Enrichment. |
| Items in event data | L'emplacement des items dans l'événement. `items` pour un événement GA4. |
| Item key | La propriété de l'item qui correspond à la clé de la collection. `item_id` par défaut. |
| Fields to add | Les champs à copier, séparés par des virgules. Vide, il les copie tous. |
| Prefix for added fields | Facultatif. Ajouté devant chaque nom de champ. |
| Overwrite fields the item already has | Désactivé par défaut, pour qu'une valeur envoyée par le site (un prix promotionnel, par exemple) ne soit jamais remplacée. |

Un item absent de la collection est renvoyé tel quel.

### A field summed over the items

Renvoie un seul nombre : le champ choisi multiplié par la quantité de chaque item, puis additionné. Usage typique : la marge d'une commande.

| Paramètre | Ce qu'il faut saisir |
|---|---|
| Field to sum | Le champ de la collection, par exemple `margin`. |
| When an item is not in the collection | **Return nothing** (par défaut) ou **Count it as 0**. |

Gardez **Return nothing** pour une valeur de conversion. Avec **Count it as 0**, une commande qui contient un produit absent de la collection est remontée avec une valeur inférieure à la valeur réelle, et rien ne vous le signale.

### One record

Renvoie l'enregistrement correspondant à une clé, ou un seul de ses champs.

| Paramètre | Ce qu'il faut saisir |
|---|---|
| Key | Le plus souvent une variable, par exemple l'identifiant utilisateur envoyé par le site. |
| Field | Le champ à renvoyer. Vide, il renvoie l'enregistrement entier. |
| Output | **As stored** (par défaut), ou un hash SHA-256 avec la normalisation Google ou Meta, pour un e-mail ou un numéro de téléphone. |
| Only return the record when ad_user_data consent is granted | Activé par défaut. |
| ad_user_data consent | Une variable qui contient le consentement du visiteur pour ce hit. |

## Exemple : enchérir sur la marge avec Google Ads

1. Créez une collection, nommée ici `products`, avec la clé `item_id` et le champ `margin`.
2. Créez une variable **Order margin** : Returns *A field summed over the items*, Field to sum `margin`, When an item is not in the collection *Return nothing*.
3. Dans votre tag de conversion Google Ads, définissez la valeur de conversion sur `{{Order margin}}`.

## Données client et consentement

Les champs client sont stockés tels qu'ils sont dans votre data warehouse, sans hachage. Deux plateformes publicitaires ne normalisent pas un e-mail de la même façon avant de le hacher, et seul le tag sait où vont les données.

En contrepartie :

* **Rien n'est écrit sur le disque du serveur.** Les enregistrements sont conservés en mémoire uniquement. Si le serveur redémarre, les collections sont renvoyées en entier, automatiquement.
* **La variable vérifie le consentement.** Pour une collection qui contient des données client, laissez *Only return the record when ad_user_data consent is granted* activé. Le consentement est considéré comme accordé lorsque la variable que vous fournissez vaut `granted`, `true`, `1` ou true. Toute autre valeur, ou une valeur vide, vaut refus : la variable ne renvoie rien et le hit part sans enrichissement.
* **Ne hachez que si le tag attend un hash.** La plupart des tags serveur Google et Meta hachent eux-mêmes les données utilisateur : gardez **As stored** pour eux. Pour une sortie hachée, l'indicatif du pays doit déjà figurer dans le numéro de téléphone.

## Ce qu'il faut savoir avant de vous y fier

**Un enregistrement par clé.** Si la source contient plusieurs lignes pour la même clé (une table d'historique, par exemple), une seule est conservée et vous ne pouvez pas choisir laquelle. Le rafraîchissement ne signale aucune erreur. Pour une table d'historique, utilisez une vue qui garde la dernière ligne de chaque clé.

**Une lecture qui échoue ne casse jamais un hit.** Si les enregistrements ne peuvent pas être lus, la variable renvoie les items tels quels, ou rien. Vos tags se déclenchent quand même ; il leur manque seulement les données ajoutées.

**Un modèle est figé au moment où vous l'importez.** Une collection créée ensuite fonctionne, mais elle n'est pas listée dans l'aide de la variable. Téléchargez de nouveau le modèle pour rafraîchir la liste.

**Le nom saisi dans Collection doit correspondre exactement.** Un nom qui diffère d'un caractère lit une collection vide, et la variable ne renvoie rien.

## Limites

| | |
|---|---|
| Enregistrements par serveur | 1 million |
| Champs ajoutés par collection | 30 |
| Longueur de la clé | 128 caractères |
| Taille d'un enregistrement | 8 Ko |
| Clés lues par hit | 100 |
| Rafraîchissement | Chaque jour, toutes les collections d'un serveur ensemble |

L'onglet **Enrichment** affiche le nombre d'enregistrements et la mémoire utilisée, relevés toutes les cinq minutes.

## Désactivation

Désactiver l'enrichissement supprime les enregistrements de votre serveur. Vos variables ne renvoient alors plus rien et vos tags partent sans enrichissement, sans erreur.
