---
description: "Envoyez la marge de chaque commande à Google Ads comme valeur de conversion, depuis votre conteneur GTM server-side, sans exposer vos marges dans la page."
---

# Enchérir sur la marge dans Google Ads avec GTM server-side

Pour enchérir sur le profit plutôt que sur le chiffre d'affaires, envoyez la marge de chaque commande à Google Ads comme valeur de conversion. Avec Enrichment, votre conteneur Tag Manager server-side lit la marge de chaque produit dans votre data warehouse pendant le hit : vos marges n'apparaissent jamais dans la page.

## Le problème

Les enchères basées sur la valeur de Google Ads optimisent vers la valeur de conversion que vous envoyez. La plupart des sites envoient le chiffre d'affaires de la commande : deux commandes du même montant comptent donc autant, quoi qu'elles vous rapportent.

Envoyer la marge à la place est difficile depuis le navigateur :

* Le site ne connaît généralement pas la marge d'un produit. Elle vit dans votre data warehouse, avec vos coûts.
* Tout ce qui est écrit dans la page ou dans le data layer peut être lu par n'importe qui, y compris vos concurrents.

## La solution

Votre serveur de tagging va chercher la marge lui-même. Le site continue d'envoyer le même événement d'achat, avec les articles et leurs quantités. Sur le serveur, une variable lit la marge de chaque article dans une copie de votre table du data warehouse et renvoie la marge de la commande.

## Ce qu'il vous faut

* Un serveur de tagging hébergé par QUANTI:, avec Enrichment activé. Voir [Setting up server-side tagging](https://docs.quanti.io/track/server-side-tagging/setup-guide) (en anglais).
* Une table ou une vue de votre data warehouse avec une ligne par produit : l'identifiant du produit et sa marge **à l'unité**.
* Un événement d'achat dont les articles portent le même identifiant produit, dans `item_id` pour un événement GA4.

## Étapes

L'interface de QUANTI: et celle de Tag Manager sont en anglais : les libellés ci-dessous sont ceux que vous verrez à l'écran.

1. **Créez une collection.** Dans l'onglet **Enrichment** de votre serveur, créez une collection à partir de votre table produits. Nommez-la, `products` dans cet exemple, avec l'identifiant produit comme clé et `margin` comme champ.
2. **Importez le modèle de variable.** Téléchargez le modèle depuis l'onglet **Enrichment** et importez-le dans les **Templates** de votre conteneur serveur.
3. **Créez la variable.** Créez une variable nommée **Order margin** à partir du modèle **QUANTI: Enrichment Lookup** :
   * **Collection** : `products`
   * **Returns** : *A field summed over the items*
   * **Field to sum** : `margin`
   * **When an item is not in the collection** : *Return nothing*
4. **Utilisez-la dans votre tag.** Dans votre tag de conversion Google Ads, renseignez `{{Order margin}}` comme valeur de conversion.

La variable multiplie la marge de chaque article par sa quantité, puis additionne le tout.

Chaque paramètre est décrit dans [Enrichment](https://docs.quanti.io/track/server-side-tagging/enrichment) (en anglais).

## Les points à surveiller

**Gardez *Return nothing* quand un produit est absent.** Avec *Count it as 0*, une commande contenant un produit absent de la collection est remontée avec une valeur inférieure à la réalité, et rien ne vous le signale.

**Stockez la marge à l'unité.** La variable multiplie le champ par la quantité de chaque article. Une marge déjà multipliée par une quantité serait comptée deux fois.

**Une ligne par produit.** Si votre table contient plusieurs lignes pour le même produit, un historique de prix par exemple, une seule est conservée et vous ne pouvez pas choisir laquelle. Le rafraîchissement ne remonte aucune erreur. Utilisez une vue qui ne garde que la dernière ligne de chaque produit.

**Le nom de la collection doit correspondre exactement.** Un nom qui diffère d'un caractère lit une collection vide, et la variable ne renvoie rien.

**Les marges sont rafraîchies une fois par jour.** Une marge modifiée aujourd'hui dans votre data warehouse est utilisée à partir du rafraîchissement suivant.

## Où se trouvent vos marges

La collection est copiée sur votre serveur de tagging et lue sur place pendant le hit. La variable appelle une adresse qui n'existe qu'à l'intérieur du serveur et qui n'est pas joignable depuis Internet. Rien n'est ajouté à la page ni au data layer.

## Aller plus loin

* [Enrichment](https://docs.quanti.io/track/server-side-tagging/enrichment) (en anglais) : les trois types de variable, les données client et le consentement, les limites.
* [Field reference](https://docs.quanti.io/track/server-side-tagging/field-reference) (en anglais)

<a href="https://www.quanti.io/contact" class="button primary">Demander une démo</a>
